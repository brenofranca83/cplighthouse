import re

import pytest

from cplighthouse.core.stack_identifiers import ProjectType


@pytest.fixture
def make_project_type_metadata():
    def _make_project_type(extensions, filenames):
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


def test_metadata_examples(
    make_project_type_metadata,
):
    # given
    # (file_name, metadata_extensions, metadata_filenames, expected_class)
    examples = [
        ("package.json", None, ["package.json"], re.Match),
        ("pom.xml", None, ["package.json"], type(None)),
        ("package.json", ["json"], None, re.Match),
        ("pom.xml", ["json"], None, type(None)),
        ("package.json", ["json", "xml"], None, re.Match),
        ("pom.xml", ["json", "xml"], None, re.Match),
    ]
    for file_name, metadata_extensions, metadata_filenames, expected_class in examples:
        project_type = make_project_type_metadata(
            metadata_extensions, metadata_filenames
        )
        # when
        result = project_type.metadata_regex.search(file_name)
        # then
        assert isinstance(result, expected_class)


def test_source_file_examples(
    make_project_type_source_file,
):
    # given
    # (file_name, extensions, expected_class)
    examples = [
        ("component.ts", ["ts"], re.Match),
        ("component.js", ["ts"], type(None)),
        ("component.ts", ["ts", "js"], re.Match),
        ("component.js", ["ts", "js"], re.Match),
    ]
    for file_name, extensions, expected_class in examples:
        project_type = make_project_type_source_file(extensions=extensions)
        # when
        result = project_type.source_file_regex.search(file_name)
        # then
        assert isinstance(result, expected_class)
