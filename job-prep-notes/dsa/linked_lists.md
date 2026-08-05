# Linked Lists

## Table of Contents

- [What is a linked list, really?](#what-is-a-linked-list-really)
- [The dummy head trick (use it every time)](#the-dummy-head-trick-use-it-every-time)
- [Fast and slow pointers (tortoise and hare)](#fast-and-slow-pointers-tortoise-and-hare)
- [Reversal — the most asked single operation](#reversal--the-most-asked-single-operation)
- [Common Interview Questions](#common-interview-questions)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Linked lists test pointer manipulation and edge-case thinking, and they appear in interviews at Amazon, Flipkart and most product companies targeting 15-20 LPA. They are also the foundation for LRU caches and hash-map collision chains. The good news: there are only about five patterns. Master those and almost every linked-list problem is a variation.

## What is a linked list, really?

Think of a treasure hunt: each clue (node) holds a message and a pointer telling you where the next clue is. You can only ever reach clue #5 by walking through clues 1 to 4. That is the fundamental trade-off versus an [array](arrays.md): a linked list sacrifices random access (O(n) to reach index i) to gain cheap insertion and deletion at a known position (O(1), just relink pointers).

A linked list is a sequence of nodes, each holding data and a pointer to the next node.

- **Singly linked list**: each node has `next`.
- **Doubly linked list**: nodes have `next` and `prev` - used in LRU caches and `LinkedList` in Java.
- **Circular linked list**: last node points to head - used in round-robin schedulers.
- Memory cost: one pointer per node; no cache-friendly contiguous block like arrays.

## The dummy head trick (use it every time)

Deleting or inserting at the head is annoying because `head` itself changes. Fix: create a fake node before the real head, do your logic relative to `dummy.next`, and return `dummy.next` at the end. This removes almost every special case.

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def delete_value(head, target):
    dummy = Node(0, head)      # dummy.next is the real head
    prev = dummy
    cur = head
    while cur:
        if cur.value == target:
            prev.next = cur.next   # skip over cur
            break
        prev = cur
        cur = cur.next
    return dummy.next
```

## Fast and slow pointers (tortoise and hare)

Two pointers moving at different speeds solve a surprising number of problems in one pass, O(n) time, O(1) space:

- **Cycle detection**: slow moves 1 step, fast moves 2. If they meet, there is a cycle.
- **Middle node**: when fast reaches the end, slow is at the middle.
- **Cycle start**: after they meet, reset slow to head, move both one step — they meet at the cycle's start. (Proof: the distance math works out — worth stating confidently in interviews.)

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

## Reversal — the most asked single operation

Iterative reversal keeps three references and relinks one pointer per step. The golden rule: save `next` BEFORE you overwrite it.

Dry run reversing `1 -> 2 -> 3 -> None`:

| step | prev | current | action |
| --- | --- | --- | --- |
| start | None | 1 | - |
| 1 | None | 1 | save next=2, point 1.next=None, prev=1, cur=2 |
| 2 | 1 | 2 | save next=3, point 2.next=1, prev=2, cur=3 |
| 3 | 2 | 3 | save next=None, point 3.next=2, prev=3, cur=None |
| end | 3 | None | return 3 |

```python
def reverse(head):
    prev = None
    current = head
    while current:
        nxt = current.next      # save before overwriting!
        current.next = prev
        prev = current
        current = nxt
    return prev
```

## Common Interview Questions

- Reverse a linked list (iterative and recursive).
- Detect cycle and find the cycle start - Floyd's algorithm.
- Find the middle node - fast and slow pointers.
- Merge two sorted lists - asked constantly; also merge k sorted lists with a [heap](heaps.md).
- Remove nth node from the end - one pass with two pointers spaced by n.
- LRU cache - doubly linked list plus hash map, a system-design favorite (also see [hash tables](hash_tables.md)).
- Add two numbers represented by lists.
- Palindrome linked list - find middle, reverse second half, compare.
- Intersection of two linked lists - align by length difference or the two-pointer walk-around trick.

## Quick revision summary

- O(n) access, O(1) insert/delete at a known position.
- Dummy head kills special cases; save `next` before overwriting.
- Fast/slow pointers: cycle, middle, cycle-start.
- Recursion gives O(n) extra stack space; iterative is O(1).

## Tips and Edge Cases

- Draw the pointer changes before coding; pointer bugs are the most common interview failure.
- Always consider empty list and single-node list.
- Check `fast and fast.next` before moving both pointers.
- If you mutate the list, restore it when the interviewer asks for side-effect-free code.
- For merging/removing, prefer the dummy head pattern over hand-written special cases.

## Further Reading

- [Linked List Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/data-structures/linked-list/) - Types, operations and problems.
- [Linked List - Wikipedia](https://en.wikipedia.org/wiki/Linked_list) - Trade-offs versus arrays.
- [Reverse Linked List - LeetCode](https://leetcode.com/problems/reverse-linked-list/) - The canonical problem.
- [Linked List Cycle - LeetCode](https://leetcode.com/problems/linked-list-cycle/) - Floyd's cycle detection.
- [LRU Cache - LeetCode](https://leetcode.com/problems/lru-cache/) - Hash map + doubly linked list, asked at Flipkart and Zomato.

## Related Topics

- [stacks_queues.md](stacks_queues.md)
- [trees.md](trees.md)
- [hash_tables.md](hash_tables.md)
- [graphs.md](graphs.md)
- [arrays.md](arrays.md)
- [heaps.md](heaps.md)
- [math_number_theory.md](math_number_theory.md)
- [recursion_backtracking.md](recursion_backtracking.md)
- [sliding_window_two_pointers.md](sliding_window_two_pointers.md)
- [sorting_searching.md](sorting_searching.md)

*Generated by job-prep-cli on 2026-08-05.*
