import platform
import re
from typing import List, Set

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.base_cmd import (
    ReadAndExecutionPermission,
    run_sub_process,
)
from cplighthouse.core.version_util import (
    InvalidVersionString,
    is_valid_version,
    parse_version_string,
)


class UnableToReadGradleVersionFromProperties(CPLightHouseException):
    pass


class UnableToReadProjectNameFromProjectTaskOutput(CPLightHouseException):
    pass


class GradleWrapperPropertiesFileNotFound(CPLightHouseException):
    pass


class GradlewRunner:
    def __init__(self, java_env, project_path):
        self._java_env = java_env
        self._root_path = project_path
        self._gradlew_path = self._set_gradle_wrapper_path()

    @property
    def runtime_jdk(self):
        return self._java_env["JAVA_HOME"]

    def execute_gradlew_task(self, task: str, subproject=None):
        command = [
            f"{self._gradlew_path}",
            "-p",
            f"{self._root_path}",
            f"{subproject}:{task}" if subproject else f"{task}",
        ]
        with ReadAndExecutionPermission(self._gradlew_path):
            task_output = run_sub_process(command, env=self._java_env)
        return task_output

    def execute_gradlew_dependencies(self, subproject: str) -> str:
        gradlew_projects_dependencies = self.execute_gradlew_task(
            task="dependencies", subproject=subproject
        )
        return gradlew_projects_dependencies

    def execute_gradlew_projects(self) -> str:
        gradlew_projects_output = self.execute_gradlew_task(task="projects")
        return gradlew_projects_output

    def _set_gradle_wrapper_path(self):
        system = (platform.system()).lower()
        if system in ["darwin", "linux"]:
            gradlew_file = self._root_path / "gradlew"
        elif system == "windows":
            gradlew_file = self._root_path / "gradlew.bat"
        return gradlew_file


def parse_gradle_version_from_distribution(distribution_url):
    url = distribution_url.split("=")[-1]
    distribution = url.split("/")[-1]
    version = distribution.split("-")[1]
    return version


def extract_gradle_version_from_distribution_url(distribution_url):
    try:
        version = parse_gradle_version_from_distribution(distribution_url)
        return parse_version_string(version)

    except IndexError as exc:
        raise UnableToReadGradleVersionFromProperties(
            f"""Unable to parse Gradle version from distribution on properties file:
            {distribution_url} has no explicit version specified"""
        ) from exc
    except InvalidVersionString as exc:
        raise UnableToReadGradleVersionFromProperties(
            f"Unable to parse Gradle version from distribution on properties file: {exc}"
        ) from exc


def get_gradle_version(root_path) -> str:
    properties_file = root_path / "gradle" / "wrapper" / "gradle-wrapper.properties"
    try:
        with open(properties_file, "r", encoding="UTF-8") as file:
            for line in file:
                if line.startswith("distributionUrl"):
                    gradle_version = extract_gradle_version_from_distribution_url(
                        distribution_url=line
                    )
                    return gradle_version
            raise UnableToReadGradleVersionFromProperties(
                "Gradle distribution was not found on properties file"
            )

    except FileNotFoundError as exc:
        raise GradleWrapperPropertiesFileNotFound(exc) from exc


def extract_project_name(project_report: str):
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


def extract_subprojects(project_report: str):
    matches = re.findall(
        r"[\+\\]---\s+project\s+':([^']+)'", project_report.lower(), re.MULTILINE
    )
    matches.append("")  # add the root project to the subprojects list
    return matches


def extract_project_and_subprojects_names(gradlew_runner):
    project_report = gradlew_runner.execute_gradlew_projects()
    project_name = extract_project_name(project_report)
    subprojects = extract_subprojects(project_report)
    return project_name, subprojects


def create_dependency(artifact_id, group_id, version):
    name = get_name(artifact_id, group_id)
    if is_valid_version(version):
        dependency = Dependency(name=name, version=version)
    else:
        dependency = Dependency(name=name, version=None)
    return dependency


def formated_dependencies(dependencies):
    for dependency in dependencies:
        dependency = create_dependency(
            artifact_id=dependency[1], group_id=dependency[0], version=dependency[2]
        )
        yield dependency


def extract_dependencies(dependencies_report: str):
    matches = re.findall(
        r"[\+\\]---\s+([^:\s]+)(?::([^:\s]+))?:([^:\s]+)",
        dependencies_report,
        re.MULTILINE,
    )
    return matches


def get_dependencies_from_subproject(subproject: str, gradlew_runner):
    dependencies_report = gradlew_runner.execute_gradlew_dependencies(subproject)
    dependencies = extract_dependencies(dependencies_report)
    return set(formated_dependencies(dependencies))


def get_project_dependencies(subprojects: List[str], gradlew_runner) -> Set[Dependency]:
    reported_dependencies = set()
    for subproject in subprojects:
        subproject_dependency = get_dependencies_from_subproject(
            subproject, gradlew_runner
        )
        reported_dependencies.update(subproject_dependency)
    return reported_dependencies


def get_name(artifact_id, group_id):
    return f"{group_id}.{artifact_id}" if group_id else artifact_id
