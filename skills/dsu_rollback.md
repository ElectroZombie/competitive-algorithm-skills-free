# DSU with Rollback

## Concept
Union-Find that records every change on a stack so state can be restored to any checkpoint in O(changes undone) — union by size only, never path compression.

## When To Use
- Offline dynamic connectivity: edges added and deleted over time → segment tree over time + rollback.
- Divide-and-conquer on time / backtracking search where you must undo merges.
- Any algorithm needing "try a merge, then revert" (Kruskal counting, component statistics).

## Key Steps
1. Keep `par[]`, `sz[]` and a history stack of `(child, oldParentSize)` pushed on every merge; `find` walks parents iteratively with NO compression (compression is not undoable).
2. `merge(a, b)`: find roots, attach smaller to larger, push the change; return false if already joined.
3. `snapshot()` returns the stack height; `rollback(snap)` pops until that height, restoring `par` and `sz`.
4. Build a segment tree over time where each edge is inserted into O(log T) nodes covering its active interval, then DFS the tree rolling back after each subtree.

### C++
```cpp
// Rollback DSU: union by size, no path compression.
struct DSU {
    vector<int> par, sz;
    vector<pair<int, int>> hist;  // (child, old size of its new parent)
    DSU(int n) : par(n), sz(n, 1) { iota(par.begin(), par.end(), 0); }
    int find(int x) const {        // iterative, no compression
        while (par[x] != x) x = par[x];
        return x;
    }
    bool merge(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        hist.push_back({b, sz[a]});
        par[b] = a; sz[a] += sz[b];
        return true;
    }
    int snapshot() const { return hist.size(); }
    void rollback(int snap) {
        while ((int)hist.size() > snap) {
            auto [b, oldSz] = hist.back(); hist.pop_back();
            int a = par[b];
            sz[a] = oldSz; par[b] = b;
        }
    }
    int components(int n) const { return n - (int)hist.size(); }
};
```

### Python
```python
class DSU:  # rollback DSU: union by size, no path compression
    def __init__(self, n):
        self.par = list(range(n))
        self.sz = [1] * n
        self.hist = []          # (child, old size of its new parent)

    def find(self, x):
        while self.par[x] != x:  # iterative walk; compression is not undoable
            x = self.par[x]
        return x

    def merge(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.sz[a] < self.sz[b]:
            a, b = b, a
        self.hist.append((b, self.sz[a]))
        self.par[b] = a
        self.sz[a] += self.sz[b]
        return True

    def snapshot(self):
        return len(self.hist)

    def rollback(self, snap):
        while len(self.hist) > snap:
            b, old_sz = self.hist.pop()
            a = self.par[b]
            self.sz[a] = old_sz
            self.par[b] = b

    def components(self):
        return len(self.par) - len(self.hist)
```

### Java
```java
// Rollback DSU: union by size, no path compression.
static class DSU {
    int[] par, sz, histChild;
    long[] histSize;   // sizes fit int, kept long for clarity
    int top;
    DSU(int n) {
        par = new int[n]; sz = new int[n];
        histChild = new int[n]; histSize = new long[n];  // at most n-1 merges
        for (int i = 0; i < n; i++) { par[i] = i; sz[i] = 1; }
    }
    int find(int x) {                    // iterative, no compression
        while (par[x] != x) x = par[x];
        return x;
    }
    boolean merge(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) { int t = a; a = b; b = t; }
        histChild[top] = b; histSize[top] = sz[a]; top++;
        par[b] = a; sz[a] += sz[b];
        return true;
    }
    int snapshot() { return top; }
    void rollback(int snap) {
        while (top > snap) {
            top--;
            int b = histChild[top], a = par[b];
            sz[a] = (int) histSize[top];
            par[b] = b;
        }
    }
    int components(int n) { return n - top; }
}
```

## Example Problems
1. Codeforces 763E - Timofey and our friends animals (delete vertices / query connectivity → divide and conquer on time)
2. UVa 12359 - Mesh (dynamic connectivity over time with a segment tree on the timeline)
3. Library Checker - Dynamic Connectivity (add edge / delete edge / connectivity benchmark)

## Pitfalls
- Path compression destroys history — `rollback` would restore a stale parent and corrupt components; union by size/rank only.
- Record the old size (or rank) BEFORE mutating, and recover the parent from `par[child]` while it still points at the old root.
- Rolling back to a snapshot taken after later merges is meaningless — snapshots are LIFO: only undo in stack order.
- `find` is O(log n) without compression; a full D&C pass stays O(m log n log m) — do not expect near-constant finds.
- Forgetting to `rollback(snapshot)` after a DFS subtree leaks edges into sibling subtrees (classic wrong-answer).

## Related Skills
- `dsu.md` – plain union-find with path compression for static problems
- `mst_kruskal.md` – merges edges in order; rollback counts components per prefix
- `segment_tree.md` – segment tree over time that schedules edge insertions
