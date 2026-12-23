# String Hashing (Rabin‑Karp / substring search)

**Concept**  
Assign numeric hash to substrings using a base `B` and modulus `MOD`; collisions rare with double hash.

**When To Use**  
- Pattern searching, plagiarism, substring equality.

**Key Steps**
1. Pick a base (e.g. 91138233) and a large prime mod (e.g. 972663749); double-hash to be safe.
2. Precompute `pow[i]` and the prefix hash: `h[i] = h[i-1]*B + s[i]` (mod M).
3. Substring hash: `h[r] - h[l-1]*pow[r-l+1]`, normalized modulo M.
4. Compare substrings by hash equality; on suspicion of collision, verify with a second mod.

**Implementations**

*C++ 17* (single mod)
```cpp
using ll = long long;
const ll B = 1000000007, MOD = 1e9+7; // example
ll power(ll e) { ll r = 1; while(e){ if(e&1) r=r*B%MOD; B=B*B%MOD; e>>=1; } return r; }
struct Hash { string s; int n; vector<ll> pref, pow; Hash(string _s) : s(_s), n(s.size()) {
    pref.resize(n+1); pow.resize(n+1);
    pow[0]=1; for(int i=0;i<n;++i){ pref[i+1] = (pref[i]*B + s[i]) % MOD; pow[i+1] = (pow[i]*B) % MOD; }
} ll getHash(int l, int r) { // [l,r)
    ll res = pref[r] - pref[l]*pow[r-l]%MOD; if(res<0) res+=MOD; return res; }
};
```

*Python 3*
```python
class RabinKarp:
    def __init__(self, s, base=257, mod=10**9+7):
        self.s = s; self.n = len(s); self.base = base; self.mod = mod
        self.power = [1]*(self.n+1)
        self.pref = [0]*(self.n+1)
        for i in range(self.n):
            self.pref[i+1] = (self.pref[i]*base + ord(s[i])) % mod
            self.power[i+1] = (self.power[i]*base) % mod
    def get_hash(self, l, r):  # [l, r)
        return (self.pref[r] - self.pref[l]*self.power[r-l]) % self.mod
```

*Java 17*
```java
class RabinKarp {
    final long base = 257;
    final long mod = (long)1e9 + 7;
    String s; int n;
    long[] power, pref;
    RabinKarp(String s) { this.s = s; n = s.length(); power = new long[n+1]; pref = new long[n+1]; power[0]=1; for(int i=0;i<n;i++){ power[i+1]=(power[i]*base)%mod; pref[i+1]=(pref[i]*base + s.charAt(i))%mod; } }
    long getHash(int l, int r){ // [l,r)
        long res = (pref[r] - pref[l]*power[r-l]%mod + mod)%mod;
        return res;
    }
}
```

**Example Problems**
- **Codeforces 914A – Matching** (use hashing to compare substrings).  
- **UVa 117 – The Postal Worker Rings Once** (string matching via hashing).

**Pitfalls**
- Choose large prime modulus; 1e9+7 may collide → use double hash (two mods).  
- Base must be > alphabet size; mismatched base leads to wrong hash.  
- Not handling 0‑based vs 1‑based indices in `getHash`.

---
---