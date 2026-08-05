# Heaps and Priority Queues

Heaps power scheduling, top-K problems, Dijkstra and merge-k-lists questions that show up in 15-20 LPA interviews. The key insight interviewers check is that you know heap operations are O(log n) and that extraction gives the extreme in O(1).

## Core concepts

A binary heap is a complete binary tree stored in an array, satisfying the heap property: a max-heap has every parent >= its children, a min-heap has every parent <= its children.

- Array layout: for node at index `i`, children are `2*i+1` and `2*i+2`, parent is `(i-1)//2`.
- **Insert** (sift up): add at the end, bubble up - O(log n).
- **Extract max/min** (sift down): swap root with last, remove last, bubble down - O(log n).
- **Heapify**: build a heap from an array in O(n) by sifting down from the last internal node.
- **Heap sort**: build max-heap, repeatedly swap root with end - O(n log n), in-place, but not stable.

```python
import heapq

# Python's heapq is a MIN-heap.
heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)
smallest = heapq.heappop(heap)  # 2

# Top-K largest with a size-limited min-heap:
def top_k(nums, k):
    return heapq.nlargest(k, nums)
```

## The top-K pattern

To find the K largest elements: maintain a min-heap of size K; push each element and evict the smallest when the heap exceeds size K. O(n log K). For K closest to n, sorting is fine.

## K-way merge

Merge K sorted lists by pushing each list head into a min-heap; pop the smallest, push its successor. O(n log K). This is the classic "merge k sorted lists" question at Amazon and Google.

## Common interview questions

- Kth largest element in an array (or stream) - heap of size K.
- Merge K sorted lists.
- Top K frequent elements - hash map + heap.
- Find median of a stream - two heaps: max-heap for the lower half, min-heap for the upper half.
- Task scheduler / reorder strings - heap + cooldown queue.
- Meeting rooms II - heap of end times.

## Tips and edge cases

- Python has no built-in max-heap: push negative values or wrap the key.
- For "K closest points to origin", heapify a list of K elements is O(K), cheaper than K pushes.
- State clearly why the heap gives the right complexity; interviewers probe the reasoning.
- If k >= len(array), return the sorted array - mention the edge case.

## Further Reading

- [Heap Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/heap-data-structure/) - Operations and applications.
- [Heap - Wikipedia](https://en.wikipedia.org/wiki/Heap_(data_structure)) - Formal properties.
- [Kth Largest Element in an Array - LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/) - Canonical heap problem.
- [Find Median from Data Stream - LeetCode](https://leetcode.com/problems/find-median-from-data-stream/) - Two-heap solution.
