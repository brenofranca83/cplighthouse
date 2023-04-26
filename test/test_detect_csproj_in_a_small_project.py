from cplighthouse.plugins.asp_net_identifier import ASPNetIdentifierPlugin


# given we have the content of an asp_net description file
def test_package_reference_dependency_content_should_succeed(
    asp_net_content_package_reference_fixture,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    technology_list = asp_net_plugin.parse_asp_net_dependencies(
        asp_net_content_package_reference_fixture
    )
    # then
    assert len(technology_list) > 0


def test_package_reference_dependency_should_return_1_stack(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    stack_list = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert len(stack_list) == 1


def test_package_reference_dependency_should_detect_the_correct_stack(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert stack["type"] == "asp_net"


def test_package_reference_dependency_should_detect_3_cs_files(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert len(stack["file_list"]) == 3


def test_package_reference_dependency_should_detect_dependency(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert {"name": "NSwag.AspNetCore", "version": "13.18.0"} in stack["dependencies"]


def test_package_reference_dependency_nested_files_should_detect_3_cs_files(
    simple_asp_net_project_with_3_nested_cs_files_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_nested_cs_files_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert len(stack["file_list"]) == 3


def test_reference_dependency_should_detect_dependency_without_version(
    simple_asp_net_project_with_3_cs_files_and_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert {"name": "Microsoft.CSharp", "version": ""} in stack["dependencies"]


def test_reference_dependency_should_detect_dependency_with_version(
    simple_asp_net_project_with_3_cs_files_and_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert {"name": "CKEditor.NET", "version": "3.6.6.2"} in stack["dependencies"]


def test_project_reference_dependency_should_detect_dependency_without_version(
    simple_asp_net_project_with_3_cs_files_and_project_reference_fixture,
    empty_middleware_dispatcher,
):
    # given
    asp_net_plugin = ASPNetIdentifierPlugin()
    # when
    [stack] = asp_net_plugin.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_project_reference_fixture,
        empty_middleware_dispatcher,
    )
    # then
    assert {"name": "another_project", "version": ""} in stack["dependencies"]
