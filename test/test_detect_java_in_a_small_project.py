import os
import stat
from pathlib import Path
from subprocess import CalledProcessError

import pytest

from cplighthouse.core.build_systems.gradle import (
    CompatibilityMatrix,
    GradleJDKCompat,
    UnsuportedGradleVersion,
    VersionInterval,
    VersionList,
)
from cplighthouse.core.parsers.base_cmd import ReadAndExecutionPermission
from cplighthouse.core.parsers.gradle_cmd import GradleParser
from cplighthouse.core.parsers.java_cmd import (
    execute_java_version,
    extract_java_version,
    search_available_jdk_versions,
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


def test_execute_java_version_should_return_an__output_string():
    # given
    java_home = os.environ.get("JAVA_HOME_1")
    # when
    output = execute_java_version(java_home)
    # then
    assert not output == ""


def test_jdk8_should_return_specific_jdk_version():
    # given
    java_home = os.environ.get("JAVA_HOME_1")
    # when
    version = extract_java_version(java_home)
    # then
    assert version == "1.8.0"


def test_jdk21_should_return_specific_jdk_version():
    # given
    java_home = os.environ.get("JAVA_HOME_2")
    # when
    version = extract_java_version(java_home)
    # then
    assert version == "21.0.4"


def test_environment_should_have_2_jdk_version_available():
    # when
    available = search_available_jdk_versions()
    # then
    assert len(available) == 2


def test_version_2_8_2_should_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "2.8.2"
    # when
    in_interval = interval.contains(version)
    # then
    assert in_interval


def test_version_1_8_0_should_not_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "1.8.0"
    # when
    in_interval = interval.contains(version)
    # then
    assert not in_interval


def test_version_21_4_4_should_be_on_given_version_list():
    # given
    version = "21.4.4"
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    # then
    assert version_list.contains(version)


def test_version_1_8_4_should_not_be_on_given_version_list():
    # given
    version = "1.8.5"
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    # then
    assert not version_list.contains(version)


def test_jdk8_should_be_set_when_gradle_project_version_is_4_4_0():
    # given
    gradle_version = "4.4.0"
    # when
    version, java_home = GradleJDKCompat.get_compatible_jdk(gradle_version)
    # then
    assert version == "1.8.0"
    assert java_home


def test_jdk21_should_be_set_when_gradle_project_version_is_9_0_0():
    # given
    gradle_version = "9.0.0"
    # when
    version, java_home = GradleJDKCompat.get_compatible_jdk(gradle_version)
    # then
    assert version == "21.0.4"
    assert java_home


def test_unsuported_gradle_version_should_return_an_error():
    # given
    gradle_version = "0.9.1"
    with pytest.raises(UnsuportedGradleVersion):  # then
        # when
        CompatibilityMatrix.get_compatible_gradle_interval(gradle_version)


def test_parse_project_name_from_gradlew_projects_output(
    gradlew_projects_output,
    gradle_folder,
):
    # given
    gradle_parser = GradleParser(gradle_path=gradle_folder)
    # when
    project_name = gradle_parser._extract_project_name(gradlew_projects_output)
    # then
    assert project_name == "gradle-project-under-test"


def test_parse_project_name_from_gradlew_projects_output_with_keywords_capitalized(
    gradlew_projects_output_with_capitalized_keywords,
    gradle_folder,
):
    # given
    gradle_parser = GradleParser(gradle_path=gradle_folder)
    # when
    project_name = gradle_parser._extract_project_name(
        gradlew_projects_output_with_capitalized_keywords
    )
    # then
    assert project_name == "gradle-project-under-test"


def test_parse_subprojects_from_gradlew_projects_output_should_return_4_subprojects_with_root(
    gradlew_projects_output, gradle_folder
):
    # given
    gradle_parser = GradleParser(gradle_path=gradle_folder)
    # when
    subprojects = gradle_parser._extract_subprojects(gradlew_projects_output)
    # then
    assert len(subprojects) == 4


def test_dependency_version_should_be_empty_if_given_version_is_incorrect(
    gradle_folder,
):
    # given
    gradle_parser = GradleParser(gradle_path=gradle_folder)
    # when
    dependency = gradle_parser.create_dependency(
        ["com.google.errorprone", "error_prone_annotations", "incorrect_version"]
    )
    # then
    assert not dependency.version


@pytest.mark.execution_tests
def test_apply_read_and_execution_permission(tmp_path):
    # given
    executable_script = "echo 'executing file'"
    file = tmp_path / "file"
    file.write_text(executable_script)
    expected = stat.S_IRUSR | stat.S_IXUSR | stat.S_IXGRP | stat.S_IRGRP
    # when
    with ReadAndExecutionPermission(file):
        file_stat = os.stat(file)
        # then
        assert file_stat.st_mode & expected


@pytest.mark.execution_tests
def test_file_permission_should_be_restored(tmp_path):
    # given
    executable_script = "echo 'executing file'"
    file = tmp_path / "file"
    file.write_text(executable_script)
    os.chmod(file, 0)
    initial_permission = os.stat(file).st_mode
    # when
    with ReadAndExecutionPermission(file):
        pass
    # then
    assert os.stat(file).st_mode & initial_permission


@pytest.mark.execution_tests
def test_give_permission_to_inexistent_file_should_return_an_error():
    # given
    empty_path = Path("src") / "file"
    with pytest.raises(FileNotFoundError):  # then
        # when
        with ReadAndExecutionPermission(empty_path):
            pass
