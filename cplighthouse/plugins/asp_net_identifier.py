from pathlib import Path
from typing import Generator

from cplighthouse.core.build_systems.msbuild import CSProj
from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    FilesAndFoldersIdentifierPlugin,
    ProjectData,
    ProjectType,
)


class ASPNetIdentifierPlugin(FilesAndFoldersIdentifierPlugin):
    NAME, VERSION = "aspnet", "^8"
    METADATA_EXTENSIONS = ["csproj"]
    SOURCE_EXTENSIONS = [
        "cs",
        "css",
        "htm",
        "html",
        "xhtml",
        "cshtml",
        "asp",
        "aspx",
    ]

    @staticmethod
    def get_project_type() -> ProjectType:
        cls = ASPNetIdentifierPlugin
        return ProjectType(
            name=cls.NAME,
            version=cls.VERSION,
            metadata_file_extensions=cls.METADATA_EXTENSIONS,
            source_file_extensions=cls.SOURCE_EXTENSIONS,
        )

    def load_metadata_object(self, path: Path) -> BuildInfoProvider | None:
        csproj_content = path.read_text(encoding="UTF-8")
        try:
            build_object = CSProj(
                name=path.name,
                path=path,
                source_folders=[path.parent],
                content=csproj_content,
            )
        except Exception:
            build_object = None
        return build_object

    def get_projects_from_metadata(
        self, metadata_object: BuildInfoProvider
    ) -> Generator[ProjectData, None, None]:
        try:
            project = ProjectData(**metadata_object.get_info())
            yield project
        except TypeError:
            pass
