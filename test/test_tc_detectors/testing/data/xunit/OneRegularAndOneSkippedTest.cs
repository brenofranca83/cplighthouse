using Xunit;

public class SimpleTests
{
    [Fact]
    public void Test1()
    {
        // given
        int a = 5;
        int b = 5;

        // when
        int result = a + b;

        // then
        Assert.Equal(10, result);
    }

    [Fact(Skip = "This test is skipped.")]
    public void Test2()
    {
        int x = 10;
        int y = 20;
        Assert.Equal(30, x + y);
    }
}
