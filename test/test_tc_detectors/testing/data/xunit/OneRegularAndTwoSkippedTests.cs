using Xunit;

public class MathTests
{
    [Fact(Skip = "skip reason")]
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

    [Fact]
    public void TestSubtraction()
    {
        // given
        int a = 10;
        int b = 4;

        // when
        int result = a - b;

        // then
        Assert.Equal(6, result);
    }

    [Fact(Skip = "skip reason")]
    public void TestMultiplication()
    {
        // given
        int a = 2;
        int b = 3;

        // when
        int result = a * b;

        // then
        Assert.Equal(6, result);
    }
}
