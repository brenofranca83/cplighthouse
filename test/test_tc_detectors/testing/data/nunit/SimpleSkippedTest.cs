using NUnit.Framework;

public class SimpleTest
{
    [Test]
    [Ignore("Skipping this test.")]
    public void SkippedTest()
    {
        int a = 5;
        int b = 10;
        int result = a + b;

        Assert.AreEqual(15, result);
    }
}
