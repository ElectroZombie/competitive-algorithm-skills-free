# Hash Map (Dictionary)

**Concept**  
Key-value store with average O(1) lookup/insert/delete via hash function.

**When To Use**  
- Frequency counting, memoization, complement lookup.

**Key Steps**  
1. `insert(key, value)`
2. `lookup(key)` → value or default
3. `erase(key)`

**C++**
```cpp
#include <unordered_map>
unordered_map<string, int> freq;
freq["apple"]++;
int cnt = freq["apple"];
freq.erase("apple");
```

**Python**
```python
freq = {}
freq["apple"] = freq.get("apple", 0) + 1
cnt = freq["apple"]
del freq["apple"]
```

**Java**
```java
HashMap<String,Integer> freq = new HashMap<>();
freq.put("apple", freq.getOrDefault("apple", 0) + 1);
int cnt = freq.get("apple");
freq.remove("apple");
```

**Examples**  
1. LeetCode 1 – Two Sum
2. Codeforces 1203D – Remove a Subsequence

**Pitfalls**  
- Poor hash → collisions → O(N). Use good hash or `std::map`/`TreeMap` for worst-case O(log N).
- Python dict preserves insertion order (3.7+); use `collections.OrderedDict` if needed.