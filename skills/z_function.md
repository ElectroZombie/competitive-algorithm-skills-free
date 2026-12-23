# Z‑Function (linear string preprocessing)

**Concept**  
`z[i]` = length of longest substring starting at `i` that matches prefix of `s`.

**When To Use**  
- Pattern matching, finding repeats, palindrome checking.

**Key Steps**
1. `z[0] = 0` (or n); maintain a window `[l, r]` of the rightmost match found so far.
2. For `i = 1..n-1`: if `i <= r`, initialize `z[i] = min(r-i+1, z[i-l])`.
3. Expand naively while `s[z[i]] == s[i+z[i]]`.
4. If `i+z[i] > r`, update `l = i`, `r = i+z[i]`.

**Implementations**

*C++ 17*
```cpp
vector<int> z_function(string s) {
    int n = s.length(); vector<int> z(n);
    for (int i = 1, l = 0, r = 0; i < n; ++i) {
        if (i <= r) z[i] = min(r - i + 1, z[i - l]);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) ++z[i];
        if (i + z[i] - 1 > r) l = i, r = i + z[i] - 1;
    }
    return z;
}
```

*Python 3*
```python
def z_function(s):
    n = len(s); z = [0]*n
    l = r = 0
    for i in range(1, n):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l, r = i, i + z[i] - 1
    return z
```

*Java 17*
```java
int[] zFunction(String s) {
    int n = s.length(); int[] z = new int[n];
    for (int i = 1, l = 0, r = 0; i < n; ++i) {
        if (i <= r) z[i] = Math.min(r - i + 1, z[i - l]);
        while (i + z[i] < n && s.charAt(z[i]) == s.charAt(i + z[i])) ++z[i];
        if (i + z[i] - 1 > r) { l = i; r = i + z[i] - 1; }
    }
    return z;
}
```

**Example Problems**
- **Codeforces 1370C – Cut and Stick** (use Z‑function to find period).  
- **UVa 1102 – Triangle Drafter** (string period detection).

**Pitfalls**
- `Z[0]` conventionally set to `n` (or 0) – be consistent.  
- Confusing with prefix function; they serve similar but different purposes.

---
---