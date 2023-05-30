from collections import defaultdict
from json import JSONDecodeError
from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    FilesAndFoldersIdentifierPlugin,
    ProjectData,
    ProjectType,
)
from cplighthouse.plugins.angular.workspace import AngularWorkspace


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
