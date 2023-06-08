from pathlib import Path
from typing import Generator

from cplighthouse.core.stack_identifiers import (
    Dependency,
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ExampleIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    def get_project_type(self) -> ProjectType:
        return ProjectType(
            name="example",  # (1)
            version="1.0.0",  # (2)
            metadata_file_names=["example.txt"],  # (3)
            source_file_extensions=["txt"],  # (4)
        )

    # (1)
    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        # content = path.read_text(encoding="UTF-8") (2)
        # your code here to find dependencies and source folders
        junit_dependency = Dependency(name="junit", version="4.12")  # (3)
        metadata_file = path
        src_folder = path.parent
        project = ProjectData(  # (4)
            name="example",
            path=metadata_file,
            dependencies=[junit_dependency],
            source_folders=[src_folder],
        )
        yield project  # (5)
