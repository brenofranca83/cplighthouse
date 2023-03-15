import shutil

import pytest

from .asp_net_fixtures import (
    asp_net_dependency_file_content,
    simple_asp_net_project_with_3_cs_files,
    simple_asp_net_project_with_3_nested_cs_files,
)


@pytest.fixture
def asp_net_content_fixture():
    return asp_net_dependency_file_content


@pytest.fixture
def simple_asp_net_project_with_3_cs_files_fixture():
    project_path = simple_asp_net_project_with_3_cs_files(folder_path=None)
    yield project_path
    shutil.rmtree(project_path)


@pytest.fixture
def simple_asp_net_project_with_3_nested_cs_files_fixture():
    project_path = simple_asp_net_project_with_3_nested_cs_files(folder_path=None)
    yield project_path
    shutil.rmtree(project_path)
