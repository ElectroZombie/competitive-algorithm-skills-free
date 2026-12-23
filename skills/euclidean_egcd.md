# Euclidean & Extended Euclidean Algorithm

**Concept**  
- GCD of two numbers.  
- Find `x, y` such that `a*x + b*y = gcd(a, b)` (used for modular inverse).

**When To Use**  
- Problems involving inverses, solving linear Diophantine equations, CRT.

**Key Steps**
1. `gcd(a, b) = gcd(b, a % b)` until `b == 0`; the answer is `a`.
2. Extended version: recurse to the base case `(g, 1, 0)` and backtrack coefficients.
3. On return update `(x, y) = (y1, x1 - (a/b) * y1)`.
4. For modular inverse, normalize: `x = (x % m + m) % m`.

**Implementations**

*C++ 17* (recursive)
```cpp
tuple<long long, long long, long long> egcd(long long a, long long b) {
    if (b == 0) return {a, 1, 0};
    auto [g, x1, y1] = egcd(b, a % b);
    return {g, y1, x1 - (a / b) * y1};
}
```

*Python 3* (recursive)
```python
def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1
```

*Java 17* (iterative)
```java
long[] egcd(long a, long b) {
    if (b == 0) return new long[]{a, 1, 0};
    long[] res = egcd(b, a % b);
    long g = res[0], x1 = res[1], y1 = res[2];
    return new long[]{g, y1, x1 - (a / b) * y1};
}
```

**Example Problems**
- **UVa 1047 – GCD (Extended)** – find modular inverse.  
- **Codeforces 70C – Again Twenty Five!** – compute power of 2 modulo n, uses extended GCD for inverse.

**Pitfalls**
- Recursion depth for very large numbers (use iterative version).  
- Sign of `x, y` may be negative; ensure result is taken modulo `b`.  

---
---