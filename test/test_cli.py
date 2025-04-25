import json
import re
import shutil
from os import remove
from pathlib import Path

import pytest
from typer import BadParameter
from typer.testing import CliRunner

from cplighthouse.__init__ import __version__
from cplighthouse.cli import app, html_report_path_verification
from cplighthouse.jinja.jinja import creating_report


class KeyInputs:
    DOWN = "\x1b[B"
    UP = "\x1b[A"
    LEFT = "\x1b[D"
    RIGHT = "\x1b[C"
    ENTER = "\r"
    ESCAPE = "\x1b"
    CONTROLC = "\x03"
    CONTROLN = "\x0e"
    CONTROLP = "\x10"
    BACK = "\x7f"
    SPACE = " "
    TAB = "\x09"
    ONE = "1"
    TWO = "2"
    THREE = "3"


runner = CliRunner()
SUCCESS_EXIT_CODE = 0


def remove_color_codes(text):
    color_pattern = re.compile(r"\x1b\[[;\d]*m")
    return color_pattern.sub("", text)


def test_smoke_version_command():
    # given
    command_line_arguments = ["version"]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    escaped_stdout = remove_color_codes(result.stdout)
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Version" in escaped_stdout
    assert __version__ in escaped_stdout


def test_smoke_identify_stack_command(
    asp_net_project_and_package_reference_path_str_fixture,
):
    # given
    command_line_arguments = [
        "identify-stack",
        asp_net_project_and_package_reference_path_str_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Finished!" in result.stdout


def test_identify_stack_should_fail_without_folder_parameter(
    asp_net_project_and_package_reference_path_str_fixture,
):
    # given
    command_line_arguments = ["identify-stack"]
    # when
    result = runner.invoke(app, command_line_arguments, input="\n1\n")
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert "Error" in result.stdout
    assert "Missing argument 'PROJECTS...'" in result.stdout


def test_smoke_identify_stack_command_with_verbose(
    asp_net_project_and_package_reference_path_str_fixture,
):
    # given
    command_line_arguments = [
        "identify-stack",
        "--verbose",
        asp_net_project_and_package_reference_path_str_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Project Index aspnet" in result.stdout


def test_identify_stack_command_on_simple_python_repo(
    python_project_reference_path_str_fixture,
):
    # given
    command_line_argument = [
        "identify-stack",
        python_project_reference_path_str_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_argument)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Project Index python" in result.stdout


def test_identify_stack_command_python_project_dependencies_json_output_format(
    python_project_reference_path_str_fixture, json_output_file_path_fixture
):
    # given
    command_line_arguments = [
        "identify-stack",
        python_project_reference_path_str_fixture,
        "--json-output",
        json_output_file_path_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    [project_result] = extract_tech_stack_results_from_json(
        "python", json_output_file_path_fixture
    )
    dependencies = project_result["dependencies"]
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert {
        "name": "django",
        "version": ">2.0",
    } in dependencies


def test_identify_stack_command_with_json_output(
    asp_net_project_and_package_reference_path_str_fixture,
    json_output_file_path_fixture,
):
    # given
    command_line_arguments = [
        "identify-stack",
        asp_net_project_and_package_reference_path_str_fixture,
        "--json-output",
        json_output_file_path_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    [project_results] = extract_tech_stack_results_from_json(
        "aspnet", json_output_file_path_fixture
    )
    dependencies = project_results["dependencies"]
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert {"name": "BuildBundlerMinifier", "version": "3.2.449"} in dependencies


def extract_tech_stack_results_from_json(project_stack, json_path):
    with open(json_path, "r", encoding="UTF-8") as json_file:
        json_dict = json.load(json_file)
    for stack_key, stack_value in json_dict.items():
        if project_stack in stack_key:
            return stack_value


def extract_challenges_results_from_json(json_path):
    challenges = []
    with open(json_path, "r", encoding="UTF-8") as json_file:
        project_reports = json.load(json_file)
    for key, reports in project_reports.items():
        if key == "reports":
            for report in reports:
                for report_key, value in report.items():
                    if report_key == "challenges":
                        challenges.extend(value)
    return challenges


def test_smoke_plugins_command():
    # given
    command_line_arguments = ["plugins"]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    escaped_stdout = remove_color_codes(result.stdout)
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Available Plugins" in escaped_stdout
    assert "IdentifierPlugin" in escaped_stdout
    assert "IdentifierProcessPlugin" in escaped_stdout


def test_plugins_command_single_line_docstring():
    # given
    command_line_arguments = ["plugins"]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    escaped_stdout = remove_color_codes(result.stdout)
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "JavaIdentifierPlugin" in escaped_stdout
    assert "Identifies Java" in escaped_stdout


def test_plugins_command_multiline_docstring():
    # given
    command_line_arguments = ["plugins"]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    escaped_stdout = remove_color_codes(result.stdout)
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Junit4IgnoredTests" in escaped_stdout
    assert "Detect test cases" in escaped_stdout
    assert "source code" in escaped_stdout


def test_identify_stack_command_with_empty_folder(empty_folder):
    # given
    command_line_arguments = ["identify-stack", empty_folder]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No projects found" in result.stdout


def test_identify_stack_command_from_empty_repository(empty_folder, make_git_repo):
    # given
    empty_repo = make_git_repo("hello-world")
    command_line_arguments = [
        "identify-stack",
        empty_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No projects found" in result.stdout


def test_smoke_identify_stack_command_2_different_projects(
    simple_asp_net_and_java_projects_paths_str,
):
    # given
    asp_net_path, java_path = simple_asp_net_and_java_projects_paths_str
    command_line_arguments = [
        "identify-stack",
        asp_net_path,
        java_path,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Finished!" in result.stdout


def test_identify_stack_command_from_java_repository_into_empty_folder(
    empty_folder, make_git_repo
):
    # given
    java_repo = make_git_repo("java_repo")

    command_line_arguments = [
        "identify-stack",
        java_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Project Index java" in result.stdout


def test_identify_stack_command_with_git_url_argument(
    make_git_repo_with_base_path, make_git_url_with_ip_address
):
    # Given
    repo_path = make_git_repo_with_base_path("local_repo")
    url = make_git_url_with_ip_address + repo_path
    command_line_arguments = ["identify-stack", url]
    clone_path = Path("./local_repo")

    # When
    result = runner.invoke(app, command_line_arguments, input="1\n")
    shutil.rmtree(clone_path)

    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No projects found" in result.stdout


def test_identify_stack_command_with_force_parameter(
    make_git_repo_with_base_path, make_git_url_with_ip_address
):
    # Given
    repo_path = make_git_repo_with_base_path("local_repo")
    url = make_git_url_with_ip_address + repo_path
    command_line_arguments = ["identify-stack", "--force", url]
    clone_path = Path("./local_repo")

    # When
    result = runner.invoke(app, command_line_arguments)
    shutil.rmtree(clone_path)

    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No projects found" in result.stdout


def test_identify_stack_command_with_2_urls(
    make_git_repo_with_base_path, make_git_url_with_ip_address
):
    # Given
    local_repo_path = make_git_repo_with_base_path("local_repo")
    local_repo_url = make_git_url_with_ip_address + local_repo_path

    java_repo_path = make_git_repo_with_base_path("java_repo")
    java_repo_url = make_git_url_with_ip_address + java_repo_path

    command_line_arguments = ["identify-stack", local_repo_url, java_repo_url]
    clone_path = Path("./local_repo").resolve()
    clone_path2 = Path("./java_repo").resolve()
    expected_message = f"local_repo will be cloned in {str(clone_path)}"
    expected_message2 = f"java_repo will be cloned in {str(clone_path2)}"

    # When
    result = runner.invoke(app, command_line_arguments, input="1\n")
    shutil.rmtree(clone_path)
    shutil.rmtree(clone_path2)

    message_result = result.stdout.replace("\n", "")
    assert expected_message in message_result
    assert expected_message2 in message_result
    assert result.exit_code == SUCCESS_EXIT_CODE


def test_identify_stack_command_with_url_and_folder(
    make_git_repo_with_base_path, make_git_url_with_ip_address, make_git_repo
):
    # Give
    local_repo_path = make_git_repo_with_base_path("local_repo")
    local_repo_url = make_git_url_with_ip_address + local_repo_path

    java_repo = make_git_repo("java_repo")

    command_line_arguments = ["identify-stack", "--force", local_repo_url, java_repo]
    clone_path = Path("./local_repo").resolve()
    expected_message = f"local_repo will be cloned in {str(clone_path)}"
    expected_message2 = f"{java_repo} will be included in the analysis"

    # When
    result = runner.invoke(app, command_line_arguments)
    shutil.rmtree(clone_path)

    # Then
    result_message = remove_color_codes(result.stdout.replace("\n", ""))
    assert expected_message in result_message
    assert expected_message2 in result_message
    assert result.exit_code == SUCCESS_EXIT_CODE


def test_identify_stack_command_prompt_input_1(
    make_git_repo_with_base_path, make_git_url_with_ip_address
):
    # Given
    local_repo_path = make_git_repo_with_base_path("local_repo")
    local_repo_url = make_git_url_with_ip_address + local_repo_path

    repo_name = "local_repo"
    command_line_arguments = ["identify-stack", local_repo_url]
    clone_path = (Path(".") / repo_name).resolve()
    clone_path_str = str(clone_path)
    expected_message = f"{repo_name} will be cloned in {clone_path_str}"

    # When
    result = runner.invoke(app, command_line_arguments, input="1\n")
    shutil.rmtree(clone_path)

    message_result = result.stdout.replace("\n", "")
    assert expected_message in message_result


def test_identify_stack_command_prompt_input_2(
    make_git_repo_with_base_path, make_git_url_with_ip_address, mock_input
):
    # Given
    local_repo_path = make_git_repo_with_base_path("local_repo")
    local_repo_url = make_git_url_with_ip_address + local_repo_path
    repo_name = "local_repo"

    command_line_arguments = ["identify-stack", local_repo_url]
    clone_path = (Path("../projetos/teste") / repo_name).resolve()
    clone_path_str = str(clone_path)
    expected_message = f"{repo_name} will be cloned in {clone_path_str}"

    input = KeyInputs.SPACE + KeyInputs.ENTER + str(clone_path) + KeyInputs.ENTER
    mock_input.send_text(input)

    # When
    result = runner.invoke(app, command_line_arguments, input="2\n")
    shutil.rmtree(clone_path)

    message_result = remove_color_codes(result.stdout.replace("\n", ""))
    assert expected_message in message_result


def test_identify_stack_command_prompt_input_3(
    make_git_repo_with_base_path, make_git_url_with_ip_address
):
    # Given
    local_repo_path = make_git_repo_with_base_path("local_repo")
    local_repo_url = make_git_url_with_ip_address + local_repo_path
    command_line_arguments = ["identify-stack", local_repo_url]

    # When
    result = runner.invoke(app, command_line_arguments, input="3\n")
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert "Canceled" in result.stdout


def test_identify_stack_command_from_invalid_repo(empty_folder, invalid_repo):
    # given
    expected_error_message = "Invalid git url or directory"
    command_line_arguments = [
        "identify-stack",
        invalid_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments, input="1\n")
    error_message = str(result.exception.args[0])
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert expected_error_message in error_message


def test_path_validate_with_relative_path():
    # Given
    path = "cplighthouse.html"

    # When
    path_received = html_report_path_verification(path)

    # Then
    assert path == path_received


def test_path_validate_with_absolute_path():
    # Given
    path = "/home/pedro/cplighthouse/cplighthouse.html"

    # When
    path_received = html_report_path_verification(path)

    # Then
    assert path == path_received


def test_path_verification_without_html_extension():
    # Given
    path = "cplighthouse.py"
    expected = "cplighthouse.py is not an html filename."

    # When
    with pytest.raises(BadParameter) as error:
        html_report_path_verification(path)
    result = str(error.value)

    # Then
    assert result == expected


def test_path_verification_with_invalidate_relative_path():
    # Given
    path = "cplighthou?e.html"
    expected = "[PV1100] invalid characters found: invalids=('?')"
    expected += ", value='cplighthou?e.html', platform=Windows"

    # When
    with pytest.raises(BadParameter) as error:
        html_report_path_verification(path)
    result = str(error.value)

    # Then
    assert result == expected


def test_path_verification_with_invalidate_absolute_path():
    # Given
    path = "/home/pedro:/cplighthouse/cplighthouse.html"
    error_expected = "[Errno 2] No such file or directory: "
    error_expected += "'/home/pedro:/cplighthouse/cplighthouse.html'"

    # When
    path_received = html_report_path_verification(path)

    # Then
    assert path_received == path

    # When
    with pytest.raises(FileNotFoundError) as error:
        creating_report(None, path)
    result = str(error.value)

    # Then
    assert result == error_expected


def test_html_parameter_should_be_none(
    asp_net_project_and_package_reference_path_str_fixture,
):
    # given
    command_line_arguments = [
        "identify-stack",
        asp_net_project_and_package_reference_path_str_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Writing Html Report to" not in result.stdout


def test_smoke_detect_tcs_command_empty_project_should_return_no_tcs(empty_folder: str):
    # given
    command_line_arguments = [
        "detect-tcs",
        empty_folder,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Technical Challenges detection finished" in result.stdout


def test_detect_tcs_command_with_empty_folder(empty_folder):
    # given
    command_line_arguments = ["detect-tcs", empty_folder]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No technical challenges detected" in result.stdout


def test_detect_tcs_command_with_json_output(
    java_test_project_with_one_tc_fixture,
    json_output_tc_detection_path_fixture,
):
    # given
    html_report = Path("cplighthouse_tc_data.html")  # TODO remove
    command_line_arguments = [
        "detect-tcs",
        java_test_project_with_one_tc_fixture,
        "--json-output",
        json_output_tc_detection_path_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    challenges = extract_challenges_results_from_json(
        json_output_tc_detection_path_fixture
    )
    challenge_count = len(challenges)

    remove(html_report)
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert challenge_count == 1


def test_detect_tcs_command_from_pytest_project_with_one_tc(
    simple_pytest_project_with_one_tc,
    json_output_tc_detection_path_fixture,
):

    # given
    command_line_argument = [
        "detect-tcs",
        simple_pytest_project_with_one_tc,
        "--json-output",
        json_output_tc_detection_path_fixture,
    ]
    # when
    result = runner.invoke(app, command_line_argument)
    # then
    challenges = extract_challenges_results_from_json(
        json_output_tc_detection_path_fixture
    )
    challenge_count = len(challenges)

    assert result.exit_code == SUCCESS_EXIT_CODE
    assert challenge_count == 1
