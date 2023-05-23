from pathlib import Path
from typing import List
from xml.dom.minidom import Element, Text, parseString

from cplighthouse.core.stack_identifiers import (
    Dependency,
    IdentifierPlugin,
    ProjectMetadata,
    ProjectType,
)


class ASPNetIdentifierPlugin(IdentifierPlugin):
    @staticmethod
    def get_project_type() -> ProjectType:
        return ProjectType(
            name="aspnet",
            version="^8",
            metadata_file_extensions=["csproj"],
            source_file_patterns=[
                "cs",
                "css",
                "htm",
                "html",
                "xhtml",
                "cshtml",
                "asp",
                "aspx",
            ],
        )

    def identify_specific_stack(self, folder: str) -> List[ProjectMetadata]:
        """
        iteratively identify ASP.NET core projects in a folder
        """
        projects_list = []
        folder_path = Path(folder)

        for path in folder_path.rglob("*.csproj"):
            csproj_content = path.read_text(encoding="UTF-8")
            metadata = ProjectMetadata(
                type=self.plugin_name,
                name=path.name,
                path=path,
                dependencies=self.extract_asp_net_dependencies(csproj_content),
                source_files=self.get_csproj_files(path),
            )
            projects_list.append(metadata)
        return projects_list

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

    def get_csproj_files(self, csproj_file: Path) -> List[Path]:
        """
        get the list of c# files in an ASP.NET Core project
        """
        csharp_files = []
        csproj_folder = csproj_file.parent
        for path in csproj_folder.rglob("*.cs"):
            csharp_files.append(path)
        return csharp_files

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
