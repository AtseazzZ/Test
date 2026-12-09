// Yields each intermediate accumulator value, excluding the initial value.
export function* scanIterable(values, combine, initial) {
    let accumulated = initial;
    for (const value of values) {
        accumulated = combine(accumulated, value);
        yield accumulated;
    }
}

if (import.meta.main) {
    console.log([...scanIterable([3, -1, 5], (sum, value) => sum + value, 0)]);
    // [3, 2, 7]
}
