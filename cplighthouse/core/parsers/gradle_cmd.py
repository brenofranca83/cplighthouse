import platform
import re
from pathlib import Path
from typing import List, Set

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.base_cmd import (
    ReadAndExecutionPermission,
    run_sub_process,
)
from cplighthouse.core.version_util import InvalidVersionString, is_valid_version


class UnableToReadGradleVersionFromProperties(CPLightHouseException):
    pass


class UnableToReadProjectNameFromProjectTaskOutput(CPLightHouseException):
    pass


class GradlewRunner:
    def __init__(self, java_env):
        self._java_env = java_env


class GradleParser:
    def __init__(self, gradle_path: Path):
        self.root_path = gradle_path.parents[
            2
        ]  # find root path by navigating up from gradle-wrapper.jar
        # TODO mostrar explicitamente os diretórios que são percorridos
        self.gradlew_path = self.set_gradle_wrapper_path()

    def _parse_version_from_distribution(self, distribution_url):
        url = distribution_url.split("=")[-1]
        distribution = url.split("/")[-1]
        version = distribution.split("-")[1]
        return version

    def _extract_gradle_version_from_distribution_url(self, distribution_url):
        try:
            version = self._parse_version_from_distribution(distribution_url)
            is_valid_version(version)

        except IndexError as exc:
            raise UnableToReadGradleVersionFromProperties(
                f"""Unable to parse Gradle version from distribution on properties file:
                {distribution_url} has no explicit version specified"""
            ) from exc
        except InvalidVersionString as exc:
            raise UnableToReadGradleVersionFromProperties(
                f"Unable to parse Gradle version from distribution on properties file: {exc}"
            ) from exc
        return version

    def _get_gradle_version(self) -> str:
        properties_file = (
            self.root_path / "gradle" / "wrapper" / "gradle-wrapper.properties"
        )
        try:
            with open(properties_file, "r", encoding="UTF-8") as file:
                for line in file:
                    if line.startswith("distributionUrl"):
                        gradle_version = (
                            self._extract_gradle_version_from_distribution_url(
                                distribution_url=line
                            )
                        )
                        return gradle_version
                raise UnableToReadGradleVersionFromProperties(
                    "Gradle distribution was not found on properties file"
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

    def _extract_project_name(self, project_report: str):  # ? e se não houver match
        match = re.search(r"root project\s+'(.+)'", project_report.lower())
        if match:
            project_name = match.group(1)
        else:
            raise UnableToReadProjectNameFromProjectTaskOutput(
                f"""project name was not found on gradle's projects task output:
                {project_report}
                , project name was expected to be following a 'Root project' string"""
            )
        return project_name

    def _extract_subprojects(self, project_report: str):
        matches = re.findall(
            r"[\+\\]---\s+project\s+':(.+)'", project_report.lower(), re.MULTILINE
        )
        matches.append("")
        return matches

    def create_dependency(self, artifact_id, group_id, version):
        name = self._get_name(artifact_id, group_id)
        try:
            is_valid_version(version)
            dependency = Dependency(name=name, version=version)
        except InvalidVersionString:
            dependency = Dependency(name=name, version=None)
        return dependency

    def _formated_dependencies(self, dependencies):
        for dependency in dependencies:
            dependency = self.create_dependency(
                artifact_id=dependency[1], group_id=dependency[0], version=dependency[2]
            )
            yield dependency

    def _extract_dependencies(self, dependencies_report: str):
        matches = re.findall(
            r"[\+\\]---\s+([^:\s]+)(?::([^:\s]+))?:([^:\s]+)",
            dependencies_report,
            re.MULTILINE,
        )
        return matches

    def _get_dependencies_from_subproject(self, subproject: str, env):
        dependencies_report = self._execute_gradlew_dependencies(subproject, env)
        dependencies = self._extract_dependencies(dependencies_report)
        return set(self._formated_dependencies(dependencies))

    def _get_project_dependencies(self, subprojects: List[str], env) -> Set[Dependency]:
        reported_dependencies = set()
        for subproject in subprojects:
            subproject_dependency = self._get_dependencies_from_subproject(
                subproject, env
            )
            reported_dependencies.update(subproject_dependency)
        return reported_dependencies

    def set_gradle_wrapper_path(self):
        system = (platform.system()).lower()
        if system in ["darwin", "linux"]:
            gradlew_file = self.root_path / "gradlew"
        elif system == "windows":
            gradlew_file = self.root_path / "gradlew.bat"
        return gradlew_file

    def _get_name(self, artifact_id, group_id):
        return f"{group_id}.{artifact_id}" if group_id else artifact_id
