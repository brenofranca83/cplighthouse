import junit.framework.Test;
import org.junit.Ignore;

public class SimpleTest {
    protected int fValue1;
    protected int fValue2;

    @Ignore
    @Test
    public void testSub() {
        //given
        fValue1 = 2;
        fValue2 = 4;
        //when
        double result = fValue2 - fValue1;
        //then
        assertTrue(result == 2);
    }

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

    @Test
    @Ignore
    public void testMul() {
        //given
        fValue1 = 2;
        fValue2 = 4;
        //when
        double result = fValue1 * fValue2;
        //then
        assertTrue(result == 8);
    }

}
