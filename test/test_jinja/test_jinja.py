from pathlib import Path

from cplighthouse.jinja.jinja import creating_template


def remove_whitespace(text):
    return "".join(text.split())


def test_template_with_1_project(jinja_data_json_fixture):
    # Given
    path_data_json = jinja_data_json_fixture / "data.json"
    path_file_to_write = jinja_data_json_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_1_project.html"
    )

    # Then
    creating_template(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = remove_whitespace(content1)
    content2_without_formatting = remove_whitespace(content2)

    # When
    assert content1_without_formatting == content2_without_formatting


def test_template_with_nested_projects(jinja_data_json_with_nested_projects_fixture):
    # Given
    path_data_json = jinja_data_json_with_nested_projects_fixture / "data.json"
    path_file_to_write = jinja_data_json_with_nested_projects_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_nested_projects.html"
    )

    # Then
    creating_template(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = remove_whitespace(content1)
    content2_without_formatting = remove_whitespace(content2)

    # When
    assert content1_without_formatting == content2_without_formatting
