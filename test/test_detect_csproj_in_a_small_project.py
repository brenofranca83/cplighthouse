def test_aspnet_plugin_name(asp_net_identifier):
    # when
    expected = "aspnet"
    plugin_type = asp_net_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


# given we have the content of an asp_net description file
def test_package_reference_dependency_content_should_succeed(
    asp_net_content_package_reference_fixture, asp_net_identifier
):
    # when
    technology_list = asp_net_identifier.extract_asp_net_dependencies(
        asp_net_content_package_reference_fixture
    )
    # then
    assert len(technology_list) > 0


def test_package_reference_dependency_should_return_1_stack(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    asp_net_identifier,
):
    # when
    stack_list = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture
    )
    # then
    assert len(stack_list) == 1


def test_package_reference_dependency_should_detect_the_correct_stack(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    asp_net_identifier,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture
    )
    # then
    assert project.project_type.name == "aspnet"


def test_package_reference_dependency_should_detect_3_cs_files(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    asp_net_identifier,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture
    )
    # then
    assert len(project.project_data.source_files) == 3


def test_package_reference_dependency_should_detect_dependency(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
    asp_net_identifier,
    asp_net_core_dependency_fixture,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_package_reference_fixture
    )
    # then
    assert asp_net_core_dependency_fixture in project.project_data.dependencies


def test_package_reference_dependency_nested_files_should_detect_3_cs_files(
    simple_asp_net_project_with_3_nested_cs_files_fixture,
    asp_net_identifier,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_nested_cs_files_fixture
    )
    # then
    assert len(project.project_data.source_files) == 3


def test_reference_dependency_should_detect_dependency_without_version(
    simple_asp_net_project_with_3_cs_files_and_reference_fixture,
    asp_net_identifier,
    csharp_dependency_fixture,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_reference_fixture
    )
    # then
    assert csharp_dependency_fixture in project.project_data.dependencies


def test_reference_dependency_should_detect_dependency_with_version(
    simple_asp_net_project_with_3_cs_files_and_reference_fixture,
    asp_net_identifier,
    ckeditor_dependency_fixture,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_reference_fixture
    )
    # then
    assert ckeditor_dependency_fixture in project.project_data.dependencies


def test_project_reference_dependency_should_detect_dependency_without_version(
    simple_asp_net_project_with_3_cs_files_and_project_reference_fixture,
    asp_net_identifier,
    another_project_fixture,
):
    # when
    [project] = asp_net_identifier.identify_stack(
        simple_asp_net_project_with_3_cs_files_and_project_reference_fixture
    )
    # then
    assert another_project_fixture in project.project_data.dependencies
