# Strings

String problems appear in almost every interview loop at 15-20 LPA companies, often combined with sliding window, hashing or recursion. In Python and Java strings are immutable, which matters for both complexity analysis and code correctness.

## Core concepts

- Strings are sequences of characters; in Python they are immutable, so concatenation in a loop is O(n^2) - collect parts in a list and join.
- Character arrays in C/Java are mutable; Java `StringBuilder` is the mutable option.
- Understand Unicode basics: characters vs bytes, and that `len()` on non-ASCII strings differs between languages.

## Anagrams, palindromes and hashing

- **Anagram check**: sort both strings (O(n log n)) or count character frequencies with a hash map / array of 26 (O(n)).
- **Group anagrams**: use the sorted form (or a character-count tuple) as a hash key.
- **Palindrome**: two pointers from both ends; for "longest palindromic substring" use expand-around-center (O(n^2)) or Manacher's algorithm (O(n)).

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    counts = [0] * 26
    for c in s:
        counts[ord(c) - ord("a")] += 1
    for c in t:
        counts[ord(c) - ord("a")] -= 1
    return all(x == 0 for x in counts)
```

## Substring search and matching

- **Naive search** O(n*m). **KMP** O(n+m) using the longest-prefix-suffix (LPS) array to skip re-comparisons.
- **Rabin-Karp**: rolling hash; good for multiple pattern search and plagiarism detection.
- **Z-algorithm** is another linear-time option; know KMP's idea at minimum.

```python
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    for i in range(1, len(pattern)):
        while length > 0 and pattern[i] != pattern[length]:
            length = lps[length - 1]
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
    return lps
```

## Common interview questions

- Longest substring without repeating characters - sliding window + hash set, asked at Amazon and Zomato.
- Valid anagram / group anagrams.
- Longest palindromic substring - expand around center.
- String to integer (atoi) - handle signs, whitespace and overflow.
- Implement strStr (needle in haystack) - KMP or simple scan.
- Palindrome check with at most one deletion.
- Compare version numbers - split and pad.

## Tips and edge cases

- Clarify case sensitivity and whether whitespace counts.
- Handle empty strings, single characters and all-same-character strings.
- In Python, prefer `''.join(parts)` over `s += c` in loops.
- For frequency problems on lowercase English letters, a fixed array of 26 is faster than a hash map.

## Further Reading

- [String Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/string-data-structure/) - Concepts and practice problems.
- [KMP Algorithm - GeeksforGeeks](https://www.geeksforgeeks.org/kmp-algorithm-for-pattern-searching/) - Linear-time pattern matching explained.
- [Longest Substring Without Repeating Characters - LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) - Classic sliding window problem.
- [Manacher's Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Longest_palindromic_substring) - O(n) longest palindrome algorithm.
