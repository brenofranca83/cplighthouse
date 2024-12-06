from pathlib import Path

import pytest

from cplighthouse.core.abstract_layer import SourceFile
from cplighthouse.plugins.tc_detection.testing.ignored_tests.javascript import (
    JestIgnoredTestsDetector,
)


def jest_ignored_tests_detector():
    return JestIgnoredTestsDetector()


def get_source_code(file_name) -> SourceFile:
    source_code_path = Path(__file__).parent / "data" / file_name
    source_code_str = source_code_path.read_text()
    source_code = SourceFile(source_code_path, source_code_str)
    return source_code


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (
            jest_ignored_tests_detector,
            "jest/SimpleSkipped.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/SkippedTestWithinAParametizedDescribe.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/MultipleArgumentIgnoredTest.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/ParametizedSkipped.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/Simple.test.js",
            0,
        ),
        (
            jest_ignored_tests_detector,
            "jest/SimpleRegularFunctionSkipped.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/SimpleSkippedTest.js",
            0,
        ),
        (
            jest_ignored_tests_detector,
            "jest/TwoSkipped.test.js",
            2,
        ),
        (
            jest_ignored_tests_detector,
            "jest/SkippedTestWithinADescribeStatement.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "jest/SkippedTestWithinTwoDescribeStatements.test.js",
            1,
        ),
        (
            jest_ignored_tests_detector,
            "mochajs/test/SimpleSkippedTest.js",
            1,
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
