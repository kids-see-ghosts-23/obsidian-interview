# HSBC Trainee Software Engineer — Master Question Bank
> **Interview: 29 Sept.** Built by scraping real HSBC TSE/SDE interview experiences (GeeksforGeeks ×6, LeetCode discussions, Glassdoor/Reddit corroboration) + same-difficulty filler questions where data was thin — **fillers are marked ≈** so you always know what's verified vs predicted.
> **Companion files (don't skip):** `hsbc-old.md` (7 real OA coding problems, already solved) • `../inter.md` (10 deep Q&As + RAG/LLM round-2 notes) • `../interviews/hr.md` (STAR stories) • `../short.md` (CN/DBMS/OS/OOP short notes).
> Solutions are in **Python** for readability — be ready to say your preferred language and write it in that.

---

## THE PROCESS (what the scraping says)
| Stage | What it is | Source evidence |
|---|---|---|
| **OA Round 1** | Aptitude (20Q) + Verbal (20Q) + Technical MCQs (30Q: DBMS, OS, CN, OOP, output-prediction) + 2 coding Qs (easy + easy-medium) | 2021 CoCubes, 2023 AON, 2025 — consistent across 4 experiences |
| **OA Round 2** | **Values assessment** — situational judgment, pick answers reflecting you. ⚠️ **Elimination round** (~100 cut in one year). Watch for paraphrased repeats; they test consistency (collaboration, integrity, inclusion) | 2023, 2019 |
| **OA Round 3** | Job simulator / video interview — record situational answers, webcam on | 2019 |
| **Tech Interview** | Intro → language comfort → resume/project grill → live coding (share screen) → CS fundamentals (OOP-heavy) → sometimes a trick/thinking question | all experiences |
| **HR** | Why HSBC, relocation, integrity, deadline-vs-quality, senior disagreement | all experiences |

**Scraping pattern worth noticing:** coding is consistently **easy-to-medium** — strings, arrays, linked lists, one BFS/graph-lite — NOT hard DP. Fundamentals (OOP, DBMS, CN, OS) carry as much weight as coding. The resume/project discussion happens in *most* rounds.

---

# PART 1 — CODING: REAL QUESTIONS ASKED (solved completely)

## 1.1 Mirror Characters of a String *(OA 2019)*
**Statement:** Change 'a'↔'z', 'b'↔'y', 'c'↔'x'… (mirror across the alphabet). "abc" → "zyx".

**Approach:** In ASCII, `'a' + 'z' - c` gives the mirrored lowercase char. Handle uppercase separately.

```python
def mirror_string(s):
    out = []
    for c in s:
        if 'a' <= c <= 'z':
            out.append(chr(ord('a') + ord('z') - ord(c)))
        elif 'A' <= c <= 'Z':
            out.append(chr(ord('A') + ord('Z') - ord(c)))
        else:
            out.append(c)          # digits/punctuation pass through
    return ''.join(out)

print(mirror_string("abc"))     # zyx
print(mirror_string("Hello!"))  # Svool!
```
**Why it works:** positions of `c` from 'a' is `ord(c)-ord('a')`; mirrored position is `25 - that`; char = `'a' + 25 - (c-'a') = 'a' + 'z' - c`.
**Complexity:** O(n) time, O(n) space.
**Follow-ups they ask:** do it in place (char list, two-pointer swap)? Only mirror a range [L,R]? (loop from L to R only.)

## 1.2 Rearrange: Negatives Before Positives, Order Preserved *(OA 2019)*
**Statement:** All negatives before positives **without extra data structures**, order of appearance maintained. `[1, -2, 3, -4] → [-2, -4, 1, 3]`.

**Approach:** Modified insertion sort — whenever you find a negative while scanning, shift the positive block right and insert it at the correct boundary.

```python
def rearrange(arr):
    for i in range(1, len(arr)):
        if arr[i] < 0:
            key = arr[i]
            j = i - 1
            # shift positives (already-placed items) one step right
            while j >= 0 and arr[j] >= 0:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
    return arr

print(rearrange([1, -2, 3, -4, 5, -6]))   # [-2, -4, -6, 1, 3, 5]
```
**Complexity:** O(n²) worst, O(1) space — this is the *accepted* answer because order preservation + O(1) space forces it.
**Say this:** "If order preservation wasn't required, two-pointer partition does it in O(n). If extra space was allowed, stable partition/filter in O(n). The constraint pair (stable + in-place) is exactly insertion-sort territory."

## 1.3 Reverse a Number *(OA, set 3)*
**Statement:** 123 → 321. Handle negatives and trailing zeros (−120 → −21; 100 → 1).

```python
def reverse_number(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10   # pull last digit, push onto rev
        n //= 10
    return sign * rev

print(reverse_number(123))   # 321
print(reverse_number(-120))  # -21
```
**Explanation:** `% 10` extracts the last digit; `rev*10 + digit` appends it leftward; `//10` drops it from n. Loops once per digit → O(log₁₀ n).
**Follow-up:** 32-bit overflow check (in Java/C++: `if rev > INT_MAX/10` guard) — Python ints don't overflow; say that.

## 1.4 Find a Triplet With Product = X *(OA, set 3)*
**Statement:** Array of distinct integers; find any triplet whose product equals X.

**Approach:** Fix the third element `k`; maintain a set of all pair-products from indices before `k`; if `X // arr[k]` is in that set → found. O(n²).

```python
def triplet_product(arr, X):
    n = len(arr)
    pair_products = set()                 # products arr[i]*arr[j], i<j<k
    for k in range(n):
        if arr[k] != 0 and X % arr[k] == 0:
            need = X // arr[k]            # product the other two must have
            if need in pair_products:
                return True
        for i in range(k):                # register new pairs ending at k
            pair_products.add(arr[i] * arr[k])
    return False

print(triplet_product([2, 3, 4, 6], 24))   # True (2*3*4)
print(triplet_product([1, 2, 3], 25))      # False
```
**Edge cases to mention:** if X == 0 → need any zero + any two elements; if an element is 0 and X ≠ 0, skip it (division guard). Brute force is O(n³) — offer it first, then optimize. That escalation is what they grade.

## 1.5 Rotting Oranges (Multi-Source BFS) *(OA — asked at least TWICE, 2019 & 2023)*
**Statement:** Grid with 0 empty, 1 fresh, 2 rotten. Each minute rotten spreads to 4-neighbors. Minutes until all fresh rot, or −1 if impossible.

**Approach:** BFS from **all rotten oranges simultaneously** (multi-source). Count levels = minutes.

```python
from collections import deque

def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))          # ALL rotten start together
            elif grid[r][c] == 1:
                fresh += 1
    if fresh == 0:
        return 0
    minutes = 0
    while q and fresh > 0:
        minutes += 1
        for _ in range(len(q)):           # process ONE minute = one BFS level
            r, c = q.popleft()
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
    return minutes if fresh == 0 else -1

print(oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]))  # 4
print(oranges_rotting([[2,1,1],[0,1,1],[1,0,1]]))  # -1 (isolated fresh)
```
**Why BFS not DFS:** spreading is "level by level in time" — BFS explores exactly level-by-level, so the level counter *is* the clock. DFS would give shortest-path-per-orange but not the global time.
**Complexity:** O(rows×cols) — each cell enters queue once.
**Say this:** "It's multi-source BFS — the queue starts with every rotten orange because rot happens everywhere simultaneously."

## 1.6 Length of Longest Substring Without Repeating Characters *(Tech interview — GfG Nov 2025 list)*
**Statement:** "abcabcbb" → 3 ("abc").

**Approach:** Sliding window. `last_seen` maps char → index; when a repeat appears inside the window, jump `left` past it.

```python
def longest_unique_substring(s):
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1      # window can't include the old copy
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best

print(longest_unique_substring("abcabcbb"))  # 3
print(longest_unique_substring("pwwkew"))    # 3 ("wke")
```
**Explanation:** `right` expands the window; a repeat shrinks it from the left in one jump (not one-by-one — that's the optimization over the naive set version). O(n) time, O(min(n, alphabet)) space.

## 1.7 Validate an IP Address *(Tech interview — GfG Nov 2025 list)*
**Statement:** Return true iff the string is a valid IPv4: exactly 4 parts, each 0–255, digits only, no leading zeros ("192.168.01.1" invalid).

```python
def valid_ipv4(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit():            # rejects '', '+1', '1a'
            return False
        if len(p) > 1 and p[0] == '0': # leading zero
            return False
        if int(p) > 255:
            return False
    return True

print(valid_ipv4("192.168.1.1"))    # True
print(valid_ipv4("192.168.01.1"))   # False (leading zero)
print(valid_ipv4("256.1.1.1"))      # False (>255)
print(valid_ipv4("1.1.1"))          # False (3 parts)
```
**Complexity:** O(1) — IP length is bounded. **Follow-up:** IPv6 → split on ':', each group 1–4 hex digits. **Tie-in:** they may chain to "what class is 192.168.1.1?" → Class C range, and it's a *private* address (192.168.0.0/16).

## 1.8 Sort 0s, 1s and 2s (Dutch National Flag) *(Tech interview — GfG Nov 2025 list; linked-list version)*
**Statement:** Sort an array of only 0s/1s/2s in ONE pass, O(1) space.

**Approach:** Three pointers — `low` (next 0 goes here), `mid` (current), `high` (next 2 goes here).

```python
def sort_012(a):
    low, mid, high = 0, 0, len(a) - 1
    while mid <= high:
        if a[mid] == 0:
            a[low], a[mid] = a[mid], a[low]
            low += 1
            mid += 1          # swapped-in value is known (0/1) → advance
        elif a[mid] == 2:
            a[mid], a[high] = a[high], a[mid]
            high -= 1
            mid += 0          # swapped-in value is UNKNOWN → re-examine mid
        else:
            mid += 1
    return a

print(sort_012([2, 0, 1, 2, 1, 0]))   # [0, 0, 1, 1, 2, 2]
```
**The subtle point (say it):** after swapping with `high`, the incoming value is unexamined, so `mid` stays; after swapping with `low`, the incoming value came from the examined region, so `mid` advances.
**Linked-list version (what they asked):** simplest correct answer — count 0s/1s/2s in one pass, overwrite node values, O(n) time O(1) space. Mention it; offer the pointer-splice version only if pushed.

## 1.9 Find a Peak Element *(Tech interview — GfG Nov 2025 list)*
**Statement:** Element greater than both neighbors (boundaries count with one neighbor). Any one peak. [1,2,3,1] → index 2.

**Approach:** Binary search on the slope — if `mid` is rising to the right, a peak exists to the right.

```python
def find_peak(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1        # rising → peak on the right
        else:
            hi = mid            # falling/flat → peak at mid or left
    return lo

print(find_peak([1, 2, 3, 1]))      # 2
print(find_peak([1, 20, 3, 2]))     # 1
```
**Why it's safe:** at every step we keep a half that *must* contain a peak (the direction of the slope guarantees it). O(log n). Naive linear scan O(n) — offer first.

## 1.10 Print Left View of a Binary Tree *(Tech interview — GfG Nov 2025 list)*
**Statement:** First node of every level, seen from the left.

**Approach:** Level-order BFS; take the first node of each level.

```python
from collections import deque

class Node:
    def __init__(self, v):
        self.val, self.left, self.right = v, None, None

def left_view(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        for i in range(len(q)):        # i == 0 → first node of this level
            node = q.popleft()
            if i == 0:
                out.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
    return out

#        1
#       / \
#      2   3
#     / \   \
#    4   5   6     ->  [1, 2, 4]
```
**Complexity:** O(n). **Follow-up:** right view → take `i == len(q)-1`. Recursive DFS alternative: track `max_level` and print when you first reach a deeper level — know it exists.

## 1.11 Print 1 to N Without Loops *(Tech interview — asked as a "trick question")*
**Statement:** No loops of any kind.

```python
def print_upto(n):
    if n <= 0:          # base case — stops the recursion
        return
    print_upto(n - 1)   # solve smaller problem first
    print(n)            # then print on the way back up

print_upto(5)   # 1 2 3 4 5
```
**Explanation:** each call delegates 1..n−1 to the recursion, then prints n after it returns — so printing happens in increasing order. O(n) stack depth.
**Variants:** print N→1 (swap the two lines); sum 1..N (return values instead of printing); they may ask "what happens without a base case?" → stack overflow (RecursionError).

## 1.12 Convert Number to Words *(Tech interview — real: 1001 → "One Thousand")*
**Statement:** 1001 → "One Thousand", 512 → "Five Hundred Twelve", 0 → "Zero".

**Approach:** Handle 0–19 specially (irregular words), then tens, then chunk by thousands.

```python
BELOW_20 = ["","One","Two","Three","Four","Five","Six","Seven","Eight","Nine",
            "Ten","Eleven","Twelve","Thirteen","Fourteen","Fifteen","Sixteen",
            "Seventeen","Eighteen","Nineteen"]
TENS = ["","Ten","Twenty","Thirty","Forty","Fifty","Sixty","Seventy","Eighty","Ninety"]

def three_digits(n):                    # 0 < n < 1000 → words
    if n >= 100:
        return BELOW_20[n // 100] + " Hundred" + (" " + three_digits(n % 100) if n % 100 else "")
    if n >= 20:
        return TENS[n // 10] + (" " + BELOW_20[n % 10] if n % 10 else "")
    return BELOW_20[n]

def number_to_words(n):
    if n == 0:
        return "Zero"
    units = [(10**9, "Billion"), (10**6, "Million"), (10**3, "Thousand")]
    parts = []
    for value, name in units:
        if n >= value:
            parts.append(three_digits(n // value) + " " + name)
            n %= value
    if n > 0:
        parts.append(three_digits(n))
    return " ".join(parts)

print(number_to_words(1001))    # One Thousand
print(number_to_words(512))     # Five Hundred Twelve
print(number_to_words(1234567)) # One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven
```
**Explanation:** international grouping = chunks of 3 digits; each chunk < 1000 converts by the same rules (hundreds → remainder → tens); 0–19 get a lookup because English is irregular ("Eleven", not "Ten-One").

## 1.13 Implement a Linked List + Reverse It *(Tech interview — real: "implement a linked list, then reverse it, code it")*

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def build(values):
    head = cur = ListNode(values[0])
    for v in values[1:]:
        cur.next = ListNode(v)
        cur = cur.next
    return head

def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

def reverse_list(head):                 # ITERATIVE — say this one first
    prev, curr = None, head
    while curr:
        nxt = curr.next                 # save forward link
        curr.next = prev                # flip the arrow
        prev, curr = curr, nxt          # advance both
    return prev                         # new head

h = build([1, 2, 3, 4])
print(to_list(reverse_list(h)))         # [4, 3, 2, 1]

def reverse_recursive(curr, prev=None): # they often ask this follow-up
    if not curr:
        return prev
    nxt = curr.next
    curr.next = prev
    return reverse_recursive(nxt, curr)
```
**Explain the 3 pointers:** `prev` = already-reversed part, `curr` = being processed, `nxt` = saved so the flip doesn't orphan the rest. O(n) time, O(1) space (iterative).

## 1.14 Remove Duplicates From an Array *(Tech interview — real: on-campus SDE round)*

```python
def remove_duplicates_unsorted(a):          # order-preserving, O(n)
    seen, out = set(), []
    for x in a:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

def remove_duplicates_sorted(a):            # in-place two-pointer if sorted
    if not a:
        return []
    w = 1                                   # write position
    for r in range(1, len(a)):
        if a[r] != a[w - 1]:
            a[w] = a[r]
            w += 1
    return a[:w]

print(remove_duplicates_unsorted([4, 2, 4, 1, 2, 3]))  # [4, 2, 1, 3]
print(remove_duplicates_sorted([1, 1, 2, 3, 3]))       # [1, 2, 3]
```
**Say which variant you're solving first** — the answer differs, and clarifying is graded behavior.

## 1.15 Print Spiral Matrix *(Tech interview — real: on-campus SDE round)*

```python
def spiral_order(matrix):
    out = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):   out.append(matrix[top][c])     # →
        top += 1
        for r in range(top, bottom + 1):   out.append(matrix[r][right])   # ↓
        right -= 1
        if top <= bottom:                                        # guard!
            for c in range(right, left - 1, -1): out.append(matrix[bottom][c])  # ←
            bottom -= 1
        if left <= right:                                        # guard!
            for r in range(bottom, top - 1, -1): out.append(matrix[r][left])    # ↑
            left += 1
    return out

print(spiral_order([[1,2,3],[4,5,6],[7,8,9]]))
# [1, 2, 3, 6, 9, 8, 7, 4, 5]
```
**The two `if` guards** prevent double-printing the remaining single row/column when the loop condition can't re-check mid-iteration — the #1 bug in this problem. Mention it unprompted.

## 1.16 Sum of Elements of a Linked List *(Tech interview — real; easy warmup)*

```python
def sum_list(head):                 # O(n) time, O(1) space
    total = 0
    while head:
        total += head.val
        head = head.next
    return total

def sum_recursive(head):            # follow-up
    return 0 if not head else head.val + sum_recursive(head.next)
```

## 1.17 String Palindrome *(Tech interview — real, off-campus 2021)*

```python
def is_palindrome(s):               # two pointers, O(n)
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return False
        i, j = i + 1, j - 1
    return True

def is_palignore(s):                # "A man, a plan..." variant: skip non-alnum, case-insensitive
    i, j = 0, len(s) - 1
    while i < j:
        while i < j and not s[i].isalnum(): i += 1
        while i < j and not s[j].isalnum(): j -= 1
        if s[i].lower() != s[j].lower():
            return False
        i, j = i + 1, j - 1
    return True

print(is_palignore("A man, a plan, a canal: Panama"))  # True
```
**Follow-up:** palindrome by removing at most one char (LeetCode 680) — greedy check on first mismatch, try skipping either side.

## 1.18 Implement a HashMap *(Tech interview — real, off-campus 2021)*

```python
class MyHashMap:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):                       # any int → bucket index
        return hash(key) % self.capacity        # say "mod capacity spreads keys"

    def put(self, key, value):
        b = self.buckets[self._hash(key)]
        for i, (k, _) in enumerate(b):          # collision → linear scan (separate chaining)
            if k == key:
                b[i] = (key, value)             # update existing
                return
        b.append((key, value))

    def get(self, key):
        b = self.buckets[self._hash(key)]
        for k, v in b:
            if k == key:
                return v
        return -1                               # convention: -1 = missing

    def remove(self, key):
        b = self.buckets[self._hash(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                del b[i]
                return

m = MyHashMap()
m.put(1, "a"); m.put(17, "z")   # 1 and 17 collide (both bucket 1) — handled by chaining
print(m.get(17))    # z
```
**The one thing they probe:** *collisions.* Say: "Two keys can hash to the same bucket. I use **separate chaining** — each bucket is a list; alternatives are open addressing (probe next slot). Java 8's HashMap even tree-ifies long chains." Also mention **load factor / resizing** (grow when size > 0.75×capacity, rehash everything).

---

# PART 2 — ≈ SAME-DIFFICULTY PRACTICE (fillers — level predicted from OA history)
> These match the observed difficulty band (arrays/strings/LL/easy-graph). High-probability next-time questions.

**≈ 2.1 Second Largest Without Sorting**
```python
def second_largest(a):
    first = second = float('-inf')
    for x in a:
        if x > first:
            second, first = first, x
        elif first > x > second:
            second = x
    return second if second != float('-inf') else None
```
One pass, O(1) space. Trap: duplicates of the max (`[5,5,3]` → 3).

**≈ 2.2 Check Anagram**
```python
def is_anagram(a, b):
    return sorted(a) == sorted(b)            # O(n log n), simple
    # or: from collections import Counter; return Counter(a) == Counter(b)  # O(n)
```
Follow-up: anagrams of a pattern in a string → sliding window with counters.

**≈ 2.3 First Non-Repeating Character**
```python
from collections import Counter
def first_unique(s):
    counts = Counter(s)
    for i, c in enumerate(s):
        if counts[c] == 1:
            return i          # return s[c] if they want the char
    return -1
```
Two passes, O(n). Same machinery as the HashMap question — connect them aloud.

**≈ 2.4 Merge Two Sorted Arrays**
```python
def merge(a, b):                 # classic merge step of merge sort
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]: out.append(a[i]); i += 1
        else:            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    return out
```
Say: "this is the merge step of merge sort" — links to sorting questions.

**≈ 2.5 Missing Number 1..N**
```python
def missing(a, n):
    return n * (n + 1) // 2 - sum(a)     # O(n) time, O(1) space
```
Mention XOR alternative (avoids big sums in fixed-width languages).

**≈ 2.6 Move All Zeros to End (order-preserving)**
```python
def move_zeros(a):
    w = 0
    for r in range(len(a)):
        if a[r] != 0:
            a[w], a[r] = a[r], a[w]
            w += 1
    return a
```
Same two-pointer write-pattern as remove-duplicates — one pattern, many questions.

**≈ 2.7 Valid Parentheses (Stack)**
```python
def valid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        elif not stack or stack.pop() != pairs[c]:
            return False
    return not stack          # leftover openers = invalid
```
**≈ 2.8 Middle of a Linked List (Slow/Fast)**
```python
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow               # for even length: second middle
```
**≈ 2.9 Detect Loop in a Linked List (Floyd's Cycle)**
```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False
```
Follow-up: find loop start → after meeting, reset one pointer to head, advance both by 1, meet again = start. Know the math idea (distance relationship), not the proof.

**≈ 2.10 Character Frequency / Count Occurrences**
```python
from collections import Counter
print(Counter("mississippi").most_common(2))   # [('i',4),('s',4)]
```
**≈ 2.11 Binary Search (they sometimes ask it cold)**
```python
def bsearch(a, t):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        m = (lo + hi) // 2
        if a[m] == t: return m
        if a[m] < t:  lo = m + 1
        else:         hi = m - 1
    return -1
```
Say: `(lo+hi)//2` can overflow in Java/C++ → use `lo + (hi-lo)//2`. That one line signals competence.

**≈ 2.12 Nth Fibonacci (recursion → memoization)**
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
```
Say: naive recursion is O(2ⁿ) because subproblems repeat; memoization → O(n). Bridges to "explain DP" if they push.

---

# PART 3 — OOP / JAVA (REAL questions from HSBC rounds)
> Java questions dominated 3 of 6 scraped experiences even when the candidate coded in Python. Learn the Java-specific answers below even if you say Python.

**Q: What are the four pillars of OOP?** *(asked 2023)*
Encapsulation (data + methods bundled, internals hidden — private fields, public methods), Abstraction (expose *what*, hide *how* — abstract classes/interfaces), Inheritance (child reuses/extends parent), Polymorphism (one interface, many behaviors — overloading/overriding). → Full worked `BankAccount` example: `../inter.md` §10.

**Q: Inheritance and its types?** Single (A→B), Multilevel (A→B→C), Hierarchical (one parent, many children), Multiple (many parents — C++ yes, Java only via interfaces), Hybrid. Java avoids multiple *class* inheritance because of the **diamond problem** (two parents define the same method — whose do you inherit?).

**Q: Overloading vs Overriding?**
Overloading = same name, different parameter lists, resolved at **compile time** (static binding). Overriding = child redefines parent's method with the same signature, resolved at **runtime** via the vtable (dynamic binding) — needs `virtual` in C++.

**Q: Abstraction vs Interface?** *(asked 2023)*
| | abstract class | interface |
|---|---|---|
| Methods | abstract **+ concrete** | abstract (Java 8+ allows default/static) |
| Fields | any | public static final only |
| Constructor | yes | no |
| Inheritance | extends (one) | implements (many) |
| Use when | shared code/state among related classes | contract/capability (Comparable, Serializable) |

**Q: Composition vs Aggregation vs Association?** *(asked 2023)*
Association = "uses/knows" (Student–Teacher). Aggregation = "has-a", but parts survive whole (Department–Professors). Composition = "owns-a", part dies with whole (House–Rooms). One-liner: *aggregation = hollow diamond (independent lifetime), composition = filled diamond (dependent lifetime).*

**Q: `final`, `finally`, `finalize`?** *(asked 2023)*
`final` — constant/variable can't reassign; method can't override; class can't extend. `finally` — block after try/catch that **always** executes (cleanup). `finalize()` — method GC calls before reclaiming an object; deprecated/unreliable — say "never rely on it, use try-with-resources."

**Q: Meaning of `public static void main(String[] args)`?** *(asked 2023)*
`public` — JVM (outside the class) must call it. `static` — callable without creating an object (JVM's entry point). `void` — returns nothing to JVM. `main` — the agreed entry-point name. `String[] args` — command-line arguments.

**Q: Is Java purely object-oriented?** *(asked, set 3)*
No — primitives (`int`, `char`, `boolean`) aren't objects, and `static` members belong to classes, not instances. (Wrapper classes + autoboxing mitigate.)

**Q: Base class of Java?** *(asked, set 3)*
`java.lang.Object` — every class inherits from it; it provides `equals()`, `hashCode()`, `toString()`, `clone()`, `getClass()`, `wait/notify`.

**Q: Shallow copy vs deep copy?** *(asked 2023)*
Shallow = new object, but field *references* copied — both objects share the inner mutable object; changing one shows in the other. Deep = recursively duplicate inner objects too — fully independent. In Python: `copy.copy()` vs `copy.deepcopy()`; in Java: `Cloneable.clone()` is shallow — deep requires manual cloning or copy constructors.

**Q: Inner classes in Java?** *(asked 2023)*
Nested class inside another: **static nested** (no outer instance), **inner (non-static)** — holds hidden reference to outer instance, **local** (inside a method), **anonymous** (defined and instantiated inline — pre-lambda event handlers).

**Q: Multithreading & synchronization?** *(asked 2023)*
Thread = lightweight unit of execution sharing heap with other threads in a process. Create via `extends Thread` or `implements Runnable` (preferred — doesn't burn the single extends). Race condition when two threads mutate shared state unsafely; fix with `synchronized` methods/blocks (mutual exclusion + visibility), `volatile` (visibility only), or `java.util.concurrent` locks. **Deadlock** needs 4 conditions: mutual exclusion, hold-and-wait, no preemption, circular wait — break any one to prevent it.

**Q: Map and Reduce in Python?** *(asked 2023)*
`map(f, iter)` applies f to every element → transform. `filter(f, iter)` keeps truthy. `reduce(f, iter)` folds to a single value (in `functools`) → aggregate: `reduce(lambda a,b: a+b, [1,2,3,4]) == 10`. Say "map transforms, reduce aggregates."

**Q: JDBC?** *(asked, off-campus 2021)*
Java's standard API for databases. 5 steps: 1) load driver (`Class.forName`), 2) get `Connection` from DriverManager (URL + credentials), 3) create `Statement`/`PreparedStatement` (prepared = precompiled, SQL-injection-safe), 4) `executeQuery` (SELECT → ResultSet) / `executeUpdate` (INSERT/UPDATE/DELETE), 5) close in reverse order (try-with-resources). **PreparedStatement** is the senior detail.

---

# PART 4 — DBMS / SQL (real MCQ topics + interview follow-ups)
> MCQs test "SQL query output", normalization, keys. Interviews add live SQL. Full normalization deep-dive: `../inter.md` §1; short tables: `../short.md`.

**Q: DELETE vs TRUNCATE vs DROP?** DELETE = DML, row-by-row, WHERE allowed, rollback-able, triggers fire. TRUNCATE = DDL, removes all rows fast (deallocates pages), no WHERE, typically non-rollback-able. DROP = DDL, removes the table itself (schema + data).

**Q: Primary key vs Unique key?** Both enforce uniqueness. PK: **one per table**, NOT NULL. Unique: many per table, allows (one) NULL in most engines.

**Q: WHERE vs HAVING?** WHERE filters **rows before** grouping; HAVING filters **groups after** aggregation. `SELECT dept, AVG(sal) FROM emp WHERE active=1 GROUP BY dept HAVING AVG(sal) > 50000;`

**Q: Join types?** INNER (matches only), LEFT (all left + matches), RIGHT, FULL (both + NULLs), CROSS (cartesian), SELF (join table to itself — e.g., employee→manager).

**Q: Types of keys?** Super ⊃ Candidate ⊃ Primary/Alternate; Foreign (references PK elsewhere); Composite (multi-column PK). Definitions: `../short.md` §2.

**Q: ACID?** Atomicity (all-or-nothing), Consistency (valid state → valid state), Isolation (concurrent = serial-equivalent), Durability (committed survives crash). Write one sentence each cold.

**Q: Write SQL: second-highest salary** *(classic live-coding DBMS)*
```sql
-- Method 1
SELECT MAX(salary) FROM employee
WHERE salary < (SELECT MAX(salary) FROM employee);
-- Method 2 (generic Nth: change OFFSET)
SELECT DISTINCT salary FROM employee
ORDER BY salary DESC LIMIT 1 OFFSET 1;
```
**Q: Find duplicate emails**
```sql
SELECT email, COUNT(*) c FROM users
GROUP BY email HAVING c > 1;
```
**Q: Indexes?** B+ tree structure that trades write cost for O(log n) lookups; helps WHERE/JOIN/ORDER BY columns; hurts INSERT/UPDATE; indexes don't help functions on columns (`WHERE UPPER(name)=...` skips the index).

---

# PART 5 — OPERATING SYSTEMS (MCQ topic + light interview grilling)
**Q: Process vs Thread?** Process = program in execution with its own memory space; thread = execution unit *within* a process, sharing heap/code but with own stack/registers. Threads: cheap to create, fast IPC (shared memory), but one crashing thread can corrupt others. Processes: isolated, safer, costlier communication.

**Q: Deadlock & conditions?** Two+ processes each waiting for a resource the other holds. 4 necessary conditions: mutual exclusion, hold-and-wait, no preemption, circular wait. Prevention = break one (e.g., resource ordering kills circular wait); Banker's algorithm = avoidance.

**Q: Mutex vs Semaphore?** Mutex = lock, one holder, must release (ownership). Semaphore = counter — binary (0/1, like mutex without ownership) or counting (N identical resources). Producer-consumer: counting semaphore for buffer slots + mutex for the buffer itself.

**Q: Paging / virtual memory?** Virtual memory gives each process the illusion of a big contiguous space; MMU maps pages (fixed-size blocks) to frames via page tables; demand paging loads pages on fault; LRU/FIFO approximate replacement; **thrashing** = too many page faults, system spends more time swapping than working.

**Q: Context switch?** Saving one process's CPU state (registers, PC) and restoring another's — pure overhead; threads switch cheaper than processes (same address space).

---

# PART 6 — COMPUTER NETWORKS (explicitly named in OA rounds + CCNA is on your resume — expect 1–2)
**Q: OSI vs TCP/IP?** OSI 7 layers — Physical (bits), Data Link (frames, MAC), Network (packets, IP, routing), Transport (segments, TCP/UDP), Session, Presentation, Application. TCP/IP condenses to 4: Link, Internet, Transport, Application. Mnemonic: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way.

**Q: TCP vs UDP?** TCP: connection-oriented, 3-way handshake (SYN, SYN-ACK, ACK), reliable, ordered, flow/congestion control — HTTP(S), SMTP, FTP. UDP: connectionless, no handshake, fast, no delivery guarantee — DNS, video, gaming, SNMP.

**Q: What happens when you type google.com?** (interview favorite) Browser cache → OS cache → DNS query (UDP:53) → get IP → TCP 3-way handshake → TLS handshake (HTTPS) → HTTP GET request → server responds → browser renders (HTML → DOM, CSS, JS) → caches. Practice saying it in ~45 seconds.

**Q: HTTP vs HTTPS?** HTTPS = HTTP + TLS: encryption, integrity, server authentication via certificates; port 443 vs 80.

**Q: IP address vs MAC address?** IP = logical, layer-3, changes with network; MAC = physical, layer-2, burned into NIC. ARP resolves IP→MAC.

**Q: Ports (spot-test):** HTTP 80, HTTPS 443, SMTP 25, DNS 53, DHCP 67, FTP 21. Full table: `../short.md`.

**Q: Hub vs Switch vs Router?** Hub = layer 1, broadcasts everything. Switch = layer 2, forwards by MAC. Router = layer 3, routes between networks by IP.

---

# PART 7 — CLOUD & API (real 2019 interview questions: "What is API? Tell me about cloud computing?")
**Q: What is an API?** Contract letting two software pieces talk: defined endpoints, inputs, outputs — implementation hidden. Web example: REST — `GET /accounts/123` returns JSON; the client never sees the database. Analogy: a restaurant menu — you order items; you don't enter the kitchen.

**Q: What is REST?** Resources addressed by URLs, standard HTTP verbs with meanings (GET safe, POST create, PUT replace, DELETE remove), stateless (each request carries everything needed), cacheable. Status codes: 200 ok, 201 created, 400 bad request, 401/403 auth, 404, 500 server error.

**Q: What is cloud computing?** Renting compute/storage/services over the internet, pay-per-use. Service models: **IaaS** (raw VMs — AWS EC2), **PaaS** (managed runtime — Heroku/App Engine), **SaaS** (finished app — Gmail/Office365). Deployment: public/private/hybrid. Benefits: no capital expense, elastic scale, global reach, managed reliability. Bank angle: *banks use private/hybrid clouds because regulation demands data control.*

---

# PART 8 — PROJECTS / RESUME (they grill this — 4 of 6 scraped experiences)
Expect, against your 4 projects (deep files: `Projects/*.md`, `SMTG.md`):
1. "Introduce yourself" → 60–90 s, end on a project.
2. "Which language are you most comfortable with and why?" → pick one, defend honestly.
3. "Explain your project to a non-technical person" → your 30-second pitch per project.
4. "What was the hardest problem, and how did you debug it?" → SMTG: RAG grounding; Micro: λ-sweep/CRS bug; Terrain: georeferencing artifacts; ClubVerse: named production gaps.
5. "Why this architecture / why this database?" → the "Why X not Y" tables in each project file.
6. "What would you improve?" → the honest-weaknesses lines (memorize one per project).
7. "Did you build it alone?" → claim only what you can whiteboard; teammates get credit.
**Rule:** never say a resume word you can't define; every tool named gets a question.

---

# PART 9 — HR & VALUES (real scraped questions + model answers)
> Long STAR stories: `../interviews/hr.md`. Company/values: `../inter.md` §3. Here: the exact questions that showed up + short scripts.

**Q: Why HSBC?** → *"Scale + stability + learning: technology that 40M+ customers rely on, a values-led culture (We get it done / We value difference / We take responsibility / We succeed together), and heavy investment in digital transformation — I get to build real systems and grow in a structured environment."*

**Q: Are you willing to relocate?** → "Yes — I understand the role has specific locations; which sites does this team sit in?" (Turning it into a question = engagement.)

**Q: Deadline you can't meet — compromise quality or deadline?** *(real, 2019)* → *"Neither silently. I'd flag it early with options: cut scope (which features move), add resources, or move the date. Shipping broken code to production is more expensive than being honest a week earlier — especially in banking, where a subtle bug is someone's money."*

**Q: What if a senior disagrees with you?** *(real, 2023)* → *"I'd assume they have context I don't, ask questions to understand, present my reasoning once with evidence, then commit to the decision — and if it fails, I'd have learned. Disagree-then-commit."*

**Q: An instance you went against your ethics?** *(real, 2019)* → Safe true answer: "I haven't been in a position where I compromised ethics — closest pressure was [academic deadline]; I chose to submit honest incomplete work and flag it rather than plagiarize. In the values round consistency matters more than drama."

**Q: What changes will you bring to HSBC?** *(real, 2019)* → *"As a trainee — energy, current academic knowledge (AI/ML, modern dev practices), and genuine curiosity; near-term I'd want to improve anything I touch with documentation and tests, which freshers are actually well-positioned to do."*

**Q: Rate your integrity — why?** *(real, 2019)* → Give one concrete example (e.g., the Microclimate project's audit culture: "I'd rather have three real numbers than thirty fabricated ones") — grounded beats self-praise.

**Q: What other interviews did you give and why weren't you selected?** *(real, 2019)* → Honest + learning-framed: name one, say what it taught you, no bitterness.

**Q: Tell me something not on your resume.** → Prepare one genuine thing (hobby, story, quirk) — never improvise this.

**Q: Who invented Java?** *(real — asked in HR, 2023, candidate was asked to Google-verify!)* → **James Gosling at Sun Microsystems, released 1995.** Bonus: Python — Guido van Rossum (1991); C — Dennis Ritchie (1972); C++ — Bjarne Stroustrup (1985); Java's slogan — "Write Once, Run Anywhere" (JVM).

**Q: Where do you see yourself in 3 years?** → *"Comfortable owning features end to end, deep in the domain (banking systems), mentoring newer joiners — depth first, then breadth."*

**Values-assessment round tips (Round 2):** it's eliminatory — answer as the same consistent person across paraphrased questions; they measure collaboration, integrity, inclusion, customer focus. Never pick "report it later/lone-wolf/avoid conflict" style options; pick engage-collaborate-escalate-properly options.

---

# PART 10 — RAPID-FIRE FACT SHEET (the night before)
| Fact | Answer |
|---|---|
| Java invented by | James Gosling, Sun Microsystems, 1995 |
| Java base class | `java.lang.Object` |
| Java purely OO? | No — primitives + static members |
| JDK vs JRE vs JVM | JDK = dev kit (compiler+JRE); JRE = runtime; JVM = executes bytecode |
| Java compiled or interpreted? | Both — compile to bytecode (.class), JVM interprets/JIT-compiles it |
| Java String immutable? | Yes — security, thread-safety, string-pool reuse; concatenation creates new objects (StringBuilder for loops) |
| `==` vs `.equals()` (Java) | `==` = references; `.equals()` = content (override with `hashCode()`) |
| Python: list vs tuple | mutable vs immutable; tuple hashable (dict keys) |
| Python `is` vs `==` | identity vs equality |
| C vs C++ | procedural vs OOP; C++ adds classes, inheritance, polymorphism, STL, exception handling |
| Array vs list (Python) | array = fixed-type contiguous (fast math); list = heterogeneous, dynamic references |
| Array vs linked list | O(1) random access vs O(n); LL cheap insertion/deletion; both O(n) search; cache-friendliness favors arrays in practice |
| Stack vs queue | LIFO vs FIFO; stack: call stack, undo, parentheses; queue: scheduling, BFS |
| BFS vs DFS | queue vs stack; BFS = shortest unweighted path/level-order; DFS = deep explore/topological/backtracking |
| O(1)<O(log n)<O(n)<O(n log n)<O(n²)<O(2ⁿ) | know one example of each: hash lookup, binary search, linear scan, merge sort, bubble sort, naive fib |
| Compile-time vs runtime errors | syntax/type caught by compiler; null deref, divide-by-zero, array bounds at runtime |

---

# PART 11 — PLAN FOR THE DAYS YOU HAVE
1. **Redo every Part 1 problem cold** (no peeking) — especially Rotting Oranges (asked twice!), reverse LL, sort 012, longest unique substring, spiral matrix. Redo the 7 in `hsbc-old.md` too.
2. **One language, decided.** Whatever you say, write linked lists + BFS + sliding window in it.
3. **Re-read `../inter.md` §10 (OOP worked example) and the OOP section above** — OOP questions appeared in 5 of 6 experiences.
4. **Projects:** re-read the one-page cards at the bottom of each `Projects/*.md`. Pick your lead project (SMTG) and rehearse the 2-minute version out loud.
5. **SQL:** write second-highest salary and find-duplicates from memory.
6. **HR:** fill the `[FILL]`s in `../interviews/hr.md`; rehearse Why-HSBC and deadline-vs-quality out loud.
7. **Values round:** consistent, collaborative, escalates-properly persona — it eliminates people.
8. **Questions to ask them:** "What does the training path for TSEs look like?" • "What stack does this team run in production?" • "How do teams here handle code review and testing culture?"

You have real questions, real solutions, and your own code to talk about. Go get it.
