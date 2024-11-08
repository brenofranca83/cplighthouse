using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace MyProject.Tests
{
    [TestClass]
    public class SampleTests
    {
        [TestMethod]
        [Ignore("This test is skipped.")]
        /**
        * this is a test method
        */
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
