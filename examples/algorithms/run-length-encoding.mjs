// Encodes each run as [code point, count], including runs of digits.
export function runLengthEncode(text) {
    const runs = [];
    for (const character of text) {
        const last = runs.at(-1);
        if (last && last[0] === character) {
            last[1]++;
        } else {
            runs.push([character, 1]);
        }
    }
    return runs;
}

if (import.meta.main) {
    console.log(runLengthEncode("aaabb1")); // [["a", 3], ["b", 2], ["1", 1]]
}
