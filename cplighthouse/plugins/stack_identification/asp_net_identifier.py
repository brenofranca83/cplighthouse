from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.msbuild import CSProj
from cplighthouse.core.plugins.stack_identifiers import (
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ASPNetIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies ASPNet projects"""

    NAME, VERSION = "aspnet", "^8"
    BUILD_DESCRIPTORS_EXTENSIONS = ["csproj"]
    SOURCE_EXTENSIONS = [
        "cs",
        "css",
        "htm",
        "html",
        "xhtml",
        "cshtml",
        "asp",
        "aspx",
    ]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        csproj_content = path.read_text(encoding="UTF-8")
        build_object = CSProj(
            name=path.name,
            path=path,
            source_folders=[path.parent],
            content=csproj_content,
        )
        yield build_object
