describe.each([
    [1, 2, 3],  // Caso de teste 1
    [3, 3, 6],  // Caso de teste 2
    [4, 5, 9],  // Caso de teste 3
])('sum(%i, %i)', (a, b, expected) => {
    test.skip(`returns ${expected}`, () => {
        const result = sum(a, b); // Chamada da função
        expect(result).toBe(expected); // Verificação do resultado
    });
});
