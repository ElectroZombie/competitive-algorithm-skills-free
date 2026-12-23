# Binary Search

## Concept
Find a target value or boundary in a sorted array by repeatedly halving the search interval.

## When To Use
- Sorted array or monotonic predicate.
- O(log N) required; N up to 10^18.

## Key Steps
1. `lo = 0`, `hi = N-1`.
2. `mid = (lo+hi)/2`.
3. If `a[mid] == target` → found; else adjust `lo` or `hi`.

## Implementations

### C++
```cpp
int binary_search(vector<int>& a, int target) {
    int lo = 0, hi = a.size()-1;
    while (lo <= hi) {
        int mid = lo + (hi-lo)/2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid+1;
        else hi = mid-1;
    }
    return -1;
}
```

### Python
```python
def binary_search(a, target):
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == target: return mid
        if a[mid] < target: lo = mid+1
        else: hi = mid-1
    return -1
```

### Java
```java
int binarySearch(int[] a, int target) {
    int lo = 0, hi = a.length-1;
    while (lo <= hi) {
        int mid = lo + (hi-lo)/2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid+1;
        else hi = mid-1;
    }
    return -1;
}
```

## Example Problems
- LeetCode 704 – Binary Search
- Codeforces 1352B – Same Parity Summands

## Pitfalls
- Off-by-one in `lo <= hi` vs `lo < hi`.
- Overflow in `mid = (lo+hi)/2` for large values; use `lo + (hi-lo)/2`.

## Related Skills
- `binary_search_answer.md` – binary search on answer
- `two_pointer_sorted.md` – two pointers on sorted array