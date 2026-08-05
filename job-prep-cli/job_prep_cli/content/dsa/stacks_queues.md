# Stacks and Queues

Stacks and queues are the workhorses behind recursion, parsing, BFS and scheduling. Interviewers at 15-20 LPA companies test not just the ADTs but their applications: monotonic stacks, queues implemented from stacks, and BFS orderings.

## Core concepts

- **Stack**: LIFO. Push/pop/top are O(1). Used for undo, call stacks, expression evaluation.
- **Queue**: FIFO. Enqueue/dequeue are O(1). Used for BFS, task scheduling, buffers.
- **Deque**: double-ended queue; supports both ends in O(1) - `collections.deque` in Python.
- **Priority queue**: element with highest priority leaves first - implemented with a heap.

Python notes: use `list` as a stack, `collections.deque` as a queue (a `list` pops from index 0 in O(n)).

## Monotonic stack pattern

A monotonic stack keeps elements in increasing or decreasing order and answers "next greater / next smaller element" in O(n) for each element, instead of the naive O(n^2).

```python
def next_greater_elements(nums):
    result = [-1] * len(nums)
    stack = []
    for i in range(len(nums) - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()
        if stack:
            result[i] = nums[stack[-1]]
        stack.append(i)
    return result
```

Applications: next greater element, largest rectangle in a histogram, daily temperatures, stock span.

## Queue using stacks and stack using queues

- **Queue from two stacks**: enqueue into the in-stack; on dequeue, if the out-stack is empty, pour all elements from the in-stack into it. Amortized O(1) per operation.
- **Stack from two queues**: keep one queue as the main store; push by appending then rotating the queue.

## Common interview questions

- Valid parentheses - stack, asked at nearly every company.
- Implement queue using stacks and vice versa.
- Next greater element - monotonic stack.
- Min stack - stack that returns the minimum in O(1) with a second stack storing running minima.
- Sliding window maximum - deque-based algorithm, O(n).
- Design a circular queue.

## Tips and edge cases

- State the ADT you choose and its complexities before coding.
- For monotonic stacks, decide whether to store indices or values - indices are usually safer.
- Sliding window maximum with a deque: maintain decreasing order inside the deque, evict indices out of the window from the front.
- When asked to "implement a stack", clarify thread safety needs (add locks only if asked).

## Further Reading

- [Stack Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/stack-data-structure/) - Operations and applications.
- [Queue Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/queue-data-structure/) - Types and applications.
- [Monotonic Stack - LeetCode pattern](https://leetcode.com/discuss/study-guide/2347639/a-comprehensive-guide-and-template-for-monotonic-stack-based-problems) - Comprehensive guide and templates.
- [Sliding Window Maximum - LeetCode](https://leetcode.com/problems/sliding-window-maximum/) - Deque application.
