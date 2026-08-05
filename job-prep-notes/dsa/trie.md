# Trie

## Table of Contents

- [Core concepts](#core-concepts)
- [The two directions of trie use](#the-two-directions-of-trie-use)
- [Applications](#applications)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


A trie (prefix tree) is the answer to autocomplete, spell-check and word-search problems that appear in Amazon and Google interviews for 15-20 LPA roles. It trades memory for O(L) lookups on string prefixes. Think of a dictionary's thumb-index: instead of scanning every word, you jump straight to the letter — a trie does that for every letter, one level at a time.

## Core concepts

A trie stores strings by sharing common prefixes. Each node holds an array or map of children (one per character) and a flag marking the end of a word. The word "tea" and "ted" share the "te" path — that sharing is what makes a trie memory-efficient compared to storing every word independently.

- Insert, search and prefix-search are all O(L), where L is the string length - independent of how many words are stored. Searching for a prefix never depends on the total vocabulary size.
- Space is O(total characters across all words) in the worst case.
- Children are usually a dict (for arbitrary alphabets) or a fixed-size array (26 for lowercase English).

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def _find(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
```

Dry run inserting "cat" then "car": insert "cat" creates c -> a -> t, marks t.is_end. Inserting "car" reuses c and a, creates r, marks r.is_end. Search "ca" -> finds node a but is_end is False -> not a word. starts_with "ca" -> True. The `is_end` flag is the whole difference between "word exists" and "prefix exists" — forgetting it is the most common bug.

## The two directions of trie use

- **Words -> trie (text problems)**: autocomplete, spell check, word search II, longest common prefix.
- **Numbers -> binary trie (bit problems)**: maximum XOR of two numbers, built by inserting numbers bit by bit (see [bit manipulation](bit_manipulation.md)). Each level picks the opposite bit to maximize XOR.

## Applications

- Autocomplete / typeahead: find the prefix node, then DFS to collect all words. This exact feature is asked in [system design](../system_design/high_level_design.md) rounds too.
- Spell checker and word suggestion.
- IP routing (longest prefix match), and dictionary-based problems like word squares.
- XOR maximization on a set of numbers - build a binary trie of bits.
- A compressed trie (radix tree / Patricia trie) collapses single-child nodes to save memory.

## Common Interview Questions

- Implement Trie (insert, search, startsWith).
- Word search II - trie + grid DFS, pruning paths that are not prefixes (a beautiful merge of [backtracking](recursion_backtracking.md) and trie).
- Longest common prefix / longest word in a dictionary.
- Design a search autocomplete system (trie + frequency tracking) - also a system design favorite.
- Maximum XOR of two numbers in an array - binary trie.
- Word break - trie + DP.

## Common mistakes beginners make

- Forgetting `is_end` -> word vs prefix confusion.
- Using a list of children instead of a dict/array and doing O(26) scans per step.
- Not handling empty strings (some languages treat "" specially).
- Reusing a single node object across inserts without cloning.
- Forgetting to free/remove words after finding them in word search II -> duplicate results.

## Quick revision summary

- Trie = prefix-sharing tree; insert/search/startsWith all O(L).
- `is_end` distinguishes words from prefixes.
- Dict children for arbitrary alphabets; array[26] for lowercase English.
- Binary tries solve max-XOR style problems; tries power autocomplete in system design.

## Tips and Edge Cases

- Mark `is_end` correctly; forgetting it breaks word-vs-prefix distinctions.
- For autocomplete, store frequencies in nodes to rank suggestions.
- In word search II, remove words from the trie after finding them to avoid duplicates.
- Compare with hash sets: a hash set answers membership in O(1) but cannot answer "which words start with this prefix?" efficiently — say this when the interviewer asks why a trie and not a set.
- Tries are closely related to [trees](trees.md) — every trie IS a tree where the path spells a string.

## Further Reading

- [Trie (Insert and Search) - GeeksforGeeks](https://www.geeksforgeeks.org/trie-insert-and-search/) - Implementation walkthrough.
- [Trie - Wikipedia](https://en.wikipedia.org/wiki/Trie) - Structure and variants.
- [Implement Trie - LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/) - The canonical problem.
- [Word Search II - LeetCode](https://leetcode.com/problems/word-search-ii/) - Trie + backtracking.

## Related Topics

- [strings.md](strings.md)
- [hash_tables.md](hash_tables.md)
- [trees.md](trees.md)
- [recursion_backtracking.md](recursion_backtracking.md)

*Generated by job-prep-cli on 2026-08-05.*
