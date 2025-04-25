test.skip.each([
    { name: 'a', path: 'path/to/a', count: 1, write: true },
    { name: 'b', path: 'path/to/b', count: 3 },
])('inline table', ({ name, path, count, write }) => {
    // arguments are typed as expected, e.g. `write: boolean | undefined`
});
