from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.maven import Maven
from cplighthouse.core.stack_identifiers import (
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class JavaIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies Java projects."""

    NAME, VERSION = "java", ">=8"
    POM_XML = "pom.xml"
    SOURCE_EXTENSIONS = [
        "java",
    ]

    def get_project_type(self) -> ProjectType:
        return ProjectType(
            name=self.NAME,
            version=self.VERSION,
            metadata_file_names=[self.POM_XML],
            source_file_extensions=self.SOURCE_EXTENSIONS,
        )

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        pom_xml_content = path.read_text(encoding="UTF-8")
        build_object = Maven(
            path=path,
            source_folders=[path.parent],
            content=pom_xml_content,
        )
        yield build_object
