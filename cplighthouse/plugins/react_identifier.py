from collections import defaultdict
from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ReactNotFoundError(Exception):
    pass


class ReactIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies React projects"""

    NAME, VERSION = "react", "^18.2.0"
    PACKAGE_JSON = "package.json"
    EXTENSIONS = ["js", "ts", "tsx", "jsx", "css"]

    def __init__(self):
        super().__init__()
        self.projects = defaultdict(dict)

    def get_project_type(self) -> ProjectType:
        return ProjectType(
            name=self.NAME,
            version=self.VERSION,
            metadata_file_names=[self.PACKAGE_JSON],
            source_file_extensions=self.EXTENSIONS,
        )

    def load_metadata_object(
        self, path: Path
    ) -> Generator[BuildInfoProvider, None, None]:
        package_json_content = PackageJson.factory(path)
        if package_json_content.has_dependency("react"):
            project = ProjectData(
                name="example",
                path=path,
                dependencies=[package_json_content.get_dependency_list],
                source_folders=[path.parent],
            )
            yield project

        raise ReactNotFoundError()
