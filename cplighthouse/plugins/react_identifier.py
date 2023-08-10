from pathlib import Path
from typing import Generator

from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ReactIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies React projects"""

    NAME, VERSION = "react", "^18.2.0"
    PACKAGE_JSON = "package.json"
    EXTENSIONS = ["js", "ts", "tsx", "jsx", "css"]

    def get_project_type(self) -> ProjectType:
        return ProjectType(
            name=self.NAME,
            version=self.VERSION,
            metadata_file_names=[self.PACKAGE_JSON],
            source_file_extensions=self.EXTENSIONS,
        )

    def load_metadata_object(
        self, path: Path
    ) -> Generator[BuildInfoProvider | ProjectData, None, None]:
        pass
