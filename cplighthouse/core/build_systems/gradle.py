import os
import platform
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List

from semver import VersionInfo

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider


class UnsuportedGradleVersion(CPLightHouseException):
    pass


class CompatibleJdkNotFound(CPLightHouseException):
    pass


class JavaHomeNotFound(CPLightHouseException):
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
            except ValueError:
                java_home_exist = False
        return available_jdk

    @staticmethod
    def get_java_home(index: int) -> str:
        java_home_var = f"JAVA_HOME_{index}"
        java_home = os.environ.get(java_home_var)
        if java_home:
            return java_home
        raise ValueError(
            f"Environment variable {java_home_var} is not set."
        )  # TODO criar um erro depois

    # ! verificar se java_home sempre existirá quando chegar na função
    @staticmethod  # TODO pensar em um nome melhor;
    def set_jdk(java_home: str):
        path = f"{java_home}/bin:" + os.environ["PATH"]
        return path


class GradleParser:
    def _execute_gradlew_dependencies(self, path: Path, subproject: str) -> str:
        command = self._set_gradle_dependencies_syntax(path, subproject)
        return RunSubprocess.run_sub_process(command)

    def _execute_gradlew_projects(self, path: Path) -> str:
        command = self._set_gradle_projects_syntax(path)
        return RunSubprocess.run_sub_process(command)

    def _extract_project_and_subprojects_names(self, path: Path):
        projects = self._execute_gradlew_projects(path)
        project_name = self._extract_project_name(projects)
        subprojects = self._extract_subprojects(projects)
        return project_name, subprojects

    def _extract_project_name(self, project: str):
        match = re.search(r"Root project\s+'(.+)'", project)
        if match:
            project_name = match.group(1)
        return project_name

    def _extract_subprojects(self, project: str):
        matches = re.findall(r"[\+\\]---\s+Project\s+':(.+)'", project, re.MULTILINE)
        matches.append("")
        return matches

    def _extract_gradle_dependencies(
        self, path: Path, subprojects: List[str]
    ) -> List[Dependency]:
        reported_dependencies = []
        depencies = []
        for subproject in subprojects:
            dependencies_report = self._execute_gradlew_dependencies(path, subproject)
            matches = re.findall(
                r"^[\+\\]---\s+([^\s]+)", dependencies_report, re.MULTILINE
            )
            reported_dependencies.extend(matches)
            reported_dependencies = list(set(reported_dependencies))

        for dependency in reported_dependencies:
            dependency = dependency.split(":")
            if len(dependency) == 3:
                name = self._get_name(dependency[1], dependency[0])
                dependency = Dependency(name=name, version=dependency[2])
                depencies.append(dependency)
        return depencies

    def _set_gradle_dependencies_syntax(self, path: Path, subproject: str) -> List[str]:
        system = (platform.system()).lower()
        root_folder = path.parent

        if system in ["darwin", "linux"]:
            gradlew_file = root_folder / "gradlew"
        elif system == "windows":
            gradlew_file = root_folder / "gradlew.bat"

        command = [
            f"{gradlew_file}",
            "-p",
            f"{root_folder}",
            f":{subproject}:dependencies",
        ]
        return command

    def _set_gradle_projects_syntax(self, path: Path) -> List[str]:
        system = (platform.system()).lower()
        root_folder = path.parent
        if system in ["darwin", "linux"]:
            gradlew_file = root_folder / "gradlew"
        elif system == "windows":
            gradlew_file = root_folder / "gradlew.bat"

        command = [
            f"{gradlew_file}",
            "-p",
            f"{root_folder}",
            "projects",
        ]
        return command

    def _get_name(self, artifact_id, group_id):
        return f"{group_id}.{artifact_id}" if group_id else artifact_id


class VersionInterval:
    def __init__(self, min_version: str, max_version: str):
        self._min_version = VersionInfo.parse(min_version)
        self._max_version = VersionInfo.parse(max_version)

    def contains(self, version: str):
        version = VersionInfo.parse(version, optional_minor_and_patch=True)
        return self._min_version <= version < self._max_version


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
        GradleJDKCompat(  # TODO pensar nesse caso ele não funcionaria
            gradle_versions=VersionInterval("2.0.0", "4.3.0"),
            jdk_versions=VersionInterval("1.8.0", "1.8.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.3.0", "4.7.0"),
            jdk_versions=VersionInterval("1.8.0", "9.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.7.0", "5.0.0"),
            jdk_versions=VersionInterval("1.8.0", "10.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.0.0", "5.4.0"),
            jdk_versions=VersionInterval("1.8.0", "11.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.4.0", "6.0.0"),
            jdk_versions=VersionInterval("1.8.0", "12.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.0.0", "6.3.0"),
            jdk_versions=VersionInterval("1.8.0", "13.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.3.0", "6.7.0"),
            jdk_versions=VersionInterval("1.8.0", "14.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.7.0", "7.0.0"),
            jdk_versions=VersionInterval("1.8.0", "15.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.0.0", "7.3.0"),
            jdk_versions=VersionInterval("1.8.0", "16.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.3.0", "7.5.0"),
            jdk_versions=VersionInterval("1.8.0", "17.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.5.0", "7.6.0"),
            jdk_versions=VersionInterval("1.8.0", "18.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.6.0", "8.1.0"),
            jdk_versions=VersionInterval("1.8.0", "19.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.1.0", "8.4.0"),
            jdk_versions=VersionInterval("1.8.0", "20.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.4.0", "8.10.0"),
            jdk_versions=VersionInterval("1.8.0", "21.0.0"),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.10.0", "9.0.0"),
            jdk_versions=VersionInterval("1.8.0", "22.0.0"),
        ),
        GradleJDKCompat(  # TODO pensar nesse caso
            gradle_versions=VersionInterval("9.0.0", "10.0.0"),
            jdk_versions=VersionInterval("17.0.0", "23.0.0"),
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
        gradle_version = self._get_gradlew_version(path)
        _, java_home = GradleJDKCompat.get_compatible_jdk(gradle_version)
        JavaParser.set_jdk(java_home)

        gradle_parser = GradleParser()
        project_name, subprojects = (
            gradle_parser._extract_project_and_subprojects_names(path)
        )
        dependencies = gradle_parser._extract_gradle_dependencies(path, subprojects)
        super().__init__(
            name=project_name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

    def _get_gradlew_version(self, path: Path) -> str:
        root_folder = path.parent
        properties_file = (
            root_folder / "gradle" / "wrapper" / "gradle-wrapper.properties"
        )

        try:
            with open(properties_file, "r", encoding="UTF-8") as file:
                for line in file:
                    if line.startswith("distributionUrl"):
                        url = line.split("=")[-1]
                        distribution = url.split("/")[-1]
                        version = distribution.split("-")[1]
                        return version
            return None
        except FileNotFoundError as exc:
            raise exc
