describe("TwoSkipped", () => {
    xit("should skip the first test", () => {
        expect(false).toBe(true);
    });

    xit("should skip the second test", () => {
        expect(false).toBe(true);
    });
});
