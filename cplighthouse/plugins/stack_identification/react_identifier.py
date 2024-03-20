from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.plugins.stack_identifiers import (
    BuildInfoProvider,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class ReactIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies React projects"""

    NAME, VERSION = "react", "^18.2.0"
    BUILD_DESCRIPTORS = ["package.json"]
    SOURCE_EXTENSIONS = ["js", "ts", "tsx", "jsx", "css"]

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
            dependencies=content.all_dependencies_list,
            source_folders=source_folders,
        )

        return project

    def load_metadata_object(
        self, path: Path
    ) -> Generator[BuildInfoProvider, None, None]:
        package_json = PackageJson.factory(path)
        if package_json is not None and package_json.has_dependency("react"):
            project = ReactIdentifierPlugin.sets_project_data(package_json, path)
            yield project
