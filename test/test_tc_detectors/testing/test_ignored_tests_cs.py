from pathlib import Path

import pytest

from cplighthouse.plugins.tc_detection.testing.ignored_tests.cs import (
    CSIgnoredTestDetector,
)


def cs_ignored_tests_detector():
    return CSIgnoredTestDetector()


@pytest.mark.parametrize(
    "detector_builder,filename,expected",
    [
        (
            cs_ignored_tests_detector,
            "mstest/ImportMSTestButNotATestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/OneRegularAndOneSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/SimpleTest.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/MultiLineCommentOnFirstAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/MultiLineCommentOnSecondAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/NonTestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/SimpleLineCommentOnFirstAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/TwoRegularAndOneSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/TwoRegularTestsWholeClassIgnored.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/TwoSkippedAndOneRegularTest.cs",
            2,
        ),
        (
            cs_ignored_tests_detector,
            "mstest/SimpleSkippedTestWithSwappedAnnotations.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/ImportNTestButNotATestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/OneRegularAndOneSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/SimpleSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/SimpleTest.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/OneRegularAndTwoSkippedTests.cs",
            2,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/MultiLineCommentOnFirstAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/MultiLineCommentOnSecondAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/NonTestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/SimpleLineCommentOnFirstAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/TwoRegularTestsWholeClassIgnored.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/SimpleSkippedTestWithSwappedAnnotations.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/TestAndSkipAnnotationInSameAttributeList.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "nunit/SwappedTestAndSkipAnnotationInSameAttributeList.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/SimpleSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/ImportxUnitButNotATestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/OneRegularAndOneSkippedTest.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/SimpleTest.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/MultiLineCommentOnAnnotation.cs",
            1,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/NonTestCase.cs",
            0,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/OneRegularAndTwoSkippedTests.cs",
            2,
        ),
        (
            cs_ignored_tests_detector,
            "xunit/SimpleLineCommentOnAnnotation.cs",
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
