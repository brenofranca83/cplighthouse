import signal
import socket
import subprocess
import zipfile
from pathlib import Path

import pytest

from cplighthouse.git_parameter import GitProgressHandler

from .angular_fixtures import (
    get_angular_identifier,
    make_2_angular_projects_with_26_src_files,
    make_angular_project_with_13_src_files,
    make_angular_project_with_node_modules,
    make_generic_project_with_15_files,
    make_generic_project_with_node_modules,
    make_malformed_example,
    make_rxjs_dependency,
)
from .asp_net_fixtures import (
    get_asp_net_identifier,
    make_another_project_dependency,
    make_asp_net_core_dependency,
    make_asp_net_project_with_3_cs_files_and_package_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_project_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_reference_csproj,
    make_ckeditor_dependency,
    make_csharp_dependency,
    make_simple_asp_net_project_with_3_nested_cs_files,
)
from .base_fixtures import (
    create_fixture_data_folder,
    create_project,
    make_filepath_str,
    remove_fixture_data_folder,
)
from .java_fixtures import (
    get_java_identifier,
    make_junit_dependency,
    make_lombok_dependency,
    make_maven_project,
    make_maven_simple_test_project_with_one_tc,
)
from .node_fixtures import (
    get_node_identifier,
    make_2_node_projects_with_12_src_files,
    make_express_socket_puppeteer_dependency,
    make_hapi_koa_nestjs_dependency,
    make_loopback_meteor_adonisjs_dependency,
    make_node_project_with_6_src_files,
    make_node_project_with_a_real_package_json,
    make_node_project_with_node_modules,
    make_node_project_with_source_file_in_packages,
    make_node_project_with_source_files_in_the_root_path,
)
from .react_fixtures import (
    get_react_identifier,
    make_2_react_projects_with_14_src_files,
    make_react_project_with_7_src_files,
    make_react_project_with_node_modules,
    make_react_project_with_source_file_in_packages,
    make_react_project_with_source_files_in_the_root_path,
    make_web_vitals_dependency,
)
from .test_jinja.jinja_fixtures import (
    project_metadata_with_1_project,
    project_metadata_with_2_project,
    project_metadata_with_2_projects_with_the_same_name,
    project_metadata_with_2_stacks,
    project_metadata_with_2_stacks_and_nested_projects,
    project_metadata_with_3_stacks,
)


@pytest.fixture
def data_folder_fixture():
    fixture_data_folder = create_fixture_data_folder()
    yield fixture_data_folder
    remove_fixture_data_folder()


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_package_reference_fixture(
    data_folder_fixture,
):
    project_path = make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def asp_net_project_and_package_reference_path_str_fixture(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
):
    project_path = str(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture
    )
    yield project_path


@pytest.fixture
def simple_asp_net_project_with_3_nested_cs_files_fixture(data_folder_fixture):
    project_path = make_simple_asp_net_project_with_3_nested_cs_files(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_reference_fixture(data_folder_fixture):
    project_path = make_asp_net_project_with_3_cs_files_and_reference_csproj(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_project_reference_fixture(
    data_folder_fixture,
):
    project_path = make_asp_net_project_with_3_cs_files_and_project_reference_csproj(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def json_output_tc_detection_path_fixture(data_folder_fixture):
    yield from make_filepath_str(data_folder_fixture, "cplighthouse_tc_data.json")


@pytest.fixture
def json_output_file_path_fixture(data_folder_fixture):
    yield from make_filepath_str(data_folder_fixture, "cp_light_house_report.json")


@pytest.fixture
def asp_net_identifier():
    return get_asp_net_identifier()


@pytest.fixture
def angular_identifier():
    return get_angular_identifier()


@pytest.fixture
def java_identifier():
    return get_java_identifier()


@pytest.fixture
def react_identifier():
    return get_react_identifier()


@pytest.fixture
def react_project_with_7_src_files_fixture(data_folder_fixture):
    project_path = make_react_project_with_7_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def two_react_project_with_14_src_files_fixture(data_folder_fixture):
    project_path = make_2_react_projects_with_14_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def react_project_with_node_modules_fixture(data_folder_fixture):
    project_path = make_react_project_with_node_modules(data_folder_fixture)
    yield project_path


@pytest.fixture
def react_project_with_source_files_in_packages(data_folder_fixture):
    project_path = make_react_project_with_source_file_in_packages(data_folder_fixture)
    yield project_path


@pytest.fixture
def react_project_with_source_files_in_the_root_path(data_folder_fixture):
    project_path = make_react_project_with_source_files_in_the_root_path(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def web_vitals_dependency_fixture():
    dependency = make_web_vitals_dependency()
    yield dependency


@pytest.fixture
def node_identifier():
    return get_node_identifier()


@pytest.fixture
def node_project_with_6_src_files_fixture(data_folder_fixture):
    project_path = make_node_project_with_6_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def two_node_project_with_12_src_files_fixture(data_folder_fixture):
    project_path = make_2_node_projects_with_12_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def node_project_with_a_real_package_json(data_folder_fixture):
    project_path = make_node_project_with_a_real_package_json(data_folder_fixture)
    yield project_path


@pytest.fixture
def node_project_with_node_modules_fixture(data_folder_fixture):
    project_path = make_node_project_with_node_modules(data_folder_fixture)
    yield project_path


@pytest.fixture
def node_project_with_source_files_in_packages(data_folder_fixture):
    project_path = make_node_project_with_source_file_in_packages(data_folder_fixture)
    yield project_path


@pytest.fixture
def node_project_with_source_files_in_the_root_path(data_folder_fixture):
    project_path = make_node_project_with_source_files_in_the_root_path(
        data_folder_fixture
    )
    yield project_path


@pytest.fixture
def express_socket_puppeteer_dependency_fixture():
    dependency = make_express_socket_puppeteer_dependency()
    yield dependency


@pytest.fixture
def hapi_koa_nestjs_dependency_fixture():
    dependency = make_hapi_koa_nestjs_dependency()
    yield dependency


@pytest.fixture
def loopback_meteor_adonisjs_dependency_fixture():
    dependency = make_loopback_meteor_adonisjs_dependency()
    yield dependency


@pytest.fixture
def angular_project_with_13_src_files_fixture(data_folder_fixture):
    project_path = make_angular_project_with_13_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def two_angular_project_with_26_src_files_fixture(data_folder_fixture):
    project_path = make_2_angular_projects_with_26_src_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def angular_project_with_node_modules_fixture(data_folder_fixture):
    project_path = make_angular_project_with_node_modules(data_folder_fixture)
    yield project_path


@pytest.fixture
def other_framework_project_fixture(data_folder_fixture):
    project_path = make_generic_project_with_15_files(data_folder_fixture)
    yield project_path


@pytest.fixture
def other_framework_project_with_node_modules_fixture(data_folder_fixture):
    project_path = make_generic_project_with_node_modules(data_folder_fixture)
    yield project_path


@pytest.fixture
def malformed_package_json_fixture(data_folder_fixture):
    project_path = make_malformed_example(data_folder_fixture)
    yield project_path


@pytest.fixture
def rxjs_dependency_fixture():
    dependency = make_rxjs_dependency()
    yield dependency


@pytest.fixture
def asp_net_core_dependency_fixture():
    dependency = make_asp_net_core_dependency()
    yield dependency


@pytest.fixture
def csharp_dependency_fixture():
    dependency = make_csharp_dependency()
    yield dependency


@pytest.fixture
def ckeditor_dependency_fixture():
    dependency = make_ckeditor_dependency()
    yield dependency


@pytest.fixture
def another_project_fixture():
    dependency = make_another_project_dependency()
    yield dependency


@pytest.fixture
def project_builder(data_folder_fixture):
    def build_project(project_files):
        return create_project(data_folder_fixture, project_files)

    yield build_project


@pytest.fixture
def java_project_fixture(data_folder_fixture):
    project_path = make_maven_project(data_folder_fixture)
    yield project_path


@pytest.fixture
def java_test_project_with_one_tc_fixture(data_folder_fixture):
    project_path = make_maven_simple_test_project_with_one_tc(data_folder_fixture)
    yield str(project_path)


@pytest.fixture
def jinja_project_metadata_with_1_project_fixture():
    return project_metadata_with_1_project


@pytest.fixture
def jinja_project_metadata_with_2_projects_with_the_same_name_fixture():
    return project_metadata_with_2_projects_with_the_same_name


@pytest.fixture
def jinja_project_metadata_with_nested_projects_fixture():
    return project_metadata_with_2_project


@pytest.fixture
def jinja_project_metadata_with_2_stacks_fixture():
    return project_metadata_with_2_stacks


@pytest.fixture
def jinja_project_metadata_with_2_stacks_and_projects_fixture():
    return project_metadata_with_2_stacks_and_nested_projects


@pytest.fixture
def jinja_project_metadata_with_3_stacks_fixture():
    return project_metadata_with_3_stacks


@pytest.fixture
def lombok_dependency_fixture():
    dependency = make_lombok_dependency()
    yield dependency


@pytest.fixture
def junit_dependency_fixture():
    dependency = make_junit_dependency()
    yield dependency


@pytest.fixture
def make_git_repo(tmp_path: Path):
    def _make_git_repo(repo_name: str):
        extract_path = tmp_path / "repository"
        extract_path.mkdir()
        if isinstance(repo_name, list):
            repo_str_list = []
            for name in repo_name:
                zip_path = Path(f"test/{name}.zip")
                with zipfile.ZipFile(zip_path, "r") as zip_ref:
                    zip_ref.extractall(extract_path)
                repo_path = extract_path / name
                repo_str = str(repo_path)
                repo_str_list.append(repo_str)
            return repo_str_list
        else:
            zip_path = Path(f"test/{repo_name}.zip")
            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(extract_path)
            repo_path = extract_path / repo_name
            repo_str = str(repo_path)
            return repo_str

    yield _make_git_repo


@pytest.fixture
def repo_url():
    command = ["git", "init"]
    subprocess.Popen(command)
    command = [
        "git",
        "daemon",
        "--verbose",
        "--export-all",
        "--base-path=.",
        "--reuseaddr",
    ]
    process = subprocess.Popen(command)

    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    repo_address = f"git://{ip_address}/test_fixture_data_folder"
    yield repo_address
    process.send_signal(signal.SIGINT)


@pytest.fixture
def repo_url2():
    command = ["git", "init"]
    subprocess.Popen(command)
    command = [
        "git",
        "daemon",
        "--verbose",
        "--export-all",
        "--base-path=.",
        "--reuseaddr",
    ]
    process = subprocess.Popen(command)

    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    repo_address = f"git://{ip_address}/test_fixture_data_folder2"
    yield repo_address
    process.send_signal(signal.SIGINT)


@pytest.fixture
def make_git_progress_handler():
    def _make_git_progress_handler(progress_mock):
        task_id = "task_id"
        git_handler = GitProgressHandler(task_id, progress_mock.update)
        return git_handler

    return _make_git_progress_handler


@pytest.fixture
def empty_folder(tmp_path: Path):
    empty_folder_path = tmp_path / "empty_folder"
    empty_folder_path.mkdir()
    empty_folder_str = str(empty_folder_path)
    yield empty_folder_str


@pytest.fixture
def populated_folder(empty_folder):
    file_path = Path(empty_folder) / "file.txt"
    file_path.touch()
    yield empty_folder


@pytest.fixture
def invalid_repo(tmp_path: Path):
    non_existent_folder_path = tmp_path / "invalid_repo"
    non_existent_folder_str = str(non_existent_folder_path)
    yield non_existent_folder_str


@pytest.fixture
def simple_asp_net_and_java_projects_paths_str(data_folder_fixture):
    asp_net_path = make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
        data_folder_fixture / "asp_net_project"
    )
    java_path = make_maven_project(data_folder_fixture / "java_project")
    yield str(asp_net_path), str(java_path)
