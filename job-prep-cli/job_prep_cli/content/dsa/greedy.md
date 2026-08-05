# Greedy Algorithms

Greedy problems look easy and punish assumptions. Interviewers at 15-20 LPA companies love them because they test whether you can prove - or at least justify - that a local choice is globally optimal.

## Core concepts

A greedy algorithm makes the locally optimal choice at each step, hoping it leads to the global optimum. It works only when the problem has the **greedy choice property** (a locally optimal choice is part of some global optimum) and **optimal substructure**.

Classic proofs: exchange argument (swap any optimal solution to match the greedy choice without hurting it) and induction.

## Classic greedy problems

- **Activity selection / interval scheduling**: always pick the activity that ends earliest - this maximizes the number of non-overlapping activities.
- **Huffman coding**: repeatedly merge the two least-frequent symbols - optimal prefix codes.
- **Fractional knapsack**: take items by highest value/weight ratio (the 0/1 version is NOT greedy - it needs DP).
- **Job sequencing with deadlines**: sort by profit, schedule each job at the latest free slot.
- **Minimum platforms / meeting rooms**: sort starts and ends, sweep a counter.
- **Jump game**: track the farthest reachable index.

```python
def can_jump(nums):
    farthest = 0
    for i, step in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + step)
    return farthest >= len(nums) - 1
```

## When greedy is safe vs not

- Safe: interval scheduling, Huffman, Dijkstra (non-negative weights), Kruskal/Prim, coin systems with canonical denominations (1, 5, 10, 25), task scheduling by deadline.
- Not safe: 0/1 knapsack, coin change with arbitrary denominations, longest increasing subsequence (needs DP), TSP.

Coin change is the classic trap: greedy works for Indian/standard denominations but fails for others (e.g., {1, 3, 4} making 6: greedy gives 4+1+1, optimal is 3+3).

## Common interview questions

- Non-overlapping intervals / merge intervals (greedy sort by end).
- Gas station - single pass with running deficit.
- Jump game II - minimum jumps, greedy on the current range.
- Candy distribution / assign cookies.
- Task scheduler - count idle slots.
- Minimum number of arrows to burst balloons.

## Tips and edge cases

- Before coding, test the greedy choice on a tricky counterexample in your head.
- Say "the greedy choice is X because of the exchange argument" - naming the proof technique earns credit.
- If greedy fails on your counterexample, pivot to DP or sorting-based approaches.
- Sort first in most greedy problems - state the sort key explicitly.

## Further Reading

- [Greedy Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/greedy-algorithms/) - Theory and problems.
- [Greedy Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Greedy_algorithm) - Formal properties.
- [Jump Game - LeetCode](https://leetcode.com/problems/jump-game/) - Greedy on reach.
- [Non-overlapping Intervals - LeetCode](https://leetcode.com/problems/non-overlapping-intervals/) - Interval scheduling.
