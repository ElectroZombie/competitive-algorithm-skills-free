# Segment Tree (range sum / point update)

**Concept**  
Binary tree over array allowing range queries and updates in O(log N).

**When To Use**  
- Frequent range sum/min/max queries with point updates.  
- When Fenwick insufficient (e.g., range chmin/chmax).

**Key Steps**
1. Allocate a tree of size `4*n`; each node covers segment `[l, r]`.
2. Build recursively: leaf when `l == r`, otherwise split at `mid` and merge children.
3. Point update walks to the leaf, then recomputes merges on the way back.
4. Query merges nodes fully inside `[ql, qr]` and skips disjoint ranges — never visit a leaf for a full cover.

**Implementations**

*C++ 17* (range sum, point update)
```cpp
struct SegTree {
    int n; vector<int> tree;
    SegTree(vector<int> &a) {
        n = a.size();
        tree.assign(4*n, 0);
        build(1,0,n-1,a);
    }
    void build(int node, int l, int r, vector<int> &a) {
        if (l == r) { tree[node] = a[l]; return; }
        int mid = (l+r)/2;
        build(node*2,l,mid,a); build(node*2+1,mid+1,r,a);
        tree[node] = tree[node*2] + tree[node*2+1];
    }
    void update(int node, int l, int r, int idx, int val) {
        if (l == r) { tree[node] = val; return; }
        int mid = (l+r)/2;
        if (idx <= mid) update(node*2,l,mid,idx,val);
        else update(node*2+1,mid+1,r,idx,val);
        tree[node] = tree[node*2] + tree[node*2+1];
    }
    int query(int node, int l, int r, int ql, int qr) {
        if (qr < l || r < ql) return 0;
        if (ql <= l && r <= qr) return tree[node];
        int mid = (l+r)/2;
        return query(node*2,l,mid,ql,qr) + query(node*2+1,mid+1,r,ql,qr);
    }
    void add(int idx, int val) { update(1,0,n-1,idx,val); }
    int rangeSum(int l, int r) { return query(1,0,n-1,l,r); }
};
```

*Python 3* (simple list‑based)
```python
class SegTree:
    def __init__(self, a):
        self.n = len(a)
        self.tree = [0] * (4 * self.n)
        self.build(a, 1, 0, self.n - 1)

    def build(self, a, node, l, r):
        if l == r:
            self.tree[node] = a[l]
            return
        mid = (l + r) // 2
        self.build(a, node*2, l, mid)
        self.build(a, node*2+1, mid+1, r)
        self.tree[node] = self.tree[node*2] + self.tree[node*2+1]

    def update(self, idx, val, node=1, l=0, r=None):
        if r is None: r = self.n - 1
        if l == r:
            self.tree[node] = val
            return
        mid = (l + r) // 2
        if idx <= mid:
            self.update(idx, val, node*2, l, mid)
        else:
            self.update(idx, val, node*2+1, mid+1, r)
        self.tree[node] = self.tree[node*2] + self.tree[node*2+1]

    def query(self, ql, qr, node=1, l=0, r=None):
        if r is None: r = self.n - 1
        if qr < l or r < ql: return 0
        if ql <= l and r <= qr: return self.tree[node]
        mid = (l + r) // 2
        return self.query(ql, qr, node*2, l, mid) + self.query(ql, qr, node*2+1, mid+1, r)

    def add(self, idx, val):
        self.update(idx, self.query(idx, idx) + val)
```

*Java 17* (inner class)
```java
class SegTree {
    int n;
    int[] tree;
    SegTree(int[] a) {
        n = a.length;
        tree = new int[4 * n];
        build(a, 1, 0, n - 1);
    }
    private void build(int[] a, int node, int l, int r) {
        if (l == r) { tree[node] = a[l]; return; }
        int mid = (l + r) / 2;
        build(a, node * 2, l, mid);
        build(a, node * 2 + 1, mid + 1, r);
        tree[node] = tree[node * 2] + tree[node * 2 + 1];
    }
    void update(int idx, int val, int node, int l, int r) {
        if (l == r) { tree[node] = val; return; }
        int mid = (l + r) / 2;
        if (idx <= mid) update(idx, val, node * 2, l, mid);
        else update(idx, val, node * 2 + 1, mid + 1, r);
        tree[node] = tree[node * 2] + tree[node * 2 + 1];
    }
    int query(int ql, int qr, int node, int l, int r) {
        if (qr < l || r < ql) return 0;
        if (ql <= l && r <= qr) return tree[node];
        int mid = (l + r) / 2;
        return query(ql, qr, node * 2, l, mid) +
               query(ql, qr, node * 2 + 1, mid + 1, r);
    }
    void add(int idx, int val) { update(idx, val, 1, 0, n - 1); }
    int rangeSum(int l, int r) { return query(ql, qr, 1, 0, n - 1); }
}
```

**Example Problems**
- **Codeforces 300C – Message** – range sum queries with updates.  
- **UVa 12359 – Mesh** – dynamic connectivity queries (use segment tree over time).

**Pitfalls**
- 1‑based vs 0‑based indexing confusion.  
- Tree size: `4*n` is safe; `2*2^{ceil(log2(n))}` more efficient.  
- Forgetting to rebuild after bulk updates (lazy propagation needed for range updates).

---
---