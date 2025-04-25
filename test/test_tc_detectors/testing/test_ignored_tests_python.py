from test.test_tc_detectors.testing.test_ignored_tests_java import get_source_code

import pytest

from cplighthouse.plugins.tc_detection.testing.ignored_tests.python import (
    PytestIgnoredTestDetector,
)


def pytest_ignored_tests_detector():
    return PytestIgnoredTestDetector()


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (pytest_ignored_tests_detector, "pytest/tests/test_simple_skipped_test.py", 1),
        (pytest_ignored_tests_detector, "pytest/tests/test_three_skipped_tests.py", 3),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_one_regular_and_one_skipped_test.py",
            1,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_skipped_parametized_test.py",
            1,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_single_line_comment_on_skip_annotation.py",
            1,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_single_skipped_test_without_reson_argument.py",
            1,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_skipped_parametized_test_case.py",
            1,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/test_non_test_case.py",
            0,
        ),
        (
            pytest_ignored_tests_detector,
            "pytest/tests/valid_tests_within_invalid_test_file.py",
            0,
        ),
    ],
)
def test_ignore_annotations_should_return_tcs(detector_builder, filename, expected):
    # given
    detector = detector_builder()
    source_code = get_source_code(filename)
    # when
    tcs = list(detector.detect_tcs(source_code))
    # then
    assert len(tcs) == expected
