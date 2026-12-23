# Topological Sort (Kahn’s algorithm)

**Concept**  
Order vertices of DAG such that for every directed edge `u→v`, `u` comes before `v`.

**When To Use**  
- Task scheduling, prerequisite detection, course order.

**Key Steps**
1. Compute the in-degree of every node.
2. Push all in-degree-0 nodes into a queue.
3. Pop, append to the order, decrement each neighbour's in-degree, push any that reach 0.
4. If the output has fewer than n nodes → the graph has a cycle.

**Implementations**

*C++ 17*
```cpp
vector<int> topo(int n, const vector<vector<int>> &adj) {
    vector<int> indeg(n,0);
    for (int u = 0; u < n; ++u) for (int v : adj[u]) indeg[v]++;
    queue<int> q;
    for (int i = 0; i < n; ++i) if (indeg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        order.push_back(u);
        for (int v : adj[u]) if (--indeg[v] == 0) q.push(v);
    }
    if (order.size() != n) order.clear(); // cycle
    return order;
}
```

*Python 3*
```python
def topo_sort(n, adj):
    indeg = [0]*n
    for u in range(n):
        for v in adj[u]: indeg[v] += 1
    q = [i for i in range(n) if indeg[i] == 0]
    order = []
    while q:
        u = q.pop()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return order if len(order) == n else []
```

*Java 17*
```java
List<Integer> topoSort(int n, List<List<Integer>> adj) {
    int[] indeg = new int[n];
    for (int u = 0; u < n; ++u) for (int v : adj.get(u)) indeg[v]++;
    Queue<Integer> q = new ArrayDeque<>();
    for (int i = 0; i < n; ++i) if (indeg[i] == 0) q.add(i);
    List<Integer> order = new ArrayList<>();
    while (!q.isEmpty()) {
        int u = q.poll(); order.add(u);
        for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
    }
    return order.size() == n ? order : Collections.emptyList();
}
```

**Example Problems**
- **LeetCode 210 – Course Schedule II** – topological order.  
- **UVa 103 – Stacking Boxes** – prerequisite ordering.

**Pitfalls**
- Not detecting cycles (result may be incomplete).  
- Using recursion for deep graphs → stack overflow; prefer Kahn’s algorithm.

---
---