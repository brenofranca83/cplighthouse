def test_package_json_should_return_1_stack(
    angular_project_with_13_src_files_fixture,
    angular_identifier,
):
    # when
    stack_list = angular_identifier.identify_stack(
        angular_project_with_13_src_files_fixture
    )
    # then
    assert len(stack_list) == 1


def test_package_json_should_return_2_stacks(
    two_angular_project_with_26_src_files_fixture,
    angular_identifier,
):
    # when
    stack_list = angular_identifier.identify_stack(
        two_angular_project_with_26_src_files_fixture
    )
    # then
    assert len(stack_list) == 2


def test_package_json_should_detect_the_correct_stack(
    angular_project_with_13_src_files_fixture,
    angular_identifier,
):
    # when
    [stack] = angular_identifier.identify_stack(
        angular_project_with_13_src_files_fixture
    )
    # then
    assert stack["type"] == "angular"


def test_package_json_should_detect_13_source_files(
    angular_project_with_13_src_files_fixture,
    angular_identifier,
):
    # when
    [stack] = angular_identifier.identify_stack(
        angular_project_with_13_src_files_fixture
    )
    # then
    assert len(stack["source_files"]) == 13


def test_package_json_should_detect_a_specific_dependency(
    angular_project_with_13_src_files_fixture,
    angular_identifier,
):
    # when
    [stack] = angular_identifier.identify_stack(
        angular_project_with_13_src_files_fixture
    )
    # then
    assert {"name": "rxjs", "version": "~7.8.0"} in stack["dependencies"]


def test_package_json_should_detect_26_source_files(
    two_angular_project_with_26_src_files_fixture,
    angular_identifier,
):
    # when
    [stack1, stack2] = angular_identifier.identify_stack(
        two_angular_project_with_26_src_files_fixture
    )
    # then
    list1 = stack1["source_files"]
    list2 = stack2["source_files"]
    whole_list = list1 + list2
    assert len(whole_list) == 26


def test_package_json_should_detect_22_dependencies(
    angular_project_with_13_src_files_fixture,
    angular_identifier,
):
    # when
    [stack] = angular_identifier.identify_stack(
        angular_project_with_13_src_files_fixture
    )
    # then
    assert len(stack["dependencies"]) == 22


def test_package_json_should_detect_13_src_files_even_with_node_modules(
    angular_project_with_node_modules_fixture,
    angular_identifier,
):
    # when
    [stack] = angular_identifier.identify_stack(
        angular_project_with_node_modules_fixture
    )
    # then
    assert len(stack["source_files"]) == 13


def test_other_package_json_should_not_detect_angular(
    other_framework_project_fixture,
    angular_identifier,
):
    # when
    stack_list = angular_identifier.identify_stack(other_framework_project_fixture)
    # then
    assert not stack_list


def test_other_package_json_with_node_modules_should_not_detect_angular(
    other_framework_project_with_node_modules_fixture,
    angular_identifier,
):
    # when
    stack_list = angular_identifier.identify_stack(
        other_framework_project_with_node_modules_fixture
    )
    # then
    assert not stack_list
