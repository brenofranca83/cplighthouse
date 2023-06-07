# given
from .tutorial_001 import ExampleIdentifierPlugin


def test_can_instantiate():
    # when
    plugin = ExampleIdentifierPlugin()
    # then
    assert plugin is not None
