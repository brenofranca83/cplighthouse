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
                if package_json_content.workspaces:
                    sources_path = package_json_content.workspaces
                    for i, source_path in enumerate(sources_path):
                        source_path = source_path.replace("*", "")
                        sources_path[i] = path.parent / source_path

                    project = ProjectData(
                        name=package_json_content.get_info()["name"],
                        path=path,
                        dependencies=package_json_content.get_dependency_list(),
                        source_folders=sources_path,
                    )
                else:
                    project = ProjectData(
                        name=package_json_content.get_info()["name"],
                        path=path,
                        dependencies=package_json_content.get_dependency_list(),
                        source_folders=[path.parent / "src"],
                    )
                yield project

        raise ReactNotFoundError()
