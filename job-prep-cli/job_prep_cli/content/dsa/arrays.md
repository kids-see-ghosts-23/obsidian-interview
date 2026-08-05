# Arrays

Arrays are the most asked topic in coding interviews at every 15-20 LPA bracket company in India. Almost every other data structure problem reduces to array manipulation, so a strong command of subarray, sliding window and two-pointer patterns is non-negotiable.

## Core concepts

An array stores a fixed-size, contiguous block of elements of the same type. Indexing is O(1) because the address of element `i` is `base_address + i * size_of_element`. Insertion and deletion in the middle are O(n) because elements must shift.

Key facts to state in interviews:

- Contiguous memory layout enables cache-friendly access.
- Dynamic arrays (Python list, Java ArrayList, C++ vector) amortize growth by doubling capacity, keeping append O(1) amortized.
- Static arrays are sized at creation; dynamic arrays resize automatically.

## Subarray and subarray-sum patterns

A subarray is contiguous; a subsequence is not. Many hard problems reduce to subarrays:

- **Kadane's algorithm**: maximum sum subarray, O(n) with O(1) space. Keep a running sum; reset to 0 (or current element) when it goes negative.
- **Prefix sums**: precompute `prefix[i] = sum of arr[0..i-1]` to answer range-sum queries in O(1): `sum(i..j) = prefix[j+1] - prefix[i]`.
- **Sliding window** for fixed-size or condition-based windows, often with a hash map to track counts.

```python
def max_subarray_sum(nums):
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best
```

## Two-pointer technique

Two pointers sweep the array from both ends (or both at the start) to turn an O(n^2) search into O(n):

- Sorted two-sum, container with most water, trapping rain water.
- Moving zeros to the end, removing duplicates in-place.

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]
```

## Rotation and reversal tricks

- Rotate array by k: reverse whole array, then reverse first k, then reverse the rest.
- In-place reversal is the building block for rotate, palindrome checks, and linked-list reversal analogies.

## Common interview questions

- Maximum subarray sum (Kadane) - asked constantly at Amazon and Flipkart.
- Two Sum (sorted and unsorted, with a hash map for O(n)).
- Merge overlapping intervals - sort by start time, then merge.
- Find the missing number in 1..n - use XOR or sum formula.
- Product of array except self - two passes with running prefix and suffix products.
- Dutch National Flag (sort 0s, 1s, 2s) - three pointers.
- First missing positive - index placement trick.

## Tips and edge cases

- Always ask about negative numbers, empty arrays, single element, and duplicates.
- Watch for integer overflow when computing sums of products (use 64-bit where relevant).
- For in-place problems, sketch the invariant before coding.
- If the brute force is O(n^2), the intended solution is usually two pointers, sliding window, prefix sums, or sorting.

## Further Reading

- [Array Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/array-data-structure/) - Complete reference with problems and complexity analysis.
- [Array - Wikipedia](https://en.wikipedia.org/wiki/Array_(data_structure)) - Formal definition and memory model.
- [Maximum Subarray - LeetCode](https://leetcode.com/problems/maximum-subarray/) - The canonical Kadane's algorithm problem.
- [Two Sum - LeetCode](https://leetcode.com/problems/two-sum/) - The most popular interview question of all time.
