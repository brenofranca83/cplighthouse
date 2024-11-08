from pathlib import Path

import pytest

from cplighthouse.plugins.tc_detection.testing.ignored_tests.java import (
    Junit4IgnoredTestsDetector,
    Junit5IgnoredTestsDetector,
)


def junit4_ignored_tests_detector():
    return Junit4IgnoredTestsDetector()


def junit5_ignored_tests_detector():
    return Junit5IgnoredTestsDetector()


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (junit4_ignored_tests_detector, "junit4/SimpleSkippedTest.java", 1),
        (
            junit4_ignored_tests_detector,
            "junit4/OneRegularAndOneSkippedTest.java",
            1,
        ),
        (junit4_ignored_tests_detector, "junit4/SimpleTest.java", 0),
        (
            junit4_ignored_tests_detector,
            "junit4/TwoRegularAndOneSkippedTest.java",
            1,
        ),
        (junit4_ignored_tests_detector, "junit4/NonTestCase.java", 0),
        (
            junit4_ignored_tests_detector,
            "junit4/ImportJunitButNotATestCase.java",
            0,
        ),
        (
            junit4_ignored_tests_detector,
            "junit4/TwoSkippedAndOneRegularTest.java",
            2,
        ),
        (
            junit4_ignored_tests_detector,
            "junit4/TwoRegularTestsWholeClassIgnored.java",
            1,
        ),
        (
            junit4_ignored_tests_detector,
            "junit4/SingleLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit4_ignored_tests_detector,
            "junit4/MultiLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit4_ignored_tests_detector,
            "junit4/MultiLineCommentOnSecondAnnotation.java",
            1,
        ),
        (junit5_ignored_tests_detector, "junit5/SimpleTest.java", 0),
        (
            junit5_ignored_tests_detector,
            "junit5/OneRegularAndOneSkippedTest.java",
            1,
        ),
        (
            junit5_ignored_tests_detector,
            "junit5/OneRegularAndOneSkippedTestWithMessage.java",
            1,
        ),
        (
            junit5_ignored_tests_detector,
            "junit5/ImportJunitButNotATestCase.java",
            0,
        ),
        (
            junit5_ignored_tests_detector,
            "junit5/MultiLineCommentOnFirstAnnotation.java",
            1,
        ),
        (
            junit5_ignored_tests_detector,
            "junit5/MultiLineCommentOnSecondAnnotation.java",
            1,
        ),
    ],
)
def test_ignore_annotations_should_return_tcs(
    detector_builder, filename, expected, get_source_code_fixture
):
    # given
    detector = detector_builder()
    source_code = get_source_code_fixture(Path(__file__).parent / "data" / filename)
    # when
    tcs = list(detector.detect_tcs(source_code))
    # then
    assert len(tcs) == expected
