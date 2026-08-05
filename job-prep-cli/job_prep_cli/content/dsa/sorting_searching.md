# Sorting and Searching

Sorting underlies hundreds of interview problems, and interviewers at 15-20 LPA companies expect you to compare algorithms fluently: complexity, stability, in-place behavior and when each is the right tool.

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

## Searching

- **Linear search**: O(n), works on unsorted data.
- **Binary search**: O(log n), requires sorted data - see binary_search.md.
- **Interpolation search**: O(log log n) average on uniformly distributed data.
- Practical searching in interviews is usually hash-map based (see hash_tables.md).

## When to use which

- Nearly-sorted or small arrays: insertion sort.
- Need stability: merge sort.
- In-place with limited memory: heap sort.
- Generic fast sort: quick sort or the language's built-in (Timsort in Python).
- Integer keys in a small range: counting sort - O(n).
- Sorting linked lists: merge sort (no random access needed).

## Common interview questions

- Sort colors (Dutch national flag) - counting or 3-way partition.
- Merge intervals - sort by start.
- Kth largest element - quickselect (average O(n)).
- Find all duplicates / missing numbers - sorting or index tricks.
- Sort an array with 0s and 1s / 0s, 1s and 2s.
- Overlapping intervals and meeting rooms - sort-based sweeps.

## Tips and edge cases

- Always state stability and in-place properties when the interviewer asks "which sort?".
- Quickselect is the go-to for order-statistics problems without full sorting.
- Watch for counting sort requiring the value range to be practical (memory).
- Say "sort first, then..." - it is a legitimate and often optimal strategy in interviews.

## Further Reading

- [Sorting Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Sorting_algorithm) - Full comparison of algorithms.
- [Sorting Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/sorting-algorithms/) - Code and analysis.
- [Timsort - Wikipedia](https://en.wikipedia.org/wiki/Timsort) - The hybrid sort behind Python and Java.
- [Kth Largest Element in an Array - LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/) - Quickselect practice.
