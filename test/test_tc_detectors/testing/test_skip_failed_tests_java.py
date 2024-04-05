from pathlib import Path

import pytest

from cplighthouse.plugins.tc_detection.testing.skip_failed_tests.java import (
    JavaSkipFailedTestsDetector,
)


def get_source_code(file_name) -> str:
    source_code_path = Path(__file__).parent / "data" / file_name
    source_code_str = source_code_path.read_text()
    return source_code_str


@pytest.fixture
def java_skip_failed_tests_detector():
    return JavaSkipFailedTestsDetector()


@pytest.mark.parametrize(
    "filename,expected",
    [
        ("SimpleSkipedTest.java", 1),
        ("OneRegularAndOneSkipedTest.java", 1),
        ("SimpleTest.java", 0),
        ("TwoRegularAndOneSkipedTest.java", 1),
        ("NonTestCase.java", 0),
        ("ImportJunitButNotATestCase.java", 0),
        ("TwoSkipedAndOneRegularTest.java", 2),
        ("TwoRegularTestsWholeClassIgnored.java", 1),
    ],
)
def test_ignore_annotations_should_return_tcs(
    filename, expected, java_skip_failed_tests_detector
):
    # given
    source_code = get_source_code(filename)
    # when
    tcs = java_skip_failed_tests_detector.detect_tcs(source_code)
    # then
    assert len(tcs) == expected
