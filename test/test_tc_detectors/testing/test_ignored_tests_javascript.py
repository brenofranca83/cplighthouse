from pathlib import Path

import pytest

from cplighthouse.core.abstract_layer import SourceFile
from cplighthouse.plugins.tc_detection.testing.ignored_tests.javascript import (
    JavaScriptIgnoredTestsDetector,
)


def java_script_ignored_tests_detector():
    return JavaScriptIgnoredTestsDetector()


def get_source_code(file_name) -> SourceFile:
    source_code_path = Path(__file__).parent / "data" / file_name
    source_code_str = source_code_path.read_text()
    source_code = SourceFile(source_code_path, source_code_str)
    return source_code


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (
            java_script_ignored_tests_detector,
            "jest/SimpleSkipped.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/SkippedTestWithinAParametizedDescribe.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/MultipleArgumentIgnoredTest.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/ParametizedSkipped.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/Simple.test.js",
            0,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/SkippedTestWithinARegularFunction.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/MissingSuffixTest.js",
            0,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/TwoSkipped.test.js",
            2,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/SkippedTestWithinADescribeStatement.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jest/SkippedTestWithinTwoDescribeStatements.test.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "mochajs/test/SimpleSkippedTest.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "mochajs/test/SkippedTestWithinAParametizedDescribe.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/SimpleSkippedTest.spec.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/ParametizedSkippedTest.spec.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/SimpleTest.spec.js",
            0,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/TestOutsideTestFolder.spec.js",
            0,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/MissingSuffixTest.js",
            0,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/TwoSkippedTests.spec.js",
            2,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/SkippedTestWithinADescribeStatement.spec.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/SkippedTestWithinAParametizedDescribe.spec.js",
            1,
        ),
        (
            java_script_ignored_tests_detector,
            "jasmine/spec/SkippedTestWithinTwoDescribeStatements.spec.js",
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
