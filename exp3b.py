def prims(graph, start):
    visited = set([start])
    edges = []
    total_cost = 0
    while len(visited) < len(graph):
        min_edge = None
        min_cost = float('inf')

        for node in visited:
            for neighbor, weight in graph[node].items():
                if neighbor not in visited and weight < min_cost:
                    min_cost = weight
                    min_edge = (node, neighbor)
        u, v = min_edge
        visited.add(v)
        edges.append((u, v, min_cost))
        total_cost += min_cost
    return edges, total_cost
graph = {
    'A': {'B': 2, 'C': 3},
    'B': {'A': 2, 'C': 1, 'D': 4},
    'C': {'A': 3, 'B': 1, 'D': 5},
    'D': {'B': 4, 'C': 5}}
mst, cost = prims(graph, 'A')

print("Edges in MST:")
for u, v, w in mst:
    print(u, "-", v, "=", w)
print("Total cost:", cost)