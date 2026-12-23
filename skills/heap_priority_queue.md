# Heap / Priority Queue

**Concept**  
Binary heap stored as array. Parent ≥ (or ≤) children. O(1) peek, O(log N) insert/extract.

**When To Use**  
- Scheduling, Dijkstra, A*, Huffman coding.
- Any problem needing repeated min/max extraction.

**Key Steps**  
1. push: add to end, sift-up.
2. pop: swap root with last, remove last, sift-down.
3. peek: return heap[0].

**C++**
```cpp
#include <queue>
using namespace std;
priority_queue<int> maxHeap;
priority_queue<int, vector<int>, greater<int>> minHeap;
maxHeap.push(5);
int top = maxHeap.top();
maxHeap.pop();
```

**Python**
```python
import heapq
heap = []
heapq.heappush(heap, 5)
heapq.heappop(heap)
```

**Java**
```java
PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
maxHeap.add(5);
int top = maxHeap.peek();
maxHeap.poll();
```

**Examples**  
1. Codeforces 1203F – Nearest Neighbours
2. LeetCode 23 – Merge k Sorted Lists
3. Codeforces 1187A – Lyft Level 5

**Pitfalls**  
- Java: default PriorityQueue is min-heap; use `reverseOrder()` for max-heap.
- Python: `heapq` is min-heap only; negate values for max-heap.
- No arbitrary element removal; use lazy deletion with hash map if needed.