from pathlib import Path
from typing import List
from xml.dom.minidom import Element, Text, parseString

from cplighthouse.core.managers import MiddlewareDispatcher


def parse_asp_net_dependencies(csproj_content) -> List[dict]:
    packages = []
    document = parseString(csproj_content)
    for item in document.documentElement.childNodes:
        if item.localName == "ItemGroup":
            for element in item.childNodes:
                match element:
                    case Element(localName="PackageReference"):
                        package_dict = parse_package_reference_element(element)
                    case Element(localName="Reference"):
                        package_dict = parse_reference_element(element)
                    case Element(localName="ProjectReference"):
                        package_dict = parse_project_reference_element(element)
                    case _:
                        continue
                packages.append(package_dict)
    return packages


def parse_project_reference_element(project_reference):
    project_name = ""
    project_version = ""

    for element in project_reference.childNodes:
        match element:
            case Element(localName="Name"):
                project_name = parse_project_reference_name_element(element)
                break

    return {"name": project_name, "version": project_version}


def parse_project_reference_name_element(project_reference_name):
    reference_name = ""
    for text_element in project_reference_name.childNodes:
        match text_element:
            case Text():
                reference_name = text_element.nodeValue
                break
    return reference_name


def parse_package_reference_element(package_reference):
    result_dict = {
        "name": package_reference.getAttribute("Include"),
        "version": package_reference.getAttribute("Version"),
    }
    return result_dict


def parse_reference_element(package_reference):
    metadata = package_reference.getAttribute("Include")
    key_value_pairs = [item.strip() for item in metadata.split(",")]

    if len(key_value_pairs) == 1:
        package_name = key_value_pairs[0]
        package_version = ""
    else:
        package_name = key_value_pairs.pop(0)
        package_version = get_version_from_reference_metadata(key_value_pairs)

    result_dict = {"name": package_name, "version": package_version}
    return result_dict


def get_version_from_reference_metadata(metadata_values):
    version_extraction_dict = {}
    for item in metadata_values:
        key, value = item.split("=")
        version_extraction_dict[key.lower()] = value
    package_version = version_extraction_dict.get("version", "")
    return package_version


def detect_csproj(folder: str, dispatcher: MiddlewareDispatcher) -> List[dict]:
    """
    iteratively identify ASP.NET core projects in a folder
    """
    projects_list = []
    folder_path = Path(folder)

    for path in folder_path.rglob("*.csproj"):
        project = {
            "type": "asp_net",
            "name": path.name,
            "path": path,
            "dependencies": [],
            "file_list": [],
        }
        projects_list.append(project)
        with open(path, "r", encoding="UTF-8") as file:
            csproj_content = file.read()
        project["dependencies"] = parse_asp_net_dependencies(csproj_content)
        project["file_list"] = get_csproj_files(path)
        dispatcher.project_identified(project)
    return projects_list


detect_csproj.project_type = "asp_net"


def get_csproj_files(csproj_file: Path) -> List[Path]:
    """
    get the list of c# files in an ASP.NET Core project
    """
    csharp_files = []
    csproj_folder = csproj_file.parent
    for path in csproj_folder.rglob("*.cs"):
        csharp_files.append(path)
    return csharp_files
