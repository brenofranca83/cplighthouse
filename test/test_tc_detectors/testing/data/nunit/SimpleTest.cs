using NUnit.Framework;

public class SimpleTest
{
    [Test]
    public void AdditionTest()
    {
        // given
        int num1 = 3;
        int num2 = 7;

        // when
        int result = num1 + num2;

        // then
        Assert.AreEqual(10, result);
    }
}
