import json
from collections import defaultdict
from dataclasses import dataclass, field
from json import JSONDecodeError
from pathlib import Path
from typing import Generator, List

from cplighthouse.core.build_systems.package_json import PackageJson
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    FilesAndFoldersIdentifierPlugin,
    ProjectData,
    ProjectType,
)

PATHS_TO_AVOID = ["node_modules", ".git", ".angular"]
SOURCE_EXTENSIONS = [".ts", ".js", ".html", ".css"]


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


class AngularIdentifierPlugin(FilesAndFoldersIdentifierPlugin):
    NAME, VERSION = "angular", ">=6,^16"
    PACKAGE_JSON, ANGULAR_JSON = "package.json", "angular.json"
    EXTENSIONS = ["ts", "css", "html"]

    def __init__(self):
        super().__init__()
        self.projects = defaultdict(dict)

    @staticmethod
    def get_project_type() -> ProjectType:
        cls = AngularIdentifierPlugin
        return ProjectType(
            name=cls.NAME,
            version=cls.VERSION,
            metadata_file_names=[cls.PACKAGE_JSON, cls.ANGULAR_JSON],
            source_file_extensions=cls.EXTENSIONS,
        )

    def get_projects_from_metadata(
        self, metadata_object: BuildInfoProvider
    ) -> Generator[ProjectData, None, None]:
        project_root_folder = metadata_object.get_id()
        project_dict = self.projects[project_root_folder]
        metadata_object.update_info(project_dict)
        try:
            project = ProjectData(**project_dict)
            yield project
        except TypeError:
            pass

    def load_metadata_object(self, path: Path) -> BuildInfoProvider | None:
        try:
            if path.name == self.PACKAGE_JSON:
                metadata_object = self.load_angular_package_json(path)
            else:
                metadata_object = AngularWorkspace.factory(path)
        except (JSONDecodeError, KeyError):
            metadata_object = None
        return metadata_object

    def load_angular_package_json(self, path) -> PackageJson | None:
        result = None
        package_json = PackageJson.factory(path)
        if package_json.has_dependency(self.NAME):
            result = package_json
        return result
