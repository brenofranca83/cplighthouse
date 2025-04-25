using Xunit;

public class SimpleTest
{
    [Fact(Skip = "skip reason")]
    public void AdditionTest()
    {
        // given
        int num1 = 3;
        int num2 = 7;

        // then
        int result = num1 + num2;

        // when
        Assert.Equal(10, result);
    }
}
