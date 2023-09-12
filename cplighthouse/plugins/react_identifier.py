from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.exceptions import StackNotFoundException
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ReactNotFoundException(StackNotFoundException):
    pass


class ReactIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies React projects"""

    NAME, VERSION = "react", "^18.2.0"
    PACKAGE_JSON = "package.json"
    EXTENSIONS = ["js", "ts", "tsx", "jsx", "css"]

    @staticmethod
    def sets_source_folders(
        package_json_path: Path, sources_relative_path: list[str]
    ) -> list:
        sources_absolute_path = [
            package_json_path.parent / source_path.replace("*", "")
            for source_path in sources_relative_path
        ]

        return sources_absolute_path

    @staticmethod
    def sets_project_data(content: PackageJson, path: Path) -> ProjectData:
        source_folders = [path.parent]

        if content.workspaces:
            sources_path = content.workspaces
            source_folders = ReactIdentifierPlugin.sets_source_folders(
                path, sources_path
            )

        elif (path.parent / "src").exists():
            source_folders = [path.parent / "src"]

        project = ProjectData(
            name=content.name,
            path=path,
            dependencies=content.get_dependency_list(),
            source_folders=source_folders,
        )

        return project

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
        if path.name == self.PACKAGE_JSON:
            package_json_content = PackageJson.factory(path)
            if package_json_content.has_dependency("react"):
                project = ReactIdentifierPlugin.sets_project_data(
                    package_json_content, path
                )
                yield project

        raise ReactNotFoundException()
