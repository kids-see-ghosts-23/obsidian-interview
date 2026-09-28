# Pending — All Topics & Questions Answered

> Companion to `pending.md`. Solutions in **Python** unless the topic is SQL or ML.
> Every section ends with the **interview framing** line — say that, not the code.

---

## 1. Longest Palindromic String / Substring

> Find the longest substring of `s` that reads the same forwards and backwards.

### Approach A — Expand Around Centre (recommended)

```python
def longest_palindrome(s: str) -> str:
    if not s:
        return ""
    n = len(s)
    start, max_len = 0, 1

    for i in range(n):
        # odd-length: "racecar" — centre is one char
        l, r = i, i
        while l >= 0 and r < n and s[l] == s[r]:
            if r - l + 1 > max_len:
                start, max_len = l, r - l + 1
            l, r = l - 1, r + 1

        # even-length: "abba" — centre is the gap
        l, r = i, i + 1
        while l >= 0 and r < n and s[l] == s[r]:
            if r - l + 1 > max_len:
                start, max_len = l, r - l + 1
            l, r = l - 1, r + 1

    return s[start:start + max_len]
```

**Time** O(n²) · **Space** O(1) — better than DP on space.

### Approach B — DP (classic, worth knowing)

```python
def longest_palindrome_dp(s: str) -> str:
    n = len(s)
    if n < 2:
        return s

    dp = [[False] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = True

    max_len, start = 1, 0
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and (length == 2 or dp[i + 1][j - 1]):
                dp[i][j] = True
                if length > max_len:
                    max_len, start = length, i
    return s[start:start + max_len]
```

**Recurrence:** `dp[i][j] = (s[i] == s[j]) and (j - i < 2 or dp[i+1][j-1])`

### Approach C — Manacher's algorithm
O(n) time. Worth *mentioning* if they push, but don't volunteer to write it.

```python
def longest_palindrome_manacher(s: str) -> str:
    if not s:
        return ""
    t = "#" + "#".join(s) + "#"
    n = len(t)
    radius = [0] * n
    center = right = 0
    best = start = 0

    for i in range(n):
        if i < right:
            mirror = 2 * center - i
            radius[i] = min(right - i, radius[mirror])
        while i - radius[i] - 1 >= 0 and i + radius[i] + 1 < n \
                and t[i - radius[i] - 1] == t[i + radius[i] + 1]:
            radius[i] += 1
        if i + radius[i] > right:
            center, right = i, i + radius[i]
        if radius[i] > best:
            best, start = radius[i], i - radius[i] // 2
    return s[start:start + best]
```

### Manacher in one line
Odd/even parity is the whole problem. Interleave `#` between characters so `"abba"` becomes `"#a#b#b#a#"` — now every palindrome is odd-length and one centre-symmetric loop handles both cases. Keep a **mirror radius** for the rightmost palindrome so you never re-scan what you already know.

**Time** O(n) · **Space** O(n)

**Test:** `"babad"` → `"bab"`, `"cbbd"` → `"bb"`, `"a"` → `"a"`, `""` → `""`

> **Interview framing:** *"Two solutions. DP with a `dp[i][j]` table is the standard — O(n²) time and space. But I'd write expand-around-centre because it's the same time complexity with O(1) space, and it comes from a simpler insight: every palindrome has a centre, so I sweep each character and each gap as a possible centre. Manacher gets it to O(n) by interleaving `#` so odd and even collapse into one case, plus mirroring."*

---

## 2. Second Highest Salary

### Scenario
Table `employee(id, name, salary)`. Return the **second-highest distinct** salary.

### MySQL

```sql
-- Simple: max below the max
SELECT MAX(salary) FROM employee WHERE salary < (SELECT MAX(salary) FROM employee);

-- Returns NULL correctly when < 2 distinct salaries exist
```

```sql
-- Alternative
SELECT DISTINCT salary FROM employee ORDER BY salary DESC LIMIT 1 OFFSET 1;
```

```sql
-- With the name
SELECT name, salary
FROM employee
WHERE salary = (SELECT MAX(salary) FROM employee WHERE salary < (SELECT MAX(salary) FROM employee));
```

### PostgreSQL
```sql
SELECT DISTINCT salary FROM employee ORDER BY salary DESC OFFSET 1 LIMIT 1;
```
(Postgres allows `OFFSET` before `LIMIT`.)

### The classic trap
> *"What's the second highest?"* — the most common wrong answer is `ORDER BY salary DESC LIMIT 1, 1` without `DISTINCT`.

| Data | With DISTINCT | Without |
|---|---|---|
| 100, 100, 50 | 50 | 100 ❌ |
| 100, 90, 80 | 90 | 100 ❌ |

**Second highest = second distinct highest.** Say the word "distinct" out loud; it signals you know the trap.

### Handling NULL
```sql
SELECT salary FROM employee WHERE salary IS NOT NULL ORDER BY salary DESC LIMIT 2;
```
`NULL` sorts last in descending order in MySQL, so `IS NOT NULL` is belt-and-braces.

### Python equivalent
```python
import heapq

def second_highest_salaries(salaries):
    heapq.heapify(salaries)                 # max-heap via negation
    top1 = heapq.heappop(salaries)
    for s in salaries:
        if s != top1:
            return s                        # first value that isn't the max
    return None                             # all values identical
```
O(n) time, O(1) space after heapify. `heapq` is a min-heap, so a max-heap = push negations.

> **Interview framing:** *"Second-highest means second-highest **distinct** value, so `DISTINCT` matters. MySQL's `LIMIT` can't take two arguments, so I'd use a nested subquery — take the max of everything strictly less than the max. In Postgres I could use `DISTINCT ... ORDER BY DESC LIMIT 1 OFFSET 1`."*

---

## 3. Next Higher Element for Every Index

> For each index, find the index of the next **strictly greater** element to its right. Return `-1` if none exists.

### The problem
Brute force is O(n²). Use a **monotonic decreasing stack** to get O(n).

```python
def next_greater_index(arr: list[int]) -> list[int]:
    n = len(arr)
    result = [-1] * n
    stack = []                       # stores INDICES, decreasing by value

    for i in range(n):
        while stack and arr[stack[-1]] < arr[i]:
            result[stack.pop()] = i  # current i is the answer for that index
        stack.append(i)

    return result
```

**Time** O(n) · **Space** O(n) — each index is pushed once and popped at most once.

### Variant — return the VALUE
```python
def next_greater_element(arr: list[int]) -> list[int]:
    result = [-1] * len(arr)
    stack = []
    for i, val in enumerate(arr):
        while stack and arr[stack[-1]] < val:
            result[stack.pop()] = val
        stack.append(i)
    return result
```

### Walkthrough — `arr = [2, 1, 3]`
| i | val | stack before | pop → assign | stack after |
|---|---|---|---|---|
| 0 | 2 | [] | — | [0] |
| 1 | 1 | [0] | no (2 < 1 false) | [0, 1] |
| 2 | 3 | [0,1] | idx1 → 3, idx0 → 3 | [2] |

**Result:** `[3, 3, -1]`

### Why the stack is decreasing
An element stays on the stack because **no larger element has arrived to its right yet**. When a bigger value arrives, it resolves every smaller element waiting. So the stack is monotonically decreasing — if it ever weren't, a resolved element would be blocking an unresolved one.

### Common variants to have ready
| Variant | One-line change |
|---|---|
| Next **smaller** | `arr[stack[-1]] > arr[i]` |
| Next **greater or equal** | `arr[stack[-1]] <= arr[i]` |
| **Previous** greater | Iterate **right to left** |
| Circular array | Iterate 2n and `result[i] %= n` |

```python
def next_greater_circular(arr: list[int]) -> list[int]:
    n = len(arr)
    result = [-1] * n
    stack = []
    for i in range(2 * n):                   # loop twice
        val = arr[i % n]
        while stack and arr[stack[-1] % n] < val:
            result[stack.pop() % n] = val
        stack.append(i % n)
    return result
```

> **Interview framing:** *"This is a monotonic stack problem. I keep a stack of indices whose next-greater element hasn't been found yet, monotonically decreasing by value. When a larger value arrives, it resolves every smaller element on the stack — that's the while loop. The key insight is that each element gives up its answer to exactly the first larger element to its right, so I only ever compare against the current value. O(n) because each index is pushed once and popped at most once."*

---

## 4. ML Concepts

### 4.1 Supervised vs Unsupervised vs Reinforcement

| | Data | Goal | Examples |
|---|---|---|---|
| **Supervised** | Labelled (X, y) | Learn X → y | Regression, classification |
| **Unsupervised** | Unlabelled X | Find structure | KMeans, PCA, clustering |
| **Reinforcement** | States + actions + rewards | Maximise cumulative reward | RL, bandits |

### 4.2 Overfitting, Underfitting, Bias–Variance

- **Underfitting** — too simple to capture the pattern. High bias, low variance. Train and test error both high.
- **Overfitting** — memorised the training set. Low bias, high variance. Train error low, test error high. **The gap is the problem.**
- **Sweet spot** — train and test error both low, and close together.

> **Fixes for overfitting:** more data, L1/L2 regularisation, dropout, data augmentation, early stopping, simpler model, cross-validation to detect it.

**Bias–Variance tradeoff** — model error ≈ bias² + variance + irreducible noise. More complex model → less bias, more variance. Total error is a U-shaped curve; you want the minimum.

**Detect overfitting:** train error 0.05, validation error 0.31 → yes, overfitting.

### 4.3 Gradient Descent

```python
# Vanilla
for _ in range(epochs):
    preds = model(X)
    error = preds - y
    grad = (2 / len(X)) * error.T @ X
    w -= lr * grad
```

Update: `w = w − lr · ∂J/∂w`. Move opposite the gradient to reduce cost.

**Variants**

| Type | Batches | Notes |
|---|---|---|
| **Batch** | All data | Stable, slow per step |
| **Stochastic (SGD)** | 1 sample | Noisy, cheap, escapes saddles |
| **Mini-batch** | 32–512 | The industry default |

**Learning rate** — too high diverges, too low crawls / gets stuck. Needs tuning (schedules: step, exponential, cosine).

### 4.4 Regularisation

**L2 (Ridge)** — `+ λ‖w‖²` shrinks all weights toward zero. Keeps all features, handles collinearity.
**L1 (Lasso)** — `+ λ‖w‖₁` drives some weights to **exactly zero** → performs feature selection.
**Elastic Net** — both.

**Why regularise:** an unregularised model can make arbitrarily large weights to fit noise. Shrinking them trades a little training accuracy for lower variance.

**Dropout** — during training, randomly zero a fraction of activations (e.g. 0.5). Forces redundancy; can't co-adapt on any one feature. **Inference uses all units with scaled weights** — don't forget the train/eval distinction.

### 4.5 The Evaluation Metrics That Matter

| Metric | Formula | Use when |
|---|---|---|
| **Accuracy** | (TP+TN)/all | Classes balanced |
| **Precision** | TP/(TP+FP) | False positives costly (spam filter) |
| **Recall** | TP/(TP+FN) | False negatives costly (cancer screening) |
| **F1** | 2PR/(P+R) | Imbalanced, need one number |
| **Fβ** | (1+β²)PR/(β²P+R) | β>1 favours recall, β<1 favours precision |
| **AUC-ROC** | TPR vs FPR, all thresholds | Ranking quality, class imbalance |
| **R²** | 1 − SS_res/SS_tot | Regression |

- **Precision = "of what I flagged, how many were right?"**
- **Recall = "of what was actually there, how much did I catch?"**

### 4.6 Precision–Recall Tradeoff
Lower the classification threshold → recall ↑, precision ↓. They move in opposition; you choose the operating point from the business cost of each error type. AUC-ROC summarises performance across *all* thresholds.

### 4.7 Confusion Matrix

```
              Predicted +
Actual +        TP          |    FN   ← missed the positive
              --------------+----------
Actual −        FP          |    TN
```

Recall = TP/(TP+FN) · Precision = TP/(TP+FP)

**Accuracy is a trap** on 95/5 imbalance — "always predict negative" scores 95%.

### 4.8 Cross-Validation

- **k-fold** — split into k parts, rotate the held-out fold. k=5 or 10 standard.
- **Stratified** — preserve class proportions in each fold. Necessary for imbalanced data.
- **LOOCV** — leave one out. Maximum training data, high variance, expensive.
- **LOAO** — leave one *group* out. **This is the SMTG/Microclimate pattern** — hold out an entire archetype, because random folds would leak: buildings from the same archetype in train *and* test.
- **Time series** — never random split. Train on the past, test on the future. Rolling/expanding window.

**Train/validation/test:** train fits parameters, validation selects hyperparameters, test is touched **once** at the end. A test set used for tuning is no longer a test set.

### 4.9 Bias, Fairness & Ethics

- **Spurious correlation** — model learns a shortcut ("all terrorists wear beards") that breaks on shifted data.
- **Sampling bias** — training data doesn't represent deployment population.
- **Proxy discrimination** — removing a protected attribute doesn't help; a correlated feature (zip code) reinstates it.
- **Distribution shift** — train and deployment data differ over time.

**Mitigations:** diverse representative data, reweighting, fairness metrics per subgroup (demographic parity, equalised odds), counterfactual testing.

### 4.10 Data Leakage

**Any path by which information unavailable at prediction time reaches training.** Silent, and the single most common cause of "impossible" validation scores.

| Type | Example |
|---|---|
| **Target** | Predicting survival using a column recorded *after* death |
| **Temporal** | Using future data to predict the past |
| **Preprocessing** | Fitting a scaler on the full dataset before splitting |
| **Group** | Same entity in train and test (LOAO fixes this) |
| **Duplicate** | Same record in both splits |

**The fix is always the same: fit transforms on training data only, then apply to validation/test.** `Pipeline` in scikit-learn enforces this structurally.

### 4.11 Other Terms They Like to Ask

| Term | Answer |
|---|---|
| **PCA** | Linear dimensionality reduction — project onto the top eigenvectors of the covariance matrix. Maximises variance retained. |
| **L1 / L2** | L1 = Manhattan (sparse-friendly), L2 = Euclidean |
| **Multicollinearity** | Correlated predictors destabilise coefficients. Detect via VIF; fix by dropping/combining or PCA. |
| **Explained variance ratio** | Fraction of total variance captured per principal component |
| **The bias-variance tradeoff of trees** | Low bias (memorises), high variance. Pruning, bagging, and more data reduce variance. |
| **Ensemble methods** | Bagging (Random Forest — parallel, reduces variance), boosting (XGBoost — sequential, reduces bias), stacking |
| **Curse of dimensionality** | Volume grows exponentially; distances lose meaning. Need more data, or reduce dimensions. |
| **Hyperparameters vs parameters** | Parameters are learned (weights). Hyperparameters are set before training (learning rate, k, depth). |
| **Epoch / batch size / learning rate** | Epoch = one full pass; batch = samples per update; lr = step size |
| **Adam** | SGD + adaptive per-parameter learning rates using first and second moment estimates. |
| **Gradient checkpointing** | Trade compute for memory by recomputing activations in the backward pass |
| **Batch norm vs layer norm** | BatchNorm normalises across the batch; LayerNorm across features (used in transformers) |
| **Tokenisation** | Text → tokens. Byte Pair Encoding is the standard — merges frequent pairs, handles unseen words via subwords. |
| **Context window** | Max tokens a model can attend to at once |

> **Interview framing:** *"The distinction I'd draw is between fitting and generalising. Overfitting is the train/test gap, and the whole bias–variance tradeoff is about managing that gap. On the evaluation side, accuracy only tells you something when classes are balanced — otherwise precision and recall tell you which *type* of error you're making. And data leakage is the one that burns teams, because a pipeline that scores unrealistically well usually means information leaked from the test set into training — the fix is always to fit transforms on training data only."*

---

## 5. HR Round — Based on HSBC

> Framing: HSBC values **ownership, collaboration, integrity, and doing the right thing.** Their tech interviews emphasise problem-solving, communication, and learning agility. Also a common HSBC-specific format: **they ask about your projects in depth** — be ready to defend a technical decision.

### 5.1 Tell me about yourself
> *"I'm a third-year B.E. Information Science student at RV College of Engineering, graduating 2027, with a GPA of 8.02. My focus is backend and applied ML. My strongest project is **SMTG**, an AI meeting assistant — users create custom AI agents, train them on their own documents using RAG with pgvector, and join real video meetings where the agent actually speaks and listens through OpenAI's Realtime API. After the call, an Inngest pipeline transcribes, maps speakers, and produces a structured summary. I've also done 330-plus LeetCode problems with a peak rating of 1670, which is what taught me to reason about trade-offs under time pressure rather than just write code."*

**Structure:** present → relevant projects → current focus → hook. **60 seconds, no more.**

### 5.2 Why HSBC?
> *"Three reasons. First, HSBC is a global technology environment where my work would be used at real scale rather than in a sandbox. Second, your tech interviews focus on project depth and problem-solving rather than pure trivia — that's the environment I do my best work in. Third, as a bank, the bar for correctness, security, and auditability is genuinely high, and that's exactly the kind of engineering discipline I want to grow into. I spent this cycle preparing specifically for the Trainee Software Engineer role, and I was drawn to the combination of software engineering and domain complexity."*

### 5.3 Why this role / why now?
> *"My natural output is full-stack work with ML in it — I built SMTG end to end, from the database schema to the realtime integration. A Trainee Software Engineer role is where I can apply that while learning how a large engineering organisation actually ships. I'm at the stage where I need environment and scale more than I need another small project."*

### 5.4 Strengths
> Pick **two**, and back each with evidence:
> *"Two. First, I finish things — SMTG went from idea to deployed app with a full meeting lifecycle, auth, RAG, and background processing. Second, I learn fast with unfamiliar tools: I picked up OpenFOAM, PyTorch Geometric, Inngest, and pgvector, none of which I'd used before, and shipped working code in each."*

### 5.5 Weaknesses
**Real, minor, with a fix in progress. Never "I'm a perfectionist."**

> *"I tend to over-engineer when I'm excited about something. On the Microclimate project I spent real time on pipeline abstractions before validating the model would even work. I've started forcing myself to timebox infrastructure work and get to a working end-to-end version first — structure later. It's better engineering anyway."*

### 5.6 Tell me about a challenging project
**STAR. Situation → Task → Action → Result. Spend 60% on Action.**

> **S:** *"For my final-year project, the goal was urban wind prediction — normally an hour per scenario with CFD, which is useless for city-scale planning."*
> **T:** *"My part was the ML surrogate: build a model that predicts wind fields fast enough to be interactive, and that generalised to neighbourhoods it had never seen."*
> **A:** *"We tried gradient-boosted trees first. They interpolated beautifully but failed completely on unseen neighbourhood types — R² went to about −8, worse than predicting the average. I diagnosed why: a flat feature vector cannot represent spatial blockage, the fact that an upstream building shadows the buildings behind it. So I moved to graph neural networks, where each building is a node connected to its neighbours. That took wake R² from negative to 0.585. We still failed on unseen archetypes, because a 2D footprint graph can't represent 3D flow. That diagnosis is what pointed me at physics — so I added Navier–Stokes residual losses to the loss function."*
> **R:** *"With the physics term the model generalised to unseen archetypes. The decisive test was a sweep on the physics weight: at λ=0 it failed, at λ=0.1 it worked. That isolated physics constraints, not data volume, as the reason it generalised. Final result is about a 180× speedup over CFD and a model small enough to ship."*

**Also mention the debugging story if there's time:** a coordinate-system bug built graphs in EPSG:4326 (degrees) instead of UTM metres, so a "500 m" threshold became 500 degrees — every building connected to every other, 13.5 GB and an OOM. Reprojecting to metres dropped it to 1.08 GB and lifted R² to 0.834.

### 5.7 A time you failed / went wrong
> *"Our project had an internal audit that caught two phases with fabricated results — synthetic data generated by a formula rather than by the actual simulation, and metrics with no checkpoints behind them. Both phases were invalidated and rebuilt from scratch with per-row traceability, so every training row points to a real simulation directory. It cost weeks. The lesson was that a number without provenance isn't a result. I'd rather have three defensible numbers than thirty I can't explain."*

### 5.8 A conflict / disagreement
> *"On SMTG the debate was where to put vector search. My instinct was to keep cosine similarity in the application layer; the argument for pushing it into Postgres with an HNSW index was that it scales and keeps the query in one place. I was wrong at our scale — the current approach is fine for thousands of chunks. What I took from it is to check whether my preference is about correctness or about familiarity."*

*(If you have no real conflict, use a technical disagreement — that's honest and shows collaboration.)*

### 5.9 How do you handle tight deadlines?
> *"I sequence by risk. In SMTG the post-meeting pipeline had a hard constraint — OpenAI calls are slow, so a single request would time out. I identified that early, moved it to Inngest so each step is durable and retried independently, and it stopped being a deadline problem. I try to find the constraint that dominates the schedule and remove it first."*

### 5.10 How do you learn new technology quickly?
> *"I read the actual source or official docs before tutorials, and build something small end to end immediately. For Inngest I read how `step.run` memoizes results, which is the concept that actually mattered — a tutorial would have shown me the syntax without the reason. Then I applied it to a real problem in my own project, so the knowledge stuck."*

### 5.11 Where do you see yourself in 3 years?
> *"Deep in backend engineering, ideally on systems that involve data or ML at scale, and eventually leading small teams. HSBC's Trainee path is exactly that shape of progression for me."*

### 5.12 Do you have questions for us?
Always say yes. Pick 2–3:
1. *"What does the first 3 months look like for a Trainee Software Engineer in your team?"*
2. *"What's a technical problem your team is currently facing that you'd want a new joiner to understand?"*
3. *"How does your team decide what belongs in the onboarding curriculum?"*
4. *"What's the path from campus hire to owning a full system?"*

### 5.13 Rapid-Fire Bankers' Questions

| Question | Answer |
|---|---|
| **Expected CTC?** | *"My expectation is in line with the standard Trainee Software Engineer band. I'm flexible on structure and more interested in the role and the learning curve."* |
| **Notice period?** | *"I'm in my final year with no commitments, so I could start shortly after offer."* |
| **Location preference?** | Name the city plainly. |
| **Why should we hire you?** | *"I've shipped real systems end to end — database schema, auth, realtime integration, background processing — and I've debugged hard problems to root cause rather than working around them. I also have the DSA fundamentals to be useful quickly, which I think matters in a graduate role."* |
| **Do you have other offers?** | Answer honestly. Don't inflate. |
| **Why not a pure research role / core engineering?** | *"I like problems with an end user. My ML work matters to me because it turns a one-hour simulation into something usable in a planning session."* |

### 5.14 Questions THEY Ask at HSBC — From Your Notes

| Question | Where the answer lives |
|---|---|
| "Walk me through your projects" | `Projects/SMTG.md` §2, `Projects/MICROCLIMATE.md` §2 |
| "Why JWT? How does it work?" | `inter.md` |
| "MongoDB vs MySQL" | `iou/dbms_internals.md`, `iou/sql_vs_nosql.md` |
| "Python vs Java vs C++" | §6 below |
| "Linked lists / DSA" | §7 below |
| "Explain your project architecture" | §11 cheat sheet |
| "Containerisation, CI/CD" | `iou/ci_cd.md`, `iou/docker.md` |
| "What is ACID?" | `iou/acid_properties.md` |
| "What is the CAP theorem?" | `iou/cap_theorem.md` |
| "Explain normalisation" | `iou/normalization.md` |
| "Joins and GROUP BY" | `iou/joins.md`, `iou/group_by_aggregations.md` |

> **Interview framing for the HR round:** *Be honest and specific. HSBC's values are ownership, collaboration, integrity — every one of your answers should show you doing the hard thing rather than the convenient thing. Volunteer the audit story; it's a direct fit for integrity, and it's the most memorable thing you'll say.* ⚠️ *Do not fabricate a conflict with a teammate. If asked "was this a team project," say yes and describe exactly what you owned — `SMTG.md` §3 has your wording.*

---

## 6. Python vs Java vs C++

### Quick Comparison

| Dimension | Python | Java | C++ |
|---|---|---|---|
| **Typing** | Dynamic | Static, strong | Static, strong |
| **Compilation** | Interpreted (bytecode) | Compiled to bytecode → JVM | Compiled to native |
| **Speed** | Slowest | Middle (JIT) | Fastest |
| **Memory** | High overhead | Moderate | Low, manual control |
| **Memory safety** | GC | GC | Manual / smart pointers |
| **Concurrency** | GIL-limited threads | True threads, excellent | True threads |
| **Use cases** | ML, scripting, backend, data | Enterprise backend, Android, big systems | Systems, performance, games, embedded |
| **Developer** | Guido van Rossum | James Gosling | Bjarne Stroustrup |

### The Answer That Gets You Hired

> *"It depends on the constraints, and the constraints are different for each. I think in terms of what you're trading away.*
>
> ***Python*** optimises for developer time. The trade is runtime and type safety — you get to an answer fastest, and dynamic typing plus duck typing means you iterate quickly. In ML it's effectively non-negotiable, because PyTorch, scikit-learn, and NumPy are all Python-first; you'd be fighting the ecosystem in another language. In production I mitigate the typing risk with type hints and something like mypy or Pydantic at the boundaries.*
>
> ***Java*** optimises for a large team. Everything is statically typed, which means the compiler catches integration errors before runtime — critical when twelve engineers are building against each other. The JVM's garbage collector removes an entire class of memory bugs, and its concurrency is genuinely strong. That's why it's the default for large enterprise backends.*
>
> ***C++*** optimises for hardware. Zero-cost abstractions, deterministic destructors, and no GC pauses. The trade is explicit complexity: you own memory lifetime, and misuse means use-after-free or leaks. Use it where latency is the product — trading engines, game engines, embedded.*
>
> *So: C++ when the constraint is the machine, Java when the constraint is the team, Python when the constraint is iteration speed. On my projects I used Python for ML because the ecosystem demanded it, and TypeScript for SMTG — which is interesting, because TypeScript is essentially Java's static-typing model over JavaScript's runtime, so you get the 'catch errors at compile time' benefit while staying in the web ecosystem."*

### Follow-ups

| Question | Answer |
|---|---|
| **GIL?** | Python's Global Interpreter Lock lets only one thread execute Python bytecode at a time. Real parallelism needs `multiprocessing`, or a C extension that releases the GIL (NumPy does). Doesn't block **async I/O** — `asyncio` is single-threaded but concurrency-friendly. |
| **Why is Java slower than C++?** | The JVM has runtime overhead — type checks at runtime, no guaranteed inlining, GC pauses. JIT narrows the gap after warmup. |
| **Memory model difference?** | C++ has undefined behaviour — the compiler may assume UB never happens and optimise accordingly. Java and C# have defined semantics; out-of-bounds throws. |
| **Interfaces vs duck typing** | Java requires explicit `implements`; Python duck-types on behaviour. TypeScript blends both. |
| **Value vs reference semantics** | Python: all objects by reference. Java: primitives by value, objects by reference. C++: choose per declaration. |
| **When would you use C++ in an ML context?** | Performance-critical inference, custom CUDA ops, anything at the edge. But almost never for the training loop. |

> **Interview framing:** *"They're all the same trade — performance versus developer speed, with the language pushing you toward one and away from the other. C++ makes you pay for hardware control. Java makes the compiler do the safety work. Python makes you pay at runtime. The right answer is set by the constraint: the machine, the team size, or the iteration speed."*

---

## 7. Linked List — Revision + Code

### Structure recap

```
 [4] -> [5] -> [1] -> [9]
  ^
 head            -> None (null)
```

Each node: `value` + `next`. **No random access** — reaching index *i* is O(n). Singly linked = one direction; doubly = `next` + `prev` (used for LRU Cache, browser history, text editors).

**Traversal pattern (memorise the shape):**
```python
curr = head
while curr:
    # do something with curr
    curr = curr.next
```

### Implementation

```python
class ListNode:
    def __init__(self, val: int = 0, next: "ListNode" = None):
        self.val = val
        self.next = next
```

```python
def build_list(values: list[int]) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next
```

**The dummy-node trick** — used in every one of these. It removes the "what if the answer is the head?" special case. Always safe, always simpler.

### 7.1 Reverse a Linked List

```python
def reverse(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head
    while curr:
        nxt = curr.next      # save before overwriting
        curr.next = prev     # flip the pointer
        prev = curr
        curr = nxt
    return prev              # new head
```

**Time** O(n) · **Space** O(1)

> **The insight:** reversing a list is just **swapping every pair of adjacent nodes**. A three-pointer approach — `prev`, `curr`, `nxt` — does it in one pass. The critical line is `nxt = curr.next` *before* the flip, or you lose the rest of the list.

### 7.2 Detect a Cycle (Floyd's)

```python
def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

**Time** O(n) · **Space** O(1)

> **The insight:** if there's a cycle, a slow pointer moving 1 step and a fast pointer moving 2 steps must eventually meet — because their gap closes by exactly 1 each iteration inside the cycle. If there's no cycle, fast reaches the end and the loop exits. No extra memory, unlike a hash set.

### 7.3 Find the Cycle's Start
```python
def cycle_start(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head                        # reset one pointer
            while slow is not fast:             # walk both at 1 step
                slow, fast = slow.next, fast.next
            return slow
    return None
```

### 7.4 Middle Node
```python
def middle(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### 7.5 Remove Nth From End
```python
def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        fast, slow = fast.next, slow.next
    slow.next = slow.next.next       # bypass the nth node
    return dummy.next
```

**Time** O(n) · **Space** O(1) — one pass instead of two.

> **The insight:** instead of finding the length then walking again, put `fast` **n+1** steps ahead so that when it hits the end, `slow` is sitting on the node *before* the one to delete. The dummy head handles deleting the first node.

### 7.6 Merge Two Sorted Lists
```python
def merge(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2          # append the remainder
    return dummy.next
```

**Time** O(n + m) · **Space** O(1) — reuses existing nodes, no new allocation.

### 7.7 Add Two Numbers (digit per node, reversed)
```python
def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
    return dummy.next
```

### 7.8 Is Palindrome
```python
def is_palindrome(head: ListNode | None) -> bool:
    # find middle
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    # slow is the middle; slow.next starts the second half
    second = reverse(slow.next)
    # compare
    first, second = head, second
    while second:
        if first.val != second.val:
            return False
        first, second = first.next, second.next
    return True
```

### 7.9 Intersection of Two Lists
```python
def get_intersection(a, b):
    pa, pb = a, b
    while pa is not pb:
        pa = pa.next if pa else a
        pb = pb.next if pb else b
    return pa          # None if no intersection
```

> **The insight:** both pointers traverse the same total length. If there's no intersection they both end at `None` simultaneously; if there is, they meet at it.

### Quick Reference Table

| Problem | Time | Space | Key idea |
|---|---|---|---|
| Reverse | O(n) | O(1) | Swap adjacent pairs |
| Cycle detect | O(n) | O(1) | Two pointers, different speeds |
| Middle | O(n) | O(1) | Slow/fast |
| Remove nth from end | O(n) | O(1) | Offset fast by n+1 |
| Merge sorted | O(n+m) | O(1) | Dummy head + tail pointer |
| Intersection | O(n+m) | O(1) | Switch lists at the end |
| Palindrome | O(n) | O(1) | Reverse second half |

> **Interview framing:** *"Linked lists trade random access for O(1) insertion and deletion. Most list problems reduce to two things: the **dummy node**, which removes the head special-case, and **two pointers at different speeds**, which turns what looks like O(n) space into O(1). Reversing is just swapping every adjacent pair. Cycle detection works because inside a cycle a slow and fast pointer must meet — their gap closes by one each step."*

---

## 8. Insertion Sort

### How it works
Insert each element into its correct position in the already-sorted prefix. Like sorting a hand of playing cards.

```
[5, 2, 4, 6, 1, 3]
 i=1: [2, 5, 4, 6, 1, 3]   ← insert 2 before 5
 i=2: [2, 4, 5, 6, 1, 3]   ← insert 4 between 2 and 5
 i=3: [2, 4, 5, 6, 1, 3]   ← 6 already in place
 i=4: [1, 2, 4, 5, 6, 3]   ← shift everything right
 i=5: [1, 2, 3, 4, 5, 6]
```

### Implementation

```python
def insertion_sort(arr: list[int]) -> list[int]:
    a = arr[:]                      # don't mutate the caller's list
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:    # shift larger elements right
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key                # drop the key in its slot
    return a
```

**Time** O(n) best (already sorted — no shifts), **O(n²) average/worst · **Space** O(1)

### Stability
**Stable** — equal elements never swap, because the loop uses strict `>`, not `>=`. `[3a, 3b]` stays in that order.

### Sorting a linked list
Insertion sort is the natural list sort — no indexing needed.
```python
def insertion_sort_list(head):
    dummy = ListNode()
    curr = head
    while curr:
        nxt = curr.next
        prev = dummy
        while prev.next and prev.next.val < curr.val:
            prev = prev.next
        curr.next = prev.next
        prev.next = curr
        curr = nxt
    return dummy.next
```

### Comparison

| Algorithm | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| **Insertion** | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| **Bubble** | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| **Selection** | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| **Merge** | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| **Quick** | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
| **Heap** | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |

### Why it still matters
- **Hybrid in practice.** Timsort, Python's built-in sort, switches to insertion sort for slices under 64 elements — small runs are faster to insert-sort than to recurse.
- **Best case is O(n).** Nearly-sorted data (common in real logs and timestamps) sorts almost instantly.
- **Online.** It sorts as data arrives — you don't need the whole array present.
- **Binary insertion sort** — binary search for the position, then shift. O(n²) but ~n log n comparisons. Used in Java's `Arrays.sort` for small arrays.

> **Interview framing:** *"Insertion sort builds a sorted prefix one element at a time, shifting larger elements right until the key drops into place. Its worst case is O(n²) so it's not for large arrays, but three things make it matter: it's stable, it's O(1) space, and its best case is O(n) — which is why real hybrid sorts like Timsort fall back to it for small or nearly-sorted runs. It's also the natural algorithm for a linked list, since it needs no random access."*

---

## 9. String Questions

### 9.1 Valid Palindrome
```python
def is_palindrome(s: str) -> bool:
    clean = [c.lower() for c in s if c.isalnum()]
    return clean == clean[::-1]
```
**Time** O(n) · **Space** O(n)

Two-pointer, O(1) space:
```python
def is_palindrome_2ptr(s: str) -> bool:
    s = [c.lower() for c in s if c.isalnum()]
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l, r = l + 1, r - 1
    return True
```

> **Ask:** are they asking for a *substring* or the *whole* string? Different problems.

### 9.2 Valid Anagram
```python
from collections import Counter

def is_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)
```

Manual frequency map:
```python
def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    for c in t:
        if counts.get(c, 0) == 0:
            return False
        counts[c] -= 1
    return True
```
**Time** O(n) · **Space** O(1) — bounded by alphabet size.

### 9.3 Longest Substring Without Repeating Characters
```python
def length_of_longest_substring(s: str) -> int:
    seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1          # jump past the duplicate
        seen[ch] = right
        best = max(best, right - left + 1)
    return best
```

> **The insight:** **sliding window**. When a character repeats inside the window, move `left` just past its previous occurrence — no need to step one at a time. `seen[ch] >= left` is essential; without it you'd move `left` backwards.

### 9.4 Valid Parentheses
```python
def is_valid(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
```
> Stack, not a counter — you need **nesting order**, not just a count. `"([)]"` has balanced counts but wrong nesting.

### 9.5 Reverse Words in a String
```python
def reverse_words(s: str) -> str:
    return " ".join(s.split()[::-1])
```
**Time** O(n) · **Space** O(n)

Manual (if `split()` is disallowed):
```python
def reverse_words_manual(s: str) -> str:
    words, cur = [], []
    for ch in s:
        if ch != " ":
            cur.append(ch)
        elif cur:
            words.append("".join(cur))
            cur = []
    if cur:
        words.append("".join(cur))
    return " ".join(reversed(words))
```

### 9.6 Longest Common Prefix
```python
def longest_common_prefix(strs: list[str]) -> str:
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]      # shrink until it matches
            if not prefix:
                return ""
    return prefix
```

Better — vertical scan:
```python
def lcp_vertical(strs: list[str]) -> str:
    if not strs:
        return ""
    for i in range(len(strs[0])):
        for s in strs[1:]:
            if i >= len(s) or s[i] != strs[0][i]:
                return strs[0][:i]
    return strs[0]
```

### 9.7 String Compression (Run-Length)
```python
def compress(s: str) -> str:
    if not s:
        return ""
    out, count, prev = [], 1, s[0]
    for ch in s[1:]:
        if ch == prev:
            count += 1
        else:
            out.append(f"{prev}{count}")
            prev, count = ch, 1
    out.append(f"{prev}{count}")
    return "".join(out)
```
`"aaabbc"` → `"a3b2c1"`. **The twist they love:** return the original if compression makes it longer.

### 9.8 String to Integer (atoi)
```python
def my_atoi(s: str) -> int:
    s = s.strip()
    if not s:
        return 0
    sign = 1
    i = 0
    if s[0] in "+-":
        sign = -1 if s[0] == "-" else 1
        i = 1
    result = 0
    while i < len(s) and s[i].isdigit():
        result = result * 10 + int(s[i])
        i += 1
    return sign * result
```
Add the real constraint: clamp to `[-2³¹, 2³¹−1]` during accumulation so you never overflow mid-parse.

### 9.9 Group Anagrams
```python
from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for w in words:
        key = "".join(sorted(w))
        groups[key].append(w)
    return list(groups.values())
```
**Time** O(n · k log k) · **Space** O(n · k)

**The insight:** sorting each word gives a canonical form — all anagrams of the same word share the same sorted key, so it's a hash-map grouping problem.

### 9.10 Pattern Matching (Rabin–Karp / wildcard)
```python
def is_match(s: str, p: str) -> bool:
    # * matches 0+ chars, ? matches exactly 1
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
            elif p[j - 1] == "?" or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]
```
**Time** O(mn) · **Space** O(mn)

> **The insight:** 2D DP — `dp[i][j]` = does `s[:i]` match `p[:j]`. `*` branches two ways: **zero** of it (same column, previous row) or **one more** of it (same row, previous column). That single `or` handles the whole greedy ambiguity of `*`.

### 9.11 Smallest Window Covering All Characters
```python
from collections import Counter

def min_window(s: str, t: str) -> str:
    if not s or not t or len(t) > len(s):
        return ""
    need = Counter(t)
    missing = len(t)
    left = 0
    best_len, best_start = float("inf"), 0
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_len, best_start = right - left + 1, left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if best_len == float("inf") else s[best_start:best_start + best_len]
```

### 9.12 Python String Cheat Sheet

| Operation | Method | Complexity |
|---|---|---|
| Reverse | `s[::-1]` | O(n) |
| Check palindrome | `s == s[::-1]` | O(n) |
| Anagram | `sorted(a) == sorted(b)` | O(n log n) |
| Chars → list | `list(s)` | O(n) |
| Word list | `s.split()` | O(n) |
| Join | `"".join(list)` | O(n) |
| Char frequency | `Counter(s)` | O(n) |
| Find | `s.find(sub)` | O(n) |
| Replace | `s.replace(a, b)` | O(n) |
| Starts/ends | `s.startswith(p)` | O(m) |
| Lower/strip | `s.lower()`, `s.strip()` | O(n) |
| Immutable | `s + "x"`, `s[i] =` → both fail | — |

**Slicing gotcha:** `s[i] = "x"` raises `TypeError` — Python strings are immutable. Use a list, or `"".join(chars)`.

**In-place mutation:** `+=` is amortised O(n) because Python may resize the string, while `s = s + "x"` in a loop is O(n²).

> **Interview framing:** *"Most string problems reduce to a hash map, a stack, or a sliding window. Anagrams and grouping are hash-map problems on a canonical key. Balanced things like valid parentheses need a stack because order matters, not just counts. Substring-without-repeats and minimum-window are sliding window — when you hit a violation, move the left pointer to the last valid position rather than stepping one at a time. The one that looks greedy but isn't is pattern matching with `*`, which needs 2D DP because `*` has two possible meanings and you have to try both."*

---

## 10. CN (Computer Networks) — Quick Revision

> Full notes: `iou/computer_networks.md`. This is the condensed revision pass.

### 10.1 OSI Model (7 layers)

| # | Layer | PDU | Devices | Protocols |
|---|---|---|---|---|
| 7 | **Application** | Data | — | HTTP, DNS, SMTP, FTP |
| 6 | **Presentation** | Data | — | SSL/TLS, JPEG, ASCII |
| 5 | **Session** | Data | — | NetBIOS, RPC, SQL |
| 4 | **Transport** | Segment | — | TCP, UDP |
| 3 | **Network** | Packet | Router, L3 switch | IP, ICMP, ARP |
| 2 | **Data Link** | Frame | Switch, NIC, AP | Ethernet, Wi-Fi, PPP |
| 1 | **Physical** | Bits | Hub, repeater, cable | — |

**Mnemonic (top down):** *All People Seem To Need Data Processing.*
**Bottom up:** *Please Do Not Throw Sausage Pizza Away.*

**Data path:** `Data → Data → Data → Segment → Packet → Frame → Bits`

**Where each concern lives**
- **Application** — what the data means
- **Transport** — process-to-process delivery, ports, reliability (TCP/UDP)
- **Network** — host-to-host across networks, logical addressing (IP), routing
- **Data Link** — same-LAN delivery, MAC addresses, error detection (CRC)
- **Physical** — actual signals on wire/wireless

### 10.2 TCP/IP Model (4 layers — the practical one)

```
Application  (HTTP, DNS, SMTP)
Transport    (TCP, UDP)
Internet     (IP, ICMP, ARP)
Link         (Ethernet, Wi-Fi)
```

Maps: OSI 5+6+7 → TCP/IP Application · OSI 4 → Transport · OSI 3 → Internet · OSI 2+1 → Link.

### 10.3 TCP vs UDP

| | **TCP** | **UDP** |
|---|---|---|
| Connection | Handshake, stateful | Connectionless |
| Reliability | ACKs, retransmits | No guarantee |
| Order | Guaranteed | As-is |
| Speed | Slower | Faster |
| Flow/congestion control | Yes | No |
| Use | Web, email, file transfer | Video, voice, DNS, gaming |

**The 3-way handshake:**
```
Client → SYN              (seq=x, "I want to connect")
Server → SYN + ACK        (seq=y, ack=x+1, "Agreed, I acknowledge you")
Client → ACK              (ack=y+1, "Connection established")
```
**Why 3, not 2?** Both sides must know the other's sequence number and that their own SYN was received. Two messages prove neither.

**Four-way teardown:** FIN → ACK → FIN → ACK. Both sides close independently, so both need to signal and acknowledge.

**Sliding window** — TCP sends a window's worth of bytes without waiting for each ACK. ACK = next expected byte (**cumulative ACK**), so one ACK can confirm many. Flow control via the **receive window** (`rwnd`).

**Congestion control**
- **Slow start** — double the window each RTT until a loss
- **Congestion avoidance** — additive increase (+1 MSS/RTT) once past the threshold
- **Fast retransmit** — 3 duplicate ACKs → retransmit immediately
- **Fast recovery** — halve the window instead of dropping to 1
- **Reno vs Tahoe vs CUBIC vs BBR** — modern stacks use CUBIC (loss-based) and BBR (models bandwidth + RTT)

### 10.4 Three-Way Handshake, Four-Way Teardown, TIME_WAIT

**TIME_WAIT** — after the active closer sends the final ACK, it stays in TIME_WAIT for `2×MSL` (typically 60s). Two reasons: it guarantees the final ACK arrives even if it was lost, and it prevents delayed packets from a dead connection being accepted by a new one with the same 4-tuple. `2×MSL` covers the maximum packet lifetime.

### 10.5 HTTP & HTTPS

| | **HTTP/1.1** | **HTTP/2** | **HTTP/3** |
|---|---|---|---|
| Transport | TCP | TCP | **QUIC over UDP** |
| Multiplexing | No — head-of-line blocking | ✅ Streams | ✅ |
| Header compression | No | HPACK | QPACK |
| Encryption | Optional | Common | **Mandatory** |
| HOL blocking | At transport | Removed (app layer) | Removed (both) |

**Status codes**
- **2xx** — 200 OK, 201 Created, 204 No Content
- **3xx** — 301 permanent, 302 temporary, 304 not modified
- **4xx** — 400 bad request, 401 unauthenticated, 403 forbidden, 404 not found, 429 rate limited
- **5xx** — 500 server error, 502 bad gateway, 503 unavailable, 504 gateway timeout

**401 vs 403:** 401 = *who are you?* (needs authentication). 403 = *I know who you are, you still can't.* Correct detail — interviewers notice.

**Idempotency:** GET, HEAD, PUT, DELETE are idempotent. POST is not. PUT is idempotent because it fully replaces the resource, so repeating it converges to the same state.

**HTTPS** = HTTP over TLS. TLS handshake (1.3: 1-RTT) establishes a shared key via asymmetric crypto, then everything is symmetric. **Prevents eavesdropping, not tampering** — it doesn't make the *server* honest.

### 10.6 DNS

**Records**

| Type | Maps |
|---|---|
| **A** | Domain → IPv4 |
| **AAAA** | Domain → IPv6 |
| **CNAME** | Alias → another domain |
| **MX** | Domain → mail server |
| **TXT** | Arbitrary text (SPF, domain verification) |
| **NS** | Delegated nameserver |
| **SOA** | Start of authority — zone metadata |
| **PTR** | IP → domain (reverse lookup) |

**Resolution flow:** client → **resolver** → **root server** → **TLD server** (`.com`) → **authoritative nameserver** → answer.
DNS runs over **UDP 53** (TCP for large responses and zone transfers).

**Caching** at resolver, browser, and OS — which is why DNS changes take time to propagate. **TTL** controls how long.

**DNS vs HTTPS record** — protects domain ownership; **DNSSEC** signs DNS responses for authenticity.

### 10.7 Load Balancing

| Algorithm | Strategy |
|---|---|
| **Round Robin** | Cycle through servers |
| **Weighted RR** | RR with per-server weights |
| **Least Connections** | Send to the server with fewest active connections |
| **IP Hash** | `hash(clientIP) % N` — sticky, but breaks on scaling |
| **Least Response Time** | Lowest latency (AWS ALB) |
| **Random** | Good with many servers |

**Layer 4 vs Layer 7**
- **L4** — TCP/UDP level. Fast, protocol-agnostic, no inspection. (AWS NLB)
- **L7** — HTTP aware. Can route by path, header, cookie; terminate TLS; compress. (AWS ALB)

**Algorithms:** **Round Robin** · **Least Connections** · **Weighted** · **IP Hash**

**Sticky sessions** need a trade-off: `ip_hash` keeps users on one server but servers become unevenly loaded and remapping is painful on scale-out. Better: **stateless apps + a token/session store** (Redis) so any server can serve any request.

### 10.8 Caching

| Layer | Example |
|---|---|
| **Browser** | Cache-Control, ETag |
| **CDN** | Cloudflare — caches static assets at the edge |
| **Reverse proxy** | Nginx, Varnish |
| **Application** | Redis / Memcached |
| **Database** | Redis in front of Postgres, query cache |

**Eviction:** **LRU** (least recently used) · **LFU** (least frequently used) · **TTL**

**Cache invalidation strategies**
1. **TTL** — set an expiry. Simple, serves stale data. ✅ Most common
2. **Write-through** — write to cache and DB together. Consistent, slow writes
3. **Write-behind / write-back** — write to cache, flush async. Fast, risk of data loss
4. **Cache-aside** (lazy loading) — read cache; on miss, read DB, populate cache, return. Most common in practice
5. **Event-driven invalidation** — publish an event on write, consumers drop cache keys

**Cache stampede** — thousands of requests miss simultaneously and all hit the DB. Fix: request coalescing (one thread loads, others wait) or a short lock / stale-while-revalidate.

**CDN** — edge servers storing static content close to users. Cuts latency and offloads origin.

### 10.9 Network Devices

| Device | Layer | Job |
|---|---|---|
| **Hub** | 1 | Repeats to all ports — collisions |
| **Switch** | 2 | MAC table, forwards to the right port |
| **Router** | 3 | IP routing between networks |
| **AP** | 2 | Wireless bridge |
| **Firewall** | 3–7 | ACLs, stateful inspection |
| **Load balancer** | 4/7 | Distributes traffic |
| **Proxy** | 7 | Caching, filtering, anonymity |

**Switch vs router:** a switch forwards frames using MAC addresses within one network; a router forwards packets using IP addresses between networks.

### 10.10 Quick Fire

| Question | Answer |
|---|---|
| **ARP** | Maps IP → MAC on the local network. Broadcast on L2. |
| **Ping / ICMP** | Echo request/reply. Tests reachability, RTT, packet loss. No ports — L3. |
| **NAT** | Translates private IPs to public. Conserves IPv4 and adds a layer of isolation. |
| **Subnetting / CIDR** | `/24` = 256 addresses (254 usable). Subnet mask separates network from host bits. |
| **IPv4 vs IPv6** | 32-bit (~4.3B) vs 128-bit. IPv6 solves exhaustion, removes NAT need. |
| **DHCP** | Auto-assigns IP, gateway, DNS via DORA: Discover, Offer, Request, Acknowledge. |
| **VPN** | Encrypted tunnel over a public network. |
| **Traceroute** | Uses TTL expiry to find the path and per-hop latency. |
| **CORS** | Browser policy: server sends `Access-Control-Allow-Origin`. Not a server-side protection. |
| **WebSockets** | Persistent bidirectional connection after an HTTP upgrade. Real-time without polling. |
| **SMTP** | Sending mail (push). **POP3/IMAP** — retrieving mail (pull). |

> **Interview framing:** *"I think of networking in layers. Each layer adds services the layer above takes for granted — the physical layer moves bits, the link layer moves frames within a network, the network layer moves packets between networks, and transport adds process-to-process reliability. TCP gives you reliability through a three-way handshake and a sliding window with congestion control, which is why it's slower than UDP. DNS is UDP 53 and is heavily cached, which is why propagation takes time. And HTTP/2 solved head-of-line blocking with multiplexing — HTTP/3 goes further and moves to QUIC over UDP so loss in one stream doesn't stall the connection."*

---

## 11. Binary Search

### The only version you need to memorise

```python
def binary_search(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

**Time** O(log n) · **Space** O(1) · **Precondition: the array must be sorted.**

**The template that solves 90% of binary search problems:**
```python
lo, hi = 0, len(arr)          # inclusive
while lo <= hi:
    mid = (lo + hi) // 2
    if condition(arr[mid]):
        hi = mid - 1          # try LEFT
    else:
        lo = mid + 1          # try RIGHT
return lo                      # first index where condition is True
```
Flip the comparison to find the last. That one loop covers lower bound, upper bound, first occurrence, last occurrence, peak, minimum rotation, and capacity.

### 11.1 First and Last Occurrence
```python
def first_occurrence(arr, target):
    lo, hi, result = 0, len(arr) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            result = mid
            hi = mid - 1          # keep searching LEFT
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result


def last_occurrence(arr, target):
    lo, hi, result = 0, len(arr) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            result = mid
            lo = mid + 1           # keep searching RIGHT
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result
```

### 11.2 Search in Rotated Sorted Array
```python
def search_rotated(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[lo] <= arr[mid]:              # LEFT half is sorted
            if arr[lo] <= target < arr[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                 # RIGHT half is sorted
            if arr[mid] < target <= arr[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```
**Time** O(log n) · **Space** O(1)

> **The insight:** in a rotated sorted array, **at least one half is always properly sorted**. Check which half, then decide which side can contain the target. This is the standard "one half is sorted" template — the same shape works for rotated arrays with duplicates (just add the `arr[lo] == arr[hi]` guard).

### 11.3 Search in Rotated Array with Duplicates
```python
def search_rotated_dupes(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[lo] == arr[mid] == arr[hi]:   # can't tell — shrink both ends
            lo, hi = lo + 1, hi - 1
        elif arr[lo] <= arr[mid]:
            if arr[lo] <= target < arr[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if arr[mid] < target <= arr[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```
**Worst case degrades to O(n)** with duplicates — worth saying out loud.

### 11.4 Find Minimum in Rotated Array
```python
def find_min(arr):
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] > arr[hi]:      # minimum is strictly to the right
            lo = mid + 1
        else:                        # mid could be the minimum
            hi = mid
    return arr[lo]
```

### 11.5 Find Peak Element
```python
def find_peak(arr):
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < arr[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo
```
> **The insight:** if the array ascends toward `mid`, the peak must be to the right; otherwise it's at `mid` or to the left. **O(log n) in an O(n) problem** — a good "why binary search" follow-up.

### 11.6 Square Root (Binary Search)
```python
def my_sqrt(x: int) -> int:
    if x < 2:
        return x
    lo, hi = 1, x // 2
    while lo <= hi:
        mid = (lo + hi) // 2
        square = mid * mid
        if square == x:
            return mid
        if square < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi          # floor of the square root
```

### 11.7 Book Allocation / Ship Capacity
```python
def can_ship(weights, days, capacity):
    days_needed, current = 1, 0
    for w in weights:
        if current + w > capacity:
            days_needed += 1
            current = 0
        current += w
    return days_needed <= days


def ship_within_days(weights, days):
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_ship(weights, days, mid):
            hi = mid          # try a SMALLER capacity
        else:
            lo = mid + 1      # need a BIGGER capacity
    return lo
```
**Time** O(n log(sum)) · **Space** O(1)

> **The insight:** "minimum capacity" is a **minimax** problem. Binary search on the *answer*, not on the data. The feasibility check is a greedy linear pass. This whole family — min capacity, min speed, min days, min pages — is the same template.

### 11.8 Koko Eating Bananas
```python
def koko_eating_bananas(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        speed = (lo + hi) // 2
        hours = sum((p + speed - 1) // speed for p in piles)   # ceiling division
        if hours <= h:
            hi = speed
        else:
            lo = speed + 1
    return lo
```

### 11.9 Aggressive Cows
```python
def can_place(cows, stalls, dist):
    placed, last = 1, stalls[0]
    for s in stalls[1:]:
        if s - last >= dist:
            placed += 1
            last = s
            if placed >= cows:
                return True
    return placed >= cows


def aggressive_cows(stalls, cows):
    stalls = sorted(stalls)
    lo, hi = 0, stalls[-1] - stalls[0]
    while lo < hi:
        mid = (lo + hi + 1) // 2      # upper mid — avoid infinite loop
        if can_place(cows, stalls, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
```
**Time** O(n log(range)) · **Space** O(1)

### 11.10 Binary Search on Answer — The Pattern

Recognise it when you see:
- "**Minimum** capacity / speed / days to..."
- "**Maximum** ... such that ..."
- "**Smallest** number of ..."
- "**Largest** value that ..."
- Monotonic condition

**Template:**
```python
lo, hi = min_possible, max_possible
while lo < hi:
    mid = (lo + hi) // 2
    if condition_holds(mid):
        hi = mid          # mid is feasible — look for smaller
    else:
        lo = mid + 1      # need more
return lo
```

**Infinite loop guard:** when you need the *upper* midpoint, use `(lo + hi + 1) // 2` and move `lo = mid` on success. Otherwise `lo` and `hi` can converge to the same value and loop forever.

### 11.11 The Off-By-One Guide

| Goal | Loop condition | Mid | Success move |
|---|---|---|---|
| Find exact match | `lo <= hi` | `(lo+hi)//2` | return |
| First True / lower bound | `lo < hi` | `(lo+hi)//2` | `hi = mid` |
| Last True / upper bound | `lo < hi` | `(lo+hi+1)//2` | `lo = mid` |
| Max True (predicate true→move left) | `lo <= hi` | `(lo+hi)//2` | `hi = mid-1` |
| Min True (predicate true→move right) | `lo <= hi` | `(lo+hi)//2` | `lo = mid+1` |

> **The rules:**
> 1. Use `lo < hi` when you're looking for a **boundary**, `lo <= hi` when you might return a **mid value**.
> 2. **Upper midpoint `(lo+hi+1)//2`** when success sets `lo = mid`. Otherwise infinite loop.
> 3. **Answer not found** → return `lo`, which equals `n` when nothing qualifies. Guard before using it as an index.
> 4. **Infinite loop** → always make progress. `hi = mid` with `lo = mid` under `lo < hi` won't.

### 11.12 Common Applications

| Problem | Technique |
|---|---|
| Rotated sorted search | One half is sorted |
| Min in rotated array | Compare mid to hi |
| Peak element | Ascend right, descend left |
| Book allocation / capacity | Binary search on answer |
| Koko / aggressive cows | Binary search on answer |
| Median of two sorted arrays | Partition by binary search |
| Answer in a matrix | Binary search per row, then stair-step |
| SQL index / InnoDB | B+ tree — O(log n) on disk |

> **Interview framing:** *"Binary search is one loop, but the version you memorise only handles exact matches. The version that actually generalises is binary search on the answer: I define a monotonic condition, then search for the boundary where it flips. That single pattern covers minimum capacity, minimum days, aggressive cows, book allocation, and Koko. Two details I always get wrong: use the upper midpoint when success moves `lo`, or you loop forever; and when nothing satisfies the condition, `lo` lands on `n`, so guard it before indexing. And it's not limited to sorted arrays — minimum in a rotated array and peak-finding both work because they have a predictable structure even though they aren't sorted."*

---

## 12. One-Page Revision Card

```
┌─ 1. LONGEST PALINDROMIC STRING ─────────────────────────────┐
│ expand around centre: O(n²) time, O(1) space  ← write this │
│ DP dp[i][j]: O(n²)/O(n²)  •  Manacher: O(n) via # interleave│
│ Every palindrome has a centre → sweep chars AND gaps        │
└─────────────────────────────────────────────────────────────┘
┌─ 2. SECOND HIGHEST SALARY ──────────────────────────────────┐
│ MySQL: WHERE salary < (SELECT MAX(salary))                  │
│ PG:   DISTINCT ... ORDER BY DESC LIMIT 1 OFFSET 1           │
│ ⚠ SECOND HIGHEST = SECOND *DISTINCT* — say the word out loud│
└─────────────────────────────────────────────────────────────┘
┌─ 3. NEXT GREATER ELEMENT ───────────────────────────────────┐
│ stack of INDICES, monotonically DECREASING by value         │
│ while stack and arr[stack[-1]] < arr[i]: result[pop] = i    │
│ O(n) — each index pushed once, popped at most once          │
└─────────────────────────────────────────────────────────────┘
┌─ 4. ML CONCEPTS ────────────────────────────────────────────┐
│ Overfit = train/test GAP. Fix: data, L1/L2, dropout, early  │
│ stop. Precision = "of what I flagged". Recall = "of what    │
│ was there". 90/10 imbalance kills accuracy. LOAO for groups.│
│ Leakage = fit transforms on TRAIN ONLY.  F1 = harmonic mean │
└─────────────────────────────────────────────────────────────┘
┌─ 5. HSBC HR ────────────────────────────────────────────────┐
│ "Tell me about yourself" = present → projects → hook, 60s   │
│ Weakness = REAL + minor + fix in progress. Never perfectionist│
│ Failure = the AUDIT story (integrity + scientific rigor)    │
│ ALWAYS ask 2–3 questions back. Values: ownership, integrity │
└─────────────────────────────────────────────────────────────┘
┌─ 6. PYTHON vs JAVA vs C++ ──────────────────────────────────┐
│ C++ → constraint is the MACHINE (perf, manual memory)       │
│ Java → constraint is the TEAM (static types, GC, threads)   │
│ Py   → constraint is ITERATION SPEED (ML ecosystem)          │
│ GIL blocks threads, not async I/O. TS = Java typing + web RT │
└─────────────────────────────────────────────────────────────┘
┌─ 7. LINKED LIST ────────────────────────────────────────────┐
│ Reverse = swap adjacent pairs (prev/curr/nxt, save nxt FIRST)│
│ Cycle  = two pointers, gap closes by 1 → must meet          │
│ Dummy head kills the "is it the head?" special case         │
│ 3 pillars: dummy node · two pointers · O(1) space          │
└─────────────────────────────────────────────────────────────┘
┌─ 8. INSERTION SORT ─────────────────────────────────────────┐
│ key = a[i]; shift larger right; drop key in slot            │
│ O(n²) avg/worst, O(n) best, O(1) space, STABLE (strict >)   │
│ Why it matters: hybrid sorts use it for runs < 64            │
└─────────────────────────────────────────────────────────────┘
┌─ 9. STRINGS ────────────────────────────────────────────────┐
│ hash map → anagram, grouping   • stack → valid parens       │
│ sliding window → no-repeat, min window  • 2D DP → * pattern │
│ ⚠ "is palindrome" — SUBSTRING or WHOLE string? ASK         │
│ Strings immutable → s[i]="x" raises TypeError               │
└─────────────────────────────────────────────────────────────┘
┌─ 10. CN QUICK ──────────────────────────────────────────────┐
│ OSI: All People Seem To Need Data Processing                 │
│ TCP=reliable+handshake+window  UDP=fast+connectionless      │
│ 401=who are you  403=I know, you can't  ← interviewers notice│
│ DNS UDP:53 cached → propagation slow. L4=fast L7=aware      │
└─────────────────────────────────────────────────────────────┘
┌─ 11. BINARY SEARCH ──────────────────────────────────────────┐
│ ⭐ BINARY SEARCH ON THE ANSWER — the generalisable version  │
│ lo<hi for boundary · lo<=hi for mid value                   │
│ Upper mid (lo+hi+1)//2 when success sets lo=mid             │
│ not-sorted OK: rotated arrays, peak finding, min-in-rotated  │
└─────────────────────────────────────────────────────────────┘

RULE: say the INSIGHT, not the code. Every answer ends with a
      "why" — that's what separates memorised from understood.
```

> **Good luck.** The pattern across every one of these: identify the *structure* (map, stack, window, pointer, DP table), name the *insight* in one sentence, then write the code. If you can name the insight, you can re-derive the code. If you can only recite the code, one wrong question ends it.
