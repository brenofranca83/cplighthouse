import junit.framework.Test;
import org.junit.Ignore;

public class SimpleTest {
    protected int fValue1;
    protected int fValue2;

    @Ignore
    @Test
    /**
     * This is a test method.
     */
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
