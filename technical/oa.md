---
share_link: https://share.note.sx/j71uwxzj#jf5BWwvLhF1EgrcuQZ6JFGfVbc1W+Nzc+5qRApkFAHM
share_updated: 2026-09-04T00:22:02+05:30
---
# OA Cheat Sheet

> A concise reference covering Arrays, Strings, Binary Search, Stacks, Linked Lists, Trees, Graphs, DP, OOP, SQL, Math & Aptitude.

---

## Table of Contents

- [Arrays, Strings & Two Pointers](#arrays-strings--two-pointers)
- [Binary Search](#binary-search)
- [Stacks, Queues & Linked Lists](#stacks-queues--linked-lists)
- [Trees & Graphs](#trees--graphs)
- [Dynamic Programming](#dynamic-programming)
- [OOP, SQL & DBMS](#oop-sql--dbms)
- [Computer Networks](#computer-networks)
- [Operating Systems](#operating-systems)
- [Quick Reference Cheat Sheets](#quick-reference-cheat-sheets)

---

# Arrays, Strings & Two Pointers

---

## Arrays — Fundamentals

An array stores elements in **contiguous memory**. This means:
- Access by index is **O(1)** — it's just arithmetic: `address = base + index × size`
- Insert/delete in the middle is **O(n)** — everything shifts
- Python lists are **dynamic arrays** — they double in capacity when full, so `append` is **O(1) amortized**

**Key patterns :**
1. Two Pointers
2. Sliding Window
3. Kadane's Algorithm (max subarray sum)
4. Prefix Sums

---

## Two Pointer Technique

**When to use:** The array is sorted, or you need to find a pair/triplet that satisfies a condition.

**Idea:** Instead of checking every pair (O(n²)), use two pointers that move toward each other based on a condition.

### Problem: Two Sum (LC #1) — Easy

Given an array `nums` and a `target`, return indices of two numbers that add up to target.

**Approach:** Hash map. For each number, check if `target - num` exists in the map.

```python
def two_sum(nums, target):
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# Example
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```

**Time: O(n), Space: O(n)**

---

### Problem: Container With Most Water (LC #11) — Medium

Given heights `[1,8,6,2,5,4,8,3,7]`, find two lines that together with the x-axis form a container holding the most water.

**Approach:** Two pointers from both ends. Move the pointer pointing to the shorter line inward (the shorter line is the bottleneck — moving it might find a taller one).

```python
def max_area(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        best = max(best, width * h)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best

# Example
print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
```

**Time: O(n), Space: O(1)**

**Why does moving the shorter pointer work?** If you move the taller pointer, the width decreases but the height is still limited by the shorter one — so area can only decrease. But if you move the shorter pointer, the height might increase, potentially giving more area.

---

### Problem: 3Sum (LC #15) — Medium

Find all unique triplets that sum to zero.

**Approach:** Sort the array. Fix one element, then two-pointer on the remaining.

```python
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:  # skip duplicates
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
    return result

# Example
print(three_sum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
```

**Time: O(n²), Space: O(1)** (ignoring output)

---

## Sliding Window

**When to use:** Find a contiguous subarray/substring of length k, or the longest/shortest subarray satisfying a condition.

**Idea:** Maintain a window [left, right] and slide it. Don't recalculate from scratch — add the new element entering the window and remove the old one leaving.

### Problem: Longest Substring Without Repeating Characters (LC #3) — Medium

```python
def length_of_longest_substring(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best

# Example
print(length_of_longest_substring("abcabcbb"))  # 3 ("abc")
```

**Time: O(n), Space: O(min(n, 26))** for ASCII characters.

**Template — fixed-size sliding window:**
```python
def sliding_window_fixed(arr, k):
    window_sum = sum(arr[:k])
    best = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]  # add new, remove old
        best = max(best, window_sum)
    return best
```

---

### Problem: Maximum Subarray (Kadane's Algorithm) (LC #53) — Medium

Find the contiguous subarray with the largest sum.

**Key insight:** At each position, you either extend the previous subarray or start fresh. A subarray is only worth extending if the running sum is positive.

```python
def max_subarray(nums):
    best = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)  # start fresh OR extend
        best = max(best, current)
    return best

# Example
print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6 (subarray [4,-1,2,1])
```

**Time: O(n), Space: O(1)**

---

### Problem: Best Time to Buy and Sell Stock (LC #121) — Easy

```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    return max_profit

# Example
print(max_profit([7, 1, 5, 3, 6, 4]))  # 5 (buy at 1, sell at 6)
```

**Time: O(n), Space: O(1)**

---

## Strings


### Problem: Longest Palindromic Substring (LC #5) — Medium

**Approach:** Expand from center. For each index, expand outward while characters match. Handle both odd-length (single center) and even-length (two centers) palindromes.

```python
def longest_palindrome(s):
    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]  # the palindrome found

    best = ""
    for i in range(len(s)):
        odd = expand(i, i)        # odd-length palindrome
        even = expand(i, i + 1)   # even-length palindrome
        best = max(best, odd, even, key=len)
    return best

# Example
print(longest_palindrome("babad"))  # "bab" or "aba"
```

**Time: O(n²), Space: O(1)**

---

### Problem: Group Anagrams (LC #49) — Medium

**Approach:** Two strings are anagrams if their sorted characters are identical. Use sorted string as key in a hash map.

```python
def group_anagrams(strs):
    groups = {}
    for s in strs:
        key = ''.join(sorted(s))
        groups.setdefault(key, []).append(s)
    return list(groups.values())

# Example
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
# [["eat","tea","ate"],["tan","nat"],["bat"]]
```

**Time: O(n × k log k)** where k = max string length, **Space: O(n × k)**

---

# Binary Search

---

## Binary Search — The Core Idea

Binary search works on a **sorted array** or any **monotonic predicate** (a function that goes from true→false or false→true exactly once). Each step eliminates half the search space.

**Template — standard:**
```python
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

**Template — first/last occurrence:**
```python
def first_occurrence(nums, target):
    low, high = 0, len(nums) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            result = mid
            high = mid - 1   # keep searching LEFT
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result
```

---

## Binary Search on Rotated Arrays

### Problem: Search in Rotated Sorted Array (LC #33) — Medium

Array like `[4,5,6,7,0,1,2]` — sorted but rotated. Find target.

**Key insight:** At any `mid`, one half is always sorted. Check which half is sorted, then decide which half to search.

```python
def search_rotated(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[low] <= nums[mid]:
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1

# Example
print(search_rotated([4,5,6,7,0,1,2], 0))  # 4
```

**Time: O(log n), Space: O(1)**

---

## Binary Search on Answer

When the problem asks for the **minimum possible value** or **maximum possible value** of some parameter, and you can check in O(n) whether a given value works, binary search the answer.

### Problem: Koko Eating Bananas (LC #875) — Medium

Koko has `n` piles of bananas. She eats at speed `k` bananas/hour. She has `h` hours. Find minimum `k` to finish all piles.

```python
import math

def min_eating_speed(piles, h):
    def can_finish(speed):
        return sum(math.ceil(p / speed) for p in piles) <= h

    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if can_finish(mid):
            high = mid        # try slower
        else:
            low = mid + 1     # need to go faster
    return low

# Example
print(min_eating_speed([3, 6, 7, 11], 8))  # 4
```

**Time: O(n × log(max(pile))), Space: O(1)**

---

### Problem: Split Array Largest Sum (LC #410) — Hard

Split array into `m` subarrays, minimize the largest sum among them.

```python
def split_array(nums, m):
    def can_split(max_sum):
        count = 1
        current = 0
        for num in nums:
            current += num
            if current > max_sum:
                count += 1
                current = num
        return count <= m

    low, high = max(nums), sum(nums)
    while low < high:
        mid = (low + high) // 2
        if can_split(mid):
            high = mid
        else:
            low = mid + 1
    return low

# Example
print(split_array([7,2,5,10,8], 2))  # 18
```

---

# Stacks, Queues & Linked Lists

---

## Stack — Core Pattern

Stack = LIFO (Last In, First Out). Used for:
- Matching pairs (parentheses, brackets)
- Next Greater/Smaller Element (monotonic stack)
- Expression evaluation

### Problem: Valid Parentheses (LC #20) — Easy

```python
def is_valid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs.values():   # opening bracket
            stack.append(ch)
        elif ch in pairs:          # closing bracket
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0

# Examples
print(is_valid("()[]{}"))  # True
print(is_valid("(]"))      # False
```

**Time: O(n), Space: O(n)**

---

### Problem: Generate Parentheses (LC #22) — Medium

Generate all valid combinations of `n` pairs of parentheses.

**Approach:** Backtracking. At each step, add `(` if we haven't used all `n`, and add `)` if it won't make the string invalid (i.e., close count < open count).

```python
def generate_parenthesis(n):
    result = []

    def backtrack(path, open_count, close_count):
        if len(path) == 2 * n:
            result.append(''.join(path))
            return
        if open_count < n:
            path.append('(')
            backtrack(path, open_count + 1, close_count)
            path.pop()
        if close_count < open_count:
            path.append(')')
            backtrack(path, open_count, close_count + 1)
            path.pop()

    backtrack([], 0, 0)
    return result

# Example
print(generate_parenthesis(3))
# ["((()))","(()())","(())()","()(())","()()()"]
```

**Time: Catalan number C(n) ≈ 4ⁿ / (n√n), Space: O(n)**

---

## Monotonic Stack — Next Greater Element

A monotonic stack maintains elements in increasing or decreasing order. When a new element breaks the order, pop elements and record answers.

### Problem: Daily Temperatures (LC #739) — Medium

For each day, find how many days until a warmer temperature.

```python
def daily_temperatures(temps):
    result = [0] * len(temps)
    stack = []  # stores indices of days we haven't found a warmer day for

    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            prev_day = stack.pop()
            result[prev_day] = i - prev_day
        stack.append(i)
    return result

# Example
print(daily_temperatures([73,74,75,71,69,72,76,73]))  # [1,1,4,2,1,1,0,0]
```

**Time: O(n), Space: O(n)** — each element pushed and popped at most once.

---

### Problem: Largest Rectangle in Histogram (LC #84) — Hard

```python
def largest_rectangle_area(heights):
    stack = []  # indices of bars in increasing height
    max_area = 0
    heights.append(0)  # sentinel to flush remaining bars

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    heights.pop()  # restore original
    return max_area

# Example
print(largest_rectangle_area([2,1,5,6,2,3]))  # 10
```

**Key idea:** For each bar, find the nearest shorter bar on the left and right. The width is `right_boundary - left_boundary - 1`. The monotonic stack does this in one pass.

---

## Linked Lists — Pointer Manipulation

**Key tricks:**
1. **Dummy head** — eliminates edge cases when modifying the head
2. **Fast & slow pointers** — cycle detection, finding middle
3. **Reversal** — save `next` before overwriting it

### Problem: Reverse Linked List (LC #206) — Easy

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head):
    prev = None
    curr = head
    while curr:
        next_temp = curr.next  # save next
        curr.next = prev       # reverse pointer
        prev = curr            # advance prev
        curr = next_temp       # advance curr
    return prev
```

**Dry run:** `1 -> 2 -> 3 -> None`

| Step | prev | curr | Action |
|------|------|------|--------|
| Start | None | 1 | save next=2, 1→None, prev=1, curr=2 |
| 1 | 1 | 2 | save next=3, 2→1, prev=2, curr=3 |
| 2 | 2 | 3 | save next=None, 3→2, prev=3, curr=None |

Return `prev = 3`. Result: `3 -> 2 -> 1 -> None`.

---

### Problem: Middle of the Linked List (LC #876) — Easy

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

**Time: O(n), Space: O(1)** — fast moves 2x speed, so when it reaches the end, slow is at the middle.

---

### Problem: Detect Cycle (LC #141) — Easy

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```

**Floyd's cycle detection:** If there's a cycle, the fast pointer will eventually "lap" the slow pointer and they'll meet. If no cycle, fast reaches the end.

---

### Problem: LRU Cache (LC #146) — Medium

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # mark as recently used
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # remove oldest

# Example
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))   # 1
cache.put(3, 3)       # evicts key 2
print(cache.get(2))   # -1 (not found)
```

**Why OrderedDict?** It maintains insertion order and supports O(1) `move_to_end` and `popitem`.

---

# Trees & Graphs

---

## Trees — The Recursion Template

Almost every tree problem follows this pattern:
```python
def solve(root):
    if not root:              # base case
        return BASE_VALUE
    left = solve(root.left)   # solve children
    right = solve(root.right)
    return combine(root, left, right)  # combine
```

### Problem: Diameter of Binary Tree (LC #543) — Easy

The diameter is the longest path between any two nodes (path may not pass through root).

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def diameter_of_binary_tree(root):
    best = 0

    def depth(node):
        nonlocal best
        if not node:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, left + right)  # path through this node
        return 1 + max(left, right)

    depth(root)
    return best
```

**Key insight:** At each node, the diameter passing through it is `left_depth + right_depth`. We track the maximum across all nodes.

---

### Problem: Binary Tree Right Side View (LC #199) — Medium

Return the values of nodes visible from the right side (last node at each level).

```python
from collections import deque

def right_side_view(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:  # last node in this level
                result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result
```

---

### Problem: Binary Tree Zigzag Level Order (LC #103) — Medium

```python
from collections import deque

def zigzag_level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    left_to_right = True

    while queue:
        level = deque()
        for _ in range(len(queue)):
            node = queue.popleft()
            if left_to_right:
                level.append(node.val)
            else:
                level.appendleft(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(list(level))
        left_to_right = not left_to_right

    return result
```

---

### Problem: Lowest Common Ancestor (LC #236) — Medium

```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root        # p and q are in different subtrees
    return left or right   # both in one subtree, or neither found
```

**Time: O(n), Space: O(h)** where h = height of tree.

---

## Graphs — BFS and DFS

**BFS** (queue): Shortest path in unweighted graphs, level-order traversal.
**DFS** (stack/recursion): Cycle detection, topological sort, connected components.

### Problem: Number of Islands (LC #200) — Medium

Count connected components of '1's in a grid.

```python
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # mark visited
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)

    return count

# Example
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
print(num_islands(grid))  # 3
```

**Time: O(rows × cols), Space: O(rows × cols)** worst case recursion stack.

---

### Problem: Course Schedule (LC #207) — Medium (Topological Sort)

Can you finish all courses? (Cycle detection in directed graph.)

```python
from collections import deque

def can_finish(numCourses, prerequisites):
    # Build adjacency list and in-degree array
    adj = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses
    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1

    # BFS with in-degree 0 nodes
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    taken = 0

    while queue:
        node = queue.popleft()
        taken += 1
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return taken == numCourses  # all courses taken = no cycle

# Example
print(can_finish(2, [[1,0]]))      # True
print(can_finish(2, [[1,0],[0,1]])) # False (cycle)
```

**Topological sort idea:** Repeatedly remove nodes with no incoming edges. If you can remove all nodes, there's no cycle.

---

### Problem: Clone Graph (LC #133) — Medium

```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors else []

def clone_graph(node):
    if not node:
        return None
    cloned = {}

    def dfs(curr):
        if curr in cloned:
            return cloned[curr]
        copy = Node(curr.val)
        cloned[curr] = copy
        for neighbor in curr.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy

    return dfs(node)
```

---

# Dynamic Programming

---

## DP — Core Idea

DP = **Recursion + Memoization**. Use when:
1. **Overlapping subproblems** — same subproblem computed multiple times
2. **Optimal substructure** — optimal solution builds on optimal sub-solutions

**Two approaches:**
- **Top-down (memoization):** Write recursion, add a cache.
- **Bottom-up (tabulation):** Fill a table iteratively.

---

## Classic DP Problems

### Problem: Climbing Stairs (LC #70) — Easy

```python
def climb_stairs(n):
    if n <= 2:
        return n
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr

# Pattern: dp[i] = dp[i-1] + dp[i-2] (Fibonacci!)
```

---

### Problem: Coin Change (LC #322) — Medium

```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # 0 coins needed for amount 0

    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1

    return dp[amount] if dp[amount] != float('inf') else -1

# Example
print(coin_change([1, 5, 10, 25], 30))  # 2 (25 + 5)
```

**State:** `dp[a]` = minimum coins to make amount `a`.
**Transition:** `dp[a] = min(dp[a - coin] + 1)` for each coin.

---

### Problem: House Robber (LC #198) — Medium

Cannot rob adjacent houses. Maximize total.

```python
def rob(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    prev2, prev1 = 0, 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1

# Example
print(rob([2,7,9,3,1]))  # 12 (2 + 9 + 1)
```

**State:** `dp[i]` = max money robbing houses 0..i.
**Transition:** `dp[i] = max(dp[i-1], dp[i-2] + nums[i])` — either skip this house or rob it.

---

### Problem: Longest Common Subsequence (LC #1143) — Medium

```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]

# Example
print(longest_common_subsequence("abcde", "ace"))  # 3 ("ace")
```

---

### Problem: Longest Increasing Subsequence (LC #300) — Medium

```python
import bisect

def length_of_lis(nums):
    tails = []  # tails[i] = smallest tail of all increasing subsequences of length i+1
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)

# Example
print(length_of_lis([10,9,2,5,3,7,101,18]))  # 4
```

**Time: O(n log n)** using binary search.

---

### Problem: Word Break (LC #139) — Medium

Can the string `s` be segmented into dictionary words?

```python
def word_break(s, word_dict):
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True  # empty string can always be segmented

    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break

    return dp[len(s)]

# Example
print(word_break("leetcode", ["leet", "code"]))  # True
```

---

### Problem: Unique Paths (LC #62) — Medium

```python
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]

# Example
print(unique_paths(3, 7))  # 28
```

---

# OOP, SQL & DBMS

---

## OOP — Must-Know Concepts

### Polymorphism

**Compile-time (static):** Method overloading — same name, different parameters, resolved at compile time.

```java
// Java example
class Calculator {
    int add(int a, int b) { return a + b; }
    int add(int a, int b, int c) { return a + b + c; }
    double add(double a, double b) { return a + b; }
}
```

**Runtime (dynamic):** Method overriding — same signature in subclass, resolved at runtime via virtual dispatch.

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def area(self):
        return 3.14159 * self.r ** 2

class Square(Shape):
    def area(self):
        return self.side ** 2

# Runtime decides which area() to call based on actual object type
```

### Overloading vs Overriding — Quick Table

| Aspect | Overloading | Overriding |
|--------|-------------|------------|
| Where | Same class | Subclass vs parent |
| Signatures | Different params | Same signature |
| Resolved | Compile time | Runtime |
| Purpose | Convenience | Specialization |

### Abstraction

**Abstract class:** Can have both abstract and concrete methods. A class can inherit only ONE abstract class.
**Interface:** Only abstract methods (pure contract). A class can implement MULTIPLE interfaces.

```python
from abc import ABC, abstractmethod

class Animal(ABC):          # abstract class
    @abstractmethod
    def speak(self):
        pass

    def breathe(self):       # concrete method
        return "breathing"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Flying(ABC):           # interface-like
    @abstractmethod
    def fly(self):
        pass

class FlyingDog(Dog, Flying):  # multiple interface inheritance
    def fly(self):
        return "flying dog!"
```

### Encapsulation

Access modifiers control visibility:
- **Public**: accessible everywhere
- **Protected** (`_`): accessible in class and subclasses
- **Private** (`__`): accessible only in the class (name mangling in Python)

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # private

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance  # controlled access
```

### Design Patterns — Know These

**Singleton:** Only one instance of the class exists.
```python
class Singleton:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

**Factory:** Create objects without specifying exact class.
```python
class AnimalFactory:
    @staticmethod
    def create(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
```

**Object Pool:** Reuse expensive objects instead of creating new ones (e.g., database connections).

---

## SQL & DBMS

### ACID Properties

| Property | Meaning |
|----------|---------|
| **Atomicity** | Transaction is all-or-nothing. If any part fails, the entire transaction rolls back. |
| **Consistency** | Database moves from one valid state to another. Constraints are never violated. |
| **Isolation** | Concurrent transactions don't interfere with each other. |
| **Durability** | Once committed, changes survive crashes (written to non-volatile storage). |

**Isolation Levels (increasing strictness):**
1. **Read Uncommitted** — dirty reads allowed
2. **Read Committed** — no dirty reads, but non-repeatable reads possible
3. **Repeatable Read** — no dirty/non-repeatable reads, but phantom reads possible
4. **Serializable** — full isolation, phantom reads prevented

---

### Keys & Constraints

| Key | Definition |
|-----|------------|
| **Primary Key** | Uniquely identifies each row. Cannot be NULL. One per table. |
| **Foreign Key** | References primary key of another table. Enforces referential integrity. |
| **Candidate Key** | Minimal set of attributes that can uniquely identify a row. A table can have multiple. |
| **Super Key** | Any set of attributes that uniquely identifies a row (may have extra attributes). |
| **Composite Key** | Primary key made of two or more columns. |
| **Unique Key** | Like primary key but allows one NULL value. |

**Constraints:** `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, `PRIMARY KEY`, `FOREIGN KEY`

---

### Normalization

Goal: Eliminate redundancy and dependency anomalies.

| Normal Form | Rule |
|-------------|------|
| **1NF** | Each cell contains a single atomic value. No repeating groups. |
| **2NF** | 1NF + every non-key attribute is fully dependent on the entire primary key (no partial dependency). |
| **3NF** | 2NF + no transitive dependency (non-key attribute depends only on the primary key, not on another non-key attribute). |
| **BCNF** | 3NF + every determinant is a candidate key (stricter than 3NF). |

**Example of violation:** Table `(Student, Course, Instructor, Dept)` where `Dept` depends on `Instructor` (transitive: Student -> Instructor -> Dept). Fix: move Dept to a separate table.

---

### Indexing

An index speeds up read operations at the cost of slower writes and more storage.

| Type | How it works | Best for |
|------|-------------|----------|
| **B-Tree** | Balanced tree. O(log n) search, range queries. | Equality and range queries |
| **Hash Index** | Hash table. O(1) average lookup. | Exact equality only |
| **Clustered Index** | Determines physical row order. One per table. | Primary key lookups |
| **Non-clustered Index** | Separate structure with pointers. Multiple per table. | Secondary lookups |

**When NOT to index:** Small tables, columns with low selectivity (e.g., boolean), write-heavy workloads.

---

### Basic Queries

```sql
-- Find employees with salary > 50000
SELECT name, salary FROM employees WHERE salary > 50000;

-- Count employees per department
SELECT department, COUNT(*) as count
FROM employees
GROUP BY department;

-- Departments with more than 10 employees
SELECT department, COUNT(*) as count
FROM employees
GROUP BY department
HAVING COUNT(*) > 10;

-- Find the department with the minimum average salary
SELECT department, AVG(salary) as avg_salary
FROM employees
GROUP BY department
ORDER BY avg_salary ASC
LIMIT 1;
```

### Joins

```sql
-- INNER JOIN: only matching rows from both tables
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.id;

-- LEFT JOIN: all rows from left, matching from right (NULL if no match)
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.id;

-- Self join: find employees who earn more than their manager
SELECT e.name as employee, m.name as manager
FROM employees e
INNER JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;
```

### Window Functions

```sql
-- Rank employees within each department by salary
SELECT name, department, salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) as rank
FROM employees;

-- Running total of sales
SELECT date, amount,
       SUM(amount) OVER (ORDER BY date) as running_total
FROM sales;
```

### Subqueries & CTEs

```sql
-- Subquery: employees earning above department average
SELECT name, salary
FROM employees e1
WHERE salary > (SELECT AVG(salary) FROM employees e2 WHERE e2.department = e1.department);

-- EXISTS: find departments that have at least one employee
SELECT d.name
FROM departments d
WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.id);

-- CTE (Common Table Expression): recursive org chart
WITH RECURSIVE org AS (
    SELECT id, name, manager_id, 1 as level
    FROM employees WHERE manager_id IS NULL
    UNION ALL
    SELECT e.id, e.name, e.manager_id, o.level + 1
    FROM employees e JOIN org o ON e.manager_id = o.id
)
SELECT * FROM org ORDER BY level;
```

### Views, Triggers & Stored Procedures

```sql
-- View: virtual table based on a query
CREATE VIEW high_earners AS
SELECT name, salary FROM employees WHERE salary > 100000;

-- Trigger: auto-log salary changes
CREATE TRIGGER salary_audit
AFTER UPDATE ON employees
FOR EACH ROW
INSERT INTO salary_log (emp_id, old_salary, new_salary)
VALUES (OLD.id, OLD.salary, NEW.salary);

-- Stored Procedure: reusable logic
CREATE PROCEDURE get_dept_head(IN dept_name VARCHAR)
BEGIN
    SELECT name FROM employees WHERE department = dept_name ORDER BY salary DESC LIMIT 1;
END;
```

---

## Computer Networks

### OSI Model (7 Layers)

| Layer | Name | PDU | Protocols/Devices | Function |
|-------|------|-----|-------------------|----------|
| 7 | Application | Data | HTTP, FTP, SMTP, DNS, SSH | User-facing services |
| 6 | Presentation | Data | SSL/TLS, JPEG, ASCII | Encryption, compression, encoding |
| 5 | Session | Data | NetBIOS, RPC | Session management, dialogue control |
| 4 | Transport | Segment | TCP, UDP | End-to-end delivery, flow control, error recovery |
| 3 | Network | Packet | IP, ICMP, OSPF, BGP | Routing, logical addressing (IP) |
| 2 | Data Link | Frame | Ethernet, Wi-Fi, PPP | MAC addressing, error detection, switching |
| 1 | Physical | Bits | Cables, Hubs, Repeaters | Raw bit transmission over physical medium |

**Mnemonic:** All People Seem To Need Data Processing

### TCP/IP Model (4 Layers)

| TCP/IP Layer | Maps to OSI |
|-------------|-------------|
| Application | Application + Presentation + Session |
| Transport | Transport |
| Internet | Network |
| Network Access | Data Link + Physical |

---

### TCP vs UDP

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | Guaranteed delivery, retransmits lost packets | Best-effort, no guarantee |
| Ordering | Packets arrive in order | No ordering guarantee |
| Speed | Slower (overhead) | Faster (minimal overhead) |
| Header | 20 bytes | 8 bytes |
| Flow Control | Yes (sliding window) | No |
| Use Cases | HTTP, FTP, SSH, Email | DNS, VoIP, Gaming, Video streaming |

**TCP 3-Way Handshake:** SYN → SYN-ACK → ACK
**TCP 4-Way Teardown:** FIN → ACK → FIN → ACK

---

### IP Addressing

**IPv4:** 32 bits, written as dotted decimal (e.g., `192.168.1.1`)

| Class | Range | Default Mask |
|-------|-------|-------------|
| A | 1.0.0.0 – 126.255.255.255 | 255.0.0.0 (/8) |
| B | 128.0.0.0 – 191.255.255.255 | 255.255.0.0 (/16) |
| C | 192.0.0.0 – 223.255.255.255 | 255.255.255.0 (/24) |

**Private IP Ranges:**
- `10.0.0.0 – 10.255.255.255` (10.0.0.0/8)
- `172.16.0.0 – 172.31.255.255` (172.16.0.0/12)
- `192.168.0.0 – 192.168.255.255` (192.168.0.0/16)

**Subnetting:** `/24` means 24 network bits → 8 host bits → 254 usable hosts.
Formula: usable hosts = 2^(32 - prefix) - 2

**IPv6:** 128 bits, written as 8 groups of 4 hex digits (e.g., `2001:0db8::1`).

---

### Key Protocols

| Protocol | Port | Transport | Purpose |
|----------|------|-----------|---------|
| HTTP | 80 | TCP | Web traffic (unencrypted) |
| HTTPS | 443 | TCP | Web traffic (encrypted via TLS) |
| FTP | 20/21 | TCP | File transfer |
| SSH | 22 | TCP | Secure remote login |
| Telnet | 23 | TCP | Remote login (unencrypted) |
| SMTP | 25 | TCP | Sending email |
| DNS | 53 | TCP/UDP | Domain name resolution |
| DHCP | 67/68 | UDP | Dynamic IP assignment |
| ICMP | — | IP | Ping, traceroute |
| POP3 | 110 | TCP | Retrieve email (downloads) |
| IMAP | 143 | TCP | Retrieve email (sync) |

---

### DNS Resolution Process

1. Browser checks **local cache**
2. OS checks **hosts file** and **OS cache**
3. Query sent to **recursive resolver** (ISP or 8.8.8.8)
4. Resolver checks **root server** → redirects to **TLD server** (.com, .org)
5. TLD redirects to **authoritative server** for the domain
6. Authoritative server returns the **IP address**
7. Resolver caches the result and returns it to the client

**Record Types:** A (IPv4), AAAA (IPv6), CNAME (alias), MX (mail), NS (nameserver), TXT (text), PTR (reverse lookup)

---

### ARP, NAT & Other Concepts

**ARP (Address Resolution Protocol):** Maps IP → MAC address on a local network. Broadcasts ARP request, target responds with its MAC.

**NAT (Network Address Translation):** Maps private IPs to a public IP. Allows multiple devices to share one public IP. Types: Static NAT, Dynamic NAT, PAT (Port Address Translation).

**Socket = IP + Port.** A socket uniquely identifies a connection endpoint.

**CSMA/CD:** Carrier Sense Multiple Access with Collision Detection — used in Ethernet. Listen before transmitting, detect collisions, back off and retry.

**HTTP Methods:** GET (read), POST (create), PUT (update), DELETE (remove), PATCH (partial update)

**Status Codes:** 2xx (success), 3xx (redirect), 4xx (client error: 400, 403, 404), 5xx (server error: 500, 502, 503)

---

## Operating Systems

### Process vs Thread

| Feature | Process | Thread |
|---------|---------|--------|
| Definition | Program in execution | Lightweight process, subset of a process |
| Memory | Separate address space | Shares address space with other threads |
| Creation | Heavy (needs resource allocation) | Lightweight |
| Communication | IPC (pipes, shared memory, sockets) | Direct (shared memory) |
| Failure | Crash doesn't affect other processes | One thread crash can kill the whole process |
| Context Switch | Expensive | Cheap |

**Thread states:** New → Ready → Running → Waiting/Blocked → Terminated

---

### Process Scheduling Algorithms

| Algorithm | Type | Key Idea | Starvation? |
|-----------|------|----------|-------------|
| **FCFS** | Non-preemptive | First come, first served. Simple but Convoy effect. | No |
| **SJF** | Non-preemptive | Shortest job first. Optimal average waiting time. | Yes (long jobs) |
| **SRTF** | Preemptive SJF | Shortest remaining time first. | Yes |
| **Round Robin** | Preemptive | Each process gets a time quantum. Fair but context switch overhead. | No |
| **Priority** | Preemptive/Non | Highest priority first. | Yes (low priority) |
| **MLFQ** | Preemptive | Multi-level feedback queue. Promotes/demotes based on behavior. | No |

**Key formulas:**
- Turnaround Time = Completion Time - Arrival Time
- Waiting Time = Turnaround Time - Burst Time
- Response Time = Time of first execution - Arrival Time

---

### CPU Scheduling Example

Processes: P1(6), P2(8), P3(4), P4(10) — all arrive at time 0

| Algorithm | Order | Avg Waiting Time |
|-----------|-------|-------------------|
| FCFS | P1, P2, P3, P4 | (0 + 6 + 14 + 18) / 4 = 9.5 |
| SJF | P3, P1, P2, P4 | (0 + 4 + 10 + 18) / 4 = 8.0 |
| Round Robin (q=2) | P1,P2,P3,P4,P1,P2,P3,P4,P2,P4 | Compute per quantum |

---

### Deadlock

**Four Conditions (all must hold):**
1. **Mutual Exclusion** — resource can't be shared
2. **Hold and Wait** — process holds one resource, waits for another
3. **No Preemption** — resources can't be forcibly taken
4. **Circular Wait** — chain of processes each waiting for the next

**Deadlock Handling:**

| Strategy | Approach | Overhead |
|----------|----------|----------|
| **Prevention** | Break one of the 4 conditions (e.g., require all resources upfront) | High, limits concurrency |
| **Avoidance** | Banker's Algorithm — check if safe state before granting | Moderate |
| **Detection + Recovery** | Allow deadlocks, detect via wait-for graph, kill processes | Low detection, high recovery |
| **Ignorance** | Ostrich algorithm — pretend it won't happen (most OSes) | None |

---

### Banker's Algorithm (Deadlock Avoidance)

Given: `Available`, `Max`, `Allocation` matrices.

1. Compute `Need = Max - Allocation`
2. Find a process whose `Need <= Available` (component-wise)
3. Pretend to run it: `Available += Allocation[process]`
4. Repeat until all processes finish (safe) or none can proceed (unsafe)

**Example:** 3 processes, 3 resource types. Available = [3, 3, 2].
If Need(P0) = [0, 1, 0] <= [3, 3, 2], grant it. After P0 finishes: Available = [3, 3, 2] + [0, 1, 0] = [3, 4, 2].

---

### Memory Management

**Paging:**
- Physical memory divided into **frames**, virtual memory into **pages**
- Page table maps virtual page → physical frame
- Address = [Page Number | Offset]
- No external fragmentation, but internal fragmentation possible

**Segmentation:**
- Memory divided into variable-size segments (code, data, stack)
- Logical address = [Segment Number | Offset]
- Can cause external fragmentation

**Virtual Memory:** Allows process to use more memory than physically available.
- Uses disk as extension of RAM (swap space)
- Pages brought in on demand (demand paging)
- Page fault: page not in memory → OS loads it from disk

---

### Page Replacement Algorithms

When memory is full and a new page needs to be loaded:

| Algorithm | Strategy | Optimal? |
|-----------|----------|----------|
| **FIFO** | Replace oldest page | No. Can suffer Belady's anomaly (more frames = more faults) |
| **LRU** | Replace least recently used | No, but close. No Belady's anomaly |
| **Optimal** | Replace page not used for longest time in future | Yes, but impossible to implement (needs future knowledge) |
| **LFU** | Replace least frequently used | No |
| **Clock (Second Chance)** | Circular buffer, give second chance before replacing | Approximation of LRU |

**Belady's Anomaly:** Only FIFO can suffer from it. LRU and Optimal are stack algorithms — more frames never means more faults.

---

### Disk Scheduling Algorithms

| Algorithm | Strategy | Issue |
|-----------|----------|-------|
| **FCFS** | Serve in arrival order | Long seek times |
| **SSTF** | Nearest track first | Starvation of far tracks |
| **SCAN (Elevator)** | Move in one direction, reverse at end | Fair, but long wait at edges |
| **C-SCAN** | Move in one direction, jump back to start | More uniform wait time |
| **LOOK** | Like SCAN but reverse before reaching end | Optimization of SCAN |

---

### Synchronization Primitives

| Primitive | Description |
|-----------|-------------|
| **Mutex** | Mutual exclusion lock. Only one thread can hold it at a time. |
| **Semaphore** | Integer variable. `wait()` decrements, `signal()` increments. Binary (0/1) or Counting. |
| **Monitor** | High-level construct. Encapsulates shared data + procedures. Only one thread active at a time. |
| **Spinlock** | Busy-waiting lock. Thread loops checking lock. Wastes CPU but avoids context switch. |

**Producer-Consumer Problem:** Producer adds items to buffer, Consumer removes. Use semaphore `empty` (initialized to buffer size) and `full` (initialized to 0) to synchronize.

**Readers-Writers Problem:** Multiple readers can access simultaneously, but writers need exclusive access. First reader locks, last reader unlocks.

**Dining Philosophers:** Classic deadlock scenario. Solutions: resource hierarchy (order forks), limit diners, allow only 4 to sit.

---

### System Calls & Modes

**User Mode vs Kernel Mode:**
- User mode: restricted access, can't execute privileged instructions
- Kernel mode: full access to hardware and memory
- System call: user → kernel transition (e.g., file I/O, process creation)

**Fork:** Creates child process (copy of parent). Returns 0 to child, child PID to parent.
**Exec:** Replaces current process image with a new program.
**Wait:** Parent waits for child to finish.

```c
pid = fork();
if (pid == 0) {
    execlp("/bin/ls", "ls", NULL);  // child runs ls
} else {
    wait(NULL);  // parent waits
}
```

---

# Quick Reference Cheat Sheets

## DSA Pattern Recognition

| Pattern | When to Use | Example |
|---------|-------------|---------|
| Two Pointer | Sorted array, find pair | Container With Most Water |
| Sliding Window | Contiguous subarray/substring | Longest Substring Without Repeating |
| Binary Search | Sorted or monotonic predicate | Search in Rotated Array |
| Monotonic Stack | Next greater/smaller element | Daily Temperatures, Largest Rectangle |
| BFS | Shortest path, level-order | Number of Islands, Course Schedule |
| DFS | Connectivity, path existence | Clone Graph, Validate BST |
| DP (1D) | Sequence decisions | Coin Change, House Robber |
| DP (2D) | Two sequences | LCS, Edit Distance |
| Backtracking | Generate all combinations | Generate Parentheses, Permutations |
| Union-Find | Dynamic connectivity | Number of Provinces |

## Time Complexity Cheat Sheet

| Algorithm | Time | Space |
|-----------|------|-------|
| Binary Search | O(log n) | O(1) |
| Two Pointer | O(n) | O(1) |
| Sliding Window | O(n) | O(k) |
| BFS / DFS | O(V + E) | O(V) |
| Merge Sort | O(n log n) | O(n) |
| Quick Sort | O(n log n) avg | O(log n) |
| DP (1D) | O(n × k) | O(n) |
| DP (2D) | O(m × n) | O(m × n) |
| Dijkstra | O((V+E) log V) | O(V) |

## Python Quick Tricks

```python
# Reverse a string
s[::-1]

# Check palindrome
s == s[::-1]

# Count frequency
from collections import Counter
Counter([1,1,2,3,3,3])  # {1:2, 2:1, 3:3}

# Sort by custom key
words.sort(key=lambda w: len(w))

# Heap (min-heap by default)
import heapq
heapq.heappush(heap, val)
val = heapq.heappop(heap)

# Deque for O(1) append/pop from both ends
from collections import deque
dq = deque()
dq.append(val)      # right end
dq.appendleft(val)  # left end
dq.pop()             # right end
dq.popleft()         # left end

# Default dict
from collections import defaultdict
d = defaultdict(list)
d[key].append(value)  # no KeyError

# Bisect (binary search in sorted list)
import bisect
bisect.bisect_left(sorted_list, val)  # index where val should be inserted
```

---

## Last-Minute OA Tips

1. **Read the problem carefully** — tests edge cases. Handle empty arrays, single elements, negative numbers.
2. **Start with brute force**, then optimize. Mention time/space complexity out loud (or in comments).
3. **Write clean code** — proper variable names, handle edge cases, add comments for complex logic.
4. **Don't get stuck** — if you can't solve the hard problem in 10 minutes, move on and come back. Partial credit exists.
5. **Get comfortable with the editor** — know your shortcuts and environment.
6. **MCQs are quick-fire** — ~60 seconds each. Don't overthink. Trust your fundamentals.
7. **Time management**: Spend no more than 25 min on a medium, 15 min on an easy, and 35 min on a hard.

---

> **Total practice problems in this guide: ~25 problems across all topics.**
> If you solve all of them with understanding, you'll be well-prepared. Good luck!
