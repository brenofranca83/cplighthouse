def test_java_plugin_name(java_identifier):
    # when
    expected = "java"
    plugin_type = java_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_simple_project_should_return_1_stack(
    java_project_fixture,
    java_identifier,
):
    # when
    stack_list = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(stack_list) == 1


def test_simple_project_should_detect_the_correct_stack(
    java_project_fixture,
    java_identifier,
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert project.project_type.name == "java"


def test_simple_project_should_detect_2_java_files(
    java_project_fixture,
    java_identifier,
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(project.project_data.source_files) == 2


def test_simple_project_should_detect_lombok_dependency(
    java_project_fixture, java_identifier, lombok_dependency_fixture
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert lombok_dependency_fixture in project.project_data.dependencies


def test_simple_project_should_detect_4_dependencies(
    java_project_fixture, java_identifier
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert len(project.project_data.dependencies) == 4


def test_simple_project_should_detect_junit_dependency(
    java_project_fixture, java_identifier, junit_dependency_fixture
):
    # when
    [project] = java_identifier.identify_stack(java_project_fixture)
    # then
    assert junit_dependency_fixture in project.project_data.dependencies


def test_gradle_java_plugin_name(gradle_java_identifier):
    # when
    expected = "java"
    plugin_type = gradle_java_identifier.get_project_type()
    # then
    assert expected == plugin_type.name


def test_gradle_simple_project_should_detect_java_stack(
    make_gradle_project,
    gradle_java_identifier,
):
    # given
    gradle_project = make_gradle_project("gradle-simple-project")
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_project)
    # then
    assert project.project_type.name == "java"


def test_gradle_simple_project_should_return_1_stack(
    make_gradle_project,
    gradle_java_identifier,
):
    # given
    gradle_project = make_gradle_project("gradle-simple-project")
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_project)
    # then
    assert len(stack_list) == 1


def test_gradle_simple_project_should_detect_1_dependencies(
    make_gradle_project, gradle_java_identifier
):
    # given
    gradle_project = make_gradle_project("gradle-simple-project")
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_project)
    # then
    assert len(project.project_data.dependencies) == 1


def test_gradle_multi_project_should_return_1_stack(
    make_gradle_project,
    gradle_java_identifier,
):
    # given
    gradle_project = make_gradle_project("gradle-multi-project")
    # when
    stack_list = gradle_java_identifier.identify_stack(gradle_project)
    # then
    assert len(stack_list) == 1


def test_gradle_multi_project_should_detect_7_dependencies(
    make_gradle_project, gradle_java_identifier
):
    # given
    gradle_project = make_gradle_project("gradle-multi-project")
    # when
    [project] = gradle_java_identifier.identify_stack(gradle_project)
    # then
    assert len(project.project_data.dependencies) == 7
