using NUnit.Framework;

namespace MyProject.Tests
{
    [TestFixture]
    public class SampleTests
    {
        [Test]
        public void Addition_ShouldReturnCorrectSum()
        {
            // given
            int a = 5;
            int b = 10;
            int expectedSum = 15;

            // when
            int actualSum = a + b;

            // then
            Assert.AreEqual(expectedSum, actualSum, "The addition did not return the expected result.");
        }

        [Test]
        [Ignore("This test is skipped as part of demonstration")]
        public void Subtraction_ShouldReturnCorrectDifference()
        {
            // given
            int a = 10;
            int b = 5;
            int expectedDifference = 5;

            // when
            int actualDifference = a - b;

            // then
            Assert.AreEqual(expectedDifference, actualDifference, "The subtraction did not return the expected result.");
        }

        [Test]
        [Ignore("This test is skipped as part of demonstration")]
        public void Multiplication_ShouldReturnCorrectProduct()
        {
            // given
            int a = 3;
            int b = 4;
            int expectedProduct = 12;

            // when
            int actualProduct = a * b;

            // then
            Assert.AreEqual(expectedProduct, actualProduct, "The multiplication did not return the expected result.");
        }
    }
}
