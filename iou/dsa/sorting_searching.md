# Sorting and Searching

## Table of Contents

- [The comparison table to know cold](#the-comparison-table-to-know-cold)
- [How merge sort works (walkthrough)](#how-merge-sort-works-walkthrough)
- [Searching](#searching)
- [When to use which](#when-to-use-which)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Sorting underlies hundreds of interview problems, and interviewers at 15-20 LPA companies expect you to compare algorithms fluently: complexity, stability, in-place behavior and when each is the right tool. Think of sorting as tidying a deck of cards: different methods, same result — but the time, memory, and whether equal cards keep their order (stability) differ.

## The comparison table to know cold

| Algorithm     | Best     | Average  | Worst    | Space  | Stable | Notes                     |
| ------------- | -------- | -------- | -------- | ------ | ------ | ------------------------- |
| Bubble        | O(n)     | O(n^2)   | O(n^2)   | O(1)   | Yes    | fine for near-sorted      |
| Insertion     | O(n)     | O(n^2)   | O(n^2)   | O(1)   | Yes    | great for small/near-sorted |
| Selection     | O(n^2)   | O(n^2)   | O(n^2)   | O(1)   | No     | minimal swaps             |
| Merge         | O(n log n)| O(n log n)| O(n log n)| O(n) | Yes    | stable, good for linked lists |
| Quick         | O(n log n)| O(n log n)| O(n^2)   | O(log n)| No   | fastest in practice; bad pivot causes worst case |
| Heap          | O(n log n)| O(n log n)| O(n log n)| O(1) | No     | in-place, not stable      |
| Counting      | O(n + k) | O(n + k) | O(n + k) | O(k)  | Yes    | small integer range       |
| Radix         | O(d(n+k))| O(d(n+k))| O(d(n+k))| O(n+k)| Yes    | d digits, k base          |

Key interview points:

- **Stability** = equal elements keep their relative order. Merge and insertion are stable; quick and heap are not.
- **Quick sort** worst case O(n^2) with a bad pivot (sorted input + first-element pivot); randomized pivot avoids this.
- **Python's sort** is Timsort - a hybrid of merge and insertion, O(n) on nearly-sorted data, stable, in-place.

## How merge sort works (walkthrough)

Merge sort is divide-and-conquer: split the array in half recursively until single elements, then merge sorted halves. It is the natural sort for [linked lists](linked_lists.md) because merging only needs sequential access.

Dry run on `[38, 27, 43, 3]`:

1. Split: `[38, 27]` and `[43, 3]`.
2. Split again: `[38], [27], [43], [3]`.
3. Merge [38] and [27] -> [27, 38]. Merge [43] and [3] -> [3, 43].
4. Merge [27, 38] and [3, 43]: compare 27 vs 3 -> take 3; 27 vs 43 -> take 27; 38 vs 43 -> take 38; take 43. Result: [3, 27, 38, 43].

The recursion structure is a perfect example of the [recursion and backtracking](recursion_backtracking.md) mindset: solve halves, then combine.

## Searching

- **Linear search**: O(n), works on unsorted data.
- **Binary search**: O(log n), requires sorted data — see [binary search](binary_search.md) for the full pattern set.
- **Interpolation search**: O(log log n) average on uniformly distributed data.
- Practical searching in interviews is usually hash-map based (see [hash tables](hash_tables.md)).

## When to use which

- Nearly-sorted or small arrays: insertion sort.
- Need stability: merge sort.
- In-place with limited memory: heap sort.
- Generic fast sort: quick sort or the language's built-in (Timsort in Python).
- Integer keys in a small range: counting sort - O(n).
- Sorting linked lists: merge sort (no random access needed).
- Finding the Kth largest without full sorting: quickselect (average O(n)).

## Common Interview Questions

- Sort colors (Dutch national flag) - counting or 3-way partition.
- Merge intervals - sort by start.
- Kth largest element - quickselect (average O(n)).
- Find all duplicates / missing numbers - sorting or index tricks.
- Sort an array with 0s and 1s / 0s, 1s and 2s.
- Overlapping intervals and meeting rooms - sort-based sweeps (the same sweep pattern powers [greedy](greedy.md) interval scheduling).
- Largest number formed by an array - custom comparator on string concatenation.

## Common mistakes beginners make

- Calling "binary search" on unsorted data.
- Forgetting stability when the interviewer asks "which sort keeps equal elements in order?".
- Choosing counting sort without checking the value range (memory blows up for sparse large values).
- Implementing quick sort with the first element as pivot on sorted input -> O(n^2) worst case.
- Not realizing Python's `.sort()` is Timsort and O(n) on nearly-sorted input.

## Quick revision summary

- O(n log n) is the general sorting bound; counting/radix beat it for integer ranges.
- Stable: merge, insertion, counting. In-place: quick, heap, insertion.
- Python sorts with Timsort (stable, hybrid, O(n) on near-sorted).
- Sorting first is often the entire solution: sort + one pass or sort + two pointers.

## Tips and Edge Cases

- Always state stability and in-place properties when the interviewer asks "which sort?".
- Quickselect is the go-to for order-statistics problems without full sorting.
- Watch for counting sort requiring the value range to be practical (memory).
- Say "sort first, then..." - it is a legitimate and often optimal strategy in interviews.
- For custom sorting (by frequency, by last char), know the comparator/key API of your language.

## Further Reading

- [Sorting Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Sorting_algorithm) - Full comparison of algorithms.
- [Sorting Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/sorting-algorithms/) - Code and analysis.
- [Timsort - Wikipedia](https://en.wikipedia.org/wiki/Timsort) - The hybrid sort behind Python and Java.
- [Kth Largest Element in an Array - LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/) - Quickselect practice.

## Related Topics

- [arrays.md](arrays.md)
- [binary_search.md](binary_search.md)
- [heaps.md](heaps.md)
- [greedy.md](greedy.md)

*Generated by job-prep-cli on 2026-08-05.*
