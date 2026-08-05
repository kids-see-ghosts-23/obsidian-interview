# Sliding Window and Two Pointers

## Table of Contents

- [Core concepts](#core-concepts)
- [Two-pointer variants](#two-pointer-variants)
- [The generic sliding window recipe](#the-generic-sliding-window-recipe)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Sliding window and two-pointer problems turn O(n^2) substring/subarray searches into O(n), and they are asked at Amazon, Google, Flipkart and Zomato for 15-20 LPA roles more than almost any other pattern. Think of a projector's light beam: you slide a fixed-width frame across a wall, and instead of re-checking every inch, you only account for what enters and what leaves the frame.

## Core concepts

The sliding window pattern applies when the problem asks about a contiguous subarray/substring that must satisfy some condition, and the window can grow and shrink monotonically. Remember: **contiguous** is the keyword — if the problem allows non-contiguous selections, sliding window does not apply (that is usually a [dynamic programming](dynamic_programming.md) problem instead).

- **Fixed-size window**: advance both ends together, update the answer each step. Classic: maximum sum of any subarray of size K.
- **Variable-size window**: grow the right end; shrink the left end while the condition is violated; update the answer when the condition holds. Classic: longest substring without repeating characters.

The insight: each element enters and leaves the window at most once, so the total work is O(n) even though we "visit" every element twice. This is the same idea that makes [two-pointer techniques on arrays](arrays.md) fast — each pointer only moves forward.

```python
def longest_unique_substring(s):
    seen = set()
    left = best = 0
    for right, ch in enumerate(s):
        while ch in seen:            # condition violated: shrink from the left
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best
```

Dry run on `"abcabcbb"`: the window grows [a], [a,b], [a,b,c]; at the second `a` the condition breaks and `left` advances until the window is unique again — [b,c,a]. The best stays 3. Full trace lives in the [strings](strings.md) note, since this is the single most-asked string question.

## Two-pointer variants

- **Opposite ends**: sorted two-sum, container with most water, trapping rain water, checking palindromes. Move one end at a time based on which side can possibly improve the answer.
- **Same direction (runner)**: removing duplicates, finding the nth node from the end of a [linked list](linked_lists.md), sliding window itself.
- **Partitioning**: Dutch national flag (3 pointers), moving zeros.

The opposite-ends idea deserves emphasis: it works because the array is **sorted** (or has a monotonic structure). If the array were unsorted, the two-pointer argument collapses — a common place candidates get stuck.

## The generic sliding window recipe

1. Expand `right` and add the element to the window state.
2. While the window violates the condition, shrink `left` and remove from state.
3. Update the answer when the window is valid.

Window state is often a count/hash map (frequencies) or a sum. The hardest part is defining the validity condition, not the code. For "longest" problems you shrink when invalid; for "minimum window" problems you shrink while valid and record the candidate each time.

## Common Interview Questions

- Longest substring without repeating characters.
- Longest substring with at most K distinct characters.
- Minimum window substring - two hash maps, asked at Amazon.
- Maximum sum of any subarray of size K (fixed window).
- Fruit into baskets (two types of fruit) - variable window with two counts.
- Container with most water - two pointers from both ends.
- Subarray product less than K.
- Permutation in string - fixed window with a frequency count, combines [strings](strings.md) and [hash tables](hash_tables.md).

## Common mistakes beginners make

- Using a sliding window on non-contiguous problems (reach for DP).
- Forgetting to update the answer in the right branch (valid vs invalid).
- Off-by-one on window length: `right - left + 1`.
- Keeping stale state when the window shrinks (removing the wrong character from the count).
- Expanding and shrinking in the wrong order, so the window never becomes valid.

## Quick revision summary

- Contiguous + monotonic growth/shrink -> sliding window, O(n).
- Each element enters/leaves once; maintain window state (sum, counts).
- Two pointers from both ends need a sorted/monotonic array.
- "Longest": shrink when invalid; "minimum": shrink while valid.

## Tips and Edge Cases

- Confirm the window is contiguous; if the problem allows non-contiguous selections, sliding window does not apply.
- Draw the window on an example and annotate when `left` moves.
- For "minimum window" problems, the answer is tracked when valid; for "longest" problems, track when valid and shrink when invalid.
- Empty strings, single characters, and all-identical strings are the standard edge cases.
- When in doubt, state the invariant ("the window always satisfies X") before coding — it guides the loop.

## Further Reading

- [Window Sliding Technique - GeeksforGeeks](https://www.geeksforgeeks.org/window-sliding-technique/) - Fixed and variable window.
- [Sliding Window - LeetCode problems](https://leetcode.com/tag/sliding-window/) - Practice set.
- [Longest Substring Without Repeating Characters - LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) - Variable window classic.
- [Container With Most Water - LeetCode](https://leetcode.com/problems/container-with-most-water/) - Two pointers from both ends.

## Related Topics

- [arrays.md](arrays.md)
- [strings.md](strings.md)
- [hash_tables.md](hash_tables.md)
- [binary_search.md](binary_search.md)
- [math_number_theory.md](math_number_theory.md)
- [stack_based_problems.md](stack_based_problems.md)
- [stacks_queues.md](stacks_queues.md)

*Generated by job-prep-cli on 2026-08-05.*
