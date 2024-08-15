import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertTrue;

class SimpleTest {
  protected int fValue1;
  protected int fValue2;

  @Disabled
  /**
   * This is a test method.
   */
  @Test
  void testWillBeSkipped() {
    // given
    fValue1 = 2;
    fValue2 = 4;
    // when
    double result = fValue1 + fValue2;
    // then
    assertTrue(result == 6);
  }
}
