# Linked Lists

Linked lists test pointer manipulation and edge-case thinking, and they appear in interviews at Amazon, Flipkart and most product companies targeting 15-20 LPA. They are also the foundation for LRU caches and hash-map collision chains.

## Core concepts

A linked list is a sequence of nodes, each holding data and a pointer to the next node. Unlike arrays, insertion and deletion at a known position are O(1), but random access is O(n).

- **Singly linked list**: each node has `next`.
- **Doubly linked list**: nodes have `next` and `prev` - used in LRU caches and `LinkedList` in Java.
- **Circular linked list**: last node points to head - used in round-robin schedulers.
- Memory cost: one pointer per node; no cache-friendly contiguous block like arrays.

## Pointer tricks that solve most problems

- **Fast and slow pointers** (tortoise and hare): detect cycle, find middle node, find the start of a cycle.
- **Dummy head node**: avoids special-casing the head on deletion or insertion.
- **Reversal in place**: iterate with `prev`, `current`, `next` - or use recursion (O(n) stack space).

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def reverse(head):
    prev = None
    current = head
    while current:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

## Common interview questions

- Reverse a linked list (iterative and recursive).
- Detect cycle and find the cycle start - Floyd's algorithm.
- Find the middle node - fast and slow pointers.
- Merge two sorted lists - asked constantly; also merge k sorted lists with a heap.
- Remove nth node from the end - one pass with two pointers spaced by n.
- LRU cache - doubly linked list plus hash map, a system-design favorite.
- Add two numbers represented by lists.

## Tips and edge cases

- Draw the pointer changes before coding; pointer bugs are the most common interview failure.
- Always consider empty list and single-node list.
- Check `fast and fast.next` before moving both pointers.
- If you mutate the list, restore it when the interviewer asks for side-effect-free code.

## Further Reading

- [Linked List Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/data-structures/linked-list/) - Types, operations and problems.
- [Linked List - Wikipedia](https://en.wikipedia.org/wiki/Linked_list) - Trade-offs versus arrays.
- [Reverse Linked List - LeetCode](https://leetcode.com/problems/reverse-linked-list/) - The canonical problem.
- [Linked List Cycle - LeetCode](https://leetcode.com/problems/linked-list-cycle/) - Floyd's cycle detection.
