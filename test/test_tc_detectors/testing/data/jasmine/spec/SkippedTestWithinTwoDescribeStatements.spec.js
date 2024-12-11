describe("OuterDescribe", () => {
    describe("InnerDescribe", () => {
        xit("should skip this test", () => {
            expect(true).toBe(false);
        });
    });

    it("should run this test", () => {
        expect(true).toBe(true);
    });
});
