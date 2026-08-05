# Dynamic Programming

## Table of Contents

- [Core concepts — when DP applies](#core-concepts--when-dp-applies)
- [The state-definition skill (the whole game)](#the-state-definition-skill-the-whole-game)
- [Coin change (walkthrough)](#coin-change-walkthrough)
- [Longest common subsequence (walkthrough)](#longest-common-subsequence-walkthrough)
- [Common patterns](#common-patterns)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Dynamic programming is the most feared and most rewarded topic in 15-20 LPA interviews. The good news: the interview pattern is very learnable — define the state, find the recurrence, and choose top-down or bottom-up. The core idea is simple: never compute the same thing twice. If you have ever repeated a calculation you already did, you were doing work DP eliminates.

## Core concepts — when DP applies

DP is recursion plus memoization. Two properties must hold:

- **Overlapping subproblems**: the same subproblem is computed many times (naive Fibonacci recomputes fib(2) dozens of times).
- **Optimal substructure**: the optimal solution builds on optimal solutions of subproblems (the best way to reach the 10th stair uses the best way to reach the 8th and 9th).

If either property is missing, DP does not apply — check this out loud before coding.

Two styles:

- **Top-down (memoization)**: recursive function + cache. Easy to write, closest to the brute force — you literally write the [recursion](recursion_backtracking.md) and add a cache.
- **Bottom-up (tabulation)**: fill a table iteratively, often with space optimization. No recursion overhead, and the interviewer usually prefers it.

```python
def fib(n):
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
```

## The state-definition skill (the whole game)

The hardest step is defining `dp[i]` (or `dp[i][j]`). Ask: what is the smallest piece of information that fully describes the subproblem?

- 1D states: `dp[i]` = best answer for the first i items/elements.
- 2D states: `dp[i][j]` = answer for a subarray/prefix pair.
- Knapsack, LCS, LIS, edit distance, matrix chain multiplication are the canonical recurrences to memorize.

## Coin change (walkthrough)

Problem: fewest coins to make amount with coin denominations. State: `dp[a]` = minimum coins for amount `a`. Recurrence: `dp[a] = min(dp[a - c] + 1 for c in coins if c <= a)`. Base: `dp[0] = 0`.

Dry run, coins `[1, 3, 4]`, amount 6:

| amount | dp | how |
| --- | --- | --- |
| 0 | 0 | base |
| 1 | 1 | 1 coin of 1 |
| 2 | 2 | 1+1 |
| 3 | 1 | one coin of 3 |
| 4 | 1 | one coin of 4 |
| 5 | 2 | 4+1 |
| 6 | 2 | 3+3 (greedy would pick 4+1+1 = 3 — a great "why greedy fails here" talking point, see [greedy](greedy.md)) |

Answer: 2 coins. Note the greedy algorithm would give the wrong answer for this denomination set — a classic interview trap that separates DP from greedy.

## Longest common subsequence (walkthrough)

2D DP where `dp[i][j]` = LCS length of `a[:i]` and `b[:j]`:

```python
def longest_common_subsequence(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1   # matched: extend the diagonal
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # skip one side
    return dp[m][n]
```

The recurrence is the same shape as edit distance (delete/insert/replace instead of skip) — memorize one and the others follow. String problems live at the boundary of [strings](strings.md) and DP.

## Common patterns

- **Knapsack family**: 0/1 knapsack, subset sum, partition equal subset sum, coin change. State: `dp[i][w]` = best value using first i items with capacity w.
- **Sequence patterns**: LIS (binary-search variant for O(n log n)), LCS, edit distance.
- **Interval DP**: matrix chain, burst balloons — state is the interval `[i, j]`.
- **Grid DP**: unique paths, minimum path sum — `dp[i][j]` from `dp[i-1][j]` and `dp[i][j-1]`, closely tied to [graph](graphs.md) traversal on grids.
- **House robber / stock series**: decisions on whether to take the current item.

## Common Interview Questions

- Climbing stairs / min cost climbing stairs.
- Coin change (fewest coins, number of ways).
- Longest increasing subsequence.
- Edit distance.
- Partition equal subset sum (0/1 knapsack).
- Unique paths in a grid.
- Longest palindromic substring (or subsequence) - interval DP.
- Word break / decode ways - 1D state on string positions.

## Common mistakes beginners make

- Jumping straight to bottom-up before the recurrence is verified — write brute force first, memoize second.
- Off-by-one with array sizes (`dp` should be size n+1 to handle the empty prefix).
- Forgetting the base case fill (e.g., `dp[0] = 0`).
- Not checking overlapping subproblems before claiming DP (sometimes plain greedy or math works — see [math and number theory](math_number_theory.md) for closed forms).
- Ignoring space optimization when only the previous row is needed.

## Quick revision summary

- DP = recursion + memoization; needs overlapping subproblems + optimal substructure.
- State: the smallest info that defines a subproblem; recurrence: how bigger states build from smaller ones.
- Top-down = cache; bottom-up = table; optimize space to the last two rows when possible.
- Greedy traps (coin change) and "longest subsequence" phrasing are your DP cues.

## Tips and Edge Cases

- First write the recursive brute force, then memoize; this guarantees correctness and gets you partial credit fast.
- Validate state and transition on small examples before coding the loop.
- Look for space optimization: most 2D DPs only need the previous row.
- Interviewers ask "what is the time and space complexity" - be ready to answer O(n^2) with O(n) space where applicable.
- If the state has more than two dimensions, reconsider the formulation — simpler states usually exist.

## Further Reading

- [Dynamic Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dynamic-programming/) - Theory and problem index.
- [Dynamic Programming - Wikipedia](https://en.wikipedia.org/wiki/Dynamic_programming) - Formal definition.
- [Dynamic Programming Patterns - LeetCode Discuss](https://leetcode.com/discuss/study-guide/458695/dynamic-programming-patterns) - Pattern catalog.
- [Coin Change - LeetCode](https://leetcode.com/problems/coin-change/) - Classic 1D DP.

## Related Topics

- [recursion_backtracking.md](recursion_backtracking.md)
- [greedy.md](greedy.md)
- [graphs.md](graphs.md)
- [arrays.md](arrays.md)
- [bit_manipulation.md](bit_manipulation.md)
- [hash_tables.md](hash_tables.md)
- [math_number_theory.md](math_number_theory.md)
- [sliding_window_two_pointers.md](sliding_window_two_pointers.md)
- [strings.md](strings.md)

*Generated by job-prep-cli on 2026-08-05.*
