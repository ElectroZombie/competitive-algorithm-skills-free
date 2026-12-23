# Bitmask DP

**Concept**  
Dynamic programming over subsets using a bitmask (integer where bit *i* denotes inclusion of element *i*). Frequently used when N ≤ 20 (or ≤ 2⁴⁰ with optimisation).

**When To Use**  
- “Choose a subset of items” problems with small N (≤ 20).  
- Travelling Salesman, minimum vertex cover, set cover, DP on independent sets.

**Key Steps**  
1. `dp[mask]` = best value for the subset represented by `mask`.  
2. Iterate over masks from `1` to `(1<<N)-1`.  
3. Extract lowest set bit `lsb = mask & -mask`, determine element `i = bit_position(lsb)`.  
4. Transition: `dp[mask] = min/max(dp[mask ^ (1<<i)] + cost[i][...])`.

**Implementations**

*C++ 17*
```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int N; cin >> N;
    vector<int> cost(1<<N);
    for (int mask = 1; mask < (1<<N); ++mask) {
        int lsb = mask & -mask;
        int i = __builtin_ctz(lsb);               // position of bit
        dp[mask] = dp[mask ^ lsb] + cost[i];       // example transition
    }
    cout << dp[(1<<N)-1] << '\n';
}
```

*Python 3*
```python
def bitmask_dp(N, cost):
    dp = [0] * (1 << N)
    for mask in range(1, 1 << N):
        lsb = mask & -mask
        i = (lsb.bit_length() - 1)              # index of bit
        dp[mask] = dp[mask ^ lsb] + cost[i]
    return dp[(1 << N) - 1]

if __name__ == "__main__":
    N = int(input())
    cost = list(map(int, input().split()))
    print(bitmask_dp(N, cost))
```

*Java 17*
```java
public class BitmaskDP {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int N = sc.nextInt();
        long[] cost = new long[1 << N];
        for (int mask = 1; mask < (1 << N); mask++) {
            int lsb = mask & -mask;
            int i = Integer.lowestOneBit(lsb);   // index
            cost[mask] = cost[mask ^ lsb] + (long) Math.pow(2, i); // placeholder
        }
        System.out.println(cost[(1 << N) - 1]);
    }
}
```

**Example Problems**
- **UVa 10619 – Cantor’s Theorem** – enumerate all subsets, compute Cantor ordering.  
- **Codeforces 1185C – Multi‑Subject Teams** – choose exactly one student per subject → bitmask DP over subjects.

**Pitfalls**
- Mask overflow when N > 30 (use `long long` or `__int128`).  
- Forgetting to initialise `dp[0] = base case`.  
- Transition that re‑uses an element (ensure each element is used at most once).

---
---