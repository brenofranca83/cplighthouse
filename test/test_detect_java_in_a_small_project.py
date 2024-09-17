import os

import pytest

from cplighthouse.core.build_systems.gradle import (  # GradleParser,
    CompatibilityMatrix,
    GradleJDKCompat,
    JavaParser,
    UnsuportedGradleVersion,
    VersionInterval,
)


def test_java_plugin_name(java_identifier):
    # when
    expected = "java"
    plugin_type = java_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_simple_project_should_return_1_stack(
    java_project_fixture,
    java_identifier,
):
    # when
    stack_list = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(stack_list) == 1


def test_simple_project_should_detect_the_correct_stack(
    java_project_fixture,
    java_identifier,
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert project.project_type.name == "java"


def test_simple_project_should_detect_2_java_files(
    java_project_fixture,
    java_identifier,
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(project.project_data.source_files) == 2


def test_simple_project_should_detect_lombok_dependency(
    java_project_fixture, java_identifier, lombok_dependency_fixture
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert lombok_dependency_fixture in project.project_data.dependencies


def test_simple_project_should_detect_4_dependencies(
    java_project_fixture, java_identifier
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(project.project_data.dependencies) == 4


def test_simple_project_should_detect_junit_dependency(
    java_project_fixture, java_identifier, junit_dependency_fixture
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert junit_dependency_fixture in project.project_data.dependencies


def test_gradle_java_plugin_name(gradle_java_identifier):
    # when
    expected = "java"
    plugin_type = gradle_java_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_gradle_simple_project_should_detect_java_stack(
    gradle_simple_project,
    gradle_java_identifier,
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert project.project_type.name == "java"


def test_gradle_simple_project_should_return_1_stack(
    gradle_simple_project,
    gradle_java_identifier,
):
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert len(stack_list) == 1


def test_gradle_simple_project_should_detect_1_dependencies(
    gradle_simple_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert len(project.project_data.dependencies) == 1


def test_gradle_multi_project_should_return_1_stack(
    gradle_multi_project,
    gradle_java_identifier,
):
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(stack_list) == 1


def test_gradle_multi_project_should_detect_7_dependencies(
    gradle_multi_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(project.project_data.dependencies) == 7


def test_execute_java_version_should_return_an_string_output():
    # given
    java_home = os.environ.get("JAVA_HOME_1")
    # when
    output = JavaParser.execute_java_version(java_home)
    # then
    assert not output == ""


def test_jdk8_should_return_specific_jdk_version():
    # given
    java_home = os.environ.get("JAVA_HOME_1")

    # when
    version = JavaParser.get_java_version(java_home)
    # then
    assert version == "1.8.0"


def test_jdk21_should_return_specific_jdk_version():
    # given
    java_home = os.environ.get("JAVA_HOME_2")

    # when
    version = JavaParser.get_java_version(java_home)
    # then
    assert version == "21.0.4"


# TODO criar um template de gradle.properties?
def test_gradle_multi_project_should_have_same_name(): ...


def test_available_jdk_versions_should_be_2():
    # when
    available = JavaParser.search_available_jdk_versions()
    # then
    assert len(available) == 2


def test_version_should_be_in_interval():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "2.8.2"
    # when
    in_interval = interval.contains(version)
    # then
    assert in_interval


def test_version_should_not_be_in_interval():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "1.8.0"
    # when
    in_interval = interval.contains(version)
    # then
    assert not in_interval


def test_given_gradle_version_should_be_compatible_with_jdk8():
    # given
    gradle_version = "4.4.0"
    # when
    version, java_home = GradleJDKCompat.get_compatible_jdk(gradle_version)
    # then
    assert version == "1.8.0"
    assert java_home


def test_invalid_gradle_version_should_return_an_error():
    # given
    gradle_version = "0.9.1"
    with pytest.raises(UnsuportedGradleVersion):  # then
        # when
        CompatibilityMatrix.get_compatible_gradle_interval(gradle_version)
