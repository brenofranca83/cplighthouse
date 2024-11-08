using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace MyProject.Tests
{
    [TestClass]
    public class SimpleClass
    {

        // MSTest will not recognize this as a test
        public void Addition_ShouldReturnCorrectSum()
        {
            // given
            int a = 5;
            int b = 10;
            int expectedSum = 15;

            // then
            int actualSum = a + b;

            // when
            Assert.AreEqual(expectedSum, actualSum, "The addition did not return the expected result.");
        }
    }
}
