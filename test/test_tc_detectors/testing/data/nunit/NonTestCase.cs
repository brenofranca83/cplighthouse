using NUnit.Framework;

namespace ExampleTests
{
    public class MathTests
    {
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
