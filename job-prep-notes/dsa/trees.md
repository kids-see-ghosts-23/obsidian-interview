# Trees

## Table of Contents

- [Core concepts — the family tree analogy](#core-concepts--the-family-tree-analogy)
- [The recursion template (memorize this)](#the-recursion-template-memorize-this)
- [Binary search trees and balanced trees](#binary-search-trees-and-balanced-trees)
- [Lowest common ancestor (walkthrough)](#lowest-common-ancestor-walkthrough)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Trees are a top interview topic for 15-20 LPA roles at Amazon, Google and Flipkart. Master traversals, BST properties and the recursive mindset, then layer on balanced trees, segment trees and Fenwick trees for the harder rounds. The good news: a tree is just a [graph](graphs.md) with no cycles and one root, and most tree problems are 15 lines of recursion once you internalize the template.

## Core concepts — the family tree analogy

Think of an org chart: one CEO (the root), who has managers (children), who have employees (their children). Everyone except the CEO has exactly one boss (parent). That is a tree. A binary tree just limits every node to at most two children (left and right).

- **Root**: the top node, no parent.
- **Leaf**: a node with no children.
- **Height/depth**: number of edges from root to the deepest leaf.
- **Balanced**: height stays close to O(log n); skewed trees (every node has one child) have height O(n).

Depth-first vs breadth-first orderings are the foundation of many problems:

- **Inorder**: left, node, right - gives sorted order for a BST.
- **Preorder**: node, left, right - useful for serialization (root first).
- **Postorder**: left, right, node - used for deletion and bottom-up computation.
- **Level order (BFS)**: process by depth, using a [queue](stacks_queues.md).

```python
def inorder(root, out):
    if not root:
        return
    inorder(root.left, out)
    out.append(root.val)
    inorder(root.right, out)

def level_order(root):
    if not root:
        return []
    result, queue = [], [root]
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.pop(0)
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
```

## The recursion template (memorize this)

Almost every tree problem is: handle the null case, solve the children, combine the answers.

```python
def solve(root):
    if not root:                    # 1. base case: null node
        return BASE_VALUE
    left = solve(root.left)         # 2. ask the children
    right = solve(root.right)
    return combine(root, left, right)  # 3. combine
```

Examples of BASE_VALUE and combine: height -> 0 and `1 + max(l, r)`; count nodes -> 0 and `1 + l + r`; max depth of a path -> 0 and `1 + max(l, r)`. Say "the null case first" out loud — interviewers love structure.

## Binary search trees and balanced trees

- **BST invariant**: all left subtree values < node < all right subtree values. Search, insert, delete are O(h); balanced h = O(log n). Compare with [binary search](binary_search.md) — a BST is binary search made dynamic (insert/delete friendly).
- **Validate a BST**: keep min/max bounds during DFS. A classic trap: checking only immediate children is wrong — `[5,4,6,null,null,3,7]` has 3 in the right subtree of 5, violating the invariant even though each local check passes.
- **AVL tree**: height-balanced within a factor of 1; rotations (LL, RR, LR, RL) restore balance after insert/delete.
- **Red-black tree**: relaxed balancing, fewer rotations; used by Java TreeMap and C++ std::map.
- **Segment tree**: answers range queries (sum, min, max) with point updates in O(log n); the array is stored as a complete binary tree.
- **Fenwick tree (BIT)**: prefix-sum queries and point updates in O(log n), more compact than a segment tree. Databases build indexes on the same idea — see [DBMS internals](../core_cs/dbms_internals.md).

## Lowest common ancestor (walkthrough)

Find the deepest node that is an ancestor of both p and q in a binary tree.

Idea: if the root itself is p or q, the answer is the root (it is an ancestor of the other, or of itself). Otherwise search both subtrees. If both sides return a node, the root is the LCA. If only one side returns, that returned node is the LCA.

```python
def lowest_common_ancestor(root, p, q):
    if not root or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root          # p in one subtree, q in the other
    return left or right
```

Dry run on a tree with root 3, p=5 (in left), q=1 (in right): left returns 5, right returns 1, both non-null -> root 3 is the answer. If q were inside p's subtree, the recursion would return p itself — correct, since p is an ancestor of q.

## Common Interview Questions

- Validate a BST - keep min/max bounds during DFS.
- Lowest common ancestor (LCA) of two nodes.
- Diameter of a binary tree - max distance between any two nodes (combine left+right heights at each node).
- Level-order, zigzag and boundary traversal.
- Serialize and deserialize a tree - preorder with null markers.
- Convert sorted array to a balanced BST - recursive mid-point split.
- Top view / bottom view - BFS with horizontal distances (a [hash table](hash_tables.md) keeps the first/last node per column).
- Path sum / root-to-leaf paths - DFS carrying a running sum, close to [backtracking](recursion_backtracking.md).
- Count complete tree nodes, invert a tree, subtree of another tree.

## Common mistakes beginners make

- Forgetting the null base case and crashing on leaf nodes.
- Checking only local BST constraints instead of min/max bounds.
- Using O(n) queue pops (`pop(0)`) in Python — use `collections.deque`.
- Assuming a tree is balanced: height is O(n) for skewed trees; never claim log n without balancing.
- Iterating a tree in order but expecting sorted output from a non-BST.

## Quick revision summary

- Tree = connected acyclic graph; binary tree = at most 2 children.
- Recursion template: null case -> ask children -> combine.
- Inorder of a BST is sorted; BST search/insert/delete is O(h).
- Segment/Fenwick trees answer range queries in O(log n).

## Tips and Edge Cases

- Most tree problems are recursive; state the base case (null node) first.
- Watch for skewed trees: "balanced BST" from a sorted array needs mid-point recursion, not linear insertion.
- For LCA, decide between the recursive two-path approach and parent-pointer approach.
- Tree height is O(n) for skewed trees; never assume log n without balancing.

## Further Reading

- [Binary Tree Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/binary-tree-data-structure/) - Full reference with traversals.
- [Binary Search Tree - Wikipedia](https://en.wikipedia.org/wiki/Binary_search_tree) - Invariants and operations.
- [Lowest Common Ancestor - LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) - Classic problem.
- [Segment Tree - GeeksforGeeks](https://www.geeksforgeeks.org/segment-tree-data-structure/) - Range-query structure.

## Related Topics

- [graphs.md](graphs.md)
- [recursion_backtracking.md](recursion_backtracking.md)
- [dynamic_programming.md](dynamic_programming.md)
- [binary_search.md](binary_search.md)
- [trie.md](trie.md)

*Generated by job-prep-cli on 2026-08-05.*
