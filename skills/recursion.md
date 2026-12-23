# Recursion (new skill)

**Concept**  
Problem solved by a function calling itself; base case stops recursion.

**When To Use**  
- Exhaustive search, tree traversals, DP with small state, divide‑and‑conquer base cases.

**Key Steps**  
1. Define base case (termination condition).  
2. Define recursive case (break problem into smaller sub‑problems).  
3. Combine results from sub‑problems; if overlapping sub‑problems exist, add memoisation.

**Implementations**

*C++ 17* (simple factorial)
```cpp
long long fact(int n) {
    if (n <= 1) return 1;
    return 1LL * n * fact(n-1);
}
```

*Python 3*
```python
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)
```

*Java 17*
```java
long fact(int n) {
    if (n <= 1) return 1;
    return (long) n * fact(n-1);
}
```

**Example Problems**
- **UVa 459 – Graph Precision** (DFS using recursion).  
- **LeetCode 39 – Combination Sum** (recursive backtracking).

**Pitfalls**
- Stack overflow for deep recursion (consider explicit stack or increase limit).  
- Missing base case → infinite recursion.  
- Overlapping sub‑problems (use memoisation or DP).

---
---