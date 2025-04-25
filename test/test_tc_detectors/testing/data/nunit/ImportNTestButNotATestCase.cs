using NUnit.Framework;

public class AnotherSimpleTest
{
    // NUnit will not recognize this as a test
    public void TestMultiply()
    {
        // given
        int a = 4;
        int b = 5;

        // when
        int result = a * b;

        // then
        Assert.AreEqual(20, result);
    }
}
