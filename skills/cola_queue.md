# Cola (FIFO Queue)

**Concept**  
FIFO data structure. O(1) enqueue/dequeue.

**When To Use**  
- BFS, level-order traversal, round-robin scheduling.

**Key Steps**  
1. enqueue(x): push back.
2. dequeue(): pop front.

**C++**
```cpp
#include <queue>
using namespace std;
queue<int> q;
q.push(5);
int front = q.front();
q.pop();
```

**Python**
```python
from collections import deque
q = deque()
q.append(5)
front = q.popleft()
```

**Java**
```java
import java.util.*;
Queue<Integer> q = new ArrayDeque<>();
q.offer(5);
int front = q.peek();
q.poll();
```

**Examples**  
1. Codeforces 1203A – Bear and Big Brother
2. LeetCode 994 – Rotting Oranges (BFS)

**Pitfalls**  
- Python: `list.pop(0)` is O(N); always use `collections.deque`.
- C++ `queue` has no `peek()`; use `front()`.