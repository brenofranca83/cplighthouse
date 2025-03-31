from test.angular_fixtures import make_angular_project_with_13_src_files
from test.asp_net_fixtures import (
    make_asp_net_project_with_3_cs_files_and_package_reference_csproj,
)
from test.base_fixtures import create_test_data_folder
from test.node_fixtures import (
    make_node_project_with_6_src_files,
    make_project_with_next_dependency,
)
from test.python_fixtures import make_python_project_with_8_src_files
from test.react_fixtures import make_react_project_with_7_src_files


def create_simple_project_in_folder(project: str, folder: str = None):
    """
    Creates a project in a given folder
    """
    result_folder = None
    project_folder = create_test_data_folder(folder)
    match project:
        case "aspnet":
            result_folder = (
                make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
                    project_folder
                )
            )
        case "angular":
            result_folder = make_angular_project_with_13_src_files(project_folder)
        case "react":
            result_folder = make_react_project_with_7_src_files(project_folder)
        case "node":
            result_folder = make_node_project_with_6_src_files(project_folder)
        case "next":
            result_folder = make_project_with_next_dependency(project_folder)
        case "python":
            result_folder = make_python_project_with_8_src_files(project_folder)
    return result_folder
