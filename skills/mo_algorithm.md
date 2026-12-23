# Mo's Algorithm (offline range queries)

## Concept
Reorder offline range queries by √-blocks of the left endpoint so consecutive queries move a sliding window by only O(√N) positions, giving O((N+Q)√N) total instead of O(N·Q).

## When To Use
- N, Q up to ~1e5–1e6 with a static array: O((N+Q)√N) ≈ 1e7–3e7 operations.
- The answer is maintained incrementally by adding/removing one element in O(1) (counts, sums, xor — anything order-insensitive).
- Queries may be answered in any order (offline); with a few updates, extend to Mo's with a time coordinate.

## Key Steps
1. Block size `B = max(1, N / max(1, (int)sqrt(Q)))` (plain `sqrt(N)` is a fine default); sort by `(L/B, R)`, flipping the R order on odd blocks (odd–even sort) so R never sweeps back and forth.
2. Keep the current window `[cl, cr]` plus a global aggregate; expand `cl`/`cr` outward one element at a time, then shrink them inward, updating the aggregate before answering.
3. Store each answer under the query's original id — queries are processed out of input order.
4. Complexity: L moves O(Q·B), R moves O(N·N/B); `B ≈ N/√Q` balances them.
5. Mo's with updates: third coordinate = time, sort by `(L/B, R/B, T)`, use `B = N^(2/3)` → O(N^(5/3)); move the array to the query's time, toggling values forward/backward.

### C++
```cpp
// Count distinct values on [l, r] (inclusive, 0-indexed).
// q = {{l, r, id}, ...}; array values must be compressed to 1..n first.
vector<int> moDistinct(int n, const vector<int>& a, vector<array<int,3>> q) {
    int B = max(1, (int)sqrt(n));
    sort(q.begin(), q.end(), [&](auto &x, auto &y) {
        int bx = x[0] / B, by = y[0] / B;
        if (bx != by) return bx < by;
        return (bx & 1) ? x[1] > y[1] : x[1] < y[1];   // odd-even R order
    });
    vector<int> freq(n + 1, 0), ans(q.size());
    int cl = 0, cr = -1, distinct = 0;                 // window starts empty
    for (auto [L, R, id] : q) {
        while (cl > L) if (freq[a[--cl]]++ == 0) distinct++;
        while (cr < R) if (freq[a[++cr]]++ == 0) distinct++;
        while (cl < L) if (--freq[a[cl++]] == 0) distinct--;
        while (cr > R) if (--freq[a[cr--]] == 0) distinct--;
        ans[id] = distinct;
    }
    return ans;   // long long sums: declare ans as vector<long long> instead
}
```

### Python
```python
import math

def mo_distinct(a, queries):
    """a: values compressed to 1..n; queries: [(l, r, id)] inclusive, 0-indexed."""
    n = len(a)
    B = max(1, int(math.sqrt(n)))
    q = sorted(queries, key=lambda t: (t[0] // B, -t[1] if (t[0] // B) & 1 else t[1]))
    freq = [0] * (n + 1)
    ans = [0] * len(queries)
    cl, cr, distinct = 0, -1, 0                        # window starts empty
    for L, R, idx in q:
        # bool acts as 0/1 in Python: += 1 only when a value becomes/stays counted
        while cl > L: cl -= 1; freq[a[cl]] += 1; distinct += freq[a[cl]] == 1
        while cr < R: cr += 1; freq[a[cr]] += 1; distinct += freq[a[cr]] == 1
        while cl < L: distinct -= freq[a[cl]] == 1; freq[a[cl]] -= 1; cl += 1
        while cr > R: distinct -= freq[a[cr]] == 1; freq[a[cr]] -= 1; cr -= 1
        ans[idx] = distinct
    return ans
```

### Java
```java
// Count distinct values on [l, r]; a[] compressed to 1..n, q = {{l,r,id},...}.
static int[] moDistinct(int n, int[] a, int[][] q) {
    int B = Math.max(1, (int) Math.sqrt(n));
    Arrays.sort(q, (x, y) -> {
        int bx = x[0] / B, by = y[0] / B;
        if (bx != by) return Integer.compare(bx, by);
        return (bx % 2 == 1) ? Integer.compare(y[1], x[1]) : Integer.compare(x[1], y[1]);
    });
    int[] freq = new int[n + 1], ans = new int[q.length];
    int cl = 0, cr = -1, distinct = 0;
    for (int[] t : q) {
        int L = t[0], R = t[1], id = t[2];
        while (cl > L) if (freq[a[--cl]]++ == 0) distinct++;
        while (cr < R) if (freq[a[++cr]]++ == 0) distinct++;
        while (cl < L) if (--freq[a[cl++]] == 0) distinct--;
        while (cr > R) if (--freq[a[cr--]] == 0) distinct--;
        ans[id] = distinct;
    }
    return ans;   // sums that overflow int → long[] ans and long distinct
}
```

## Example Problems
1. SPOJ DQUERY - D-query (number of distinct values in [L, R] — the canonical Mo's problem).
2. Codeforces 86D - Powerful array (sum of `cnt²·value` per distinct value; use `long long`).
3. Codeforces 940F - Machine Learning (Mo's with updates: queries plus point changes, time coordinate).

## Pitfalls
- Sorting only by the L block makes R sweep the whole array inside each block; alternate the R direction on odd blocks or the constant factor explodes.
- Answers must be written under the query's original id — the input order is destroyed by sorting.
- Start the window empty at `[0, -1]` and always expand before shrinking, otherwise `a[cl--]` underflows at index 0.
- Values up to 1e9 must be coordinate-compressed before sizing `freq`; aggregates like CF 86D overflow `int` → `long long`.
- Plain add/remove cannot handle order-sensitive aggregates (concatenated strings, ordered pairs) — those need a different technique.

## Related Skills
- `skills/sqrt_decomposition.md` – the block idea applied to arrays instead of queries.
- `skills/coordinate_compression.md` – required preprocessing for large value ranges.
- `skills/fenwick.md` – online alternative when updates must be interleaved with queries.
- `skills/segment_tree_lazy.md` – range updates too rich for O(1) add/remove.
