---
title: "Maximum Width of Binary Tree"
source: https://www.hellointerview.com/learn/code/breadth-first-search/maximum-width-of-binary-tree
course: code
scraped: 2026-09-12
---

# Maximum Width of Binary Tree

Given the root of a binary tree, write a function to find its maximum width. Each level of the binary tree has a width, which is the number of nodes between the leftmost and rightmost nodes at that level, including the null nodes between them. The function should return the maximum width of the binary tree.

**Example 1**:

Input:

```python
[4, 2, 7, 1, null, null, 9]
```

Output: 4

**Example 2**:

Input:

```python
[4, 2, 7, 1]
```

Output: 2

The third level only has one node, which means the width of that level is one.

**Example 3**:

Input:

```python
[4,2,7,1,null,6,9,7,null,null,1,1,null]
```

Output: 7

### Explanation

Since width is something that is calculated at each level of the binary tree, we should recognize that a [level-order](https://www.hellointerview.com/learn/code/breadth-first-search/fundamentals#processing-levels) breadth-first traversal of the binary tree is the most straightforward way to solve this problem. If we calculate the width at each level, then the max width is just the largest of those values.

#### Calculating Width

Let's now breakdown how to calculate the width at each level of the binary tree. The width at each level is the number of nodes between the right-most and left-most nodes at that level.

#### Position of Nodes

In order to calculate the width at each level, we need to assign each node a "position" value, which represents the position of the node at that level (starting at 0). The diagram below labels the positions of each node in a binary tree:

The key insight here is that if we know the position of our node, then we can also calculate the position of both of our children. If our position is p, then our left child's position is 2 * p + 1 and our right child's position is 2 * p + 2:

With this in mind, we can extend BFS to also keep track of each node's position. Each time we add a node to the queue, we'll also add its position. Then, each time we pop a node from the queue, we'll have its position, which we can use to calculate the positions of its children, which get added to the queue.

Then, the width at each level is the position of the node minus the position of the leftmost node plus one. The rightmost node is the last node in the queue at each level, and the leftmost node is the first node in the queue at each level.

```
class Solution:
    def maxWidth(self, root: TreeNode) -> List[int]:
        if not root:
            return 0

        # enqueue the root node with position 0
        queue = deque([(root, 0)])
        max_ = 0

        while queue:
            level_size = len(queue)

            # leftPos is the position of the leftmost node at the current level
            _, leftPos = queue[0]
            rightPos = -1

            for i in range(level_size):
                node, pos = queue.popleft()

                # update rightPos to the position of the rightmost node
                # when we reach the last node in the level
                if i == level_size - 1:
                    rightPos = pos

                # add the children to the queue with their positions
                if node.left:
                    queue.append((node.left, 2 * pos + 1))
                if node.right:
                    queue.append((node.right, 2 * pos + 2))
            
            # rightPos - leftPos + 1 is the width of the current level 
            max_ = max(max_, rightPos - leftPos + 1)

        return max_
```

Time Complexity: O(N) where `N` is the number of nodes in the tree. We visit each node exactly once, and each node, we perform a constant amount of work.

Space Complexity: O(N) In the worst case, the BFS queue will contain `N / 2` nodes at the last level of the tree, so the space complexity is `O(N)`.
