from collections import defaultdict
from contextlib import nullcontext
from pathlib import Path
from typing import Callable, List, Tuple
from xml.dom.minidom import Element, Text, parseString


def is_csproj_file(path: Path) -> bool:
    return path.is_file() and path.suffix == ".csproj"


def is_csharp_file(path: Path) -> bool:
    return path.is_file() and path.suffix == ".cs"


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


def get_plugins_for_stack_identification() -> list:
    """
    get the list of plugins that can identify tech stacks
    """
    return [detect_csproj]


def identify_stacks(
    folder: str,
    custom_context_manager=None,
    callbacks: Tuple[Callable, Callable, Callable, Callable, Callable] = (
        None,
        None,
        None,
        None,
        None,
    ),
    callback_resources=None,
) -> dict:
    """
    identify tech stacks that exist in a folder structure
    """
    stacks_dict = defaultdict(list)
    (
        callback_stack_identification_start,
        callback_stack_identification_end,
        callback_project_identification_start,
        callback_start,
        callback_end,
    ) = callbacks

    if custom_context_manager is None:
        custom_context_manager = nullcontext()

    stack_identifiers = get_plugins_for_stack_identification()
    with custom_context_manager as manager_obj:
        if callback_start is not None:
            callback_start(manager_obj, callback_resources)

        for identifier_function in stack_identifiers:
            if callback_stack_identification_start is not None:
                callback_stack_identification_start(
                    manager_obj, identifier_function, callback_resources
                )

            tech_stack_projects = identifier_function(
                folder,
                context_obj=manager_obj,
                project_identification_started_callback=callback_project_identification_start,
                callback_resources=callback_resources,
            )
            stacks_dict[identifier_function.project_type].extend(tech_stack_projects)

            if callback_stack_identification_end is not None:
                callback_stack_identification_end(
                    manager_obj, identifier_function, callback_resources
                )
        if callback_end is not None:
            callback_end(manager_obj, callback_resources)
    return stacks_dict


def detect_csproj(
    folder: str,
    context_obj=None,
    project_identification_started_callback=None,
    callback_resources=None,
) -> List[dict]:
    """
    iteratively identify ASP.NET core projects in a folder
    """
    projects_list = []
    folder_path = Path(folder)

    for path in folder_path.glob("**/*"):
        if is_csproj_file(path):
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
            if project_identification_started_callback is not None:
                project_identification_started_callback(
                    context_obj, project, callback_resources
                )
    return projects_list


detect_csproj.project_type = "asp_net"


def get_csproj_files(csproj_file: Path) -> List[Path]:
    """
    get the list of c# files in an ASP.NET Core project
    """
    csharp_files = []
    csproj_folder = csproj_file.parent
    for path in csproj_folder.glob("**/*"):
        if is_csharp_file(path):
            csharp_files.append(path)
    return csharp_files
