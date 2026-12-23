# MST – Kruskal (DSU + sorting edges)

**Concept**  
Sort all edges, add if they connect different components (DSU). O(M log M) time.

**When To Use**  
- Undirected connected graph, need minimum total weight.
- Sparse graphs (M << N²).

**Key Steps**  
1. Sort edges by weight.
2. For each edge: if `dsu.unite(u, v)` returns true, add weight to MST.

**C++**
```cpp
struct Edge { int u, v, w; };
sort(edges.begin(), edges.end(), [](const Edge& a, const Edge& b) { return a.w < b.w; });
DSU dsu(n);
long long mst = 0;
for (auto& e : edges)
    if (dsu.unite(e.u, e.v)) mst += e.w;
```

**Python**
```python
def kruskal(n, edges):
    edges.sort(key=lambda e: e[2])
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb: return False
        parent[ra] = rb
        return True
    mst = 0
    for u, v, w in edges:
        if union(u, v): mst += w
    return mst
```

**Java**
```java
class Edge implements Comparable<Edge> {
    int u, v, w;
    public int compareTo(Edge o) { return Integer.compare(w, o.w); }
}
long kruskal(int n, List<Edge> edges) {
    Collections.sort(edges);
    DSU dsu = new DSU(n);
    long mst = 0;
    for (Edge e : edges)
        if (dsu.unite(e.u, e.v)) mst += e.w;
    return mst;
}
```

**Examples**  
1. Codeforces 159A – Mushroom Scientists
2. UVa 10998 – Laughing Out the Lacuna
3. SPOJ MST – Minimum Spanning Tree

**Pitfalls**  
- DSU must be initialized with `parent[i] = i`.
- Edge weight overflow: use `long long` for large graphs.