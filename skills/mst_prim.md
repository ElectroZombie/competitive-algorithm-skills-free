# MST – Prim (priority queue)

**Concept**  
Grow tree from arbitrary start; repeatedly add cheapest edge connecting a new vertex.

**When To Use**  
- Dense graphs (`M ~ N²`) where Kruskal’s sorting becomes costly.

**Key Steps**
1. Start from any node with `dist = 0`; all other nodes ∞ (visited set = {start}).
2. Repeatedly add the cheapest edge leaving the visited set — min-heap of frontier edges.
3. Lazy-delete: skip heap entries whose target is already visited.
4. Sum the added edges; if the frontier empties before all nodes are in → graph is disconnected, no MST.

**Implementations**

*C++ 17* (O(N²) version without heap)
```cpp
vector<long long> prim(int n, const vector<vector<pair<int,int>>> &adj) {
    vector<long long> dist(n, LLONG_MAX), vis(n, false);
    dist[0] = 0; long long total = 0;
    for (int i = 0; i < n; ++i) {
        int u = -1; for (int j = 0; j < n; ++j) if (!vis[j] && (u == -1 || dist[j] < dist[u])) u = j;
        vis[u] = true; total += dist[u];
        for (auto [v,w] : adj[u]) if (!vis[v] && w < dist[v]) dist[v] = w;
    }
    return {total}; // or dist array
}
```

*Python 3* (using heapq)
```python
import heapq
def prim(n, adj):
    visited = [False] * n
    min_heap = [(0, 0)]  # (weight, vertex)
    total = 0
    while min_heap:
        w, u = heapq.heappop(min_heap)
        if visited[u]: continue
        visited[u] = True
        total += w
        for v, weight in adj[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (weight, v))
    return total
```

*Java 17* (PriorityQueue)
```java
long prim(int n, List<List<int[]>> adj) {
    boolean[] vis = new boolean[n];
    PriorityQueue<int[]> pq = new PriorityQueue<>((a,b)->Long.compare(a[1], b[1]));
    pq.offer(new int[]{0, 0}); // weight, vertex
    long total = 0;
    while (!pq.isEmpty()) {
        int[] cur = pq.poll();
        int u = cur[0]; long w = cur[1];
        if (vis[u]) continue;
        vis[u] = true; total += w;
        for (int[] e : adj.get(u)) {
            int v = e[0]; int weight = e[1];
            if (!vis[v]) pq.offer(new int[]{v, weight});
        }
    }
    return total;
}
```

**Example Problems**
- **Codeforces 159A – Mushroom Scientists** – MST.  
- **UVa 10609 – Count the Crossings** (uses Prim on complete graph of points).

**Pitfalls**
- Starting vertex must be reachable; for disconnected graph, MST doesn't exist.  
- In dense graphs, O(N²) Prim (without heap) can be faster than O(M log N) Kruskal.

---
---