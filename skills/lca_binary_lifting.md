# LCA – Binary Lifting

**Concept**  
Preprocess tree for O(log N) LCA queries. `up[u][k]` = 2^k-th ancestor of u.

**When To Use**  
- Tree queries: distance, k-th ancestor, path queries.
- N up to 2·10⁵, Q up to 10⁵.

**Key Steps**  
1. DFS to compute depth and `up[u][0] = parent`.
2. Build `up[u][k] = up[up[u][k-1]][k-1]`.
3. LCA query: bring to same depth, then lift together.

**C++**
```cpp
int LOG = 1;
while ((1<<LOG) <= N) LOG++;
vector<vector<int>> up(N+1, vector<int>(LOG));
vector<int> depth(N+1);

void dfs(int u, int p) {
    up[u][0] = p;
    for (int j = 1; j < LOG; ++j)
        up[u][j] = up[up[u][j-1]][j-1];
    for (int v : adj[u]) if (v != p) {
        depth[v] = depth[u] + 1;
        dfs(v, u);
    }
}

int lca(int u, int v) {
    if (depth[u] < depth[v]) swap(u, v);
    int diff = depth[u] - depth[v];
    for (int j = 0; j < LOG; ++j)
        if (diff & (1<<j)) u = up[u][j];
    if (u == v) return u;
    for (int j = LOG-1; j >= 0; --j)
        if (up[u][j] != up[v][j])
            u = up[u][j], v = up[v][j];
    return up[u][0];
}
```

**Python**
```python
def dfs(u, p):
    up[u][0] = p
    for j in range(1, LOG):
        up[u][j] = up[up[u][j-1]][j-1]
    for v in adj[u]:
        if v != p:
            depth[v] = depth[u] + 1
            dfs(v, u)

def lca(u, v):
    if depth[u] < depth[v]: u, v = v, u
    diff = depth[u] - depth[v]
    for j in range(LOG):
        if diff & (1<<j): u = up[u][j]
    if u == v: return u
    for j in range(LOG-1, -1, -1):
        if up[u][j] != up[v][j]:
            u = up[u][j]; v = up[v][j]
    return up[u][0]
```

**Java**
```java
void dfs(int u, int p) {
    up[u][0] = p;
    for (int j = 1; j < LOG; j++) up[u][j] = up[up[u][j-1]][j-1];
    for (int v : adj[u]) if (v != p) {
        depth[v] = depth[u] + 1;
        dfs(v, u);
    }
}

int lca(int u, int v) {
    if (depth[u] < depth[v]) { int t = u; u = v; v = t; }
    int diff = depth[u] - depth[v];
    for (int j = 0; j < LOG; j++)
        if ((diff & (1<<j)) != 0) u = up[u][j];
    if (u == v) return u;
    for (int j = LOG-1; j >= 0; j--)
        if (up[u][j] != up[v][j]) { u = up[u][j]; v = up[v][j]; }
    return up[u][0];
}
```

**Examples**  
1. Codeforces 1486A – Adjacent Digit Strings
2. SPOJ LCA – Lowest Common Ancestor

**Pitfalls**  
- `up[root][0]` must be set to root or 0.
- LOG must be `floor(log2(N)) + 1`.