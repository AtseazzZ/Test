// Measures the longest substring without repeated code points.
export function longestUniqueSubstringLength(text) {
    const lastSeen = new Map();
    let start = 0;
    let index = 0;
    let longest = 0;

    for (const character of text) {
        const previous = lastSeen.get(character);
        if (previous !== undefined && previous >= start) {
            start = previous + 1;
        }
        lastSeen.set(character, index);
        longest = Math.max(longest, index - start + 1);
        index++;
    }

    return longest;
}

if (import.meta.main) {
    console.log(longestUniqueSubstringLength("pwwkew")); // 3
}
