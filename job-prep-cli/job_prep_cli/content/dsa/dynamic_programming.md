# Dynamic Programming

Dynamic programming is the most feared and most rewarded topic in 15-20 LPA interviews. The good news: the interview pattern is very learnable - define the state, find the recurrence, and choose top-down or bottom-up.

## Core concepts

DP is recursion plus memoization: a problem has overlapping subproblems (same subproblem computed many times) and an optimal substructure (the optimal solution builds on optimal solutions of subproblems). If either property is missing, DP does not apply.

Two styles:

- **Top-down (memoization)**: recursive function + cache. Easy to write, closer to the brute force.
- **Bottom-up (tabulation)**: fill a table iteratively, often with space optimization. No recursion overhead.

```python
def fib(n):
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
```

## The state-definition skill

The hardest step is defining `dp[i]` (or `dp[i][j]`). Ask: what is the smallest piece of information that fully describes the subproblem?

- 1D states: `dp[i]` = best answer for the first i items/elements.
- 2D states: `dp[i][j]` = answer for a subarray/prefix pair.
- Knapsack, LCS, LIS, edit distance, matrix chain multiplication are the canonical recurrences to memorize.

```python
def longest_common_subsequence(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]
```

## Common patterns

- **Knapsack family**: 0/1 knapsack, subset sum, partition equal subset sum, coin change.
- **Sequence patterns**: LIS (binary-search variant for O(n log n)), LCS, edit distance.
- **Interval DP**: matrix chain, burst balloons - state is the interval `[i, j]`.
- **Grid DP**: unique paths, minimum path sum - `dp[i][j]` from `dp[i-1][j]` and `dp[i][j-1]`.
- **House robber / stock series**: decisions on whether to take the current item.

## Common interview questions

- Climbing stairs / min cost climbing stairs.
- Coin change (fewest coins, number of ways).
- Longest increasing subsequence.
- Edit distance.
- Partition equal subset sum (0/1 knapsack).
- Unique paths in a grid.
- Longest palindromic substring (or subsequence) - interval DP.

## Tips and edge cases

- First write the recursive brute force, then memoize; this guarantees correctness and gets you partial credit fast.
- Validate state and transition on small examples before coding the loop.
- Look for space optimization: most 2D DPs only need the previous row.
- Interviewers ask "what is the time and space complexity" - be ready to answer O(n^2) with O(n) space where applicable.

## Further Reading

- [Dynamic Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dynamic-programming/) - Theory and problem index.
- [Dynamic Programming - Wikipedia](https://en.wikipedia.org/wiki/Dynamic_programming) - Formal definition.
- [Dynamic Programming Patterns - LeetCode Discuss](https://leetcode.com/discuss/study-guide/458695/dynamic-programming-patterns) - Pattern catalog.
- [Coin Change - LeetCode](https://leetcode.com/problems/coin-change/) - Classic 1D DP.
