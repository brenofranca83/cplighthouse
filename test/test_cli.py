import json
import re

from typer.testing import CliRunner

from cplighthouse.__init__ import __version__
from cplighthouse.cli import app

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
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert "Error" in result.stdout
    assert "Missing argument 'FOLDER'." in result.stdout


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
        empty_folder,
        "--git-url",
        empty_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "No projects found" in result.stdout


def test_identify_stack_command_from_empty_repository_into_populated_folder_should_fail(
    populated_folder, make_git_repo
):
    # given
    empty_repo = make_git_repo("hello-world")
    command_line_arguments = [
        "identify-stack",
        populated_folder,
        "--git-url",
        empty_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    error_message = result.exception.args[0]
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert "Clone path is not empty" in error_message


def test_identify_stack_command_from_java_repository_into_empty_folder(
    empty_folder, make_git_repo
):
    # given
    java_repo = make_git_repo("java_repo")
    command_line_arguments = [
        "identify-stack",
        empty_folder,
        "--git-url",
        java_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Project Index java" in result.stdout


def test_identify_stack_command_from_invalid_repo(empty_folder, invalid_repo):
    # given
    expected_error_message = f"repository '{invalid_repo}' does not exist"
    command_line_arguments = [
        "identify-stack",
        empty_folder,
        "--git-url",
        invalid_repo,
    ]
    # when
    result = runner.invoke(app, command_line_arguments)
    error_message = result.exception.args[1]
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert expected_error_message in error_message
