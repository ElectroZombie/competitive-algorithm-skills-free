# Singly Linked List

**Concept**  
Each node stores value and pointer to next. O(1) head insert/delete, O(N) search.

**When To Use**  
- Implementing queues, stacks.
- Problems requiring pointer manipulation.

**Key Steps**  
1. Node: `{ value, next }`.
2. insertFront(x): new node → next = head, head = new.
3. deleteFront(): head = head.next.
4. search(x): iterate until found.

**C++**
```cpp
struct Node { int val; Node* next; Node(int v):val(v),next(nullptr){} };
class SinglyLinkedList {
    Node* head = nullptr;
public:
    void insertFront(int v) { Node* n = new Node(v); n->next = head; head = n; }
    int deleteFront() { if (!head) return -1; int v = head->val; Node* tmp = head; head = head->next; delete tmp; return v; }
    bool contains(int v) const { Node* cur = head; while (cur) { if (cur->val == v) return true; cur = cur->next; } return false; }
};
```

**Python**
```python
class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class SinglyLinkedList:
    def __init__(self): self.head = None
    def insert_front(self, v): self.head = Node(v, self.head)
    def delete_front(self):
        if not self.head: return None
        v = self.head.val
        self.head = self.head.next
        return v
    def contains(self, v):
        cur = self.head
        while cur:
            if cur.val == v: return True
            cur = cur.next
        return False
```

**Java**
```java
class Node { int val; Node next; Node(int v){val=v;} }
class SinglyLinkedList {
    Node head = null;
    void insertFront(int v) { Node n = new Node(v); n.next = head; head = n; }
    int deleteFront() { if (head == null) return -1; int v = head.val; head = head.next; return v; }
    boolean contains(int v) { Node cur = head; while (cur != null) { if (cur.val == v) return true; cur = cur.next; } return false; }
}
```

**Examples**  
1. LeetCode 206 – Reverse Linked List
2. Codeforces 1203C – Common Divisors (pointer handling)

**Pitfalls**  
- Always check `head != nullptr` before dereferencing.
- Free memory when deleting nodes (C++ `delete`).