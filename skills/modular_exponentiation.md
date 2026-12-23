# Modular Exponentiation (Binary Exponentiation)

**Concept**  
Compute `base^exp % mod` in `O(log exp)` time.

**When To Use**  
- Large powers in combinatorics, Fermat’s little theorem, RSA‑like problems.

**Key Steps**
```text
result = 1
base = base % mod
while exp > 0:
    if (exp & 1) == 1: result = (result * base) % mod
    base = (base * base) % mod
    exp >>= 1
return result
```

**Implementations**

*C++ 17*
```cpp
long long modpow(long long base, long long exp, long long mod) {
    long long res = 1 % mod;
    base %= mod;
    while (exp) {
        if (exp & 1) res = (res * base) % mod;
        base = (base * base) % mod;
        exp >>= 1;
    }
    return res;
}
```

*Python 3*
```python
def modpow(base, exp, mod):
    res = 1 % mod
    base %= mod
    while exp:
        if exp & 1:
            res = (res * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return res
```

*Java 17*
```java
public static long modpow(long base, long exp, long mod) {
    long res = 1 % mod;
    base %= mod;
    while (exp > 0) {
        if ((exp & 1) == 1) res = (res * base) % mod;
        base = (base * base) % mod;
        exp >>= 1;
    }
    return res;
}
```

**Example Problems**
- **Project Euler 34 – Digit factorials** (uses mod for large factorials).  
- **Codeforces 192C – Not Quite LIS** (requires computing combinations modulo a prime).

**Pitfalls**
- Forgetting `% mod` after multiplication → overflow in 32‑bit integers.  
- Handling `mod = 1` (result always 0).  
- Using `int` for intermediate product; cast to `long long` before multiplication.

---
---