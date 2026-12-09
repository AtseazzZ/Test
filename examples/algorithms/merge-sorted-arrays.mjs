// Lazily merges two arrays sorted by compare, taking ties from the left first.
export function* mergeSortedArrays(left, right, compare) {
    let leftIndex = 0;
    let rightIndex = 0;
    while (leftIndex < left.length && rightIndex < right.length) {
        if (compare(left[leftIndex], right[rightIndex]) <= 0) {
            yield left[leftIndex++];
        } else {
            yield right[rightIndex++];
        }
    }
    while (leftIndex < left.length) {
        yield left[leftIndex++];
    }
    while (rightIndex < right.length) {
        yield right[rightIndex++];
    }
}

if (import.meta.main) {
    console.log([...mergeSortedArrays([1, 4, 6], [2, 4, 9], (a, b) => a - b)]);
    // [1, 2, 4, 4, 6, 9]
}
