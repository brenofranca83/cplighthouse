using NUnit.Framework;

namespace ExampleTests
{
    [TestFixture]
    [Ignore("skip reason")]
    public class MathTests
    {
        [Test]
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

        [Test]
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
    }
}
