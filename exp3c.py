def find(parent, node):
    if parent[node] != node:
        return find(parent, parent[node])
    return node
def union(parent, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)
    parent[root_v] = root_u
def kruskal(edges, nodes):
    # sort edges by weight
    edges.sort(key=lambda x: x[2])
    parent = {}
    for node in nodes:
        parent[node] = node
    mst = []
    total_cost = 0
    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, u, v)
            mst.append((u, v, w))
            total_cost += w
    return mst, total_cost
nodes = ['A', 'B', 'C', 'D']
edges = [
    ('A', 'B', 2),
    ('A', 'C', 3),
    ('B', 'C', 1),
    ('B', 'D', 4),
    ('C', 'D', 5) ]
mst, cost = kruskal(edges, nodes)
print("Edges in MST:")
for u, v, w in mst:
    print(u, "-", v, "=", w)
print("Total cost:", cost)