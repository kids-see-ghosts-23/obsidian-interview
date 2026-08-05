# Recursion and Backtracking

## Table of Contents

- [Core concepts](#core-concepts)
- [The backtracking template — memorize this](#the-backtracking-template--memorize-this)
- [When recursion vs iteration](#when-recursion-vs-iteration)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Recursion is the mental model behind trees, DP and divide-and-conquer, and backtracking questions (permutations, N-Queens) appear in nearly every 15-20 LPA loop. The template below is the one pattern that solves most of them. Think of Russian nesting dolls: to open the biggest doll you first open a smaller one, which contains an even smaller one, until you reach the tiny solid doll at the centre — that is the base case.

## Core concepts

Recursion solves a problem by solving smaller versions of itself. Every recursive function needs:

- A **base case** that stops recursion (the tiny solid doll).
- A **recursive case** that shrinks the problem toward the base case.

When a function calls itself, the computer pushes the current call onto the call stack (a [stack](stacks_queues.md)!) and starts the new call. When the new call returns, it pops back and continues. That is why deep recursion uses O(depth) memory.

Think in terms of the recursion tree: what does one node do, and how do children combine into the parent's answer?

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)  # recursive case
```

Trace `factorial(3)`: calls factorial(2), which calls factorial(1) -> returns 1; factorial(2) returns 2*1 = 2; factorial(3) returns 3*2 = 6. Each frame waits on the stack until its child returns.

## The backtracking template — memorize this

Backtracking = DFS over choices with undo. The universal skeleton:

```python
def backtrack(path, choices, result):
    if is_complete(path):
        result.append(path[:])  # copy!
        return
    for choice in choices:
        if is_valid(path, choice):
            make_choice(path, choice)
            backtrack(path, choices, result)
            undo_choice(path, choice)   # the backtrack
```

Apply it to permutations, subsets, combinations, N-Queens, Sudoku and word search. The most common bug is forgetting to copy the path (`path[:]`) or forgetting the undo step — without undo, branches leak into each other.

Permutations of `[1, 2, 3]`, dry run of one branch:

1. path=[] -> add 1 -> path=[1]
2. add 2 -> [1,2]
3. add 3 -> [1,2,3] complete -> save, undo 3 -> [1,2]
4. no more choices at level 2 -> undo 2 -> [1]
5. add 3 -> [1,3], add 2 -> [1,3,2] complete -> save, undo -> [1,3] -> undo -> [1] -> undo -> []
6. next first choice: 2 ...

Every permutation is visited exactly once, and the undo step is what lets the same `path` list be reused — that is why we copy it when saving.

## When recursion vs iteration

- Recursion is cleaner for trees, divide-and-conquer, backtracking, and anything with an implicit stack.
- Deep recursion in Python hits the recursion limit (default 1000); convert to iteration or use `sys.setrecursionlimit` deliberately.
- Recursion uses O(depth) stack space; mention this in complexity analysis.
- If a problem has overlapping subproblems (same subproblem recomputed), upgrade recursion to [dynamic programming](dynamic_programming.md) with memoization.

## Common Interview Questions

- Generate all permutations / subsets / combinations - the template above.
- N-Queens - column, diagonal and anti-diagonal checks.
- Sudoku solver - backtracking with row/col/box sets.
- Word search - DFS with a visited set and direction moves.
- Letter combinations of a phone number.
- Palindrome partitioning.
- Recursively reverse a [linked list](linked_lists.md) or compute [tree](trees.md) height.
- Combination sum (with/without duplicates) - the pruning variants.

## Common mistakes beginners make

- Missing or wrong base case -> infinite recursion (RecursionError).
- Forgetting `path[:]` when saving -> every saved result is the same final list.
- Forgetting the undo step -> branches contaminate each other.
- Not pruning -> exponential blowup for problems that allow early rejection.
- Deep recursion on large inputs without considering the recursion limit.

## Quick revision summary

- Base case + recursive case; the call stack does the bookkeeping.
- Backtracking = make choice -> recurse -> undo choice; copy path when saving.
- Complexity = number of nodes in the recursion tree (permutations O(n!), subsets O(2^n)).
- Prune early and often; overlap means switch to DP.

## Tips and Edge Cases

- Draw the recursion tree and trace one branch before coding.
- Prune aggressively: sort + skip duplicates for combination problems to avoid repeated results.
- For N-Queens, keep O(1) checks with sets for occupied columns and diagonals.
- Analyze time complexity by counting nodes in the recursion tree (permutations are O(n!)).
- When asked "can you do it iteratively?", an explicit stack often mirrors recursion one-to-one.

## Further Reading

- [Backtracking Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/backtracking-algorithms/) - Concept and problem list.
- [Backtracking - Wikipedia](https://en.wikipedia.org/wiki/Backtracking) - Formal treatment.
- [Permutations - LeetCode](https://leetcode.com/problems/permutations/) - Template application.
- [N-Queens - LeetCode](https://leetcode.com/problems/n-queens/) - The classic backtracking problem.

## Related Topics

- [dynamic_programming.md](dynamic_programming.md)
- [trees.md](trees.md)
- [graphs.md](graphs.md)
- [strings.md](strings.md)
- [sorting_searching.md](sorting_searching.md)
- [stack_based_problems.md](stack_based_problems.md)
- [stacks_queues.md](stacks_queues.md)
- [trie.md](trie.md)

*Generated by job-prep-cli on 2026-08-05.*
