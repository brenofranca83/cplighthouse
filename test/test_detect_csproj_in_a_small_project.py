from cplighthouse.detector import detect_csproj, parse_asp_net_dependencies


# given we have the content of an asp_net description file
def test_detect_asp_net_content_should_succeed(
    asp_net_content_package_reference_fixture,
):  # noqa
    # when
    technology_list = parse_asp_net_dependencies(
        asp_net_content_package_reference_fixture
    )
    # then
    assert len(technology_list) > 0


def test_detect_csproj_in_a_small_project_should_return_1_stack(
    simple_asp_net_project_with_3_cs_files_fixture,
):
    # when
    stack_list = detect_csproj(simple_asp_net_project_with_3_cs_files_fixture)
    # then
    assert len(stack_list) == 1


def test_detect_csproj_in_a_small_project_should_detect_the_correct_stack(
    simple_asp_net_project_with_3_cs_files_fixture,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files_fixture)
    # then
    assert stack["type"] == "asp_net"


def test_detect_csproj_in_a_small_project_should_detect_3_cs_files(
    simple_asp_net_project_with_3_cs_files_fixture,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files_fixture)
    # then
    assert len(stack["file_list"]) == 3


def test_detect_csproj_in_a_small_project_should_detect_asp_net_core_dependency(
    simple_asp_net_project_with_3_cs_files_fixture,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files_fixture)
    # then
    assert {"name": "NSwag.AspNetCore", "version": "13.18.0"} in stack["dependencies"]


def test_detect_csproj_in_a_small_nested_project_should_detect_3_cs_files(
    simple_asp_net_project_with_3_nested_cs_files_fixture,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_nested_cs_files_fixture)
    # then
    assert len(stack["file_list"]) == 3
