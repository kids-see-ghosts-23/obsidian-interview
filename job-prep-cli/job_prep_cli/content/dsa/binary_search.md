# Binary Search

Binary search turns O(n) searches into O(log n) and is one of the highest-yield topics for 15-20 LPA interviews. Beyond the textbook version, interviewers test variants: rotated arrays, first/last occurrence, and "binary search on the answer".

## Core concepts

Binary search requires a monotonic predicate: as the search space grows, the answer switches from true to false (or vice versa) exactly once. The invariant to maintain: `low` is a valid candidate boundary, `high` is not (or vice versa), and the loop shrinks the range until they meet.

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

## Variants

- **First occurrence**: when `nums[mid] == target`, keep going left (`high = mid - 1`) and remember the answer.
- **Last occurrence**: keep going right.
- **Rotated sorted array**: one half is always sorted; decide which half the target lies in by comparing endpoints.
- **Peak element**: compare `nums[mid]` with `nums[mid+1]` to decide which side is ascending.
- **Binary search on answer**: for problems like "allocate minimum pages" or "koko eating bananas", binary search over the answer space with a feasibility check.

```python
def first_occurrence(nums, target):
    low, high = 0, len(nums) - 1
    answer = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            answer = mid
            high = mid - 1
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return answer
```

## Binary search on answer pattern

When a problem asks for a minimized maximum or maximized minimum (split array largest sum, capacity to ship packages, magnetic force between balls), binary search the answer and write an O(n) feasibility check.

## Common interview questions

- Search in rotated sorted array - asked at Amazon and Flipkart.
- Find first and last position of a target.
- Find peak element.
- Koko eating bananas / minimum capacity to ship packages - binary search on answer.
- Median of two sorted arrays - the hardest classic; binary search on the smaller array.
- Sqrt(x) - binary search the answer.

## Tips and edge cases

- Mid computation: prefer `low + (high - low) // 2` to avoid overflow (relevant in Java/C++).
- Decide between `low <= high` and `low < high` based on whether the answer may be at `low` itself.
- State the monotonic property before coding; interviewers love hearing "the predicate is monotonic so we can binary search".
- Handle empty arrays and single-element arrays explicitly.

## Further Reading

- [Binary Search - GeeksforGeeks](https://www.geeksforgeeks.org/binary-search/) - Standard implementation and variants.
- [Binary Search Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Binary_search_algorithm) - Complexity analysis.
- [Search in Rotated Sorted Array - LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array/) - The classic variant.
- [Binary Search - LeetCode problems](https://leetcode.com/tag/binary-search/) - Practice set.
