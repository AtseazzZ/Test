// Splits at matching elements, omitting the separators and keeping empty groups.
export function* splitIterable(values, isSeparator) {
    let group = [];
    for (const value of values) {
        if (isSeparator(value)) {
            yield group;
            group = [];
        } else {
            group.push(value);
        }
    }
    yield group;
}

if (import.meta.main) {
    console.log([...splitIterable("a,,b,", value => value === ",")]);
    // [["a"], [], ["b"], []]
}
