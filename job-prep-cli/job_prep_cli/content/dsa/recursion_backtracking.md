# Recursion and Backtracking

Recursion is the mental model behind trees, DP and divide-and-conquer, and backtracking questions (permutations, N-Queens) appear in nearly every 15-20 LPA loop. The template below is the one pattern that solves most of them.

## Core concepts

Recursion solves a problem by solving smaller versions of itself. Every recursive function needs:

- A **base case** that stops recursion.
- A **recursive case** that shrinks the problem toward the base case.

Think in terms of the recursion tree: what does one node do, and how do children combine into the parent's answer?

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)  # recursive case
```

## The backtracking template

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

Apply it to permutations, subsets, combinations, N-Queens, Sudoku and word search. The most common bug is forgetting to copy the path or forgetting the undo step.

## When recursion vs iteration

- Recursion is cleaner for trees, divide-and-conquer, backtracking, and anything with an implicit stack.
- Deep recursion in Python hits the recursion limit (default 1000); convert to iteration or use `sys.setrecursionlimit` deliberately.
- Recursion uses O(depth) stack space; mention this in complexity analysis.

## Common interview questions

- Generate all permutations / subsets / combinations - the template above.
- N-Queens - column, diagonal and anti-diagonal checks.
- Sudoku solver - backtracking with row/col/box sets.
- Word search - DFS with a visited set and direction moves.
- Letter combinations of a phone number.
- Palindrome partitioning.
- Recursively reverse a linked list or compute tree height.

## Tips and edge cases

- Draw the recursion tree and trace one branch before coding.
- Prune aggressively: sort + skip duplicates for combination problems to avoid repeated results.
- For N-Queens, keep O(1) checks with sets for occupied columns and diagonals.
- Analyze time complexity by counting nodes in the recursion tree (permutations are O(n!)).

## Further Reading

- [Backtracking Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/backtracking-algorithms/) - Concept and problem list.
- [Backtracking - Wikipedia](https://en.wikipedia.org/wiki/Backtracking) - Formal treatment.
- [Permutations - LeetCode](https://leetcode.com/problems/permutations/) - Template application.
- [N-Queens - LeetCode](https://leetcode.com/problems/n-queens/) - The classic backtracking problem.
