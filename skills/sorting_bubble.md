# Bubble Sort

**Concept**  
Repeatedly swap adjacent elements that are out of order. Largest element bubbles to end each pass. O(N²), stable.

**When To Use**  
- N ≤ 50 (small arrays where simplicity > performance).
- Educational purposes, almost-sorted data (best case O(N)).

**Key Steps**  
for i in 0..N-2: for j in 0..N-i-2: if a[j] > a[j+1]: swap(a[j], a[j+1])

**C++**
```cpp
void bubbleSort(vector<int>& a) {
    int n = a.size();
    for (int i = 0; i < n-1; ++i)
        for (int j = 0; j < n-i-1; ++j)
            if (a[j] > a[j+1]) swap(a[j], a[j+1]);
}
```

**Python**
```python
def bubble_sort(a):
    n = len(a)
    for i in range(n-1):
        for j in range(0, n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
```

**Java**
```java
void bubbleSort(int[] a) {
    int n = a.length;
    for (int i = 0; i < n-1; ++i)
        for (int j = 0; j < n-i-1; ++j)
            if (a[j] > a[j+1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
}
```

**Examples**  
1. LeetCode 912 – Sort an Array (tiny sub-arrays)
2. Codeforces 798A – Ilya and Bank Account (swap logic)

**Pitfalls**  
- Inner loop range must shrink by `i` each pass.
- Use temp variable for swap, not XOR trick.