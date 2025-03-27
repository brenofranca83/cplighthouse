from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.plugins.stack_identifiers import (
    SimpleFilesAndFoldersIdentifierPlugin,
)


class PythonIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """
    Identifies Python projects that contain
    a description file in toml format
    """

    NAME, VERSION = "python", "^3"
    BUILD_DESCRIPTORS = ["pyproject.toml"]
    SOURCE_EXTENSIONS = ["toml"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        pass
