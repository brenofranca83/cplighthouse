from typer.testing import CliRunner

from cplighthouse.__init__ import __version__
from cplighthouse.cli import app

runner = CliRunner()
SUCCESS_EXIT_CODE = 0


def test_smoke_version_command():
    # when
    result = runner.invoke(app, ["version"])
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Version" in result.stdout
    assert __version__ in result.stdout


def test_smoke_identify_stack_command(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
):
    # when
    result = runner.invoke(
        app,
        [
            "identify-stack",
            str(simple_asp_net_project_with_3_cs_files_and_package_reference_fixture),
        ],
    )
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Finished!" in result.stdout


def test_identify_stack_should_fail_without_folder_parameter(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
):
    # when
    result = runner.invoke(app, ["identify-stack"])
    # then
    assert result.exit_code != SUCCESS_EXIT_CODE
    assert "Error" in result.stdout
    assert "Missing argument 'FOLDER'." in result.stdout


def test_smoke_identify_stack_command_with_verbose(
    simple_asp_net_project_with_3_cs_files_and_package_reference_fixture,
):
    # when
    result = runner.invoke(
        app,
        [
            "identify-stack",
            str(simple_asp_net_project_with_3_cs_files_and_package_reference_fixture),
            "--verbose",
        ],
    )
    # then
    assert result.exit_code == SUCCESS_EXIT_CODE
    assert "Project Index asp_net" in result.stdout
