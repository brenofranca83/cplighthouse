from cplighthouse.plugins.tc_detection.technology.legacy_dependencies.legacy_dependencies_java import (  # noqa
    CSharpLegacyDependenciesDetector,
)


def make_csharp_legacy_dependencies_detector():
    return CSharpLegacyDependenciesDetector()
