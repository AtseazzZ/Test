// Returns a path through an adjacency map, or null for an unreachable target.
export function shortestPath(graph, start, target) {
    const queue = [{ vertex: start, parent: null }];
    const visited = new Set([start]);

    for (let index = 0; index < queue.length; index++) {
        const entry = queue[index];
        if (Object.is(entry.vertex, target) || entry.vertex === target) {
            const path = [];
            for (let step = entry; step !== null; step = step.parent) {
                path.push(step.vertex);
            }
            return path.reverse();
        }

        for (const neighbor of graph.get(entry.vertex) ?? []) {
            if (!visited.has(neighbor)) {
                visited.add(neighbor);
                queue.push({ vertex: neighbor, parent: entry });
            }
        }
    }

    return null;
}

if (import.meta.main) {
    const graph = new Map([["A", ["B", "C"]], ["B", ["D"]], ["C", ["B"]]]);
    console.log(shortestPath(graph, "A", "D")); // ["A", "B", "D"]
}
