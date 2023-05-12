from test.asp_net_fixtures import (
    make_asp_net_project_with_3_cs_files_and_package_reference_csproj,
)
from test.base_fixtures import create_test_data_folder


def create_simple_project_in_folder(project: str, folder: str = None):
    """
    Creates a project in a given folder
    """
    result_folder = None
    project_folder = create_test_data_folder(folder)
    if project == "asp_net":
        pass
    match project:
        case "asp_net":
            result_folder = (
                make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
                    project_folder
                )
            )
        case _:
            raise ValueError(f"Unknown project type: {project}")
    return result_folder
