# Two-Pointer on Sorted Array (pair with given sum)

**Concept**  
Given a sorted array, find if any pair sums to `target` in O(N).

**When To Use**  
- "Two Sum II – input array is sorted"
- "Find triplet with sum zero"

**Key Steps**  
1. Sort array (if not already).
2. l = 0, r = N-1.
3. While l < r: s = a[l] + a[r]; if s == target → true; if s < target → l++; else r--.

**C++**
```cpp
bool pairSum(vector<int>& a, int target) {
    int l = 0, r = a.size() - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return true;
        if (s < target) ++l;
        else --r;
    }
    return false;
}
```

**Python**
```python
def pair_sum(a, target):
    a.sort()
    l, r = 0, len(a) - 1
    while l < r:
        s = a[l] + a[r]
        if s == target: return True
        if s < target: l += 1
        else: r -= 1
    return False
```

**Java**
```java
boolean pairSum(int[] a, int target) {
    Arrays.sort(a);
    int l = 0, r = a.length - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return true;
        if (s < target) l++;
        else r--;
    }
    return false;
}
```

**Examples**  
1. LeetCode 167 – Two Sum II
2. Codeforces 1462A – Favorite Sequence

**Pitfalls**  
- Must sort first.
- Return indices vs boolean: adjust accordingly.