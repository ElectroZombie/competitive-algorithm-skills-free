# LCS – Longest Common Subsequence

**Concept**  
Given two sequences, find longest subsequence present in both. O(N*M) DP, can be optimized to O(min(N,M)) space.

**When To Use**  
- Diff, DNA alignment, version comparison.

**Key Steps**  
1. `dp[i][j]` = LCS length of `A[:i]` and `B[:j]`.
2. If `A[i-1] == B[j-1]`: `dp[i][j] = dp[i-1][j-1] + 1`.
3. Else: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`.

**C++**
```cpp
int lcs(string& A, string& B) {
    int n = A.size(), m = B.size();
    vector<int> dp(m+1, 0);
    for (int i = 1; i <= n; ++i) {
        int prev = 0;
        for (int j = 1; j <= m; ++j) {
            int temp = dp[j];
            if (A[i-1] == B[j-1]) dp[j] = prev + 1;
            else dp[j] = max(dp[j], dp[j-1]);
            prev = temp;
        }
    }
    return dp[m];
}
```

**Python**
```python
def lcs(A, B):
    n, m = len(A), len(B)
    dp = [0]*(m+1)
    for i in range(1, n+1):
        prev = 0
        for j in range(1, m+1):
            temp = dp[j]
            if A[i-1] == B[j-1]: dp[j] = prev + 1
            else: dp[j] = max(dp[j], dp[j-1])
            prev = temp
    return dp[m]
```

**Java**
```java
int lcs(String A, String B) {
    int n = A.length(), m = B.length();
    int[] dp = new int[m+1];
    for (int i = 1; i <= n; ++i) {
        int prev = 0;
        for (int j = 1; j <= m; ++j) {
            int temp = dp[j];
            if (A.charAt(i-1) == B.charAt(j-1)) dp[j] = prev + 1;
            else dp[j] = Math.max(dp[j], dp[j-1]);
            prev = temp;
        }
    }
    return dp[m];
}
```

**Examples**  
1. LeetCode 1143 – Longest Common Subsequence
2. Codeforces 1203C – Common Divisors (LCS variant)
3. UVa 531 – Compromise

**Pitfalls**  
- 2D DP wastes memory; 1D rolling array is O(min(N,M)).
- For reconstruction, need 2D table with backtracking.
- Off-by-one: `dp[i][j]` uses `i-1` and `j-1` indices.