# Trees

Trees are a top interview topic for 15-20 LPA roles at Amazon, Google and Flipkart. Master traversals, BST properties and the recursive mindset, then layer on balanced trees, segment trees and Fenwick trees for the harder rounds.

## Core concepts

A tree is an acyclic connected graph with a root. A binary tree has at most two children per node. Depth-first vs breadth-first orderings are the foundation of many problems.

- **Inorder**: left, node, right - gives sorted order for a BST.
- **Preorder**: node, left, right - useful for serialization (root first).
- **Postorder**: left, right, node - used for delete, and bottom-up computation.
- **Level order (BFS)**: process by depth, using a queue.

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

## Binary search trees and balanced trees

- **BST invariant**: all left subtree values < node < all right subtree values. Search, insert, delete are O(h); balanced h = O(log n).
- **AVL tree**: height-balanced within a factor of 1; rotations (LL, RR, LR, RL) restore balance after insert/delete.
- **Red-black tree**: relaxed balancing, fewer rotations; used by Java TreeMap and C++ std::map.
- **Segment tree**: answers range queries (sum, min, max) with point updates in O(log n); array stored as a complete binary tree.
- **Fenwick tree (BIT)**: prefix-sum queries and point updates in O(log n), more compact than a segment tree.

## Common interview questions

- Validate a BST - keep min/max bounds during DFS.
- Lowest common ancestor (LCA) of two nodes.
- Diameter of a binary tree - max distance between any two nodes.
- Level-order, zigzag and boundary traversal.
- Serialize and deserialize a tree - preorder with null markers.
- Convert sorted array to a balanced BST - recursive mid-point split.
- Top view / bottom view - BFS with horizontal distances.

## Tips and edge cases

- Most tree problems are recursive; state the base case (null node) first.
- Watch for skewed trees: "balanced BST" from a sorted array needs mid-point recursion, not linear insertion.
- For LCA, decide between the recursive two-path approach and parent-pointer approach.
- Tree height is O(n) for skewed trees; never assume log n without balancing.

## Further Reading

- [Binary Tree Data Structure - GeeksforGeeks](https://www.geeksforgeeks.org/binary-tree-data-structure/) - Full reference with traversals.
- [Binary Search Tree - Wikipedia](https://en.wikipedia.org/wiki/Binary_search_tree) - Invariants and operations.
- [Lowest Common Ancestor - LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) - Classic problem.
- [Segment Tree - GeeksforGeeks](https://www.geeksforgeeks.org/segment-tree-data-structure/) - Range-query structure.
