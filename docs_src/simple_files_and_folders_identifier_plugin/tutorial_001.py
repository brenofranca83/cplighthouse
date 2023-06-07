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
            name="example",
            version="1.0.0",
            metadata_file_names=["example.txt"],
            source_file_extensions=["txt"],
        )

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        # your code here to
        # find dependencies and source folders
        junit_dependency = Dependency(name="junit", version="4.12")
        metadata_file = path
        src_folder = path.parent
        project = ProjectData(
            name="example",
            path=metadata_file,
            dependencies=[junit_dependency],
            source_folders=[src_folder],
        )
        yield project
