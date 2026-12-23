# Floyd‑Warshall (all‑pairs shortest path)

**Concept**  
DP on adjacency matrix, computes shortest distances between all pairs in O(N³).

**When To Use**  
- Dense graphs, N ≤ 400, need all‑pairs distances.

**Key Steps**
1. Init `dist[i][i] = 0`, direct edges as weights, otherwise ∞ (use a value that won't overflow on addition).
2. Loop `k` (intermediate) outermost, then `i`, then `j` — the k-order is mandatory.
3. Relax: `dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])`.
4. Negative cycle iff some `dist[i][i] < 0` after the run.

**Implementations**

*C++ 17*
```cpp
const long long INF = 1e18;
void floyd(vector<vector<long long>> &dist) {
    int n = dist.size();
    for (int k = 0; k < n; ++k)
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (dist[i][k] + dist[k][j] < dist[i][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
}
```

*Python 3*
```python
def floyd_warshall(dist):
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
```

*Java 17*
```java
void floydWarshall(long[][] dist) {
    int n = dist.length;
    for (int k = 0; k < n; ++k)
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (dist[i][k] + dist[k][j] < dist[i][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
}
```

**Example Problems**
- **UVa 10609 – Count the Crossings** (all‑pairs on grid).  
- **Codeforces 567C – Cashier** (shortest path between all pairs).

**Pitfalls**
- `long long` for distances, avoid overflow when adding two `INF`s.  
- Do not use for graphs with negative cycles (detect with Bellman‑Ford first).  

---
---