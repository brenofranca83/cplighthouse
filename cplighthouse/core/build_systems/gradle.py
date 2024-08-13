import platform
import re
import subprocess
from pathlib import Path
from typing import List

from cplighthouse.core.stack_identifiers import Dependency, ProjectDataBuildProvider


class Gradle(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path]):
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

        command = [f"{gradlew_file}", "-p", f"{root_folder}", "projects"]
        return command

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
