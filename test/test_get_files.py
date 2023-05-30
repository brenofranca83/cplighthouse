from cplighthouse.core.stack_identifiers import get_files


def test_empty_folder_java_extension_no_forbidden_path(data_folder_fixture):
    # given
    extensions = [".java"]
    # when
    files = get_files(data_folder_fixture, extensions)
    # then
    assert files == []
