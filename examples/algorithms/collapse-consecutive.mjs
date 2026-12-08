// Keeps the first value of each consecutive run with the same key.
// Keys use Object.is, so repeated NaN values belong to the same run.
export function* collapseConsecutive(values, key = value => value) {
    let previousKey;
    let hasPrevious = false;
    for (const value of values) {
        const currentKey = key(value);
        if (!hasPrevious || !Object.is(currentKey, previousKey)) {
            previousKey = currentKey;
            hasPrevious = true;
            yield value;
        }
    }
}

if (import.meta.main) {
    console.log([...collapseConsecutive("aaabbcca")]); // ["a", "b", "c", "a"]
}
