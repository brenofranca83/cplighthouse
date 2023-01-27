from src.detector import parse_asp_net_dependencies

from .detector_fixture import asp_net_content  # noqa


# given we have the content of an asp_net description file
def test_detect_asp_net_content_should_succeed(asp_net_content):  # noqa
    # when
    technology_list = parse_asp_net_dependencies(asp_net_content)
    # then
    assert len(technology_list) > 0
