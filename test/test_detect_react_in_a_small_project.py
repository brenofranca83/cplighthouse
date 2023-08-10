def test_react_plugin_name(react_identifier):
    # when
    expected = "react"
    plugin_type = react_identifier.get_project_type()
    # then
    assert expected == plugin_type.name
