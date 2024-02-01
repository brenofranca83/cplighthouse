from pathlib import Path

import pytest
from typer import BadParameter

from cplighthouse.cli import html_report_path_verification
from cplighthouse.jinja.jinja import creating_report


def cleaned_html(html):
    return "".join(html.split())


def template(project_metadata, expected_html_path):
    # Given
    path_file_to_write = Path("cplighthouse.html")

    # When
    creating_report(project_metadata, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(Path(expected_html_path), "r") as f2:
        content1 = cleaned_html(f1.read())
        content2 = cleaned_html(f2.read())

    # Then
    assert content1 == content2


@pytest.mark.parametrize(
    "jinja_data_json_fixture, expected_html_path",
    [
        (
            "jinja_project_metadata_with_1_project_fixture",
            "./test/test_jinja/template_of_tests/expected_1_project.html",
        ),
        (
            "jinja_project_metadata_with_nested_projects_fixture",
            "./test/test_jinja/template_of_tests/expected_nested_projects.html",
        ),
        (
            "jinja_project_metadata_with_2_stacks_fixture",
            "./test/test_jinja/template_of_tests/expected_2_stacks.html",
        ),
        (
            "jinja_project_metadata_with_2_stacks_and_projects_fixture",
            "./test/test_jinja/template_of_tests/expected_2_stacks_with_nested_projects.html",
        ),
        (
            "jinja_project_metadata_with_3_stacks_fixture",
            "./test/test_jinja/template_of_tests/expected_3_stacks.html",
        ),
    ],
)
def test_template_parametrized(jinja_data_json_fixture, expected_html_path, request):
    project_metadata = request.getfixturevalue(jinja_data_json_fixture)
    template(project_metadata, expected_html_path)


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
