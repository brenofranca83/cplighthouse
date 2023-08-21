def test_react_plugin_name(react_identifier):
    # when
    expected = "react"
    plugin_type = react_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_react_package_json_should_return_1_stack(
    react_project_with_7_src_files_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(react_project_with_7_src_files_fixture)
    # then
    assert len(stack_list) == 1


def test_react_package_json_should_return_2_stack(
    two_react_project_with_14_src_files_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(
        two_react_project_with_14_src_files_fixture
    )
    # then
    assert len(stack_list) == 2


def test_react_package_json_should_detect_the_correct_stack(
    react_project_with_7_src_files_fixture,
    react_identifier,
):
    # when
    [project] = react_identifier.identify_stack(react_project_with_7_src_files_fixture)
    # then
    assert project.project_type.name == "react"


def test_react_package_json_should_detect_7_source_files(
    react_project_with_7_src_files_fixture,
    react_identifier,
):
    # when
    [project] = react_identifier.identify_stack(react_project_with_7_src_files_fixture)
    # then
    assert len(project.project_data.source_files) == 7


def test_react_package_json_should_detect_26_source_files(
    two_react_project_with_14_src_files_fixture,
    react_identifier,
):
    # when
    [project1, project2] = react_identifier.identify_stack(
        two_react_project_with_14_src_files_fixture
    )
    # then
    list1 = project1.project_data.source_files
    list2 = project2.project_data.source_files
    whole_list = list1 + list2
    assert len(whole_list) == 14


def test_react_package_json_should_detect_7_dependencies(
    react_project_with_7_src_files_fixture,
    react_identifier,
):
    # when
    [project] = react_identifier.identify_stack(react_project_with_7_src_files_fixture)
    # then
    assert len(project.project_data.dependencies) == 7


def test_other_package_json_should_not_detect_angular(
    other_framework_project_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(other_framework_project_fixture)
    # then
    assert not stack_list


def test_react_package_json_should_detect_a_specific_dependency(
    react_project_with_7_src_files_fixture,
    react_identifier,
    web_vitals_dependency_fixture,
):
    # when
    [project] = react_identifier.identify_stack(react_project_with_7_src_files_fixture)
    # then
    assert web_vitals_dependency_fixture in project.project_data.dependencies


def test_other_package_json_should_not_detect_react(
    other_framework_project_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(other_framework_project_fixture)
    # then
    assert not stack_list


def test_other_package_json_with_node_modules_should_not_detect_react(
    other_framework_project_with_node_modules_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(
        other_framework_project_with_node_modules_fixture
    )
    # then
    assert not stack_list


def test_react_package_json_should_detect_7_src_files_even_with_node_modules(
    react_project_with_node_modules_fixture,
    react_identifier,
):
    # when
    [project] = react_identifier.identify_stack(react_project_with_node_modules_fixture)
    # then
    assert len(project.project_data.source_files) == 7


def test_react_package_json_with_workspace_should_detect_7_source_files(
    react_project_with_source_files_in_packages,
    react_identifier,
):
    # when
    [project] = react_identifier.identify_stack(
        react_project_with_source_files_in_packages
    )
    # then
    assert len(project.project_data.source_files) == 7


def test_react_package_json_with_source_files_in_the_root_path_should_detect_7_source_files(
    react_project_with_source_files_in_the_root_path, react_identifier
):
    # when
    [project] = react_identifier.identify_stack(
        react_project_with_source_files_in_the_root_path
    )
    # then
    assert len(project.project_data.source_files) == 7
