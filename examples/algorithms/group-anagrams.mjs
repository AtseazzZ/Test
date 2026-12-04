// Groups words by their sorted, case-sensitive code points.
export function groupAnagrams(words) {
    const groups = new Map();
    for (const word of words) {
        const key = Array.from(word).sort().join("");
        const group = groups.get(key);
        if (group) {
            group.push(word);
        } else {
            groups.set(key, [word]);
        }
    }
    return Array.from(groups.values());
}

if (import.meta.main) {
    console.log(groupAnagrams(["eat", "tea", "tan", "ate", "nat"]));
}
