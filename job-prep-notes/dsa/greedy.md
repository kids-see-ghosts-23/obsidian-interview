# Greedy Algorithms

## Table of Contents

- [Core concepts](#core-concepts)
- [Activity selection (walkthrough — the canonical greedy)](#activity-selection-walkthrough--the-canonical-greedy)
- [Classic greedy problems](#classic-greedy-problems)
- [When greedy is safe vs not](#when-greedy-is-safe-vs-not)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Greedy problems look easy and punish assumptions. Interviewers at 15-20 LPA companies love them because they test whether you can prove — or at least justify — that a local choice is globally optimal. The mindset: make the best decision right now, commit to it, never look back. That works exactly when a locally optimal choice is provably part of a globally optimal solution.

## Core concepts

A greedy algorithm makes the locally optimal choice at each step, hoping it leads to the global optimum. It works only when the problem has the **greedy choice property** (a locally optimal choice is part of some global optimum) and **optimal substructure** (same idea as [dynamic programming](dynamic_programming.md) — the only difference is greedy never revisits a decision).

Classic proofs: exchange argument (swap any optimal solution to match the greedy choice without hurting it) and induction.

## Activity selection (walkthrough — the canonical greedy)

Problem: maximize the number of non-overlapping activities, each with a start and end time.

Greedy choice: always pick the activity that **ends earliest** among the remaining compatible ones. Why it is safe (exchange argument): any optimal schedule picks some first activity; swapping it for the earliest-ending one can only free up more room, never less.

Dry run on activities `(1,4), (3,5), (0,6), (5,7), (3,8), (5,9), (6,10), (8,11), (8,12), (2,13), (12,14)`:

1. Sort by end time. Pick (1,4) — earliest end.
2. Next compatible start >= 4: (5,7). Pick it.
3. Next compatible start >= 7: (8,11). Pick it.
4. Next compatible start >= 11: (12,14). Pick it.

Answer: 4 activities. Sorting by end time is the key — sorting by start time or duration gives the wrong answer.

## Classic greedy problems

- **Huffman coding**: repeatedly merge the two least-frequent symbols - optimal prefix codes.
- **Fractional knapsack**: take items by highest value/weight ratio (the 0/1 version is NOT greedy - it needs DP).
- **Job sequencing with deadlines**: sort by profit, schedule each job at the latest free slot.
- **Minimum platforms / meeting rooms**: sort starts and ends, sweep a counter (a two-pointer-ish scan — see [sorting and searching](sorting_searching.md)).
- **Jump game**: track the farthest reachable index.

```python
def can_jump(nums):
    farthest = 0
    for i, step in enumerate(nums):
        if i > farthest:
            return False          # unreachable cell
        farthest = max(farthest, i + step)
    return farthest >= len(nums) - 1
```

## When greedy is safe vs not

- Safe: interval scheduling, Huffman, Dijkstra (non-negative weights), Kruskal/Prim, coin systems with canonical denominations (1, 5, 10, 25), task scheduling by deadline.
- Not safe: 0/1 knapsack, coin change with arbitrary denominations, longest increasing subsequence (needs DP), TSP.

Coin change is the classic trap: greedy works for Indian/standard denominations but fails for others. Denominations `{1, 3, 4}`, amount 6: greedy takes 4, then 1, then 1 (3 coins), but the optimal is 3 + 3 (2 coins). Whenever a problem involves choosing a subset under a constraint, ask "would the obvious first pick ever be wrong?" — if yes, it is DP, and the [dynamic programming](dynamic_programming.md) note has the coin-change walkthrough.

## Common Interview Questions

- Non-overlapping intervals / merge intervals (greedy sort by end).
- Gas station - single pass with running deficit.
- Jump game II - minimum jumps, greedy on the current range.
- Candy distribution / assign cookies.
- Task scheduler - count idle slots.
- Minimum number of arrows to burst balloons.
- Maximum meetings in one room - activity selection.

## Common mistakes beginners make

- Applying greedy without checking a counterexample first.
- Sorting by the wrong key (start instead of end for intervals).
- Reaching for greedy on subset-choice problems that are secretly 0/1 knapsack (DP).
- Forgetting that equal-length interval problems may still need a tie-break rule.
- Not stating the greedy choice before coding — interviewers want to hear it.

## Quick revision summary

- Greedy = locally optimal choice, never undone; valid only with the greedy choice property.
- Prove with an exchange argument; test with a counterexample.
- Interval problems: sort by END time. Scheduling: sort by profit, latest free slot.
- If greedy fails on any example -> DP (0/1 knapsack, coin change, LIS).

## Tips and Edge Cases

- Before coding, test the greedy choice on a tricky counterexample in your head.
- Say "the greedy choice is X because of the exchange argument" - naming the proof technique earns credit.
- If greedy fails on your counterexample, pivot to DP or sorting-based approaches.
- Sort first in most greedy problems - state the sort key explicitly.
- Many greedy problems reduce to "sort by the right key, then one pass with a running best".

## Further Reading

- [Greedy Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/greedy-algorithms/) - Theory and problems.
- [Greedy Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Greedy_algorithm) - Formal properties.
- [Jump Game - LeetCode](https://leetcode.com/problems/jump-game/) - Greedy on reach.
- [Non-overlapping Intervals - LeetCode](https://leetcode.com/problems/non-overlapping-intervals/) - Interval scheduling.

## Related Topics

- [dynamic_programming.md](dynamic_programming.md)
- [sorting_searching.md](sorting_searching.md)
- [graphs.md](graphs.md)
- [heaps.md](heaps.md)

*Generated by job-prep-cli on 2026-08-05.*
