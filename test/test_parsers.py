import os
import stat
from pathlib import Path
from subprocess import CalledProcessError

import pytest

from cplighthouse.core.parsers.base_cmd import ReadAndExecutionPermission
from cplighthouse.core.parsers.gradle_cmd import (
    UnableToReadGradleVersionFromProperties,
    UnableToReadProjectNameFromProjectTaskOutput,
    create_dependency,
    extract_gradle_version_from_distribution_url,
    extract_project_name,
    extract_subprojects,
)
from cplighthouse.core.parsers.java_cmd import (
    UnableToParseJavaVersionFromOutputString,
    execute_java_version,
    extract_java_version,
    get_java_version,
    search_available_jdk_versions,
)


def test_parse_project_name_from_gradlew_projects_output(
    gradlew_projects_output,
):
    # when
    project_name = extract_project_name(gradlew_projects_output)
    # then
    assert project_name == "gradle-project-under-test"


def test_parse_project_name_from_gradlew_projects_output_with_keywords_capitalized(
    gradlew_projects_output_with_capitalized_keywords,
):
    # when
    project_name = extract_project_name(
        gradlew_projects_output_with_capitalized_keywords
    )
    # then
    assert project_name == "gradle-project-under-test"


def test_dependency_version_should_be_empty_if_given_version_is_incorrect():
    # when
    dependency = create_dependency(
        artifact_id="com.google.errorprone",
        group_id="error_prone_annotations",
        version="incorrect_version",
    )

    # then
    assert not dependency.version


def test_parsing_project_name_from_bad_formatted_projects_task_output_should_return_an_error():
    # given
    project_report = "bad formatted output"
    with pytest.raises(UnableToReadProjectNameFromProjectTaskOutput):  # then
        extract_project_name(project_report)  # when


def test_parse_subprojects_from_gradlew_projects_output_should_return_4_subprojects_with_root(
    gradlew_projects_output,
):
    # given
    # when
    subprojects = extract_subprojects(gradlew_projects_output)
    # then
    assert len(subprojects) == 4


def test_extract_gradle_version_with_only_major_from_distribution():
    # given
    properties_file_content = (
        r"distributionUrl=https\://services.gradle.org/distributions/gradle-7-bin.zip"
    )
    # when
    version = extract_gradle_version_from_distribution_url(properties_file_content)
    # then
    assert version == "7"


def test_extract_gradle_version_with_major_and_minor_from_distribution():
    # given
    properties_file_content = r"""
    distributionUrl=https\://services.gradle.org/distributions/gradle-7.1-bin.zip"
    """
    # when
    version = extract_gradle_version_from_distribution_url(properties_file_content)
    # then
    assert version == "7.1"


def test_extract_gradle_version_from_distribution_should_return_7_1_1():
    # given
    properties_file_content = r"""
    distributionUrl=https\://services.gradle.org/distributions/gradle-7.1.1-bin.zip
    """
    # when
    version = extract_gradle_version_from_distribution_url(properties_file_content)
    # then
    assert version == "7.1.1"


def test_parse_version_from_bad_formatted_distribution_should_return_an_error():
    # given
    properties_file_content = (
        r"distributionUrl=https\://services.gradle.org/distributions/gradle.zip"
    )
    with pytest.raises(UnableToReadGradleVersionFromProperties):  # then
        extract_gradle_version_from_distribution_url(properties_file_content)  # when


def test_parse_ivalid_version_from_distribution_should_return_an_error():
    # given
    properties_file_content = r"""
    distributionUrl=https\://services.gradle.org/distributions/gradle-version-bin.zip
    """
    # when
    with pytest.raises(UnableToReadGradleVersionFromProperties):  # then
        extract_gradle_version_from_distribution_url(properties_file_content)  # when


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


def test_give_permission_to_inexistent_file_should_return_an_error():
    # given
    empty_path = Path("src") / "file"
    with pytest.raises(FileNotFoundError):  # then
        # when
        with ReadAndExecutionPermission(empty_path):
            pass


def test_pass_incorrect_output_for_java_parser_should_return_an_error():
    # given
    invalid_output = "bad formatted output"
    with pytest.raises(UnableToParseJavaVersionFromOutputString):  # then
        # when
        get_java_version(invalid_output)


def test_pass_valid_output_for_java_parser_should_return_jdk_1_8_0():
    # given
    output = r"""
    java version "1.8.0_421"
    Java(TM) SE Runtime Environment (build 1.8.0_421-b09)
    Java HotSpot(TM) 64-Bit Server VM (build 25.421-b09, mixed mode)
    """
    version = get_java_version(output)
    assert version == "1.8.0"


def test_pass_valid_output_for_java_parser_should_return_jdk_11_0_24():
    # given
    output = r"""
    openjdk version "11.0.24" 2024-07-16
    OpenJDK Runtime Environment (build 11.0.24+8-post-Ubuntu-1ubuntu322.04)
    OpenJDK 64-Bit Server VM (build 11.0.24+8-post-Ubuntu-1ubuntu322.04, mixed mode, sharing)
    """
    version = get_java_version(output)
    assert version == "11.0.24"


def test_pass_valid_output_for_java_parser_should_return_jdk_11_0_18():
    # given
    output = r"""
    openjdk 11.0.18 2023-01-17 LTS
    OpenJDK Runtime Environment Zulu11.62+17-CA (build 11.0.18+10-LTS)
    OpenJDK 64-Bit Server VM Zulu11.62+17-CA (build 11.0.18+10-LTS, mixed mode)
    """
    version = get_java_version(output)
    assert version == "11.0.18"


def test_pass_valid_output_for_java_parser_should_return_jdk_11_0_12():
    # given
    output = r"""
    openjdk version "11.0.12" 2021-07-20
    IBM Semeru Runtime Open Edition 11.0.12.0 (build 11.0.12+7)
    Eclipse OpenJ9 VM (build openj9-0.27.0, JRE 11 Linux amd64-64-Bit
    Compressed References 20210720_149 (JIT enabled, AOT enabled)
    OpenJ9   - 77fd44b8e
    OMR      - d6b4821d3
    IBM      - 5de8057)
    """
    version = get_java_version(output)
    assert version == "11.0.12"


def test_pass_output_for_java_parser_with_only_major_version():
    # given
    output = r"""
    java version "23" 2024-09-17
    Java(TM) SE Runtime Environment (build 23+37-2369)
    Java HotSpot(TM) 64-Bit Server VM (build 23+37-2369, mixed mode, sharing)
    """
    version = get_java_version(output)
    assert version == "23"


def test_pass_output_for_java_parser_with_major_and_minor_version():
    # given
    output = r"""
    java version "23.0" 2024-09-17
    Java(TM) SE Runtime Environment (build 23+37-2369)
    Java HotSpot(TM) 64-Bit Server VM (build 23+37-2369, mixed mode, sharing)
    """
    version = get_java_version(output)
    assert version == "23.0"


def test_run_subprocess_on_invalid_java_home():
    with pytest.raises(CalledProcessError):  # then
        execute_java_version(java_home="invalid_home")  # when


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
