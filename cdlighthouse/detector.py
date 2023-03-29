from collections import defaultdict
from contextlib import nullcontext
from pathlib import Path
from typing import Callable, List, Tuple
from xml.dom.minidom import parseString


def is_csproj_file(path: Path) -> bool:
    return path.is_file() and path.suffix == ".csproj"


def is_csharp_file(path: Path) -> bool:
    return path.is_file() and path.suffix == ".cs"


def parse_asp_net_dependencies(csproj_content) -> List[str]:
    document = parseString(csproj_content)
    packages = []
    for item in document.documentElement.childNodes:
        if item.localName == "ItemGroup":
            for package in item.childNodes:
                if package.localName == "PackageReference":
                    packages.append(package.getAttribute("Include"))
    return packages


def get_plugins_for_stack_identification() -> list:
    """
    get the list of plugins that can identify tech stacks
    """
    return [detect_csproj]


def identify_stacks(
    folder: str,
    custom_context_manager=None,
    callbacks: Tuple[Callable, Callable, Callable, Callable] = (None, None, None, None),
):
    """
    identify tech stacks that exist in a folder structure
    """
    stacks_dict = defaultdict(list)
    (
        callback_stack_identification_started,
        callback_project_identification_started,
        callback_start,
        callback_end,
    ) = callbacks

    if custom_context_manager is None:
        custom_context_manager = nullcontext()

    stack_identifiers = get_plugins_for_stack_identification()
    with custom_context_manager as manager:
        if callback_start is not None:
            callback_start(manager)

        for identifier_function in stack_identifiers:
            if callback_stack_identification_started is not None:
                callback_stack_identification_started(manager, identifier_function)
            tech_stack_projects = identifier_function(
                folder,
                context_obj=manager,
                project_identification_started_callback=callback_project_identification_started,
            )
            stacks_dict[identifier_function.project_type].extend(tech_stack_projects)

        if callback_end is not None:
            callback_end(manager)
    return stacks_dict


def detect_csproj(
    folder: str, context_obj=None, project_identification_started_callback=None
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
                project_identification_started_callback(context_obj, project)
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
