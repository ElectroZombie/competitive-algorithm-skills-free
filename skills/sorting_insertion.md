# Insertion Sort

**Concept**  
Build sorted array by inserting each element into its correct position. O(N²), stable, in-place.

**When To Use**  
- N ≤ 50, or almost-sorted data (best case O(N)).
- Small sub-arrays in merge/quick sort hybrids.

**Key Steps**  
for i = 1..N-1: key = a[i]; j = i-1; while j >= 0 and a[j] > key: a[j+1] = a[j]; j--; a[j+1] = key

**C++**
```cpp
void insertionSort(vector<int>& a) {
    int n = a.size();
    for (int i = 1; i < n; ++i) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) { a[j+1] = a[j]; --j; }
        a[j+1] = key;
    }
}
```

**Python**
```python
def insertion_sort(a):
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
```

**Java**
```java
void insertionSort(int[] a) {
    int n = a.length;
    for (int i = 1; i < n; ++i) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) { a[j+1] = a[j]; --j; }
        a[j+1] = key;
    }
}
```

**Examples**  
1. LeetCode 147 – Insertion Sort List (linked list version)
2. Codeforces 70A – Domino piling (incremental building)

**Pitfalls**  
- Off-by-one in while condition: `j >= 0` not `j > 0`.
- Not handling empty array (n == 0).