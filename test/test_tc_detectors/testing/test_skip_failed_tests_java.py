from pathlib import Path

import pytest

from cplighthouse.core.abstract_layer import SourceFile
from cplighthouse.plugins.tc_detection.testing.skip_failed_tests.java import (
    Junit4SkipFailedTestsDetector,
    Junit5SkipFailedTestsDetector,
)


def get_source_code(file_name) -> SourceFile:
    source_code_path = Path(__file__).parent / "data" / file_name
    source_code_str = source_code_path.read_text()
    source_code = SourceFile(source_code_path, source_code_str)
    return source_code


def junit4_skip_failed_tests_detector():
    return Junit4SkipFailedTestsDetector()


def junit5_skip_failed_tests_detector():
    return Junit5SkipFailedTestsDetector()


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (junit4_skip_failed_tests_detector, "junit4/SimpleSkippedTest.java", 1),
        (
            junit4_skip_failed_tests_detector,
            "junit4/OneRegularAndOneSkippedTest.java",
            1,
        ),
        (junit4_skip_failed_tests_detector, "junit4/SimpleTest.java", 0),
        (
            junit4_skip_failed_tests_detector,
            "junit4/TwoRegularAndOneSkippedTest.java",
            1,
        ),
        (junit4_skip_failed_tests_detector, "junit4/NonTestCase.java", 0),
        (
            junit4_skip_failed_tests_detector,
            "junit4/ImportJunitButNotATestCase.java",
            0,
        ),
        (
            junit4_skip_failed_tests_detector,
            "junit4/TwoSkippedAndOneRegularTest.java",
            2,
        ),
        (
            junit4_skip_failed_tests_detector,
            "junit4/TwoRegularTestsWholeClassIgnored.java",
            1,
        ),
        (
            junit4_skip_failed_tests_detector,
            "junit4/SingleLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit4_skip_failed_tests_detector,
            "junit4/MultiLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit4_skip_failed_tests_detector,
            "junit4/MultiLineCommentOnSecondAnnotation.java",
            1,
        ),
        (junit5_skip_failed_tests_detector, "junit5/SimpleTest.java", 0),
        (
            junit5_skip_failed_tests_detector,
            "junit5/OneRegularAndOneSkippedTest.java",
            1,
        ),
        (
            junit5_skip_failed_tests_detector,
            "junit5/OneRegularAndOneSkippedTestWithMessage.java",
            1,
        ),
        (
            junit5_skip_failed_tests_detector,
            "junit5/ImportJunitButNotATestCase.java",
            0,
        ),
        (
            junit5_skip_failed_tests_detector,
            "junit5/MultiLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit5_skip_failed_tests_detector,
            "junit5/MultiLineCommentOnSecondAnnotation.java",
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
