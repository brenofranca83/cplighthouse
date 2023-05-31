from test.base_fixtures import create_project

import pytest

from cplighthouse.core.stack_identifiers import ProjectType


@pytest.fixture
def make_project_type_metadata():
    def _make_project_type(extensions=None, filenames=None):
        project_type = ProjectType(
            name="test",
            version="1.0",
            source_file_extensions=["ts"],
            metadata_file_extensions=extensions,
            metadata_file_names=filenames,
        )
        return project_type

    return _make_project_type


@pytest.fixture
def make_project_type_source_file():
    def _make_project_type(extensions):
        project_type = ProjectType(
            name="test",
            version="1.0",
            source_file_extensions=extensions,
            metadata_file_names=["package.json"],
        )
        return project_type

    return _make_project_type


def test_metadata_file_names_and_extensions_should_raise_value_error():
    with pytest.raises(ValueError):
        ProjectType(
            name="test",
            version="1.0",
            source_file_extensions=["ts"],
            metadata_file_extensions=["json"],
            metadata_file_names=["package.json"],
        )


def test_without_both_metadata_file_names_and_extensions_should_raise_value_error():
    with pytest.raises(ValueError):
        ProjectType(name="test", version="1.0", source_file_extensions=["ts"])


@pytest.fixture
def sample_project(data_folder_fixture):
    project_files = {
        "angular.json": None,
        "package.json": None,
        "src/main.ts": None,
        "src/app.ts": None,
        "src/index.html": None,
        "src/styles.css": None,
    }
    return create_project(data_folder_fixture, project_files)


def test_metadata_examples(make_project_type_metadata, sample_project):
    # given
    project_types_and_expected_lengths = [
        # (project_type, expected_length)
        (make_project_type_metadata(extensions=["ts"]), 2),
        (make_project_type_metadata(extensions=[".json"]), 2),
        (make_project_type_metadata(extensions=["JSON"]), 2),
        (make_project_type_metadata(extensions=["html", ".css"]), 2),
        (make_project_type_metadata(filenames=["package.json"]), 1),
        (make_project_type_metadata(filenames=["package.json", "angular.json"]), 2),
        (make_project_type_metadata(filenames=["index.html"]), 1),
        (make_project_type_metadata(filenames=["package.JSON"]), 0),
        (make_project_type_metadata(filenames=["pom.xml"]), 0),
    ]
    for project_type, expected_length in project_types_and_expected_lengths:
        # when
        paths = project_type.metadata_path_list(sample_project)
        # then
        assert len(paths) == expected_length


def test_source_file_examples(make_project_type_source_file, sample_project):
    # given
    project_types_and_expected_lengths = [
        # (project_type, expected_length)
        (make_project_type_source_file(extensions=["ts"]), 2),
        (make_project_type_source_file(extensions=[".json"]), 2),
        (make_project_type_source_file(extensions=["JSON"]), 2),
        (make_project_type_source_file(extensions=["html", ".css"]), 2),
        (make_project_type_source_file(extensions=["ts", ".js"]), 2),
        (make_project_type_source_file(extensions=[".ts", "JS"]), 2),
        (make_project_type_source_file(extensions=["TS", "Js"]), 2),
    ]
    for project_type, expected_length in project_types_and_expected_lengths:
        # when
        paths = project_type.source_paths_list(sample_project)
        # then
        assert len(paths) == expected_length
