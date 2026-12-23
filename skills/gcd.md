# Greatest Common Divisor (GCD)

## Concept
Largest positive integer dividing both numbers.

## When To Use
- Fraction simplification, LCM, modular inverses.
- N up to 10^18.

## Key Steps
1. Use Euclidean algorithm: `gcd(a, b) = gcd(b, a % b)`.
2. Base case: `gcd(a, 0) = a`.

## Implementations

### C++
```cpp
int gcd(int a, int b) {
    while (b != 0) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
```

### Python
```python
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
```

### Java
```java
int gcd(int a, int b) {
    while (b != 0) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
```

## Example Problems
- Codeforces 242A – Kids and Candies
- UVa 10409 – Die Game

## Pitfalls
- Use long long for large numbers.
- Negative numbers: take absolute values first.

## Related Skills
- `euclidean_egcd.md` – extended GCD
- `sieve.md` – prime generation
