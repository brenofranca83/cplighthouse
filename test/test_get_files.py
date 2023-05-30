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


def build_java_project_with_lower_case_path_to_be_ignored(project_builder):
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


def build_java_project_with_camel_case_path_to_be_ignored(project_builder):
    java_project = project_builder(
        {
            "pom.xml": None,
            "src/main/java/com/mycompany/app/App.java": None,
            "src/test/java/com/mycompany/app/AppTest.java": None,
            "PathToBeIgnored/src/main/java/app/App2.java": None,
            "PathToBeIgnored/src/test/java/app/AppTest2.java": None,
        }
    )
    return java_project


def build_simple_javascript_project(project_builder):
    java_project = project_builder(
        {
            "package.json": None,
            "src/main/index.html": None,
            "src/main/index.css": None,
            "src/main/mycompany/app/App.js": None,
            "src/test/mycompany/app/AppTest.js": None,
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
    java_project = build_java_project_with_lower_case_path_to_be_ignored(
        project_builder
    )
    # when
    files = get_files(
        folder=java_project, patterns=extensions, forbidden_paths=forbidden_paths
    )
    # then
    assert len(files) == 2


def test_should_return_4_files_that_match_all_extensions(
    project_builder,
):
    # given
    extensions = ["js", ".html", "CSS"]
    java_project = build_simple_javascript_project(project_builder)
    # when
    files = get_files(java_project, extensions)
    # then
    assert len(files) == 4


def test_should_ignore_forbidden_paths_case_sensitive(
    project_builder,
):
    # given
    extensions = ["java"]
    forbidden_paths = ["PathToBeIgnored"]
    java_project = build_java_project_with_camel_case_path_to_be_ignored(
        project_builder
    )
    # when
    files = get_files(java_project, extensions, forbidden_paths=forbidden_paths)
    # then
    assert len(files) == 2


def test_should_not_ignore_forbidden_paths_with_wrong_case(
    project_builder,
):
    # given
    extensions = ["java"]
    forbidden_paths = ["pathtobeignored"]
    java_project = build_java_project_with_camel_case_path_to_be_ignored(
        project_builder
    )
    # when
    files = get_files(java_project, extensions, forbidden_paths=forbidden_paths)
    # then
    assert len(files) == 4


def test_should_find_exact_file_name(project_builder):
    # given
    patterns = ["pom.xml"]
    java_project = build_simple_java_project(project_builder)
    # when
    files = get_files(java_project, patterns, exact_name=True)
    # then
    assert len(files) == 1
