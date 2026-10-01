# Linked Lists — Frequently Asked Interview Questions

> The single most-tested data structure in campus interviews (HPE, HSBC, TCS, Accenture...). Almost every round includes at least one: implement, reverse, detect loop, merge. Master this file cold. Solutions in Python; be ready to name complexity every time.

---

## Table of Contents
1. [The Basics (know before anything)](#1-the-basics)
2. [Warmups — Traversal Problems](#2-warmups)
3. [The Big 4 — asked everywhere](#3-the-big-4)
4. [Two-Pointer / Slow-Fast Problems](#4-slow-fast)
5. [Reversal Family](#5-reversal-family)
6. [Merge & Sort Family](#6-merge-sort)
7. [Deletion & Insertion](#7-deletion-insertion)
8. [Advanced / Follow-up Traps](#8-advanced)
9. [Rapid-Fire Fact Sheet](#9-rapid-fire)
10. [Patterns Cheat Table](#10-patterns)

---

## 1. The Basics

### Node definition (write this from memory)

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next
```

### Linked list vs Array (THE most-asked theory question)

| | Array | Singly Linked List |
|---|---|---|
| Memory | Contiguous | Scattered nodes + pointer |
| Access `i`-th element | **O(1)** random access | **O(n)** — must walk |
| Insert/delete at start | O(n) — shift everything | **O(1)** — just rewire |
| Insert/delete at end | O(1) (amortized, if space) | O(n) — must walk to end (O(1) if you keep a tail pointer) |
| Insert/delete at middle | O(n) | O(1) *rewiring*, but **O(n) to find the spot** |
| Memory per element | Just the value | Value + pointer overhead |
| Cache performance | Excellent (locality) | Poor (pointer chasing) |
| Size | Fixed (or amortized resize) | Grows node-by-node |

**One-liner:** *"Arrays win on access and cache locality; linked lists win on cheap structural changes. In practice arrays are faster almost always — linked lists matter when you splice mid-list constantly (LRU cache, adjacency lists, implementations of stack/queue)."*

### Types (be able to draw each)

```
Singly:        [A] → [B] → [C] → None
Doubly:        None ⇄ [A] ⇄ [B] ⇄ [C] ⇄ None
Circular:      [A] → [B] → [C] ─┐
                 ▲──────────────┘
Doubly circular: [A] ⇄ [B] ⇄ [C] ─┐
                   ▲──────────────┘
```

- **Singly** — one `next` pointer; least memory; can only go forward.
- **Doubly** — `prev` + `next`; O(1) deletion given a node; used in LRU cache, browsers (back/forward).
- **Circular** — last node points back to head; used in round-robin schedulers, music playlists.
- **Sentinel/dummy head** — a fake node before the real head; kills all the ugly `if head is None` / head-update edge cases. *Mentioning this scores points.*

### Building & printing (used by every solution below)

```python
def build(values):
    head = cur = ListNode(values[0])
    for v in values[1:]:
        cur.next = ListNode(v)
        cur = cur.next
    return head

def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out
```

---

## 2. Warmups

### Q1. Find the length of a linked list *(asked as warmup constantly)*

```python
def length(head):
    n = 0
    while head:
        n += 1
        head = head.next
    return n
```
O(n) time, O(1) space. **Follow-up:** recursive version → `0 if not head else 1 + length(head.next)` (O(n) stack — say recursion is worse here).

### Q2. Search for a value

```python
def search(head, target):
    while head:
        if head.val == target:
            return True
        head = head.next
    return False
```
O(n) — no binary search on a linked list (no random access). **Trick follow-up:** "Can you binary search a sorted linked list?" → Not usefully; even a sorted LL must walk. Jump pointers (skip list) fix that — know the name.

### Q3. Sum of all nodes *(real HSBC question)*

```python
def sum_list(head):
    total = 0
    while head:
        total += head.val
        head = head.next
    return total
```
O(n) time, O(1) space. Recursive: `0 if not head else head.val + sum_list(head.next)`.

### Q4. Find the middle node (slow/fast — also in §4)

```python
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### Q5. Print the list / convert to array — see `to_list` above. Recursive print: `print(head.val); print_list(head.next)`.

---

## 3. The Big 4

> If your interviewer asks exactly one LL question, it's one of these.

### Q6. Reverse a linked list ⭐ *(asked in nearly every interview — HSBC 2025 included)*

```python
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next      # 1. save forward link
        curr.next = prev     # 2. flip the arrow
        prev, curr = curr, nxt  # 3. advance both
    return prev              # new head
```

**Explain the 3 pointers out loud:** `prev` = the already-reversed part, `curr` = node being processed, `nxt` = saved so the flip doesn't orphan the rest of the list.

```
prev  curr  nxt
None   1 →  2 → 3 → None     (save nxt=2)
       1 → None   2 → 3      (flip; prev=1, curr=2)
            2 → 1 → None   3   (flip again...)
3 → 2 → 1 → None
```

O(n) time, **O(1) space**. **Follow-up they always ask — recursive version:**

```python
def reverse_recursive(curr, prev=None):
    if not curr:
        return prev
    nxt = curr.next
    curr.next = prev
    return reverse_recursive(nxt, curr)
```
O(n) time but O(n) stack space — say iterative is preferred for that reason.

### Q7. Detect a loop/cycle (Floyd's tortoise & hare) ⭐

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next        # moves 1
        fast = fast.next.next   # moves 2
        if slow is fast:        # SAME OBJECT, not equal values
            return True
    return False
```
O(n) time, O(1) space. **Why it works (say it simply):** *once both pointers are inside the loop, the gap between fast and slow shrinks by 1 every step — fast laps and catches slow. No extra memory like the hash-set approach.*

**Follow-up #1 — find WHERE the loop starts:**

```python
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            slow = head                  # reset one to head
            while slow is not fast:      # both move 1 step
                slow, fast = slow.next, fast.next
            return slow                  # meeting point = loop start
    return None
```
(Math: distance from head to loop start = distance from meeting point to loop start, modulo loop length. Say "it follows from pointer arithmetic — I can whiteboard it if you like.")

**Follow-up #2 — length of the loop:** once they meet, keep one pointer fixed, advance the other until it returns → count.

**Follow-up #3 — "Why not use a set?"** → valid answer, O(n) time O(n) space:

```python
def has_cycle_set(head):
    seen = set()
    while head:
        if head in seen: return True   # identity, not value!
        seen.add(head)
        head = head.next
    return False
```
Floyd's beats it on space. Mentioning both + trade-off = graded behavior.

### Q8. Merge two sorted linked lists ⭐

```python
def merge_sorted(l1, l2):
    dummy = ListNode()          # sentinel kills head-edge-cases
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2        # append whatever remains
    return dummy.next
```
O(n+m) time, O(1) space (rewiring, not copying). **Say:** *"this is the merge step of merge sort — so merge sort on linked lists follows directly."*

### Q9. Remove the N-th node from the end ⭐

```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)   # handles deleting the head itself
    fast = slow = dummy
    for _ in range(n):          # fast gets an n-step head start
        fast = fast.next
    while fast.next:            # walk together until fast is at last node
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next  # skip the target
    return dummy.next
```
**One pass**, O(L) time, O(1) space. The dummy node matters: without it, deleting node #1 is a special case. **Trick follow-up:** "delete a given node with only access to that node" → copy the next node's value into it and skip the next (`node.val = node.next.val; node.next = node.next.next`). Works unless it's the tail — say that.

---

## 4. Slow-Fast Family

### Q10. Middle of a linked list

```python
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```
Even length → returns the **second** middle (say so; some versions want the first — condition `while fast.next and fast.next.next` gives that). O(n) time, O(1) space, single pass.

### Q11. Palindrome linked list *(very common — HPE-style)*

Optimal: find middle, reverse the second half, compare, (optionally restore).

```python
def is_palindrome(head):
    # 1. find middle (slow ends at start of 2nd half for odd-length)
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # 2. reverse second half
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    # 3. compare halves
    left, right = head, prev
    while right:                # right half is shorter or equal
        if left.val != right.val:
            return False
        left, right = left.next, right.next
    return True
```
O(n) time, **O(1) space** — this is the answer that impresses. Naive: copy to array and two-pointer → O(n) space. Stack-based half also O(n) — mention trade-offs before coding the optimal one.

### Q12. Intersection of two linked lists

```python
def get_intersection(a, b):
    if not a or not b:
        return None
    p1, p2 = a, b
    while p1 is not p2:
        p1 = p1.next if p1 else b   # switch rails at the end
        p2 = p2.next if p2 else a
    return p1                        # intersection node OR None (they align)
```
**Why the rail-switch works:** both pointers travel `a + b` total distance, so they arrive at the intersection simultaneously. O(n+m) time, O(1) space. Alternatives: hash-set of nodes (O(n) space), or compute length difference and give the longer list a head start.

### Q13. Delete the middle node

Same slow/fast; track `prev` of slow (or use dummy + one-pass), then `prev.next = slow.next`. O(n)/O(1).

---

## 5. Reversal Family

### Q14. Reverse in groups of K (LeetCode 25 — the "senior" follow-up to Q6)

```python
def reverse_k_group(head, k):
    # count k nodes; if fewer, leave them alone
    node, count = head, 0
    while node and count < k:
        node, count = node.next, count + 1
    if count < k:
        return head
    prev = reverse_k_group(node, k)   # reversed rest of the list
    curr = head
    for _ in range(k):                # reverse this group, append to prev
        curr.next, prev, curr = prev, curr, curr.next
    return prev
```
O(n) time, O(n/k) stack (iterative version O(1) — know it exists). **Warm-up they may ask first:** "reverse first K nodes" — same inner loop, no recursion.

### Q15. Reverse alternate K nodes

Same, but after reversing a group of K, **skip** the next K untouched, then continue. Say the loop structure: reverse K → advance 2K → recurse/loop.

### Q16. Rotate a list by K places

```python
def rotate_right(head, k):
    if not head or not head.next or k == 0:
        return head
    # 1. length + connect tail→head (make it circular)
    old = head
    n = 1
    while old.next:
        old, n = old.next, n + 1
    old.next = head
    # 2. find new tail: (n - k % n - 1) steps from head; new head after it
    k %= n
    if k == 0:
        old.next = None
        return head
    tail = head
    for _ in range(n - k - 1):
        tail = tail.next
    new_head = tail.next
    tail.next = None        # break the circle
    return new_head
```
O(n) time, O(1) space. **Key insight:** rotating by n = identity, so `k %= n` first.

### Q17. Swap nodes in pairs

```python
def swap_pairs(head):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        a.next = b.next
        b.next = a
        prev.next = b
        prev = a            # a is now the 2nd of the swapped pair
    return dummy.next
```
Pointer-diagram it if asked — `prev → a → b → rest` becomes `prev → b → a → rest`.

---

## 6. Merge & Sort

### Q18. Merge K sorted linked lists

- **Best:** min-heap of the k current heads → pop smallest, append, push its next. O(N log k), O(k) space.

```python
import heapq
def merge_k(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```
(The `i` tiebreaker avoids comparing ListNodes when values tie.)

- **Alternative:** pairwise divide & conquer — merge lists 2 at a time, log k rounds. Same O(N log k), no heap. **Say both.**

### Q19. Sort a linked list (merge sort — the expected answer)

```python
def sort_list(head):
    if not head or not head.next:
        return head
    # split at middle (slow/fast; .next.next stops one early = left half)
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    mid = slow.next
    slow.next = None                      # cut
    left, right = sort_list(head), sort_list(mid)
    return merge_sorted(left, right)      # reuse Q8!
```
O(n log n) time, O(log n) stack. **Why merge sort and not quicksort?** → quicksort's partitioning needs random access / costs O(n) extra passes on lists; merge sort is natural (split = walk to middle, merge = rewiring) and stable. **Bonus:** for O(1) space fully, bottom-up iterative merge sort — know the name.

### Q20. Add two numbers represented as linked lists (digits reversed)

```python
def add_two_numbers(l1, l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        s = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
        carry, digit = divmod(s, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next
```
O(max(m,n)). **Follow-up:** digits stored *forward* (LeetCode 445) → reverse both lists first, or use a stack. **Trap they check:** don't forget the final carry (`[5] + [5]` → `0 → 1`).

### Q21. Flatten a multilevel linked list

Each node has `child` (and possibly `next`). DFS: for each node, if child exists, splice the flattened child chain between node and node.next, return the tail. O(n) — say "it's a preorder traversal with pointer splicing."

---

## 7. Deletion & Insertion

### Q22. Remove duplicates from a SORTED list

```python
def dedupe_sorted(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next   # skip the duplicate
        else:
            curr = curr.next
    return head
```
O(n), O(1). **Harder variant (LeetCode 82): remove ALL nodes that have duplicates** (`1→1→2→3` → `2→3`) — needs a dummy + `prev` that only advances on a clean node.

### Q23. Remove duplicates from an UNSORTED list

Hash set of seen values; O(n) time, O(n) space. (Buffer-free version: two pointers `curr` + `runner` scans ahead — O(n²) time O(1) space; mention the trade-off.)

### Q24. Delete node with given key / value

Walk with `prev`; on match `prev.next = curr.next`. Dummy node handles deleting the head. O(n).

### Q25. Insert into a sorted linked list

Walk until `curr.next.val >= x`, splice in. Dummy node if the value may become the new head. O(n).

### Q26. Delete N nodes after M nodes

Walk M nodes keeping prev, skip N, reconnect, repeat until end. O(n) — pure pointer choreography.

---

## 8. Advanced

### Q27. Clone a linked list with random pointer ⭐ (LeetCode 138 — favorite follow-up trap)

Each node has `next` **and** `random`. Three approaches — quote all three:

```python
def copy_random_list(head):
    # Method 1: hash map (easy, O(n) space)
    if not head: return None
    old_to_new = {}
    curr = head
    while curr:
        old_to_new[curr] = ListNode(curr.val)
        curr = curr.next
    curr = head
    while curr:
        old_to_new[curr].next = old_to_new.get(curr.next)
        old_to_new[curr].random = old_to_new.get(curr.random)
        curr = curr.next
    return old_to_new[head]
```

**Method 2 (the clever one, O(1) space):** interleave copies in the original list `A → A' → B → B' → ...`, then `copy.random = orig.random.next`, then split the two lists. Say the interleaving idea even if you don't write it.

**Method 3:** recursion with memo — O(n) space, same as method 1.

### Q28. LRU Cache (doubly linked list + hash map) ⭐ — the "LL in the real world" question

```python
class Node:
    def __init__(self, k=0, v=0):
        self.k, self.v = k, v
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}                      # key → node
        self.head = Node()                 # sentinel: MRU side
        self.tail = Node()                 # sentinel: LRU side
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_front(self, node):            # insert after head (MRU)
        node.next, node.next.prev = self.head.next, self.head
        self.head.next.prev, self.head.next = node, node

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node); self._add_front(node)
        return node.v

    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        node = Node(key, value)
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.cap:
            lru = self.tail.prev
            self._remove(lru)
            del self.map[lru.k]
```
**Why a DLL specifically?** → need O(1) removal of a node you already have — that requires `prev` (singly list forces O(n) walk). Map gives O(1) find; DLL gives O(1) reorder. Both O(1) ops together. This is THE standard answer — HashMap question follow-ups often land here.

### Q29. Segregate even and odd (position-wise)

```python
def odd_even_list(head):
    if not head: return None
    odd, even_head, even = head, head.next, head.next
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head
```
O(n) time, O(1) space, stable. (Value-based variant: same two dummy-list technique — one list for evens, one for odds, concatenate.)

### Q30. Deep-dive trick questions (answer in one breath)

- **"Can you implement a stack/queue with linked lists?"** → Yes: push/pop at head = O(1) stack; queue = head + tail pointers. (This is how many std libs do it.)
- **"Josephus problem / circular list"** → circular LL, walk k-1, delete, repeat. Know the recursion `J(n,k) = (J(n-1,k)+k) % n` exists.
- **"Copy list with arbitrary pointer in O(1) space?"** → interleaving method (Q27 method 2).
- **"How would you make a linked list thread-safe?"** → lock per operation, lock-free CAS (say the words "compare-and-swap", Michael-Scott queue), or RCU-style readers. You don't need depth — the vocabulary signals awareness.
- **"Memory isn't contiguous — why use LLs at all?"** → constant-time splicing without shifting, stable node addresses (pointers stay valid), O(1) insertions given a node. Be honest that arrays win most benchmarks.

---

## 9. Rapid-Fire Fact Sheet (night before)

| Question | Answer |
|---|---|
| Access k-th element | Array O(1), linked list **O(n)** |
| Insert at head | LL **O(1)**, array O(n) |
| Reverse LL time/space | O(n) / O(1) iterative; O(n) stack recursive |
| Detect cycle | Floyd's slow/fast, O(n)/O(1) (hash set = O(n) space) |
| Find loop start | After meeting, one ptr → head, both step 1, meet again |
| Middle node | slow/fast; even length → 2nd middle (watch condition) |
| Merge 2 sorted | dummy + tail, O(n+m)/O(1) |
| Merge k sorted | min-heap, O(N log k) — or pairwise D&C |
| Sort a LL | **Merge sort** (not quicksort — no random access) |
| N-th from end | two pointers, n-gap, one pass |
| Palindrome LL | middle → reverse half → compare, O(n)/O(1) |
| Clone with random | hash map O(n) space; interleave = O(1) space |
| LRU cache | HashMap + doubly linked list with sentinels |
| Why dummy/sentinel node? | Kills head-edge cases (delete head, insert at front) |
| `slow is fast` vs `slow == fast` | **identity** — two nodes can hold equal values |
| Circular list use case | Round-robin scheduling, playlists, Josephus |
| DLL over SLL when | O(1) delete-given-node, LRU, browser back/forward |
| Tail pointer buys you | O(1) append (else append is O(n) walk) |

---

## 10. Patterns Cheat Table

> Almost every LL question is one of these 6 patterns. Spot the pattern → say it out loud → code it.

| Pattern | Recognize when you see... | Problems |
|---|---|---|
| **Slow/fast pointers** | middle, cycle, k-th from end, intersection | Q7, Q9, Q10–Q13 |
| **In-place reversal** | "reverse", "reverse in groups", palindrome | Q6, Q14–Q17, Q11 |
| **Dummy head + tail building** | merging, filtering, rebuilding a list | Q8, Q18, Q20, Q22–Q25 |
| **Hash set/map on nodes** | cycle (easy way), duplicates, clone, intersection | Q7, Q23, Q27, Q12 |
| **Rewire with prev tracking** | delete node, splice sublists | Q24, Q26, Q29 |
| **Two dummy lists then concatenate** | partition/segregate (even/odd, <x / ≥x) | Q29, partition-around-x |

**The 3 habits graders look for:**
1. **Dummy node by default** — say "I'll use a dummy head to avoid edge cases."
2. **State complexity without being asked** — "O(n) time, O(1) space."
3. **Offer the follow-up** — "the recursive version is prettier but uses stack; here's the O(1) iterative."

Good luck — if you can write **reverse, cycle-detect, merge, and LRU** on a whiteboard without hesitating, you're covered for 90% of linked-list questions.
