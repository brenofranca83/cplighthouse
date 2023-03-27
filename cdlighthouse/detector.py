from pathlib import Path
from typing import List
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


def identify_stacks(folder: str) -> list:
    """
    identify tech stacks that exist in a folder or any sub-folder
    """
    stack_identifiers = get_plugins_for_stack_identification()
    stack_list = []
    for identifier_function in stack_identifiers:
        stack_list += identifier_function(folder)
    return stack_list


def detect_csproj(folder: str) -> List[dict]:
    """
    iteratively detect ASP.NET core tech stacks in a folder
    """
    folder_path = Path(folder)
    stack_list = []
    for path in folder_path.glob("**/*"):
        if is_csproj_file(path):
            stack = {
                "type": "asp_net",
                "name": path.name,
                "path": path,
                "dependencies": [],
                "file_list": [],
            }
            stack_list.append(stack)
            with open(path, "r", encoding="UTF-8") as file:
                csproj_content = file.read()
            stack["dependencies"] = parse_asp_net_dependencies(csproj_content)
            stack["file_list"] = get_csproj_files(path)
    return stack_list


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
