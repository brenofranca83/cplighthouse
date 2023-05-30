from cplighthouse.core.stack_identifiers import get_files


def build_simple_java_project(project_builder):
    java_project = project_builder(
        {
            "pom.xml": None,
            "src/main/java/com/mycompany/app/App.java": None,
            "src/test/java/com/mycompany/app/AppTest.java": None,
        }
    )
    return java_project


def build_java_project_with_files_to_be_ignored(project_builder):
    java_project = project_builder(
        {
            "pom.xml": None,
            "src/main/java/com/mycompany/app/App.java": None,
            "src/test/java/com/mycompany/app/AppTest.java": None,
            "path_to_be_ignored/src/main/java/app/App2.java": None,
            "path_to_be_ignored/src/test/java/app/AppTest2.java": None,
        }
    )
    return java_project


def test_should_return_nothing_when_empty_folder(data_folder_fixture):
    # given
    extensions = [".java"]
    # when
    files = get_files(data_folder_fixture, extensions)
    # then
    assert files == []


def test_should_return_only_2_files_that_match_with_extension(
    project_builder,
):
    # given
    extensions = ["java"]
    java_project = build_simple_java_project(project_builder)
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 2


def test_should_return_2_files_even_with_dotted_extension(
    project_builder,
):
    # given
    extensions = [".java"]
    java_project = build_simple_java_project(project_builder)
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 2


def test_should_return_2_files_even_with_uppercase_extension(
    project_builder,
):
    # given
    extensions = ["JAVA"]
    java_project = build_simple_java_project(project_builder)
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 2


def test_should_return_2_files_ignoring_forbidden_paths(
    project_builder,
):
    # given
    extensions = ["java"]
    forbidden_paths = ["path_to_be_ignored"]
    java_project = build_java_project_with_files_to_be_ignored(project_builder)
    # when
    files = get_files(java_project, extensions, forbidden_paths)
    # then
    assert len(files) == 2
