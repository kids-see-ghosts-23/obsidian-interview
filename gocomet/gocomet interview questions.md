# GoComet Full Stack Intern (Python FastAPI + React) - Interview Questions with Answers

> OA excluded. This file covers only the interview-stage rounds: technical/DSA, assignment & project defense, SQL/DBMS, system design/LLD, puzzles, post-OA AI interview follow-ups, and leadership / co-founder / HR rounds.
> Recency rule applied: only reports dated **2023 - Nov/Dec 2026** (roughly the last 4 years) are included. Older reports (2021 entries, the Apr 2022 GfG SDE-2 experience, pre-2023 Glassdoor entries) were deliberately left out.
> Every question has a short answer and its source beside it. Where a source does not state a year or place, I say so instead of guessing.
> Source labels: GfG = GeeksforGeeks candidate experience; GD = Glassdoor candidate report; AB = AmbitionBox candidate report; OAHelper = OAHelper interview report; LC = LeetCode Discuss; Dataford = compiled GoComet interview guide (2026); RogueWorkers = compiled GoComet recent questions (2026); OpenGrind = compiled GoComet reports (Dec 2026); LinkedIn/AccioJob = 2026 hiring-drive posts.
> JD-driven questions (not directly reported in a GoComet interview) are marked clearly in Section 7.

---

## 0. What the 2026 process looks like (context for the rounds below)

- **Full Stack Developer Intern – Python (FastAPI) + React (GD, 12 Nov 2026, applied through university, took 4 days):**
  - Assignment - 24-hour deadline
  - R1 - Technical Round - DSA + Assignment Discussion
  - R2 - Technical Round - System Design + Scalability
  - R3 - Leadership Round - Technical & Company Fit
  - Cofounder Round
- **SDE-2 (GD, interview Jan 2026, offer accepted):** Coding Round (Mettle assessment) -> **Day at Work Interview** -> assignment where you submit HLD + LLD and defend them in depth with follow-ups; interviewer supportive.
- **Software Engineer Backend Intern (GD, Mar 2026):** OA -> assignment round -> **two technical interviews (DSA, low-level design, backend APIs)** -> **group discussion (GD)** on communication, problem-solving and teamwork. Question reported: 0/1 Knapsack + array greedy, then API/backend small questions.
- **SDE Intern (OAHelper, 29 Oct & 31 Oct 2026, both selected):** Technical R1 pure DSA (2 problems on shared editor, test cases run) -> R2 projects + SQL/indexing + one more coding question (one candidate), or projects + OOPS (other candidate) -> R3 HR/managerial or senior manager fit check.
- **Software Engineer Intern (OAHelper, 18 Nov 2026, rejected):** Technical R1 array manipulation + harder DP; rejection after R1. Round 2 would have been projects + core CS.
- **AccioJob x GoComet 2026 drive posts (LinkedIn/Instagram, 2026):** Assessment at AccioJob skill centre -> Coding Assignment + 3 rounds (Assignment Review / Leadership / Cofounder Round). One 2026 hire (LinkedIn, joined May 2026) listed: AI test & interview -> resume shortlist -> 2-day project submission -> Technical Rounds 1-3 -> aptitude round -> co-founder interview.
- **Recurring themes across 2023-2026:** LeetCode-medium DSA on a shared editor, SQL joins + indexing, project deep-dive, a schema/LLD or system-design question, 1-2 puzzles, and a final co-founder/managerial fit round. One 2026 guide says the most common rejection reason is failing to move from brute force to an optimal approach live.

---

## 1. Company, role and motivation

**1.1 What do you know about GoComet?**
Source: RogueWorkers - GoComet recent interview questions (2026); GD - GoComet Customer Success Manager (2025); GoComet website (2026).
Answer: GoComet is a Singapore-headquartered AI-native logistics/supply-chain SaaS platform founded in 2016. It helps enterprises run freight end to end - planning, procurement, shipment execution, tracking and invoice audit - on five products bound by **Nova**: GoOrder (order management), GoProcure (RFQ + reverse-auction freight procurement), GoTrack (shipment visibility), GoShipment (execution) and GoInvoice (invoice audit/reconciliation). It claims 500+ enterprise customers in 70+ countries and customers like Honda, Mahindra, Coca-Cola, Unilever, ITC, Tata Motors and Qatar Airways. It has a Bengaluru office where this role sits. One-line version: "GoComet builds an AI-native control platform for global logistics - freight procurement, shipment tracking and invoice auditing - and this team builds the full-stack web product in Python/FastAPI and React."

**1.2 Why GoComet? / Why this role?**
Source: GD - GoComet Customer Success Manager (2025) asked "Why Gocomet?"; OAHelper - SDE Intern (31 Oct 2026) final manager round discussed internship expectations; GD - Full Stack Developer Intern (12 Nov 2026) had a Leadership / Technical & Company Fit round.
Answer: Tie three things: (1) the product - real, high-scale B2B logistics with measurable impact (freight cost, OTIF, audit); (2) the stack - Python/FastAPI + React + PostgreSQL + async jobs is exactly what you have built with, and the chance to learn Neo4j/Celery/RabbitMQ/Redis; (3) ownership at an early-career stage - interns work on production code and can convert to full-time (PBC/FTE) after a 12-month internship. Add one line from your own project.

**1.3 Why should we hire you / what do you bring?**
Source: GD - Customer Success Manager (2025) behaviourals; OAHelper 2026 final manager round (fit check + internship expectations).
Answer: Give three evidence-backed lines: strong DSA/SQL fundamentals (cite a contest/rating or project), full-stack shipping experience (FastAPI/React/Postgres project you deployed), and ownership/learning speed (a bug or feature you shipped and measured). End with willingness to work from the Bengaluru office and commit to the 12-month internship.

**1.4 What does a Full Stack Developer Intern do here?**
Source: Attached JD (2026); GD - Full Stack Developer Intern (12 Nov 2026).
Answer: Build REST APIs in Python/FastAPI, ReactJS components, work with PostgreSQL, learn Neo4j for graph modelling and Celery with RabbitMQ/Redis for background jobs, write clean maintainable code, participate in reviews, testing and debugging. In GoComet's context that means shipment workflow features: procurement/quotation flows, tracking dashboards, notifications, invoice reconciliation jobs and multi-tenant enterprise workflows.

---

## 2. DSA and coding (reported in interviews)

**2.1 Group Anagrams.**
Source: GfG - GoComet Backend Developer Internship + Full Time, on-campus (Oct 2024), Round 2 Technical Interview.
Answer: Bucket words by sorted characters or character-count tuple.
```python
from collections import defaultdict
def group_anagrams(words):
    buckets = defaultdict(list)
    for w in words:
        buckets["".join(sorted(w))].append(w)
    return list(buckets.values())
```
O(n * k log k) with sorting (k = word length); O(n * k) using a 26-count key.

**2.2 Implement an LRU cache with fixed capacity using a hash map + doubly linked list: get(key), put(key, value), delete(key).**
Source: GfG - GoComet Interview Experience for SDE (May 2023), coding round / interview.
Answer: `dict` key -> node plus doubly linked list of recency; `get` moves node to head; `put` inserts at head and evicts tail; all O(1). Python shortcut: `OrderedDict` with `move_to_end` and `popitem(last=False)`. Be ready to write the node-based version on a whiteboard.

**2.3 Given [2,3,5,5], assign +/- signs to reach sum 0; return the signs, else -1.**
Source: GfG - GoComet Interview Experience for SDE (May 2023).
Answer: Backtracking (or subset-sum DP): choose + or - for each element with pruning on the remaining absolute sum.
```python
def signs(a):
    total, n = sum(a), len(a)
    if total % 2: return -1
    target = total // 2
    def dfs(i, cur, out):
        if i == n: return out if cur == target else None
        if cur > target: return None
        r = dfs(i + 1, cur + a[i], out + ["+"])
        return r if r else dfs(i + 1, cur, out + ["-"])
    res = dfs(0, 0, [])
    return res if res else -1
```
Say the complexity: O(2^n) worst case, O(n * target) with memoisation/subset-sum DP.

**2.4 Modify a string by swapping any number present in a word: "simple5 10senta9ce" -> "simple5 9senta10ce".**
Source: GfG - GoComet Interview Experience for SDE (May 2023).
Answer: Clarify the rule out loud (numbers occurring inside a token get sorted/reordered across the token boundary - the example moves `10` and `9` so the numbers are in ascending order across the string while words stay intact). Tokenize, extract numeric substrings, reinsert in the required order; handle multi-digit numbers as whole tokens. State assumptions before coding.

**2.5 Create a stack using queues.**
Source: GD - GoComet Software Development Engineer (SDE), Jalandhar (interviewed Jun 2023).
Answer: One-queue method: on `push(x)`, enqueue x and rotate the queue (dequeue + enqueue) size-1 times; `pop` is dequeue; O(n) push, O(1) pop. Two-queue method is also fine - say the trade-off.

**2.6 Implement a stack with push(), pop(), findMiddle(), deleteMiddle() all in O(1).**
Source: GD - GoComet Software Development Engineer (SDE), Bengaluru (interviewed Jul 2023).
Answer: Doubly linked list with a `mid` pointer and a `size` counter. On push/pop update `mid` (move forward when size odd, backward when even). `deleteMiddle` unlinks `mid` and updates it with the same parity rule. O(1) time, O(n) space.

**2.7 Given two numbers represented as linked lists (each digit a node), find the difference between the numbers.**
Source: GD - GoComet Backend Developer Intern (24 Jan 2025), Technical round.
Answer: Ask whether lists are least-significant-first, and whether the result can be negative. Approach: reverse both lists (or recurse) to align from the least-significant end, subtract digit by digit with borrow, build the result list, strip leading zeros. O(n + m) time, O(max(n, m)) space; mention you could reverse in place / use recursion.

**2.8 0/1 Knapsack and array greedy questions.**
Source: GD - GoComet Software Engineer, Backend Intern (24 Mar 2026), Technical interviews (reported question: "0/1 Knapsack and array greedy questions then API references small backend questions").
Answer: 0/1 Knapsack: `dp[w] = max value with capacity w`; iterate items outer, capacity descending (so each item used once): `for w in range(W, wt-1, -1): dp[w] = max(dp[w], dp[w-wt] + val)`. O(nW) time, O(W) space. Array greedy: know jump game, max subarray (Kadane, also DP), activity selection, merge intervals, minimum platforms; say why greedy works and give a counterexample when it does not.

**2.9 Array manipulation problem (solved), then a harder DP problem (had brute force + optimisation ideas but could not code optimal in time).**
Source: OAHelper - GoComet Software Engineer Intern (18 Nov 2026), Technical R1.
Answer: The pattern is what matters: restate, give brute force + complexity, define the DP state and transition, then code. Practice time-boxed: 10 min think, 15 min code, dry-run on 3 cases. The candidate's own advice: practise more DP and quick optimisation.

**2.10 Two DSA problems: one medium array problem + one string manipulation problem; coded on shared editor.**
Source: OAHelper - GoComet SDE Intern (31 Oct 2026, selected), Technical R1.
Answer: Expect a LeetCode-medium array (sliding window / prefix sum / two pointers / hashmap) and a string problem (two pointers, frequency map, parsing, or anagram-style). Talk through approach first, then code and dry-run.

**2.11 Two DSA problems: one medium array + one graph traversal; test cases run on shared editor.**
Source: OAHelper - GoComet Software Engineer Intern (29 Oct 2026, selected), Technical R1.
Answer: Have BFS/DFS, connected components / Number of Islands and grid traversal ready. For graphs: adjacency list, visited set/array, iterative BFS with `deque` to avoid recursion limits. Write clean function signatures and test edge cases (empty, disconnected, single node).

**2.12 A variation of the "Radio Waves" problem.**
Source: OAHelper - GoComet Software Engineer Intern (29 Oct 2026, selected), Technical R2 (mix of DSA + projects).
Answer: Ask for the exact statement and constraints, show the brute force, then optimise with the appropriate structure (grid/graph BFS/DFS or DP depending on the variant). Keep the same interview discipline: clarify -> examples -> approach -> complexity -> code -> dry-run.

**2.13 Restore IP Addresses.**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025), 30-minute coding segment.
Answer: Backtracking: place 3 dots, each segment 1-3 digits, no leading zeros unless single "0", value <= 255; prune when remaining characters cannot fill remaining segments. Typical LC 93.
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
            if int(seg) <= 255:
                dfs(j + 1, parts + [seg])
    dfs(0, [])
    return res
```

**2.14 Subarray With Given Sum.**
Source: OpenGrind - GoComet most asked in last 12 months (Dec 2026); Naukri Code 360 GoComet interview bundle (accessed Dec 2026).
Answer: For positive numbers: sliding window. For arbitrary integers: prefix sum + hash map of prefix -> earliest index; check `prefix - target` seen.
```python
def subarray_sum(a, target):
    seen = {0: -1}; pref = 0
    for i, x in enumerate(a):
        pref += x
        if pref - target in seen: return [seen[pref - target] + 1, i]
        seen.setdefault(pref, i)
    return []
```
O(n) time and space.

**2.15 Binary Tree Maximum Path Sum.**
Source: OpenGrind - GoComet most asked in last 12 months (Dec 2026).
Answer: Post-order DFS returning the max downward gain; at each node update global answer with `left_gain + node.val + right_gain`, and return `node.val + max(left_gain, right_gain, 0)`. Careful with negative values; O(n).

**2.16 Maximum Subarray (Kadane's algorithm).**
Source: OpenGrind - GoComet most asked in last 12 months (Dec 2026); Dataford - GoComet Software Engineer guide (2026) lists "maximum subarray with sum K" (prefix sum variant).
Answer: Kadane: `cur = max(x, cur + x); best = max(best, cur)` - O(n), O(1). For "subarray with sum K": prefix sum + hash map counting prefix frequencies - O(n). Mention divide-and-conquer variant if asked.

**2.17 Number of Islands.**
Source: OpenGrind - GoComet most asked in last 12 months (Dec 2026).
Answer: Grid DFS/BFS: for each unvisited '1', increment count and flood-fill neighbours marking visited (or union-find). O(m*n) time and space. Related: "graph traversal question" reported by OAHelper (29 Oct 2026).

**2.18 3Sum (and "codify 3 sum and Tower of Hanoi").**
Source: RogueWorkers - GoComet recent interview questions (2026).
Answer: Sort + fix one index + two pointers with duplicate skipping; O(n^2) time, O(1) extra space (excluding sort). Tower of Hanoi: recursive `move(n-1, src, aux, dst)`, move disk, `move(n-1, aux, dst, src)`; O(2^n) moves - explain the recurrence.

**2.19 Largest Rectangle in Histogram.**
Source: Dataford - GoComet Full Stack Engineer guide (2026) lists it as a common full-stack question; GD - Full stack developer intern (2 Jul 2026) saw it in their online test + AI interview, so also be ready to explain it.
Answer: Monotonic increasing stack of indices; when a lower bar arrives, pop the taller bar and compute `height * (i - left_smaller - 1)`; append sentinel 0. O(n) time, O(n) space.
```python
def largest_rect(h):
    h = h + [0]; st = []; best = 0
    for i, x in enumerate(h):
        while st and h[st[-1]] > x:
            hh = h[st.pop()]
            left = st[-1] if st else -1
            best = max(best, hh * (i - left - 1))
        st.append(i)
    return best
```

**2.20 Word Search.**
Source: Dataford - GoComet Full Stack Engineer guide (2026); also appeared in a 2026 full stack intern Glassdoor report's online test + AI explanation round.
Answer: Backtracking on grid: start DFS from each cell matching word[0], mark cell visited (temporarily change char), explore 4 directions for next index, restore. O(m*n*4^L) worst case; prune when remaining cells cannot fit the remaining word.

**2.21 Find an element in a sorted matrix.**
Source: Dataford - GoComet Full Stack Engineer guide (2026); GD - Full stack developer intern (20 May 2026) question listed "Find an element index in sorted matrix, Graph question" (reported around their online test / AI interview).
Answer: If rows and columns are sorted, start top-right: if `target == a[r][c]` return; if `target < a[r][c]` move left; else move down. O(m+n). If the matrix is globally sorted row-major, binary search on index 0..m*n-1 mapping `a[mid//n][mid%n]` - O(log(mn)).

**2.22 Place zeros at the end of an array without changing the relative order of non-zero elements.**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Two pointers: `j` = next non-zero position; for each i, if `a[i] != 0`, swap `a[i], a[j]` and `j += 1`. O(n) time, O(1) space. (Same as Move Zeroes / keeping relative order stable.)

**2.23 Tricky variations of Two Sum.**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Be ready for: sorted input (two pointers O(1) space), return all unique pairs (sort + two pointers + duplicate skip), return indices (hash map one pass), duplicates allowed, 3Sum/4Sum reductions, subarray sum K (prefix map). Always clarify "same element twice?" and duplicate handling.

**2.24 DNA sequencing (medium DSA) + design a schema.**
Source: AB - GoComet Software Developer (interviewed Oct 2024), Round 2 Technical.
Answer: String-based DSA puzzle (typically substring/edit-distance/LCS/frequency/trie style) - restate and give a DP or sliding-window solution with complexity; then draw entities for the schema before writing fields (see 3.5).

**2.25 Web scrape a Medium blog with the tech stack of your choice.**
Source: GfG - GoComet Interview Experience for SDE (May 2023), next round after coding.
Answer: Pick Python: `requests` + `BeautifulSoup` (or Playwright/Selenium for JS-heavy pages). Inspect HTML, select title, author, date, paragraphs, code blocks; handle retries/timeouts/rate limits; write to JSON or SQLite; mention robots.txt and ToS. Talk through how you would test selectors.

**2.26 Basic CRUD API operations.**
Source: Dataford - GoComet Software Engineer guide (2026).
Answer: Be able to write a minimal FastAPI CRUD live: `POST /items` (201), `GET /items/{id}` (200/404), `PUT/PATCH /items/{id}` (200/404), `DELETE /items/{id}` (204). Use Pydantic models, validation, proper status codes and a database session dependency. (Sample code in the revision bank.)

**2.27 Explain the logic and complexity of the code you wrote in the assessment.**
Source: Dataford - GoComet Full Stack Engineer guide (2026); GD - Full stack developer intern (2 Jul 2026) said the AI interview asks you to explain the OA DSA problems and follow-ups.
Answer: For each solution: restate the problem in one line, name the pattern, explain why brute force is too slow, walk the optimal steps with a small example, give time and space complexity, and name one edge case you handled.

---

## 3. SQL, DBMS and schema design

**3.1 SQL queries based on joins.**
Source: GfG - GoComet Backend Developer Internship + Full Time (Oct 2024), Round 2 Technical Interview.
Answer: Know INNER/LEFT/RIGHT/FULL, self-join, and a multi-table join with `GROUP BY` + `HAVING`. Example: employees + departments, employees earning more than their manager (self-join), departments with more than 3 employees (subquery + `HAVING COUNT(*) > 3`). See the revision bank for queries.

**3.2 SQL queries and puzzles in the technical round.**
Source: GD - GoComet Backend Intern (interviewed Nov 2024, published Sep 2025): "2nd round was Interview round, with some discussion on projects, and some basics of backend, then sql queries and puzzles"; GD - GoComet Backend Developer Intern (24 Jan 2025) also mentions SQL in technical rounds.
Answer: Typical set: 2nd highest salary, `GROUP BY ... HAVING`, duplicates, joins, top-N per group with `ROW_NUMBER()/DENSE_RANK()`, `DELETE` duplicates keeping one row, count overlapping date ranges. Write clearly on paper and explain the join order.

**3.3 SQL joins and indexing.**
Source: OAHelper - GoComet Software Engineer Intern (29 Oct 2026, selected), R2 (mix of DSA + projects).
Answer: Join: explain how the DB matches rows (nested loop / hash / merge join) and why an index on the join key turns a scan into an index lookup. Index: a sorted B-tree structure mapping key -> row pointer; composite index obeys leftmost-prefix rule; a covering index answers queries from the index alone. Indexes speed reads but add write cost and storage; avoid functions on the indexed column, leading wildcards and low-selectivity columns. In PostgreSQL use `EXPLAIN (ANALYZE, BUFFERS)` to check for Seq Scan vs Index Scan.

**3.4 Design a database schema for the Slipwise app.**
Source: GD - GoComet Backend Developer Intern (24 Jan 2025), Technical round.
Answer: Clarify what a "slip" is (ask: is it a delivery slip / expense slip / receipt?) then propose a normalized schema. A safe answer for a delivery-slip app: `users(id, role, name, email, phone, created_at)`, `customers(id, name, address, phone)`, `slips(id, customer_id, created_by, status, total_amount, created_at, due_date)`, `slip_items(id, slip_id, description, qty, unit_price)`, `payments(id, slip_id, amount, method, paid_at)`, `slip_status_history(id, slip_id, status, changed_by, changed_at)`. State PK/FK/constraints (`CHECK qty > 0`), indexes on foreign keys + `(customer_id, created_at)` + unique invoice/slip number, and how it scales (pagination, status enum/table, soft deletes). See revision bank for a fuller version.

**3.5 Design some schema after the DSA question.**
Source: AB - GoComet Software Developer (interviewed Oct 2024), Round 2 Technical.
Answer: Show a method, not memorised tables: (1) clarify entities and actions, (2) list entities/attributes, (3) draw relationships with cardinalities, (4) convert to tables (M:N becomes a junction table), (5) choose keys and constraints, (6) add indexes for the main queries, (7) mention normalization and when to denormalise.

**3.6 What happens behind the scenes when you index a column? / indexing strategies.**
Source: Dataford - GoComet Full Stack Engineer guide (2026); Dataford - GoComet Software Engineer guide (2026).
Answer: `CREATE INDEX` builds a B-tree (default in PostgreSQL: B-tree; also Hash, GIN for arrays/JSONB/text search, GiST for ranges, BRIN for huge append-only tables). Insert/update/delete maintain the index, so writes slow down. Planner uses statistics (`ANALYZE`) and cost estimates to pick an index or sequential scan. Good answer: demonstrate with a slow query on a large table, `EXPLAIN ANALYZE`, add a composite index matching the `WHERE` + `ORDER BY`, re-run.

**3.7 A backend API that retrieves records from a database becomes increasingly slow as the database grows. How do you mitigate it? (expected in terms of query optimisation.)**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025).
Answer: Diagnose with `EXPLAIN ANALYZE` / slow query logs. Fixes in order: (1) add missing/composite indexes on filter/join/sort columns; (2) remove `SELECT *` and fetch only needed columns; (3) avoid N+1 with joins/eager loading; (4) avoid `OFFSET` pagination on huge tables - use keyset pagination (`WHERE (created_at, id) < (:ts, :id) ORDER BY created_at DESC, id DESC LIMIT 20`); (5) cache hot results (Redis) with TTL/invalidation; (6) read replicas/partitioning/archiving for huge tables; (7) connection pooling and async I/O. Measure before and after.

**3.8 Write SQL queries to group a table by one column and order by another.**
Source: GfG - GoComet Interview Experience for SDE (May 2023).
Answer:
```sql
SELECT department, COUNT(*) AS headcount
FROM employees
GROUP BY department
ORDER BY headcount DESC;
```
`GROUP BY` runs before `ORDER BY`; filter groups with `HAVING`, not `WHERE`.

**3.9 If you had to change the data structure of existing data, how would you migrate the previous data and handle data flowing in during the migration?**
Source: RogueWorkers - GoComet recent interview questions (2026).
Answer: Expand-contract / versioned migration: (1) add the new structure alongside the old (new columns/tables, nullable or defaulted); (2) deploy code that dual-writes both or writes through a compatibility layer; (3) backfill historical data in idempotent batches with checkpoints (e.g., `WHERE migrated = false LIMIT 1000`, repeat), verify with reconciliation counts/checksums; (4) switch reads to the new structure behind a feature flag, shadow-read and compare; (5) keep the old path until confidence, then stop writing old and drop it in a later migration. Handle live traffic with idempotent consumers, queues/outbox for events, rate-limited backfill, and a rollback plan. Mention Postgres online migration tools like `pg_repack`/gh-ost style approaches and zero-downtime DDL (add nullable, backfill, add constraint `NOT VALID` then `VALIDATE`).

**3.10 Backend concepts + DB design + frontend queries in a written test.**
Source: GD - GoComet Software Engineer, Backend Intern (5 Mar 2025): "Written Exam (Pen paper Based): Aptitude, one DSA question, backend concepts, DB design, and frontend queries"; and GD - Software Engineer, Backend Intern (24 Mar 2026): "two technical interviews focusing on DSA, low-level design, and backend APIs".
Answer: Be ready on paper: normalize a small schema, write a join query, explain indexing, REST endpoint design, HTTP status codes, React component state/props and one component coding question. Explain trade-offs out loud.

**3.11 Explain your SQL query and optimise it.**
Source: OAHelper 2026 R2 "SQL joins and indexing"; OAHelper 18 Nov 2026 mentions OS, Projects in topics; RogueWorkers lists DB migration question.
Answer: Show the query, identify the largest table, check join keys are indexed, filter early, avoid `NOT IN` with NULLs (use `NOT EXISTS`), use `EXISTS` for semi-joins, beware `SELECT DISTINCT` masking duplicate joins, and state expected rows scanned.

---

## 4. System design, LLD, backend and scalability

**4.1 Design word suggestion and autocomplete functionality for keyboards.**
Source: GfG - GoComet Backend Developer Internship + Full Time (Oct 2024), Round 3 System Design Interview.
Answer: Core data structure: trie (prefix tree) with each node storing children, `is_word` and `top_k` suggestions/frequency. Query: walk prefix O(L), return top-k by frequency; type-ahead caches top-k per node. Scale: precompute top-k, cache popular prefixes in Redis, shard trie by hash of prefix or build offline (batch recompute from logs), keyboard clients have local frequency model + server model; handle typos with edit distance/trigram fallback; rank by recency + frequency. Discuss storage (compressed trie/DAWG), updates (streaming counts -> periodic rebuild), latency targets.

**4.2 Low-level design: ATM withdrawal or parking lot.**
Source: GD - GoComet Software Engineer, Backend Intern (5 Mar 2025), Technical Interview: "low-level design (e.g., ATM withdrawal, parking lot)".
Answer: Use classes + interfaces + SOLID. ATM: `ATM`, `Card`, `Account`, `CashDispenser`, `Transaction`; states (idle, card inserted, authenticated, dispensing); methods `authenticate`, `checkBalance`, `withdraw(amount)` with flow: validate card -> PIN -> balance -> dispense notes (greedy/DP note denominations) -> update account -> print receipt; concurrency via account lock/transaction and idempotency for retries. Parking lot: `ParkingLot`, `Floor`, `Spot(size)`, `Vehicle(size)`, `Ticket`, `Payment`; allocation strategy pattern (small vehicles prefer compact on floor 1, large only floor 2), free-list per spot type, pricing strategy, row lock to avoid double-booking. Write class diagram + pseudo-code; mention DB tables.

**4.3 System design lite: explain the intuition / write a pseudo-LLD while explaining.**
Source: GD - GoComet Backend Intern (3 Apr 2025, interview Mar 2025).
Answer: Structure: requirements (functional + non-functional) -> entities/schema -> APIs -> main flow -> scaling bottlenecks. E.g. for "design a delivery slip tracker": `POST /slips`, `GET /slips/{id}`, `PATCH /slips/{id}/status`; tables users/slips/slip_items/status_history; status update publishes an event to a queue for notification; index `(customer_id, created_at)`; cache slip summary in Redis; idempotency key on POST. Keep it 5-10 minutes and invite follow-ups.

**4.4 Technical Round: System Design + Scalability.**
Source: GD - Full Stack Developer Intern (Python FastAPI + React) (12 Nov 2026), R2.
Answer: Expect a full-stack scenario: e.g., design a shipment tracking dashboard or a quotation/RFQ system. Answer with: API design (REST endpoints, pagination, auth), schema + indexes, caching (Redis, TTL, invalidation), async jobs (Celery for notifications/report generation/invoice parsing), real-time updates (polling vs WebSockets/SSE), file handling (object storage + signed URLs), scaling (stateless app behind load balancer, read replicas, queue workers scale independently), observability (structured logs, metrics, tracing). Prepare a 1-slide template in the revision bank.

**4.5 Design Google Maps.**
Source: GD - GoComet SDE (interviewed Oct 2023; posted on Glassdoor) 4 rounds included system design with puzzle and CTO round; question "design google map".
Answer: Clarify scope (search place, directions, ETA). High level: client -> API gateway -> location/search service (Geo index: geohash/QuadTree/H3 + inverted index/Elasticsearch) + routing service (graph with road weights, A*/contraction hierarchies, precomputed partitions) + traffic data ingestion (streaming from users/sensors into Kafka -> update edge weights) + tile CDN. Mention consistency trade-off (slightly stale traffic vs availability), sharding by region/geohash, caching).

**4.6 Design a URL Shortener.**
Source: OpenGrind - GoComet most asked in last 12 months (Dec 2026).
Answer: `POST /shorten` returns base62(encode(counter or hash)) - base62 with 7 chars gives ~3.5 trillion; store `code -> long_url, created_at, expires_at, owner`. Handle collisions with counter + ranged allocation or hash + salt retry. Redirect `GET /{code}` -> 301/302 (302 if you need click analytics). Scale: cache hot codes in Redis, DB read replicas, rate limit creation, async click-event queue, analytics via aggregation.

**4.7 Design a multi-region ride-sharing application (HLD).**
Source: Dataford - GoComet Software Engineer guide (2026).
Answer: Services: rider/driver apps, geo-location service (geohash/H3 + Redis GEO or PostGIS), matching service (nearest drivers with geospatial index, async matching via queue), trip service (state machine + idempotency), pricing/surge, payments, notifications. Multi-region: partition by city/geofence, replicate user/trip data, route requests to nearest region, deal with cross-region consistency via cell-based architecture/event streaming. Live location via WebSocket + Redis pub/sub, sticky routing by trip ID.

**4.8 Design a car window system, including button connectivity and logic.**
Source: Dataford - GoComet Software Engineer guide (2026).
Answer: Clarify: 4 windows, driver master controls, child lock, auto-up/down, pinch/obstacle detection. Model as state machine per window (closed, opening, open, closing, stalled) with motor controller; inputs: local button (pressed/released), master button via CAN bus; anti-pinch via current sensor/timer; debouncing; fail-safe default. Describe classes/interfaces and event flow, plus testing edge cases (battery dip, jam, simultaneous commands).

**4.9 Design a basic chess system.**
Source: Dataford - GoComet Software Engineer guide (2026).
Answer: Board 8x8, pieces with movement strategy pattern, `Board`, `Player`, `Move`, `Game` (turn order, castling/en passant/promotion rules, check/checkmate/stalemate detection). For multiplayer server: game room with authoritative server, WebSocket for moves, persistence of move history (replay), optional matchmaking & Elo. Mention validation of moves server-side and clock/timer.

**4.10 Design a social-media feature to track and count likes and comments.**
Source: Dataford - GoComet Software Engineer guide (2026).
Answer: `posts(id, author_id, body, created_at)`, `likes(post_id, user_id, created_at)` with PK `(post_id, user_id)` so a user can like once; `comments(id, post_id, user_id, parent_id, body, created_at)` with index `(post_id, created_at)`. Counters: maintain cached counts in Redis (INCR/DECR) + periodically flush to a `post_counts` row, or materialized counters; avoid `COUNT(*)` on every page load at scale. Feeds: fan-out on write for normal users, pull for celebrities; pagination by cursor; idempotent like/unlike.

**4.11 Your API is being hit by a high volume of requests from a single client, impacting other users. How do you mitigate it? (best-fit rate-limiting algorithm.)**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025).
Answer: Apply rate limiting per API key/user/IP and per endpoint; return `429 Too Many Requests` with `Retry-After` and `X-RateLimit-*` headers. Algorithms: fixed window counter (simple, boundary bursts), sliding window log (exact, memory heavy), sliding window counter (good approximation), token bucket (allows bursts, refill rate, common choice - e.g., 100 tokens burst, 10/s refill), leaky bucket (smooth constant outflow). Implement token bucket in Redis with atomic Lua script; also consider WAF/gateway limits, per-tenant quotas, queueing with backpressure, concurrency limits, circuit breakers for downstream protection.

**4.12 A system with multiple threads occasionally hangs due to deadlocks and some operations fail due to race conditions. How do you mitigate this? How do you detect the deadlock first?**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025).
Answer: Deadlock needs mutual exclusion + hold-and-wait + no preemption + circular wait. Detect: thread dumps (`jstack`, `py-spy`, `gdb`), DB lock views (`pg_locks`, `SHOW ENGINE INNODB STATUS`), wait-for graph cycle detection, logs/latency spikes. Prevent: consistent lock ordering, acquire all locks at once or with timeouts (`try_lock`), reduce lock scope, avoid nested locks, use higher-level constructs (queues, actor model, single-writer). Race conditions: find shared mutable state; protect with mutex/atomic/CAS or make state immutable; DB: transactions with proper isolation/optimistic locking (`version` column) and unique constraints; add stress tests/race detectors (TSan/Go `-race`).

**4.13 A backend system occasionally fails in production, but logs do not provide enough information to debug. How do you redesign logging? How many types of logs?**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025).
Answer: Structured JSON logs with timestamp, level, service, env, request/trace ID, user/tenant ID, endpoint, status, latency, error code, message, stack trace; propagate correlation ID across services (W3C traceparent/OpenTelemetry). Types: application/error logs, access logs, audit logs (who changed what - important in finance/logistics), security logs, debug/trace logs, metrics (counters/histograms) and distributed traces, slow-query logs. Pipeline: stdout -> collector (Fluent Bit/Vector) -> central store (Elasticsearch/Loki/CloudWatch), retention + sampling, PII redaction, alerting on error rate/latency, dashboards. Use log levels correctly and never log secrets.

**4.14 Users report failed uploads when file size exceeds a threshold (e.g., 10 GB, 1 million users). Design a service for large uploads.**
Source: LC - GoComet SDE-2 Technical Interview (18 Jan 2025).
Answer: Do not proxy 10 GB through your app. Use **pre-signed multipart upload URLs** to object storage (S3/GCS): client asks API `POST /uploads` with filename/size/checksum -> API creates upload record + presigned multipart URLs -> client uploads chunks in parallel directly to storage, retries failed parts -> completes upload -> storage event/SQS enqueues virus scan/metadata/processing job. Key points: chunk size (5-100 MB), resumability via upload ID + ETags, checksum validation, per-user quotas and rate limits, metadata DB, lifecycle cleanup of aborted uploads, CDN for downloads, async processing via Celery/queue, idempotency, auth checks on object keys.

**4.15 Describe use cases for Redis in a high-traffic web application.**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Cache (cache-aside for DB/API responses, session store, page fragments), rate limiting counters, distributed locks (SET NX PX + fencing), leaderboards/sorted sets, queues/streams (or as Celery broker), pub/sub for real-time notifications, geospatial indexing (GEOADD/GEOSEARCH) for nearby vendors/ports, ephemeral idempotency keys. Mention eviction policies (allkeys-lru/volatile-ttl), TTLs, stampede protection (single-flight/lock), cache invalidation strategy.

**4.16 Explain API fetching and parsing complex JSON structures; API performance optimisation.**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Fetch: use `fetch`/axios with async/await, check `res.ok`, handle timeouts with AbortController, retries with backoff for 5xx/network only, parse JSON defensively, validate shape (zod/Pydantic), map to view models, show loading/error/empty states, cancel on unmount. Performance: pagination/infinite scroll with cursor, cache with React Query/SWR (stale-while-revalidate), debounce/throttle search, request only required fields, compress (gzip/brotli), HTTP/2 keep-alive, CDN for static assets, avoid N+1 calls and waterfalls (parallel `Promise.all`), optimistic updates for mutations. Backend: indexes, caching, async I/O, response compression, connection pooling.

**4.17 API references / small backend questions after DSA.**
Source: GD - GoComet Software Engineer, Backend Intern (24 Mar 2026), Technical interviews ("API references small backend questions").
Answer: Revise: REST methods and idempotency, status codes (200/201/204/400/401/403/404/409/422/429/500), authentication vs authorisation (JWT/session/OAuth2), CORS, pagination, API versioning, input validation, SQL injection/parameterised queries, error response shape, database transactions, caching.

---

## 5. Puzzles and logical reasoning

**5.1 There are 1000 bottles of wine, one is poisoned. A rat dies one hour after drinking even a diluted sample. You have one hour to find the bottle. What is the minimum number of rats?**
Source: AB - GoComet Software Developer (interviewed Oct 2024), Round 2 Technical.
Answer: **10 rats.** Number the bottles 0-999 in binary (10 bits). Rat `i` drinks from every bottle whose i-th bit is 1. After an hour, the set of dead rats encodes the binary number of the poisoned bottle. In general `ceil(log2(1000)) = 10`. (Ask if rats can die exactly at 1 hour / survive: if the poison takes effect after an hour and you have one hour, binary testing is the intended trick.)

**5.2 Two puzzles that use linear and binary search logic.**
Source: GfG - GoComet Backend Developer Internship + Full Time (Oct 2024), Round 2 Technical Interview.
Answer: Expect variants of: guessing a number with higher/lower feedback (binary search - 10 questions for 1..1000), finding the first bad version, searching in a rotated sorted array, egg drop / minimising drops, finding a defective item by divide and conquer. State the invariant each time: binary search halves the candidate range, so O(log n); linear scan is O(n) and only better when data is unsorted/tiny.

**5.3 Two puzzles in the first round (project questions, puzzles, and a system-design lite question).**
Source: GD - GoComet Backend Intern (3 Apr 2025, interview Mar 2025).
Answer: Common GoComet puzzle pool (see the rest of this section): measuring water with jugs, weighing coins, burning ropes, poisoned bottles, chessboard/round-table logic. Always: restate, ask constraints, think out loud, try small cases, state the general rule.

**5.4 Measure 4 litres using only a 3-litre and a 5-litre jug.**
Source: GD - GoComet Front End Developer interview question page (updated Nov 2024), reported question: "How will you measure 4L using 3L and 5L?".
Answer: Fill 5L -> pour into 3L (2L left in 5L) -> empty 3L -> pour the 2L from 5L into 3L -> fill 5L -> pour from 5L into 3L until 3L is full (needs 1L) -> **4L remains in the 5L jug**.

**5.5 There are 9 (or 8) identical coins, one slightly heavier; find it with a balance scale in the minimum weighings.**
Source: Dataford - GoComet Customer Success Engineer guide (2026) lists "9 unique coins, one slightly heavier, find with a scale in two attempts"; GD - GoComet interview compilation (2025/2026) mentions "How would you find the heavier coin using a scale?".
Answer: Two weighings. Split into three groups of 3: weigh 3 vs 3; if balanced the heavy coin is in the remaining 3, else in the heavier group. Weigh 1 vs 1 from that group; if balanced the third coin is heavy, else the heavier side. For 8 coins: weigh 3 vs 3, then handle the remaining 2 in one more weighing. General: each weighing has 3 outcomes, so 2 weighings distinguish up to 3^2 = 9 cases.

**5.6 Cut a cake into 8 equal parts with 3 cuts.**
Source: Dataford - GoComet Customer Success Engineer guide (2026).
Answer: Two perpendicular vertical cuts through the centre make 4 equal pieces; a horizontal cut through the middle (across all 4 pieces) doubles them to 8.

**5.7 A stick of length L burns at a speed of 60 km/hour (uneven rate). How do you measure 30 minutes?**
Source: Dataford - GoComet Customer Success Engineer guide (2026).
Answer: Light both ends at the same time; it burns completely in half the time (30 minutes if one end takes 60 minutes). Classic rope puzzle variant: for 45 minutes use two ropes - rope A lit both ends, rope B lit one end; when A finishes (30 min), light B's other end, it finishes 15 minutes later.

**5.8 Why do interviewers ask puzzles at GoComet?**
Source: GD - Backend Intern (3 Apr 2025): "First round was more of a generic one, including two puzzles... For a person who has a strong base in problem solving concepts, this would be very easy"; GD - Backend Intern (Nov 2024) also had puzzles in round 2.
Answer: They test structured thinking and communication under ambiguity, not trivia. Say what you know, name the constraint, try a small example, propose a rule, verify it. If stuck, ask for a hint - 2026 candidates report interviewers give hints and are supportive.

---

## 6. Project, assignment and post-OA AI interview

**6.1 Walk me through your most complex project / explain a project in detail.**
Source: OAHelper - GoComet Software Engineer Intern (29 Oct 2026), R2; OAHelper - GoComet SDE Intern (31 Oct 2026): "walk through my main project, explain design choices"; GD - GoComet Backend Intern (Jan 2024, Feb 2024 page): "Inquire about personal projects and delve into the technical and logical concepts underpinning the problem-solving mindset".
Answer: 2-3 minutes: problem & user -> architecture boxes (frontend, API, DB, queue/cache, external APIs) -> your exact contribution -> key design choices and rejected alternatives -> hardest bug and how you debugged it -> result/metric -> what you would improve at scale. Then stop and offer to go deeper. Have 8 facts ready: stack, schema, auth, API endpoints, one complex query, one async job, deployment, tests.

**6.2 Explain your submitted assignment / full-stack project. Why these stacks, how did you manage state, and how did you ensure the API was responsive?**
Source: GD - Full Stack Developer Intern (Python FastAPI + React) (12 Nov 2026), R1 DSA + Assignment Discussion; GD - SDE-2 (27 Nov 2026, Day at Work): submit HLD + LLD, in-depth explanation with follow-ups; Dataford - GoComet Full Stack Engineer guide (2026): "Project assignment is mandatory... defend implementation decisions".
Answer: Cover: requirements and scope you chose; HLD (services, DB, cache, queue, auth); LLD (tables/relations/indexes, module structure, endpoints); why FastAPI (async, Pydantic validation, auto OpenAPI) and React (component reuse, state); state management (local vs lifted vs context/React Query, server-state caching); API responsiveness (indexes, pagination, async endpoints, caching, loading/error states); what you would change with more time; one bug and fix. Never bluff about code you did not write - they ask follow-ups.

**6.3 How did you approach the development of your submitted full-stack project?**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Tell a delivery process: clarify requirements -> draw schema/API contract -> build vertical slice (auth + one full feature end to end) -> iterate features -> test critical paths with pytest/Vitest/Postman -> containerise/deploy -> write README with setup and screenshots -> record demo. Mention timeboxing (24h/2-day assignments) and what you cut deliberately.

**6.4 The assignment is a 24-hour / 2-day full-stack build. How do you plan it?**
Source: GD - Full Stack Developer Intern (12 Nov 2026): "Assignment - 24-hour deadline"; GD - Full stack developer intern (May 2026): "build a full stack web application in two days"; LinkedIn - GoComet hire (joined May 2026): "2-Day Project Submission".
Answer: Hour 0-1: pick minimal scope, define entities/endpoints, scaffold repo. Hours 1-6: backend CRUD + auth + DB schema + seed data. Hours 6-12: frontend pages + API integration. Hours 12-18: core feature (search/filter/notifications/file upload/queue) + error/loading states. Hours 18-22: tests, README, seed script, `.env.example`, Postgres (not just SQLite if JD says PostgreSQL), Docker. Hour 22-24: deploy + smoke test + record a 3-5 minute demo. Commit in small messages; document assumptions and next steps.

**6.5 Explain the logic and complexity of the code you wrote in the online assessment. / Post-OA AI interview asks about your highest-scoring OA question and follow-ups.**
Source: GD - Full stack developer intern (2 Jul 2026 & 20 May 2026): AI interview after OA asks to explain OA problems and follow-up questions; Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Be able to re-derive your OA solutions: problem restatement, brute force, why it fails constraints, optimal pattern, walk-through on a sample, complexity, edge cases. If the AI interviewer challenges you, explain your reasoning and adapt: "My first approach was O(n^2); I can optimise to O(n log n) by sorting and using two pointers / prefix sums."

**6.6 How do you handle feedback when the interviewer challenges your chosen algorithmic approach?**
Source: Dataford - GoComet Full Stack Engineer guide (2026).
Answer: Do not defend ego; restate their concern, test it with a counterexample, and pivot if they are right. "That is a fair point - with duplicates the greedy choice fails. I would switch to DP with state ...". Show that you think collaboratively; interviewers at GoComet are reported as giving hints.

**6.7 Explain any internship / previous work experience.**
Source: GD - GoComet Backend Intern (interviewed Nov 2024) round 2 discussed projects; GD - GoComet Software Developer (Oct 2024) asked about previous project; every 2025/2026 experience includes project discussion.
Answer: Use STAR: team/product, your task, 2-3 concrete actions (feature, bug fix, script), technologies, measurable result, one lesson. Be precise about what you personally built vs the team.

---

## 7. JD-driven technical questions (FastAPI, React, PostgreSQL, Neo4j, Celery, Redis, RabbitMQ)

> These are **not** quoted from a GoComet interview report. They are derived from the attached Full Stack Intern JD and from the round descriptions above. Learn them after Sections 2-6; interviewers will ask them in the assignment/technical rounds because the JD names this stack.

**7.1 What is FastAPI and what is it built on?**
Answer: A modern async Python web framework built on **Starlette** (ASGI routing/middleware/requests) and **Pydantic** (type-hint-driven validation and serialization). Type hints on route parameters and Pydantic models give automatic request validation, response serialization, 422 errors and OpenAPI/Swagger docs at `/docs` and `/redoc`. Runs under Uvicorn/Gunicorn workers.

**7.2 ASGI vs WSGI.**
Answer: WSGI is synchronous, one request occupies a worker thread until completion; ASGI supports async coroutines so one event loop can handle many concurrent I/O-bound requests, plus WebSockets and long-lived connections. FastAPI is ASGI; Flask/Django classic are WSGI.

**7.3 `async def` vs `def` in FastAPI.**
Answer: `async def` runs on the event loop - only do non-blocking/await-native I/O inside or you stall the loop. A plain `def` route is run in a threadpool automatically, which is safe for blocking SDKs/db drivers. With async SQLAlchemy use `async def` + `await`; tune sync clients/drivers carefully.

**7.4 How does Pydantic validate a request?**
Answer: Reads the model's type hints, validates/coerces the JSON body into a typed model, collects every field error into a `ValidationError` returned as HTTP 422 with details. Use separate schemas for create/update/response (response_model) so internal fields like password hashes never leak.

**7.5 What does `Depends()` solve? / Dependency injection.**
Answer: Declares shared per-request dependencies (DB session, current user/auth, pagination params, feature flags); FastAPI resolves and caches them per request and allows overriding in tests. Use `yield` dependencies for sessions that must close after the response.

**7.6 BackgroundTasks vs Celery.**
Answer: `BackgroundTasks` is in-process fire-and-forget for small work tied to a request (send email after response); it has no persistence, retries or cross-worker distribution and is lost if the process dies. Celery is a distributed task queue for durable, retryable, scheduled or long-running work (invoice parsing, notifications, report generation, sync jobs) with workers scaling independently.

**7.7 Explain REST API design basics and HTTP status codes.**
Answer: Resources with nouns (`/shipments/{id}`), correct verbs (GET safe/idempotent, POST create -> 201, PUT replace/idempotent, PATCH partial, DELETE -> 204), status codes (200,201,204,400,401,403,404,409,422,429,500), consistent error body `{code, message, details}`, pagination (`limit`/`cursor`), filtering, versioning, auth (JWT/OAuth2), validation, idempotency keys for payments/creates, CORS for React origin.

**7.8 How do you fetch and parse JSON in React from an API?**
Answer: `fetch`/axios in a `useEffect` or React Query; check response ok, parse with `res.json()`, validate/map, show loading/error/empty states; abort stale requests with `AbortController` in cleanup; avoid race conditions; for complex JSON use optional chaining or zod schema and map nested data into flat view models.

**7.9 React: props vs state, hooks, virtual DOM, keys, controlled inputs.**
Answer: Props are read-only inputs from parent; state is mutable local data via `useState`/`useReducer`; lift state to share; context for deep shared config/auth. `useEffect` runs side effects after render (dependencies + cleanup), `useMemo`/`useCallback` memoise expensive values/callbacks, `useRef` for DOM/mutable values. Virtual DOM diffs the previous tree and patches only changed DOM; `key` must be stable and unique (not array index for reorderable lists). Controlled input value comes from state with `onChange`; uncontrolled uses ref/defaultValue. Mention React Query for server state (caching, retries, invalidation).

**7.10 PostgreSQL: ACID, indexes, transactions, isolation, joins, EXPLAIN.**
Answer: ACID = Atomicity (transaction all-or-nothing), Consistency (constraints), Isolation (concurrent transactions don't corrupt), Durability (WAL survives crash). Default isolation in Postgres is Read Committed; higher are Repeatable Read (snapshot) and Serializable (may abort with serialization failure - retry). PostgreSQL uses MVCC so readers don't block writers. Indexes: B-tree default, composite leftmost prefix, partial/expression/covering (`INCLUDE`), GIN for JSONB/arrays/full-text, BRIN for huge append-only ranges. `EXPLAIN (ANALYZE, BUFFERS)` shows plans; watch Seq Scan on big tables, bad row estimates, N+1 queries from ORM lazy loading. Use `JOIN`/`selectinload`/`joinedload` to fix N+1.

**7.11 Neo4j: when and how?**
Answer: A property graph database: nodes with labels and properties, relationships with types and properties, traversed fast via index-free adjacency. Cypher: `MATCH (a:Vendor)-[:QUOTED_ON]->(l:Lane {origin:'INNSA', dest:'SGSIN'}) RETURN a, l`; create with `CREATE`/`MERGE`; constraints/indexes on lookup properties. Good for multi-hop relationship queries: supply-chain lanes/vendors/carriers, route alternatives, fraud rings, recommendations, dependency graphs. Relational is better for transactions, tabular data and joins with strong constraints; graph wins when relationship depth varies and traversal is the core query. JD says "good to have" - know concepts and basic Cypher, be honest if you have not used it.

**7.12 Celery + RabbitMQ/Redis: how do they fit together?**
Answer: Celery = Python distributed task queue; client calls `task.delay()`/`apply_async()` -> message goes to **broker** (RabbitMQ or Redis) -> worker processes consume and execute -> result optionally stored in result backend. Beat schedules periodic tasks. Reliability: `acks_late=True`, task idempotency (dedupe by key), retries with `autoretry_for`/backoff, max_retries, dead-letter queue, visibility timeout (Redis) and `task_reject_on_worker_lost`. RabbitMQ is a proper message broker (routing, exchanges, durable queues, per-message ack) and is usually preferred for reliability; Redis is simpler/faster and doubles as cache/result backend. Celery vs FastAPI BackgroundTasks: Celery for durable/retryable/scheduled/distributed work.

**7.13 Redis: data types, caching patterns, TTL/eviction, distributed lock.**
Answer: Strings, hashes, lists, sets, sorted sets, streams, bitmaps, HyperLogLog, geo. Cache-aside: read cache -> miss -> DB -> `SET key value EX ttl`; write-through/invalidate on update; guard against stampede with lock/single-flight and jitter TTL; negative caching for missing rows. Eviction policies (`allkeys-lru`, `volatile-lru`) bound memory. Distributed lock: `SET key token NX PX 30000`, release only if token matches (Lua script); lock extends/Redlock caveats. Rate limit with `INCR` + `EXPIRE` or token bucket in Lua. Celery broker/result backend, session store, pub/sub, leaderboards (ZSET).

**7.14 Python fundamentals likely to be asked.**
Answer: Mutable vs immutable (list/dict/set vs tuple/str/frozenset); list vs tuple (mutability, hashability, memory); shallow vs deep copy (`copy.copy` vs `copy.deepcopy`); `is` vs `==`; generators/iterators (`yield`, lazy, memory); decorators (wrapper + `functools.wraps`); context managers (`__enter__/__exit__`, `with`); `*args/**kwargs`; comprehensions; exception handling (`try/except/else/finally`, custom exceptions); OOP (encapsulation/inheritance/polymorphism/abstraction, dunder methods, MRO); GIL - CPython GIL allows one thread executes Python bytecode at a time, so CPU-bound work uses multiprocessing, I/O-bound uses asyncio/threads; memory management (refcounting + cyclic GC); `async/await`; typing; virtualenv/pip/requirements/pyproject.

**7.15 Docker, CI/CD and Git basics.**
Answer: Dockerfile layers -> image -> container; `.dockerignore`, multi-stage build, non-root user, env vars/secrets not baked in; Docker Compose for app + Postgres + Redis. CI pipeline: lint -> type check -> unit/integration tests -> build image -> push -> deploy staging/prod, with migrations run safely. Git: feature branch, small commits, rebase/merge, resolve conflicts by editing markers and running tests, PR review, never force-push shared branches.

**7.16 Core CS: OOP, OS, DBMS, CN.**
Answer: OOP four pillars with examples; SOLID; composition vs inheritance; design patterns (factory, strategy, observer, singleton cautions, repository). OS: process vs thread, scheduling, deadlock conditions/prevention, paging/virtual memory, concurrency/race conditions. DBMS: normalization 1NF/2NF/3NF/BCNF, keys, transactions/isolation, indexing, CAP. CN: TCP vs UDP, HTTP/HTTPS, TLS handshake basics, DNS, cookies vs tokens, CORS, WebSocket vs polling, load balancer/reverse proxy/CDN.

**7.17 GoComet domain-specific questions to prepare for.**
Answer: Be able to describe: multi-tenant SaaS (each enterprise customer isolated by tenant_id and row-level security/authorisation), shipment lifecycle (order -> RFQ/quotation -> booking -> tracking events -> invoice audit), reverse auction (vendors see rank and can lower quotes in real time - WebSockets/SSE + concurrency control), graph use cases (vendor-lane-carrier-quotation relationships in Neo4j), async workflows (Celery for notifications, invoice parsing, rate sync, report generation), file handling (invoice PDFs via signed upload + queue), auditability (who changed quote/status and when). Say: "I have read about GoComet's five products - GoOrder, GoProcure, GoTrack, GoShipment, GoInvoice - and Nova binds them. In this intern role I would expect to work across React screens and FastAPI endpoints backed by PostgreSQL."

---

## 8. Leadership, co-founder and HR rounds

**8.1 Tell me about yourself.**
Source: asked in every reported GoComet experience (2024-2026) and clearly in the 2026 manager/HR rounds.
Answer (45 seconds): "I am <name>, final-year <degree> at <college>. I am strongest in Python/FastAPI, React and SQL, and I recently built <project> - <one line> - where I built <your part> and measured <result>. I am looking for a full-stack internship where I can ship production code and learn from senior engineers, which is why GoComet's Python/FastAPI + React role in Bengaluru fits me." Stop.

**8.2 What are your strengths and weaknesses?**
Source: HR/managerial round (OAHelper 2026; GD behaviourals 2025-2026).
Answer: 2 strengths with evidence (fast learner/debugging, ownership/communication). One real weakness + concrete habit + progress: "I used to start coding before fully understanding requirements; now I write edge cases and expected I/O first, which cut my rework."

**8.3 Tell me about a time you faced a significant technical challenge / failure. How did you handle it?**
Source: GD - Co-founders interview covers behavioural and core CS concepts (5 Mar 2025); Dataford/GoComet behaviourals (2026).
Answer: STAR. Real bug/blocker, how you reproduced and isolated it (logs, bisect, minimal repro), hypotheses tested, fix, result and lesson. Emphasise process and calmness.

**8.4 Describe a conflict/disagreement or a time you received difficult feedback.**
Source: Leadership Round - Technical & Company Fit (GD, 12 Nov 2026); 2026 behaviourals in compiled guides.
Answer: STAR: listen, ask why, compare evidence (benchmark/test), choose the option that wins, commit even if it was not yours, document. Mention a time you changed your mind from feedback.

**8.5 Tell me about a tight deadline and how you prioritised.**
Source: 2026 behavioural bank for GoComet full stack (Dataford 2026); assignment-driven process.
Answer: STAR: list critical path vs nice-to-have, communicate scope cuts early, deliver working core end to end, add polish after. Ties naturally to the 24-hour/2-day assignment.

**8.6 What are your expectations from the internship / where do you see yourself in 5 years?**
Source: OAHelper - SDE Intern (31 Oct 2026): final round with senior manager, fit check and internship expectations; GD - Full Stack Developer Intern (12 Nov 2026): Leadership / Technical & Company Fit.
Answer: Internship: work on production features with mentorship, learn GoComet's stack (FastAPI/React/Postgres/async jobs/graph), contribute to real shipment/procurement workflows. 5 years: a strong full-stack engineer owning modules end to end, ideally at GoComet/one product team, mentoring juniors. Do not say "I want to leave for an MNC after 1 year".

**8.7 Are you willing to work from office in Bengaluru / relocate?**
Source: Drive notice (2026): Location Bangalore, mode offline drive at company office; GD/AccioJob 2026 posts: Work from Office Bangalore; 2026 reports mention Bengaluru.
Answer: "Yes, I am based/willing to relocate to Bengaluru and comfortable with a work-from-office full-time internship." The JD/AccioJob posts mention joining within 15 days and a 12-month internship; confirm you can meet it.

**8.8 How do you handle pressure / being stuck on a problem in an interview or at work?**
Source: GD - 2026 GoComet reports (supportive interviewers who give hints); Dataford 2026 behavioural section.
Answer: "I slow down and structure it: restate what is known, write a small example, try the brute force, test an assumption, look at logs/docs, and ask a teammate/interviewer a specific question rather than guessing silently." Give a real short example.

**8.9 Do you have any questions for us?**
Source: reported at the end of the technical / leadership / co-founder rounds (2026).
Answer: Always ask 2: "What does a successful first 6 months look like for this intern on the FastAPI/React team?" and "Which product area would I join - GoOrder, GoProcure, GoTrack, GoShipment or GoInvoice - and what does the day-to-day workflow look like?" (optional third: "How do interns get feedback and convert to full-time?").

**8.10 Leadership / co-founder round: what to expect.**
Source: GD - Full Stack Developer Intern (12 Nov 2026): R3 Leadership Round - Technical & Company Fit, Cofounder Round; LinkedIn/AccioJob 2026: Leadership Round & Cofounder Round; GD - Backend Intern (5 Mar 2025): Cofounders interview - behavioural + core computer concept questions; OAHelper (31 Oct 2026): senior manager fit check.
Answer: Not usually a hard coding round - they probe ownership, curiosity, honesty, culture fit, and may throw one core CS / project / "what do you know about GoComet" question. Be crisp, humble, and show genuine interest in logistics tech and startup pace. Be ready for one puzzle/aptitude-style question or a quick DSA concept even here (2025 reports mention core CS concepts in cofounder round). Do not criticise past teammates; explain gaps with a learning plan.

---

## Sources

- [GfG - GoComet Backend Developer Internship + Full Time (on-campus, Oct 2024)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-backend-developer-internship-full-time/)
- [GfG - GoComet Interview Experience for SDE (May 2023)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-for-sde/)
- [Glassdoor - GoComet Interview Questions (compiled, updated Dec 2026)](https://www.glassdoor.co.in/Interview/GoComet-Interview-Questions-E1654627.htm)
- [Glassdoor - GoComet Full Stack Developer Intern – Python (FastAPI) + React (12 Nov 2026)](https://www.glassdoor.com/Interview/GoComet-Interview-E1654627-RVW106299422.htm)
- [Glassdoor - GoComet Full stack developer intern questions (reports Apr–Jul 2026)](https://www.glassdoor.co.in/Interview/GoComet-Full-stack-developer-intern-Interview-Questions-EI_IE1654627.0,7_KO8,35.htm)
- [Glassdoor - GoComet Software Engineer, Backend Intern questions (Mar 2025, Mar 2026)](https://www.glassdoor.co.in/Interview/GoComet-Software-Engineer-Backend-Intern-Interview-Questions-EI_IE1654627.0,7_KO8,40.htm)
- [Glassdoor - GoComet Backend Intern questions (Nov 2024, Mar 2025, Jan 2024)](https://www.glassdoor.co.in/Interview/GoComet-Backend-Intern-Interview-Questions-EI_IE1654627.0,7_KO8,22.htm)
- [Glassdoor - GoComet Software Engineer questions (Apr–Jul 2026)](https://www.glassdoor.co.in/Interview/GoComet-Software-Engineer-Interview-Questions-EI_IE1654627.0,7_KO8,25.htm)
- [Glassdoor - GoComet Frontend Developer questions (2024–2025)](https://www.glassdoor.co.in/Interview/GoComet-Frontend-Developer-Interview-Questions-EI_IE1654627.0,7_KO8,26.htm)
- [Glassdoor - GoComet Customer Success Manager (2025)](https://www.glassdoor.co.in/Interview/GoComet-Customer-Success-Manager-Interview-Questions-EI_IE1654627.0,7_KO8,32.htm)
- [OAHelper - GoComet Software Engineer Intern (18 Nov 2026)](https://www.oahelper.in/interview-experience/NzY1MQ)
- [OAHelper - GoComet SDE Intern (31 Oct 2026)](https://www.oahelper.in/interview-experience/NzY0OQ)
- [OAHelper - GoComet Software Engineer Intern (29 Oct 2026)](https://www.oahelper.in/interview-experience/NzY0OA)
- [OAHelper - GoComet interview experiences index](https://www.oahelper.in/interview-experiences/gocomet)
- [AmbitionBox - GoComet Software Developer (interviewed Oct 2024)](https://www.ambitionbox.com/interviews/gocomet-interview-questions/software-developer)
- [LeetCode Discuss - GoComet | SDE-2 | Technical Interview (18 Jan 2025)](https://leetcode.com/discuss/post/6297637/gocomet-sde-2-technical-interview-by-nit-iwj3/)
- [Dataford - GoComet Full Stack Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/full-stack-engineer)
- [Dataford - GoComet Software Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/software-engineer)
- [Dataford - GoComet Backend Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/backend-engineer)
- [Dataford - GoComet Customer Success Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/customer-success-engineer)
- [Dataford - GoComet interview process (2026)](https://dataford.io/interview-guides/gocomet)
- [OpenGrind - GoComet interview questions (Dec 2026)](https://opengrind.dev/companies/gocomet)
- [RogueWorkers - GoComet interviews (2026)](https://rogueworkers.com/company/gocomet/interviews)
- [EngineBogie - GoComet SDE-2 take-home experience (2026)](https://enginebogie.com/interview/experience/go-comet-software-development-engineer-2/1685)
- [Naukri Code 360 - GoComet interview bundle](https://www.naukri.com/code360/interview-bundle/gocomet)
- [LinkedIn - AccioJob x GoComet Full Stack Developer Intern hiring drive (Apr 2026)](https://www.linkedin.com/posts/acciojob_exciting-hiring-opportunity-alert-acciojob-activity-7449764488800821248-tJ0X)
- [LinkedIn - Mohd Saad, Full Stack Intern @ GoComet (joined May 2026, process thread)](https://linkedin.com/in/webdevmsaad)
- [GoComet - About / Products / llms.txt (company facts, 2026)](https://www.gocomet.com/company/about)
- [GoComet - Products](https://www.gocomet.com/products)
- [PRNewswire - GoComet raises $7M Series A (2022)](https://www.prnewswire.com/news-releases/gocomet-raises-7-million-series-a-funding-301477645.html)
- [CB Insights - GoComet financials (funding history)](https://www.cbinsights.com/company/gocomet/financials)
