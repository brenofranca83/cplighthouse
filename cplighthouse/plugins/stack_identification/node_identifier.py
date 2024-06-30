from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.plugins.stack_identifiers import (
    BuildInfoProvider,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class NodeIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """
    Identifies Node projects
    """

    NAME, VERSION = "node", "*"
    BUILD_DESCRIPTORS = ["package.json"]
    SOURCE_EXTENSIONS = ["js", "ts", "mjs", "cjs"]
    NODE_DEPENDENCIES = [
        "puppeteer",
        "express",
        "hapi",
        "koa",
        "nestjs",
        "loopback",
        "adonisjs",
        "next",
    ]

    def sets_source_folders(
        self, package_json_path: Path, sources_relative_path: list[str]
    ) -> list:
        sources_absolute_path = [
            package_json_path.parent / source_path.replace("*", "")
            for source_path in sources_relative_path
        ]

        return sources_absolute_path

    def sets_project_data(self, content: PackageJson, path: Path) -> ProjectData:
        source_folders = [path.parent]

        if content.workspaces:
            sources_path = content.workspaces
            source_folders = self.sets_source_folders(path, sources_path)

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
    ) -> Generator[BuildInfoProvider | ProjectData, None, None]:
        package_json = PackageJson.factory(path)
        if package_json is not None:
            for dependency in self.NODE_DEPENDENCIES:
                if package_json.has_dependency(dependency):
                    project = self.sets_project_data(package_json, path)
                    yield project
                    break
