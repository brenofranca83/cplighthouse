import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.assertTrue;

public class SimpleClass {
    protected int fValue1;
    protected int fValue2;

    // junit5 will not recognize this as a test
    public void testAdd() {
        // given
        fValue1 = 2;
        fValue2 = 4;
        // when
        double result = fValue1 + fValue2;
        // then
        assertTrue(result == 6);
    }

}
