from pathlib import Path

from cplighthouse.jinja.jinja import creating_report


def cleaned_html(html):
    # Remova espaços em branco e identação dos HTMLs
    cleaned_html = "".join(html.split())

    # Compare os HTMLs limpos
    return cleaned_html


def test_template_with_1_project(jinja_data_json_with_1_project_fixture):
    # Given
    path_data_json = jinja_data_json_with_1_project_fixture / "data.json"
    path_file_to_write = jinja_data_json_with_1_project_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_1_project.html"
    )

    # Then
    creating_report(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = cleaned_html(content1)
    content2_without_formatting = cleaned_html(content2)

    # When
    assert content1_without_formatting == content2_without_formatting


def test_template_with_nested_project(jinja_data_json_with_nested_projects_fixture):
    # Given
    path_data_json = jinja_data_json_with_nested_projects_fixture / "data.json"
    path_file_to_write = jinja_data_json_with_nested_projects_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_nested_projects.html"
    )

    # Then
    creating_report(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = cleaned_html(content1)
    content2_without_formatting = cleaned_html(content2)

    # When
    assert content1_without_formatting == content2_without_formatting


def test_template_with_2_stacks_project(jinja_data_json_with_2_stacks_project_fixture):
    # Given
    path_data_json = jinja_data_json_with_2_stacks_project_fixture / "data.json"
    path_file_to_write = jinja_data_json_with_2_stacks_project_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_2_stacks.html"
    )

    # Then
    creating_report(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = cleaned_html(content1)
    content2_without_formatting = cleaned_html(content2)

    # When
    assert content1_without_formatting == content2_without_formatting


def test_template_with_2_stacks_and_nested_projects(
    jinja_data_json_with_2_stacks_and_projects_fixture,
):
    # Given
    path_data_json = jinja_data_json_with_2_stacks_and_projects_fixture / "data.json"
    path_file_to_write = (
        jinja_data_json_with_2_stacks_and_projects_fixture / "output.html"
    )
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_2_stacks_with_nested_projects.html"
    )

    # Then
    creating_report(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = cleaned_html(content1)
    content2_without_formatting = cleaned_html(content2)

    # When
    assert content1_without_formatting == content2_without_formatting


def test_template_with_3_stacks(
    jinja_data_json_with_3_stacks_fixture,
):
    # Given
    path_data_json = jinja_data_json_with_3_stacks_fixture / "data.json"
    path_file_to_write = jinja_data_json_with_3_stacks_fixture / "output.html"
    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_3_stacks.html"
    )

    # Then
    creating_report(path_data_json, path_file_to_write)

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    content1_without_formatting = cleaned_html(content1)
    content2_without_formatting = cleaned_html(content2)

    # When
    assert content1_without_formatting == content2_without_formatting
