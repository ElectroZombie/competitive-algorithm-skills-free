# Sieve of Eratosthenes

## Concept
Generate all primes up to N in O(N log log N).

## When To Use
- Prime factorization, counting primes, multiple queries.
- N up to 10^7.

## Key Steps
1. Initialize `isPrime[i] = true` for all i.
2. Mark 0 and 1 as false.
3. For p from 2 to sqrt(N): if prime, mark multiples as false.

## Implementations

### C++
```cpp
int N = 1e6;
vector<bool> isPrime(N+1, true);
isPrime[0] = isPrime[1] = false;
for (int p = 2; p*p <= N; ++p) {
    if (isPrime[p]) {
        for (int i = p*p; i <= N; i += p) isPrime[i] = false;
    }
}
vector<int> primes;
for (int i = 2; i <= N; ++i) if (isPrime[i]) primes.push_back(i);
```

### Python
```python
N = 10**6
isPrime = [True]*(N+1)
isPrime[0] = isPrime[1] = False
for p in range(2, int(N**0.5)+1):
    if isPrime[p]:
        for i in range(p*p, N+1, p):
            isPrime[i] = False
primes = [i for i in range(2, N+1) if isPrime[i]]
```

### Java
```java
int N = (int)1e6;
boolean[] isPrime = new boolean[N+1];
Arrays.fill(isPrime, true);
isPrime[0] = isPrime[1] = false;
for (int p = 2; p*p <= N; ++p) {
    if (isPrime[p]) {
        for (int i = p*p; i <= N; i += p) isPrime[i] = false;
    }
}
List<Integer> primes = new ArrayList<>();
for (int i = 2; i <= N; ++i) if (isPrime[i]) primes.add(i);
```

## Example Problems
- Codeforces 236A – Boy or Girl
- UVa 10394 – Twin Primes

## Pitfalls
- Use `p*p` to avoid overflow.
- For segmented sieve, use O(sqrt(N)) memory.

## Related Skills
- `modular_exponentiation.md` – modular arithmetic
- `number_theory_problem_evaluator.md` – number theory evaluator
