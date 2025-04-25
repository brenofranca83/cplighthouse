using NUnit.Framework;

public class SimpleTest
{
    [TestCase(-1)]
    [Ignore("skip reason")]
    [TestCase(0)]
    [TestCase(1)]

    public void IsPrime_ValuesLessThan2_ReturnFalse(int value)
    {
        var result = _primeService?.IsPrime(value);

        Assert.That(result, Is.False, $"{value} should not be prime");
    }
}
