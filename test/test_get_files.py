from cplighthouse.core.stack_identifiers import get_files


def test_empty_folder_java_extension_no_forbidden_path(data_folder_fixture):
    # given
    extensions = [".java"]
    # when
    files = get_files(data_folder_fixture, extensions)
    # then
    assert files == []


def test_java_folder_java_extension_no_forbidden_path_should_return_2_files(
    project_builder,
):
    # given
    extensions = ["java"]
    java_project = project_builder(
        {
            "pom.xml": None,
            "src/main/java/com/mycompany/app/App.java": None,
            "src/test/java/com/mycompany/app/AppTest.java": None,
        }
    )
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 2


def test_should_return_2_files_even_with_dotted_extension(
    project_builder,
):
    # given
    extensions = [".java"]
    java_project = project_builder(
        {
            "pom.xml": None,
            "src/main/java/com/mycompany/app/App.java": None,
            "src/test/java/com/mycompany/app/AppTest.java": None,
        }
    )
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 2
