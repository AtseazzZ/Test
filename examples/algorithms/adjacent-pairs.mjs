// Yields overlapping pairs from a single pass through an iterable.
export function* adjacentPairs(values) {
    let previous;
    let hasPrevious = false;
    for (const value of values) {
        if (hasPrevious) {
            yield [previous, value];
        }
        previous = value;
        hasPrevious = true;
    }
}

if (import.meta.main) {
    console.log([...adjacentPairs(["a", "b", "c"])]); // [["a", "b"], ["b", "c"]]
}
