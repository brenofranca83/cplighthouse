import pytest

from .asp_net_fixtures import (
    asp_net_package_reference_dependency_file_content,
    create_fixture_data_folder,
    get_asp_net_identifier,
    get_empty_middleware_dispatcher,
    get_path_from_str,
    make_asp_net_project_with_3_cs_files_and_package_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_project_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_reference_csproj,
    make_simple_asp_net_project_with_3_nested_cs_files,
    remove_fixture_data_folder,
    remove_path,
)


@pytest.fixture
def data_folder_fixture():
    fixture_data_folder = create_fixture_data_folder()
    yield fixture_data_folder
    remove_fixture_data_folder()


@pytest.fixture
def asp_net_content_package_reference_fixture():
    return asp_net_package_reference_dependency_file_content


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
def json_output_file_path_fixture(data_folder_fixture):
    json_file_path = get_path_from_str(data_folder_fixture, "cp_light_house_data.json")
    yield str(json_file_path)
    remove_path(json_file_path)


@pytest.fixture
def empty_middleware_dispatcher():
    return get_empty_middleware_dispatcher()


@pytest.fixture
def asp_net_identifier():
    return get_asp_net_identifier()
