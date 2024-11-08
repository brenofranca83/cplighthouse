using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace MyProject.Tests
{
    [TestClass]
    public class SampleTests
    {
        [TestMethod]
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

        [TestMethod]
        [Ignore("This test is skipped.")]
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
    }
}
