# Binary Trees & BSTs — Frequently Asked Interview Questions

> The most-tested topic after arrays/strings/linked lists. Trees dominate the "medium" band: traversals, LCA, validate BST, views. Every solution in Python, complexities stated unprompted, follow-ups included — same format as `06-linked-lists.md`.

---

## Table of Contents
1. [The Basics (terminology + node)](#1-the-basics)
2. [Traversals — the foundation of everything](#2-traversals)
3. [Classic Subtree-Recursion Questions](#3-classic-recursion)
4. [The Big 4 — asked everywhere](#4-the-big-4)
5. [BST-Specific Family](#5-bst-family)
6. [Construction & Serialization](#6-construction)
7. [Views & Level-Order Family](#7-views-level-order)
8. [Advanced / Follow-up Traps](#8-advanced)
9. [Rapid-Fire Fact Sheet](#9-rapid-fire)
10. [Patterns Cheat Table](#10-patterns)

---

## 1. The Basics

### Node definition (write from memory)

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right
```

### Terminology — get these EXACTLY right (they probe)

```
        1            ← root (depth 0)
       / \
      2   3          ← depth 1
     / \    \
    4   5    6        ← depth 2; 4,5,6 are leaves
   /
  7                   ← depth 3 (leaf)
```

| Term | Definition | In the diagram |
|---|---|---|
| **Depth of node** | edges from **root down** to the node | node 7 → depth 3 |
| **Height of node** | edges from node down to its **deepest leaf** | node 2 → height 2 |
| **Height of tree** | height of root | 3 |
| **Level** | all nodes at the same depth | {4,5,6} = one level |
| **Leaf** | node with no children | 4, 5, 6, 7 |
| **Ancestor/Descendant** | on the path to/from the root | 1 and 2 are ancestors of 7 |

⚠️ **Height vs depth trap:** same edges, opposite direction — depth measures *from the root*, height measures *to the deepest leaf*. Some books count nodes instead of edges — say which convention you're using.

### Tree types (draw each on demand)

```
Full:      every node has 0 or 2 children     Complete:  all levels full except possibly
   •                                                    the last, filled left→right
  / \                                                      •
 •   •                                                   / \
                                                        •   •
Perfect:  all internal nodes have 2 children,   Balanced:  height-balanced (AVL rule:
all leaves same level            every node's subtree heights differ ≤ 1)
   •       Degenerate: each node has one child → a linked list (height = n−1)
  / \
 •   •
```

**Counting facts (know cold):** a perfect tree of height h (edges) has **2^(h+1) − 1** nodes; a complete tree with n nodes has height **⌊log₂ n⌋**; in any binary tree **(#leaves) = (#2-child nodes) + 1**.

### Binary Tree vs Binary Search Tree (the first "theory" question)

- **Binary tree:** each node ≤ 2 children — no ordering rule.
- **BST:** for *every* node, **all** left-subtree values < node < **all** right-subtree values.
- Consequences: BST **inorder traversal = sorted ascending** (THE property — half of BST questions hang off it). Search/insert/delete **O(h)** — O(log n) if balanced, **O(n)** if degenerate. Balanced variants: **AVL** (strict heights), **Red-Black** (looser, what `std::map`/`TreeMap` use).

---

## 2. Traversals

> 4 orders. Recursive versions are trivial — **the iterative versions are what they actually test.**

### Inorder (Left → Root → Right)

```python
def inorder(root):
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)
```

```python
def inorder_iter(root):                 # THE version to memorize
    out, stack, curr = [], [], root
    while curr or stack:
        while curr:                     # dive left, saving the path
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()              # visit leftmost unvisited
        out.append(curr.val)
        curr = curr.right               # then its right subtree
    return out
```

### Preorder (Root → Left → Right)

```python
def preorder_iter(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node:
            out.append(node.val)
            stack.append(node.right)    # right pushed FIRST
            stack.append(node.left)     # so left is processed first
    return out
```

### Postorder (Left → Right → Root)

```python
def postorder_iter(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node:
            out.append(node.val)
            stack.append(node.left)     # root-right-left reversed trick
            stack.append(node.right)
    return out[::-1]                    # reverse at the end
```
(Say the trick: *postorder = reverse of modified preorder (root→right→left)* — that's the clean O(n) iterative version.)

### Level order (BFS — queue, not stack)

```python
from collections import deque
def level_order(root):
    if not root: return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):         # process exactly ONE level
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out
```

**The one-liner they grade:** *"DFS flavors use a stack/recursion, BFS uses a queue; the `for _ in range(len(q))` line is how you slice BFS into levels — every 'view' question is built on it."*

**Follow-ups:** inorder without recursion → Morris traversal (O(1) space, threads through the tree — know the name); zigzag → §7.

---

## 3. Classic Recursion

> The pattern: solve(left), solve(right), combine. ~60% of easy tree questions are this template.

### Q1. Max depth / height

```python
def max_depth(root):
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
O(n) time, O(h) stack.

### Q2. Min depth ⚠️ (the trap version)

```python
def min_depth(root):
    if not root: return 0
    if not root.left:  return 1 + min_depth(root.right)   # must go down the
    if not root.right: return 1 + min_depth(root.left)    # EXISTING child
    return 1 + min(min_depth(root.left), min_depth(root.right))
```
**The trap:** a node with only one child — min isn't 1, you must continue through the existing child to an actual *leaf*. Say this out loud; it's the whole question.

### Q3. Count nodes / count leaves

```python
def count_nodes(root):
    return 0 if not root else 1 + count_nodes(root.left) + count_nodes(root.right)

def count_leaves(root):
    if not root: return 0
    if not root.left and not root.right: return 1
    return count_leaves(root.left) + count_leaves(root.right)
```

### Q4. Invert / mirror a binary tree ⭐ (the famous "Google fired him" question)

```python
def invert(root):
    if not root: return None
    root.left, root.right = invert(root.right), invert(root.left)
    return root
```
O(n) time, O(h) space. One swap + two recursive calls — that's the whole thing; interviewers watch for panic.

### Q5. Same tree / Subtree of another tree

```python
def is_same(p, q):
    if not p and not q: return True
    if not p or not q:  return False
    return p.val == q.val and is_same(p.left, q.left) and is_same(p.right, q.right)

def is_subtree(root, sub):
    if not sub: return True
    if not root: return False
    return is_same(root, sub) or is_subtree(root.left, sub) or is_subtree(root.right, sub)
```
Subtree: O(n·m) naive; say the serialization/hash trick or KMP-on-serializations gets O(n+m) — know it exists.

### Q6. Sum of all nodes / root-to-leaf path sum

```python
def has_path_sum(root, target):          # root-to-leaf sum == target
    if not root: return False
    target -= root.val
    if not root.left and not root.right: # must END at a leaf
        return target == 0
    return has_path_sum(root.left, target) or has_path_sum(root.right, target)
```

---

## 4. The Big 4

### Q7. Lowest Common Ancestor (binary tree) ⭐

```python
def lca(root, p, q):
    if not root or root is p or root is q:
        return root
    left  = lca(root.left, p, q)
    right = lca(root.right, p, q)
    if left and right:
        return root          # p and q split here → this IS the LCA
    return left or right     # both on one side → answer bubbles up
```
O(n) time. **Say the logic:** *"I return the first node found (or None). If p and q land on different sides of a node, that node is the LCA. If one of them IS an ancestor of the other, the ancestor is returned."*

**Follow-up — LCA in a BST (must be O(h)):**

```python
def lca_bst(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left                  # both left
        elif p.val > root.val and q.val > root.val:
            root = root.right                 # both right
        else:
            return root                       # split point (or equal) = LCA
```
No recursion needed — the BST ordering *is* the search. If they say "with parent pointers" → walk up collecting ancestors / or find depths and climb level-by-level.

### Q8. Validate BST ⭐ (the classic trap)

```python
def is_bst(root, lo=float('-inf'), hi=float('inf')):
    if not root: return True
    if not (lo < root.val < hi):
        return False
    return is_bst(root.left, lo, root.val) and is_bst(root.right, root.val, hi)
```

**THE trap (they set it deliberately):** checking only `left.val < node < right.val` is WRONG — a grandchild can violate a grandparent's bound:

```
      10
     /  \
    5    15
        /  \
       6    20     ← 6 < 15 locally, but 6 must be > 10 globally → INVALID
```
Pass down (min, max) bounds; left subtree inherits (lo, node.val), right inherits (node.val, hi).

**Alternative answer they also like:** inorder traversal must be strictly ascending:

```python
def is_bst_inorder(root):
    prev = None
    stack, curr = [], root
    while curr or stack:
        while curr:
            stack.append(curr); curr = curr.left
        curr = stack.pop()
        if prev is not None and curr.val <= prev:
            return False
        prev = curr.val
        curr = curr.right
    return True
```

### Q9. Diameter of binary tree ⭐

```python
def diameter(root):
    best = 0
    def depth(node):
        nonlocal best
        if not node: return 0
        l, r = depth(node.left), depth(node.right)
        best = max(best, l + r)      # path THROUGH this node
        return max(l, r) + 1         # height contribution upward
    depth(root)
    return best                      # count of EDGES (say it)
```
O(n) — single DFS computing height while tracking the best `l + r`. **Follow-ups:** path in *nodes* → `l + r + 1`; diameter of an N-ary tree → same, take top-2 children heights.

### Q10. Balanced binary tree check

```python
def is_balanced(root):
    def height(node):
        if not node: return 0
        l, r = height(node.left), height(node.right)
        if l == -1 or r == -1 or abs(l - r) > 1:
            return -1                # -1 propagates "already unbalanced"
        return max(l, r) + 1
    return height(root) != -1
```
O(n) — the naive version recomputes heights (O(n²)); returning **−1 as an error flag** short-circuits. Mentioning that distinction is the senior move.

---

## 5. BST Family

### Q11. Search + Insert in BST

```python
def search(root, val):
    while root and root.val != val:
        root = root.left if val < root.val else root.right
    return root

def insert(root, val):
    if not root: return TreeNode(val)
    if val < root.val: root.left  = insert(root.left, val)
    else:              root.right = insert(root.right, val)
    return root
```
O(h) — O(log n) balanced, O(n) skewed. Say that.

### Q12. Delete a node in BST ⭐ (3 cases — say them BEFORE coding)

```python
def delete_node(root, key):
    if not root: return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        # Case 1 & 2: zero or one child → splice the child up
        if not root.left:  return root.right
        if not root.right: return root.left
        # Case 3: two children → replace with inorder SUCCESSOR
        succ = root.right
        while succ.left:
            succ = succ.left
        root.val = succ.val
        root.right = delete_node(root.right, succ.val)
    return root
```
**Say:** *"two children → copy the inorder successor (leftmost of right subtree) into the node, then delete the successor — it has at most one child, so it reduces to cases 1–2."* Predecessor (rightmost of left subtree) works identically.

### Q13. Kth smallest in BST ⭐

```python
def kth_smallest(root, k):
    stack, curr = [], root
    while curr or stack:
        while curr:
            stack.append(curr); curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
```
**The insight to say:** *"inorder of a BST is sorted, so 'kth smallest' = 'stop at the kth inorder node'."* O(h + k). **Follow-up:** kth largest → same, inorder reversed (right first). If the tree is modified often → augment nodes with subtree-size counts.

### Q14. Inorder successor of a node in BST

```python
def successor(root, p):
    succ = None
    while root:
        if p.val < root.val:
            succ = root       # root is bigger → candidate; go left for closer
            root = root.left
        else:
            root = root.right
    return succ
```
O(h), O(1) space. If p has a right subtree → successor is its leftmost node instead.

### Q15. Floor and Ceil in BST

```python
def floor_bst(root, key):            # largest value ≤ key
    best = -1
    while root:
        if root.val == key: return root.val
        if root.val < key:
            best = root.val          # candidate; try bigger
            root = root.right
        else:
            root = root.left
    return best
```
(Ceil is the mirror image.) Same skeleton as BST search — good "explain while coding" question.

### Q16. Range sum in BST (prune with the ordering!)

```python
def range_sum(root, lo, hi):
    if not root: return 0
    if root.val < lo:
        return range_sum(root.right, lo, hi)   # whole left subtree is too small
    if root.val > hi:
        return range_sum(root.left, lo, hi)    # whole right subtree too big
    return (root.val
            + range_sum(root.left, lo, hi)
            + range_sum(root.right, lo, hi))
```
The two prunes are the point — plain DFS visits everything; BST bounds let you skip subtrees.

---

## 6. Construction

### Q17. Build tree from PREORDER + INORDER ⭐

```python
def build_tree(preorder, inorder):
    idx = {v: i for i, v in enumerate(inorder)}   # O(1) root lookup
    pre = [0]                                      # mutable index
    def helper(lo, hi):
        if lo > hi: return None
        root = TreeNode(preorder[pre[0]])
        mid = idx[root.val]
        pre[0] += 1
        root.left  = helper(lo, mid - 1)           # left FIRST — preorder
        root.right = helper(mid + 1, hi)
        return root
    return helper(0, len(inorder) - 1)
```
**Explain:** preorder's first element is always the root → find it in inorder → everything left of it = left subtree, right = right subtree → recurse. The hash map avoids O(n) `inorder.index()` per call (the O(n²) trap). **Follow-ups:** inorder+postorder → same, but take postorder from the *end* and build right first; preorder+postorder → ambiguous for single-child chains (say that — it's why this combo isn't asked).

### Q18. Sorted array → height-balanced BST

```python
def sorted_array_to_bst(nums):
    if not nums: return None
    mid = len(nums) // 2
    root = TreeNode(nums[mid])
    root.left  = sorted_array_to_bst(nums[:mid])
    root.right = sorted_array_to_bst(nums[mid+1:])
    return root
```
Pick the middle as root (keeps heights within 1). O(n). Linked-list input → slow/fast to find middle first.

### Q19. Serialize and deserialize a binary tree ⭐

```python
def serialize(root):
    out = []
    def dfs(node):
        if not node:
            out.append("#")            # marker for null
            return
        out.append(str(node.val))
        dfs(node.left)                 # preorder with nulls
        dfs(node.right)
    dfs(root)
    return ",".join(out)

def deserialize(data):
    vals = iter(data.split(","))
    def dfs():
        v = next(vals)
        if v == "#": return None
        node = TreeNode(int(v))
        node.left, node.right = dfs(), dfs()
        return node
    return dfs()
```
Key point: **markers ("#") are what make one traversal sufficient** — preorder alone is ambiguous without them. Level-order version also acceptable. Use-cases: persisting trees, network transfer, dedup.

---

## 7. Views & Level-Order

> All of these = BFS with `for _ in range(len(q))` + bookkeeping. Spot the family, code fast.

### Q20. Left view / Right view

```python
def left_view(root):                     # HSBC asked this (first node per level)
    if not root: return []
    out, q = [], deque([root])
    while q:
        for i in range(len(q)):
            node = q.popleft()
            if i == 0: out.append(node.val)      # left view
            # if i == len(q) - 1 captured BEFORE the loop → right view
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
    return out
```
Right view: take the **last** node of each level (grab `level_len` before the loop, check `i == level_len - 1`). DFS alternative: track `max_depth` seen, emit when you first reach a deeper level.

### Q21. Zigzag (spiral) level order

```python
def zigzag(root):
    if not root: return []
    out, q, ltr = [], deque([root]), True
    while q:
        level = [n.val for n in q]
        out.append(level if ltr else level[::-1])
        ltr = not ltr
        for _ in range(len(q)):
            n = q.popleft()
            if n.left:  q.append(n.left)
            if n.right: q.append(n.right)
    return out
```
(Collect normally, reverse alternate levels — simpler and just as valid as the two-stack approach. Mention the two-stack version exists.)

### Q22. Top view / Bottom view (column bookkeeping)

```python
def top_view(root):
    if not root: return []
    col_of = {root: 0}
    q = deque([root])
    first_in_col = {}                     # col → val
    while q:
        node = q.popleft()
        c = col_of[node]
        if c not in first_in_col:         # FIRST node per column = top view
            first_in_col[c] = node.val
        for child, dc in ((node.left, -1), (node.right, +1)):
            if child:
                col_of[child] = c + dc
                q.append(child)
    return [first_in_col[c] for c in sorted(first_in_col)]
```
Bottom view: same, but **overwrite unconditionally** (last node per column wins). Tie-breaking in modern versions sorts by depth too — mention if pushed.

### Q23. Vertical order traversal

Same column BFS as Q22, but `cols[c].append(...)` for ALL nodes, then sort columns (and by depth within a column per LeetCode 987). O(n log n) for the sort.

### Q24. Boundary traversal

= left edge (top→down, excluding leaves) + all leaves (left→right) + right edge (bottom→up, excluding leaves, reversed). Three helpers, careful to exclude duplicates at corners. O(n). They ask it to test *carefulness*, not cleverness — narrate the three pieces.

### Q25. Populating next-right pointers (perfect tree, O(1) space)

```python
def connect(root):
    if not root: return None
    leftmost = root
    while leftmost.left:                  # level below already linked
        head = leftmost
        while head:
            head.left.next = head.right                 # within node
            if head.next:
                head.right.next = head.next.left        # across nodes
            head = head.next
        leftmost = leftmost.left
    return root
```
**The insight:** use the `next` pointers you've ALREADY built to traverse the current level — no queue. For a general (non-perfect) tree, fall back to BFS with a sentinel/dummy between levels.

---

## 8. Advanced

### Q26. Maximum path sum (any node → any node) ⭐

```python
def max_path_sum(root):
    best = float('-inf')
    def gain(node):
        nonlocal best
        if not node: return 0
        l = max(gain(node.left), 0)     # negative branch? drop it
        r = max(gain(node.right), 0)
        best = max(best, node.val + l + r)      # path bends through node
        return node.val + max(l, r)             # but only ONE leg goes up
    gain(root)
    return best
```
**The two lines to explain:** a path through `node` uses BOTH children (`l + r`), but the value returned upward can use at most ONE leg (`max(l, r)`) — otherwise the path would fork. Negative subtrees are clipped to 0. O(n).

### Q27. Count nodes in a COMPLETE tree better than O(n) ⭐

```python
def count_nodes(root):
    def lheight(n):
        h = 0
        while n: h, n = h + 1, n.left
        return h
    def rheight(n):
        h = 0
        while n: h, n = h + 1, n.right
        return h
    if not root: return 0
    l, r = lheight(root), rheight(root)
    if l == r:
        return 2**l - 1                # subtree is PERFECT → formula
    return 1 + count_nodes(root.left) + count_nodes(root.right)
```
O(log²n): at each level, one of the two height checks proves one side perfect. Great "thinking" question — say *"a complete tree always has one perfectly-full side."*

### Q28. Flatten binary tree to linked list (preorder, in place)

```python
def flatten(root):
    curr = root
    while curr:
        if curr.left:
            pred = curr.left                 # rightmost node of left subtree
            while pred.right:
                pred = pred.right
            pred.right = curr.right          # hang old right off it
            curr.right = curr.left           # move left to right
            curr.left = None
        curr = curr.right
```
O(n) time, **O(1) space** (Morris-style). Nice bridge from the LL file — mention preorder order is preserved.

### Q29. Merge two binary trees

`new.val = a.val + b.val` where either exists; recurse on both sides. O(n) — trivial once you say "simultaneous DFS like is_same, but summing."

### Q30. Recover a BST (two nodes swapped)

Inorder traverse; a sorted sequence violated in exactly one spot → the two offending nodes swap values. Track `first`, `second`, `prev` during inorder; if a second violation appears, `second = prev`. O(n) time, O(h) space. (Morris → O(1) space, name it.)

### Q31. Trick one-liners (answer in a breath)

- **"Binary tree vs binary search tree?"** → ordering property; BST inorder = sorted.
- **"How many BSTs with n nodes?"** → Catalan number Cₙ (n=3 → 5 shapes). Know the name.
- **"DFS vs BFS — when?"** → BFS: level/closest (views, min depth, shortest path). DFS: paths/structure (LCA, path sum, serialize). Space: BFS O(width), DFS O(height).
- **"Recursion depth risk?"** → skewed tree of 10⁵ nodes blows Python's stack; offer iterative versions.
- **"AVL vs Red-Black?"** → both balanced BSTs; AVL stricter lookup-friendly, RB looser (fewer rotations) — used in `TreeMap`/`std::map`.
- **"Can inorder + preorder rebuild ANY binary tree?"** → yes (unique values); inorder + postorder yes; preorder + postorder **no**.

---

## 9. Rapid-Fire Fact Sheet (night before)

| Question | Answer |
|---|---|
| BST inorder traversal | **Sorted ascending** — THE BST property |
| Validate BST | Pass (min,max) bounds down; checking only direct children is WRONG |
| LCA binary tree | DFS returning matches; split node = LCA — O(n) |
| LCA BST | Value comparison walk — O(h), no recursion |
| Traversal complexities | All O(n) time; recursive O(h) space; Morris O(1) |
| DFS vs BFS | Stack/recursion vs queue |
| Level slicing in BFS | `for _ in range(len(q))` — the views' building block |
| Perfect tree node count | 2^(h+1) − 1; complete tree height = ⌊log₂ n⌋ |
| Leaves relation | #leaves = #two-child-nodes + 1 |
| BST search/insert/delete | O(h): O(log n) balanced, O(n) skewed |
| BST delete, 2 children | Replace with inorder **successor**, then delete it |
| Kth smallest BST | Stop at kth inorder node — O(h + k) |
| Height vs depth | Depth = from root down; height = to deepest leaf |
| Diameter = ? | max over nodes of (leftH + rightH) — in EDGES |
| Balanced check fast | Height DFS returning −1 as "unbalanced" flag — O(n) |
| Build from traversals | preorder+inorder or inorder+postorder; preorder+postorder ambiguous |
| Serializing with one traversal | Needs "#" null markers |
| Max path sum | Both legs at node, ONE leg upward; clip negatives |
| Count complete tree | Perfect-side formula trick — O(log² n) |
| Zigzag / views | BFS + reverse alternating / first-or-last per level / per column |

---

## 10. Patterns Cheat Table

| Pattern | Recognize when you see... | Problems |
|---|---|---|
| **Subtree DFS + global best** | "longest/maximum path", "diameter", "balanced" — answer spans nodes but you return heights | Q9, Q10, Q26 |
| **Simultaneous two-tree DFS** | "same", "symmetric", "subtree", "merge" | Q5, Q29 |
| **BFS level-slicing** | "level", "view", "zigzag", "next pointer", "min depth" | Q20–Q25 |
| **BST inorder = sorted** | "kth smallest", "validate", "range", "recover" | Q8, Q13, Q16, Q30 |
| **Root + recurse on halves** | "build tree", "sorted array to BST" | Q17, Q18 |
| **Column/level bookkeeping** | "top/bottom/vertical view" | Q22–Q23 |
| **Bounds passing** | validate BST — (lo, hi) down the recursion | Q8 |

**The 3 habits graders look for:**
1. **Name the traversal before coding** — "this needs level-order" / "BST → think inorder."
2. **State the complexity + skew caveat** — "O(h), which is O(log n) balanced but O(n) worst."
3. **Volunteer the trap** — validate-BST bounds, min-depth single child, diameter in edges. Saying the trap unprompted is what separates prepared from lucky.

Good luck — if you can whiteboard **inorder-iterative, LCA, validate-BST, and one view question** back-to-back, you're covered for 90% of tree interviews.
