# Hash Tables

## Table of Contents

- [Core concepts](#core-concepts)
- [The Two Sum template — the pattern behind half the hash problems](#the-two-sum-template--the-pattern-behind-half-the-hash-problems)
- [When to reach for a hash map](#when-to-reach-for-a-hash-map)
- [Subarray sum equals k (walkthrough)](#subarray-sum-equals-k-walkthrough)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Hash tables convert many O(n^2) or O(n log n) solutions into O(n) and are the single most frequently used data structure in real systems — dictionaries, caches, databases, load balancers. Expect at least one hashing-based problem in every 15-20 LPA interview. Think of it as a magical wardrobe: give it a label (key), and it instantly opens the right drawer (bucket) to store or fetch your item — no searching required.

## Core concepts

A hash table stores key-value pairs. A hash function maps a key to a bucket index; lookups, insertions and deletions are O(1) average.

- **Hash function**: deterministic, fast, and spreads keys uniformly. Quality matters more than cleverness — a bad hash that puts everything in one bucket destroys the O(1) guarantee.
- **Load factor**: `number_of_entries / number_of_buckets`. When it crosses a threshold (0.75 for Java HashMap, 2/3 for Python dicts), the table resizes (rehash all entries into a bigger table).
- **Collision resolution**:
  - Chaining: each bucket holds a linked list (or tree) of entries. Simple, handles many collisions. This is exactly how HashMap works — and why hash tables and [linked lists](linked_lists.md) are best friends.
  - Open addressing: linear/quadratic probing or double hashing stores entries inside the table itself; used by CPython dicts and Redis.

```python
class SimpleHashTable:
    def __init__(self, capacity=16):
        self.buckets = [[] for _ in range(capacity)]   # chaining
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

## The Two Sum template — the pattern behind half the hash problems

Problem: find two numbers in an array that add up to a target. Brute force is O(n^2). The hash trick: as you scan, store each value you have seen. For the current element `x`, you only need to know whether `target - x` was seen before.

```python
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:            # complement already seen
            return [seen[need], i]
        seen[x] = i
    return [-1, -1]
```

Dry run on `[2, 7, 11, 15]`, target 9: i=0 sees 2, stores {2:0}. i=1 needs 7 — already in the map. Return [0,1]. One pass, O(n). Whenever a problem asks "does a pair/triple exist", ask yourself: can I store what I have seen so far and check a complement?

## When to reach for a hash map

- Frequency counting (anagrams, most frequent element) — also see [strings](strings.md).
- Lookup complement: Two Sum stores seen values to find the pair in one pass.
- Deduplication: track visited nodes/states (cycle detection in [graphs](graphs.md)).
- Caching: LRU, memoization in [dynamic programming](dynamic_programming.md).
- Grouping: group anagrams, group by key.
- Counting subarrays with a target sum: prefix sums plus a hash map of seen sums (see [arrays](arrays.md)).

## Subarray sum equals k (walkthrough)

Count subarrays whose sum equals k. The trick: `sum(i..j) = prefix[j+1] - prefix[i]`. If `prefix[j+1] - k` has appeared before, then some prefix ended where a valid subarray starts.

Dry run on `[1, 2, 3]`, k=3:

| i | prefix so far | seen map | count |
| --- | --- | --- | --- |
| start | 0 | {0:1} | 0 |
| 0 | 1 | {0:1, 1:1} | 0 |
| 1 | 3 | check 3-3=0 in map? yes (1) -> count 1 | 1 |
| 2 | 6 | check 6-3=3 in map? yes (1) -> count 2 | 2 |

Answer: 2 (subarrays [3] and [1,2]).

## Common Interview Questions

- Two Sum - hash map for O(n).
- Longest consecutive sequence - store elements in a set, expand from sequence starts.
- First non-repeating character - two passes with a frequency map.
- Subarray sum equals k - prefix sum plus hash map of seen sums.
- Design an LRU cache - hash map + doubly linked list (also a [system design](../system_design/high_level_design.md) favorite).
- Top K frequent elements - hash map + [heap](heaps.md) or bucket sort.
- Group anagrams - sorted form as the key.
- Valid sudoku - hash sets per row/column/box.

## Common mistakes beginners make

- Using a mutable object (list, dict) as a key — unhashable in Python.
- Mutating a key after inserting it into the map (the lookup then fails or misbehaves).
- Assuming iteration order (Python 3.7+ dicts preserve insertion order, but never rely on it in other languages).
- Forgetting that worst-case hash collisions are O(n) — always analyze the average case and mention collision handling.

## Quick revision summary

- Key -> bucket via hash; O(1) average for get/put/delete.
- Load factor triggers resize; chaining vs open addressing for collisions.
- The Two Sum pattern (store seen, check complement) solves a huge class of problems.

## Tips and Edge Cases

- Custom objects as keys need correct `hash`/`equals` (or `__eq__`/`__hash__`) implementations; mention this when asked to "design a hash table".
- Iteration order is not guaranteed; in Python 3.7+ dicts preserve insertion order, but never rely on it in other languages.
- For fixed-range integer keys, a plain array can beat a hash map (e.g., counting lowercase letters with `[0]*26`).
- Hash collisions can be exploited for DoS (hash-flooding); real systems use random hash seeds - a great point to mention in [system design](../system_design/real_world_tradeoffs.md).

## Further Reading

- [Hash Table - Wikipedia](https://en.wikipedia.org/wiki/Hash_table) - Collision strategies in depth.
- [Hashing Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/hashing-data-structure/) - Introduction and problem set.
- [Two Sum - LeetCode](https://leetcode.com/problems/two-sum/) - The canonical hashing problem.
- [Design HashMap - LeetCode](https://leetcode.com/problems/design-hashmap/) - Implement one from scratch.

## Related Topics

- [arrays.md](arrays.md)
- [strings.md](strings.md)
- [linked_lists.md](linked_lists.md)
- [dynamic_programming.md](dynamic_programming.md)
- [bit_manipulation.md](bit_manipulation.md)
- [heaps.md](heaps.md)
- [sliding_window_two_pointers.md](sliding_window_two_pointers.md)
- [sorting_searching.md](sorting_searching.md)
- [trees.md](trees.md)

*Generated by job-prep-cli on 2026-08-05.*
