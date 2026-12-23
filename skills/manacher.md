# Manacher – All Palindromic Substrings

**Concept**  
Find all palindromic substrings in O(N) time. Computes `d1[i]` (odd-length palindromes centered at i) and `d2[i]` (even-length palindromes centered between i-1 and i).

**When To Use**  
- Count all palindromic substrings, find longest palindrome.
- String length up to 10⁵–10⁶.

**Key Steps**  
1. `d1[i]` = max radius of odd palindrome centered at i.
2. `d2[i]` = max radius of even palindrome centered at i-1 (between i-1 and i).
3. Use mirror property: `d1[i] = min(d1[mirror], r - i)` etc.

**C++**
```cpp
vector<int> d1, d2;
void manacher(const string& s) {
    int n = s.size();
    d1.resize(n);
    for (int i = 0, l = 0, r = -1; i < n; ++i) {
        int k = (i > r) ? 1 : min(d1[l + r - i], r - i + 1);
        while (i-k >= 0 && i+k < n && s[i-k] == s[i+k]) ++k;
        d1[i] = k;
        if (i + k - 1 > r) { l = i - k + 1; r = i + k - 1; }
    }
    d2.resize(n);
    for (int i = 0, l = 0, r = -1; i < n; ++i) {
        int k = (i > r) ? 0 : min(d2[l + r - i + 1], r - i + 1);
        while (i-k-1 >= 0 && i+k < n && s[i-k-1] == s[i+k]) ++k;
        d2[i] = k;
        if (i + k - 1 > r) { l = i - k; r = i + k - 1; }
    }
}
```

**Python**
```python
def manacher(s):
    n = len(s)
    d1 = [0]*n
    for i in range(n):
        k = 1 if i == 0 else min(d1[l+r-i] if i <= r else 0, r-i+1) if i <= r else 1
        # Simplified – full implementation below
    # Full version:
    d1 = [0]*n
    l, r = 0, -1
    for i in range(n):
        k = 1 if i > r else min(d1[l+r-i], r-i+1)
        while i-k >= 0 and i+k < n and s[i-k] == s[i+k]: k += 1
        d1[i] = k
        if i+k-1 > r: l, r = i-k+1, i+k-1
    d2 = [0]*n
    l, r = 0, -1
    for i in range(n):
        k = 0 if i > r else min(d2[l+r-i+1], r-i+1)
        while i-k-1 >= 0 and i+k < n and s[i-k-1] == s[i+k]: k += 1
        d2[i] = k
        if i+k-1 > r: l, r = i-k, i+k-1
    return d1, d2
```

**Java 17**
```java
int[] d1, d2;
void manacher(String s) {
    int n = s.length();
    d1 = new int[n];
    d2 = new int[n];
    for (int i = 0, l = 0, r = -1; i < n; ++i) {
        int k = (i > r) ? 1 : Math.min(d1[l + r - i], r - i + 1);
        while (i - k >= 0 && i + k < n && s.charAt(i - k) == s.charAt(i + k)) ++k;
        d1[i] = k;
        if (i + k - 1 > r) { l = i - k + 1; r = i + k - 1; }
    }
    for (int i = 0, l = 0, r = -1; i < n; ++i) {
        int k = (i > r) ? 0 : Math.min(d2[l + r - i + 1], r - i + 1);
        while (i - k - 1 >= 0 && i + k < n && s.charAt(i - k - 1) == s.charAt(i + k)) ++k;
        d2[i] = k;
        if (i + k - 1 > r) { l = i - k; r = i + k - 1; }
    }
}
```

**Examples**  
1. Codeforces 1373D – Maximum Sum on Even Positions (palindrome counting)
2. LeetCode 5 – Longest Palindromic Substring (can use Manacher)
3. Codeforces 1326B – Maximums

**Pitfalls**  
- Odd and even palindromes must be computed separately.
- Mirror index calculation: `l + r - i` for d1, `l + r - i + 1` for d2.
- Total palindromic substrings = sum of d1[i] + sum of d2[i].