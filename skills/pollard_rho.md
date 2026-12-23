# Pollard's Rho Factorization

## Concept
Randomized factorization: find a non-trivial divisor of composite n with f(x) = x² + c (mod n) and Brent's cycle detection in ~O(n^1/4) expected time, then recurse.

## When To Use
- Fully factor n ≤ 10^18 (or 10^36 with big ints) — trial division to sqrt(n) is too slow.
- Count prime factors / divisors, compute φ(n), radical, or "largest prime divisor".
- Always pair with Miller-Rabin: test primality before recursing.

## Key Steps
1. Strip small primes by trial division (2..10^6 or a small prime list) — kills tiny factors and speeds everything up.
2. Miller-Rabin test each piece; prime → record it (repeated division counts powers).
3. Composite → Pollard's Rho: iterate f(x) = x² + c mod n with Brent's power-of-two cycle detection, batch |x−y| into a product and take `gcd` every 128 steps; backtrack if the batch gcd equals n.
4. Recurse on d and n/d until only primes remain.

### C++
```cpp
// Pollard's Rho (Brent) + Miller-Rabin: factors of n, unsorted.
using ll = long long;
ll mulmod(ll a, ll b, ll m) { return (__int128)a * b % m; }
ll modpow(ll a, ll e, ll m) {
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
        if (a % n == 0) continue;
        ll x = modpow(a % n, d, n);
        if (x == 1 || x == n - 1) continue;
        bool comp = true;
        for (int r = 0; r < s - 1; ++r) { x = mulmod(x, x, n); if (x == n - 1) { comp = false; break; } }
        if (comp) return false;
    }
    return true;
}
ll rhoStep(ll x, ll c, ll n) { return (mulmod(x, x, n) + c) % n; }
ll pollard(ll n) {                     // proper divisor of composite n
    if (n % 2 == 0) return 2;
    static mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
    while (true) {
        ll c = uniform_int_distribution<ll>(1, n - 1)(rng);
        ll y = uniform_int_distribution<ll>(0, n - 1)(rng), x = y, ys = y, q = 1, r = 1, d = 1;
        while (d == 1) {               // Brent: advance r = 1,2,4,... steps
            x = y;
            for (ll i = 0; i < r; ++i) y = rhoStep(y, c, n);
            ll k = 0;
            while (k < r && d == 1) {  // batched gcd, 128 steps at a time
                ys = y;
                ll lim = min(128LL, r - k);
                for (ll i = 0; i < lim; ++i) { y = rhoStep(y, c, n); q = mulmod(q, llabs(x - y), n); }
                k += lim;
                d = gcd(q, n);
            }
            r = min(r * 2, 1LL << 24);
        }
        if (d == n) {                  // batch crossed the cycle: walk back singly
            d = 1;
            while (d == 1) { ys = rhoStep(ys, c, n); d = gcd(llabs(x - ys), n); }
        }
        if (d > 1 && d < n) return d;  // else retry with a new random c
    }
}
void factor(ll n, vector<ll> &out) {
    if (n == 1) return;
    if (isPrime(n)) { out.push_back(n); return; }
    ll d = pollard(n);
    factor(n / d, out); factor(d, out);
}
// usage: strip 2,3,5,... first: while (n % p == 0) { out.push_back(p); n /= p; } then factor(n, out);
```

### Python
```python
import math, random
from miller_rabin import is_prime  # reuse the Miller-Rabin test

def pollard(n):  # proper divisor of composite n (Brent)
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = random.randrange(0, n)
        q, r, d, ys = 1, 1, 1, y
        f = lambda v: (v * v + c) % n
        while d == 1:
            x = y
            for _ in range(r):
                y = f(y)
            k = 0
            while k < r and d == 1:
                ys = y
                lim = min(128, r - k)
                for _ in range(lim):
                    y = f(y)
                    q = q * abs(x - y) % n
                k += lim
                d = math.gcd(q, n)
            r = min(r * 2, 1 << 24)
        if d == n:  # batch gcd overshot: backtrack one step at a time
            d = 1
            while d == 1:
                ys = f(ys)
                d = math.gcd(abs(x - ys), n)
        if 1 < d < n:
            return d

def factorize(n, out=None):
    """Prime factors of n with multiplicity; strips small primes first."""
    if out is None:
        out = []
    p = 2
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        while n % p == 0:
            out.append(p)
            n //= p
    def rec(m):
        if m == 1:
            return
        if is_prime(m):
            out.append(m)
            return
        d = pollard(m)
        rec(m // d)
        rec(d)
    rec(n)
    return out
```

### Java
```java
// Pollard's Rho (Brent) + Miller-Rabin; overflow-safe long arithmetic.
static long addMod(long a, long b, long m) {      // a, b in [0, m)
    return a >= m - b ? a - (m - b) : a + b;
}
static long mulMod(long a, long b, long m) {      // O(log b), no overflow
    long r = 0;
    a %= m;
    while (b > 0) {
        if ((b & 1) == 1) r = addMod(r, a, m);
        a = addMod(a, a, m);
        b >>= 1;
    }
    return r;
}
static long rhoStep(long x, long c, long n) { return addMod(mulMod(x, x, n), c % n, n); }
static long pollard(long n) {                     // proper divisor of composite n
    if (n % 2 == 0) return 2;
    java.util.Random rnd = new java.util.Random();
    while (true) {
        long c = 1 + rnd.nextLong() % (n - 1);
        if (c <= 0) c += n - 1;
        long y = Math.floorMod(rnd.nextLong(), n), x = y, ys = y, q = 1, r = 1, d = 1;
        while (d == 1) {
            x = y;
            for (long i = 0; i < r; i++) y = rhoStep(y, c, n);
            long k = 0;
            while (k < r && d == 1) {
                ys = y;
                long lim = Math.min(128, r - k);
                for (long i = 0; i < lim; i++) {
                    y = rhoStep(y, c, n);
                    q = mulMod(q, Math.abs(x - y), n);
                }
                k += lim;
                d = gcd(q, n);
            }
            r = Math.min(r * 2, 1L << 24);
        }
        if (d == n) {
            d = 1;
            while (d == 1) { ys = rhoStep(ys, c, n); d = gcd(Math.abs(x - ys), n); }
        }
        if (d > 1 && d < n) return d;
    }
}
static long gcd(long a, long b) { while (b != 0) { long t = a % b; a = b; b = t; } return a; }
// isPrime(n): see miller_rabin.md — same 7-base test using mulMod/powMod.
static void factor(long n, java.util.List<Long> out) {
    if (n == 1) return;
    if (isPrime(n)) { out.add(n); return; }
    long d = pollard(n);
    factor(n / d, out); factor(d, out);
}
```

## Example Problems
1. UVa 11466 - Largest Prime Divisor (n up to 10^14: largest prime factor of n)
2. LeetCode 2507 - Smallest Value After Replacing With Sum of Prime Factors (repeated prime factorization)
3. Codeforces 1047C - Enlarge GCD (prime-factorize the gcd to shrink it maximally)

## Pitfalls
- Infinite loop when `pollard` is called on a prime — always Miller-Rabin test before recursing, and retry with a fresh random `c` when the found `d == n`.
- Batch `gcd` returns n when the batch crossed the whole cycle — backtrack from `ys` one step at a time instead of returning n.
- `x*x + c` overflows before `% n` — always `mulmod` (`__int128` in C++, careful `long` add/mul in Java).
- Never forget small-factor pre-stripping: without it, even rho crawls on 2^k and small-prime powers.
- Recursion depth is O(number of prime factors); Python's default recursion limit is fine for ≤ 1000 factors, guard deeper cases.

## Related Skills
- `miller_rabin.md` – the primality oracle every factorization step needs
- `sieve.md` – pre-sieving small primes / full factorization below 1e7
- `euclidean_egcd.md` – gcd used by the rho cycle detection
