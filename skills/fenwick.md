# Fenwick Tree (Binary Indexed Tree)

**Concept**  
Prefix sums with point updates in O(log N); very low constant factor.

**When To Use**  
- Frequency tables, cumulative frequency, easy range sum.

**Key Steps**
1. Use a 1-indexed array; `idx & -idx` is the lowest set bit (the jump length).
2. Point update: add `delta` at `idx`, then `idx += idx & -idx` while `idx <= n`.
3. Prefix sum: accumulate `bit[idx]`, then `idx -= idx & -idx` while `idx > 0`.
4. Range sum = `sum(r) - sum(l-1)`; for range-add/point-query use the difference-array trick.

**Implementations**

*C++ 17*
```cpp
struct BIT {
    int n; vector<int> bit;
    BIT(int n): n(n), bit(n+1,0) {}
    void add(int idx, int delta) {
        for (; idx <= n; idx += idx & -idx) bit[idx] += delta;
    }
    int sum(int idx) {
        int s = 0;
        for (; idx > 0; idx -= idx & -idx) s += bit[idx];
        return s;
    }
    int rangeSum(int l, int r) { return sum(r) - sum(l-1); }
};
```

*Python 3*
```python
class BIT:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, idx, delta):
        while idx <= self.n:
            self.bit[idx] += delta
            idx += idx & -idx

    def sum(self, idx):
        s = 0
        while idx > 0:
            s += self.bit[idx]
            idx -= idx & -idx
        return s

    def rangeSum(self, l, r):
        return self.sum(r) - self.sum(l - 1)
```

*Java 17*
```java
class BIT {
    int n;
    int[] bit;
    BIT(int n) { this.n = n; bit = new int[n + 1]; }
    void add(int idx, int delta) {
        for (; idx <= n; idx += idx & -idx) bit[idx] += delta;
    }
    int sum(int idx) {
        int s = 0;
        for (; idx > 0; idx -= idx & -idx) s += bit[idx];
        return s;
    }
    int rangeSum(int l, int r) { return sum(r) - sum(l - 1); }
}
```

**Example Problems**
- **Codeforces 241A – HQ0101 in university** – frequency counting.  
- **UVa 12191 – Partitioning the Land** – prefix frequency queries.

**Pitfalls**
- 1‑based indexing; forgetting to `+1` when allocating array.  
- Off‑by‑one in `idx & -idx` when `idx = 0`.

---
---