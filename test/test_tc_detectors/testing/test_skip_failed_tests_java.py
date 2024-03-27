from pathlib import Path

import pytest

from cplighthouse.plugins.tc_detection.testing.skip_failed_tests.java import (
    JavaSkipFailedTestsDetector,
)


@pytest.fixture
def source_code(request) -> str:
    marker = request.node.get_closest_marker("filename")
    if marker is None:
        raise ValueError("Missing filename marker")
    file_name = marker.args[0]
    source_code_path = Path(__file__).parent / "data" / file_name
    source_code_str = source_code_path.read_text()
    return source_code_str


@pytest.fixture
def java_skip_failed_tests_detector():
    return JavaSkipFailedTestsDetector()


@pytest.mark.filename("SimpleSkipedTest.java")
def test_1_ignore_annotation_should_return_1_tc(
    source_code, java_skip_failed_tests_detector
):
    # given
    expected = 1
    # when
    tcs = java_skip_failed_tests_detector.detect_tcs(source_code)
    # then
    assert expected == len(tcs)
