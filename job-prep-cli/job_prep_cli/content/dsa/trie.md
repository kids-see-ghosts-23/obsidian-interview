# Trie

A trie (prefix tree) is the answer to autocomplete, spell-check and word-search problems that appear in Amazon and Google interviews for 15-20 LPA roles. It trades memory for O(L) lookups on string prefixes.

## Core concepts

A trie stores strings by sharing common prefixes. Each node holds an array or map of children (one per character) and a flag marking the end of a word.

- Insert, search and prefix-search are all O(L), where L is the string length - independent of how many words are stored.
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

## Applications

- Autocomplete / typeahead: find the prefix node, then DFS to collect all words.
- Spell checker and word suggestion.
- IP routing (longest prefix match), and dictionary-based problems like word squares.
- XOR maximization on a set of numbers - build a binary trie of bits.
- A compressed trie (radix tree / Patricia trie) collapses single-child nodes to save memory.

## Common interview questions

- Implement Trie (insert, search, startsWith).
- Word search II - trie + grid DFS, pruning paths that are not prefixes.
- Longest common prefix / longest word in a dictionary.
- Design a search autocomplete system (trie + frequency tracking) - also a system design favorite.
- Maximum XOR of two numbers in an array - binary trie.
- Word break - trie + DP.

## Tips and edge cases

- Mark `is_end` correctly; forgetting it breaks word-vs-prefix distinctions.
- For autocomplete, store frequencies in nodes to rank suggestions.
- In word search II, remove words from the trie after finding them to avoid duplicates.
- Compare with hash sets: a hash set answers membership in O(1) but cannot answer "which words start with this prefix?" efficiently.

## Further Reading

- [Trie (Insert and Search) - GeeksforGeeks](https://www.geeksforgeeks.org/trie-insert-and-search/) - Implementation walkthrough.
- [Trie - Wikipedia](https://en.wikipedia.org/wiki/Trie) - Structure and variants.
- [Implement Trie - LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/) - The canonical problem.
- [Word Search II - LeetCode](https://leetcode.com/problems/word-search-ii/) - Trie + backtracking.
