# Edit Distance (Levenshtein)

## Concept
Minimum number of operations (insert, delete, replace) to transform one string into another.

## When To Use
- String transformation problems.
- N, M up to 10^3.

## Key Steps
1. `dp[i][j]` = edit distance of `a[:i]` and `b[:j]`.
2. If `a[i-1] == b[j-1]`: `dp[i][j] = dp[i-1][j-1]`.
3. Else: `dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])`.

## Implementations

### C++
```cpp
int n = a.size(), m = b.size();
vector<vector<int>> dp(n+1, vector<int>(m+1, 0));
for (int i = 1; i <= n; ++i) dp[i][0] = i;
for (int j = 1; j <= m; ++j) dp[0][j] = j;
for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= m; ++j) {
        if (a[i-1] == b[j-1]) dp[i][j] = dp[i-1][j-1];
        else dp[i][j] = 1 + min({dp[i-1][j], dp[i][j-1], dp[i-1][j-1]});
    }
}
int ans = dp[n][m];
```

### Python
```python
n, m = len(a), len(b)
dp = [[0]*(m+1) for _ in range(n+1)]
for i in range(1, n+1): dp[i][0] = i
for j in range(1, m+1): dp[0][j] = j
for i in range(1, n+1):
    for j in range(1, m+1):
        if a[i-1] == b[j-1]:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
print(dp[n][m])
```

### Java
```java
int n = a.length(), m = b.length();
int[][] dp = new int[n+1][m+1];
for (int i = 1; i <= n; ++i) dp[i][0] = i;
for (int j = 1; j <= m; ++j) dp[0][j] = j;
for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= m; ++j) {
        if (a[i-1] == b[j-1]) dp[i][j] = dp[i-1][j-1];
        else dp[i][j] = 1 + Math.min(Math.min(dp[i-1][j], dp[i][j-1]), dp[i-1][j-1]);
    }
}
System.out.println(dp[n][m]);
```

## Example Problems
- Codeforces 1200A – Flight Arrangements
- UVa 526 – String Distance

## Pitfalls
- Use O(min(N,M)) space optimization.
- Time O(NM) may be too slow for 10^5.

## Related Skills
- `lcs_longest_common_subsequence.md` – LCS
- `kmp.md` – string matching
