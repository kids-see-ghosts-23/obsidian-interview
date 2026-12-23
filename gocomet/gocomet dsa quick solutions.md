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

---

## 13. Subarray Questions (reported in DSA round — quick practice set)

> Reported: GoComet DSA round included **subarray questions** (exact list not published). Below are the standard subarray patterns/questions to cover — **existing Maximum Subarray (Kadane's) is §11 above**.

### 13.1 Subarray Sum Equals K (LeetCode 560)
https://leetcode.com/problems/subarray-sum-equals-k/

**Pattern:** Prefix sum + frequency hash map

```python
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        freq = {0: 1}      # prefix sum 0 seen once before start
        prefix = ans = 0
        for x in nums:
            prefix += x
            ans += freq.get(prefix - k, 0)
            freq[prefix] = freq.get(prefix, 0) + 1
        return ans
```

- **Time:** O(n) | **Space:** O(n)
- **Idea:** If `prefix[j] - prefix[i] == k`, subarray `i+1..j` sums to `k`; count how many earlier prefixes equal `prefix - k`.
- **Edge cases:** negative numbers, zeros, `k = 0`, `[0,0] k=0 -> 3`.

---

### 13.2 Continuous Subarray Sum (LeetCode 523)
https://leetcode.com/problems/continuous-subarray-sum/

**Pattern:** Prefix sum modulo K + earliest index hash map (subarray length >= 2)

```python
class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        first = {0: -1}
        prefix = 0
        for i, x in enumerate(nums):
            prefix = (prefix + x) % k
            if prefix in first:
                if i - first[prefix] >= 2:
                    return True
            else:
                first[prefix] = i
        return False
```

- **Time:** O(n) | **Space:** O(min(n, k))
- **Idea:** If two prefix sums leave the same remainder mod `k`, the segment between them is a multiple of `k`; keep earliest index to maximize length and require at least 2 elements.
- **Edge cases:** `k = 1`, `[0, 0] -> True`, `[1, 2] k=3 -> True`, `[1]` alone false (length 1). Handles `0` and negative sums with `% k`.
- **Note:** LC constraints `k > 0`; for general k use `abs(k)`.

---

### 13.3 Subarray Sums Divisible by K (LeetCode 974)
https://leetcode.com/problems/subarray-sums-divisible-by-k/

**Pattern:** Prefix sum modulo K + frequency map (count, negatives allowed)

```python
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq = {0: 1}
        prefix = ans = 0
        for x in nums:
            prefix = (prefix + x) % k
            ans += freq.get(prefix, 0)
            freq[prefix] = freq.get(prefix, 0) + 1
        return ans
```

- **Time:** O(n) | **Space:** O(min(n, k))
- **Idea:** Since `prefix` is normalized mod `k`, any earlier prefix with the same remainder gives a subarray sum divisible by `k`.
- **Edge cases:** `[4,5,0] k=5 -> 3`? `[4,5,0]`: prefixes 4,4,4 → subarrays [5]? wait sum 5, [5,0] 5, [4,5,0]=9 divisible by? 9 mod5=4 not. Let's not include questionable example; say test negatives like `[-1, 1] k=1` → 3 subarrays all divisible by 1. Keep general.
- **Note:** Python's `%` with positive `k` returns non-negative remainder, so negative sums work without adjustment.

---

### 13.4 Longest Subarray with Sum K (GeeksforGeeks)
https://www.geeksforgeeks.org/problems/longest-sub-array-with-sum-k0809/1

**Pattern:** Prefix sum + earliest index hash map (works for negatives too)

```python
class Solution:
    # GFG signature may be lenOfLongSubarr(self, arr, n, k) — adapt method name/args.
    def longestSubarray(self, arr: list[int], k: int) -> int:
        first = {0: -1}
        prefix = best = 0
        for i, x in enumerate(arr):
            prefix += x
            if prefix - k in first:
                best = max(best, i - first[prefix - k])
            if prefix not in first:
                first[prefix] = i
        return best
```

- **Time:** O(n) | **Space:** O(n)
- **Idea:** Store earliest index for each prefix sum; when `prefix - k` was seen at index `j`, subarray `j+1..i` has sum `k`; don't overwrite earliest index.
- **Edge cases:** negatives/zeros, `k = 0`, answer 0 if none.
- **Alternative:** if all numbers are positive, sliding window gives O(n) time O(1) space (shrink when sum > k).

---

### 13.5 Maximum Product Subarray (LeetCode 152)
https://leetcode.com/problems/maximum-product-subarray/

**Pattern:** Running min/max ending at current index (negative flips max/min)

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = cur_min = best = nums[0]
        for x in nums[1:]:
            if x < 0:
                cur_max, cur_min = cur_min, cur_max
            cur_max = max(x, cur_max * x)
            cur_min = min(x, cur_min * x)
            best = max(best, cur_max)
        return best
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** A negative number turns the smallest product into the largest; track both min and max product ending at current position.
- **Edge cases:** all negative `[-2, -3] -> 6`, zeros `[-2,0,-1] -> 0`, single element.

---

### 13.6 Minimum Size Subarray Sum (LeetCode 209)
https://leetcode.com/problems/minimum-size-subarray-sum/

**Pattern:** Variable sliding window (only for positive numbers)

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = total = 0
        best = len(nums) + 1
        for right, x in enumerate(nums):
            total += x
            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]
                left += 1
        return 0 if best == len(nums) + 1 else best
```

- **Time:** O(n) | **Space:** O(1)
- **Idea:** Expand `right`, then shrink `left` while sum >= target, recording shortest window.
- **Edge cases:** no valid subarray -> 0, single element meets target, all positive constraint.
- **Note:** If negatives allowed, sliding window breaks -> use prefix sums + binary search/monotonic deque.

---

### 13.7 Contiguous Array / Longest Subarray with Equal 0s and 1s (LeetCode 525)
https://leetcode.com/problems/contiguous-array/

**Pattern:** Prefix balance (+1 for 1, -1 for 0) + earliest index map

```python
class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first = {0: -1}
        balance = best = 0
        for i, x in enumerate(nums):
            balance += 1 if x == 1 else -1
            if balance in first:
                best = max(best, i - first[balance])
            else:
                first[balance] = i
        return best
```

- **Time:** O(n) | **Space:** O(n)
- **Idea:** Equal 0s and 1s ⇔ prefix balance repeats; earliest index of each balance gives longest span.
- **Edge cases:** all 0s/all 1s -> 0; empty / single element -> 0.

---

### 13.8 Subarray pattern cheat sheet

| # | Problem | Trigger / Pattern | Time | Space |
|---|---|---|---|---|
| — | Maximum Subarray (LC 53, §11) | Kadane's running sum / DP | O(n) | O(1) |
| 1 | Subarray Sum Equals K (LC 560) | Prefix sum + frequency map | O(n) | O(n) |
| 2 | Continuous Subarray Sum (LC 523) | Prefix mod K + earliest index, length >= 2 | O(n) | O(min(n,k)) |
| 3 | Subarray Sums Divisible by K (LC 974) | Prefix mod K + frequency map | O(n) | O(min(n,k)) |
| 4 | Longest Subarray with Sum K (GFG) | Prefix sum + earliest index map | O(n) | O(n) |
| 5 | Maximum Product Subarray (LC 152) | Track min/max product ending here | O(n) | O(1) |
| 6 | Minimum Size Subarray Sum (LC 209) | Sliding window (positives only) | O(n) | O(1) |
| 7 | Contiguous Array / equal 0 & 1 (LC 525) | Prefix balance + earliest index | O(n) | O(n) |

**Decision rule in interview:**
- Need count of subarrays with sum/XOR/divisibility condition → **prefix + hash map**.
- Need longest/shortest subarray with sum = K and negatives allowed → **prefix sum + earliest index** (shortest → latest index).
- All numbers positive and need min length / at most condition → **sliding window**.
- Need best sum/product contiguous → **Kadane's / min-max DP**.

