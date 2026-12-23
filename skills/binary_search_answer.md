# Binary Search on Answer (parametric search)

**Concept**  
Given a monotonic predicate `possible(mid)`, binary search smallest/largest `mid` satisfying it.

**When To Use**  
- “Minimum maximum load”, “minimum days to ripen fruits”, “minimum capacity of ship”.

**Key Steps**
1. Prove the predicate `possible(x)` is monotonic (F…F T…T or the reverse).
2. Set bounds: `lo` on the always-false side, `hi` on the always-true side.
3. While `lo < hi`: `mid = lo + (hi-lo)/2`; move the bound that preserves the invariant.
4. Return the first true (or last false); sanity-check off-by-one against the extreme samples.

**Implementations**

*C++ 17*
```cpp
int lo = 0, hi = 1e9, ans = hi;
while (lo <= hi) {
    int mid = lo + (hi - lo) / 2;
    if (possible(mid)) { ans = mid; hi = mid - 1; }
    else lo = mid + 1;
}
```

*Python 3*
```python
lo, hi = 0, 10**9
ans = hi
while lo <= hi:
    mid = (lo + hi) // 2
    if possible(mid):
        ans = mid
        hi = mid - 1
    else:
        lo = mid + 1
```

*Java 17*
```java
int lo = 0, hi = (int)1e9, ans = hi;
while (lo <= hi) {
    int mid = lo + (hi - lo) / 2;
    if (possible(mid)) { ans = mid; hi = mid - 1; }
    else lo = mid + 1;
}
```

**Example Problems**
- **LeetCode 875 – Koko Eating Bananas** – minimise eating speed.  
- **Codeforces 1012A – Vova and Train** – minimum integer time.

**Pitfalls**
- `possible(mid)` must be monotonic; otherwise binary search is invalid.  
- Infinite loop when `lo` and `hi` update incorrectly (use `mid = lo + (hi-lo)/2`).  
- Overflow when `hi` large; use `long long`.

---
---