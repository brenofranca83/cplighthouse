import os
import platform
import re
import subprocess
from enum import IntEnum
from pathlib import Path
from typing import List

from packaging import version

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider


class JDKVersion(IntEnum):
    JDK_8 = 8
    JDK_9 = 9
    JDK_10 = 10
    JDK_11 = 11
    JDK_12 = 12
    JDK_13 = 13
    JDK_14 = 14
    JDK_15 = 15
    JDK_16 = 16
    JDK_17 = 17
    JDK_18 = 18
    JDK_19 = 19
    JDK_20 = 20
    JDK_21 = 21
    JDK_22 = 22


class GradleJDKCompat:
    def __init__(self, min_version: str, max_version: str, compatility_window: tuple):
        self._min_version = min_version
        self._max_version = max_version
        self._compatibility_window = compatility_window

    def _is_version_in_range(self, gradle_version: version.Version):
        return self._min_version <= gradle_version < self._max_version


class CompatibilityMatrix:
    _compatibility_matrix = [
        GradleJDKCompat("2.0", "4.3", (JDKVersion.JDK_8, JDKVersion.JDK_8)),
        GradleJDKCompat("4.3", "4.7", (JDKVersion.JDK_8, JDKVersion.JDK_9)),
        GradleJDKCompat("4.7", "5.0", (JDKVersion.JDK_8, JDKVersion.JDK_10)),
        GradleJDKCompat("5.0", "5.4", (JDKVersion.JDK_8, JDKVersion.JDK_11)),
        GradleJDKCompat("5.4", "6.0", (JDKVersion.JDK_8, JDKVersion.JDK_12)),
        GradleJDKCompat("6.0", "6.3", (JDKVersion.JDK_8, JDKVersion.JDK_13)),
        GradleJDKCompat("6.3", "6.7", (JDKVersion.JDK_8, JDKVersion.JDK_14)),
        GradleJDKCompat("6.7", "7.0", (JDKVersion.JDK_8, JDKVersion.JDK_15)),
        GradleJDKCompat("7.0", "7.3", (JDKVersion.JDK_8, JDKVersion.JDK_16)),
        GradleJDKCompat("7.3", "7.5", (JDKVersion.JDK_8, JDKVersion.JDK_17)),
        GradleJDKCompat("7.5", "7.6", (JDKVersion.JDK_8, JDKVersion.JDK_18)),
        GradleJDKCompat("7.6", "8.1", (JDKVersion.JDK_8, JDKVersion.JDK_19)),
        GradleJDKCompat("8.1", "8.4", (JDKVersion.JDK_8, JDKVersion.JDK_20)),
        GradleJDKCompat("8.4", "8.10", (JDKVersion.JDK_8, JDKVersion.JDK_21)),
        GradleJDKCompat("8.10", "9.0", (JDKVersion.JDK_8, JDKVersion.JDK_22)),
        GradleJDKCompat("9.0", "10.0", (JDKVersion.JDK_17, JDKVersion.JDK_22)),
    ]

    @staticmethod
    def _get_compatible_jdk_interval(gradle_version: str) -> tuple:
        for version_interval in CompatibilityMatrix._compatibility_matrix:
            if version_interval.is_version_in_range(gradle_version):
                return version_interval.compatibility_window
        raise ValueError(f"Unsuported Gradle version {gradle_version}")


class Gradle(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path]):
        self._set_jdk(1)
        print("first java number: ", self._get_java_version())
        version_gdl = self._get_gradlew_version(path)
        print("gradle version: ", version_gdl)
        jdk_version = CompatibilityMatrix._get_compatible_jdk_interval(version_gdl)
        print("java version: ", jdk_version)
        self._search_java_version(jdk_version)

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

    def _search_java_version(self, version_interval: tuple):
        # TODO pensar a condição de fim do laço
        for i in range(1, 3):
            self._set_jdk(i)
            version = self._get_java_version()
            print("searched java version: ", version)
            if version_interval[0] <= version <= version_interval[1]:
                print("version found!")
                return

        print("compatible version not found")

    def _execute_java_version(self) -> str:
        command = ["java -version"]
        try:
            completed_process = subprocess.run(
                command, capture_output=True, text=True, shell=True, check=True
            )
            output = completed_process.stdout + completed_process.stderr
            print("output: ", output)
            return output.strip()
        except subprocess.CalledProcessError as exc:
            raise exc

    def _get_version_number(self, version: str):
        version_code = version.split(".")
        if version_code[0] == "1":
            return version_code[1]
        return version_code[0]

    def _get_java_version(self) -> str:
        command_output = self._execute_java_version()
        match = re.search(
            r'version "(\d+\.\d+\.\d+_\d+-\d+|\d+\.\d+\.\d+_\d+|\d+\.\d+\.\d+|\d+)"',
            command_output,
        )

        if match:
            version = match.group(1)
            print("version: ", version)
            version_number = int(self._get_version_number(version))
            print("version number: ", version_number)
            return version_number
        return "java version not found"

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

    def _set_jdk(self, index: int):
        java_home_var = f"JAVA_HOME_{index}"
        java_home = os.environ.get(java_home_var)

        if java_home:
            os.environ["JAVA_HOME"] = java_home
            os.environ["PATH"] = f"{java_home}/bin:" + os.environ["PATH"]
        else:
            raise ValueError(f"Environment variable {java_home_var} is not set.")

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
