# GoComet Full Stack Intern (Python FastAPI + React) - Complete Revision Bank

> Companion to `gocomet interview questions.md` (real questions with sources).
> One-stop revision sheet for the offline drive at GoComet's Bengaluru office: every topic the JD, the 2023-2026 interview reports and the 2026 assignment process touch, with interview-ready answers, code, SQL, puzzles and design templates.
> JD focus: **Python (FastAPI) + ReactJS + PostgreSQL + Neo4j (good to have) + Celery with RabbitMQ/Redis + REST APIs + Git + basic Docker/CI-CD + DSA/SQL/puzzles + project/assignment defense**.
> Drive facts (current notice): **Full Stack Intern, 35K/month stipend, 15-20 LPA CTC (PBC/FTE), Bangalore, offline drive at company office, CGPA 6.5+ with no active backlogs, 2027 batch BE CSE (CD/ISE/AIML/CY requested), deadline 8 AM 08/12/2026.** Reports from other drives mention a 12-month internship and 3-6 rounds - plan for the full loop until told otherwise.
> No fluff - read top to bottom, then re-read the marked **Rapid-fire** sections.

---

## 0. One-day plan

| Time | Do |
|---|---|
| Hour 1 | Section 1 (company + role) and Section 2 (process). Say "Why GoComet" and "Tell me about yourself" out loud 3 times. |
| Hours 2-4 | Section 3 DSA. Type out by hand: Group Anagrams, LRU Cache, 0/1 Knapsack, Subarray with Given Sum, Maximum Subarray, Number of Islands, Largest Rectangle in Histogram, Word Search, Restore IP Addresses, Stack with O(1) middle, difference of linked-list numbers. |
| Hour 5 | Section 4 SQL. Type the 12 queries and the Slipwise schema. Say indexing + EXPLAIN out loud. |
| Hour 6 | Section 6 System design + backend scenarios. Practise: autocomplete keyboard, URL shortener, slow API, rate limiter, deadlocks, logging, 10 GB upload, Redis, migration question. |
| Hour 7 | Section 5 Puzzles (1000 bottles, 3L/5L, 9 coins, cake, burning stick). Solve each aloud. |
| Hours 8-9 | Section 7 stack: FastAPI, React, PostgreSQL, Neo4j, Celery/RabbitMQ/Redis, Python, REST. Focus on Rapid-fire lists. |
| Hour 10 | Section 8 project/assignment defense + Section 9 HR/cofounder answers. Mock: answer 25 random rapid-fire questions without notes. Sleep. |

**Rules for the interview:** think out loud; ask clarifying questions before coding; always give brute force -> optimal with complexity; dry-run on an example; say "I have not used X, but here is how I would approach it"; be honest about your own project; keep 2 questions ready for every interviewer; if given a hint, listen and adapt.

---

## 1. Company and role

### GoComet in 10 lines (memorise)
- **What:** AI-native control platform for global logistics / supply-chain visibility and automation. Founded **2016**, HQ **Singapore**; offices in Atlanta, Dubai, Mumbai, **Bengaluru** and Japan.
- **Platform:** **Nova** is the adaptive layer that binds five products into one plan-execute-audit workflow:
  - **GoOrder** - order/PO management
  - **GoProcure** - freight procurement: RFQs, spot/contract quotes, reverse auctions, contract enforcement
  - **GoTrack** - shipment/container tracking, visibility, exceptions, port congestion
  - **GoShipment** - shipment execution/workflow
  - **GoInvoice** - freight invoice audit and reconciliation
- **Scale claims (2026):** 500+ enterprise deployments, 70+ countries, 50M+ shipments executed, 10M containers moved annually, $94B trade facilitated, $800M freight booked annually; customers include Honda, Mahindra, Coca-Cola, Dr Reddy's, General Mills, Unilever, ITC, Qatar Airways, Tata Motors, Sun Pharma.
- **Funding:** $7M Series A in Feb 2022 led by Rider Global and Atlas Ventures; CB Insights lists ~$20.56M raised over 6 rounds including a $5M Series B-II in June 2026. ~145 employees.
- **Role:** Full Stack Developer Intern - Python (FastAPI) + React; team works on production features, shipment workflows, APIs, frontend, background jobs, graph modelling. Potential for full-time placement (PBC/FTE). Stipend **35K/month** (current notice); CTC **15-20 LPA**. Work from **Bengaluru office**. 12-month internship commonly reported for full-stack intern drives.
- **Tech you will actually touch per JD:** FastAPI + ReactJS + PostgreSQL; Neo4j (good to have); Celery + RabbitMQ or Redis; Docker/CI-CD basics; Git. Note: older 2026 intern profile (LinkedIn, joined May 2026) mentions working on the shipment workflow product in Ruby on Rails - GoComet has multiple stacks; for **this** drive speak the **Python/FastAPI + React** stack.
- **Why GoComet (say this):** "GoComet is solving coordination for global trade - freight procurement, tracking, and invoice audit for 500+ enterprises. The full-stack intern role uses exactly the stack I have built with - FastAPI, React, PostgreSQL and async jobs - and lets me learn Neo4j/Celery on real production workflows. I want an early-career role where I own production features and can convert to full-time."

### What a Full Stack Developer Intern does (JD)
- Build REST APIs in Python (FastAPI).
- Build and maintain ReactJS components and frontend features.
- Use PostgreSQL for storage/queries; exposure to Neo4j graph modelling.
- Contribute to Celery background jobs with RabbitMQ or Redis.
- Write clean maintainable code, participate in code reviews, testing and debugging.
- Requirements: basic Python + one web framework (FastAPI/Flask/Django), React or modern frontend framework, relational DB (PostgreSQL preferred), willingness to learn Neo4j/Celery/RabbitMQ/Redis, problem-solving.
- Good to have: Git workflows, REST/JSON, Docker/CI-CD, cloud basics.

### Questions you should ask them
- What does a successful first 6 months look like for this intern on the FastAPI/React team?
- Which product area - GoOrder, GoProcure, GoTrack, GoShipment or GoInvoice - would I work on?
- How is feedback given and how does intern-to-full-time conversion work?
- What does the day-to-day deployment/review process look like?
- What does the 12-month internship structure look like (training, ownership, reviews)?

---

## 2. Process and what each round tests

**2026 most recent full-stack intern loop (Glassdoor, 12 Nov 2026):**
1. **Assignment** - 24-hour deadline (full-stack project). Build, run, README, demo.
2. **R1 Technical** - DSA + Assignment Discussion (they probe your code/logic).
3. **R2 Technical** - System Design + Scalability (backend/API/DB/scale).
4. **R3 Leadership** - Technical & Company Fit.
5. **Cofounder Round**.

**Other 2026 formats reported:**
- AccioJob centre assessment (OA) -> resume shortlist -> 2-day project submission -> Technical Rounds 1-3 -> aptitude -> cofounder (LinkedIn, joined May 2026).
- OA -> assignment -> 2 technical interviews (DSA, LLD, backend APIs) -> **Group Discussion** (Glassdoor Mar 2026).
- Some 2026 candidates had an **AI interview** right after the OA (asks about your highest-scoring problem + follow-ups); prepare by re-deriving your OA solutions.
- OAHelper Oct/Nov 2026: R1 pure DSA on shared editor (2 problems, test cases run); R2 projects + SQL/indexing + one coding problem OR projects + OOPS; R3 HR/managerial or senior manager fit check.

**What each round really tests**
| Round | What they ask | Signal they want |
|---|---|---|
| Assignment | Build a full-stack app in 24h/2 days | Shipping velocity, working end-to-end, clean commits, your own understanding |
| Technical R1 | 2 LeetCode-medium DSA on shared editor + project/assignment questions | Brute force -> optimal live, clean code, complexity, defence of your project |
| Technical R2 | System design + scalability; SQL joins/indexes; backend API; LLD (ATM/parking lot); puzzles | Structure, trade-offs, DB/index knowledge, communication |
| Managerial / HR | Why GoComet, internship expectations, fit | Genuine interest, stability, work-from-office, communication |
| Cofounder / Leadership | Behavioural + core CS + "what do you know about GoComet" | Ownership, curiosity, honesty, culture fit |

**Current drive notice says:** offline drive at company office; drive date TBA - so you may face pen-paper/whiteboard coding, a live shared-editor round, and face-to-face rounds. Be ready to write code by hand and explain without autocomplete.

**Recurring patterns to expect (2023-2026):** LeetCode-medium arrays/strings/DP/graphs; stack/queue and linked-list problems; LRU cache; group anagrams; 0/1 knapsack; SQL joins + indexing; design schema; puzzles (1000 bottles, water jug, coins, burning stick); projects deep-dive; GoComet's own products in "Why GoComet"; a schema/LLD/system-design question; final founder/manager fit round.

---

## 3. DSA and coding (reported questions + patterns)

### 3.1 What to master in one day
Priority order from the reports:
1. **Arrays/strings + hashmap/two pointers/sliding window** (Group Anagrams, Two Sum variants, Subarray with Given Sum, Maximum Subarray, Move Zeroes, finished string manipulation).
2. **DP** (0/1 Knapsack, house-robber/LIS style, grid paths; a "final discounted price" style DP appeared in 2026 OA and a harder DP cut a 2026 candidate in R1).
3. **Graphs/grids** (Number of Islands, BFS/DFS, connected components, shortest path BFS).
4. **Trees** (Binary Tree Maximum Path Sum, traversals, LCA basics).
5. **Stacks/queues/linked lists** (stack using queues, O(1) middle stack, LRU cache, linked-list subtraction).
6. **Backtracking** (Restore IP Addresses, Word Search, sign assignment to zero, 3Sum/4Sum).
7. **Heap/monotonic stack** (Largest Rectangle in Histogram, top-k).

### 3.2 Must-solve code (reported at GoComet)

**Group Anagrams** (GfG 2024)
```python
from collections import defaultdict
def group_anagrams(words):
    out = defaultdict(list)
    for w in words:
        out["".join(sorted(w))].append(w)
    return list(out.values())
# O(n * k log k); O(n*k) with count-key
```

**LRU Cache** (GfG 2023)
```python
from collections import OrderedDict
class LRUCache:
    def __init__(self, cap):
        self.cap, self.m = cap, OrderedDict()
    def get(self, k):
        if k not in self.m: return -1
        self.m.move_to_end(k)
        return self.m[k]
    def put(self, k, v):
        if k in self.m: self.m.move_to_end(k)
        self.m[k] = v
        if len(self.m) > self.cap: self.m.popitem(last=False)
    def delete(self, k): self.m.pop(k, None)
# Whiteboard version: dict key->Node + doubly linked list (head=MRU, tail=LRU). All O(1).
```

**Signs +/- to reach sum 0** (GfG 2023) - backtracking / subset-sum
```python
def zero_signs(a):
    total, n = sum(a), len(a)
    if total % 2: return -1
    target = total // 2
    def dfs(i, cur, path):
        if i == n: return path if cur == target else None
        if cur > target: return None
        r = dfs(i + 1, cur + a[i], path + ["+"])
        return r if r else dfs(i + 1, cur, path + ["-"])
    return dfs(0, 0, []) or -1
# O(2^n) worst, O(n*target) with memo/subset-sum DP
```

**Swap numbers inside words** (GfG 2023): `"simple5 10senta9ce" -> "simple5 9senta10ce"` - clarify the rule, tokenize on spaces, extract numeric runs as whole tokens (`\d+`), reorder them in ascending order across tokens while preserving non-numeric text, rebuild. Test with multi-digit numbers. State assumptions.

**Stack using queues** (GD 2023)
```python
from collections import deque
class Stack:
    def __init__(self): self.q = deque()
    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1): self.q.append(self.q.popleft())
    def pop(self): return self.q.popleft() if self.q else None
# O(n) push, O(1) pop; two-queue variant is O(1) amortized differently
```

**Stack with O(1) push/pop/findMiddle/deleteMiddle** (GD 2023)
```python
# Doubly linked list with mid pointer and size counter.
# push: insert at head; if size odd, mid = mid.prev
# pop: remove head; if size even after pop, mid = mid.next
# deleteMiddle: unlink mid; if size even -> mid = mid.prev else mid = mid.next; size -= 1
# O(1) time, O(n) space. Also mention two stacks / deque idea.
```

**Difference of two numbers as linked lists** (GD Jan 2025)
```python
def to_list(head):
    a = []
    while head: a.append(head.val); head = head.next
    return a
def subtract(h1, h2):
    # clarify order (most-significant first usually) and negative results
    n1 = int("".join(map(str, to_list(h1))))
    n2 = int("".join(map(str, to_list(h2))))
    d = abs(n1 - n2)
    dummy = cur = Node(0)
    for ch in str(d):
        cur.next = Node(int(ch)); cur = cur.next
    return dummy.next, (-1 if n1 < n2 else 1)
# Follow-up: do it digit-by-digit O(n+m) by reversing lists and subtracting with borrow.
```

**0/1 Knapsack** (GD Mar 2026)
```python
def knapsack(wt, val, W):
    dp = [0] * (W + 1)
    for w, v in zip(wt, val):
        for c in range(W, w - 1, -1):   # descending = each item once
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[W]
# O(n*W) time, O(W) space. Array greedy = Jump Game, Activity Selection, Merge Intervals, Max Subarray.
```

**Subarray With Given Sum** (OpenGrind/Naukri 2026)
```python
def subarray_sum(a, target):          # works with negatives
    seen = {0: -1}; pref = 0
    for i, x in enumerate(a):
        pref += x
        if pref - target in seen: return [seen[pref - target] + 1, i]
        seen.setdefault(pref, i)
    return []
# For positive numbers: sliding window O(1) space. O(n) time/space here.
```

**Maximum Subarray** (OpenGrind 2026)
```python
def max_subarray(a):
    best = cur = a[0]
    for x in a[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best
# Prefix sum + hashmap variant for "maximum subarray with sum K" or "count subarrays sum K".
```

**Binary Tree Maximum Path Sum** (OpenGrind 2026)
```python
def max_path_sum(root):
    best = float("-inf")
    def gain(node):
        nonlocal best
        if not node: return 0
        l = max(gain(node.left), 0)
        r = max(gain(node.right), 0)
        best = max(best, node.val + l + r)
        return node.val + max(l, r)
    gain(root)
    return best
# O(n) time, O(h) space
```

**Number of Islands** (OpenGrind 2026)
```python
def num_islands(grid):
    if not grid: return 0
    m, n, count = len(grid), len(grid[0]), 0
    from collections import deque
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "1":
                count += 1
                q = deque([(i, j)]); grid[i][j] = "0"
                while q:
                    r, c = q.popleft()
                    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"; q.append((nr, nc))
    return count
```

**Restore IP Addresses** (LC Jan 2025)
```python
def restore_ip(s):
    res = []
    def dfs(i, parts):
        if len(parts) == 4:
            if i == len(s): res.append(".".join(parts))
            return
        for j in range(i, min(i + 3, len(s))):
            seg = s[i:j+1]
            if seg[0] == "0" and len(seg) > 1: break
            if int(seg) <= 255: dfs(j + 1, parts + [seg])
    dfs(0, [])
    return res
```

**Largest Rectangle in Histogram** (Dataford/GD 2026)
```python
def largest_rect(h):
    h = h + [0]; st = []; best = 0
    for i, x in enumerate(h):
        while st and h[st[-1]] > x:
            height = h[st.pop()]
            left = st[-1] if st else -1
            best = max(best, height * (i - left - 1))
        st.append(i)
    return best
```

**Word Search** (Dataford 2026)
```python
def exist(board, word):
    m, n = len(board), len(board[0])
    def dfs(i, j, k):
        if k == len(word): return True
        if not (0 <= i < m and 0 <= j < n) or board[i][j] != word[k]: return False
        ch, board[i][j] = board[i][j], "#"
        ok = any(dfs(i+di, j+dj, k+1) for di, dj in ((1,0),(-1,0),(0,1),(0,-1)))
        board[i][j] = ch
        return ok
    return any(dfs(i, j, 0) for i in range(m) for j in range(n))
```

**Search in sorted matrix** (Dataford 2026; GD 2026): top-right start, move left if target smaller, down if bigger - O(m+n). Row-major sorted -> binary search O(log(mn)).

**Move zeros to end preserving order** (Dataford 2026)
```python
def move_zeroes(a):
    j = 0
    for i in range(len(a)):
        if a[i] != 0:
            a[i], a[j] = a[j], a[i]; j += 1
# O(n) time, O(1) space
```

**3Sum / Two Sum variants** (RogueWorkers 2026; Dataford 2026)
```python
def three_sum(nums):
    nums.sort(); res = []
    for i, x in enumerate(nums):
        if i and x == nums[i-1]: continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = x + nums[l] + nums[r]
            if s == 0:
                res.append([x, nums[l], nums[r]]); l += 1; r -= 1
                while l < r and nums[l] == nums[l-1]: l += 1
                while l < r and nums[r] == nums[r+1]: r -= 1
            elif s < 0: l += 1
            else: r -= 1
    return res
```

**Tower of Hanoi** (RogueWorkers 2026)
```python
def hanoi(n, src, aux, dst, moves):
    if n == 0: return
    hanoi(n-1, src, dst, aux, moves)
    moves.append((src, dst))
    hanoi(n-1, aux, src, dst, moves)
# 2^n - 1 moves; recurrence T(n) = 2T(n-1) + 1
```

**Basic CRUD API** (Dataford 2026) - see Section 7 FastAPI sample.

### 3.3 How to behave in the DSA round
1. **Clarify**: input constraints, sorted?, duplicates?, empty input, expected output format, can you mutate input?
2. **Examples**: write 2 examples incl. edge case.
3. **Brute force first**, state complexity.
4. **Optimal approach**: name the pattern and why it works; state time/space BEFORE coding.
5. **Code cleanly**: sensible names, helper functions, no dead code. If stuck, say the invariant.
6. **Dry-run** on an example.
7. **Offer follow-ups**: "I can reduce space by ... / handle duplicates by ...".
8. If the interviewer challenges you (Dataford: common rejection is not optimising live), listen and pivot; say "You're right, let me redesign the state."

---

## 4. SQL, DBMS and schema design

### 4.1 Joins - one-liner each
- INNER JOIN: rows matching in both tables.
- LEFT JOIN: all left rows + matched right (NULL if none).
- RIGHT JOIN: mirror of LEFT.
- FULL OUTER JOIN: all rows from both.
- CROSS JOIN: Cartesian product.
- SELF JOIN: table joined to itself (employee -> manager).
- SEMI/ANTI (conceptually): `EXISTS` / `NOT EXISTS`.

```sql
-- employees + departments
SELECT e.name, d.dept_name
FROM employees e JOIN departments d ON e.dept_id = d.dept_id;

-- employees earning more than their manager
SELECT e.name, e.salary, m.name AS manager, m.salary AS mgr_salary
FROM employees e JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;

-- departments with more than 3 employees + their salaries
SELECT e.name, e.salary
FROM employees e
JOIN (SELECT dept_id FROM employees GROUP BY dept_id HAVING COUNT(*) > 3) d
  ON e.dept_id = d.dept_id;

-- group by + order by (GfG 2023)
SELECT department, COUNT(*) AS headcount
FROM employees GROUP BY department ORDER BY headcount DESC;
```

### 4.2 High-probability SQL questions
```sql
-- 2nd highest salary (NULL-safe)
SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
-- or
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;

-- 3rd, 4th, 5th largest
SELECT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) rnk FROM employees
) t WHERE rnk BETWEEN 3 AND 5;

-- find duplicates
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;

-- delete duplicates keeping lowest id (Postgres)
DELETE FROM users a USING users b
WHERE a.id > b.id AND a.email = b.email;

-- employees above their department average (correlated subquery)
SELECT e.name, e.salary, e.dept_id
FROM employees e
WHERE e.salary > (SELECT AVG(salary) FROM employees x WHERE x.dept_id = e.dept_id);

-- top 2 salaries per department
SELECT * FROM (
  SELECT name, dept_id, salary,
         DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) rnk
  FROM employees
) t WHERE rnk <= 2;

-- count overlapping intervals per user (GfG 2022 question - concept still useful)
SELECT a.user_id, COUNT(*) AS overlapping
FROM employee_intervals a
JOIN employee_intervals b
  ON a.user_id = b.user_id AND a.id <> b.id
 AND a.start_date <= b.end_date AND b.start_date <= a.end_date
GROUP BY a.user_id;

-- users with no orders
SELECT u.id, u.name FROM users u
LEFT JOIN orders o ON o.user_id = u.id
WHERE o.id IS NULL;
```

### 4.3 Database indexing - behind the scenes (asked 2026)
- Index = separate sorted structure (usually **B-tree**) mapping key values -> row location (ctid/rowid). Turns a full sequential scan into a logarithmic/range lookup.
- PostgreSQL adds visibility info and uses **MVCC** (updates create new row versions); index entries point to heap tuples.
- **Composite index** `(a, b, c)`: obeys the **leftmost prefix rule** - usable for filters on `a`, `(a,b)`, `(a,b,c)`; not for `b` alone.
- **Covering index / INCLUDE columns**: query served from the index alone (index-only scan).
- **Partial index**: `CREATE INDEX ... WHERE status = 'active'` - smaller, cheaper for common filtered queries.
- **When an index hurts**: heavy INSERT/UPDATE/DELETE (every index maintained), low-selectivity columns, small tables, function applied on indexed column (`WHERE lower(email) = ...` unless expression index), leading wildcard `LIKE '%x'`, many unused indexes.
- **Read the plan**: `EXPLAIN (ANALYZE, BUFFERS) SELECT ...;` Watch for Seq Scan on a large table with a selective filter, bad row estimates, Nested Loop on big inputs, Sort spilling to disk.
- **N+1**: ORM lazy loads one query per parent. Fix with `JOIN`/`selectinload`/`joinedload` or batch query `WHERE user_id IN (...)`.
- **Keys**: PK unique + not null, FK enforces referential integrity, UNIQUE allows multiple NULLs in Postgres, CHECK for domain rules.

### 4.4 ACID, isolation, normalization
- **A**tomicity: all or nothing (rollback/WAL). **C**onsistency: constraints hold. **I**solation: concurrent transactions appear serial-ish. **D**urability: committed data survives crash (WAL/redo).
- Isolation levels: Read Uncommitted (not in Postgres), **Read Committed (Postgres default)** - sees committed rows per statement; Repeatable Read - transaction sees one snapshot; Serializable - as if serial, can abort with `40001`, retry.
- Read phenomena: dirty read, non-repeatable read, phantom read.
- **Normalization**: 1NF atomic values/no repeating groups; 2NF 1NF + no partial dependency on composite key; 3NF 2NF + no transitive dependency; BCNF every determinant is a candidate key. Denormalise deliberately for read-heavy reporting/counters.
- **PostgreSQL extras**: JSONB for flexible payloads (index with GIN), arrays, `ON CONFLICT DO UPDATE` (upsert), CTEs (`WITH`), window functions, `RETURNING`, `COPY` for bulk load, `VACUUM`/autovacuum, connection pooling (PgBouncer), read replicas, partitioning for huge time-series tables.

### 4.5 Schema design - Slipwise app (GD Jan 2025)
Ask first: "Is Slipwise a delivery-slip/packing-slip app, an expense-slip app, or a receipt scanner? Who creates slips and who reads them?" Then propose (delivery-slip interpretation):

```
users(id PK, name, email UNIQUE, phone, role, password_hash, created_at)
customers(id PK, name, phone, email, address, gstin, created_at)
slips(id PK, slip_no UNIQUE, customer_id FK, created_by FK users,
      status ENUM('draft','dispatched','delivered','returned','cancelled'),
      total_amount NUMERIC(12,2), notes, created_at, dispatched_at, delivered_at)
slip_items(id PK, slip_id FK, description, quantity INT CHECK (quantity > 0),
           unit_price NUMERIC(12,2))
payments(id PK, slip_id FK, amount, method, reference, paid_at)
slip_status_history(id PK, slip_id FK, status, changed_by FK, changed_at)
```
- Indexes: FK columns; `slips(customer_id, created_at DESC)`; `slips(status)` partial index for active slips; `slip_items(slip_id)`; `slip_status_history(slip_id, changed_at)`.
- Constraints: unique slip_no, CHECK amount >= 0, FK ON DELETE RESTRICT for customers.
- Scale notes: keyset pagination for slip list; cache dashboard counts; soft delete (`deleted_at`) for audit; status history table for audit trail (important in logistics/finance).
- Alternative interpretation (receipt scanner): `users, receipts(id, user_id, image_url, merchant, date, total, raw_json JSONB), receipt_items, categories, tags`. Mention OCR data in JSONB plus normalised totals.

### 4.6 Schema design - GoComet-style logistics (practise this too)
Entities for an RFQ / auction / shipment flow:
```
companies(id, name, type)                       -- shipper / vendor / carrier
users(id, company_id, name, email, role)
ports(id, code UNIQUE, name, country)           -- UN/LOCODE e.g. INNSA
lanes(id, origin_port_id, dest_port_id, mode)   -- ocean/air/road
enquiries(id, shipper_company_id, lane_id, shipping_date, status, created_at)
quotations(id, enquiry_id, vendor_company_id, carrier_id, cost_usd NUMERIC,
           valid_from DATE, valid_till DATE, created_at)
shipments(id, enquiry_id, winning_quote_id, status, booked_at, eta, created_at)
shipment_events(id, shipment_id, event_type, location, event_time, payload JSONB)
invoices(id, shipment_id, vendor_id, amount, currency, status, file_url, parsed_json JSONB)
audit_logs(id, actor_id, entity, entity_id, action, diff JSONB, created_at)
```
Key points to say: `quotations` valid-date range query `shipping_date BETWEEN valid_from AND valid_till`; index `(enquiry_id)`, `(vendor_company_id)`, and a GiST/range index on validity if needed; unique constraint on winning quote per shipment; monetary values NUMERIC (never float); idempotency key on booking; `tenant_id`/company_id filter everywhere for multi-tenant isolation; graph DB (Neo4j) could hold vendor-lane-carrier relationships for fast multi-hop recommendations while PostgreSQL remains the transactional source of truth.

### 4.7 Data migration answer (RogueWorkers 2026)
"If you had to change the data structure of existing data, how would you migrate the previous data and handle data flowing in during migration?"
Answer in phases:
1. **Add new alongside old** (new table/columns, nullable or defaulted, backward-compatible code).
2. **Dual-write** from application (or CDC/outbox) into both old and new representation; wrap in the same transaction or use an outbox + worker for eventual consistency.
3. **Backfill** historical rows in idempotent batches with a checkpoint (`WHERE id > :last AND migrated = false ORDER BY id LIMIT 5000`), pauseable and rate-limited; verify counts/checksums; run during low traffic.
4. **Shadow read** and compare old vs new results; alert on mismatch; fix bugs before switching reads.
5. **Switch reads** behind a feature flag; keep old path for fast rollback.
6. **Stop writes to old**, keep it for a soak period, then drop columns/tables in a later deploy (`expand -> migrate -> contract`).
Live traffic: all new writes must write both; events in a queue are consumed idempotently (dedupe key); schema changes are zero-downtime (add nullable column, backfill, add NOT VALID constraint, VALIDATE, then enforce). Always have a rollback plan and monitoring.

---

## 5. Puzzles (GoComet reports 2024-2026)

### 5.1 1000 bottles, 1 poisoned, rat dies after 1 hour, 1 hour to find it - minimum rats? (AB Oct 2024)
**10 rats.** Number bottles 0-999 in binary (10 bits). Rat i drinks from all bottles with bit i = 1. After an hour the dead-rat bitmask gives the bottle number. `ceil(log2(1000)) = 10`. Explain with a small example: 8 bottles need 3 rats (000-111).
Variants: if 2 rats can die at any time, same binary idea; if poison kills in 24h and you have 24h -> binary. If you have 2 rounds of tests, each rat has 3 states (dies round1/dies round2/alive) -> 3^n.

### 5.2 3L and 5L jugs -> measure 4L (GD Front End Developer page, updated 2024)
Fill 5 -> pour to 3 (2 left in 5) -> empty 3 -> pour 2 into 3 -> fill 5 -> pour 1 into 3 to fill it -> **4 remains in 5L jug**. Note: with 3 and 5 both gcd 1, any integer up to 5 is measurable. General method: BFS over states `(a, b)` if asked to generalise.

### 5.3 9 coins, one heavier, balance scale, minimum weighings (Dataford 2026; GD question bank 2025/26)
**2 weighings.** Split 3/3/3. Weigh 3 vs 3: if balance, heavy in the third 3; else in the heavier 3. Weigh 1 vs 1 from that group; balance -> third coin, else heavier side. 8 coins: weigh 3 vs 3; if balance compare remaining 2 (2 weighings total); else weigh 1 vs 1 from heavy group. `3^2 = 9` explains why 2 weighings suffice. Also know 12-coin classic variant (3 weighings) only if asked.

### 5.4 Cake into 8 equal pieces with 3 cuts (Dataford 2026)
Two perpendicular vertical cuts through the centre = 4 pieces; one horizontal cut through the middle = 8.

### 5.5 Burning stick / rope 30 minutes (Dataford 2026)
Light **both ends** of the stick -> burns in half the time (30 min if single-end burn is 60 min). For 45 min with two ropes: light rope A both ends + rope B one end; when A finishes (30 min), light B's other end -> B finishes 15 min later -> 45 min.
(Note: the Dataford wording says "length L burns at speed 60 km/hour" - treat it as the standard uneven-burning rope puzzle and state the assumption.)

### 5.6 Linear/binary search logic puzzles (GfG 2024)
- "Guess a number 1..1000 with higher/lower" -> binary search: 10 questions.
- "First bad version" -> binary search on monotonic predicate.
- "Find in rotated sorted array" -> modified binary search.
- "Egg drop / 2 eggs 100 floors" -> minimum 14 drops (`n(n+1)/2 >= 100`); drop at 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100, then linear scan with second egg.
- "Defective coin in 1 weighing from 10 stacks" -> take 1,2,...,10 coins from stacks; expected 550 g; deficit in grams = defective stack number.
- Always: restate, small cases, pattern, proof/why optimal, complexity.

### 5.7 General puzzle strategy
Ask constraints, try 2-3 small cases, look for binary/encoding, grouping into 3 for balance scales, invariants, worst-case minimisation, and general formula. Talk continuously; 2026 candidates say interviewers give hints and are chill. If clueless: "Let me try a smaller version first."

---

## 6. Backend, API and system design

### 6.1 REST API design checklist
- Resource nouns: `/shipments`, `/shipments/{id}`, `/enquiries/{id}/quotations`.
- Methods: GET (safe, cacheable), POST (create/non-idempotent, 201 + Location), PUT (full replace, idempotent), PATCH (partial), DELETE (204, idempotent).
- Status codes: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Validation Error, 429 Too Many Requests, 500 Internal Server Error.
- Idempotency: `Idempotency-Key` header for create/payment endpoints; store key + response, return same response on retry.
- Pagination: offset/limit for small admin lists; **cursor/keyset** (`?limit=20&cursor=...`) for large feeds.
- Filtering/sorting: whitelist fields, never interpolate SQL.
- Errors: consistent shape `{"error": {"code": "...", "message": "...", "details": [...]}}`.
- AuthN/AuthZ: JWT access token (short-lived) + refresh token, or server sessions; always authorise per resource/tenant (IDOR check).
- Validation on server (Pydantic), client for UX only.
- Versioning (`/api/v1/...`), CORS restricted to frontend origin, rate limits, request IDs, OpenAPI docs.

### 6.2 API performance / slow DB as data grows (LC 2025; Dataford 2026)
Debug order: measure (APM, slow query log, `EXPLAIN ANALYZE`, p95 latency) -> fix:
1. Missing/composite indexes; remove `SELECT *`; avoid functions on indexed columns.
2. Kill N+1 (joins / eager loading / batch IN).
3. Keyset pagination instead of large `OFFSET`.
4. Cache read-heavy data in Redis (cache-aside, TTL + jitter, invalidate on write, stampede lock).
5. Connection pooling (PgBouncer / SQLAlchemy pool), async I/O, smaller transactions, bulk inserts.
6. Read replicas for read scaling; partition/archive old shipments/events; materialized views for dashboards.
7. Async heavy work via Celery (reports, notifications, imports).
8. Add response compression, CDN for static assets, HTTP caching headers.
9. Protect downstream with timeouts, retries with backoff, circuit breaker.
10. Monitor after: latency, error rate, DB CPU/connections, cache hit ratio.

### 6.3 Rate limiting (LC 2025)
Problem: one client hammers API and affects others. Answer: per-user/API-key/IP limits + global concurrency protection; return **429** with `Retry-After`, `X-RateLimit-Limit/Remaining/Reset`.
Algorithms:
- Fixed window counter: simple, bursts at window boundaries.
- Sliding window log: exact timestamps, memory heavy.
- Sliding window counter: weighted previous+current window, good approximation.
- **Token bucket**: bucket size = burst capacity, tokens refill at rate; each request takes 1 token; best general fit. Redis + Lua atomic.
- Leaky bucket: queue + constant drain rate, smooths traffic.
Also mention: per-tenant quotas, gateway/WAF rate limiting, queue with backpressure, separate limits for expensive endpoints (exports/search), graceful degradation (shed low-priority traffic).

### 6.4 Deadlocks and race conditions (LC 2025)
- Deadlock conditions: mutual exclusion, hold-and-wait, no preemption, circular wait (all four needed).
- Detect: thread dump (`jstack`, `py-spy dump`, `gdb`), DB `pg_locks`/`pg_stat_activity` blocked queries, wait-for graph cycle detection, latency alarms.
- Prevent: global lock ordering, lock timeout / try-lock with backoff, acquire all locks up front, minimize lock scope, single-writer/actor/queue, optimistic concurrency (version column, compare-and-swap), DB transaction isolation + deadlock retry (`40001`/`40P01`).
- Race conditions: shared mutable state without synchronization; lost updates, check-then-act. Fix: mutex/atomic/CAS, immutable data, unique constraints, idempotent operations, transaction with row lock (`SELECT ... FOR UPDATE`), tests with concurrency.

### 6.5 Production logging redesign (LC 2025)
- Structured JSON logs to stdout: timestamp, level, service, version, env, request_id/trace_id, tenant/user_id, route, method, status, latency_ms, error.code, message, stack (no secrets/PII).
- Propagate correlation ID via middleware / OpenTelemetry; log at boundaries + errors, not every line.
- Log types: application/error, access logs, audit logs (who changed quote/shipment/invoice - critical for logistics/finance), security/auth logs, debug logs, slow query logs; plus metrics (Prometheus) and distributed traces (Jaeger/Tempo).
- Pipeline: collector (Fluent Bit/Vector) -> Elasticsearch/Loki/CloudWatch -> dashboards + alerts on error rate, p95 latency, 5xx spike. Sampling for high-volume debug logs; retention policies.
- Show you can debug: reproduce -> trace ID -> logs -> metrics -> isolate -> fix -> add regression test + alert.

### 6.6 10 GB file upload for 1M users (LC 2025)
Never stream huge files through the API server. Flow:
1. Client requests upload: `POST /uploads {filename, size, content_type, checksum}` -> API authorises, creates `upload_sessions` row, returns **pre-signed multipart URLs** (S3/GCS/Azure Blob) keyed by `tenant_id/upload_id/part_n`.
2. Client uploads chunks directly to object storage in parallel (5-100 MB parts), retries failed parts, tracks ETags.
3. Client completes: `POST /uploads/{id}/complete` with part list; storage assembles object; API verifies size/checksum.
4. Storage event / queue triggers async processing (virus scan, PDF/invoice parsing, thumbnails, metadata) via Celery; status endpoint lets client poll/SSE.
5. Abort endpoint / lifecycle rule cleans incomplete uploads.
Extras: per-user/tenant quotas + rate limits, resumability, TLS, signed short-lived URLs, CDN for downloads, idempotency, object metadata in DB, cost/lifecycle tiering, chunk integrity checks.

### 6.7 System design templates

**Template (use for any HLD):**
1. Clarify functional + non-functional requirements and scale estimates (users, QPS, data size, read/write ratio).
2. API contract (3-5 endpoints).
3. Data model + indexes.
4. High-level architecture diagram: client -> CDN/LB -> API (stateless, autoscaled) -> DB primary + replicas; cache; queue + workers; object storage; search; monitoring.
5. Deep dive on 1-2 hard parts (hot path, consistency, real-time).
6. Bottlenecks and scaling: sharding/partitioning, caching, async, replication, rate limits, failover, idempotency, observability.
7. Trade-offs explicitly.

**Autocomplete keyboard** (GfG 2024)
Trie with `children`, `is_end`, `top_k` at each node. Query walks prefix O(L) and returns precomputed top-k; suggestions ranked by frequency/recency. Scale: precompute top-k offline from search logs; cache popular prefixes in Redis; shard trie by prefix range; client-side local model + server sync; typo handling via edit distance/trigram; incremental updates batch-rebuild. Mention compressed trie/DAWG and memory estimates.

**URL shortener** (OpenGrind 2026)
`POST /shorten` -> base62(7 chars) from a distributed counter (Zookeeper/Snowflake/Redis ranges) or hash+salt; `codes(code PK, long_url, created_at, expires_at, owner_id)`; `GET /{code}` -> 301/302, cache hot codes in Redis, async click analytics via queue; rate limit creation, block malicious URLs, custom aliases with uniqueness check.

**Google Maps** (GD 2023)
Client -> API gateway -> Place/Search service (geospatial index: geohash/H3/QuadTree + Elasticsearch), Routing service (road graph, A*/contraction hierarchies, traffic weights), ETA/traffic ingestion (Kafka stream), tile CDN. Partition by geohash/region; cache tiles/routes; eventual consistency for traffic is acceptable; discuss offline maps and location privacy at high level.

**Ride-sharing multi-region** (Dataford 2026)
Location updates via WebSocket -> geo store (Redis GEO/H3/PostGIS); matching service finds nearest available drivers via geospatial index + async dispatch queue; trip state machine in trip service with idempotent transitions; pricing/surge; payments; notifications. Multi-region: cell-based deployment per city/region, replicate user/trip data, route to nearest region, event streaming for cross-region consistency, handle region failure.

**Chess** (Dataford 2026)
Board/pieces with movement strategy; Game validates legal moves (check, castling, en passant, promotion, checkmate/stalemate); authoritative game server with WebSocket, game room, move history for replay, matchmaking + Elo, timers.

**Car window** (Dataford 2026)
State machine per window (closed/opening/open/closing/blocked); inputs from local + master buttons over CAN bus; debounce; motor control with current-sense anti-pinch; child lock; fail-safe on power loss; idempotent commands; test edge cases.

**Social likes/comments** (Dataford 2026)
`likes(post_id, user_id, created_at)` PK composite; `comments(id, post_id, user_id, parent_id, body, created_at)` index `(post_id, created_at)`; counts in Redis + periodic flush or `post_counters` table; fan-out-on-write for home feeds, pull for celebrities; cursor pagination; idempotent like/unlike.

**GoComet domain:** shipment tracking dashboard
APIs: `GET /shipments?cursor=&status=&lane=`, `GET /shipments/{id}`, `POST /shipments/{id}/events` (webhook from carrier or internal), `POST /shipments/{id}/documents` (signed upload). DB: shipments, events, documents, companies; indexes on `(company_id, status, eta)`, `(shipment_id, event_time)`. Cache dashboard summaries; queue carrier webhooks -> normalise -> update event -> publish notification; real-time via SSE/WebSocket; audit log for status changes; multi-tenant authorisation on every query; scale reads with replicas + caching; Celery for invoice parsing and alerts.

### 6.8 LLD: ATM and Parking Lot (GD 2025)
**ATM:** classes `ATM`, `Card`, `Account`, `Bank`, `CashDispenser`, `Transaction`, `Receipt`; states IDLE -> CARD_INSERTED -> AUTHENTICATED -> TRANSACTING -> EJECT; flow authenticate (PIN hash check) -> select amount -> check balance/limit -> dispense notes -> debit account in a DB transaction -> print receipt. Use Strategy for dispenser denominations, State pattern for ATM states, locks/optimistic version to prevent double withdrawal, idempotency key for retries; handle insufficient cash, wrong PIN attempts, card retention.
**Parking Lot:** `ParkingLot`, `Floor`, `ParkingSpot` (size SMALL/MEDIUM/LARGE), `Vehicle` (MOTORCYCLE/CAR/TRUCK), `Ticket`, `Payment`, `PricingStrategy`. Allocation: free-list per spot type per floor; small vehicles prefer floor 1 compact then shared floor 2; large only floor 2; lock/atomic update to avoid double booking. Pricing: hourly rate by vehicle type, compute on exit from timestamps, payment before gate opens. DB tables: vehicles, spots(status), tickets(entry/exit, spot_id), payments. Scale: cache free counts, partition by lot, async payment/audit. Mention SOLID: single responsibility per class, Strategy for pricing/allocation, Factory for vehicle/spot, Observer for display boards.

### 6.9 LLD talking points
- Ask requirements/constraints, then list classes and responsibilities, then methods, then concurrency/persistence.
- Apply SOLID: single responsibility, open/closed (strategy), Liskov, interface segregation, dependency inversion.
- Patterns to name: Factory, Strategy, Observer, Repository, Singleton (cautions in tests/multithread), Builder.
- Always mention thread safety (`synchronized`/mutex/DB row lock/atomic) and how you would test.

---

## 7. Tech stack (JD-driven)

### 7.1 Python rapid-fire
- **List vs tuple:** mutable vs immutable; tuple hashable -> can be dict key/set member; tuple lighter/faster.
- **is vs ==:** identity vs value equality; `is` only for `None`/sentinels.
- **Shallow vs deep copy:** `copy.copy` copies outer container (nested objects shared); `copy.deepcopy` recursively copies.
- **Decorator:** function taking function returning wrapper; use `functools.wraps`; used for auth/logging/timing/retry.
- **Generator:** function with `yield`; lazy iteration; O(1) memory for streams; `next()`, `StopIteration`; generator expression `(x*x for x in a)`.
- **Context manager:** `with` calls `__enter__`/`__exit__` (or `@contextmanager`); closes files/DB sessions/locks even on exception.
- **`*args, **kwargs`:** positional/keyword varargs.
- **Comprehensions:** list/dict/set/generator; readable and faster than append loops.
- **GIL:** CPython allows only one thread to execute Python bytecode at a time -> CPU-bound needs `multiprocessing`; I/O-bound uses threads or `asyncio`. GIL will remain optional/free-threaded in newer CPython builds - say the basics.
- **Mutable default arg trap:** `def f(x=[])` shares the list across calls; use `None` then create list inside.
- **OOP:** class/object, inheritance/MRO, `super()`, encapsulation conventions (`_protected`, `__private` name-mangling), dunder methods (`__init__`, `__str__`, `__repr__`, `__len__`, `__iter__`), ABC/abstractmethods, dataclasses, `@property`, `@classmethod`, `@staticmethod`.
- **Exceptions:** `try/except/else/finally`; catch specific exceptions; raise custom; `raise ... from e`; don't swallow errors.
- **Memory:** reference counting + cyclic GC; `sys.getsizeof`; `__slots__` reduces per-instance memory; avoid giant copies in loops.
- **Async:** coroutine (`async def`), `await`, event loop (`asyncio.run`), `asyncio.gather`, `asyncio.to_thread` for blocking calls; not parallelism for CPU work.
- **Typing:** type hints, `Optional`, `List`/`list[...]`, `TypedDict`, `Protocol`, Pydantic models; helps FastAPI validation.
- **Testing:** `pytest`, fixtures, parametrisation, mocking (`unittest.mock`/`monkeypatch`), coverage.

### 7.2 FastAPI rapid-fire
| Question | Short answer |
|---|---|
| Built on? | Starlette (ASGI) + Pydantic (validation/serialisation) |
| ASGI vs WSGI? | Async event-loop concurrency + WebSockets/long-lived connections vs sync one-request-per-worker |
| How validation works? | Type hints/Pydantic model parse JSON body -> typed object or 422 with field details |
| Path/query/body? | Path from `/items/{id}`, query from `?skip=0` default params, body from Pydantic model parameter |
| `Depends()`? | Dependency injection: DB session, auth user, pagination; cached per request; overridable in tests |
| `async def` vs `def`? | `async def` on event loop (only await async I/O); plain `def` runs in threadpool for blocking libs |
| BackgroundTasks vs Celery? | In-process, no retry/persistence vs distributed durable retryable scheduled queue |
| Middleware? | Request/response wrappers: CORS, auth, request ID, logging, error handling |
| Routers? | `APIRouter` to split endpoints by domain, include with prefix/tags |
| Response model? | `response_model=` filters/serialises output; prevent leaking secrets |
| Docs? | Auto OpenAPI at `/docs` (Swagger) and `/redoc`, `/openapi.json` |
| Server? | Uvicorn ASGI server; Gunicorn with UvicornWorker for multi-process production |
| Testing? | `TestClient` (sync) / `httpx.AsyncClient` + pytest; override dependencies |
| Auth? | OAuth2PasswordBearer + JWT (python-jose/PyJWT) or session cookies; hash passwords with bcrypt/argon2 |
| DB? | SQLAlchemy 2.0 (sync or async) + Alembic migrations; asyncpg driver for async Postgres |

Minimal CRUD + async Postgres sketch:
```python
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase): pass
class Item(Base):
    __tablename__ = "items"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
class ItemOut(ItemIn):
    id: int
    model_config = {"from_attributes": True}

engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/db")
Session = async_sessionmaker(engine, expire_on_commit=False)
async def get_db():
    async with Session() as s:
        yield s

app = FastAPI(title="Shipments API")

@app.post("/items", response_model=ItemOut, status_code=201)
async def create_item(body: ItemIn, db: AsyncSession = Depends(get_db)):
    item = Item(name=body.name)
    db.add(item); await db.commit(); await db.refresh(item)
    return item

@app.get("/items/{item_id}", response_model=ItemOut)
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    item = await db.get(Item, item_id)
    if not item: raise HTTPException(status_code=404, detail="Not found")
    return item
```

### 7.3 React rapid-fire
- **Component:** function returning JSX; props read-only; state via hooks.
- **Virtual DOM:** React keeps a lightweight tree, diffs on re-render, patches minimal real DOM; keys help list reconciliation.
- **Hooks rules:** only top-level (not in loops/conditions), only in function components/custom hooks.
- **useState / useReducer:** local state; reducer for complex transitions.
- **useEffect:** side effects after render; dependency array controls runs; return cleanup (abort fetch, clear timer/subscription); avoid infinite loop (object/function deps).
- **useMemo / useCallback:** memoise expensive computed values / stable function refs (esp. passed to memo children); do not overuse.
- **useContext:** avoid prop drilling for auth/theme; re-renders consumers on value change - split contexts or use selector lib.
- **useRef:** DOM refs, storing mutable value without re-render, previous value.
- **Controlled vs uncontrolled:** value+onChange from state vs defaultValue + ref.
- **Props vs state:** props from parent (immutable), state owned by component; lift state when siblings need it.
- **Keys:** stable unique id; index keys break reorder/delete with local state.
- **Events:** synthetic events; pass functions not calls (`onClick={() => fn(id)}`).
- **Lists/forms:** map with key; controlled inputs; validation; show errors.
- **Data fetching:** fetch/axios in effect or React Query/SWR for caching, retries, loading/error state, mutation invalidation; abort on unmount; avoid waterfalls with parallel calls.
- **State management:** local state -> context -> Zustand/Redux for global; server state via React Query (preferred distinction).
- **Routing:** React Router (`BrowserRouter`, `Routes`, `Route`, `useParams`, `useNavigate`, protected routes).
- **Performance:** React.memo, useMemo/useCallback, virtualization for long lists (react-window), code splitting + React.lazy/Suspense, image lazy loading, debounce search, avoid unnecessary state in parent.
- **Error/loading/empty states:** always handle all three; error boundaries for render errors.
- **Accessibility:** semantic HTML, labels, alt text, keyboard focus, aria attributes.
- **TypeScript (good to have):** props interfaces, generics, `useState<T>`, optional chaining, union types.
- **Testing:** React Testing Library (render, screen, userEvent), Vitest/Jest, mock API (MSW).
- **Example useEffect fetch with cleanup:**
```jsx
useEffect(() => {
  const ctrl = new AbortController();
  setLoading(true);
  fetch(`/api/shipments/${id}`, { signal: ctrl.signal })
    .then(r => { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(setData)
    .catch(e => { if (e.name !== "AbortError") setError(e.message); })
    .finally(() => setLoading(false));
  return () => ctrl.abort();
}, [id]);
```

### 7.4 PostgreSQL rapid-fire
- **ACID** (see 4.4). **MVCC:** readers see snapshot, don't block writers; old row versions cleaned by VACUUM.
- **B-tree default index**; GIN for JSONB/arrays/full-text; BRIN for huge append-only; partial/covering/expression indexes.
- **Composite index** leftmost prefix. **EXPLAIN (ANALYZE, BUFFERS)**.
- **N+1** and fixes. **Keyset pagination** vs OFFSET.
- **Transactions:** `BEGIN; ... COMMIT;`/`ROLLBACK`; savepoints; row locks `SELECT ... FOR UPDATE`; advisory locks; retry on serialization failures.
- **Upsert:** `INSERT ... ON CONFLICT (key) DO UPDATE SET ... RETURNING *`.
- **JSONB:** `data->>'field'`, `@>` containment, GIN index; good for raw webhook payloads/OCR json; keep queryable fields in columns.
- **Window functions:** `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG/LEAD`, `SUM() OVER (PARTITION BY ...)`.
- **CTE:** `WITH recent AS (...) SELECT ...`; recursive CTE for trees/graphs in SQL.
- **Connection pooling:** PgBouncer/async pool; don't open connections per request.
- **Migrations:** Alembic/Flyway; zero-downtime expand-contract; never edit applied migration in prod.
- **Replication/partitioning:** streaming read replicas, declarative partitioning by range (time) or hash (tenant), archival.

### 7.5 Neo4j rapid-fire
- **Property graph:** nodes (labels, properties) + relationships (type, direction, properties); index-free adjacency makes traversal O(degree) per hop.
- **Cypher:** `MATCH (v:Vendor)-[q:QUOTED]->(l:Lane) WHERE q.cost < 5000 RETURN v.name, q.cost ORDER BY q.cost LIMIT 10`; `CREATE`, `MERGE` (upsert pattern), `DELETE/DETACH DELETE`, `SET`, `WITH`, variable-length paths `-[:ROUTE*1..5]->`, `shortestPath`.
- **Constraints/indexes:** `CREATE CONSTRAINT vendor_id IF NOT EXISTS FOR (v:Vendor) REQUIRE v.id IS UNIQUE;`; index on lookup property.
- **When to use:** highly connected data with variable-depth traversals - supply-chain vendor/lane/carrier networks, route options, fraud detection, recommendations, bill-of-materials, org graphs.
- **When not:** heavy transactional tabular data, strong schema, aggregations over huge flat tables -> PostgreSQL.
- **With GoComet:** e.g., vendor-lane-carrier relationships for quote recommendations/alternative routes; keep transactional source of truth in PostgreSQL and project graph views to Neo4j (sync via events/outbox). JD says good to have - say "I know the model and basic Cypher; I have not used it in production yet."

### 7.6 Celery + RabbitMQ/Redis rapid-fire
- **Architecture:** client -> broker (RabbitMQ/Redis) -> worker(s) -> optional result backend (Redis/DB); Celery Beat for periodic schedules; Flower for monitoring.
- **Call:** `task.delay(args)` / `apply_async(queue=..., countdown=..., retry=...)`; `@app.task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=3)`.
- **Idempotency:** retries can duplicate -> task should check a dedupe key/DB state before side effect (e.g., `if notification_sent: return`).
- **Reliability:** `acks_late=True` + `task_reject_on_worker_lost=True`, visibility timeout, dead-letter queue for poison messages, task time limits, graceful shutdown.
- **RabbitMQ vs Redis broker:** RabbitMQ has proper queues, exchanges (direct/topic/fanout), per-message acks, routing and durability; Redis is simpler/faster but pub/sub-style lists/streams need care for visibility/ack (Redis Streams better). Both work with Celery; use RabbitMQ when routing/durability matter, Redis when you also want cache/result backend simplicity.
- **When not Celery:** tiny fire-and-forget after response -> FastAPI BackgroundTasks; scheduled cron in one process could use APScheduler but Celery Beat scales better.
- **Use cases at GoComet:** notifications/emails, carrier webhook processing, invoice PDF parsing/reconciliation, bulk imports/exports, report generation, rate sync.

### 7.7 Redis rapid-fire
- **Data types:** string, list, hash, set, sorted set (leaderboards), stream, bitmap, HyperLogLog, geo.
- **Cache-aside pattern**; TTL + random jitter; invalidate on write or write-through; cache penetration (negative cache), stampede (lock/single-flight), avalanche (jittered TTL).
- **Eviction:** `noeviction`, `allkeys-lru`, `volatile-lru`, `allkeys-lfu`; set `maxmemory-policy`.
- **Distributed lock:** `SET lock_key token NX PX 30000`; release via Lua compare-and-del; lock watchdog; Redlock caveats.
- **Rate limiting:** `INCR key` + `EXPIRE`, or token bucket Lua.
- **Pub/Sub** for live notifications (not durable; use Streams/Kafka for durability).
- **Persistence:** RDB snapshots + AOF; not primary source of truth.

### 7.8 Docker / CI-CD / Git
- **Docker:** Dockerfile `FROM python:3.12-slim`, copy requirements first for layer cache, `pip install --no-cache-dir`, copy app, non-root user, `CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]`. Image = immutable snapshot; container = running instance. Compose for app + postgres + redis. Volumes for data; env/secrets injected not baked. `.dockerignore`.
- **CI/CD:** on PR -> lint (ruff/eslint) -> type check (mypy/tsc) -> tests (pytest/vitest) -> build image -> push registry -> deploy staging -> smoke tests -> manual approve prod; run migrations as a separate job before deploy; rollback strategy.
- **Git:** feature branch, small commits, conventional messages; `pull --rebase`; resolve conflict: edit markers, run tests, `git add`, `git rebase --continue`/commit; PR review; never force-push shared branch; `.gitignore` for env/venv/node_modules.

---

## 8. Project and assignment defense playbook

### 8.1 The 24-hour / 2-day full-stack assignment
Goal: **working end-to-end** > shiny UI. Build a vertical slice first.
- **Hour 0-1:** understand requirement, list 3-4 core user stories, pick stack (FastAPI + React + PostgreSQL + a small Redis/Celery piece if useful), draw schema + endpoints, create repo + README skeleton + `.env.example`.
- **Hours 1-5:** backend: models, migrations, CRUD + validation, auth (JWT or simple session), seed script, pytest for 2-3 critical paths.
- **Hours 5-11:** frontend: pages, routing, API client, list/create/edit views, loading/error/empty states, auth screen.
- **Hours 11-16:** the differentiating feature: search/filter + pagination, dashboard stats, background job (email/export), file upload, or real-time status via SSE/polling. Keep scope tight.
- **Hours 16-20:** UX polish, responsive layout, toast errors, form validation, edge cases.
- **Hours 20-22:** tests, Dockerfile/compose, README (setup, architecture, API table, screenshots, trade-offs, what I'd do next), deploy (Render/Railway/Fly/Vercel + managed Postgres) or clear local run instructions.
- **Hours 22-24:** smoke test from clean clone, record 3-5 min demo video, final commit.

### 8.2 Defence questions - prepare answers for every one
1. Why this stack/framework? Why FastAPI over Flask/Django? Why Postgres?
2. Draw your architecture and data flow for the main feature.
3. Show your schema; why these tables/keys/indexes? What would break at 1M rows?
4. Where is state managed in the frontend? Why? How do you handle loading/error?
5. How does auth work? Where is the token stored? How do you protect routes/APIs?
6. What was the hardest bug? How did you debug it?
7. What did you skip/cut and why? What would you build next?
8. How would you scale this to 1M users / 10x traffic? (cache, queues, replicas, pagination, object storage)
9. How did you test it? What edge cases did you handle?
10. Which part did you write vs copy/boilerplate? (Be honest; be able to explain every line.)
11. If you had another day, what would you improve and how would you measure it?
12. How would you add Redis / Celery / Neo4j to this? (Name one concrete use: cached dashboard, email worker, vendor-lane recommendation graph.)

### 8.3 Your existing projects - map to GoComet
For each project on your resume, prepare:
- 1-line problem + user + result.
- Architecture diagram from memory (frontend -> API -> DB/cache/queue -> external).
- Your exact contribution.
- 1 hard bug + debugging story.
- 1 scale/performance decision (index, pagination, cache, async job).
- What you'd change with 1 more week.
- Link to a GoComet use case: "A tracking dashboard like GoTrack", "quotation comparison like GoProcure", "invoice parser like GoInvoice", "notifications/async reports via Celery", "graph of vendors/lanes for routing".

### 8.4 How to talk when you don't know
"I have not used Neo4j in production, but I understand it is a property graph with index-free adjacency and Cypher; for GoComet's vendor-lane relationships I would model vendors, lanes and quotations as nodes/relationships and sync from PostgreSQL via events. I would love to learn it on the job." Never bluff - GoComet interviewers ask follow-ups and give hints.

---

## 9. HR, managerial and co-founder rounds

### 9.1 Tell me about yourself (45 seconds)
"Hi, I am <name>, final-year <branch> at <college>. I am strongest in Python/FastAPI, React and SQL, and I recently built <project> - <one line> - where I was responsible for <your part> and achieved <metric>. I am looking for a full-stack internship in Bengaluru where I can ship production code and learn from senior engineers, which is why GoComet's Python/FastAPI + React role fits me." Stop.

### 9.2 Why GoComet? (build from these)
- Product: AI-native logistics control platform (Nova + GoOrder, GoProcure, GoTrack, GoShipment, GoInvoice) used by 500+ enterprises in 70+ countries; real impact on freight cost and shipment execution.
- Stack/learning: FastAPI + React + PostgreSQL + Celery/RabbitMQ/Redis + Neo4j - matches what you've built and what you want to learn.
- Stage/ownership: early-career intern doing production work with mentorship and a path to full-time (PBC/FTE).
- Add a personal line: "In my <project> I built <FastAPI API / React dashboard / background job>, and I want to do that on real logistics workflows at scale."

### 9.3 STAR stories to prepare (4)
1. **Tight deadline / assignment-like project:** prioritised core features, delivered working end-to-end, cut scope, communicated.
2. **Hard technical bug:** reproduced, logs, isolated by hypothesis, fixed, added test.
3. **Conflict or feedback:** listened, compared options with evidence, committed to team decision / changed approach.
4. **Learned something fast:** e.g., learned FastAPI/React/Postgres or a library for a project; how you learned and shipped.

### 9.4 Common behaviourals and angles
| Question | Angle |
|---|---|
| Strengths / weaknesses | 2 strengths with evidence; 1 real weakness + concrete habit + progress |
| Why this role / internship expectations | Learn production stack, own features, contribute to logistics workflows; long-term convert to full-time |
| Where in 5 years | Full-stack engineer owning modules end to end, mentoring juniors |
| Relocation / work from office | "Yes - comfortable in Bengaluru, work from office, can join within 15 days" (if true; per notice) |
| Why should we hire you | Fundamentals (DSA/SQL) + shipped projects + ownership/learning speed, each with 1 line |
| Toughest challenge in life | Real, brief, focus on actions + lesson |
| Handling pressure / failure | Structure, small steps, ask specific questions, own the mistake, fix and prevent |
| Why startup not MNC | Broad ownership, faster feedback, real product impact, direct access to founders/leads |
| How long will you stay | Signal commitment without fake numbers: "I am looking at a long-term career and want to grow with the product I ship" |

### 9.5 Co-founder / leadership round
- Expect fit + motivation + honesty, plus possibly one core CS question or a quick puzzle (2025 report: cofounders interview = behavioural + core computer concepts; 2026: leadership & company fit, senior manager fit check, "what do you know about GoComet").
- Know the company cold: products, founders/office, scale claims, recent funding, why you want it. Have your questions ready.
- Be direct about your project role and weaknesses; show curiosity about logistics and the product; do not badmouth anyone; show you will work from office and commit to the internship.
- If asked "What do you know about GoComet?" answer with the 3-sentence company pitch from Section 1.

### 9.6 Do you have questions for us? (ask 2)
- What does a successful first 6 months look like for this intern on the FastAPI/React team?
- Which product area would I join and what does the day-to-day work look like?
- How is performance reviewed / how does the intern-to-FTE path work?
- What does deployment/code review look like on the team?

---

## 10. Rapid-fire one-liners

### Python / FastAPI
Q: GIL? Q: list vs tuple? Q: shallow vs deep copy? Q: decorator? Q: generator? Q: `with` / context manager? Q: `*args/**kwargs`? Q: mutable default arg bug? Q: `is` vs `==`? Q: `async def` vs `def` in FastAPI (event loop vs threadpool)? Q: FastAPI built on? Q: ASGI vs WSGI? Q: Pydantic validation -> 422? Q: `Depends`? Q: BackgroundTasks vs Celery? Q: FastAPI server (Uvicorn/Gunicorn UvicornWorker)? Q: how to test FastAPI (TestClient/httpx + dependency override)? Q: FastAPI auth (OAuth2 + JWT)? Q: why is blocking call in async def dangerous (stalls event loop)?

### React
Q: virtual DOM? Q: keys? Q: controlled vs uncontrolled? Q: props vs state? Q: lift state up? Q: useEffect dependencies + cleanup? Q: useMemo vs useCallback? Q: context vs props? Q: React Query purpose? Q: avoid re-render (memo, stable callbacks, split state)? Q: list rendering? Q: error boundary? Q: lazy loading/code splitting? Q: how to fetch + cancel (`AbortController`)?

### PostgreSQL / SQL
Q: ACID? Q: MVCC? Q: isolation levels? Q: index types and when each? Q: composite index leftmost prefix? Q: covering/partial/expression index? Q: when index hurts? Q: EXPLAIN ANALYZE? Q: N+1 and fix? Q: keyset vs offset pagination? Q: joins and self-join? Q: group by vs where vs having? Q: second highest salary? Q: delete duplicates? Q: upsert `ON CONFLICT`? Q: window function vs group by? Q: JSONB vs columns? Q: normalization 1NF-3NF/BCNF? Q: transaction isolation errors retry (`40001`)? Q: FK cascading? Q: connection pooling?

### Redis / Celery / RabbitMQ / Neo4j
Q: Redis data structures? Q: cache-aside? Q: cache stampede / penetration / avalanche fixes? Q: eviction policies? Q: distributed lock SET NX PX? Q: rate limit with Redis? Q: Celery broker vs result backend? Q: acks_late? Q: idempotent tasks? Q: retry with backoff? Q: RabbitMQ vs Redis broker? Q: Celery Beat? Q: Neo4j property graph / index-free adjacency? Q: Cypher MATCH/MERGE? Q: when graph vs relational? Q: how would you sync Postgres -> Neo4j (events/outbox)? Q: GoComet use case for graph (vendor-lane-carrier network)?

### Backend / system design / OS / CN
Q: REST methods + idempotency? Q: status codes 201/204/401/403/404/409/422/429? Q: JWT vs session? Q: pagination? Q: API versioning? Q: CORS? Q: rate limiting algorithms (token bucket vs fixed/sliding window vs leaky bucket)? Q: deadlock 4 conditions + prevention? Q: detect deadlock (thread dump, pg_locks, wait-for graph)? Q: race condition fix (mutex/CAS/atomic/DB lock/unique)? Q: logging redesign (structured JSON + trace id + types + central store)? Q: 10 GB upload (presigned multipart + queue)? Q: slow API checklist? Q: Redis use cases? Q: horizontal vs vertical scaling? Q: load balancer? Q: caching layers? Q: queue for slow work? Q: idempotency? Q: TCP vs UDP? Q: HTTP vs HTTPS/TLS? Q: process vs thread? Q: virtual memory/paging? Q: normalization?

### DSA
Q: Group Anagrams -> sort/count key bucket O(n k log k)? Q: LRU -> hashmap + DLL O(1)? Q: 0/1 Knapsack -> 1D dp descending O(nW)? Q: Subarray sum K -> prefix + hashmap O(n)? Q: Maximum subarray -> Kadane O(n)? Q: Binary Tree max path sum -> post-order gains O(n)? Q: Number of Islands -> flood fill O(mn)? Q: Largest rectangle histogram -> monotonic stack O(n)? Q: Word Search -> backtracking? Q: Restore IP -> backtracking 3 dots? Q: stack using queues -> push rotate O(n)/pop O(1)? Q: stack O(1) middle -> DLL + mid pointer? Q: sorted matrix search -> top-right O(m+n)? Q: move zeroes -> two pointers O(n) O(1)? Q: 3Sum -> sort + two pointers O(n^2)? Q: Tower of Hanoi -> 2^n - 1? Q: cycle in linked list -> Floyd slow/fast? Q: tree traversals inorder/pre/post/BFS? Q: top-k -> heap O(n log k)?

### Puzzles
Q: 1000 bottles 1 hour -> 10 rats binary? Q: 3L/5L -> 4L steps? Q: 9 coins heavier -> 2 weighings 3/3/3? Q: cake 8 pieces 3 cuts -> 2 vertical + 1 horizontal? Q: stick 30 min -> light both ends? Q: 2 eggs 100 floors -> 14 drops? Q: defective stack 10 coins -> 1 weighing 1..10 coins?

### GoComet-specific
Q: What is GoComet? Q: Name the five products + Nova? Q: Who are customers? Q: Why GoComet? Q: What does this intern role do? Q: What is the selection process (assignment -> R1 DSA+assignment -> R2 system design+scalability -> R3 leadership -> cofounder)? Q: What are your questions for us?

---

## 11. Source notes and discrepancies

- **Recency:** all interview questions in the companion file are from **2023 - Nov/Dec 2026** reports. Older 2021-2022 entries were excluded (e.g., GfG Apr 2022 SDE-2 experience, 2021 Glassdoor internship entries, Naukri Code360 Mar 2021 entries).
- **Stipend/CTC differs across drives:** the current notice says **35K/month, 15-20 LPA CTC**. 2026 OAHelper reports mention 40K/month for 6 months; AccioJob 2026 posts mention 30-35K/month and PPO 10-12 LPA; another AccioJob post mentions 35K and 12-month internship. Rely on the current drive notice, not old reports.
- **Process varies by drive:** 2026 reports show both AccioJob-centre OA + assignment + 3 virtual rounds, and on-campus OA + assignment + 2 technical + GD. The 12 Nov 2026 full-stack intern report is the closest match to this role: **24h assignment -> R1 DSA + assignment -> R2 System Design + Scalability -> R3 Leadership -> Cofounder**.
- **Where sources conflict or omit details:** I marked "not stated" instead of guessing. Dataford/OpenGrind/RogueWorkers are compiled guides that may include aggregated role guides; treat their extra questions as high-probability prep, not confirmed exact questions for this drive.
- **For the offline drive at the office:** be ready to code on paper/whiteboard, carry your resume/ID, dress smart-casual, arrive early, and be ready for face-to-face rounds and a possible assignment discussion.

### Main sources
- [GfG - GoComet Backend Developer Internship + Full Time (Oct 2024)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-backend-developer-internship-full-time/)
- [GfG - GoComet Interview Experience for SDE (May 2023)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-for-sde/)
- [Glassdoor - GoComet Interview Questions (updated Dec 2026)](https://www.glassdoor.co.in/Interview/GoComet-Interview-Questions-E1654627.htm)
- [Glassdoor - Full Stack Developer Intern – Python (FastAPI) + React (12 Nov 2026)](https://www.glassdoor.com/Interview/GoComet-Interview-E1654627-RVW106299422.htm)
- [Glassdoor - Full stack developer intern questions (2026 reports)](https://www.glassdoor.co.in/Interview/GoComet-Full-stack-developer-intern-Interview-Questions-EI_IE1654627.0,7_KO8,35.htm)
- [Glassdoor - Backend Intern / Software Engineer Backend Intern questions (2024-2026)](https://www.glassdoor.co.in/Interview/GoComet-Software-Engineer-Backend-Intern-Interview-Questions-EI_IE1654627.0,7_KO8,40.htm)
- [OAHelper - GoComet interview experiences (Oct-Nov 2026)](https://www.oahelper.in/interview-experiences/gocomet)
- [AmbitionBox - GoComet Software Developer (Oct 2024)](https://www.ambitionbox.com/interviews/gocomet-interview-questions/software-developer)
- [LeetCode Discuss - GoComet SDE-2 Technical Interview (Jan 2025)](https://leetcode.com/discuss/post/6297637/gocomet-sde-2-technical-interview-by-nit-iwj3/)
- [Dataford - GoComet Full Stack Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/full-stack-engineer)
- [Dataford - GoComet Software Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/software-engineer)
- [Dataford - GoComet Backend Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/backend-engineer)
- [Dataford - GoComet Customer Success Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/customer-success-engineer)
- [OpenGrind - GoComet interview questions (Dec 2026)](https://opengrind.dev/companies/gocomet)
- [RogueWorkers - GoComet interviews (2026)](https://rogueworkers.com/company/gocomet/interviews)
- [EngineBogie - GoComet SDE-2 take-home (2026)](https://enginebogie.com/interview/experience/go-comet-software-development-engineer-2/1685)
- [LinkedIn - AccioJob x GoComet Full Stack Intern drive (2026)](https://www.linkedin.com/posts/acciojob_exciting-hiring-opportunity-alert-acciojob-activity-7449764488800821248-tJ0X)
- [LinkedIn - GoComet Full Stack Intern (joined May 2026) process thread](https://linkedin.com/in/webdevmsaad)
- [GoComet - About](https://www.gocomet.com/company/about) | [Products](https://www.gocomet.com/products) | [llms.txt](https://www.gocomet.com/llms.txt)
- [PRNewswire - GoComet raises $7M Series A (2022)](https://www.prnewswire.com/news-releases/gocomet-raises-7-million-series-a-funding-301477645.html)
- [CB Insights - GoComet financials](https://www.cbinsights.com/company/gocomet/financials)
