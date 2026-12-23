# BFS (Breadth-First Search)

**Concept**  
Queue-based traversal of unweighted graph. Explores level by level. Gives shortest path in unweighted graphs.

**When To Use**  
- Shortest path in unweighted graphs.
- Level-order traversal, connectivity testing.
- N up to 10⁵, M up to 2·10⁵.

**Key Steps**  
1. queue.push(source), mark source visited.
2. While queue not empty: pop front, process, push unvisited neighbours.

**C++**
```cpp
vector<int> bfs(int src, const vector<vector<int>>& adj) {
    int n = adj.size();
    vector<int> dist(n, -1);
    queue<int> q;
    q.push(src); dist[src] = 0;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : adj[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    return dist;
}
```

**Python**
```python
from collections import deque
def bfs(src, adj):
    n = len(adj)
    dist = [-1]*n
    q = deque([src])
    dist[src] = 0
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist
```

**Java**
```java
int[] bfs(int src, List<List<Integer>> adj) {
    int n = adj.size();
    int[] dist = new int[n];
    Arrays.fill(dist, -1);
    Queue<Integer> q = new ArrayDeque<>();
    q.add(src); dist[src] = 0;
    while (!q.isEmpty()) {
        int u = q.poll();
        for (int v : adj.get(u)) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.add(v);
            }
        }
    }
    return dist;
}
```

**Examples**  
1. LeetCode 127 – Word Ladder
2. Codeforces 196A – Training (minimum moves)

**Pitfalls**  
- Marking visited **after** pushing causes duplicate queue entries.
- BFS only works for unweighted graphs; use Dijkstra for weighted.