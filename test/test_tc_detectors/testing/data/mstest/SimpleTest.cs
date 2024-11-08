using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace MyProject.Tests
{
    [TestClass]
    public class SampleTests
    {
        [TestMethod]
        public void Addition_ShouldReturnCorrectSum()
        {
            // Arrange
            int a = 5;
            int b = 10;
            int expectedSum = 15;

            // Act
            int actualSum = a + b;

            // Assert
            Assert.AreEqual(expectedSum, actualSum, "The addition did not return the expected result.");
        }
    }
}
