# Two‑Pointer – Variable‑Size Sliding Window (expand‑shrink)

**Concept**  
Expand right pointer while condition holds; shrink left pointer when condition violated. Each element processed at most twice → O(N).

**When To Use**  
- “Smallest subarray with sum ≥ S”, “longest substring with at most K distinct characters”.  
- Works when all numbers are non‑negative (for sum‑based) or when condition is monotonic.

**Key Steps**
```text
left = 0, cur = 0
for right = 0 .. N-1:
    cur += a[right]
    while condition_violated(cur):
        cur -= a[left]; left++
    update answer with (right‑left+1)
```

**Implementations**

*C++ 17* (smallest subarray sum ≥ S)
```cpp
int N, S; cin >> N >> S;
vector<int> a(N);
for (auto &x : a) cin >> x;
int left = 0; long long cur = 0; int best = N+1;
for (int right = 0; right < N; ++right) {
    cur += a[right];
    while (cur >= S) {
        best = min(best, right - left + 1);
        cur -= a[left++];
    }
}
if (best > N) cout << "0\n";
else cout << best << '\n';
```

*Python 3*
```python
N, S = map(int, input().split())
a = list(map(int, input().split()))
left = cur = 0
best = N + 1
for right, val in enumerate(a):
    cur += val
    while cur >= S:
        best = min(best, right - left + 1)
        cur -= a[left]
        left += 1
print(0 if best > N else best)
```

*Java 17*
```java
int N = sc.nextInt(), S = sc.nextInt();
int[] a = new int[N];
for (int i = 0; i < N; i++) a[i] = sc.nextInt();
int left = 0; long cur = 0; int best = N + 1;
for (int right = 0; right < N; right++) {
    cur += a[right];
    while (cur >= S) {
        best = Math.min(best, right - left + 1);
        cur -= a[left++];
    }
}
System.out.println(best > N ? 0 : best);
```

**Example Problems**
- **LeetCode 209 – Minimum Size Subarray Sum** – classic.  
- **Codeforces 1295A – Arena** (variant: minimal length segment with sum ≥ p).

**Pitfalls**
- Infinite loop if `left` never advances (always check `left <= right`).  
- Works only when all numbers are non‑negative; negative numbers require prefix‑sum + hashmap.  
- Forgetting to initialise `best` to “infinity” (use `N+1`).

---
---