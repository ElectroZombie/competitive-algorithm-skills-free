# Divide & Conquer (new skill)

**Concept**  
Split problem into independent sub‑problems, solve recursively, combine solutions.

**When To Use**  
- Sorting, order‑statistics, computational geometry, fast multiplication.

**Key Steps**  
1. **Divide** – break input into halves (or smaller chunks).  
2. **Conquer** – recursively solve sub‑problems.  
3. **Combine** – merge results from sub‑problems (e.g., merge sort’s merge step).

**Implementations**

*C++ 17* (merge sort)
```cpp
void mergeSort(vector<int> &a, int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    mergeSort(a, l, m);
    mergeSort(a, m+1, r);
    // merge a[l..m] and a[m+1..r] into temporary array, then copy back
}
```

*Python 3* (quick sort)
```python
def quicksort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)
```

*Java 17* (binary search)
```java
int binarySearch(int[] a, int target) {
    int lo = 0, hi = a.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
```

**Example Problems**
- **Codeforces 1172A – Nauuo and Circles** (binary search + divide‑and‑conquer).  
- **LeetCode 39 – Find Median of Two Sorted Arrays** (divide‑and‑conquer).

**Pitfalls**
- Incorrect combine step (most common error).  
- Overflow in combine (especially with large sums).  
- Base‑case termination (ensure recursion stops).

---
---