xdescribe("ParametizedSkipped", () => {
    [1, 2, 3].forEach(value => {
        it(`should skip for value ${value}`, () => {
            expect(value).toBeLessThan(0);
        });
    });
});
