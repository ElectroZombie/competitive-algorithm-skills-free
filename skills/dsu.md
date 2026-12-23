# Disjoint Set Union (DSU / Union-Find)

**Concept**  
Track connected components with union and find operations. O(α(N)) per operation with path compression + union by rank.

**When To Use**  
- Kruskal MST, connected components, cycle detection, offline queries.
- N up to 10⁶.

**Key Steps**  
1. `parent[i] = i`, `rank[i] = 0`.
2. `find(x)`: follow parent until root, compress path.
3. `unite(a, b)`: find roots, if different, link by rank.

**C++**
```cpp
struct DSU {
    vector<int> parent, rank_;
    DSU(int n) : parent(n), rank_(n, 0) {
        for (int i = 0; i < n; ++i) parent[i] = i;
    }
    int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (rank_[a] < rank_[b]) swap(a, b);
        parent[b] = a;
        if (rank_[a] == rank_[b]) ++rank_[a];
        return true;
    }
};
```

**Python**
```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0]*n
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def unite(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb: return False
        if self.rank[ra] < self.rank[rb]: ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]: self.rank[ra] += 1
        return True
```

**Java**
```java
class DSU {
    int[] parent, rank;
    DSU(int n) { parent = new int[n]; rank = new int[n]; for (int i = 0; i < n; i++) parent[i] = i; }
    int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }
    boolean unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (rank[a] < rank[b]) { int t = a; a = b; b = t; }
        parent[b] = a;
        if (rank[a] == rank[b]) rank[a]++;
        return true;
    }
}
```

**Examples**  
1. Codeforces 159A – Mushroom Scientists (MST)
2. SPOJ DSU – Disjoint Set Union
3. Codeforces 1131D – DSU on Tree

**Pitfalls**  
- Must initialize `parent[i] = i`.
- Path compression alone is O(log N); need union by rank for O(α(N)).
- For rollback DSU, use stack-based union without path compression.