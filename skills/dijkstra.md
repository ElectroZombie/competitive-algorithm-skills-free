# Dijkstra’s Algorithm (single‑source shortest path, non‑negative weights)

**Concept**  
Priority‑queue based greedy; computes shortest distances from source to all vertices.

**When To Use**  
- `M ≤ 2·10⁵`, weights ≥ 0, need shortest path from one node.

**Key Steps**
1. `dist[src] = 0`, others ∞; push `(0, src)` into a min-heap.
2. Pop the smallest `(d, u)`; skip stale entries where `d > dist[u]`.
3. Relax outgoing edges: if `dist[v] > d + w`, update `dist[v]` and push `(dist[v], v)`.
4. Repeat until the heap is empty (or the target is popped for point-to-point queries).

**Implementations**

*C++ 17* (using `priority_queue`)
```cpp
vector<long long> dijkstra(int src, const vector<vector<pair<int,int>>> &adj) {
    int n = adj.size();
    vector<long long> dist(n, LLONG_MAX);
    priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<>> pq;
    dist[src] = 0; pq.push({0, src});
    while (!pq.empty()) {
        auto [d,u] = pq.top(); pq.pop();
        if (d != dist[u]) continue;
        for (auto [v,w] : adj[u]) {
            if (dist[v] > d + w) {
                dist[v] = d + w;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}
```

*Python 3* (heapq)
```python
import heapq
def dijkstra(n, adj, src):
    dist = [float('inf')] * n
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]: continue
        for v, w in adj[u]:
            if dist[v] > d + w:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist
```

*Java 17* (PriorityQueue)
```java
long[] dijkstra(int n, List<List<int[]>> adj, int src) {
    long[] dist = new long[n];
    Arrays.fill(dist, Long.MAX_VALUE);
    dist[src] = 0;
    PriorityQueue<int[]> pq = new PriorityQueue<>((a,b)-> Long.compare(a[1], b[1]));
    pq.offer(new int[]{src, 0});
    while (!pq.isEmpty()) {
        int[] cur = pq.poll();
        int u = cur[0]; long d = cur[1];
        if (d != dist[u]) continue;
        for (int[] e : adj.get(u)) {
            int v = e[0]; int w = e[1];
            if (dist[v] > d + w) {
                dist[v] = d + w;
                pq.offer(new int[]{v, (int)dist[v]});
            }
        }
    }
    return dist;
}
```

**Example Problems**
- **Codeforces 1092C – Mike and Geometry Problem** (use Dijkstra on grid).  
- **UVa 109 – SCUD Busters** (all‑pairs shortest path; Dijkstra from each node).

**Pitfalls**
- Not handling `long long` for large distances → overflow.  
- Using `set` instead of `priority_queue` (slower but correct).  
- Forgetting to skip stale entries (`if (d != dist[u]) continue`).  

---
---