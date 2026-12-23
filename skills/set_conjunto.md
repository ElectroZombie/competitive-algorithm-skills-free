# Set (Hash Set)

**Concept**  
Collection of unique elements. O(1) average insert/delete/contains.

**When To Use**  
- Deduplication, union of sets, visited markers.

**Key Steps**  
1. insert(x)
2. contains(x)
3. erase(x)

**C++**
```cpp
#include <unordered_set>
unordered_set<int> us;
us.insert(5);
bool has = us.count(5);
us.erase(5);
```

**Python**
```python
s = set()
s.add(5)
has = 5 in s
s.remove(5)
```

**Java**
```java
HashSet<Integer> set = new HashSet<>();
set.add(5);
boolean has = set.contains(5);
set.remove(5);
```

**Examples**  
1. LeetCode 217 – Contains Duplicate
2. Codeforces 1203B – Equal Rectangles

**Pitfalls**  
- Removing while iterating → ConcurrentModificationException (Java) or RuntimeError (Python).
- For ordered iteration, use `TreeSet` / `std::set` / `sortedcontainers.SortedSet`.