---
title: "Palindrome Partitioning"
source: https://www.hellointerview.com/learn/code/backtracking/palindrome-partitioning
course: code
scraped: 2026-09-12
---

# Palindrome Partitioning

Given a string s, split it into segments where each segment is a **palindrome** (reads the same forwards and backwards).

Return all possible ways to partition the string into palindromic segments.

**Constraints:**

- 1 <= s.length <= 16
- s contains only lowercase English letters

**Example 1:**

Input:

```python
s = "noon"
```

Output:

```python
[["n","o","o","n"], ["n","oo","n"], ["noon"]]
```

Explanation:

- ["n","o","o","n"] - All single characters are palindromes
- ["n","oo","n"] - "oo" is a palindrome in the middle
- ["noon"] - The entire word is a palindrome

**Example 2:**

Input:

```python
s = "civic"
```

Output:

```python
[["c","i","v","i","c"], ["c","ivi","c"], ["civic"]]
```
