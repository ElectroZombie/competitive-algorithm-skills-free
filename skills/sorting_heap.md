# Heap Sort

**Concept**  
Build max-heap, repeatedly extract max and place at end. O(N log N), in-place, not stable.

**When To Use**  
- Guaranteed O(N log N) without recursion depth of quick sort.
- Already have heap implementation.

**Key Steps**  
1. Build max-heap from array.
2. For i = N-1 down to 1: swap a[0] with a[i], heapify reduced heap.

**C++**
```cpp
void heapify(vector<int>& a, int n, int i) {
    int largest = i, l = 2*i+1, r = 2*i+2;
    if (l < n && a[l] > a[largest]) largest = l;
    if (r < n && a[r] > a[largest]) largest = r;
    if (largest != i) { swap(a[i], a[largest]); heapify(a, n, largest); }
}
void heapSort(vector<int>& a) {
    int n = a.size();
    for (int i = n/2-1; i >= 0; --i) heapify(a, n, i);
    for (int i = n-1; i > 0; --i) { swap(a[0], a[i]); heapify(a, i, 0); }
}
```

**Python**
```python
def _heapify_down(a, n, i):
    largest = i
    l, r = 2*i+1, 2*i+2
    if l < n and a[l] > a[largest]: largest = l
    if r < n and a[r] > a[largest]: largest = r
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        _heapify_down(a, n, largest)

def heap_sort(a):
    n = len(a)
    for i in range(n//2-1, -1, -1): _heapify_down(a, n, i)
    for i in range(n-1, 0, -1):
        a[0], a[i] = a[i], a[0]
        _heapify_down(a, i, 0)
```

**Java**
```java
void heapify(int[] a, int n, int i) {
    int largest = i, l = 2*i+1, r = 2*i+2;
    if (l < n && a[l] > a[largest]) largest = l;
    if (r < n && a[r] > a[largest]) largest = r;
    if (largest != i) { int t = a[i]; a[i] = a[largest]; a[largest] = t; heapify(a, n, largest); }
}
void heapSort(int[] a) {
    int n = a.length;
    for (int i = n/2-1; i >= 0; i--) heapify(a, n, i);
    for (int i = n-1; i > 0; i--) { int t = a[0]; a[0] = a[i]; a[i] = t; heapify(a, i, 0); }
}
```

**Examples**  
1. LeetCode 912 – Sort an Array
2. Codeforces 1187A – Lyft Level 5 (priority queue usage)

**Pitfalls**  
- Child index formulas: `2*i+1` and `2*i+2` (0-indexed).
- Must reduce heap size `n` in each extraction iteration.