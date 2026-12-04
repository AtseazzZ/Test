// Finds the length of the longest strictly increasing subsequence in O(n log n).
export function increasingSubsequenceLength(values) {
    const tails = [];
    for (const value of values) {
        let left = 0;
        let right = tails.length;
        while (left < right) {
            const middle = left + Math.floor((right - left) / 2);
            if (tails[middle] < value) {
                left = middle + 1;
            } else {
                right = middle;
            }
        }
        tails[left] = value;
    }
    return tails.length;
}

if (import.meta.main) {
    console.log(increasingSubsequenceLength([10, 9, 2, 5, 3, 7, 101, 18])); // 4
}
