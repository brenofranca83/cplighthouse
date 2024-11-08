namespace Tests
{
    public class SimpleTests
    {
        private int fValue1;
        private int fValue2;

        public void TestAdd()
        {
            // given
            fValue1 = 2;
            fValue2 = 4;

            // when
            int result = fValue1 + fValue2;

            // then
            Assert.AreEqual(6, result);
        }
    }
}
