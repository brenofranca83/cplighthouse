describe('outside describe statement', () => {
    describe('inside describe statement', () => {

        // Applies only to tests in this describe block
        beforeEach(() => {
            return initializeFoodDatabase();
        });

        test.skip('skipped test', () => {
            expect(isValidCityFoodPair('Vienna', 'Wiener Schnitzel')).toBe(true);
        });
    });
});
