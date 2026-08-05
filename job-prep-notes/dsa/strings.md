# Strings

## Table of Contents

- [Core concepts](#core-concepts)
- [The 26-letter trick (frequency counting)](#the-26-letter-trick-frequency-counting)
- [Anagrams, palindromes and hashing](#anagrams-palindromes-and-hashing)
- [Longest substring without repeating characters (walkthrough)](#longest-substring-without-repeating-characters-walkthrough)
- [Substring search and matching](#substring-search-and-matching)
- [Strings and recursion/DP](#strings-and-recursiondp)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Common Interview Questions](#common-interview-questions)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


String problems appear in almost every interview loop at 15-20 LPA companies, often combined with sliding window, hashing or recursion. In Python and Java strings are immutable, which matters for both complexity analysis and code correctness. Think of a string as an array where every element is a character — almost every array trick transfers, but with extra traps (case sensitivity, Unicode, immutability).

## Core concepts

- Strings are sequences of characters; in Python they are immutable, so concatenation in a loop is O(n^2) — collect parts in a list and join. In Java, use `StringBuilder`.
- Character arrays in C/Java are mutable; Java `StringBuilder` is the mutable option.
- Understand Unicode basics: characters vs bytes, and that `len()` on non-ASCII strings differs between languages (Python counts code points, JavaScript counts UTF-16 code units).
- Strings in Python are arrays of characters under the hood — so the [array](arrays.md) patterns (two pointers, sliding window, hashing) all apply directly.

## The 26-letter trick (frequency counting)

For lowercase English letters, a fixed array of 26 is faster and cleaner than a hash map. Every letter maps to `ord(c) - ord('a')`. This powers anagram checks, first non-repeating character, and most frequency problems.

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

Why it works: an anagram is just a rearrangement, so the character counts must match. Two strings are anagrams if and only if their sorted forms are equal or their frequency arrays are equal.

## Anagrams, palindromes and hashing

- **Anagram check**: sort both strings (O(n log n)) or count character frequencies (O(n)).
- **Group anagrams**: use the sorted form (or a character-count tuple) as a hash key in a [hash table](hash_tables.md). The sorted form of "eat", "tea", "ate" is all "aet", so they land in the same bucket.
- **Palindrome**: two pointers from both ends; for "longest palindromic substring" use expand-around-center (O(n^2)) or Manacher's algorithm (O(n)).
- **Palindrome check with one deletion**: allow one mismatch and then check both remaining substrings — a favorite Amazon follow-up.

## Longest substring without repeating characters (walkthrough)

This is the classic combination of [sliding window](sliding_window_two_pointers.md) + hash set, asked at Amazon and Zomato.

Idea: grow a window of unique characters. When you hit a duplicate, shrink from the left until the window is unique again. Track the maximum window size.

Dry run on `"abcabcbb"`:

| right | char | action | window | max |
| --- | --- | --- | --- | --- |
| 0 | a | add | [a] | 1 |
| 1 | b | add | [a,b] | 2 |
| 2 | c | add | [a,b,c] | 3 |
| 3 | a | duplicate a; shrink to [b,c,a] | 3 |
| 4 | b | duplicate b; shrink to [c,a,b] | 3 |
| 5 | c | duplicate c; shrink to [a,b,c] | 3 |
| 6 | b | duplicate b; shrink to [c,a,b] | 3 |
| 7 | b | duplicate b; shrink to [c,a,b] | 3 |

```python
def length_of_longest_substring(s):
    seen = set()
    left = 0
    best = 0
    for right, ch in enumerate(s):
        while ch in seen:        # shrink until the window is unique again
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best
```

## Substring search and matching

- **Naive search** O(n*m). Fine for small inputs; the interviewer will then ask "can you do better?".
- **KMP** O(n+m) uses the longest-prefix-suffix (LPS) array to skip re-comparisons. When a mismatch happens, instead of restarting at the next position, you jump using the prefix you already matched.
- **Rabin-Karp**: rolling hash; good for multiple pattern search and plagiarism detection. Hash the pattern, then hash every window of the text and compare hashes (rehash each window in O(1)).
- **Z-algorithm** is another linear-time option; know KMP's idea at minimum.

```python
def build_lps(pattern):
    # lps[i] = length of the longest proper prefix of pattern[:i+1]
    #          that is also a suffix of it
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

## Strings and recursion/DP

Many "hard-ish" string problems are really [dynamic programming](dynamic_programming.md) or [recursion](recursion_backtracking.md) in disguise:

- Edit distance, longest common subsequence: classic 2D DP on two strings.
- Word break, decode ways: 1D DP where the state is "position in the string".
- Palindromic substrings: expand around every center (2n-1 centers), counting outward.

If the problem has two strings and asks for a "longest" or "minimum edits", reach for DP before brute force.

## Common mistakes beginners make

- Building strings in a loop with `+` (O(n^2) in Python/Java).
- Forgetting immutability — `s[i] = x` is an error in Python.
- Case sensitivity and whitespace assumptions not clarified.
- Off-by-one in substring slices: `s[a:b]` excludes index b.
- Treating `str.find`/`indexOf` as free — it is O(n) per call, so nested calls are O(n^2).

## Quick revision summary

- Immutable in Python/Java — use list join or StringBuilder.
- Frequency counting via `[0]*26` for lowercase letters.
- "Longest substring" problems -> sliding window; "longest subsequence" -> DP.
- Palindrome center-expansion covers many variants; KMP for O(n+m) pattern search.

## Common Interview Questions

- Longest substring without repeating characters - sliding window + hash set, asked at Amazon and Zomato.
- Valid anagram / group anagrams.
- Longest palindromic substring - expand around center.
- String to integer (atoi) - handle signs, whitespace and overflow.
- Implement strStr (needle in haystack) - KMP or simple scan.
- Palindrome check with at most one deletion.
- Compare version numbers - split and pad.
- Reverse words in a string - split, reverse, rejoin; watch for extra spaces.

## Tips and Edge Cases

- Clarify case sensitivity and whether whitespace counts before coding.
- Handle empty strings, single characters and all-same-character strings.
- In Python, prefer `''.join(parts)` over `s += c` in loops.
- For frequency problems on lowercase English letters, a fixed array of 26 is faster than a hash map.
- When using recursion on strings, remember slicing copies in Python (O(n) per slice) — prefer passing indices.

## Further Reading

- [String Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/string-data-structure/) - Concepts and practice problems.
- [KMP Algorithm - GeeksforGeeks](https://www.geeksforgeeks.org/kmp-algorithm-for-pattern-searching/) - Linear-time pattern matching explained.
- [Longest Substring Without Repeating Characters - LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) - Classic sliding window problem.
- [Manacher's Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Longest_palindromic_substring) - O(n) longest palindrome algorithm.

## Related Topics

- [sliding_window_two_pointers.md](sliding_window_two_pointers.md)
- [trie.md](trie.md)
- [hash_tables.md](hash_tables.md)
- [recursion_backtracking.md](recursion_backtracking.md)
- [dynamic_programming.md](dynamic_programming.md)

*Generated by job-prep-cli on 2026-08-05.*
