import shutil
from collections import defaultdict
from contextlib import nullcontext
from pathlib import Path

from cplighthouse.core.abstract_layer import Dependency


def get_manager_list():
    return [nullcontext()]


def get_fixture_data_path():
    """
    Returns the path to the test data folder
    """
    fixture_folder = Path(__file__).parent
    fixture_data_path = get_path_from_str(fixture_folder, "test_fixture_data_folder")
    return fixture_data_path


def get_fixture_options():
    options = defaultdict(dict)
    options["project_folders"] = [get_fixture_data_path()]
    return options


def get_path_from_str(prefix_path: Path, suffix_str: str):
    return prefix_path / Path(suffix_str)


def create_fixture_data_folder():
    """
    Creates a temporary folder for test data inside a root folder.
    Returns the root folder and the temporary folder in a tuple.
    """
    fixture_folder = get_fixture_data_path()
    fixture_folder.mkdir(parents=True, exist_ok=True)
    return fixture_folder


def remove_fixture_data_folder():
    """
    Removes the test data folder
    """
    fixture_folder = get_fixture_data_path()
    remove_path(fixture_folder)


def remove_path(path):
    shutil.rmtree(path, ignore_errors=True)


def create_test_data_folder(folder: str) -> Path:
    """
    Creates a temporary folder for test data inside the fixture test data root folder.
    Returns the test folder Path.
    """
    fixture_folder = get_fixture_data_path()
    test_folder = fixture_folder / Path(folder)
    test_folder.mkdir(parents=True, exist_ok=True)
    return test_folder


def get_list_of_tech_stack_types(stacks):
    stack_type_list = [metadata.project_type.name for metadata in stacks]
    return stack_type_list


def create_file(file_path: Path, file_content: str | None):
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.touch(exist_ok=True)
    if file_content:
        with open(file_path, "w", encoding="UTF-8") as file:
            file.write(file_content)


def create_project(folder_path: Path, files: dict):
    for file_name, file_content in files.items():
        create_file(folder_path / file_name, file_content)
    return folder_path


def make_dependency(name, version=""):
    return Dependency(name=name, version=version)


def make_filepath_str(data_folder, filename):
    file_path = get_path_from_str(data_folder, filename)
    yield str(file_path)
    remove_path(file_path)
