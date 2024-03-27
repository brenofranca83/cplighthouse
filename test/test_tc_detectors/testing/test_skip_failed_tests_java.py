from cplighthouse.plugins.tc_detection.testing.skip_failed_tests.java import (
    JavaSkipFailedTestsDetector,
)


def test_1_ignore_annotation_should_return_1_tc():
    # given
    java_test_case_single_skip_test = """
    import junit.framework.Test;
    import org.junit.Ignore;

    public class SimpleTest {
        protected int fValue1;
        protected int fValue2;

        @Ignore
        @Test
        public void testAdd() {
            //given
            fValue1 = 2;
            fValue2 = 4;
            //when
            double result = fValue1 + fValue2;
            //then
            assertTrue(result == 6);
        }

    }
    """
    detector = JavaSkipFailedTestsDetector()
    expected = 1
    # when
    tcs = detector.detect_tcs(java_test_case_single_skip_test)
    # then
    assert expected == len(tcs)
