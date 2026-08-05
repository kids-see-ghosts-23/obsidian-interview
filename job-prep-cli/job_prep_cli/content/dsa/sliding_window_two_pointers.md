# Sliding Window and Two Pointers

Sliding window and two-pointer problems turn O(n^2) substring/subarray searches into O(n), and they are asked at Amazon, Google, Flipkart and Zomato for 15-20 LPA roles more than almost any other pattern.

## Core concepts

The sliding window pattern applies when the problem asks about a contiguous subarray/substring that must satisfy some condition, and the window can grow and shrink monotonically.

- **Fixed-size window**: advance both ends together, update the answer each step.
- **Variable-size window**: grow the right end; shrink the left end while the condition is violated; update the answer when the condition holds.

The insight: each element enters and leaves the window at most once, so the total work is O(n).

```python
def longest_unique_substring(s):
    seen = set()
    left = best = 0
    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best
```

## Two-pointer variants

- **Opposite ends**: sorted two-sum, container with most water, trapping rain water, checking palindromes.
- **Same direction (runner)**: removing duplicates, finding the nth node from the end, sliding window itself.
- **Partitioning**: Dutch national flag (3 pointers), moving zeros.

## The generic sliding window recipe

1. Expand `right` and add the element to the window state.
2. While the window violates the condition, shrink `left` and remove from state.
3. Update the answer when the window is valid.

Window state is often a count/hash map (frequencies) or a sum. The hardest part is defining the validity condition, not the code.

## Common interview questions

- Longest substring without repeating characters.
- Longest substring with at most K distinct characters.
- Minimum window substring - two hash maps, asked at Amazon.
- Maximum sum of any subarray of size K (fixed window).
- Fruit into baskets (two types of fruit) - variable window with two counts.
- Container with most water - two pointers from both ends.
- Subarray product less than K.

## Tips and edge cases

- Confirm the window is contiguous; if the problem allows non-contiguous selections, sliding window does not apply.
- Draw the window on an example and annotate when `left` moves.
- For "minimum window" problems, the answer is tracked when valid; for "longest" problems, track when valid and shrink when invalid.
- Empty strings, single characters, and all-identical strings are the standard edge cases.

## Further Reading

- [Window Sliding Technique - GeeksforGeeks](https://www.geeksforgeeks.org/window-sliding-technique/) - Fixed and variable window.
- [Sliding Window - LeetCode problems](https://leetcode.com/tag/sliding-window/) - Practice set.
- [Longest Substring Without Repeating Characters - LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) - Variable window classic.
- [Container With Most Water - LeetCode](https://leetcode.com/problems/container-with-most-water/) - Two pointers from both ends.
