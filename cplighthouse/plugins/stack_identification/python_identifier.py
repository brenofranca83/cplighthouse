from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.toml import Toml
from cplighthouse.core.plugins.stack_identifiers import (
    SimpleFilesAndFoldersIdentifierPlugin,
)


class PythonIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """
    Identifies Python projects that contain
    a description file in toml format
    """

    NAME, VERSION = "python", "^3"
    BUILD_DESCRIPTORS_EXTENSIONS = ["toml"]
    SOURCE_EXTENSIONS = ["py"]

    def sets_project_data(self, toml_content: Toml, path: Path) -> ProjectData:
        source_folders = [path.parent]

        project = ProjectData(
            name=toml_content.name,
            path=path,
            dependencies=toml_content.all_dependencies_list,
            source_folders=source_folders,
        )
        return project

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        toml = Toml.factory(path)
        if toml is not None:
            if toml.requires_python():
                project = self.sets_project_data(toml_content=toml, path=path)
                yield project
