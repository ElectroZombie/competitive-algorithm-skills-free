# Miller-Rabin Primality Test

## Concept
Probabilistic-in-practice, deterministic-for-64-bit primality test: check n-1 = d·2^s against fixed witnesses (bases) in O(k·log n).

## When To Use
- Primality of a single n up to 2^64-1 (sieve only works up to ~1e7-1e8).
- Inside factorization (Pollard's Rho) and problems asking "is n prime" for q ≤ 1e5 random n.
- Trial division to sqrt(n) is too slow (n ≥ 1e12).

## Key Steps
1. Prefilter: trial-divide by the small primes 2..37 — removes tiny factors and makes base skipping safe.
2. Write n-1 = d·2^s with d odd.
3. For each witness a: x = a^d mod n; pass if x ≡ 1 or x ≡ n-1, otherwise square up to s-1 times looking for n-1; no hit → composite.
4. The 7 bases {2, 325, 9375, 28178, 450775, 9780504, 1795265022} are deterministic for every n < 2^64.

### C++
```cpp
// Miller-Rabin, deterministic for all 64-bit n.
using ll = long long;
ll mulmod(ll a, ll b, ll m) { return (__int128)a * b % m; }
ll powmod(ll a, ll e, ll m) {
    ll r = 1 % m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
bool isPrime(ll n) {
    if (n < 2) return false;
    for (ll p : {2,3,5,7,11,13,17,19,23,29,31,37})
        if (n % p == 0) return n == p;
    ll d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; ++s; }
    for (ll a : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        if (a % n == 0) continue;            // base is a multiple of n
        ll x = powmod(a % n, d, n);
        if (x == 1 || x == n - 1) continue;
        bool composite = true;
        for (int r = 0; r < s - 1; ++r) {
            x = mulmod(x, x, n);
            if (x == n - 1) { composite = false; break; }
        }
        if (composite) return false;
    }
    return true;
}
```

### Python
```python
def is_prime(n):  # Miller-Rabin, deterministic for n < 2**64
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)               # Python ints never overflow
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
```

### Java
```java
// Miller-Rabin, deterministic for all 64-bit n; overflow-safe modular multiply.
static long addMod(long a, long b, long m) {      // a, b in [0, m)
    return a >= m - b ? a - (m - b) : a + b;
}
static long mulMod(long a, long b, long m) {      // Russian peasant, O(log b)
    long r = 0;
    a %= m;
    while (b > 0) {
        if ((b & 1) == 1) r = addMod(r, a, m);
        a = addMod(a, a, m);
        b >>= 1;
    }
    return r;
}
static long powMod(long a, long e, long m) {
    long r = 1 % m;
    while (e > 0) {
        if ((e & 1) == 1) r = mulMod(r, a, m);
        a = mulMod(a, a, m);
        e >>= 1;
    }
    return r;
}
static boolean isPrime(long n) {
    if (n < 2) return false;
    for (long p : new long[]{2,3,5,7,11,13,17,19,23,29,31,37})
        if (n % p == 0) return n == p;
    long d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; ++s; }
    for (long a : new long[]{2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        if (a % n == 0) continue;
        long x = powMod(a % n, d, n);
        if (x == 1 || x == n - 1) continue;
        boolean composite = true;
        for (int r = 0; r < s - 1; ++r) {
            x = mulMod(x, x, n);
            if (x == n - 1) { composite = false; break; }
        }
        if (composite) return false;
    }
    return true;
}
```

## Example Problems
1. Codeforces 735D - Taxes (write n as a sum of at most 3 primes → primality of n, n-2, n-4)
2. UVa 10006 - Carmichael Numbers (n is composite yet passes Fermat's test for all a < n)
3. Library Checker - Primality Test (q ≤ 10^4 queries on n < 2^63)

## Pitfalls
- `a*b mod m` overflows 64-bit in C++/Java — use `__int128` or an explicit `mulmod`, never `a*b%m` directly.
- Bases {2,3,5,7,11} alone miss strong pseudoprimes above 2^32; use the full 7-base set for 64-bit.
- Skip a base when `a % n == 0`, otherwise a prime n is wrongly reported composite.
- Loop squares at most s-1 times after the first test — an extra square turns a witness into a false composite.
- Java `long` is signed: keep n < 2^63 and never call `Math.abs` on `Long.MIN_VALUE` differences.

## Related Skills
- `modular_exponentiation.md` – binary powering used by every witness
- `sieve.md` – prefilter small primes / sieve when n ≤ 1e7
- `pollard_rho.md` – Miller-Rabin is the primality oracle inside factorization
