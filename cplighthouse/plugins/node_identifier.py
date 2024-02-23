from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.npm import PackageJson
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    ProjectData,
    ProjectType,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class NodeIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    NAME, VERSION = "node", "*"
    PACKAGE_JSON = "package.json"
    EXTENSIONS = ["js", "mjs", "cjs"]
    NODE_DEPENDENCIES = [
        "socket.io",
        "puppeteer",
        "express",
        "hapi",
        "koa",
        "nestJS",
        "Total",
        "Sails.js",
        "LoopBack",
        "meteor",
        "adonisJS",
        "derbyJS",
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
        package_json = PackageJson.factory(path)
        if package_json is not None:
            for dependency in self.NODE_DEPENDENCIES:
                if package_json.has_dependency(dependency):
                    project = self.sets_project_data(package_json, path)
                    yield project
                break
