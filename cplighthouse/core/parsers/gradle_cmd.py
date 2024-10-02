import platform
import re
from pathlib import Path
from typing import List

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.base_cmd import (
    ReadAndExecutionPermission,
    run_sub_process,
)
from cplighthouse.core.version_util import (
    InvalidDependencyVersionString,
    is_valid_version,
)


class UnableToReadGradleVersionFromProperties(CPLightHouseException):
    pass


class GradleParser:
    def __init__(self, gradle_path: Path):
        self.root_path = gradle_path.parents[
            2
        ]  # find root path by navigating up from gradle-wrapper.jar
        # TODO mostrar explicitamente os diretórios que são percorridos
        self.gradlew_path = self.set_gradle_wrapper_path(self.root_path)

    def _get_gradlew_version(self) -> str:
        properties_file = (
            self.root_path / "gradle" / "wrapper" / "gradle-wrapper.properties"
        )
        try:
            with open(properties_file, "r", encoding="UTF-8") as file:
                for line in file:
                    if line.startswith(
                        "distributionUrl"
                    ):  # TODO tratamento d excessão para o caso em que ele entra no if,
                        # TODO mas não acha a versão
                        url = line.split("=")[-1]
                        distribution = url.split("/")[-1]
                        version = distribution.split("-")[1]
                        return version
                raise UnableToReadGradleVersionFromProperties(
                    "Unable to read Gradle version from gradle-wrapper.properties"
                )
        except FileNotFoundError as exc:
            raise exc

    def _execute_gradlew_dependencies(self, subproject: str, env) -> str:
        command = [
            f"{self.gradlew_path}",
            "-p",
            f"{self.root_path}",
            f"{subproject}:dependencies",
        ]
        with ReadAndExecutionPermission(self.gradlew_path):
            gradlew_projects_dependencies = run_sub_process(command, env)
        return gradlew_projects_dependencies

    def _execute_gradlew_projects(self, env) -> str:
        command = [
            f"{self.gradlew_path}",
            "-p",
            f"{self.root_path}",
            "projects",
        ]
        with ReadAndExecutionPermission(self.gradlew_path):
            gradlew_projects_output = run_sub_process(command, env)
        return gradlew_projects_output

    def _extract_project_and_subprojects_names(self, env):
        project_report = self._execute_gradlew_projects(env)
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

    def create_dependency(self, dependency):
        name = self._get_name(dependency[1], dependency[0])
        try:
            is_valid_version(dependency[2])
            dependency = Dependency(name=name, version=dependency[2])
        except InvalidDependencyVersionString as exc:
            print(exc)
            dependency = Dependency(name=name, version=None)
        return dependency

    def _extract_gradle_dependencies(
        self, subprojects: List[str], env
    ) -> List[Dependency]:
        reported_dependencies = []
        depencies = []
        for subproject in subprojects:
            dependencies_report = self._execute_gradlew_dependencies(subproject, env)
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
