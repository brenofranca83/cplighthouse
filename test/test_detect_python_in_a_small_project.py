def test_python_plugin_name(python_identifier):
    # given
    expected = "python"
    plugin_type = python_identifier.get_project_type()
    # then
    assert plugin_type.name == expected


def test_python_simple_project_should_detect_python_stack(
    python_identifier, simple_python_project_with_toml_file
):
    # when
    [project] = python_identifier.identify_stack(simple_python_project_with_toml_file)
    # then
    assert project.project_type.name == "python"


def test_python_simple_project_should_detect_1_stack(
    python_identifier, simple_python_project_with_toml_file
):
    # when
    stack_list = python_identifier.identify_stack(simple_python_project_with_toml_file)
    # then
    assert len(stack_list) == 1


def test_poetry_python_project_should_detect_1_stack(
    python_identifier, simple_poetry_python_project_with_toml_file
):
    # when
    stack_list = python_identifier.identify_stack(
        simple_poetry_python_project_with_toml_file
    )
    # then
    assert len(stack_list) == 1


def test_python_project_with_invalid_toml_file_should_return_empty_stack_list(
    python_identifier, simple_python_project_with_invalid_toml_file
):
    # when
    stack_list = python_identifier.identify_stack(
        simple_python_project_with_invalid_toml_file
    )
    # then
    assert not stack_list


def test_rust_project_with_toml_file_should_return_empty_stack_list(
    python_identifier, simple_rust_project_with_toml_file
):
    # when
    stack_list = python_identifier.identify_stack(simple_rust_project_with_toml_file)
    # then
    assert not stack_list


def test_python_simple_project_should_detect_7_dependencies(
    python_identifier, simple_python_project_with_toml_file
):
    # when
    [project] = python_identifier.identify_stack(simple_python_project_with_toml_file)
    # then
    assert len(project.project_data.dependencies) == 7


def test_poetry_python_simple_should_detect_2_dependencies(
    python_identifier, simple_poetry_python_project_with_toml_file
):
    # when
    [project] = python_identifier.identify_stack(
        simple_poetry_python_project_with_toml_file
    )
    # then
    assert len(project.project_data.dependencies) == 2


def test_python_simple_project_should_detect_1_src_file(
    python_identifier, simple_python_project_with_toml_file
):
    # when
    [project] = python_identifier.identify_stack(simple_python_project_with_toml_file)
    # then
    assert len(project.project_data.source_files) == 1


def test_poetry_python_simple_should_detect_1_src_file(
    python_identifier, simple_poetry_python_project_with_toml_file
):
    # when
    [project] = python_identifier.identify_stack(
        simple_poetry_python_project_with_toml_file
    )
    # then
    assert len(project.project_data.source_files) == 1


def test_python_project_should_return_8_src_files(
    python_identifier, python_project_with_8_src_files
):
    # when
    [project] = python_identifier.identify_stack(python_project_with_8_src_files)
    # then
    assert len(project.project_data.source_files) == 8
