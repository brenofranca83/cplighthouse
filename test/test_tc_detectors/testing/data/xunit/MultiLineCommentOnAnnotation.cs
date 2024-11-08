using Xunit;

public class MathTests
{
    [Fact(Skip = "skip reason")]
    /**
     * This is a test method
     */
    public void TestAddition()
    {
        // given
        int a = 5;
        int b = 3;

        // when
        int result = a + b;

        // then
        Assert.Equal(8, result);
    }
}
