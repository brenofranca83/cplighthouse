from src.detector import detect_csproj, parse_asp_net_dependencies

from .detector_fixture import asp_net_content, simple_asp_net_project  # noqa


# given we have the content of an asp_net description file
def test_detect_asp_net_content_should_succeed(asp_net_content):  # noqa
    # when
    technology_list = parse_asp_net_dependencies(asp_net_content)
    # then
    assert len(technology_list) > 0


def test_detect_csproj_in_a_small_project_should_return_1_stack(simple_asp_net_project):
    # when
    stack = detect_csproj(simple_asp_net_project)
    # then
    assert len(stack) == 1


def test_detect_csproj_in_a_small_project_should_detect_the_correct_stack(
    simple_asp_net_project,
):
    # when
    stack = detect_csproj(simple_asp_net_project)
    # then
    assert stack[0]["type"] == "ASP.NET Core"
