# KMP Prefix Function (string matching)

**Concept**  
Prefix function `π[i]` = length of longest proper prefix of `s[0..i]` that is also suffix.

**When To Use**  
- Find pattern in text O(N + M), also for prefix borders.

**Key Steps**
1. Build the prefix function π on the pattern: π[i] = longest proper prefix of P[0..i] that is also a suffix.
2. Scan the text with two pointers; on mismatch jump `i = π[i-1]` instead of restarting.
3. When `i == m`, a match ends here; set `i = π[i-1]` to catch overlapping matches.
4. Total complexity O(n + m).

**Implementations**

*C++ 17*
```cpp
vector<int> prefix_func(string s) {
    int n = s.size(); vector<int> pi(n);
    for (int i = 1; i < n; ++i) {
        int j = pi[i-1];
        while (j > 0 && s[i] != s[j]) j = pi[j-1];
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }
    return pi;
}
```

*Python 3*
```python
def prefix_function(s):
    n = len(s); pi = [0]*n
    for i in range(1, n):
        j = pi[i-1]
        while j > 0 and s[i] != s[j]:
            j = pi[j-1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return pi
```

*Java 17*
```java
int[] prefixFunction(String s) {
    int n = s.length(); int[] pi = new int[n];
    for (int i = 1; i < n; ++i) {
        int j = pi[i-1];
        while (j > 0 && s.charAt(i) != s.charAt(j)) j = pi[j-1];
        if (s.charAt(i) == s.charAt(j)) ++j;
        pi[i] = j;
    }
    return pi;
}
```

**Example Problems**
- **LeetCode 28 – StrStr** (implement `strStr` using KMP).  
- **Codeforces 1326A – Train Car Selection** (use prefix function to find period).

**Pitfalls**
- Off‑by‑one when using `π` to compute pattern occurrences.  
- Forgetting to rebuild `π` for each new pattern.

---
---