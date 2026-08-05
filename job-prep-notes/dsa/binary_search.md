# Binary Search

## Table of Contents

- [Core concepts — the monotonic predicate](#core-concepts--the-monotonic-predicate)
- [Variants](#variants)
- [Binary search on answer (walkthrough)](#binary-search-on-answer-walkthrough)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Binary search turns O(n) searches into O(log n) and is one of the highest-yield topics for 15-20 LPA interviews. Beyond the textbook version, interviewers test variants: rotated arrays, first/last occurrence, and "binary search on the answer". The mental model is a guessing game: "I'm thinking of a number between 1 and 100" — each guess eliminates half the remaining possibilities.

## Core concepts — the monotonic predicate

Binary search requires a **monotonic predicate**: as the search space grows, the answer switches from true to false (or vice versa) exactly once. In a sorted array, "is `nums[mid]` >= target?" is true from some index onward. Because the predicate is monotonic, we can bisect the space instead of scanning it.

The invariant to maintain: `low` is a valid candidate boundary, `high` is not (or vice versa), and the loop shrinks the range until they meet.

```python
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

Dry run searching for 7 in `[1, 3, 5, 7, 9, 11]`:

| low | high | mid | nums[mid] | action |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 5 | 5 < 7, go right: low = 3 |
| 3 | 5 | 4 | 9 | 9 > 7, go left: high = 3 |
| 3 | 3 | 3 | 7 | found, return 3 |

Three steps for six elements — that is log2(6) ~ 2.6.

## Variants

- **First occurrence**: when `nums[mid] == target`, keep going left (`high = mid - 1`) and remember the answer.
- **Last occurrence**: keep going right (`low = mid + 1`).
- **Rotated sorted array**: one half is always sorted; decide which half the target lies in by comparing endpoints. "Find minimum in rotated array" uses the same idea — see [arrays](arrays.md).
- **Peak element**: compare `nums[mid]` with `nums[mid+1]` to decide which side is ascending.
- **Binary search on answer**: for problems like "allocate minimum pages" or "koko eating bananas", binary search over the answer space with a feasibility check.

```python
def first_occurrence(nums, target):
    low, high = 0, len(nums) - 1
    answer = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            answer = mid          # candidate, but maybe an earlier one exists
            high = mid - 1        # keep looking left
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return answer
```

Dry run: first occurrence of 2 in `[1, 2, 2, 2, 3]`. mid=2 hits a 2 -> answer=2, high=1. mid=0 -> 1 < 2 -> low=1. mid=1 -> 2 -> answer=1, high=0. Loop ends, return 1. Correct — and note we kept searching left even after finding a match.

## Binary search on answer (walkthrough)

When a problem asks for a **minimized maximum** or **maximized minimum** (split array largest sum, capacity to ship packages, magnetic force between balls), binary search the answer and write an O(n) feasibility check.

Koko eating bananas: find the minimum eating speed K so that all piles are eaten within H hours. If K works, any larger K works too — the predicate `feasible(K)` is monotonic, so we binary search K from 1 to max(pile).

```python
def min_eating_speed(piles, h):
    def feasible(k):
        return sum((p + k - 1) // k for p in piles) <= h   # ceil(p / k)

    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if feasible(mid):
            high = mid          # try slower
        else:
            low = mid + 1       # need faster
    return low
```

The tell-tale phrase in the problem statement: "minimum X such that Y is possible". That is binary-search-on-answer, and it is a favourite at Flipkart and Amazon.

## Common Interview Questions

- Search in rotated sorted array - asked at Amazon and Flipkart.
- Find first and last position of a target.
- Find peak element.
- Koko eating bananas / minimum capacity to ship packages - binary search on answer.
- Median of two sorted arrays - the hardest classic; binary search on the smaller array.
- Sqrt(x) - binary search the answer.
- Search a 2D matrix - treat it as one sorted array (row-major index math).

## Common mistakes beginners make

- Infinite loops from off-by-one `low = mid` instead of `low = mid + 1`.
- Forgetting to adjust both ends, so the loop never terminates.
- Using binary search on unsorted data (no monotonic predicate).
- Integer overflow on `(low + high)` in Java/C++ — use `low + (high - low) // 2`.
- Not handling empty and single-element arrays.

## Quick revision summary

- Requires a monotonic predicate; each step halves the space -> O(log n).
- `low <= high` for exact search; `low < high` for answer-style search.
- "Minimum X such that Y is possible" -> binary search on answer + feasibility check.
- Rotated arrays: one half is always sorted — exploit it.

## Tips and Edge Cases

- Mid computation: prefer `low + (high - low) // 2` to avoid overflow (relevant in Java/C++).
- Decide between `low <= high` and `low < high` based on whether the answer may be at `low` itself.
- State the monotonic property before coding; interviewers love hearing "the predicate is monotonic so we can binary search".
- Handle empty arrays and single-element arrays explicitly.
- Binary search also underpins how databases locate rows — see [DBMS internals](../core_cs/dbms_internals.md) for B+ tree search.

## Further Reading

- [Binary Search - GeeksforGeeks](https://www.geeksforgeeks.org/binary-search/) - Standard implementation and variants.
- [Binary Search Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Binary_search_algorithm) - Complexity analysis.
- [Search in Rotated Sorted Array - LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array/) - The classic variant.
- [Binary Search - LeetCode problems](https://leetcode.com/tag/binary-search/) - Practice set.

## Related Topics

- [sorting_searching.md](sorting_searching.md)
- [arrays.md](arrays.md)
- [trees.md](trees.md)
- [math_number_theory.md](math_number_theory.md)

*Generated by job-prep-cli on 2026-08-05.*
