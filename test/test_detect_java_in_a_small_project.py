from typing import OrderedDict

import pytest
from semver import Version

from cplighthouse.core.build_systems.gradle import (
    CompatibilityMatrix,
    CompatibleJdkNotFound,
    GradleJDKCompat,
    UnsuportedGradleVersion,
)
from cplighthouse.core.parsers.gradle_cmd import UnableToReadGradleVersionFromProperties
from cplighthouse.core.version_util import parse_version_string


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


def test_gradle_simple_project_should_detect_14_dependencies(
    gradle_simple_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert len(project.project_data.dependencies) == 14


def test_gradle_simple_project_should_detect_18_source_file(
    gradle_simple_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_simple_project)
    # then
    assert len(project.project_data.source_files) == 18


def test_gradle_multi_project_should_return_1_stack(
    gradle_multi_project,
    gradle_java_identifier,
):
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(stack_list) == 1


def test_gradle_bad_formatted_project_should_return_error(
    gradle_bad_formatted_project, gradle_java_identifier
):
    with pytest.raises(UnableToReadGradleVersionFromProperties):  # then
        gradle_java_identifier.identify_stack(gradle_bad_formatted_project)  # when


def test_gradle_multi_project_should_detect_474_dependencies(
    gradle_multi_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(project.project_data.dependencies) == 474


def test_gradle_multi_project_should_detect_563_source_files(
    gradle_multi_project, gradle_java_identifier
):
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_multi_project)
    # then
    assert len(project.project_data.source_files) == 563


def test_jdk8_should_be_set_when_gradle_project_version_is_4_4_0():
    # given
    gradle_version = "4.4.0"
    # when
    compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
        gradle_version
    )
    jdks_version = [
        version
        for version, java_home in compatibility_descriptor.extract_compatible_jdk()
    ]
    # then
    assert jdks_version == ["1.8.0"]


def test_jdk8_should_be_set_when_gradle_project_version_is_8_10_0():
    # given
    gradle_version = "8.10.0"
    # when
    compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
        gradle_version
    )
    jdks_version = [
        version
        for version, java_home in compatibility_descriptor.extract_compatible_jdk()
    ]
    # then
    assert jdks_version == ["1.8.0", "21.0.4"]


def test_jdk21_should_be_set_when_gradle_project_version_is_9_0_0():
    # given
    gradle_version = "9.0.0"
    # when
    compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
        gradle_version
    )
    jdks_version = [
        version
        for version, java_home in compatibility_descriptor.extract_compatible_jdk()
    ]
    # then
    assert jdks_version == ["21.0.4"]


def test_unsuported_gradle_version_should_return_an_error():
    # given
    gradle_version = "0.9.1"
    with pytest.raises(UnsuportedGradleVersion):  # then
        # when
        CompatibilityMatrix.get_compatible_gradle_interval(gradle_version)


def test_check_compatible_jdk_is_available(gradle_jdk_compatibility_descriptor):
    # given
    available_jdks = {
        parse_version_string("11.0.18"): "/usr/lib/jvm/java-1.11.0-openjdk",
        parse_version_string("19.0.11"): "/usr/lib/jvm/java-1.19.0-openjdk",
    }
    # when
    compatible_jdk_exists = gradle_jdk_compatibility_descriptor.compatible_jdk_exists(
        available_jdks
    )
    # then
    assert compatible_jdk_exists


def test_find_complatible_jdk_available_on_system(gradle_jdk_compatibility_descriptor):
    # given
    available_jdks = {
        parse_version_string("11.0.18"): "/usr/lib/jvm/java-1.11.0-openjdk",
        parse_version_string("19.0.11"): "/usr/lib/jvm/java-1.19.0-openjdk",
    }
    # when
    compatible_jdks = [
        jdk
        for jdk in gradle_jdk_compatibility_descriptor.get_compatible_jdk(
            available_jdks
        )
    ]
    # then
    assert len(compatible_jdks) == 1


def test_check_compatible_jdk_is_unavailable(gradle_jdk_compatibility_descriptor):
    # given
    available_jdks = {
        parse_version_string("21.0.4"): "/usr/lib/jvm/java-1.11.0-openjdk",
        parse_version_string("23"): "/usr/lib/jvm/java-1.19.0-openjdk",
    }
    # then
    compatible_jdk_exists = gradle_jdk_compatibility_descriptor.compatible_jdk_exists(
        available_jdks
    )
    # then
    assert not compatible_jdk_exists


def test_no_compatible_jdk_available_on_system_should_return_an_error(
    gradle_jdk_compatibility_descriptor,
):
    # given
    available_jdks = {
        parse_version_string("21.0.4"): "/usr/lib/jvm/java-1.21.0-openjdk",
        parse_version_string("23"): "/usr/lib/jvm/jdk-23-oracle-x64",
    }
    # when
    with pytest.raises(CompatibleJdkNotFound):
        [
            jdk
            for jdk in gradle_jdk_compatibility_descriptor.get_compatible_jdk(
                available_jdks
            )
        ]


def test_dictionary_in_order():
    # given
    jdk_versions = OrderedDict(
        [
            (Version.parse("14.0.2"), "jdk/java14"),
            (Version.parse("11.0.11"), "jdk/java11"),
            (Version.parse("17.0.1"), "jdk/java17"),
            (Version.parse("8.0.292"), "jdk/java8"),
            (Version.parse("16.0.2"), "jdk/java16"),
            (Version.parse("15.0.1"), "jdk/java15"),
            (Version.parse("21.0.0"), "jdk/java21"),
            (Version.parse("18.0.1"), "jdk/java18"),
            (Version.parse("20.0.1"), "jdk/java20"),
            (Version.parse("19.0.2"), "jdk/java19"),
        ]
    )
    expected = OrderedDict(
        [
            (Version.parse("14.0.2"), "jdk/java14"),
            (Version.parse("8.0.292"), "jdk/java8"),
            (Version.parse("11.0.11"), "jdk/java11"),
            (Version.parse("15.0.1"), "jdk/java15"),
            (Version.parse("16.0.2"), "jdk/java16"),
            (Version.parse("17.0.1"), "jdk/java17"),
            (Version.parse("18.0.1"), "jdk/java18"),
            (Version.parse("19.0.2"), "jdk/java19"),
            (Version.parse("20.0.1"), "jdk/java20"),
            (Version.parse("21.0.0"), "jdk/java21"),
        ]
    )
    # when
    dict = GradleJDKCompat.sort_jdks_by_version(jdk_versions)
    # then
    assert dict == expected
