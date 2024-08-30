import pytest


def test_node_plugin_name(node_identifier):
    # when
    expected = "node"
    plugin_type = node_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_node_package_json_should_return_1_stack(
    node_project_with_6_src_files_fixture,
    node_identifier,
):
    # when
    stack_list = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert len(stack_list) == 1


def test_node_package_json_should_return_2_stacks(
    two_node_project_with_12_src_files_fixture, node_identifier
):
    # when
    stack_list = node_identifier.identify_stack(
        two_node_project_with_12_src_files_fixture
    )
    # then
    assert len(stack_list) == 2


def test_node_package_json_should_detect_the_correct_stack(
    node_project_with_6_src_files_fixture,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert project.project_type.name == "node"


def test_package_json_with_a_next_dependency_should_identify_a_node_project(
    node_project_with_next_dependency,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_next_dependency)
    # then
    assert project.project_type.name == "node"


def test_package_json_with_next_should_return_2_stacks(
    node_project_with_next_dependency,
    node_identifier,
    react_identifier,
):
    # when
    stack_list = []
    stack_list.extend(node_identifier.identify_stack(node_project_with_next_dependency))
    stack_list.extend(
        react_identifier.identify_stack(node_project_with_next_dependency)
    )
    # then
    assert len(stack_list) == 2


def test_node_package_json_should_detect_6_source_files(
    node_project_with_6_src_files_fixture,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert len(project.project_data.source_files) == 6


def test_node_with_a_real_package_json_should_return_1_stack(
    node_project_with_a_real_package_json, node_identifier
):
    stack_list = node_identifier.identify_stack(node_project_with_a_real_package_json)
    # then
    assert len(stack_list) == 1


def test_node_package_json_should_detect_12_source_files(
    two_node_project_with_12_src_files_fixture,
    node_identifier,
):
    # when
    [project1, project2] = node_identifier.identify_stack(
        two_node_project_with_12_src_files_fixture
    )
    # then
    list1 = project1.project_data.source_files
    list2 = project2.project_data.source_files
    whole_list = list1 + list2
    assert len(whole_list) == 12


def test_node_package_json_should_detect_11_dependencies(
    node_project_with_6_src_files_fixture,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert len(project.project_data.dependencies) == 11


def test_other_package_json_should_not_detect_node(
    other_framework_project_fixture,
    node_identifier,
):
    # when
    stack_list = node_identifier.identify_stack(other_framework_project_fixture)
    # then
    assert not stack_list


def node_package_json_should_detect_a_specific_dependency(
    node_project_with_6_src_files_fixture,
    node_identifier,
    dependency_fixture,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert dependency_fixture in project.project_data.dependencies


@pytest.mark.parametrize(
    "dependency_fixture",
    [
        ("express_socket_puppeteer_dependency_fixture"),
        ("hapi_koa_nestjs_dependency_fixture"),
        ("loopback_meteor_adonisjs_dependency_fixture"),
    ],
)
def test_node_package_json_should_detect_a_specific_dependency_parametrized(
    node_project_with_6_src_files_fixture, node_identifier, dependency_fixture, request
):
    dependency_fixture = request.getfixturevalue(dependency_fixture)
    node_package_json_should_detect_a_specific_dependency(
        node_project_with_6_src_files_fixture, node_identifier, dependency_fixture
    )


def test_other_package_json_with_node_modules_should_not_detect_node(
    other_framework_project_with_node_modules_fixture,
    node_identifier,
):
    # when
    stack_list = node_identifier.identify_stack(
        other_framework_project_with_node_modules_fixture
    )
    # then
    assert not stack_list


def test_node_package_json_should_detect_6_src_files_even_with_node_modules(
    node_project_with_node_modules_fixture, node_identifier
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_node_modules_fixture)
    # then
    assert len(project.project_data.source_files) == 6


def test_node_package_json_with_workspace_should_detect_6_source_files(
    node_project_with_source_files_in_packages,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(
        node_project_with_source_files_in_packages
    )
    # then
    assert len(project.project_data.source_files) == 6


def test_node_package_json_with_source_files_in_the_root_path_should_detect_6_source_files(
    node_project_with_source_files_in_the_root_path, node_identifier
):
    # when
    [project] = node_identifier.identify_stack(
        node_project_with_source_files_in_the_root_path
    )
    # then
    assert len(project.project_data.source_files) == 6
