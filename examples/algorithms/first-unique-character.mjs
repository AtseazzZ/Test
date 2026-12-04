// Returns the first code point that occurs once, or undefined.
export function firstUniqueCharacter(text) {
    const counts = new Map();
    for (const character of text) {
        counts.set(character, (counts.get(character) ?? 0) + 1);
    }

    for (const [character, count] of counts) {
        if (count === 1) {
            return character;
        }
    }
}

if (import.meta.main) {
    console.log(firstUniqueCharacter("aabbcdde")); // c
}
