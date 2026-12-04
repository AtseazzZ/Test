// Orders vertices before their outgoing neighbors, or returns null for a cycle.
export function topologicalSort(graph) {
    const incoming = new Map();
    for (const [vertex, neighbors] of graph) {
        if (!incoming.has(vertex)) {
            incoming.set(vertex, 0);
        }
        for (const neighbor of neighbors) {
            incoming.set(neighbor, (incoming.get(neighbor) ?? 0) + 1);
        }
    }

    const order = [];
    for (const [vertex, count] of incoming) {
        if (count === 0) {
            order.push(vertex);
        }
    }

    for (let index = 0; index < order.length; index++) {
        for (const neighbor of graph.get(order[index]) ?? []) {
            const remaining = incoming.get(neighbor) - 1;
            incoming.set(neighbor, remaining);
            if (remaining === 0) {
                order.push(neighbor);
            }
        }
    }
    return order.length === incoming.size ? order : null;
}

if (import.meta.main) {
    const graph = new Map([["compile", ["test"]], ["test", ["package"]]]);
    console.log(topologicalSort(graph)); // ["compile", "test", "package"]
}
