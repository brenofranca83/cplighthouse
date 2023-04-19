import pytest

from .asp_net_fixtures import (
    asp_net_package_reference_dependency_file_content,
    create_fixture_data_folder,
    make_asp_net_project_with_3_cs_files_and_package_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_project_reference_csproj,
    make_asp_net_project_with_3_cs_files_and_reference_csproj,
    make_simple_asp_net_project_with_3_nested_cs_files,
    remove_fixture_data_folder,
)


@pytest.fixture
def asp_net_content_package_reference_fixture():
    return asp_net_package_reference_dependency_file_content


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_package_reference_fixture():
    fixture_data_folder = create_fixture_data_folder()
    project_path = make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
        fixture_data_folder
    )
    yield project_path
    remove_fixture_data_folder()


@pytest.fixture
def simple_asp_net_project_with_3_nested_cs_files_fixture():
    fixture_data_folder = create_fixture_data_folder()
    project_path = make_simple_asp_net_project_with_3_nested_cs_files(
        fixture_data_folder
    )
    yield project_path
    remove_fixture_data_folder()


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_reference_fixture():
    fixture_data_folder = create_fixture_data_folder()
    project_path = make_asp_net_project_with_3_cs_files_and_reference_csproj(
        fixture_data_folder
    )
    yield project_path
    remove_fixture_data_folder()


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_and_project_reference_fixture():
    fixture_data_folder = create_fixture_data_folder()
    project_path = make_asp_net_project_with_3_cs_files_and_project_reference_csproj(
        fixture_data_folder
    )
    yield project_path
    remove_fixture_data_folder()
