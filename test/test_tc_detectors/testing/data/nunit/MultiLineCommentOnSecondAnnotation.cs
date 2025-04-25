using NUnit.Framework;

namespace ExampleTests
{
    [TestFixture]
    public class MathTests
    {
        [Test]
        [Ignore("skip reason")]
        /**
         * This is a test method
         */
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
    }
}
