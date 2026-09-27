---
title: "Partition Labels"
source: https://www.hellointerview.com/learn/code/greedy/partition-labels
course: code
scraped: 2026-09-12
---

# Partition Labels

Given a string of lowercase letters, split it into as many segments as possible so that each character appears in **exactly one segment**. When you concatenate all segments, they should form the original string. Return a list of integers representing the length of each segment.

**Example 1**

Input:

```python
s = "abacbcdd"
```

Output:

```python
[6, 2]
```

Explanation: The character 'a' appears at indices 0 and 2, 'b' at 1 and 4, 'c' at 3 and 5, 'd' at 6 and 7. To keep all occurrences of each character together, we partition into "abacbc" (length 6) and "dd" (length 2).

**Example 2**

Input:

```python
s = "eccbbbbdec"
```

Output:

```python
[10]
```

Explanation: All characters are interleaved such that the entire string must be one segment.
