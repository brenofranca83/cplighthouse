import os
import platform
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List

from semver import Version, VersionInfo

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider


class GradleCompatibilityError(CPLightHouseException):
    pass


class InvalidDependencyVersionString(CPLightHouseException):
    pass


class UnableToReadGradleVersionFromProperties(CPLightHouseException):
    pass


class UnsuportedGradleVersion(GradleCompatibilityError):
    pass


class CompatibleJdkNotFound(GradleCompatibilityError):
    pass


class JavaEnvironmentError(CPLightHouseException):
    pass


class JavaHomeNotFound(JavaEnvironmentError):
    pass


class UnsetJavaHome(JavaEnvironmentError):
    pass


class RunSubprocess:

    @staticmethod
    def run_sub_process(command, shell=False):
        try:
            completed_process = subprocess.run(
                command, capture_output=True, text=True, check=True, shell=shell
            )
            return completed_process.stdout + completed_process.stderr

        except subprocess.CalledProcessError as exc:
            raise exc


class JavaParser:
    @staticmethod
    def execute_java_version(java_home) -> str:
        java_executable = os.path.join(java_home, "bin", "java")
        command = [f"{java_executable} -version"]
        return RunSubprocess.run_sub_process(command, shell=True)

    @staticmethod
    def get_java_version(java_home) -> str:
        command_output = JavaParser.execute_java_version(java_home)
        match = re.search(
            r"\"(\d+\.\d+\.\d+).*\"|\s(\d+\.\d+\.\d+).*\s",
            command_output,
        )
        if match:
            version = match.group(1)
            return version
        return "java version not found"

    @staticmethod
    def search_available_jdk_versions() -> dict:
        java_home_exist = True
        available_jdk = {}
        i = 1
        while java_home_exist:
            try:
                java_home = JavaParser.get_java_home(i)
                java_version = JavaParser.get_java_version(java_home)
                available_jdk.update({java_version: java_home})
                i += 1
            except UnsetJavaHome:
                java_home_exist = False
        return available_jdk

    @staticmethod
    def get_java_home(index: int) -> str:
        java_home_var = f"JAVA_HOME_{index}"
        java_home = os.environ.get(java_home_var)
        if java_home:
            return java_home
        raise UnsetJavaHome(f"Environment variable {java_home_var} is not set.")

    @staticmethod
    def set_jdk(java_home: str):
        path = f"{java_home}/bin:" + os.environ["PATH"]
        return path


class GradleParser:
    def __init__(self, gradle_path: Path):
        self.root_path = gradle_path.parents[
            2
        ]  # find root path by navigating up from gradle-wrapper.jar
        self.gradlew_path = self.set_gradle_wrapper_path(self.root_path)

    def _get_gradlew_version(self) -> str:
        properties_file = (
            self.root_path / "gradle" / "wrapper" / "gradle-wrapper.properties"
        )
        try:
            with open(properties_file, "r", encoding="UTF-8") as file:
                for line in file:
                    if line.startswith("distributionUrl"):
                        url = line.split("=")[-1]
                        distribution = url.split("/")[-1]
                        version = distribution.split("-")[1]
                        return version
                raise UnableToReadGradleVersionFromProperties(
                    "Unable to read Gradle version from gradle-wrapper.properties"
                )
        except FileNotFoundError as exc:
            raise exc

    def _execute_gradlew_dependencies(self, subproject: str) -> str:
        os.chmod(self.gradlew_path, 0o755)
        command = [
            f"{self.gradlew_path}",
            "-p",
            f"{self.root_path}",
            f"{subproject}:dependencies",
        ]
        return RunSubprocess.run_sub_process(command)

    def _execute_gradlew_projects(self) -> str:
        os.chmod(self.gradlew_path, 0o755)
        command = [
            f"{self.gradlew_path}",
            "-p",
            f"{self.root_path}",
            "projects",
        ]
        return RunSubprocess.run_sub_process(command)

    def _extract_project_and_subprojects_names(self):
        project_report = self._execute_gradlew_projects()
        project_name = self._extract_project_name(project_report)
        subprojects = self._extract_subprojects(project_report)
        return project_name, subprojects

    def _extract_project_name(self, project_report: str):
        match = re.search(r"root project\s+'(.+)'", project_report.lower())
        if match:
            project_name = match.group(1)
        return project_name

    def _extract_subprojects(self, project_report: str):
        matches = re.findall(
            r"[\+\\]---\s+project\s+':(.+)'", project_report.lower(), re.MULTILINE
        )
        matches.append("")
        return matches

    @staticmethod
    def is_valid_version(version: str):
        try:
            Version.parse(version, optional_minor_and_patch=True)
            return True
        except ValueError as exc:
            raise InvalidDependencyVersionString(
                f"Error while reading dependency version: {exc}"
            ) from exc

    def create_dependency(self, dependency):
        name = self._get_name(dependency[1], dependency[0])
        try:
            GradleParser.is_valid_version(dependency[2])
            dependency = Dependency(name=name, version=dependency[2])
        except InvalidDependencyVersionString as exc:
            print(exc)
            dependency = Dependency(name=name, version=None)
        return dependency

    def _extract_gradle_dependencies(self, subprojects: List[str]) -> List[Dependency]:
        reported_dependencies = []
        depencies = []
        for subproject in subprojects:
            dependencies_report = self._execute_gradlew_dependencies(subproject)
            matches = re.findall(
                r"[\+\\]---\s+([^:\s]+)(?::([^:\s]+))?:([^:\s]+)",
                dependencies_report,
                re.MULTILINE,
            )
            reported_dependencies.extend(matches)
            reported_dependencies = list(set(reported_dependencies))

        for dependency in reported_dependencies:
            dependency = self.create_dependency(dependency)
            depencies.append(dependency)
        return depencies

    def set_gradle_wrapper_path(self, root_folder: Path):
        system = (platform.system()).lower()
        if system in ["darwin", "linux"]:
            gradlew_file = root_folder / "gradlew"
        elif system == "windows":
            gradlew_file = root_folder / "gradlew.bat"
        return gradlew_file

    def _get_name(self, artifact_id, group_id):
        return f"{group_id}.{artifact_id}" if group_id else artifact_id


class VersionInterval:
    def __init__(self, min_version: str, max_version: str = None):
        self._min_version = VersionInfo.parse(min_version)
        if max_version:
            self._max_version = VersionInfo.parse(max_version)
        else:
            self._max_version = None

    def contains(self, version: str):
        version = VersionInfo.parse(version, optional_minor_and_patch=True)
        if self._max_version:
            return self._min_version <= version < self._max_version
        return self._min_version <= version


class VersionList:
    def __init__(self, version_list: List[str]):
        self._version_list = self.get_version_info_list(version_list)

    def get_version_info_list(self, version_list: List[str]):
        new_version_list = []
        for version in version_list:
            new_version_list.append(VersionInfo.parse(version))
        return new_version_list

    def contains(self, searched_version: str):
        searched_version = VersionInfo.parse(searched_version)
        for version in self._version_list:
            if version.is_compatible(searched_version):
                return True
        return False


@dataclass
class GradleJDKCompat:
    gradle_versions: VersionInterval
    jdk_versions: VersionInterval

    @staticmethod
    def get_compatible_jdk(gradle_version: str):
        gradle_interval = CompatibilityMatrix.get_compatible_gradle_interval(
            gradle_version
        )
        available_jdk_versions = JavaParser.search_available_jdk_versions()
        for version, java_home in available_jdk_versions.items():
            if gradle_interval.jdk_versions.contains(version):
                return version, java_home
        return None


class CompatibilityMatrix:
    compatibility_matrix = [
        GradleJDKCompat(
            gradle_versions=VersionInterval("2.0.0", "4.3.0"),
            jdk_versions=VersionList(["1.8.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.3.0", "4.7.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.7.0", "5.0.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.0.0", "5.4.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0", "11.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.4.0", "6.0.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.0.0", "6.3.0"),
            jdk_versions=VersionList(
                ["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0", "13.0.0"]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.3.0", "6.7.0"),
            jdk_versions=VersionList(
                ["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0", "13.0.0", "14.0.0"]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.7.0", "7.0.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.0.0", "7.3.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.3.0", "7.5.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.5.0", "7.6.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.6.0", "8.1.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.1.0", "8.4.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.4.0", "8.10.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                    "21.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.10.0", "9.0.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                    "21.0.0",
                    "22.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("9.0.0"),
            jdk_versions=VersionList(
                ["17.0.0", "18.0.0", "19.0.0", "20.0.0", "21.0.0", "22.0.0", "23.0.0"]
            ),
        ),
    ]

    @staticmethod
    def get_compatible_gradle_interval(gradle_version: str) -> GradleJDKCompat:
        for version_interval in CompatibilityMatrix.compatibility_matrix:
            if version_interval.gradle_versions.contains(gradle_version):
                return version_interval
        raise UnsuportedGradleVersion(f"Unsuported Gradle version: {gradle_version}")


class Gradle(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path]):
        gradle_parser = GradleParser(path)
        gradle_version = gradle_parser._get_gradlew_version()
        _, java_home = GradleJDKCompat.get_compatible_jdk(gradle_version)
        JavaParser.set_jdk(java_home)

        project_name, subprojects = (
            gradle_parser._extract_project_and_subprojects_names()
        )
        dependencies = gradle_parser._extract_gradle_dependencies(subprojects)
        super().__init__(
            name=project_name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )
