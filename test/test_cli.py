from typer.testing import CliRunner

from cplighthouse.__init__ import __version__
from cplighthouse.cli import app

runner = CliRunner()
SUCCESS_EXIT_CODE = 0


def test_smoke_version_command():
    # given
    command_line_arguments = ["version"]
    # when
    result = runner.invoke(app, command_line_arguments)
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Version" in result.stdout
    assert __version__ in result.stdout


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
    assert "Project Index asp_net" in result.stdout
