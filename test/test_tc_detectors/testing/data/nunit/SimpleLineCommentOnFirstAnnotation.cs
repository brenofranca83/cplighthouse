using NUnit.Framework;

namespace ExampleTests
{
    [TestFixture]
    public class MathTests
    {
        [Test]
        // single line comment
        [Ignore("skip reason")]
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
