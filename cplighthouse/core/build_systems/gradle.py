import os
import platform
import re
import subprocess
from pathlib import Path
from typing import List

from packaging import version
from packaging.specifiers import SpecifierSet

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider


class GradleJDKCompat:
    def __init__(self, version: SpecifierSet, compatility_window: SpecifierSet):
        self._version = version
        self._compatibility_window = compatility_window

    @property
    def compatibility_window(self) -> SpecifierSet:
        return self._compatibility_window

    def is_version_in_range(self, gradle_version: version.Version):
        return gradle_version in self._version

    def current_jdk_is_compatible(self):
        current_jdk_version = self._get_java_version()
        return current_jdk_version in self.compatibility_window

    def search_java_version(self) -> None:
        java_home_exist = True
        found_compatible = False
        i = 1
        while java_home_exist and not found_compatible:
            try:
                GradleJDKCompat.set_jdk(i)
                i += 1
                if self.current_jdk_is_compatible():
                    found_compatible = True
            except ValueError:
                java_home_exist = False

    def _execute_java_version(self) -> str:
        command = ["java -version"]
        try:
            completed_process = subprocess.run(
                command, capture_output=True, text=True, shell=True, check=True
            )
            output = completed_process.stdout + completed_process.stderr
            return output.strip()
        except subprocess.CalledProcessError as exc:
            raise exc

    def _get_java_version(self) -> int | str:
        command_output = self._execute_java_version()
        match = re.search(
            r'version "(\d+\.\d+\.\d+_\d+-\d+|\d+\.\d+\.\d+_\d+|\d+\.\d+\.\d+|\d+)"',
            command_output,
        )

        if match:
            version = match.group(1)
            return version.replace("_", ".")
        return "java version not found"

    @staticmethod
    def set_jdk(index: int):
        java_home_var = f"JAVA_HOME_{index}"
        java_home = os.environ.get(java_home_var)

        if java_home:
            os.environ["JAVA_HOME"] = java_home
            os.environ["PATH"] = f"{java_home}/bin:" + os.environ["PATH"]
        else:
            raise ValueError(f"Environment variable {java_home_var} is not set.")

    @staticmethod
    def set_compatible_jdk(gradle_version: str) -> None:
        gradle_interval = CompatibilityMatrix.get_compatible_gradle_interval(
            gradle_version
        )
        if gradle_interval.current_jdk_is_compatible():
            return
        gradle_interval.search_java_version()


class CompatibilityMatrix:
    compatibility_matrix = [
        GradleJDKCompat(SpecifierSet(">=2.0, <4.3"), SpecifierSet("==1.8")),
        GradleJDKCompat(SpecifierSet(">=4.3, <4.7"), SpecifierSet(">=1.8, <=9")),
        GradleJDKCompat(
            SpecifierSet(">=4.7, <5.0"),
            SpecifierSet(">=1.8, <=10"),
        ),
        GradleJDKCompat(SpecifierSet(">=5.0, <5.4"), SpecifierSet(">=1.8, <=11")),
        GradleJDKCompat(
            SpecifierSet(">=5.4, <6.0"),
            SpecifierSet(">=1.8, <=12"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=6.0, <6.3"),
            SpecifierSet(">=1.8, <=13"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=6.3, <6.7"),
            SpecifierSet(">=1.8, <=14"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=6.7, <7.0"),
            SpecifierSet(">=1.8, <=15"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=7.0, <7.3"),
            SpecifierSet(">=1.8, <=16"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=7.3, <7.5"),
            SpecifierSet(">=1.8, <=17"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=7.5, <7.6"),
            SpecifierSet(">=1.8, <=18"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=7.6, <8.1"),
            SpecifierSet(">=1.8, <=19"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=8.1, <8.4"),
            SpecifierSet(">=1.8, <=20"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=8.4, <8.10"),
            SpecifierSet(">=1.8, <=21"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=8.10, <9.0"),
            SpecifierSet(">=1.8, <=22"),
        ),
        GradleJDKCompat(
            SpecifierSet(">=9.0"),
            SpecifierSet(">=17"),
        ),
    ]

    @staticmethod
    def get_compatible_gradle_interval(gradle_version: str) -> GradleJDKCompat:
        for version_interval in CompatibilityMatrix.compatibility_matrix:
            if version_interval.is_version_in_range(gradle_version):
                return version_interval
        raise ValueError(f"Unsuported Gradle version {gradle_version}")


class Gradle(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path]):
        gradle_version = self._get_gradlew_version(path)
        GradleJDKCompat.set_compatible_jdk(gradle_version)

        project_name, subprojects = self._extract_project_and_subprojects_names(path)
        dependencies = self._extract_gradle_dependencies(path, subprojects)
        super().__init__(
            name=project_name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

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

    def _execute_gradlew_projects(self, path: Path) -> str:
        command = self._set_gradle_projects_syntax(path)
        try:
            completed_process = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
            )
            return completed_process.stdout

        except subprocess.CalledProcessError as exc:
            raise exc

    def _set_gradle_projects_syntax(self, path: Path) -> List[str]:
        system = platform.system()
        root_folder = path.parent

        if system not in ["Darwin", "linux"]:
            gradlew_file = root_folder / "gradlew"
        elif system == "Windows":
            gradlew_file = root_folder / "gradlew.bat"

        command = [
            f"{gradlew_file}",
            "-p",
            f"{root_folder}",
            "projects",
        ]
        return command

    def _get_gradlew_version(self, path: Path) -> str:
        root_folder = path.parent
        properties_file = root_folder / "gradle/wrapper/gradle-wrapper.properties"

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

    def _set_gradle_dependencies_syntax(self, path: Path, subproject: str) -> List[str]:
        system = platform.system()
        root_folder = path.parent

        if system not in ["Darwin", "linux"]:
            gradlew_file = root_folder / "gradlew"
        elif system == "Windows":
            gradlew_file = root_folder / "gradlew.bat"

        command = [
            f"{gradlew_file}",
            "-p",
            f"{root_folder}",
            f":{subproject}:dependencies",
        ]
        return command

    def _execute_gradlew_dependencies(self, path: Path, subproject: str) -> str:
        command = self._set_gradle_dependencies_syntax(path, subproject)
        try:
            completed_process = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
            )
            return completed_process.stdout

        except subprocess.CalledProcessError as exc:
            raise exc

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

    def _get_name(self, artifact_id, group_id):
        return f"{group_id}.{artifact_id}" if group_id else artifact_id
