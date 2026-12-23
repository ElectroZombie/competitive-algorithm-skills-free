# 0/1 Knapsack (DP)

**Concept**  
Maximise total value of items placed in a knapsack of capacity `W`, each item used at most once.

**When To Use**  
- `N ≤ 100`, `W ≤ 10⁵` (or scaled).  
- Problems stating “pick a subset with total weight ≤ W maximising value”.

**Key Steps**  
1. `dp[w]` = maximum value with capacity `w`.  
2. For each item `(w_i, v_i)` iterate `w` from `W` down to `w_i`:
   `dp[w] = max(dp[w], dp[w - w_i] + v_i)`.

**Implementations**

*C++ 17*
```cpp
int W, N; cin >> W >> N;
vector<pair<int,int>> items(N);
for (auto &[w,v] : items) cin >> w >> v;
vector<int> dp(W+1,0);
for (auto [w,v] : items)
    for (int wt = W; wt >= w; --wt)
        dp[wt] = max(dp[wt], dp[wt-w] + v);
cout << dp[W] << '\n';
```

*Python 3*
```python
W, N = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
dp = [0] * (W + 1)
for w, v in items:
    for wt in range(W, w-1, -1):
        dp[wt] = max(dp[wt], dp[wt-w] + v)
print(dp[W])
```

*Java 17*
```java
int W = sc.nextInt(), N = sc.nextInt();
int[][] items = new int[N][2];
for (int i = 0; i < N; i++) items[i][0] = sc.nextInt(); // weight
                         items[i][1] = sc.nextInt(); // value
int[] dp = new int[W+1];
for (int[] it : items) {
    int w = it[0], v = it[1];
    for (int wt = W; wt >= w; wt--) {
        dp[wt] = Math.max(dp[wt], dp[wt-w] + v);
    }
}
System.out.println(dp[W]);
```

**Example Problems**
- **LeetCode 416 – Partition Equal Subset Sum** (equivalent to 0/1 knapsack with target sum = total/2).  
- **Codeforces 580A – Currency System in Geraldion** – minimise number of coins (unbounded knapsack variant, but 0/1 version appears often).

**Pitfalls**
- Using forward loop → becomes unbounded knapsack (each item unlimited).  
- Integer overflow when values large → use `long long`/`BigInteger`.  
- Not resetting `dp` array for multiple test cases.

---
---