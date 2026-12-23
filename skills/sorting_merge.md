# Merge Sort

**Concept**  
Divide array in half, recursively sort halves, merge sorted halves. O(N log N), stable, O(N) extra space.

**When To Use**  
- General-purpose sorting when N > 10⁴.
- When stability is required (e.g., sorting pairs by second key).

**Key Steps**  
1. If N ≤ 1 return.
2. mid = N/2; recursively sort left and right.
3. Merge: two-pointer merge into temp array, copy back.

**C++**
```cpp
void mergeSort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int mid = l + (r - l) / 2;
    mergeSort(a, l, mid);
    mergeSort(a, mid+1, r);
    vector<int> tmp;
    int i = l, j = mid+1;
    while (i <= mid && j <= r)
        tmp.push_back(a[i] <= a[j] ? a[i++] : a[j++]);
    while (i <= mid) tmp.push_back(a[i++]);
    while (j <= r) tmp.push_back(a[j++]);
    for (int k = l; k <= r; ++k) a[k] = tmp[k - l];
}
```

**Python**
```python
def merge_sort(a):
    if len(a) <= 1: return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: merged.append(left[i]); i += 1
        else: merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
```

**Java**
```java
void mergeSort(int[] a, int l, int r) {
    if (l >= r) return;
    int mid = l + (r - l) / 2;
    mergeSort(a, l, mid);
    mergeSort(a, mid+1, r);
    int[] tmp = new int[r - l + 1];
    int i = l, j = mid+1, k = 0;
    while (i <= mid && j <= r)
        tmp[k++] = (a[i] <= a[j]) ? a[i++] : a[j++];
    while (i <= mid) tmp[k++] = a[i++];
    while (j <= r) tmp[k++] = a[j++];
    for (int p = l; p <= r; ++p) a[p] = tmp[p - l];
}
```

**Examples**  
1. LeetCode 912 – Sort an Array
2. Codeforces 1270A – Shashlik Cooking (divide-and-conquer logic)

**Pitfalls**  
- Extra O(N) space can cause MLE for N ≈ 10⁷.
- Merge step must copy remaining elements from either half.