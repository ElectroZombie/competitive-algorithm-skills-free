# Eulerian Path (Hierholzer's Algorithm)

## Concept
An Eulerian trail visits every edge exactly once; Hierholzer finds one in O(V+E) by walking until stuck, then splicing the stuck vertices back in reverse order.

## When To Use
- You must emit an ordering of all edges (route inspection, bead/word reassembly, "use every transition exactly once").
- Degree check first: undirected — 0 odd-degree vertices (cycle) or exactly 2 (path); directed — at most one vertex with `out-in = 1`, at most one with `in-out = 1`, everything else balanced.
- `M` up to ~1e6 → linear time; recursion depth can exceed the stack, so walk with an explicit stack.

## Key Steps
1. Count in/out degrees (a self-loop adds 1 to in and 1 to out; an undirected self-loop adds 2 to the degree).
2. Choose the start: the vertex with `out-in = 1` (directed path), an odd-degree vertex (undirected), else any vertex that has an edge (cycle).
3. Walk from the start using a per-vertex pointer into the adjacency list; push each vertex and only advance the pointer when an unused edge exists.
4. When stuck, pop onto the output — this is the post-order that Hierholzer needs.
5. Reverse the output and verify `path.size() == M + 1`; degree conditions alone miss components of unused edges.

### C++
```cpp
// Directed, 0-indexed. Returns the vertex order of an Eulerian path
// (M+1 vertices), or {} if none exists (imbalance or unreachable edges).
vector<int> eulerPath(int n, int m, const vector<vector<int>>& adj) {
    vector<int> in(n, 0), out(n, 0), ptr(n, 0);
    for (int u = 0; u < n; u++)
        for (int v : adj[u]) { out[u]++; in[v]++; }
    int start = -1, odd = 0;
    for (int u = 0; u < n; u++) {
        int d = out[u] - in[u];
        if (d == 1) { start = u; odd++; }
        else if (d == -1) odd++;
        else if (d != 0) return {};                  // |out-in| > 1
    }
    if (odd > 2) return {};
    if (start == -1) {                               // Eulerian cycle
        for (int u = 0; u < n && start == -1; u++) if (out[u]) start = u;
        if (start == -1) return {0};                 // no edges at all
    }
    vector<int> stk{start}, path;
    while (!stk.empty()) {
        int u = stk.back();
        if (ptr[u] < (int)adj[u].size()) stk.push_back(adj[u][ptr[u]++]);
        else { path.push_back(u); stk.pop_back(); }
    }
    if ((int)path.size() != m + 1) return {};        // some edges unreachable
    reverse(path.begin(), path.end());
    return path;
}
```

### Python
```python
def euler_path(n, m, adj):
    """Directed, 0-indexed. Returns the vertex order of an Eulerian path, or []."""
    inn = [0] * n; out = [0] * n; ptr = [0] * n
    for u in range(n):
        for v in adj[u]:
            out[u] += 1; inn[v] += 1
    start, odd = -1, 0
    for u in range(n):
        d = out[u] - inn[u]
        if d == 1: start, odd = u, odd + 1
        elif d == -1: odd += 1
        elif d != 0: return []
    if odd > 2: return []
    if start == -1:                                  # Eulerian cycle
        start = next((u for u in range(n) if out[u]), None)
        if start is None: return [0]                 # no edges at all
    stk, path = [start], []
    while stk:
        u = stk[-1]
        if ptr[u] < len(adj[u]):
            stk.append(adj[u][ptr[u]]); ptr[u] += 1
        else:
            path.append(u); stk.pop()
    if len(path) != m + 1: return []
    path.reverse()
    return path
```

### Java
```java
// Directed, 0-indexed. Returns the vertex order, or null if none exists.
static int[] eulerPath(int n, int m, List<Integer>[] adj) {
    int[] in = new int[n], out = new int[n], ptr = new int[n];
    for (int u = 0; u < n; u++) for (int v : adj[u]) { out[u]++; in[v]++; }
    int start = -1, odd = 0;
    for (int u = 0; u < n; u++) {
        int d = out[u] - in[u];
        if (d == 1) { start = u; odd++; }
        else if (d == -1) odd++;
        else if (d != 0) return null;
    }
    if (odd > 2) return null;
    if (start == -1) {
        for (int u = 0; u < n && start == -1; u++) if (out[u] > 0) start = u;
        if (start == -1) return new int[]{0};
    }
    int[] stk = new int[m + 1], path = new int[m + 1];
    int top = 0, sz = 0;
    stk[top++] = start;
    while (top > 0) {
        int u = stk[top - 1];
        if (ptr[u] < adj[u].size()) stk[top++] = adj[u].get(ptr[u]++);
        else { path[sz++] = u; top--; }
    }
    if (sz != m + 1) return null;
    for (int i = 0, j = sz - 1; i < j; i++, j--) { int t = path[i]; path[i] = path[j]; path[j] = t; }
    return Arrays.copyOf(path, sz);
}
```

## Example Problems
1. UVa 10054 - The Necklace (undirected Eulerian cycle: rotate colored beads into one closed loop).
2. LeetCode 332 - Reconstruct Itinerary (directed Hierholzer; sort each adjacency list descending to get the lexicographically smallest trail).
3. Codeforces 723E - One-Way Reform (orient every undirected edge via Eulerian paths to minimize imbalanced vertices).

## Pitfalls
- Hierholzer emits the vertex sequence reversed; skipping the final `reverse()` produces a wrong trail.
- Degree conditions are necessary, not sufficient — a component of edges may be unreachable; always check that exactly `M+1` vertices came out.
- Edge consumption must be exact: undirected edges live in both endpoints' lists, so deleting only one copy lets the edge be reused; per-vertex pointers (shown) or a visited flag on both directions is safe.
- A directed path must start at the vertex with `out-in = 1`; starting anywhere else yields only a partial tour.
- Parallel edges and self-loops corrupt degree counts if you count unique neighbors instead of edge multiplicity.

## Related Skills
- `skills/topo_sort.md` – another linear-order construction on directed graphs.
- `skills/tarjan_scc.md` – condensation is needed to reason about reachable components.
- `skills/euler_tour.md` – DFS numbering of tree edges (a different notion of "Euler").
- `skills/dfs.md` – traversal backbone for the walk.
