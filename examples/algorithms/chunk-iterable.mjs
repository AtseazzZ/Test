// Splits an iterable into batches, keeping any partial batch at the end.
export function* chunkIterable(values, size) {
    if (!Number.isSafeInteger(size) || size < 1) {
        throw new RangeError("size must be a positive safe integer");
    }

    let batch = [];
    for (const value of values) {
        batch.push(value);
        if (batch.length === size) {
            yield batch;
            batch = [];
        }
    }
    if (batch.length > 0) {
        yield batch;
    }
}

if (import.meta.main) {
    console.log([...chunkIterable([1, 2, 3, 4, 5], 2)]); // [[1, 2], [3, 4], [5]]
}
