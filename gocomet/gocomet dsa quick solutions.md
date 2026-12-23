# GoComet DSA - Quick Solutions (Python)

> Quick revision sheet for the 12 GoComet practice questions (matches the GoComet bookmark folder). All solutions in **Python 3**, LeetCode-ready (LeetCode pre-imports `List`; add `from typing import List` if running locally).
> For each: pattern + shortest clean code + complexity + the line to say in the interview.

---

## 1. Move Zeroes (LeetCode 283)
https://leetcode.com/problems/move-zeroes/

**Pattern:** Two pointers (write pointer)

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[j], nums[i] = nums[i], nums[j]
                j += 1
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** `j` marks the next position for a non-zero; every non-zero is swapped forward, so zeros end up at the back in original relative order.
- **Edge cases:** all zeros, no zeros, single element.

---

## 2. Climbing Stairs (LeetCode 70)
https://leetcode.com/problems/climbing-stairs/

**Pattern:** DP / Fibonacci rolling variables

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev1, prev2 = 2, 1
        for i in range(3, n + 1):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** Base cases `n=1 -> 1`, `n=2 -> 2`; from 3 onward `ways(i) = ways(i-1) + ways(i-2)` with rolling variables (`prev1` = current, `prev2` = previous).
- **Edge cases:** `n = 1` -> 1, `n = 2` -> 2. (Recursion is O(2^n) - mention memoization/DP.)
- **Quick check:** n=3 -> loop once: `prev2, prev1 = 2, 3` -> returns 3.

---

## 3. Two Sum (LeetCode 1)
https://leetcode.com/problems/two-sum/

**Pattern:** Hash map (complement lookup)

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        h = {}
        for i in range(len(nums)):
            h[nums[i]] = i
        for i in range(len(nums)):
            y = target - nums[i]
            if y in h and h[y] != i:
                return [i, h[y]]
```

- **Time:** O(n) | **Space:** O(n)
- **Idea:** Two-pass hash map: first store `value -> index`, then for each `nums[i]` check if `target - nums[i]` exists at a different index (`h[y] != i` avoids using the same element twice).
- **Edge cases:** duplicate values (map keeps latest index, e.g. `[3,3], target=6` -> `[0,1]`), negative numbers. Brute force O(n^2) -> hash map O(n).
- **Follow-up:** can also be done in one pass (check complement before inserting current value), returning `[h[y], i]`.

---

## 4. Word Search (LeetCode 79)
https://leetcode.com/problems/word-search/

**Pattern:** Grid DFS + backtracking

```python
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, k):
            if k == len(word):
                return True
            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                board[r][c] != word[k]
            ):
                return False
            ch = board[r][c]
            board[r][c] = "#"
            found = (
                dfs(r + 1, c, k + 1) or
                dfs(r - 1, c, k + 1) or
                dfs(r, c + 1, k + 1) or
                dfs(r, c - 1, k + 1)
            )
            board[r][c] = ch
            return found

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True
        return False
```

- **Time:** O(R * C * 4^L) worst case (L = word length) | **Space:** O(L) recursion
- **Idea:** Try cells matching `word[0]` as start; DFS in 4 directions matching `word[k]`; temporarily mark `#` so a path doesn't reuse a cell, restore on backtrack.
- **Edge cases:** word longer than cells, single cell, first-char mismatch (skipped by the `board[r][c] == word[0]` pre-check).

---

## 5. Search a 2D Matrix (LeetCode 74)
https://leetcode.com/problems/search-a-2d-matrix/

**Pattern:** Staircase search from top-right (2 pointers)

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row, col = 0, len(matrix[0]) - 1
        while row < len(matrix) and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1
            else:
                row += 1
        return False
```

- **Time:** O(m + n) | **Space:** O(1)
- **Idea:** Start at top-right (`row = 0`, `col = cols - 1`). If current `== target` -> found; if `> target` move left (`col -= 1`); if `< target` move down (`row += 1`). Works because rows are left-to-right sorted and columns top-to-bottom sorted.
- **Edge cases:** 1 row, 1 column, target smaller/larger than all.
- **Watch the 3 common bugs:** start `row = 0` (not 1), first `if` must check `== target` (not `>`), and the second branch must not duplicate the first. E.g. pasted attempt had `if > target: return True` and duplicate `elif > target`.
- **Alternative (LeetCode 74 row-major sorted):** flatten + binary search -> O(log(m*n)) time, O(1) space.
- **Note:** If rows & columns are sorted but next row doesn't start after previous row ends -> still staircase works; binary search flatten only works if entire matrix is row-major sorted.

---

## 6. Two Sum II - Input Array Is Sorted (LeetCode 167)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

**Pattern:** Two pointers

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            total = numbers[l] + numbers[r]
            if total == target:
                return [l + 1, r + 1]
            elif total < target:
                l += 1
            else:
                r -= 1
        return []
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** Sorted array -> if `total == target` return 1-indexed `[l+1, r+1]`; if `total < target` move `l` right; else move `r` left.
- **Edge cases:** negatives, answer at ends, exactly one solution guaranteed.

---

## 7. 0/1 Knapsack (GeeksforGeeks)
https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1

**Pattern:** 0/1 DP (1D space-optimized)

```python
class Solution:
    # GFG signature: knapSack(self, W, wt, val, n)
    def knapSack(self, W: int, wt: List[int], val: List[int], n: int) -> int:
        dp = [0] * (W + 1)
        for i in range(n):
            for w in range(W, wt[i] - 1, -1):  # reverse -> each item once
                dp[w] = max(dp[w], dp[w - wt[i]] + val[i])
        return dp[W]
```

- **Time:** O(n * W) | **Space:** O(W)
- **Idea:** `dp[w]` = max value with capacity `w`; reverse loop ensures item `i` is used at most once.
- **Edge cases:** `W = 0`, `wt[i] > W`, `n = 0`.
- **Interview line:** This is 0/1 (take or skip) -> reverse capacity loop; unbounded knapsack -> forward loop.

---

## 8. Jump Game (LeetCode 55)
https://leetcode.com/problems/jump-game/

**Pattern:** Greedy (max reachable index)

```python
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach = 0
        for i, jump in enumerate(nums):
            if i > reach:
                return False
            reach = max(reach, i + jump)
            if reach >= len(nums) - 1:
                return True
        return True
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** Track farthest index reachable so far; if you land on an index beyond `reach`, stuck.
- **Edge cases:** `[0]` -> True, `[0, 1]` -> False, all jumps 0 except last.
- **DP alternative:** backwards `good[i] = any(good[j] for j in range(i+1, i+nums[i]+1))` O(n^2).

---

## 9. Coin Change (LeetCode 322)
https://leetcode.com/problems/coin-change/

**Pattern:** Unbounded knapsack / bottom-up DP (min coins)

```python
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = amount + 1
        dp = [INF] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)
        return dp[amount] if dp[amount] != INF else -1
```

- **Time:** O(amount * len(coins)) | **Space:** O(amount)
- **Idea:** `dp[a]` = min coins for amount `a`; try every coin as last coin used (`dp[a - c] + 1`).
- **Edge cases:** `amount = 0` -> 0, impossible -> -1; use `INF = amount + 1` to avoid overflow.
- **Interview line:** Forward over amount -> coins can repeat (unbounded).

---

## 10. Longest Substring Without Repeating Characters (LeetCode 3)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

**Pattern:** Sliding window + last-seen index

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = best = 0
        for right, ch in enumerate(s):
            if ch in last and last[ch] >= left:
                left = last[ch] + 1  # shrink window past duplicate
            last[ch] = right
            best = max(best, right - left + 1)
        return best
```

- **Time:** O(n) | **Space:** O(min(n, alphabet))
- **Idea:** Window `[left, right]` has unique chars; on repeat jump `left` to after previous occurrence.
- **Edge cases:** empty string -> 0, all same char -> 1, all unique -> n.

---

## 11. Maximum Subarray (LeetCode 53)
https://leetcode.com/problems/maximum-subarray/

**Pattern:** Kadane's algorithm (DP)

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)  # extend previous or start fresh
            best = max(best, cur)
        return best
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** `cur` = max sum of subarray ending at current index; restart when previous sum drags it down.
- **Edge cases:** all negatives -> returns max single element (e.g. `[-2] -> -2`), single element, zeros.
- **Follow-up if asked:** divide & conquer O(n log n); return indices by tracking start/end.

---

## 12. Largest Rectangle in Histogram (LeetCode 84)
https://leetcode.com/problems/largest-rectangle-in-histogram/

**Pattern:** Monotonic increasing stack

```python
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # (start_index, height)
        best = 0
        for i, h in enumerate(heights + [0]):  # trailing 0 flushes stack
            start = i
            while stack and stack[-1][1] > h:
                idx, ht = stack.pop()
                best = max(best, ht * (i - idx))
                start = idx  # this bar can extend left to idx
            stack.append((start, h))
        return best
```

- **Time:** O(n) | **Space:** O(n)
- **Idea:** Keep stack of increasing heights with earliest start index; when a lower bar arrives, pop taller bars and compute `height * width` where width ends at `i`.
- **Edge cases:** all equal heights, strictly increasing/decreasing, single bar, zeros.
- **Brute force -> optimal to narrate:** Expand each bar left/right O(n^2) -> monotonic stack O(n) using "previous smaller" and "next smaller" logic.
- **Dry run:** `[2,1,5,6,2,3]` -> 10.

---

## Rapid-fire recap table

| # | Problem | Pattern | Time | Space |
|---|---|---|---|---|
| 1 | Move Zeroes | Two pointers | O(n) | O(1) |
| 2 | Climbing Stairs | DP / Fibonacci | O(n) | O(1) |
| 3 | Two Sum | Hash map | O(n) | O(n) |
| 4 | Word Search | Grid DFS + backtracking | O(R*C*4^L) | O(L) |
| 5 | Search 2D Matrix | Staircase (top-right) | O(m+n) | O(1) |
| 6 | Two Sum II (sorted) | Two pointers | O(n) | O(1) |
| 7 | 0/1 Knapsack | 1D DP reverse loop | O(nW) | O(W) |
| 8 | Jump Game | Greedy max reach | O(n) | O(1) |
| 9 | Coin Change | Unbounded DP | O(amount*coins) | O(amount) |
| 10 | Longest Substring w/o Repeat | Sliding window | O(n) | O(n) |
| 11 | Maximum Subarray | Kadane's | O(n) | O(1) |
| 12 | Largest Rectangle in Histogram | Monotonic stack | O(n) | O(n) |

**One-line interview habit for every problem:** state brute force -> optimize -> complexity -> edge cases -> dry run on 1 small example.
