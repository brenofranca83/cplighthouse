using NUnit.Framework;

public class SimpleTests
{
    [Test]
    public void Test1()
    {
        // given
        int a = 5;
        int b = 5;

        // when
        int result = a + b;

        // then
        Assert.AreEqual(10, result);
    }

    [Test]
    [Ignore("This test is skipped.")]
    public void Test2()
    {
        int x = 10;
        int y = 20;
        Assert.AreEqual(30, x + y);
    }
}
