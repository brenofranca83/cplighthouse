def test_react_plugin_name(react_identifier):
    # when
    expected = "react"
    plugin_type = react_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_react_package_json_should_return_1_stack(
    react_project_fixture,
    react_identifier,
):
    # when
    stack_list = react_identifier.identify_stack(react_project_fixture)
    # then
    assert len(stack_list) == 1
