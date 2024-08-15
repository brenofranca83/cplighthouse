from collections import defaultdict
from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.plugins.stack_identifiers import (
    BuildInfoProvider,
    FilesAndFoldersIdentifierPlugin,
)
from cplighthouse.plugins.stack_identification.angular.workspace import (
    AngularPackageJson,
    AngularWorkspace,
)


class AngularIdentifierPlugin(FilesAndFoldersIdentifierPlugin):
    """Identifies Angular projects"""

    NAME, VERSION = "angular", ">=6,^16"
    BUILD_DESCRIPTORS = ["package.json", "angular.json"]
    SOURCE_EXTENSIONS = ["ts", "css", "html"]

    def __init__(self):
        super().__init__()
        self.projects = defaultdict(dict)
        self.PACKAGE_JSON, self.ANGULAR_JSON = self.BUILD_DESCRIPTORS

    def get_projects_from_metadata(
        self, metadata_object: BuildInfoProvider
    ) -> Generator[ProjectData, None, None]:
        project_root_folder = metadata_object.get_id()
        project_dict = self.projects[project_root_folder]
        metadata_object.update_info(project_dict)
        if project := ProjectData.factory(project_dict):
            yield project

    def load_metadata_object(
        self, path: Path
    ) -> Generator[BuildInfoProvider, None, None]:
        if path.name == self.PACKAGE_JSON:
            if metadata_object := AngularPackageJson.factory(path):
                yield metadata_object

        if path.name == self.ANGULAR_JSON:
            if metadata_object := AngularWorkspace.factory(path):
                yield metadata_object
