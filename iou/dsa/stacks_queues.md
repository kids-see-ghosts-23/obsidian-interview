# Stacks and Queues

## Table of Contents

- [Core concepts — two everyday analogies](#core-concepts--two-everyday-analogies)
- [Monotonic stack pattern — next greater element](#monotonic-stack-pattern--next-greater-element)
- [Queue using two stacks (amortized O(1))](#queue-using-two-stacks-amortized-o1)
- [Common Interview Questions](#common-interview-questions)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Stacks and queues are the workhorses behind recursion, parsing, BFS and scheduling. Interviewers at 15-20 LPA companies test not just the ADTs but their applications: monotonic stacks, queues implemented from stacks, and BFS orderings. If you understand the two mental models — a stack of plates, a queue at a ticket counter — the code follows naturally.

## Core concepts — two everyday analogies

- **Stack (LIFO)**: a stack of plates. The last plate you put on top is the first one you take off. Used for undo in editors, the call stack during recursion, and expression evaluation.
- **Queue (FIFO)**: a line at a ticket counter. The person who arrived first gets served first. Used for BFS, task scheduling, and message buffers.
- **Deque**: double-ended queue; supports both ends in O(1) - `collections.deque` in Python. The engine behind sliding-window-maximum.
- **Priority queue**: element with highest priority leaves first - implemented with a [heap](heaps.md), not a plain queue.

Python notes: use `list` as a stack (append/pop are O(1) at the end), `collections.deque` as a queue (a `list` pops from index 0 in O(n) — a common beginner trap).

## Monotonic stack pattern — next greater element

A monotonic stack keeps elements in increasing or decreasing order and answers "next greater / next smaller element" in O(n) total instead of the naive O(n^2).

The insight: when you are at element `i`, every element still on the stack that is smaller than `nums[i]` now knows that `nums[i]` is its "next greater element". So you pop them and record the answer, then push `i`. Each element is pushed once and popped once: O(n).

Dry run on `[2, 1, 5, 3]` (right to left):

| i | element | stack (indices) | result |
| --- | --- | --- | --- |
| 3 | 3 | [] -> push 3 | -1 |
| 2 | 5 | pop 3 (3 <= 5) -> empty | -1, push 2 |
| 1 | 1 | stack top is 5 > 1 | 5, push 1 |
| 0 | 2 | pop 1 (1 <= 2); top is 5 > 2 | 5, push 0 |

Answer: `[5, 5, -1, -1]`. Verify: next greater of 2 is 5, of 1 is 5, of 5 is none, of 3 is none.

```python
def next_greater_elements(nums):
    result = [-1] * len(nums)
    stack = []                 # stores indices, not values
    for i in range(len(nums) - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()
        if stack:
            result[i] = nums[stack[-1]]
        stack.append(i)
    return result
```

Applications: next greater element, largest rectangle in a histogram, daily temperatures, stock span. Many of these have their own note-worthy walkthroughs in [stack-based problems](stack_based_problems.md).

## Queue using two stacks (amortized O(1))

Enqueue into the "in" stack. On dequeue, if the "out" stack is empty, pour every element from "in" into "out" (this reverses the order — exactly what a queue needs).

```python
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        self.peek()                  # ensure out_stack has the front
        return self.out_stack.pop()

    def peek(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]
```

Each element moves between stacks at most twice, so the amortized cost of every operation is O(1). The reverse problem — stack from two queues — is a classic exercise in [thinking through data structures](recursion_backtracking.md).

## Common Interview Questions

- Valid parentheses - stack, asked at nearly every company (see [stack-based problems](stack_based_problems.md)).
- Implement queue using stacks and vice versa.
- Next greater element - monotonic stack.
- Min stack - stack that returns the minimum in O(1) with a second stack storing running minima.
- Sliding window maximum - deque-based algorithm, O(n), a direct relative of the [sliding window](sliding_window_two_pointers.md) pattern.
- Design a circular queue.
- Evaluate reverse Polish notation / infix to postfix - stack applications.

## Quick revision summary

- Stack: LIFO, list. Queue: FIFO, deque. Deque: both ends. Priority queue: heap.
- Monotonic stack: each element pushed/popped once -> O(n) for next-greater problems.
- Two stacks make a queue (amortized O(1)); two queues make a stack.

## Tips and Edge Cases

- State the ADT you choose and its complexities before coding.
- For monotonic stacks, decide whether to store indices or values - indices are usually safer (you can always get the value, and you need the index for span/length problems).
- Sliding window maximum with a deque: maintain decreasing order inside the deque, evict indices out of the window from the front.
- When asked to "implement a stack", clarify thread safety needs (add locks only if asked).
- BFS uses a queue — see [graphs](graphs.md) for why the queue makes BFS level-by-level.

## Further Reading

- [Stack Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/stack-data-structure/) - Operations and applications.
- [Queue Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/queue-data-structure/) - Types and applications.
- [Monotonic Stack - LeetCode pattern](https://leetcode.com/discuss/study-guide/2347639/a-comprehensive-guide-and-template-for-monotonic-stack-based-problems) - Comprehensive guide and templates.
- [Sliding Window Maximum - LeetCode](https://leetcode.com/problems/sliding-window-maximum/) - Deque application.

## Related Topics

- [stack_based_problems.md](stack_based_problems.md)
- [linked_lists.md](linked_lists.md)
- [graphs.md](graphs.md)
- [recursion_backtracking.md](recursion_backtracking.md)
- [trees.md](trees.md)

*Generated by job-prep-cli on 2026-08-05.*
