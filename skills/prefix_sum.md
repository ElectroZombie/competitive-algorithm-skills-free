# Prefix Sum / Difference Array

**Concept**  
Precompute prefix sums to answer range sum queries in O(1). Difference array enables O(1) range updates and O(N) final reconstruction.

**When To Use**  
- Many range sum queries on static array.
- Many range updates with final single-pass evaluation.
- N up to 10⁶, Q up to 10⁵.

**Key Steps**  
1. `pref[i] = pref[i-1] + a[i-1]` → `range_sum(l, r) = pref[r] - pref[l]`.
2. Difference: `diff[l] += v; diff[r+1] -= v` → reconstruct via prefix scan.

**C++**
```cpp
struct PrefixSum {
    vector<long long> pref;
    PrefixSum(const vector<int>& a) {
        int n = a.size();
        pref.resize(n+1, 0);
        for (int i = 0; i < n; ++i) pref[i+1] = pref[i] + a[i];
    }
    long long rangeSum(int l, int r) { return pref[r+1] - pref[l]; } // [l, r]
};

struct DiffArray {
    vector<long long> diff;
    DiffArray(int n) : diff(n+1, 0) {}
    void rangeAdd(int l, int r, long long v) { diff[l] += v; diff[r+1] -= v; }
    vector<long long> reconstruct() {
        vector<long long> a(diff.size()-1);
        long long cur = 0;
        for (int i = 0; i < (int)a.size(); ++i) { cur += diff[i]; a[i] = cur; }
        return a;
    }
};
```

**Python**
```python
class PrefixSum:
    def __init__(self, a):
        self.pref = [0]*(len(a)+1)
        for i in range(len(a)): self.pref[i+1] = self.pref[i] + a[i]
    def rangeSum(self, l, r): return self.pref[r+1] - self.pref[l]

class DiffArray:
    def __init__(self, n): self.diff = [0]*(n+1)
    def rangeAdd(self, l, r, v): self.diff[l] += v; self.diff[r+1] -= v
    def reconstruct(self):
        a = [0]*len(self.diff[:-1])
        cur = 0
        for i in range(len(a)): cur += self.diff[i]; a[i] = cur
        return a
```

**Java 17**
```java
class PrefixSum {
    long[] pref;
    PrefixSum(int[] a) {
        int n = a.length;
        pref = new long[n + 1];
        for (int i = 0; i < n; ++i) pref[i + 1] = pref[i] + a[i];
    }
    long rangeSum(int l, int r) { return pref[r + 1] - pref[l]; } // [l, r]
}

class DiffArray {
    long[] diff;
    DiffArray(int n) { diff = new long[n + 1]; }
    void rangeAdd(int l, int r, long v) { diff[l] += v; diff[r + 1] -= v; }
    long[] reconstruct() {
        long[] a = new long[diff.length - 1];
        long cur = 0;
        for (int i = 0; i < a.length; ++i) { cur += diff[i]; a[i] = cur; }
        return a;
    }
}
```

**Examples**  
1. Codeforces 1398C – Good Subarrays
2. Codeforces 816B – Karen and Coffee
3. SPOJ MKBUDGET – Making Budget

**Pitfalls**  
- Prefix sum is 1-indexed for O(1) queries; 0-indexed needs careful bounds.
- Difference array reconstruction must process `diff` in order.