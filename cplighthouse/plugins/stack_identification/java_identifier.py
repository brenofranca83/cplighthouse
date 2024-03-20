from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.maven import Maven
from cplighthouse.core.plugins.stack_identifiers import (
    SimpleFilesAndFoldersIdentifierPlugin,
)


class JavaIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies Java projects."""

    NAME, VERSION = "java", ">=8"
    BUILD_DESCRIPTORS = ["pom.xml"]
    SOURCE_EXTENSIONS = ["java"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        pom_xml_content = path.read_text(encoding="UTF-8")
        build_object = Maven(
            path=path,
            source_folders=[path.parent],
            content=pom_xml_content,
        )
        yield build_object
