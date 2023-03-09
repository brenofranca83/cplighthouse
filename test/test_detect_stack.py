from src.detector import detect_csproj, parse_asp_net_dependencies

from .detector_fixture import (  # noqa
    asp_net_content,
    simple_asp_net_project_with_3_cs_files,
    simple_asp_net_project_with_3_nested_cs_files,
)


# given we have the content of an asp_net description file
def test_detect_asp_net_content_should_succeed(asp_net_content):  # noqa
    # when
    technology_list = parse_asp_net_dependencies(asp_net_content)
    # then
    assert len(technology_list) > 0


def test_detect_csproj_in_a_small_project_should_return_1_stack(
    simple_asp_net_project_with_3_cs_files,
):
    # when
    stack_list = detect_csproj(simple_asp_net_project_with_3_cs_files)
    # then
    assert len(stack_list) == 1


def test_detect_csproj_in_a_small_project_should_detect_the_correct_stack(
    simple_asp_net_project_with_3_cs_files,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files)
    # then
    assert stack["type"] == "ASP.NET Core"


def test_detect_csproj_in_a_small_project_should_detect_3_cs_files(
    simple_asp_net_project_with_3_cs_files,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files)
    # then
    assert len(stack["file_list"]) == 3


def test_detect_csproj_in_a_small_project_should_detect_asp_net_core_dependency(
    simple_asp_net_project_with_3_cs_files,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_cs_files)
    # then
    assert "NSwag.AspNetCore" in stack["dependencies"]


def test_detect_csproj_in_a_small_nested_project_should_detect_3_cs_files(
    simple_asp_net_project_with_3_nested_cs_files,
):
    # when
    [stack] = detect_csproj(simple_asp_net_project_with_3_nested_cs_files)
    # then
    assert len(stack["file_list"]) == 3
