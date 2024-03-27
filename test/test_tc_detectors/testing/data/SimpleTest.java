import junit.framework.Test;

public class SimpleTest {
    protected int fValue1;
    protected int fValue2;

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
