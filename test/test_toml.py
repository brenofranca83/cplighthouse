from pathlib import Path

import toml

from cplighthouse.core.build_systems.toml import PEP621Parser, PoetryParser, Toml


def _toml_to_dict(toml_path: Path):
    with open(toml_path, "r") as f:
        toml_content = toml.load(f)
    return toml_content


def testloads_toml_or_raises_exception_should_return_a_dictionary(simple_toml_file):
    # when
    toml = Toml.factory(simple_toml_file)
    # then
    assert isinstance(toml, Toml)


def test_get_poetry_toml_dict_should_return_a_dictionary(simple_poetry_toml_file):
    # when
    toml = Toml.factory(simple_poetry_toml_file)
    # then
    assert isinstance(toml, Toml)


def test_get_invalid_toml_dict_should_return_none(invalid_toml_file):
    # when
    toml = Toml.factory(invalid_toml_file)
    # then
    assert toml is None


def test_rust_toml_dict_should_return_an_exeption(rust_toml_file):
    # when
    toml = Toml.factory(rust_toml_file)
    # then
    assert toml is None


def test_get_metadata_dict_from_toml(simple_toml_file):
    # given
    toml_dict = _toml_to_dict(simple_toml_file)
    toml_parser = PEP621Parser(toml_dict)
    # when
    metadata_dict = toml_parser._get_metadata_dict()
    # then
    assert isinstance(metadata_dict, dict)


def test_get_metadata_dict_from_poetry_toml(simple_poetry_toml_file):
    # given
    toml_dict = _toml_to_dict(simple_poetry_toml_file)
    toml_parser = PoetryParser(toml_dict)
    # when
    metadata_dict = toml_parser._get_metadata_dict()
    # then
    assert isinstance(metadata_dict, dict)


def test_get_project_name_from_toml(simple_toml_file):
    # given
    expected = "simple-project-example"
    # when
    toml = Toml.factory(simple_toml_file)
    project_name = toml.name
    # then
    assert project_name == expected


def test_get_project_name_from_poetry_toml(simple_poetry_toml_file):
    # given
    expected = "poetry-project-example"
    # when
    toml = Toml.factory(simple_poetry_toml_file)
    project_name = toml.name
    # then
    assert project_name == expected


def test_get_project_name_from_poetry_toml_with_project_section(
    poetry_toml_file_with_project_section,
):
    # given
    expected = "poetry-project-with-name-declared-in-project"
    # when
    toml = Toml.factory(poetry_toml_file_with_project_section)
    project_name = toml.name
    assert project_name == expected


def test_toml_should_return_1_dependencies(simple_toml_file):
    # given
    toml_file = Toml.factory(simple_toml_file)
    # when
    dependencies = toml_file.dependencies
    assert len(dependencies) == 4


def test_poetry_1_1_toml_should_return_7_dependencies(poetry_1_1_toml_file):
    # given
    toml_file = Toml.factory(poetry_1_1_toml_file)
    # when
    dependencies = toml_file.all_dependencies_list
    assert len(dependencies) == 7


def test_toml_should_return_3_optional_dependencies(simple_toml_file):
    # given
    toml_file = Toml.factory(simple_toml_file)
    # when
    optional_dependencies = toml_file.group_dependencies
    assert len(optional_dependencies) == 3


def test_toml_all_dependencies_should_be_7(simple_toml_file):
    # given
    toml_file = Toml.factory(simple_toml_file)
    # when
    all_dependencies = toml_file.all_dependencies_set
    assert len(all_dependencies) == 7


def test_poetry_toml_should_return_1_optional_dependency(simple_poetry_toml_file):
    # given
    toml_parser = Toml.factory(simple_poetry_toml_file)
    # when
    dependencies = toml_parser.dependencies
    assert len(dependencies) == 1


def test_poetry_toml_should_return_1_dependency(simple_poetry_toml_file):
    # given
    toml_file = Toml.factory(simple_poetry_toml_file)
    # when
    dependencies = toml_file.dependencies
    assert len(dependencies) == 1


def test_poetry_toml_all_dependencies_should_be_2(simple_poetry_toml_file):
    # given
    toml_file = Toml.factory(simple_poetry_toml_file)
    # when
    all_dependencies = toml_file.all_dependencies_set
    assert len(all_dependencies) == 2


def test_get_require_python_label_in_portry_toml_should_be_none(
    simple_poetry_toml_file,
):
    # given
    toml = Toml.factory(simple_poetry_toml_file)
    # when
    requires_python = toml.requires_python()
    # then
    assert requires_python


def test_get_require_python_label_in_toml_should_not_be_none(simple_toml_file):
    # given
    toml = Toml.factory(simple_toml_file)
    # when
    requires_python = toml.requires_python()
    # then
    assert requires_python


def test_poetry_toml_should_have_python_dependency(simple_poetry_toml_file):
    # given
    toml = Toml.factory(simple_poetry_toml_file)
    # when
    has_python_dependency = toml.has_dependency("python")
    # then
    assert has_python_dependency


def test_simple_toml_should_not_have_python_dependency(simple_toml_file):
    # given
    toml = Toml.factory(simple_toml_file)
    # when
    has_python_dependency = toml.has_dependency("python")
    # then
    assert not has_python_dependency
