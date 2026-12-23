# Quick Sort

**Concept**  
Pick pivot, partition array into elements < pivot and > pivot, recursively sort. Average O(N log N), worst O(N²).

**When To Use**  
- General-purpose sorting, in-place, low extra memory.
- Average case is fast with random pivot.

**Key Steps**  
1. partition(arr, low, high): choose pivot, rearrange, return pivot index.
2. Recursively sort left and right partitions.

**C++**
```cpp
int partition(vector<int>& a, int l, int h) {
    int pivot = a[(l+h)/2];
    int i = l, j = h;
    while (i <= j) {
        while (a[i] < pivot) ++i;
        while (a[j] > pivot) --j;
        if (i <= j) swap(a[i++], a[j--]);
    }
    return i;
}
void quickSort(vector<int>& a, int l, int h) {
    if (l < h) {
        int p = partition(a, l, h);
        quickSort(a, l, p-1);
        quickSort(a, p, h);
    }
}
```

**Python**
```python
def quick_sort(a, low=0, high=None):
    if high is None: high = len(a)-1
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p-1)
        quick_sort(a, p+1, high)

def partition(a, low, high):
    pivot = a[(low+high)//2]
    i, j = low, high
    while i <= j:
        while a[i] < pivot: i += 1
        while a[j] > pivot: j -= 1
        if i <= j:
            a[i], a[j] = a[j], a[i]
            i += 1; j -= 1
    return i
```

**Java**
```java
int partition(int[] a, int low, int high) {
    int pivot = a[(low+high)/2];
    int i = low, j = high;
    while (i <= j) {
        while (a[i] < pivot) i++;
        while (a[j] > pivot) j--;
        if (i <= j) { int t = a[i]; a[i] = a[j]; a[j] = t; i++; j--; }
    }
    return i;
}
void quickSort(int[] a, int low, int high) {
    if (low < high) {
        int p = partition(a, low, high);
        quickSort(a, low, p-1);
        quickSort(a, p+1, high);
    }
}
```

**Examples**  
1. LeetCode 912 – Sort an Array
2. Codeforces 1203A – A trusted ageing process (partition logic)

**Pitfalls**  
- Always choosing first/last element as pivot on sorted data → O(N²). Use random or median-of-three.
- Off-by-one in recursive calls can cause infinite recursion.