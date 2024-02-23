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


def test_node_package_json_should_detect_the_correct_stack(
    node_project_with_6_src_files_fixture,
    node_identifier,
):
    # when
    [project] = node_identifier.identify_stack(node_project_with_6_src_files_fixture)
    # then
    assert project.project_type.name == "node"
