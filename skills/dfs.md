# DFS (Depth-First Search)

**Concept**  
Recursive or explicit-stack traversal. Explores as far as possible before backtracking.

**When To Use**  
- Connectivity, cycle detection, tree traversals, puzzle solving.
- Any graph where order doesn't matter.

**Key Steps**  
1. Maintain visited array/set.
2. Recursively visit unvisited neighbours.
3. (Optional) store pre/post-order numbers.

**C++**
```cpp
vector<bool> vis;
void dfs(int u, const vector<vector<int>>& adj) {
    vis[u] = true;
    for (int v : adj[u]) if (!vis[v]) dfs(v, adj);
}

// Iterative version
void dfs_iter(int src, const vector<vector<int>>& adj) {
    vector<bool> vis(adj.size(), false);
    stack<int> st; st.push(src);
    while (!st.empty()) {
        int u = st.top(); st.pop();
        if (vis[u]) continue;
        vis[u] = true;
        for (int v : adj[u]) if (!vis[v]) st.push(v);
    }
}
```

**Python**
```python
def dfs(u, adj, vis):
    vis[u] = True
    for v in adj[u]:
        if not vis[v]: dfs(v, adj, vis)

def dfs_iter(src, adj):
    vis = [False]*len(adj)
    stack = [src]
    while stack:
        u = stack.pop()
        if vis[u]: continue
        vis[u] = True
        for v in adj[u]:
            if not vis[v]: stack.append(v)
```

**Java**
```java
void dfs(int u, List<List<Integer>> adj, boolean[] vis) {
    vis[u] = true;
    for (int v : adj.get(u)) if (!vis[v]) dfs(v, adj, vis);
}

void dfsIterative(int src, List<List<Integer>> adj) {
    boolean[] vis = new boolean[adj.size()];
    Deque<Integer> st = new ArrayDeque<>();
    st.push(src);
    while (!st.isEmpty()) {
        int u = st.pop();
        if (vis[u]) continue;
        vis[u] = true;
        for (int v : adj.get(u)) if (!vis[v]) st.push(v);
    }
}
```

**Examples**  
1. LeetCode 200 – Number of Islands (DFS on grid)
2. Codeforces 196A – Training (minimum moves, can use BFS)

**Pitfalls**  
- Deep recursion → stack overflow. Use explicit stack for large graphs.
- Reset `vis` between multiple DFS calls.