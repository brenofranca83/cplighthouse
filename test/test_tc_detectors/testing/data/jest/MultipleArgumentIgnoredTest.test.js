test.concurrent.skip.each([
    [1, 1, 2],
    [1, 2, 3],
    [2, 1, 3],
])('.add(%i, %i)', async (a, b, expected) => {
    expect(a + b).toBe(expected); // will not be run
});
