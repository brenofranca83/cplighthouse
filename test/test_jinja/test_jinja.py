import json
from pathlib import Path

import pytest

from cplighthouse.jinja.jinja import creating_report


def cleaned_html(html):
    return "".join(html.split())


def template(jinja_data_json_fixture, expected_html_path):
    # Given
    path_data_json = jinja_data_json_fixture / "data.json"
    with open(path_data_json, "r", encoding="utf-8") as file:
        json_info = json.load(file)
    path_file_to_write = Path("cplighthouse.html")

    # Then
    creating_report(json_info, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(Path(expected_html_path), "r") as f2:
        content1 = cleaned_html(f1.read())
        content2 = cleaned_html(f2.read())

    # When
    assert content1 == content2


@pytest.mark.parametrize(
    "jinja_data_json_fixture, expected_html_path",
    [
        (
            "jinja_data_json_with_1_project_fixture",
            "./test/test_jinja/template_of_tests/expected_1_project.html",
        ),
        (
            "jinja_data_json_with_nested_projects_fixture",
            "./test/test_jinja/template_of_tests/expected_nested_projects.html",
        ),
        (
            "jinja_data_json_with_2_stacks_project_fixture",
            "./test/test_jinja/template_of_tests/expected_2_stacks.html",
        ),
        (
            "jinja_data_json_with_2_stacks_and_projects_fixture",
            "./test/test_jinja/template_of_tests/expected_2_stacks_with_nested_projects.html",
        ),
        (
            "jinja_data_json_with_3_stacks_fixture",
            "./test/test_jinja/template_of_tests/expected_3_stacks.html",
        ),
    ],
)
def test_template_parametrized(jinja_data_json_fixture, expected_html_path, request):
    jinja_data_json_fixture = request.getfixturevalue(jinja_data_json_fixture)
    template(jinja_data_json_fixture, expected_html_path)
