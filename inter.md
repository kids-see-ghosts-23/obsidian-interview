# HSBC Interview Prep — Complete Q&A (`inter.md`)

> **How to use this file:** Each question has a **Quick Answer** (say this first), then a **deep explanation**, and where relevant a **code example** or **"In the interview, I'd say..."** script. Mark the ones you struggle with.

## Table of Contents

| # | Question | Category |
|---|----------|----------|
| 1 | Normalization in DBMS | Databases |
| 2 | Maximum sum of a subarray (Kadane's) | Coding |
| 3 | HSBC company culture & fit | Behavioral |
| 4 | Recursion demo program | Coding |
| 5 | Handling a problem when unsure where to start | Behavioral |
| 6 | Hash table vs Binary Search Tree | DSA |
| 7 | Learning a new language/technology | Behavioral |
| 8 | Teamwork situation (STAR) | Behavioral |
| 9 | Software developer role at HSBC & contribution | Behavioral |
| 10 | Object-Oriented Programming | Programming |
| — | **Round 1 Deep-Dives:** OOP extras, SQL vs NoSQL, C++ (try/catch, struct vs class), Python (tuples/lists, exceptions) | Round 1 |
| — | **Round 2 Deep-Dives:** RAG, vector DBs, embeddings, FAISS, LLMs, fine-tuning vs prompting | Round 2 |

---

# Part 1 — Technical Round 1 (Programming & Database Fundamentals)

---

## 1. Explain the concept of Normalization in DBMS

### Quick Answer
> Normalization is the process of **organizing data into multiple related tables** to reduce **redundancy** (duplicate data) and eliminate **anomalies** (insert, update, delete problems). We progressively apply normal forms — **1NF → 2NF → 3NF → BCNF** — each with a stricter rule.

### Deep Explanation

**Why do we need it?** Imagine storing a university's data in one big table:

| StudentID | SName | DeptID | DeptName | HOD |
|-----------|-------|--------|----------|-----|
| 1 | Aisha | D1 | CSE | Dr. Rao |
| 2 | Bob | D1 | CSE | Dr. Rao |
| 3 | Chen | D2 | ECE | Dr. Iyer |

Problems (anomalies):
- **Update anomaly** — if CSE gets a new HOD, you must update *every* CSE row. Miss one → inconsistent data.
- **Insert anomaly** — you can't add a new department that has no students yet (StudentID would be NULL, but it's the key).
- **Delete anomaly** — delete the last ECE student and you accidentally lose all knowledge that the ECE department exists.
- **Redundancy** — "CSE, Dr. Rao" is stored once per student → wasted space + inconsistency risk.

Normalization fixes this by **decomposing** the table:

**Students(StudentID, SName, DeptID)** + **Departments(DeptID, DeptName, HOD)**

### The Normal Forms

| Form | Rule (one line) | What it removes | Example violation |
|------|-----------------|-----------------|-------------------|
| **1NF** | Every cell holds **atomic** (indivisible) values; no repeating groups | Multi-valued cells | `Phone = "98765, 91234"` in one cell |
| **2NF** | 1NF + **no partial dependency** (non-key attribute depending on only *part* of a composite key) | Partial dependencies | In table with key `(StudentID, CourseID)`, `CourseName` depends only on `CourseID` → move it out |
| **3NF** | 2NF + **no transitive dependency** (non-key → non-key) | Transitive dependencies | `StudentID → DeptID → HOD`: HOD depends on Dept, not the student directly |
| **BCNF** | 3NF + for **every** non-trivial FD `X → Y`, `X` must be a **superkey** | Any remaining FD oddities | Stricter 3NF for edge cases with overlapping candidate keys |

**Rule of thumb to remember:**
> *"The key, the whole key, and nothing but the key — so help me Codd."*
> — every non-key attribute depends on **the key** (1NF/2NF), **the whole key** (2NF), and **nothing but the key** (3NF).

### Benefits & Trade-offs

| Benefits | Trade-offs |
|---|---|
| No redundant data → consistent | More tables → more **JOINs** → slower reads |
| Anomalies eliminated | Harder to query for quick reports |
| Smaller storage | Over-normalized designs get complex |
| Clearer structure & integrity | Sometimes we **denormalize** for performance (data warehouses, read-heavy apps) |

**Interview tip:** If asked "do we always normalize?", say: *OLTP systems (transactions, e.g., banking) stay normalized; OLAP systems (analytics/reporting) often denormalize deliberately to avoid expensive joins.*

---

## 2. Approach to finding the Maximum Sum of a Subarray (Kadane's Algorithm)

### Quick Answer
> Use **Kadane's Algorithm** — a single-pass **dynamic programming** solution. Walk the array keeping `current_sum`; at each element decide: *extend the previous subarray* or *start fresh from here* (`current = max(x, current + x)`). Track the best sum seen. **O(n) time, O(1) space.**

### The Intuition

Brute force checks all subarrays → O(n²) or O(n³). The insight that makes it O(n):

> A negative running sum can **never help** a future subarray. So the moment `current_sum` drops below 0, throw it away and restart.

At every index `i` you have exactly **two choices**:
1. **Extend** the previous subarray → `current + arr[i]`
2. **Start new** at `i` → `arr[i]`

Take the max of the two. That's it.

### Code

```python
def max_subarray_sum(arr):
    if not arr:
        return 0

    current_sum = arr[0]   # best sum of a subarray ENDING at current index
    max_sum = arr[0]       # best sum seen ANYWHERE so far

    for x in arr[1:]:
        # Either extend the previous subarray, or start fresh at x
        current_sum = max(x, current_sum + x)
        max_sum = max(max_sum, current_sum)

    return max_sum

# Examples
print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6  -> [4, -1, 2, 1]
print(max_subarray_sum([-5, -2, -8]))                     # -2 -> [-2] (all-negative case!)
```

### Explanation

- **`current_sum`** — the best sum of a subarray that **must end** at the current position. This is the DP state.
- **`max(x, current_sum + x)`** — the core decision: if the running sum before `x` was negative (`current_sum + x < x`), carrying it forward only drags us down, so we start fresh at `x`.
- **`max_sum`** — global best. `current_sum` can go up and down; `max_sum` remembers the peak.
- **Initialize with `arr[0]`, not `0`** — this correctly handles **all-negative arrays** (answer is the largest single element, e.g., `-2`), a classic trap.
- **Complexity:** one pass → **O(n) time**, two variables → **O(1) space**.

### Dry run on `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| x | current_sum = max(x, prev+x) | max_sum |
|---|---|---|
| -2 | -2 (init) | -2 |
| 1 | max(1, -1) = **1** (restart!) | 1 |
| -3 | max(-3, -2) = -2 | 1 |
| 4 | max(4, 2) = **4** (restart!) | 4 |
| -1 | max(-1, 3) = 3 | 4 |
| 2 | max(2, 5) = 5 | 5 |
| 1 | max(1, 6) = **6** | **6** |
| -5 | max(-5, 1) = 1 | 6 |
| 4 | max(4, 5) = 5 | 6 |

**Bonus points if asked:** mention you can also return the actual subarray (track start index whenever you restart, and end index whenever `max_sum` updates), or that a variant asks for the max product subarray (same idea, but track max *and* min because negatives flip sign).

---

## 3. What do you know about HSBC's company culture, and how would you fit in?

### Quick Answer
> HSBC's purpose is to **open up a world of opportunity**, backed by four values: **We get it done, We value difference, We take responsibility, We succeed together.** It's a global, diverse, collaborative, and compliance-driven culture — and my style of working (ownership, teamwork, learning fast) maps directly onto those values.

### What to know about HSBC

- **One of the world's largest banking and financial services organisations**, founded in **1865 in Hong Kong** (Hongkong and Shanghai Banking Corporation — that's what HSBC stands for), headquartered in **London**, serving ~40+ million customers across ~60 countries and territories.
- **Purpose:** *"Opening up a world of opportunity"* — helping people and businesses grow, invest, manage risk, and protect wealth.
- **Culture characteristics** (consistent across employee reviews):
  - **Truly global & diverse** — colleagues from many nationalities; inclusive, multicultural environment.
  - **Collaborative, team-first** — big problems are solved across departments and geographies.
  - **Structured & process-driven** — strong emphasis on risk, compliance, security, and doing things the right way (it's banking — trust is the product).
  - **Values-led & ethical** — integrity and doing the right thing are repeatedly emphasized.
  - **Good work-life balance & learning culture** compared to many tech companies; invests heavily in training and internal mobility.

### HSBC's Four Values (memorize these!)

| Value | What it means | How I demonstrate it |
|-------|---------------|----------------------|
| **We get it done** | Bias for action; deliver even when things are tough | I break big tasks into small wins, ship working code, and follow through without being chased |
| **We value difference** | Seek out different perspectives; inclusion | I actively ask for teammates' opinions before deciding; diverse viewpoints have saved my designs from mistakes |
| **We take responsibility** | Hold ourselves accountable; take the long view | I own my bugs publicly and fix them at the root, not just the symptom |
| **We succeed together** | Collaborate across boundaries, share credit | I document, share knowledge, help teammates — a team win beats a personal win |

### "In the interview, I'd say..."
> *"What draws me to HSBC is the combination of **scale and stability** — building technology that millions of customers rely on, in a company where trust and doing things right actually matter. Your four values match how I already work: I take **responsibility** for outcomes end-to-end, I **get it done** by staying pragmatic under pressure, I **value difference** by actively pulling in other perspectives, and I genuinely believe in **succeeding together** — my best work has always come from strong teams. As a bank, HSBC is also investing heavily in digital transformation and AI, so I'd get to grow technically while working on problems with real-world impact."*

**Pro tip:** If you know your interviewing team's domain (e.g., digital banking, AI risk, payments), mention one HSBC initiative you find interesting — it shows genuine research, not a generic answer.

---

## 4. Write a simple program to demonstrate recursion

### Quick Answer
> **Recursion** is when a function solves a problem by **calling itself** on a smaller version of the same problem, with a **base case** that stops the calls. Classic demo: factorial — `n! = n × (n-1)!` with base case `0! = 1`.

### Code

```python
def factorial(n):
    # Base case — stops the recursion
    if n == 0 or n == 1:
        return 1
    # Recursive case — problem shrinks each call
    return n * factorial(n - 1)

print(factorial(5))   # Output: 120
```

### Explanation

- **Base case (`n == 0 or n == 1`)** — the simplest input we can answer directly. **Without it, the function would call itself forever** until a stack overflow.
- **Recursive case (`n * factorial(n-1)`)** — we reduce the problem: `5!` = `5 × 4!`. Each call gets a *smaller* input, guaranteeing we eventually hit the base case.
- **How the call stack unwinds:**

```
factorial(5)
= 5 * factorial(4)
= 5 * (4 * factorial(3))
= 5 * (4 * (3 * factorial(2)))
= 5 * (4 * (3 * (2 * factorial(1))))
= 5 * (4 * (3 * (2 * 1)))        <- base case reached, now results "bubble back up"
= 5 * (4 * (3 * 2))
= 5 * (4 * 6)
= 5 * 24
= 120
```

- **Complexity:** O(n) time, O(n) space (stack frames).

### Bonus: Fibonacci — two recursive calls per step

```python
def fib(n):
    if n <= 1:                    # base cases: fib(0)=0, fib(1)=1
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(7)])   # [0, 1, 1, 2, 3, 5, 8]
```

**Talking points that impress:**
- Every recursive solution has a loop-based equivalent (iteration uses O(1) space; recursion pays stack overhead).
- Naive `fib` is **exponential O(2ⁿ)** because of repeated subproblems → fix with **memoization** (`functools.lru_cache`) → O(n). This connects recursion to **DP** — a great segue if the interviewer digs deeper.
- Real uses of recursion: tree/graph traversal, quicksort/mergesort, JSON parsing, directory walking, "divide & conquer."

---

## 5. How do you handle a situation where you're given a problem but don't know where to start?

### Quick Answer (framework)
> I don't panic or fake progress. I **clarify the problem → break it down → find the smallest piece I *can* do → research with purpose → timebox and escalate early** with what I've tried. Starting badly is better than not starting; feedback corrects course.

### Structured answer (use this flow)

1. **Clarify before anything.** Re-read/ask: *What exactly is the input, output, and constraint? What does "done" look like?* Half of "I don't know where to start" is actually "I don't fully understand the problem." (In coding interviews: restate the problem, walk through a small example.)

2. **Work an example by hand.** Take the smallest possible input and solve it manually on paper. The manual solution usually *is* the algorithm — you just have to notice the steps you took.

3. **Decompose.** Split the problem into sub-problems. Which parts do I already know? Which one is the genuinely new/hard bit? Often 80% is familiar plumbing and the unknown is one core piece.

4. **Identify the specific unknown and research it deliberately.** Not "google the problem" — search for the *concept*: "how to detect cycles in a graph", "pandas groupby rolling window". Read docs/examples, then apply to my case.

5. **Start with a naive solution.** Brute force that works > elegant solution that doesn't. A working v1 gives me something to test against and optimize.

6. **Timebox, then collaborate.** If I'm stuck after a genuine effort (say 30–60 min), I ask for help — but **with context**: what I'm trying to do, what I've tried, and my current theory. That respects others' time and is how senior engineers actually work. HSBC's *"We succeed together"* fits this — asking early is a strength, not a weakness.

### One-line version for the interview
> *"I clarify the requirements first, solve a small example by hand to find the pattern, break the problem into known and unknown parts, build a naive working version, research the specific unknown, and if I'm still blocked, I escalate early with what I've already tried — I never silently stall."*

---

## 6. Difference between a Hash Table and a Binary Search Tree

### Quick Answer
> A **hash table** stores key→value pairs using a hash function for **O(1) average** lookups, but has **no ordering**. A **BST** stores keys in **sorted order** (left < node < right) with **O(log n)** operations, but gives you **ordered traversal, range queries, and floor/ceil** for free. Pick the hash table for pure speed; pick the BST when you need order.

### Side-by-side comparison

| Feature | Hash Table | Binary Search Tree |
|---|---|---|
| **Structure** | Array of buckets + hash function | Tree; left subtree < node < right subtree |
| **Lookup / Insert / Delete** | **O(1) average**, O(n) worst (collisions) | **O(log n) average**, O(n) worst (unbalanced) |
| **Worst-case fix** | Good hash + resizing | **Balanced** variants: AVL, Red-Black → guaranteed O(log n) |
| **Ordering** | None — iteration order is arbitrary (Python dict is insertion-ordered by convention, not sorted) | In-order traversal = sorted order |
| **Range queries** ("all keys between 10 and 50") | Must scan everything — O(n) | O(log n + k) |
| **Min / Max / Successor / Predecessor** | O(n) — must scan | O(log n) — walk left-most / right-most |
| **Nearest key / floor / ceiling** | Not supported | Natural in a BST |
| **Memory** | Extra space for unused buckets (load factor < 1); poor cache behavior | One node per element + 2 child pointers; better cache locality |
| **Requires** | A good, fast **hash function**; keys must be hashable | Keys must be **comparable** |
| **Typical uses** | Caches, dictionaries/maps, counting frequency, de-duplication, symbol tables | Databases indexes (B/B+ trees — a BST cousin), ordered maps (Java `TreeMap`, C++ `std::map`), range/ranking queries |

### Mini demo (Python)

```python
# Hash table = dict: fast exact lookups, no order
ages = {"asha": 25, "ravi": 31, "mei": 28}
print(ages["ravi"])          # O(1) average — instant by key
# range queries over keys -> impossible efficiently; must scan all keys

# BST behavior: sorted traversal comes free
# (using a sorted structure / std::map equivalent)
import bisect
keys = [25, 31, 28]                # kept sorted in a BST
keys.sort()
print(keys)                        # [25, 28, 31] — in-order = sorted
i = bisect.bisect_left(keys, 29)   # floor/ceiling queries are O(log n)
print(keys[i])                     # 31 — smallest key >= 29
```

### Interview one-liner
> *"Hash tables buy you O(1) exact lookups at the cost of any ordering; BSTs pay O(log n) per operation but maintain sorted order, so they answer range, min/max, and nearest-key queries efficiently. In a banking context: a hash table is great for a quick account-number lookup, while a tree fits 'give me all transactions between these two timestamps.'"*

---

## 7. How do you approach learning a new programming language or technology?

### Quick Answer
> **Learn by building.** I get a 10,000-ft overview → set up the environment → build a small real project immediately → read docs *as needed* → read others' code → go deeper on internals → teach it back. Motivation comes from a project, retention comes from using it.

### Structured answer

1. **Orientation (30 min, not 30 days).** Skim the official "getting started": what is this tool *for*, what problems does it solve, what is it *not* for? What are its 5–6 core concepts?

2. **Set up and run "Hello World" on day one.** A working environment removes the biggest friction. (E.g., for Rust: `cargo new`, `cargo run`.)

3. **Build something real immediately.** Pick a tiny project I actually care about — a CLI tool, a small API, a script that automates something boring. Project-driven learning forces me past tutorial hell.

4. **Learn concepts just-in-time.** When stuck, read the official docs and examples for *that specific thing*, not the whole manual. Docs first, then Stack Overflow/blogs, then source code.

5. **Read other people's code.** Popular open-source repos teach idioms and conventions — how the language is *really* written, not just how it compiles.

6. **Go a level deeper.** Once productive, learn the "why": memory model, async internals, how the compiler/interpreter works, best practices, common pitfalls. This separates "I can use it" from "I can debug it under pressure."

7. **Teach / write it down.** Notes, a small blog post, or explaining to a teammate. If I can't explain it simply, I don't understand it yet.

8. **Use spaced repetition of practice.** Rebuild one small thing in the new tech after a week — recall cements it.

### Concrete example to cite
> *"When I needed RAG concepts quickly, I didn't binge 20 hours of videos — I first built a toy: 10 documents, an embedding model, a nearest-neighbor search, a prompt with retrieved context. Once it worked end-to-end, I went back and studied chunking strategies, vector index types like HNSW/IVF, and evaluation. Building first gave every concept a place to stick."*

*(Adjust the example to your own story — the structure matters more than the topic.)*

---

## 8. Describe a situation where you had to work with a team to solve a problem (STAR)

### Quick Answer
> Use the **STAR** method: **S**ituation → **T**ask → **A**ction → **R**esult. Pick a real story with a measurable outcome, emphasize *collaboration* (not just your solo brilliance), and end with what you learned.

### The STAR framework

| Letter | Meaning | Interview tip |
|--------|---------|---------------|
| **S — Situation** | Set the scene briefly | 2–3 sentences max; give context (team, deadline, stakes) |
| **T — Task** | Your specific responsibility | Say "my role was…" — own it |
| **A — Action** | What *you* did (plus how the team worked) | The longest part; use "I" more than "we" for your actions |
| **R — Result** | Outcome, ideally quantified + what you learned | Numbers impress: time saved, bugs fixed, deadline met |

### Sample answer (adapt to YOUR real experience — never fabricate)

> **Situation:** *"In my final-year group project, our five-person team was building a web application for [campus event management], and two weeks before the deadline our login module kept failing under testing — sessions were dropping randomly, and nobody could pin down the cause."*
>
> **Task:** *"As the backend lead, I was responsible for getting authentication working, but the fix needed the frontend and database members too — the bug spanned all three areas."*
>
> **Action:** *"I organized a short daily 15-minute sync instead of our usual long meetings, and set up a shared document where everyone logged what they'd tried. I pair-debugged with the frontend member and we traced the issue to a token-expiry mismatch — the backend set 15 minutes, the frontend assumed 24 hours. Instead of just patching it, I added a small integration test suite so configuration drift like this would fail loudly in CI, and I documented the token flow so the whole team understood it."*
>
> **Result:** *"We fixed it in three days and shipped on time, scoring [X% / top grade]. The test suite caught two more bugs before submission. My biggest takeaway was that when a problem crosses team boundaries, shared visibility — short syncs and a written trail — beats heroic individual debugging."*

### What interviewers grade this on
- **Collaboration:** did you lift the team, not just yourself?
- **Conflict handling:** did you disagree constructively? (If your story has a small conflict you resolved well, even better.)
- **Ownership + humility:** "I did X" without ego; credit shared.
- **Reflection:** did you learn something reusable?

**Have 2–3 stories ready:** one technical bug, one conflict/ disagreement resolved, one where you helped a struggling teammate (that last one maps beautifully to *"We succeed together"*).

---

## 9. Role of a software developer at HSBC, and how you can contribute

### Quick Answer
> At HSBC, a software developer builds and maintains the systems behind banking — payments, trading platforms, digital banking apps, risk and compliance engines — with a huge emphasis on **security, reliability, and regulatory compliance**. I'd contribute by writing solid, tested, secure code, collaborating across global teams, and bringing energy around modern practices like cloud and AI.

### What the role actually involves (show you understand banking tech)

- **Building & maintaining core platforms:** digital banking (mobile/web), payments infrastructure, trade and treasury systems, data platforms, risk models.
- **Full SDLC ownership:** requirements → design → coding → unit/integration tests → CI/CD → deployment → monitoring. Agile squads with testers, BAs, product owners.
- **Security & compliance first:** banking software is heavily regulated — secure coding (input validation, encryption, access control), audit trails, and strict change management matter as much as features. Downtime = real money + real reputational damage.
- **Scale & reliability:** systems must be highly available, fault-tolerant, and perform under huge transaction volumes — hence interest in cloud, distributed systems, observability.
- **Global collaboration:** teams distributed across countries (e.g., UK, India, Hong Kong, Canada) — clear documentation and async communication are part of the job.
- **Modernization:** HSBC is actively investing in cloud migration, DevOps, data/AI — so developers who understand both legacy stability and modern tooling are valuable.

### "How I'd contribute" script
> *"Three concrete ways. **First**, quality and security: I write tested, readable code and I care about edge cases — in banking, a subtle bug isn't just a crash, it's someone's money, and I take that seriously; it also fits HSBC's 'We take responsibility' value. **Second**, I'm a collaborator and learner: I document well, ask good questions early, and I'd want to absorb the domain knowledge — banking logic is as important as the code. **Third**, I bring current, hands-on interest in areas HSBC is investing in — AI/LLM systems and RAG, which I've studied deeply, and cloud-native practices — so I can contribute to modernization initiatives while learning the regulated-finance mindset from experienced engineers around me."*

**Research hooks you can drop in:** HSBC's app modernization/cloud partnerships, its AI Centre of Excellence, its shift toward digital-first banking, sustainability/green financing goals. Pick one and be ready to say *why* it interests you.

---

## 10. Explain Object-Oriented Programming and how it's used in software development

### Quick Answer
> OOP organizes software around **objects** — data (attributes) + behavior (methods) bundled together — modeled on real-world entities, instead of loose functions and data. Its four pillars are **Encapsulation, Abstraction, Inheritance, Polymorphism**. It's used to build large, maintainable systems because it maps cleanly to real domains and supports reuse and modularity.

### The Four Pillars (with one-line examples)

| Pillar | Meaning | Everyday example |
|--------|---------|------------------|
| **Encapsulation** | Bundle data + methods; hide internals; access via a controlled interface | `BankAccount` keeps `__balance` private; you deposit/withdraw via methods that validate, never by touching the field directly |
| **Abstraction** | Expose *what* it does, hide *how* | You call `payment_gateway.charge(card, amount)` without knowing Stripe's internals |
| **Inheritance** | A child class reuses/extends a parent's behavior | `SavingsAccount` and `CurrentAccount` both extend `Account` — shared logic lives once |
| **Polymorphism** | One interface, many forms; behavior chosen by the actual object | `account.calculate_interest()` behaves differently for Savings (4%) vs Current (0%) — same call, different result |

### Compact demo

```python
from abc import ABC, abstractmethod

class Account(ABC):                      # Abstraction: abstract base class
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance         # Encapsulation: private attribute

    def deposit(self, amount):
        if amount <= 0:                  # logic guarded behind a method
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def get_balance(self):               # controlled read access
        return self.__balance

    @abstractmethod
    def calculate_interest(self):        # subclasses MUST implement
        ...

class SavingsAccount(Account):           # Inheritance
    def calculate_interest(self):        # Polymorphism (overriding)
        return self.get_balance() * 0.04

class CurrentAccount(Account):
    def calculate_interest(self):
        return 0.0

accounts = [SavingsAccount("Asha", 10000), CurrentAccount("Ravi", 50000)]
for acc in accounts:                     # one interface, many behaviors
    print(acc.owner, acc.calculate_interest())   # 400.0   0.0
```

### How OOP is used in real software development

- **Domain modeling:** classes map to real entities — `Customer`, `Loan`, `Transaction`, `Card`. This makes code communicative: the codebase mirrors the business.
- **Reuse & DRY:** common behavior lives in base classes; features extend rather than rewrite (inheritance + composition).
- **Modularity & team scale:** different developers own different classes/modules; well-defined interfaces mean changes inside a class don't break others (low coupling, high cohesion).
- **Design patterns are OOP in action:** Strategy (swap payment methods), Factory (create account types), Observer (event notifications), Singleton (DB connection) — interviewers love hearing you know these exist.
- **Framework ecosystems:** virtually every major framework (Spring, Django, .NET, Android) is class-based — you extend their base classes and override hooks.
- **Testability:** encapsulated classes with injected dependencies are easy to unit test with mocks.

### Balanced view (bonus points)
> *"OOP is a tool, not a religion. Deep inheritance hierarchies become brittle — modern practice prefers **composition over inheritance** and pragmatic mixes with functional styles (e.g., Python and Kotlin freely mix paradigms). Good OOP = small classes, clear interfaces, low coupling."*

---

# Part 2 — Round 1 Deep-Dives (from the interview process notes)

---

## C++: Exception handling (`try`, `catch`, `throw`)

### Quick Answer
> Exception handling separates normal code from error handling. `throw` raises an exception object when something goes wrong; `try` wraps the risky code; `catch` handles the thrown exception by type. Unhandled exceptions call `std::terminate` and crash the program.

### Code

```cpp
#include <iostream>
#include <stdexcept>
using namespace std;

double divide(int a, int b) {
    if (b == 0)
        throw invalid_argument("Division by zero!");   // raise
    return static_cast<double>(a) / b;
}

int main() {
    try {                                              // risky code
        cout << divide(10, 2) << endl;   // 5
        cout << divide(10, 0) << endl;   // throws here
        cout << "This line is never reached";
    }
    catch (const invalid_argument& e) {                // handle by type
        cout << "Error: " << e.what() << endl;
    }
    catch (...) {                                      // catch-all (last resort)
        cout << "Unknown error" << endl;
    }
    cout << "Program continues normally" << endl;      // flow resumes
    return 0;
}
```

### Key points to say out loud

- **`throw exception_object;`** — can throw any type, but throwing **standard exception classes** (`std::runtime_error`, `std::invalid_argument`, `std::out_of_range`…) is best practice; `.what()` returns the message.
- **`try { }`** — defines a guarded region; if any statement throws, the rest of the block is skipped and control jumps to the matching `catch`.
- **`catch (const Type& e)`** — matched **in order, by type**; catch **derived types before base** (`catch(...)` must be last).
- **Stack unwinding** — when an exception is thrown, local objects in every frame between throw and catch are destructed properly (RAII is why C++ doesn't leak here). *Mentioning RAII + unwinding = instant credibility.*
- **Best practices:** throw by value, catch by (const) reference; don't use exceptions for normal control flow; `noexcept` marks functions that promise not to throw.
- **Difference from return codes:** errors can't be silently ignored; separates the happy path from error paths; propagates across many call levels automatically.

---

## C++: `struct` vs `class`

### Quick Answer
> Almost identical in C++. The **only** differences: members of a `struct` are **public by default**, members of a `class` are **private by default**; and default inheritance is `public` for struct, `private` for class. Convention: `struct` for passive data bundles (PODs), `class` for types with invariants and behavior.

```cpp
struct S { int x; };   // x is PUBLIC by default
class  C { int x; };   // x is PRIVATE by default

struct SD : Base {};   // inherits PUBLIC by default
class  CD : Base {};   // inherits PRIVATE by default
```

| Aspect | `struct` | `class` |
|---|---|---|
| Default member access | **public** | **private** |
| Default inheritance | **public** | **private** |
| Everything else (constructors, methods, templates, inheritance…) | Same | Same |
| Conventional use | Plain data aggregates (`Point{x,y}`), configs, C-compat | Encapsulated types with behavior & invariants |

*(In C++ you *can* add methods to a struct — that's not the difference. If someone says "structs can't have functions", that's C thinking — correct it politely: that's true in C, not C++.)*

---

## Python: Tuples vs Lists, Immutability, Exception handling

### Tuples vs Lists

| Aspect | **Tuple** `(1, 2, 3)` | **List** `[1, 2, 3]` |
|---|---|---|
| Mutability | **Immutable** — cannot change after creation | **Mutable** — can add/remove/change |
| Syntax | Parentheses `()` | Square brackets `[]` |
| Methods | Few (`count`, `index`) | Many (`append`, `pop`, `sort`, …) |
| Performance | Faster, less memory (fixed size) | Slightly slower |
| Usable as **dict key** / set element | Yes (hashable) | No (unhashable) |
| Semantics | Fixed collection of *different things* — `(lat, lon)`, `(name, age)` | Collection of *similar things* to iterate/modify |
| Packed/returned values | Functions return tuples naturally: `return x, y` | — |

```python
point = (10, 20)          # tuple — fixed coordinates, safe from modification
points = [point, (5, 5)]  # list — grows/shrinks
# point[0] = 99  -> TypeError! 'tuple' object does not support item assignment
a, b = point             # tuple unpacking
loc = {point: "home"}    # tuple works as dict key; list would raise TypeError
```

### What "immutability" means (and why it matters)

- An immutable object **cannot be changed in place** after creation. Tuples, strings, integers, floats, frozensets are immutable; lists, dicts, sets are mutable.
- **Not "unassignable", but "unchangeable":** `s = "hi"; s = s + "!"` doesn't modify the old string — it creates a *new* string object and rebinds the name.
- **Why it matters:**
  1. **Safety** — data can't be corrupted by accident (great for constants, config, function defaults).
  2. **Hashability** — immutable objects can be dict keys / set members because their hash never changes.
  3. **Thread-safety** — shared immutable data needs no locking.
  4. **Performance** — Python can intern/copy immutable objects cheaply.

```python
s = "hello"
s.upper()          # returns "HELLO" — a NEW string; s is still "hello"
t = (1, [2, 3])
t[1].append(4)     # works! The tuple is immutable, the LIST inside is not.
                   # (great trick question: tuple holds a reference; the object it
                   #  references can still mutate)
```

### Python exception handling

```python
try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:                       # specific first
    print("That wasn't a number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:                   # general fallback, with the message
    print(f"Unexpected error: {e}")
else:
    print("Success:", result)            # runs ONLY if no exception
finally:
    print("Always runs (cleanup)")       # cleanup: files, connections, locks
```

**Key points:**
- **`else`** runs only when no exception occurred; **`finally`** always runs — even during a `return` or an uncaught exception — making it ideal for cleanup (though `with` context managers are preferred for resources).
- Order matters: **specific exceptions before general** (`ZeroDivisionError` before `Exception`), or the general one swallows everything.
- Raise your own: `raise ValueError("Amount must be positive")`; define custom classes by inheriting from `Exception`.
- Re-raise inside `except` with bare `raise` when you want to log but not swallow.
- EAFP philosophy: *"Easier to Ask Forgiveness than Permission"* — Python prefers try/except over pre-checking (`if key in dict` vs catching `KeyError`).

---

## SQL vs NoSQL (with advantages, disadvantages & use cases)

### Quick Answer
> **SQL (relational)** databases store structured data in tables with fixed schemas and give you ACID transactions and joins. **NoSQL** databases trade the rigid schema for horizontal scalability and flexibility, coming in document, key-value, column-family, and graph flavors. Choose SQL for consistency-heavy structured data (payments, ledgers); choose NoSQL for scale/flexibility-heavy workloads (feeds, catalogs, caching, recommendations).

### Comparison table

| Aspect | SQL (RDBMS) | NoSQL |
|---|---|---|
| **Data model** | Tables (rows & columns), relations via foreign keys | Documents (JSON-like), key-value, wide-column, graph |
| **Schema** | **Fixed, predefined**; migrations to change | **Flexible/dynamic**; each record can differ |
| **Scaling** | **Vertical** (bigger server); read replicas for horizontal | **Horizontal** (sharding built-in, add commodity nodes) |
| **Consistency** | Strong — **ACID** transactions | Often **eventual consistency** (some, e.g., MongoDB, offer ACID per-doc/txn now) |
| **Query language** | Standard **SQL** — powerful joins, aggregations | Varies per DB (Mongo query language, CQL, Gremlin); joins limited |
| **Best when** | Data is structured & relational; integrity is critical | Data is semi/unstructured; huge volume/velocity; schema evolves fast |
| **Examples** | MySQL, PostgreSQL, Oracle, SQL Server, IBM Db2 | MongoDB (doc), Redis & DynamoDB (KV), Cassandra (column), Neo4j (graph) |

### Advantages & disadvantages

**SQL —**
- ACID guarantees → safe money transactions; powerful joins & complex queries; mature tooling; data integrity via constraints; standardized language.
- Harder to scale writes horizontally; rigid schema slows agile iteration; object-relational impedance for nested data; can be costly at extreme scale.

**NoSQL —**
- Flexible schema (rapid iteration); horizontal scale-out & high throughput; designed for big data & real-time web; high availability (replication built-in); matches app objects (JSON) naturally.
- Eventual consistency → not naturally suited to transactions (though support is improving); no universal query standard → vendor lock-in; joins/aggregations often done in app code; less mature integrity enforcement.

### NoSQL types + real use cases

| Type | Model | Example DBs | Use case |
|---|---|---|---|
| **Document** | JSON-like documents | MongoDB, CouchDB | Product catalogs, user profiles, content management — nested, evolving structures |
| **Key-Value** | Opaque values by key | Redis, DynamoDB | Caching, session storage, shopping carts, leaderboards — microsecond lookups |
| **Wide-column** | Rows w/ many sparse columns, column families | Cassandra, HBase | Time-series, IoT telemetry, write-heavy logs, messaging metadata |
| **Graph** | Nodes + edges | Neo4j | Social networks, fraud detection (transaction networks!), recommendations — "friends of friends" queries |

### Banking-flavored closing line
> *"A bank is the textbook case for SQL: a payments ledger absolutely needs ACID — the debit and credit must both happen or neither. But the same bank uses NoSQL around it: Redis for session caching, Cassandra for high-volume transaction logs, maybe a graph DB for fraud patterns. Modern architectures are usually **polyglot** — the right store for each workload."*

---

## OOP extras the round explicitly mentioned

### Inheritance (recap + types)
- Child class acquires parent's members → **reuse + extensibility**.
- Types: **Single** (A→B), **Multilevel** (A→B→C), **Hierarchical** (one parent, many children), **Multiple** (many parents), **Hybrid** (mix).
- C++ supports multiple inheritance (watch the **diamond problem** → solved by `virtual` inheritance); Java allows multiple inheritance of *interfaces* only.

### Function overloading & the two polymorphisms
- **Overloading** (compile-time / static binding): same function name, **different parameter lists** (number/types). Return type alone can't distinguish.

```cpp
int    area(int side);              // square
int    area(int l, int w);          // rectangle
double area(double radius);         // circle
// The compiler picks the right one by the arguments — resolved at COMPILE time.
```

- **Compile-time polymorphism** — resolved by the compiler: **function overloading** and **operator overloading** (`+` works for ints, strings, complex numbers…). Fast, no runtime cost.
- **Runtime polymorphism** — resolved during execution via **virtual functions / overriding**: a base-class pointer/reference decides *which* derived `speak()` to call based on the actual object, using the **vtable**.

```cpp
class Animal {
public:
    virtual void speak() { cout << "..."; }     // virtual → runtime dispatch
    virtual ~Animal() = default;                 // ALWAYS virtual destructor
};
class Dog : public Animal {
public:
    void speak() override { cout << "Woof"; }    // overriding
};
Animal* a = new Dog();
a->speak();          // "Woof" <- decided at RUNTIME by the real object type
```

| | Compile-time | Runtime |
|---|---|---|
| Mechanism | Overloading / operator overloading | Overriding + `virtual` |
| Binding | Static, at compile time | Dynamic, via vtable |
| Speed | Faster | Tiny indirection cost |
| Also called | Static / early binding | Dynamic / late binding |

---

# Part 3 — Round 2 Deep-Dives (AI, LLM & RAG Concepts)

---

## Retrieval-Augmented Generation (RAG)

### Quick Answer
> RAG = **an LLM + a search engine over your own data**. At query time we retrieve the most relevant chunks from a knowledge base and stuff them into the prompt, so the model answers **from your documents** instead of only its frozen training memory. It fights hallucination, enables citations, and updates instantly with new data — no retraining.

### Architecture & step-by-step working

**Two phases:**

**(1) Ingestion (offline, done once / on updates):**
1. **Load** documents (PDFs, HTML, tickets, wikis).
2. **Chunk** them into overlapping pieces (~300–800 tokens) — long docs don't fit and dilute retrieval.
3. **Embed** each chunk with an embedding model → a **vector** capturing its meaning.
4. **Store** vectors + text + metadata in a **vector database** (FAISS, Pinecone, Weaviate, Chroma, Milvus).

**(2) Query time (online, per user question):**
1. **Embed the user's question** with the *same* embedding model.
2. **Retrieve** top-k most similar chunks (similarity search in the vector DB).
3. **(Optional) Rerank** the candidates with a stronger cross-encoder for precision.
4. **Augment** — build a prompt: *"Answer using ONLY the context below: [chunks] Question: [query]"*.
5. **Generate** — the LLM answers grounded in the retrieved chunks, ideally citing sources.

```
User Q ──► Embedder ──► Vector DB (top-k) ──► Prompt = context + Q ──► LLM ──► Answer + citations
```

*(Offline: docs → chunks → embeddings → stored in the vector DB.)*

### RAG vs Fine-tuning — when to prefer RAG

| Concern | RAG | Fine-tuning |
|---|---|---|
| Knowledge changes often | **Winner** — just update the index | Retrain needed for new facts |
| Need sources/citations | Native (point at the chunks) | Hard |
| Cost & speed to build | Hours–days, no GPUs needed | Weeks, data + training cost |
| Hallucination | Reduced (grounded in evidence) | Can still hallucinate |
| Changing style/format/tone of output | Weak | **Winner** — this is what FT is for |
| Teaching a new *task/skill* | Weak | **Winner** |
| Domain vocabulary & conventions | Partially | Strong |

**The killer line:** *"Fine-tuning teaches the model **how to behave**; RAG supplies the model **what to know**. For a bank whose policies change and whose answers must be traceable to a source document, RAG is the natural default — e.g., answering employee questions from HR policy PDFs with citations."*

*(They're complementary: fine-tune for style/skill, RAG for facts — production systems often use both.)*

---

## Vector Databases, Embeddings & Similarity Search

### Embeddings
- An embedding converts text (image, audio…) into a **dense vector of numbers** (e.g., 384–1536 dims) where **semantic similarity becomes geometric closeness**.
- *"How do I reset my password?"* lands near *"I can't log into my account"* — even though they share almost no words. Keywords fail there; embeddings don't.
- Produced by transformer models (e.g., `all-MiniLM-L6-v2`, OpenAI `text-embedding-3`). Same model must be used for docs and queries.

### Vector databases
- Purpose-built stores for **high-dimensional vectors + metadata**, supporting **approximate nearest neighbor (ANN)** search at scale.
- Examples: **FAISS** (library), **Chroma** (simple/local), **Pinecone** (managed), **Weaviate**, **Milvus**, pgvector (Postgres extension).
- Features beyond kNN: metadata filtering, hybrid search (vectors + keywords), sharding/replication.

### Similarity search techniques
- **Similarity metrics:**
  - **Cosine similarity** — angle between vectors (most common for text): `cos(a,b) = (a·b)/(|a||b|)`; 1 = identical direction.
  - **Euclidean (L2)** — straight-line distance; smaller = closer.
  - **Dot product** — favors magnitude; common in recommendation systems.
- **Exact kNN is O(n·d)** — comparing the query to every vector is too slow at millions of vectors → **ANN indexes** trade a little recall for massive speed:
  - **IVF (Inverted File):** cluster vectors into cells (k-means); search only the nearest few cells.
  - **HNSW (Hierarchical Navigable Small World):** layered graph; start at a sparse top layer, greedily descend toward the query — very fast, very popular, memory-hungry.
  - **PQ (Product Quantization):** compress vectors into codes → smaller memory, approximate distances.

---

## FAISS — purpose, efficiency, applications

### Quick Answer
> **FAISS (Facebook AI Similarity Search)** is Meta's open-source **library** (not a server) for **fast similarity search and clustering of dense vectors**, built for billion-scale collections — the standard engine for semantic search, RAG retrieval, deduplication, and recommendations.

### Why it's efficient (the part they probe)
1. **ANN indexes, not brute force.** Instead of comparing the query to all N vectors (O(N)), FAISS builds structures like **IVF** (search only nearby clusters) and **HNSW** (graph navigation) → orders of magnitude faster with ~95–99% recall.
2. **Product Quantization (PQ).** Splits each 128-dim vector into 8 sub-vectors and stores a 1-byte code for each instead of 128 floats → ~16× memory compression, distances estimated from lookup tables → billion-vector search on one machine.
3. **SIMD/GPU acceleration.** Hand-optimized CPU instructions + GPU versions for throughput.
4. **Trade-off dial:** you choose the speed/recall/memory balance per index (`IndexFlatL2` = exact but slow; `IVF+PQ` = fast, approximate, tiny).

```python
import faiss, numpy as np
d = 384                                   # embedding dimension
index = faiss.IndexFlatIP(d)              # exact inner-product index (demo)
vectors = np.random.rand(10000, d).astype('float32')
index.add(vectors)                        # store embeddings
query = np.random.rand(1, d).astype('float32')
scores, ids = index.search(query, k=5)    # 5 nearest neighbors
# Production: faiss.IndexIVFFlat(quantizer, d, nlist) + index.train(...) -> fast ANN
```

### Practical applications
- **RAG / semantic search** — retrieve relevant document chunks (the classic use).
- **Deduplication & near-duplicate detection** — articles, listings, plagiarism.
- **Recommendations** — "similar products / songs / movies" via item-embedding similarity.
- **Image search & face matching** — image embeddings, same math.
- **Anomaly & fraud detection** — a transaction far from its neighbors is suspicious.

---

## Large Language Models (LLMs)

### High-level training process (3 stages — say it like this)

1. **Pre-training (the expensive part).** A transformer predicts the **next token** over trillions of tokens of web text, code, books. Objective is simple; scale makes it learn grammar, facts, and reasoning. Result: a **base model** — brilliant text-completer, no instruction-following. Costs weeks on thousands of GPUs.
2. **Supervised Fine-tuning (SFT).** Curated examples of high-quality prompt→response pairs teach it to *behave* like an assistant — follow instructions, refuse harmful stuff, format answers.
3. **Alignment (RLHF/RLAIF/DPO).** Humans (or AI judges) rank model outputs; a **reward model** learns those preferences; **reinforcement learning** optimizes the model to produce outputs humans prefer — helpful, honest, harmless. *(For open models: base → instruct via stages 2+3.)*

### Limitations (know several, they always ask)

| Limitation | What it means |
|---|---|
| **Hallucination** | Generates fluent, confident **falsehoods** — it models *plausibility*, not *truth* |
| **Knowledge cutoff** | Frozen at training time; knows nothing newer (→ RAG's raison d'être) |
| **No real reasoning guarantees** | Can fail at arithmetic/logic; chain-of-thought helps but isn't proof |
| **Context window limits** | Finite memory (~4K–1M tokens); "lost in the middle" on long inputs |
| **Bias** | Absorbs and can amplify biases present in training data |
| **Cost & latency** | Big models = expensive + slow; scaling is nontrivial |
| **Nondeterminism** | Temperature sampling → different answers to the same prompt |
| **Prompt injection / security** | Untrusted text can hijack instructions — a real concern in banking chatbots |
| **Data privacy** | Sending sensitive data to external APIs needs governance (big deal at banks) |
| **No true memory/agency** | Stateless per call; "memory" is an app-level bolt-on |

### Fine-tuning vs Prompt Engineering — the difference

| | **Prompt Engineering** | **Fine-tuning** |
|---|---|---|
| **What it is** | Crafting inputs to steer a frozen model: instructions, few-shot examples, roles, chain-of-thought, output-format constraints | **Updating model weights** by training on your example data |
| **Changes** | Nothing about the model — only the prompt | The model itself (all weights, or a low-rank adapter with **LoRA/PEFT**) |
| **Cost/time** | Minutes; free | Days–weeks; needs data + GPUs |
| **Best for** | Formatting, tone, few-shot patterns, quick iteration, most one-off tasks | Consistent style at scale, specialized domains/tasks, shorter cheaper prompts, small models matching big-model quality |
| **Data needed** | None (a few examples inline) | Hundreds–thousands of quality examples |
| **Maintenance** | Edit text instantly | Retrain to update |
| **Risks** | Long prompts cost tokens; fragile to rewording; can't teach brand-new skills | Overfitting/catastrophic forgetting; needs ML expertise; versioning burden |

**Soundbite:** *"Prompt engineering is free and instant but capped — it can't inject new knowledge reliably or enforce a very specific output style at scale. Fine-tuning bakes behavior into the weights, costs real money and data, and becomes the choice when prompting alone plateaus. Rule of thumb: **prompt first, RAG for knowledge, fine-tune last** — and they compose: a fine-tuned model can still be RAG-grounded and prompt-templated."*

---

# Part 4 — Cheat Sheet (night-before revision)

| Question | 10-second recall |
|---|---|
| **Normalization** | Reduce redundancy & anomalies; 1NF atomic → 2NF no partial dep → 3NF no transitive dep → BCNF determinant = superkey. *"The key, the whole key, nothing but the key."* |
| **Max subarray** | Kadane: `cur = max(x, cur+x)`; track global best; O(n)/O(1); init with `arr[0]` for all-negative arrays |
| **HSBC culture** | Purpose: *open up a world of opportunity*. Values: **get it done / value difference / take responsibility / succeed together**. Founded 1865 HK, HQ London, global & values-driven |
| **Recursion** | Function calls itself on smaller input; needs **base case**; `n! = n·(n-1)!`; call stack unwinds; watch stack depth |
| **Unsure where to start** | Clarify → small example by hand → decompose → naive version → targeted research → timebox → escalate with context |
| **Hash table vs BST** | O(1) unordered vs O(log n) ordered; hash = lookups; BST = ranges/min/max/floor-ceil; balanced (AVL/RB) fixes worst case |
| **Learning new tech** | Overview → env setup → **build a real small project** → just-in-time docs → read others' code → internals → teach back |
| **Teamwork (STAR)** | Situation → Task → Action ("I…") → Result (quantified + lesson); prepare bug, conflict, and helping-teammate stories |
| **Dev at HSBC** | Banking systems: payments, digital channels, risk — security/compliance/reliability first; contribute quality code + collaboration + AI/cloud energy |
| **OOP** | Objects = data + behavior; **Encapsulation, Abstraction, Inheritance, Polymorphism**; maps domain to code; composition > deep inheritance |
| **try/catch/throw (C++)** | throw raises, try guards, catch handles by type (derived before base); stack unwinding + RAII; catch by const ref |
| **struct vs class (C++)** | Identical except defaults: struct = public members + public inheritance; class = private. Convention: POD vs behavior |
| **Tuples vs lists** | Tuple immutable, hashable, fixed → dict keys; list mutable, append/pop → collections. Immutability = safe, hashable, thread-friendly |
| **Python exceptions** | try / except (specific→general) / else / finally; raise custom Exception subclasses; EAFP |
| **SQL vs NoSQL** | Tables+ACID+joins+vertical scale vs flexible schema+horizontal scale+eventual consistency; doc/KV/column/graph; polyglot persistence |
| **RAG** | Retrieve chunks from your vector store → put in prompt → grounded answer with citations; updates instantly; vs FT: **facts vs behavior** |
| **Embeddings/Vector DB** | Meaning as vectors; cosine similarity; ANN indexes (IVF, HNSW, PQ) beat exact O(n) search; FAISS/Pinecone/Weaviate/Milvus |
| **FAISS** | Meta's ANN library; IVF + HNSW + PQ + SIMD/GPU; billion-scale; uses: RAG, dedup, recommendations, image search, fraud |
| **LLMs** | Pre-train (next token, trillions of tokens) → SFT (instructions) → RLHF (align). Limits: hallucination, cutoff, bias, cost. Prompt-first → RAG → fine-tune last |

---

*Good luck! Answer with the Quick Answer first, then expand only if they want depth. Calm, structured, honest — that's the whole game.*
