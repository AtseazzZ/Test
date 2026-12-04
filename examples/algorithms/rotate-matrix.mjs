// Returns a clockwise rotation of a rectangular matrix.
export function rotateClockwise(matrix) {
    const rows = matrix.length;
    const columns = matrix[0]?.length ?? 0;
    return Array.from({ length: columns }, (_, column) =>
        Array.from({ length: rows }, (_, row) => matrix[rows - 1 - row][column])
    );
}

if (import.meta.main) {
    console.log(rotateClockwise([[1, 2, 3], [4, 5, 6]])); // [[4, 1], [5, 2], [6, 3]]
}
