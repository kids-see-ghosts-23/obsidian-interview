# Arrays

## Table of Contents

- [What is an array, really?](#what-is-an-array-really)
- [Core operations and their costs](#core-operations-and-their-costs)
- [Subarray vs subsequence vs subset — the confusion killer](#subarray-vs-subsequence-vs-subset--the-confusion-killer)
- [Kadane's algorithm — maximum subarray sum, step by step](#kadanes-algorithm--maximum-subarray-sum-step-by-step)
- [Prefix sums — answer range-sum queries in O(1)](#prefix-sums--answer-range-sum-queries-in-o1)
- [Two-pointer technique — turning O(n^2) into O(n)](#two-pointer-technique--turning-on2-into-on)
- [Rotation and reversal tricks](#rotation-and-reversal-tricks)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Common Interview Questions](#common-interview-questions)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Arrays are the most asked topic in coding interviews at every 15-20 LPA bracket company in India. Almost every other data structure problem reduces to array manipulation, so a strong command of subarray, sliding window and two-pointer patterns is non-negotiable. If you master this one note, you unlock about 40% of all easy and medium problems on LeetCode.

## What is an array, really?

Think of an array as a row of lockers in a gym. Every locker has a number (its index) and holds exactly one item. The lockers are built side by side in one continuous wall, so if you know where the wall starts, you can walk straight to locker #5 without checking lockers 1 to 4 first.

Formally: an array stores a fixed-size, contiguous block of elements of the same type. Indexing is O(1) because the address of element `i` is simply `base_address + i * size_of_element`. That single formula is why arrays are fast at random access — it is pure arithmetic, no searching.

Key facts to state in interviews:

- Contiguous memory layout enables cache-friendly access: when the CPU loads one element, it pulls a whole cache line that likely contains the neighbouring elements too. This is why arrays beat linked lists in practice despite similar big-O for some operations.
- Dynamic arrays (Python list, Java ArrayList, C++ vector) amortize growth by doubling capacity, keeping append O(1) amortized. If you append n elements one by one, the total cost is still O(n) because copying happens only O(log n) times.
- Static arrays are sized at creation; dynamic arrays resize automatically.

## Core operations and their costs

| Operation | Cost | Why |
| --- | --- | --- |
| Access `arr[i]` | O(1) | Direct arithmetic with the base-address formula |
| Append (dynamic array) | O(1) amortized | Usually just writes; occasionally copies on resize |
| Insert at start/middle | O(n) | Every following element must shift right |
| Delete from start/middle | O(n) | Every following element must shift left |
| Search (unsorted) | O(n) | Must scan; no ordering to exploit |
| Search (sorted) | O(log n) | Use [binary search](binary_search.md) |

## Subarray vs subsequence vs subset — the confusion killer

- **Subarray**: contiguous slice, e.g. in `[1,2,3,4]`, `[2,3]` is a subarray but `[2,4]` is not.
- **Subsequence**: keep the order but you may skip elements, so `[2,4]` is a subsequence. A subsequence is a subarray with elements deleted in between.
- **Subset**: order does not matter at all, so `[4,2]` and `[2,4]` are the same subset.

Interviews love this distinction. If a problem says "subarray", it means contiguous — the sliding window family applies. If it says "subsequence", it usually means [dynamic programming](dynamic_programming.md) (think LIS, LCS). Say the distinction out loud before coding; it signals maturity.

## Kadane's algorithm — maximum subarray sum, step by step

Problem: find the maximum sum of any contiguous subarray in an array that may contain negatives.

Brute force checks every start and end: O(n^2). Kadane makes it O(n) with O(1) space using one insight: *a subarray that starts fresh at the current element is only worth keeping if it beats continuing the previous one.*

Dry run on `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`:

| i | element | current = max(x, current + x) | best |
| --- | --- | --- | --- |
| 0 | -2 | max(-2, -2) = -2 | -2 |
| 1 | 1 | max(1, -1) = 1 | 1 |
| 2 | -3 | max(-3, -2) = -2 | 1 |
| 3 | 4 | max(4, 2) = 4 | 4 |
| 4 | -1 | max(-1, 3) = 3 | 4 |
| 5 | 2 | max(2, 5) = 5 | 5 |
| 6 | 1 | max(1, 6) = 6 | 6 |
| 7 | -5 | max(-5, 1) = 1 | 6 |
| 8 | 4 | max(4, 5) = 5 | 6 |

Answer: 6 (the subarray `[4, -1, 2, 1]`).

```python
def max_subarray_sum(nums):
    # current = best subarray sum ENDING at the position we are at
    # best    = best subarray sum seen anywhere so far
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)   # start fresh OR keep growing
        best = max(best, current)
    return best
```

Interview tip: Amazon and Flipkart ask Kadane constantly, often with a twist like "also print the subarray" or "array of all negatives" (edge case: the answer is the least negative element, which the `max(x, ...)` handles automatically).

## Prefix sums — answer range-sum queries in O(1)

Precompute `prefix[i] = sum of arr[0..i-1]` (prefix[0] = 0). Then `sum(i..j) = prefix[j+1] - prefix[i]`.

Dry run on `[3, 1, 4, 1, 5]`:

```
prefix = [0, 3, 4, 8, 9, 14]
```

Sum of `arr[1..3]` = 1+4+1 = 6. Check: `prefix[4] - prefix[1]` = 9 - 3 = 6. Correct.

Prefix sums turn "how many subarrays sum to k" into a hash-map problem: track `prefix_sum - k` seen so far in a [hash table](hash_tables.md). That is a frequent Amazon/Flipkart question.

## Two-pointer technique — turning O(n^2) into O(n)

Two pointers sweep the array from both ends (or both from the start) to eliminate the inner loop. The classic is two-sum on a sorted array:

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1        # sum too small: only moving left up can fix it
        else:
            right -= 1       # sum too big: only moving right down can fix it
    return [-1, -1]
```

Why is it correct to move only one pointer? Because the array is sorted: if the sum is too small, every element to the right of `left` combined with `right` is even larger, so `right` is useless with `left` — we must advance `left`. The reverse holds for too big. The full two-pointer family (including the more general [sliding window](sliding_window_two_pointers.md) pattern) powers problems like container with most water, trapping rain water, moving zeros, and removing duplicates in place.

## Rotation and reversal tricks

- Rotate array right by k: reverse the whole array, then reverse the first k, then reverse the rest. O(n) time, O(1) space.
- Reversal is the building block for rotation, palindrome checks, and even linked-list reversal analogies in [linked lists](linked_lists.md).
- When k can be bigger than n, always `k %= len(nums)` first — a classic edge case trap.

```python
def rotate(nums, k):
    k %= len(nums)
    nums.reverse()          # or write your own reverse(start, end)
    nums[:k] = reversed(nums[:k])
    nums[k:] = reversed(nums[k:])
```

## Common mistakes beginners make

- Forgetting to handle empty arrays, single-element arrays, and all-negative arrays.
- Off-by-one errors in prefix sums: remember `prefix[i]` covers elements before index i.
- Mutating the array while iterating over it (shifting indices under you).
- Using a fixed-size window where a variable-size one is needed — see [sliding window two pointers](sliding_window_two_pointers.md).
- Ignoring integer overflow when computing products or large sums (use 64-bit where relevant).

## Quick revision summary

- Access O(1), insert/delete middle O(n), sorted search O(log n).
- "Subarray" = contiguous (sliding window, Kadane, prefix sums); "subsequence" = skippable (DP).
- Brute force O(n^2) usually means the answer is two pointers, sliding window, prefix sums, or sorting.

## Common Interview Questions

- Maximum subarray sum (Kadane) - asked constantly at Amazon and Flipkart.
- Two Sum (sorted and unsorted, with a hash map for O(n)).
- Merge overlapping intervals - sort by start time, then merge.
- Find the missing number in 1..n - use XOR or the sum formula (see [bit manipulation](bit_manipulation.md)).
- Product of array except self - two passes with running prefix and suffix products.
- Dutch National Flag (sort 0s, 1s, 2s) - three pointers.
- First missing positive - index placement trick.
- Subarray sum equals k - prefix sums plus a hash map.
- Container with most water - two pointers from both ends.

## Tips and Edge Cases

- Always ask about negative numbers, empty arrays, single element, and duplicates before coding.
- For in-place problems, sketch the invariant before coding; verbalize it as you code.
- For fixed-range keys (letters, small ints), a plain array (`[0]*26`) beats a hash map — a nice performance point.
- Sorting + two pointers is the single most common trick for turning O(n^2) into O(n log n) or O(n) solutions.

## Further Reading

- [Array Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/array-data-structure/) - Complete reference with problems and complexity analysis.
- [Array - Wikipedia](https://en.wikipedia.org/wiki/Array_(data_structure)) - Formal definition and memory model.
- [Maximum Subarray - LeetCode](https://leetcode.com/problems/maximum-subarray/) - The canonical Kadane's algorithm problem.
- [Two Sum - LeetCode](https://leetcode.com/problems/two-sum/) - The most popular interview question of all time.
- [Prefix Sum - USACO Guide](https://usaco.guide/silver/prefix-sums) - Excellent intro with visual explanations.

## Related Topics

- [binary_search.md](binary_search.md)
- [sorting_searching.md](sorting_searching.md)
- [sliding_window_two_pointers.md](sliding_window_two_pointers.md)
- [hash_tables.md](hash_tables.md)
- [graphs.md](graphs.md)
- [linked_lists.md](linked_lists.md)
- [strings.md](strings.md)

*Generated by job-prep-cli on 2026-08-05.*
