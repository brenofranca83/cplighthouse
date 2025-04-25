using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace MyProject.Tests
{
    [TestClass]
    public class SampleTests
    {
        [TestMethod]
        // a single comment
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
