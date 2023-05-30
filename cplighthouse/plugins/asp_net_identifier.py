from pathlib import Path
from typing import Generator, List
from xml.dom.minidom import Element, Text, parseString

from cplighthouse.core.stack_identifiers import (
    BuildInfoProvider,
    Dependency,
    FilesAndFoldersIdentifierPlugin,
    ProjectData,
    ProjectDataBuildProvider,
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


class CSProj(ProjectDataBuildProvider):
    def __init__(self, name: str, path: Path, source_folders: List[Path], content: str):
        dependencies = self.extract_asp_net_dependencies(content)
        super().__init__(
            name=name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

    def extract_asp_net_dependencies(self, csproj_content) -> List[Dependency]:
        packages = []
        document = parseString(csproj_content)
        for element in self.get_item_group_children(document):
            match element:
                case Element(localName="PackageReference"):
                    dependency = self.parse_package_reference_element(element)
                case Element(localName="Reference"):
                    dependency = self.parse_reference_element(element)
                case Element(localName="ProjectReference"):
                    dependency = self.parse_project_reference_element(element)
                case _:
                    continue
            packages.append(dependency)
        return packages

    def get_item_group_children(self, document):
        for item in document.documentElement.childNodes:
            if item.localName == "ItemGroup":
                for element in item.childNodes:
                    yield element

    def parse_project_reference_element(self, project_reference) -> Dependency:
        project_name = ""
        project_version = ""

        for element in project_reference.childNodes:
            match element:
                case Element(localName="Name"):
                    project_name = self.parse_project_reference_name_element(element)
                    break
        dependency = Dependency(name=project_name, version=project_version)
        return dependency

    def parse_project_reference_name_element(self, project_reference_name):
        reference_name = ""
        for text_element in project_reference_name.childNodes:
            match text_element:
                case Text():
                    reference_name = text_element.nodeValue
                    break
        return reference_name

    def parse_package_reference_element(self, package_reference) -> Dependency:
        dependency = Dependency(
            name=package_reference.getAttribute("Include"),
            version=package_reference.getAttribute("Version"),
        )
        return dependency

    def parse_reference_element(self, package_reference) -> Dependency:
        metadata = package_reference.getAttribute("Include")
        key_value_pairs = [item.strip() for item in metadata.split(",")]

        if len(key_value_pairs) == 1:
            package_name = key_value_pairs[0]
            package_version = ""
        else:
            package_name = key_value_pairs.pop(0)
            package_version = self.get_version_from_reference_metadata(key_value_pairs)

        dependency = Dependency(name=package_name, version=package_version)
        return dependency

    def get_version_from_reference_metadata(self, metadata_values):
        version_extraction_dict = {}
        for item in metadata_values:
            key, value = item.split("=")
            version_extraction_dict[key.lower()] = value
        package_version = version_extraction_dict.get("version", "")
        return package_version
