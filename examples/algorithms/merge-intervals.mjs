// Combines overlapping closed intervals without changing the input.
export function mergeIntervals(intervals) {
    const sorted = intervals.slice().sort(([left], [right]) => left - right);
    const merged = [];

    for (const [start, end] of sorted) {
        const last = merged.at(-1);
        if (last && start <= last[1]) {
            last[1] = Math.max(last[1], end);
        } else {
            merged.push([start, end]);
        }
    }

    return merged;
}

if (import.meta.main) {
    console.log(mergeIntervals([[5, 8], [1, 3], [3, 6], [10, 12]])); // [[1, 8], [10, 12]]
}
