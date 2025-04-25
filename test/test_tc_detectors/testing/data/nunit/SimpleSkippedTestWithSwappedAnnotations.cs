using NUnit.Framework;

public class SimpleTest
{
    [Ignore("Skipping this test.")]
    [Test]
    public void SkippedTest()
    {
        int a = 5;
        int b = 10;
        int result = a + b;

        Assert.AreEqual(15, result);
    }
}
