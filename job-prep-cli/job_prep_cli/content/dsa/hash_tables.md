# Hash Tables

Hash tables convert many O(n^2) or O(n log n) solutions into O(n) and are the single most frequently used data structure in real systems - dictionaries, caches, databases, load balancers. Expect at least one hashing-based problem in every 15-20 LPA interview.

## Core concepts

A hash table stores key-value pairs. A hash function maps a key to a bucket index; lookups, insertions and deletions are O(1) average.

- **Hash function**: deterministic, fast, and spreads keys uniformly. Quality matters more than cleverness.
- **Load factor**: `number_of_entries / number_of_buckets`. When it crosses a threshold (0.75 for HashMap, 2/3 for Python dicts), the table resizes.
- **Collision resolution**:
  - Chaining: each bucket holds a linked list (or tree) of entries. Simple, handles many collisions.
  - Open addressing: linear/quadratic probing or double hashing stores entries inside the table itself; used by CPython dicts and Redis.

```python
class SimpleHashTable:
    def __init__(self, capacity=16):
        self.buckets = [[] for _ in range(capacity)]
        self.capacity = capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        for i, (k, v) in enumerate(self.buckets[self._hash(key)]):
            if k == key:
                self.buckets[self._hash(key)][i] = (key, value)
                return
        self.buckets[self._hash(key)].append((key, value))

    def get(self, key):
        for k, v in self.buckets[self._hash(key)]:
            if k == key:
                return v
        raise KeyError(key)
```

## When to reach for a hash map

- Frequency counting (anagrams, most frequent element).
- Lookup complement: Two Sum stores seen values to find the pair in one pass.
- Deduplication: track visited nodes/states.
- Caching: LRU, memoization in DP (combined with arrays).
- Grouping: group anagrams, group by key.

## Common interview questions

- Two Sum - hash map for O(n).
- Longest consecutive sequence - store elements in a set, expand from sequence starts.
- First non-repeating character - two passes with a frequency map.
- Subarray sum equals k - prefix sum plus hash map of seen sums.
- Design an LRU cache - hash map + doubly linked list.
- Top K frequent elements - hash map + heap or bucket sort.

## Tips and edge cases

- Custom objects as keys need correct `hash`/`equals` (or `__eq__`/`__hash__`) implementations; mention this when asked to "design a hash table".
- Iteration order is not guaranteed; in Python 3.7+ dicts preserve insertion order, but never rely on it in other languages.
- For fixed-range integer keys, a plain array can beat a hash map (e.g., counting lowercase letters with `[0]*26`).
- Hash collisions can be exploited for DoS (hash-flooding); real systems use random hash seeds - a great point to mention in system design.

## Further Reading

- [Hash Table - Wikipedia](https://en.wikipedia.org/wiki/Hash_table) - Collision strategies in depth.
- [Hashing Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/hashing-data-structure/) - Introduction and problem set.
- [Two Sum - LeetCode](https://leetcode.com/problems/two-sum/) - The canonical hashing problem.
- [Design HashMap - LeetCode](https://leetcode.com/problems/design-hashmap/) - Implement one from scratch.
