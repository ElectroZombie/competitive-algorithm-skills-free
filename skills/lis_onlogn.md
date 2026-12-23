# Longest Increasing Subsequence (O(N log N))

**Concept**  
Find the maximum length of a strictly increasing subsequence in an array using a patience‑sorting style tails array.

**When To Use**  
- `N ≤ 10⁵`, need only length (or reconstruction).  
- Problems: “minimum removals to sort”, “maximum profit from increasing sequence”.

**Key Steps**  
1. Initialise empty list `tails`.  
2. For each `x` in array: binary‑search `pos` = first element in `tails` ≥ `x` (or `>` for strict).  
3. If `pos == len(tails)` append `x`; else `tails[pos] = x`.  
4. Answer = `len(tails)`.

**Implementations**

*C++ 17*
```cpp
vector<int> tails;
for (int x : arr) {
    auto it = lower_bound(tails.begin(), tails.end(), x);
    if (it == tails.end()) tails.push_back(x);
    else *it = x;
}
cout << tails.size() << '\n';
```

*Python 3*
```python
import bisect
tails = []
for x in arr:
    pos = bisect.bisect_left(tails, x)
    if pos == len(tails):
        tails.append(x)
    else:
        tails[pos] = x
print(len(tails))
```

*Java 17*
```java
List<Integer> tails = new ArrayList<>();
for (int x : arr) {
    int pos = Collections.binarySearch(tails, x);
    if (pos < 0) pos = -(pos + 1); // insertion point
    if (pos == tails.size()) tails.add(x);
    else tails.set(pos, x);
}
System.out.println(tails.size());
```

**Example Problems**
- **LeetCode 300 – Longest Increasing Subsequence** – return the length.  
- **Codeforces 1133C – Social Network** – need longest path in DAG; LIS used after coordinate compression.

**Pitfalls**
- `bisect_left` vs `bisect_right` for strict / non‑strict increasing.  
- Reconstructing actual subsequence requires extra `parent` array.  
- Handling duplicates depends on problem statement (strict vs non‑decreasing).

---
---