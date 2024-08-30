from pathlib import Path

import pytest

from cplighthouse.jinja.jinja import creating_project_report, creating_report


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


def template_project_report(project_reports, expected_html_path):
    # Given
    path_file_to_write = Path("cplighthouse.html")
    # When
    creating_project_report(project_reports, path_file_to_write)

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
            "jinja_project_metadata_with_2_projects_with_the_same_name_fixture",
            "./test/test_jinja/template_of_tests/expected_2_projects_with_the_same_name.html",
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


@pytest.mark.parametrize(
    "jinja_project_report_fixture, expected_html_path",
    [
        (
            "jinja_simple_project_report",
            "./test/test_jinja/template_of_tests/expected_simple_project_report.html",
        ),
        (
            "jinja_project_report_with_5_challenges",
            "./test/test_jinja/template_of_tests/expected_project_report_with_5_challenges.html",
        ),
        (
            "jinja_project_report_with_5_projects",
            "test/test_jinja/template_of_tests/expected_project_report_with_5_projects.html",
        ),
    ],
)
def test_project_report_template(
    jinja_project_report_fixture, expected_html_path, request
):
    project_reports = request.getfixturevalue(jinja_project_report_fixture)
    template_project_report(
        project_reports,
        expected_html_path,
    )
