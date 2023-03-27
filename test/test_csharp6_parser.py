import pytest

from cdlighthouse.parsers import parse_csharp_file


@pytest.fixture
def huge_csharp_file():
    with open("test/AllInOne.cs") as source_file:
        file = source_file.read()
    return file


@pytest.mark.slow
def test_csharp_parser_smoke(huge_csharp_file):
    try:
        # given we have a huge csharp file
        # when we parse it
        parse_csharp_file(huge_csharp_file)
        # then we should not get any exceptions
    except Exception as error:
        error_msg = f"parse_csharp_file raised an exception {error}"
        pytest.fail(reason=error_msg)
