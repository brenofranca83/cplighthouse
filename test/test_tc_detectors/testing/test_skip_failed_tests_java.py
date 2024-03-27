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
    "filename", ["SimpleSkipedTest.java", "OneRegularAndOneSkipedTest.java"]
)
def test_1_ignore_annotation_should_return_1_tc(
    filename, java_skip_failed_tests_detector
):
    # given
    source_code = get_source_code(filename)
    expected = 1
    # when
    tcs = java_skip_failed_tests_detector.detect_tcs(source_code)
    # then
    assert expected == len(tcs)
