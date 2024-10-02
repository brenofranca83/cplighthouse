from subprocess import CalledProcessError

import pytest

from cplighthouse.core.build_systems.gradle import (
    CompatibilityMatrix,
    UnsuportedGradleVersion,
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


def test_gradle_simple_project_should_detect_7_dependencies(
    gradle_simple_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert len(project.project_data.dependencies) == 7


def test_gradle_multi_project_should_return_1_stack(
    gradle_multi_project,
    gradle_java_identifier,
):
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(stack_list) == 1


def test_gradle_multi_project_should_detect_20_dependencies(
    gradle_multi_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(project.project_data.dependencies) == 20


def should_return_two_stacks_for_projects_with_different_jdks_in_same_root(
    two_gradle_projects_sharing_same_root_file,
    gradle_java_identifier,
):
    # when
    stack_list = gradle_java_identifier.identify_stack(
        two_gradle_projects_sharing_same_root_file
    )
    # then
    assert len(stack_list) == 2


def test_gradle_project_with_unavailable_jdk_indicated_on_toolchain_should_return_a_error(
    gradle_toolchain_project,
    gradle_java_identifier,
):
    # given
    with pytest.raises(CalledProcessError):  # then
        # when
        [project] = gradle_java_identifier.identify_stack(gradle_toolchain_project)


def test_jdk8_should_be_set_when_gradle_project_version_is_4_4_0():
    # given
    gradle_version = "4.4.0"
    # when
    compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
        gradle_version
    )
    version, java_home = compatibility_descriptor.extract_compatible_jdk()
    # then
    assert version == "1.8.0"
    assert java_home


def test_jdk21_should_be_set_when_gradle_project_version_is_9_0_0():
    # given
    gradle_version = "9.0.0"
    # when
    compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
        gradle_version
    )
    version, java_home = compatibility_descriptor.extract_compatible_jdk()
    # then
    assert version == "21.0.4"
    assert java_home


def test_unsuported_gradle_version_should_return_an_error():
    # given
    gradle_version = "0.9.1"
    with pytest.raises(UnsuportedGradleVersion):  # then
        # when
        CompatibilityMatrix.get_compatible_gradle_interval(gradle_version)
