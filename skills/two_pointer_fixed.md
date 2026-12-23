# Two‑Pointer – Fixed‑Size Sliding Window

**Concept**  
Maintain a window of exactly `K` elements; slide by one position, updating aggregate (sum/min/max) in O(1).

**When To Use**  
- “Maximum average subarray of size K”, “minimum sum subarray of size K”.  
- Constraints: `N ≤ 10⁵`, `K ≤ N`.

**Key Steps**  
1. Compute sum of first `K` elements.  
2. Slide `i` from `K` to `N-1`:
   `current_sum += arr[i] - arr[i-K]`; update answer.

**Implementations**

*C++ 17*
```cpp
int N, K; cin >> N >> K;
vector<long long> a(N);
for (auto &x : a) cin >> x;
long long cur = 0;
for (int i = 0; i < K; ++i) cur += a[i];
long long best = cur;
for (int i = K; i < N; ++i) {
    cur += a[i] - a[i-K];
    best = max(best, cur);
}
cout << best << '\n';
```

*Python 3*
```python
N, K = map(int, input().split())
a = list(map(int, input().split()))
cur = sum(a[:K])
best = cur
for i in range(K, N):
    cur += a[i] - a[i-K]
    best = max(best, cur)
print(best)
```

*Java 17*
```java
int N = sc.nextInt(), K = sc.nextInt();
long[] a = new long[N];
for (int i = 0; i < N; i++) a[i] = sc.nextLong();
long cur = 0;
for (int i = 0; i < K; i++) cur += a[i];
long best = cur;
for (int i = K; i < N; i++) {
    cur += a[i] - a[i-K];
    best = Math.max(best, cur);
}
System.out.println(best);
```

**Example Problems**
- **AtCoder ABC 119 C – Nickname** – find max substring score of length K.  
- **LeetCode 903 – Valid Permutations for DI Sequence** (variation; uses sliding window to count).

**Pitfalls**
- Off‑by‑one when `K = N` (loop does not execute).  
- Using `float` for average → precision errors; keep as rational or use `long double`.  
- Not handling `K > N` gracefully.

---
---