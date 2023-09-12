import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.exceptions import StackNotFoundException
from cplighthouse.core.stack_identifiers import BuildInfoProvider


@dataclass
class AngularProject:
    name: str
    sourceRoot: Path = field(default_factory=Path)  # noqa

    @classmethod
    def factory_list(cls, path: Path) -> List["AngularProject"]:
        projects = []
        with path.open(encoding="UTF-8") as file:
            angular_json_dict = json.load(file)
        projects_object = angular_json_dict.get("projects", {})
        for project_name, project_dict in projects_object.items():
            project = cls.factory(path.parent, project_dict, project_name)
            projects.append(project)
        return projects

    @classmethod
    def factory(cls, angular_json_folder_path, project_dict, project_name):
        source_root_str = project_dict.get("sourceRoot", "")
        source_root = angular_json_folder_path / Path(source_root_str)
        project = cls(name=project_name, sourceRoot=source_root)
        return project


@dataclass
class AngularWorkspace(BuildInfoProvider):
    name: str
    path: Path
    projects: List[AngularProject]

    @classmethod
    def factory(cls, path: Path):
        projects = AngularProject.factory_list(path)
        name = projects[0].name
        angular_workspace = cls(name, path, projects)
        return angular_workspace

    def get_info(self) -> dict:
        angular_workspace_dict = {
            "source_folders": [project.sourceRoot for project in self.projects],
        }
        return angular_workspace_dict


class AngularNotFoundException(StackNotFoundException):
    pass


class AngularPackageJson(PackageJson):
    @classmethod
    def factory(cls, path: Path) -> PackageJson:
        package_json = super().factory(path)
        if package_json.has_dependency("angular"):
            return package_json
        raise AngularNotFoundException()
