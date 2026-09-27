# Heaps and Priority Queues

## Table of Contents

- [What is a heap, really?](#what-is-a-heap-really)
- [Insert and extract, step by step](#insert-and-extract-step-by-step)
- [The top-K pattern](#the-top-k-pattern)
- [K-way merge](#k-way-merge)
- [Median of a stream (two heaps)](#median-of-a-stream-two-heaps)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Heaps power scheduling, top-K problems, Dijkstra and merge-k-lists questions that show up in 15-20 LPA interviews. The key insight interviewers check is that you know heap operations are O(log n) and that extraction gives the extreme in O(1). Think of a min-heap as a hospital emergency ward: the most critical patient is always treated first, no matter when they arrived.

## What is a heap, really?

A binary heap is a complete binary tree stored in an array, satisfying the heap property: a max-heap has every parent >= its children (root = largest), a min-heap has every parent <= its children (root = smallest). "Complete" means every level is fully filled except possibly the last, which is filled left to right — that is what lets us store the whole tree in a flat array with pure index arithmetic.

- Array layout: for node at index `i`, children are `2*i+1` and `2*i+2`, parent is `(i-1)//2`. No pointers needed at all.
- **Insert** (sift up): add at the end, bubble up while the parent is larger (min-heap) - O(log n).
- **Extract min** (sift down): swap root with last, remove last, bubble the new root down - O(log n).
- **Peek** at the min/max: O(1) — just read the root.
- **Heapify**: build a heap from an array in O(n) by sifting down from the last internal node (not O(n log n) — the math works out because most nodes are near the bottom).

```python
import heapq

# Python's heapq is a MIN-heap.
heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)
smallest = heapq.heappop(heap)  # 2
```

## Insert and extract, step by step

Insert 1 into min-heap `[2, 5, 8]`:

1. Append: `[2, 5, 8, 1]` (index 3).
2. Compare 1 with parent (index 1, value 5): 1 < 5, swap -> `[2, 1, 8, 5]`.
3. Compare 1 with parent (index 0, value 2): 1 < 2, swap -> `[1, 2, 8, 5]`.
4. Root reached. Done: `[1, 2, 8, 5]`.

Each step halves the distance to the root, so O(log n). The same walk in reverse (bubbling a swapped root down) is extract-min.

## The top-K pattern

To find the K largest elements: maintain a **min-heap of size K**; push each element and evict the smallest when the heap exceeds size K. The heap always holds the K largest seen so far, with the smallest of them at the root.

Why a min-heap and not a max-heap? Because we need to know the smallest member of the current top-K (the one to kick out). Complexity: O(n log K) — each of n elements costs at most O(log K). For K close to n, sorting is fine instead.

```python
import heapq

def top_k_largest(nums, k):
    return heapq.nlargest(k, nums)
```

Related problems: Kth largest element in an array/stream, top K frequent elements (hash map + heap — see [hash tables](hash_tables.md)).

## K-way merge

Merge K sorted lists by pushing each list's head into a min-heap; pop the smallest, push its successor from the same list. O(n log K) total.

```python
def merge_k_lists(lists):
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    result = []
    while heap:
        value, i, j = heapq.heappop(heap)
        result.append(value)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return result
```

This is the classic "merge k sorted lists" question at Amazon and Google — the single-list version is the [linked list](linked_lists.md) merge problem.

## Median of a stream (two heaps)

Keep the lower half in a max-heap and the upper half in a min-heap, balancing sizes after every insert. The median is the max of the lower heap (odd count) or the average of both roots (even count). Each insert is O(log n), so we never re-sort — a beautiful demonstration of why heaps beat arrays for streaming extremes.

## Common Interview Questions

- Kth largest element in an array (or stream) - heap of size K.
- Merge K sorted lists.
- Top K frequent elements - hash map + heap.
- Find median of a stream - two heaps: max-heap for the lower half, min-heap for the upper half.
- Task scheduler / reorder strings - heap + cooldown queue.
- Meeting rooms II - heap of end times.
- K closest points to origin - heap of size K.

## Common mistakes beginners make

- Using a max-heap where a min-heap belongs (top-K needs a min-heap).
- Forgetting Python's heapq is min-only: push negative values (or custom tuples) for a max-heap.
- Treating heapify as O(n log n) in complexity analysis.
- Mutating a heap after creation without re-heapifying, then wondering why order broke.
- Pushing huge tuples when a custom `__lt__` wrapper or negative key would do.

## Quick revision summary

- Heap = complete binary tree in an array; children at `2i+1`/`2i+2`, parent at `(i-1)//2`.
- Insert/extract O(log n), peek O(1), build O(n).
- Top-K: min-heap of size K, O(n log K).
- Two heaps = running median; heap = priority queue for Dijkstra ([graphs](graphs.md)).

## Tips and Edge Cases

- Python has no built-in max-heap: push negative values or wrap the key.
- For "K closest points to origin", heapify a list of K elements is O(K), cheaper than K pushes.
- State clearly why the heap gives the right complexity; interviewers probe the reasoning.
- If k >= len(array), return the sorted array - mention the edge case.
- For tie-breaking, push tuples `(value, id)` so comparisons never hit unorderable elements.

## Further Reading

- [Heap Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/heap-data-structure/) - Operations and applications.
- [Heap - Wikipedia](https://en.wikipedia.org/wiki/Heap_(data_structure)) - Formal properties.
- [Kth Largest Element in an Array - LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/) - Canonical heap problem.
- [Find Median from Data Stream - LeetCode](https://leetcode.com/problems/find-median-from-data-stream/) - Two-heap solution.

## Related Topics

- [sorting_searching.md](sorting_searching.md)
- [greedy.md](greedy.md)
- [graphs.md](graphs.md)
- [trees.md](trees.md)
- [hash_tables.md](hash_tables.md)
- [linked_lists.md](linked_lists.md)
- [stacks_queues.md](stacks_queues.md)

*Generated by job-prep-cli on 2026-08-05.*
