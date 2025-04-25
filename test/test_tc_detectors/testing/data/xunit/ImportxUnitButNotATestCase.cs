using Xunit;

public class SimpleClass
{
    protected int fValue1;
    protected int fValue2;

    // xUnit will not recognize it as a test
    public void TestAdd()
    {
        // given
        fValue1 = 2;
        fValue2 = 4;

        // when
        int result = fValue1 + fValue2;

        // then
        Assert.True(result == 6);
    }
}
