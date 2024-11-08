using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace ExampleTests
{
    [TestClass]
    public class MathTests
    {
        [TestMethod]
        public void TestAddition()
        {
            // given
            int a = 5;
            int b = 3;

            // when
            int result = a + b;

            // then
            Assert.AreEqual(8, result);
        }

        [TestMethod]
        public void TestSubtraction()
        {
            // given
            int a = 10;
            int b = 4;

            // when
            int result = a - b;

            // then
            Assert.AreEqual(6, result);
        }

        [TestMethod]
        [Ignore("This test is skipped.")]
        public void TestMultiplication()
        {
            // given
            int a = 2;
            int b = 3;

            // when
            int result = a * b;

            // then
            Assert.AreEqual(6, result);
        }
    }
}
