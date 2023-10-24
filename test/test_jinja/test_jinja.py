from pathlib import Path

from cplighthouse.jinja.jinja import creating_template


def test_template_with_1_project(jinja_data_json_fixture):
    # Given
    path_data_json = jinja_data_json_fixture / "data.json"
    path_file_to_write = jinja_data_json_fixture / "output.html"

    creating_template(path_data_json, path_file_to_write)

    path_file_to_write_expected = Path(
        "./test/test_jinja/template_of_tests/expected_1_project.html"
    )

    with open(path_file_to_write, "r") as f1, open(
        path_file_to_write_expected, "r"
    ) as f2:
        content1 = f1.read()
        content2 = f2.read()

    assert content1 == content2
