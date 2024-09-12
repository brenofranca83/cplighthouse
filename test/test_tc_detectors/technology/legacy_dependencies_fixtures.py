import pytest

from cplighthouse.plugins.tc_detection.technology.legacy_dependencies.legacy_dependencies_java import (  # noqa
    CSharpLegacyDependenciesDetector,
)


def make_csharp_legacy_dependencies_detector():
    return CSharpLegacyDependenciesDetector()


@pytest.fixture
def csharp_legacy_dependencies_detector():
    detector = make_csharp_legacy_dependencies_detector()
    return detector
