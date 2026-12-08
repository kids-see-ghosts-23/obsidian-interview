# Oracle Associate Consultant - Complete Revision Bank

> Companion to `oracle interview questions.md` (the real questions with sources).
> This file is a one-stop revision sheet: every topic the JD and the reported interviews touch, with short interview-ready answers, code, and SQL.
> JD focus areas: problem solving, learning fast, AI/ML fundamentals, GenAI + prompt engineering, OOP/DSA, Python + Java, RDBMS + SQL (Oracle/PL/SQL is a plus), REST APIs, communication, consulting on Oracle Cloud.
> No fluff - read top to bottom, then re-read the marked ## Rapid-fire sections.

---

## 0. One-day plan

| Time | Do |
|---|---|
| Hour 1 | Section 1 (role + Oracle products) and Section 12 (HR answers). Say "Why Oracle" out loud 3 times. |
| Hours 2-3 | AI/ML (Section 3) and GenAI/RAG (Section 4). Be able to draw the RAG pipeline from memory. |
| Hours 4-5 | SQL + PL/SQL (Section 8). Type out the 12 queries and 4 PL/SQL programs by hand. |
| Hour 6 | Python (5) and Java/OOP (6). Focus on the Rapid-fire lists. |
| Hours 7-8 | DSA coding (7). Code: reverse string, mergesort, binary search, linked-list reverse, LCS, LRU cache. |
| Hour 9 | REST APIs (9), OS/CN/SDLC (10), testing/UAT/go-live (11). |
| Hour 10 | Mock interview: answer 20 random Rapid-fire questions without notes. Sleep. |

Rules for the interview: think out loud, ask clarifying questions before coding, state complexity, be honest when you do not know ("I have not used that, but here is how I would approach it"), and always have 2 questions ready for the interviewer.

---

## 1. The role and Oracle knowledge

### What an Associate Consultant does
- Works in project teams delivering Oracle products to customers: requirement gathering, technical design, configuration, development, testing support (UAT), go-live.
- Customer-facing: you explain technical ideas to clients, not just code.
- Entry level: you get detailed instructions, you solve problems with guidance, limited autonomy.
- You rotate across industries (banking, telecom, retail, healthcare) and product domains.

One-line answer if asked "what do you think this role is": "It is a bridge between the product team and the client - understanding the customer's requirement, designing and configuring the Oracle solution, supporting UAT and go-live, and feeding product improvements back to engineering."

### Oracle product map (remember 5 lines)
| Product | What it is |
|---|---|
| Oracle Database | The flagship RDBMS. Latest generation is Oracle Database 23ai, which has AI Vector Search, Select AI and JSON-relational duality. |
| OCI (Oracle Cloud Infrastructure) | Cloud for compute, storage, networking, databases, and AI services. |
| Oracle Fusion Cloud Applications | SaaS suites: ERP (Financials), HCM, SCM, CX. |
| OCI Generative AI | Managed LLM service (models from Meta Llama, Cohere, Mistral, xAI Grok) with embeddings and RAG agents. |
| Others worth naming | APEX (low-code), NetSuite, MySQL HeatWave, Java (Oracle owns Java), and OFSS FLEXCUBE for banking. |

### "Why Oracle" - build from these facts
- Full stack: database + cloud + applications + AI together ("data, infrastructure, applications" as the JD says).
- Consulting at Oracle means you see many industries and many customers, with a huge product ecosystem behind you.
- Oracle invests in AI across products: OCI GenAI, AI Vector Search in the database, Select AI (natural language to SQL), Fusion AI agents.
- India: Oracle has large campuses in Hyderabad, Bengaluru, Mumbai, Pune, Chennai; OFSS in Mumbai/Pune/Bengaluru.

Your personal "Why Oracle" should add one line from your own project: e.g. "I built a RAG-based X, and Oracle's database-level vector search is exactly the kind of stack I want to learn."

---

## 2. Behavioural / project questions

### Tell me about yourself (45 seconds)
"Hi, I am <name>, final-year <degree> at <college>. I am strongest in <Python/Java> and SQL, and I recently built <project> - <one line on what it does> using <tech> - where I handled <your part> and measured <metric>. I am looking for a consulting role where I can work directly with customers and keep learning new products quickly. That is why Oracle's Associate Consultant role fits me."

### Project deep-dive - prepare these 8 things per project
1. Problem and who it helps (1 line).
2. Architecture (be ready to draw boxes: frontend, API, model/db, data source).
3. Your exact contribution vs the team's.
4. Dataset: size, source, cleaning steps.
5. Model or design choices and why (baseline vs final).
6. Metrics and results (before/after numbers).
7. One hard bug and how you debugged it.
8. What you would improve next.

### STAR framework for behaviourals
Situation (1 line) -> Task (1 line) -> Action (2-3 lines, "I did...") -> Result (1 line with a number or outcome).

Prepare 4 STAR stories: a deadline, a conflict/teammate issue, a failure you fixed, a time you learned something fast.

### Common behaviourals and a hint for each
| Question | Angle |
|---|---|
| Strengths/weaknesses | Strength tied to the role (fast learner, debugging). Weakness: something real + what you do about it (e.g. "I over-engineer first drafts, so now I timebox a rough version first"). |
| Why consulting not pure development | You like talking to users, translating requirements, seeing deployments end to end. |
| Willing to relocate? | Yes - say it plainly. Oracle work can be anywhere in India. |
| 5 years from now | "A strong Oracle consultant who can lead a module end to end, ideally having delivered for 2-3 industries." |
| How long will you stay? | Signal commitment without a fake number: "I am looking at a long-term career here; I want to grow with the products I deliver." |
| Toughest problem in life | Use a real one, focus on your response and the lesson. |
| Why should we hire you? | Skills match + adaptability + communication, each with 1 line of evidence. |

### Questions you should ask them
- What does the first 6 months look like for an Associate Consultant - training, shadowing, first project?
- Which Oracle product areas are hiring most right now?
- How is performance evaluated in the first year?
- What location would I be based in?

---

## 3. AI/ML fundamentals

### 3.1 Learning types
- Supervised: labelled data. Regression (predict a number: price, temperature) vs classification (predict a class: spam/not spam).
- Unsupervised: no labels. Clustering (k-means), dimensionality reduction (PCA), association.
- Semi-supervised: few labels + many unlabelled.
- Reinforcement learning: an agent learns by reward from interacting with an environment.

### 3.2 Data preparation (they ask "walk me through")
1. Collect and load.
2. Clean: duplicates, wrong types, outliers, text normalization.
3. Handle missing values: drop rows/columns if few, mean/median/mode imputation, forward-fill for time series, or a model-based imputation; add a "was_missing" flag if the missingness itself matters.
4. Encode categoricals: one-hot for low cardinality, ordinal for ordered, target encoding for high cardinality.
5. Scale numerics: standardization (mean 0, std 1) for SVM/kNN/PCA/neural nets; min-max when bounded; trees do not need it.
6. Feature engineering: dates -> day/month, ratios, aggregates, text -> TF-IDF or embeddings.
7. Split train / validation / test (e.g. 70/15/15 or 80/10/10), stratified for imbalanced classes, or k-fold CV.
8. Prevent data leakage: fit scalers/encoders on train only, never let test data influence training.

### 3.3 Training and evaluation
- Loss function measures error; the optimizer (e.g. gradient descent) updates weights; learning rate controls step size; epochs and batch size control the loop.
- Classification metrics:
  - Accuracy: overall correct - misleading on imbalance.
  - Precision: of predicted positives, how many are right (TP/(TP+FP)).
  - Recall: of actual positives, how many we found (TP/(TP+FN)).
  - F1: harmonic mean of precision and recall.
  - ROC-AUC: ranking quality across thresholds, good for imbalance.
  - Confusion matrix: TP, FP, FN, TN.
- Regression metrics: MAE, RMSE, R-squared.
- Clustering: silhouette score, inertia.
- Cross-validation: k-fold, rotate the validation fold k times, average.

### 3.4 Overfitting / underfitting and bias-variance
- Overfitting: great on train, poor on test. High variance.
- Underfitting: poor on both. High bias.
- Fix overfitting: more data, regularization (L1 lasso sparsifies, L2 ridge shrinks), simplify the model, dropout, early stopping, pruning, augmentation, cross-validation for honest estimates.
- Fix underfitting: bigger model, better features, less regularization, train longer.
- Bias-variance trade-off: as model complexity grows, bias falls and variance rises; the sweet spot minimizes total error.

### 3.5 Common algorithms (1 line each)
| Algorithm | Idea | Use |
|---|---|---|
| Linear regression | Fit a line minimizing squared error | Numeric prediction |
| Logistic regression | Sigmoid of a linear score, predicts probability | Binary classification |
| Decision tree | Split on the best feature threshold (entropy/Gini) | Interpretable classification/regression |
| Random forest | Many trees on random subsets, vote/average | Robust general purpose |
| Gradient boosting (XGBoost/LightGBM) | Sequentially fix previous trees' errors | Often wins on tabular data |
| SVM | Maximum-margin separator, kernels for non-linearity | Small/medium datasets |
| kNN | Look at k nearest points | Simple baseline |
| Naive Bayes | Probabilistic, assumes feature independence | Text classification |
| k-means | Alternate assign points to centroids and recompute | Clustering |
| PCA | Project onto directions of max variance | Dimensionality reduction |

### 3.6 Deep learning quick notes
- Neural network = layers of weighted sums + non-linear activation (ReLU, sigmoid, softmax). Trained with backpropagation.
- CNN: convolution filters capture spatial patterns (images). RNN/LSTM: sequences, older; transformers replaced them for text.
- Regularization: dropout, batch norm, weight decay, data augmentation.

### 3.7 MLOps / production (they asked Oracle ML candidates this)
- Package model + preprocessing in a pipeline; serve behind an API (FastAPI/Flask) or batch job.
- Monitor: latency, error rate, input drift and prediction drift; retrain on a schedule or when drift thresholds break.
- Version data and models (MLflow, DVC), A/B test before full rollout.
- On OCI: OCI Data Science, Model Deployment, Object Storage, Autonomous Database.

### 3.8 Rapid-fire (AI/ML)
Q: Supervised vs unsupervised? Q: Precision vs recall - when do you optimize each? (fraud: recall; spam filter that must not lose real mail: precision) Q: What is overfitting and 3 fixes? Q: What is data leakage? Q: What is cross-validation? Q: How do you handle class imbalance? (class weights, resampling, threshold tuning, F1/AUC not accuracy) Q: What is feature scaling and which models need it? Q: Train/val/test - why 3 sets? Q: What is regularization L1 vs L2? Q: How do you evaluate a clustering? Q: What is the curse of dimensionality? Q: Batch vs online learning?

---

## 4. Generative AI, prompt engineering, RAG

### 4.1 Core concepts
- LLM: a large transformer trained on huge text corpora to predict the next token; learns grammar, facts and reasoning patterns.
- Token: a sub-word chunk; context window = maximum tokens the model can see at once (prompt + output).
- Transformer: stack of layers; self-attention lets each token weigh every other token ("which words matter for this word?"), multi-head attention, feed-forward layers, positional encoding.
- Embedding: a dense numeric vector representing meaning; similar meaning -> close vectors, compared by cosine similarity.
- Vector database: stores embeddings + metadata and does nearest-neighbor search (Oracle AI Vector Search, Qdrant, Chroma, FAISS, Pinecone).
- Hallucination: fluent but wrong output - the model has no ground truth and no source citation.
- Temperature: randomness (0 = deterministic, 1+ = creative). top-p / top-k: sampling cutoffs.

### 4.2 RAG - draw this pipeline
1. Load documents.
2. Chunk (e.g. 500-1000 tokens with overlap).
3. Embed each chunk.
4. Store chunks + vectors + metadata in a vector DB.
5. User query -> embed the query.
6. Retrieve top-k similar chunks (optionally hybrid with keyword search).
7. Rerank (optional cross-encoder).
8. Build the prompt: system instruction + retrieved context + question.
9. LLM generates an answer grounded in the context.
10. Validate / cite sources / return.

Why RAG: fresher knowledge than the model, private data, cheaper than fine-tuning, and it can cite sources. Limitations: retrieval quality decides answer quality, chunking errors, context window limits, still can hallucinate.

### 4.3 RAG vs fine-tuning vs prompt engineering
| Aspect | Prompt engineering | RAG | Fine-tuning |
|---|---|---|---|
| Changes | The input only | External knowledge at query time | Model weights |
| Cost | Lowest | Medium | Highest (GPU + data) |
| Freshness | Model knowledge only | Real time, update the data source | Frozen at training time |
| Best for | Format, tone, simple tasks | Facts, documents, citations | Style, domain behaviour, structured output |

### 4.4 Prompt engineering - what to say
- Zero-shot: just an instruction. One/few-shot: include examples.
- Chain-of-thought: "think step by step" for reasoning tasks.
- Role + goal + context + constraints + output format: "You are a bank support assistant. Answer only from the context. If the context is insufficient, say 'I don't know'. Return JSON with fields answer, sources."
- Delimiters for input (###, XML tags).
- Ask for structured output, then validate/parse it in code (e.g. `json.loads`, retry with an error message if invalid).
- Iterate: evaluate on a small test set, change one thing at a time.
- Guardrails: input filtering, output validation, PII redaction, max tokens, allow-list of tools.
- Grounding: "answer only from provided context" + citation requirement reduces hallucinations.

### 4.5 Debugging a hallucinating RAG (good story answer)
1. Isolate: is the prompt fine? Are the right chunks retrieved? Query the vector DB directly, bypass the LLM.
2. Fix retrieval: better chunking, embeddings, hybrid search, reranking, more top-k.
3. Fix the prompt: ground it, force "I don't know", show sources.
4. Lower temperature.
5. Add evaluation: faithfulness/groundedness checks, human review.
6. If the model lacks behaviour (format, tone), consider fine-tuning.

### 4.6 Agents and tool use
An agent = LLM + tools (search, SQL, code) + a loop: plan -> call tool -> observe -> repeat until done. Function calling = the model outputs a structured request for a tool, your code executes it and returns the result. Risks: wrong tool choice, loops, prompt injection - mitigate with allow-lists, limits and validation.

### 4.7 Oracle-specific GenAI
- OCI Generative AI: managed LLMs and embeddings, playground, RAG agents, fine-tuning.
- Oracle Database 23ai: AI Vector Search (store embeddings in a table, `VECTOR_DISTANCE`), Select AI (natural language to SQL/chat), JSON duality.
- OCI AI Services: language, vision, speech, document understanding, anomaly detection.
- Oracle APEX + Select AI: build an app that asks questions of data.

### 4.8 Prompt engineering practice questions
1. Rewrite this vague prompt into a good one: "Summarize this". -> "Summarize the following document in 5 bullet points, each under 20 words, for a non-technical manager. Keep any numbers exact. Document: ..."
2. How would you make an LLM answer only from company documents? -> RAG + grounded prompt + citation + "I don't know" fallback + evaluation.
3. Difference between zero-shot and few-shot? Give an example where few-shot wins (classification with a custom label format).
4. Why does temperature 0 not guarantee identical output? -> Hardware/batching non-determinism, but mostly it becomes greedy and near-deterministic.
5. How do you evaluate a GenAI feature? -> Golden test set, exact match where possible, RAG: retrieval recall + answer faithfulness; summarization: ROUGE/BERTScore + human; LLM-as-judge with a rubric; track latency and cost.

### 4.9 Rapid-fire (GenAI)
Q: What is a transformer? Q: What is attention? Q: What is an embedding? Q: Cosine similarity? Q: What is a vector database? Q: RAG components? Q: RAG vs fine-tuning? Q: What is temperature vs top-p? Q: Zero vs few-shot? Q: Chain-of-thought? Q: How to reduce hallucinations? Q: What is prompt injection? Q: How do you chunk documents? Q: What is an LLM agent? Q: How do you evaluate an LLM output? Q: What is LoRA/PEFT? (low-rank adapters that fine-tune few parameters - cheap fine-tuning) Q: What is RLHF vs DPO? (RLHF: reward model + RL; DPO: directly optimize preference pairs without a reward model)

---

## 5. Python

### 5.1 Concepts
- Mutable vs immutable: list/dict/set are mutable; int/str/tuple are immutable. Passing to a function passes the object reference - mutating a list inside a function changes it outside.
- List vs tuple: tuple is immutable, hashable, lighter - use for fixed records or dict keys.
- List vs set: set has O(1) average membership, no duplicates, unordered.
- Dict internals: hash table; keys hashed to buckets; average O(1) get/set; needs hashable keys; resizes on load factor.
- Shallow vs deep copy: `copy.copy` duplicates the outer container only; `copy.deepcopy` recursively copies everything.
- `*args` = tuple of positional extras; `**kwargs` = dict of keyword extras.
- Decorator: a function that wraps another function, e.g. `@timer`, `@lru_cache`.
- Generator: function with `yield`; lazily produces values, saves memory; `next()` pulls one at a time.
- List comprehension: `[x*x for x in nums if x % 2 == 0]`.
- Exceptions: `try / except / else / finally`; `raise`; custom exceptions subclass `Exception`.
- Lambda/map/filter: small anonymous functions; prefer comprehensions for readability.
- GIL: CPython allows only one thread to execute Python bytecode at a time - threads help IO-bound work, processes/multiprocessing help CPU-bound work.
- `is` compares identity, `==` compares value. `None` with `is`.
- Context manager: `with open(...) as f` - guarantees cleanup, implements `__enter__`/`__exit__`.

### 5.2 Data libraries (1 line each)
- NumPy: fast arrays, vectorized math, `np.mean`, broadcasting.
- Pandas: `read_csv`, `df.head()`, `df.isna().sum()`, `fillna`, `drop_duplicates`, `df.groupby("dept")["salary"].mean()`, `pd.merge(a, b, on="id", how="inner")`, `apply`.
- Matplotlib/Seaborn: quick plots.
- scikit-learn: `train_test_split`, `StandardScaler`, `Pipeline`, model `.fit/.predict`, `accuracy_score`, `f1_score`, `cross_val_score`.

### 5.3 Python coding asked / likely
```python
# Count occurrences of every character
def char_count(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts

# Reverse a string (3 ways)
s[::-1]
"".join(reversed(s))
"".join(s[i] for i in range(len(s) - 1, -1, -1))

# Fibonacci - iterative and memoized
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

from functools import lru_cache
@lru_cache(maxsize=None)
def fib_memo(n):
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)

# Swap without temp
a, b = b, a

# Palindrome
def is_pal(s):
    s = "".join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]
```

### 5.4 Rapid-fire (Python)
Q: List vs tuple? Q: Shallow vs deep copy? Q: What is the GIL? Q: What is a decorator? Q: What is a generator? Q: Dict lookup complexity? Q: What happens when you modify a list while iterating it? Q: `is` vs `==`? Q: How do you handle exceptions? Q: What is a virtual environment? Q: How do you read a large CSV efficiently? (`pd.read_csv(chunksize=...)` or the csv module line by line)

---

## 6. Java and OOP

### 6.1 OOP four pillars
- Encapsulation: bundle data + methods, hide internals (private fields, getters/setters). Prevents invalid state.
- Inheritance: a child class reuses/extends a parent (`extends`). Enables polymorphism and reuse; prefer composition when the relationship is not truly "is-a".
- Polymorphism: the same call behaves differently - compile-time (overloading) and runtime (overriding via a parent reference).
- Abstraction: expose what, hide how - abstract classes and interfaces.

### 6.2 Java specifics
- JDK = JRE + compiler/tools; JRE = JVM + libraries; JVM executes bytecode, which makes Java "write once, run anywhere".
- Overloading: same name, different parameter list, resolved at compile time. Overriding: subclass redefines a parent method, resolved at runtime.
- Abstract class vs interface: abstract can have state, constructors, any members, single inheritance; interface is a contract, multiple inheritance of type, default/static methods since Java 8, private methods since 9.
- `final`: variable cannot change, method cannot be overridden, class cannot be extended. `finally`: block that always runs. `finalize()`: deprecated GC hook - do not use.
- Try without catch: `try { } finally { }` is legal. A try needs at least one catch or finally. `finally` runs even after return/exception, but not if the JVM exits.
- Exceptions: checked (must handle: IOException, SQLException) vs unchecked (RuntimeException: NPE, ArithmeticException, ArrayIndexOutOfBounds). `try-with-resources` auto-closes `AutoCloseable`.
- Collections: List (ArrayList - array-backed, fast random access; LinkedList - node-based, fast insert/delete), Set (HashSet, TreeSet), Map (HashMap, TreeMap), Queue/Deque (ArrayDeque, PriorityQueue).
- HashMap internals: array of buckets; `hashCode()` locates the bucket, `equals()` compares keys; collisions chain in a list that treeifies to a red-black tree when a bucket exceeds 8 entries and capacity >= 64; default load factor 0.75, doubles on resize.
- `==` compares references, `.equals()` compares value - always override both `equals` and `hashCode` together.
- String immutable; StringBuilder mutable + not thread-safe (fast); StringBuffer mutable + synchronized (slow).
- Multithreading: extend Thread or implement Runnable, start() runs run() in a new thread; Callable returns a value; synchronized, locks, wait/notify; ExecutorService for thread pools. Deadlock: 4 conditions - mutual exclusion, hold and wait, no preemption, circular wait - break one, e.g. consistent lock ordering.
- Garbage collection: JVM reclaims unreachable objects automatically (heap generations); `System.gc()` is only a hint.
- static: belongs to the class, not an instance.

### 6.3 OOP code they may ask
```java
// Four pillars in 10 lines
class Animal { void speak() { System.out.println("..."); } }        // abstraction-ish parent
class Dog extends Animal { void speak() { System.out.println("Woof"); } } // inheritance + override

Animal a = new Dog();   // upcast
a.speak();              // runtime polymorphism -> Woof
```
```java
// Swap without temp
a = a + b; b = a - b; a = a - b;
```

### 6.4 Rapid-fire (Java/OOP)
Q: Four pillars with a real example each? Q: Overloading vs overriding? Q: Abstract class vs interface? Q: ArrayList vs LinkedList? Q: How does HashMap work? Q: == vs equals? Q: Checked vs unchecked exceptions? Q: final/finally/finalize? Q: String vs StringBuilder? Q: How do you create a thread? Q: What is a deadlock and how do you prevent it? Q: What is garbage collection? Q: static vs instance? Q: Can you override a static method? (No - it is hidden, not overridden)

---

## 7. DSA and coding

### 7.1 Complexities to remember
| Structure | Access | Search | Insert | Delete |
|---|---|---|---|---|
| Array | O(1) | O(n) | O(n) | O(n) |
| Linked list | O(n) | O(n) | O(1) at known node | O(1) at known node |
| Hash table | - | O(1) avg | O(1) avg | O(1) avg |
| BST (balanced) | - | O(log n) | O(log n) | O(log n) |
| Heap | O(1) min/max | O(n) | O(log n) | O(log n) |

Sorting: bubble/insertion/selection O(n^2); merge O(n log n) always, O(n) space; quick O(n log n) average, O(n^2) worst, O(log n) space; heap O(n log n). Binary search O(log n) on a sorted array.

### 7.2 Code to be able to write from scratch
```python
# Binary search
def bsearch(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[mid] < x: lo = mid + 1
        else: hi = mid - 1
    return -1

# Merge sort
def merge_sort(a):
    if len(a) <= 1: return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: out.append(left[i]); i += 1
        else: out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

# Reverse a linked list
def reverse(head):
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev, head = head, nxt
    return prev

# Insert into a sorted linked list
def insert_sorted(head, val):
    node = Node(val)
    if not head or head.val >= val:
        node.next = head
        return node
    cur = head
    while cur.next and cur.next.val < val:
        cur = cur.next
    node.next = cur.next
    cur.next = node
    return head

# Second largest
def second_largest(a):
    first = second = float("-inf")
    for x in a:
        if x > first: second, first = first, x
        elif first > x > second: second = x
    return second if second != float("-inf") else None

# Duplicates
def duplicates(a):
    seen, dup = set(), set()
    for x in a:
        if x in seen: dup.add(x)
        seen.add(x)
    return dup

# Kadane - max subarray sum
def max_subarray(a):
    best = cur = a[0]
    for x in a[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

# LCS - DP
def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

LRU Cache - say it out loud: "Hash map from key to a node in a doubly linked list, where the list keeps recency - lookup moves a node to the front, insert evicts the tail when over capacity. O(1) get and put."

Stack/queue: use a Python list (append/pop) for a stack; `collections.deque` for a queue. Tree traversals: inorder (left, root, right) gives sorted output on a BST; preorder and postorder. BFS with a queue, DFS with a stack/recursion.

### 7.3 How to approach a live coding question
1. Restate the problem and ask about input size, edge cases, duplicates, empty input.
2. Give a brute force + complexity.
3. Improve it (hash map? two pointers? sort first? DP?).
4. Code cleanly with meaningful names.
5. Dry-run a small example.
6. State time/space complexity.
7. Mention edge cases you handled and what you would test.

---

## 8. SQL, Oracle Database, PL/SQL

### 8.1 Joins
```sql
-- inner: only matches
SELECT e.name, d.dept_name
FROM employees e JOIN departments d ON e.dept_id = d.dept_id;
-- left: all employees, null dept if none
SELECT e.name, d.dept_name FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id;
-- right / full outer also exist
```
Union stacks rows (columns must match, removes duplicates); Union All keeps duplicates; Join combines columns horizontally.

### 8.2 The queries they actually ask
```sql
-- Second highest salary
SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
-- nth highest (Oracle 12c+)
SELECT DISTINCT salary FROM employees ORDER BY salary DESC OFFSET 2 ROWS FETCH NEXT 1 ROW ONLY; -- 3rd
-- nth highest with dense_rank (handles ties)
SELECT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) rnk FROM employees
) WHERE rnk = 3;
-- Employees earning more than their department average (correlated subquery)
SELECT e.name, e.salary, e.dept_id FROM employees e
WHERE e.salary > (SELECT AVG(salary) FROM employees x WHERE x.dept_id = e.dept_id);
-- Departments with more than 3 employees
SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id HAVING COUNT(*) > 3;
-- Duplicate emails
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
-- Delete duplicates keeping the lowest id
DELETE FROM users u WHERE u.rowid >
  (SELECT MIN(x.rowid) FROM users x WHERE x.email = u.email);
-- Unique values
SELECT DISTINCT dept_id FROM employees;
-- Employees whose salary is above overall average
SELECT name FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);
-- Top 5 salaries per department
SELECT * FROM (
  SELECT e.*, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) rn FROM employees e
) WHERE rn <= 5;
```

### 8.3 SQL command families
- DDL: CREATE, ALTER, DROP, TRUNCATE, RENAME. Auto-commit.
- DML: INSERT, UPDATE, DELETE, MERGE.
- DCL: GRANT, REVOKE.
- TCL: COMMIT, ROLLBACK, SAVEPOINT.
- Constraints: PRIMARY KEY (unique + not null), FOREIGN KEY (referential integrity), UNIQUE, NOT NULL, CHECK, DEFAULT.
- Primary key vs unique: PK is not-null by definition and one per table; unique allows nulls and can repeat across columns.
- Delete vs truncate vs drop: DELETE is DML, filtered, rollback-able; TRUNCATE is DDL, all rows, resets faster, not rollback-able; DROP removes the table itself.

### 8.4 Normalization
- 1NF: atomic values, no repeating groups.
- 2NF: 1NF + no partial dependency on part of a composite key.
- 3NF: 2NF + no transitive dependency (non-key depends only on key).
- BCNF: every determinant is a candidate key.
Why: less redundancy, fewer update anomalies. When to denormalize: read-heavy reporting/warehouses where joins are expensive.

### 8.5 ACID and transactions
- Atomicity: all or nothing - Oracle rolls back using undo.
- Consistency: constraints keep the DB valid.
- Isolation: concurrent transactions do not see each other's dirty state - Oracle uses read consistency with undo and SCN; levels read committed (default), serializable.
- Durability: committed data survives crashes - redo logs.
Commands: COMMIT, ROLLBACK, SAVEPOINT; isolation anomalies: dirty read, non-repeatable read, phantom read.

### 8.6 Indexes
- B-tree index: balanced tree of sorted keys -> rowids. Fast equality and range, good for high-cardinality columns used in WHERE/JOIN/ORDER BY.
- Bitmap: for low cardinality (gender, status), good for read-heavy warehousing, bad for heavy DML.
- When an index hurts: many inserts/updates/deletes (index maintenance), low-selectivity columns, small tables, a function applied to the indexed column (`WHERE UPPER(name) = ...` unless a function-based index), leading wildcard `LIKE '%x'`.
- Execution plan: `EXPLAIN PLAN FOR ...; SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);` - look for full table scan vs index range scan, cost, rows.
- Primary index vs secondary index: primary/clustered defines physical order; secondary points into it. Oracle: index-organized table is the clustered analogue.

### 8.7 Oracle SQL specifics worth naming
- `DUAL` is a one-row dummy table: `SELECT SYSDATE FROM DUAL;`
- `NVL(a, b)`, `NVL2`, `COALESCE`, `DECODE`, `CASE`.
- `ROWNUM` is assigned before ordering - wrap in a subquery for top-N; `FETCH FIRST n ROWS ONLY` is the modern way.
- Analytic functions: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`, `SUM() OVER (PARTITION BY ...)`.
- `MERGE` = upsert.
- Sequences for auto-increment ids; in 12c+ `GENERATED ALWAYS AS IDENTITY`.
- Views: stored query. Materialized view: stored result, refreshed, indexed - for performance.
- Cursors: implicit (auto for every DML) and explicit (`CURSOR c IS ...; OPEN c; FETCH c INTO ...; CLOSE c;`), plus `%FOUND`, `%NOTFOUND`, `%ROWCOUNT`.
- Procedure vs function: a function must return a value and can be used in SQL; a procedure does an action and is called with CALL/EXEC.
- Trigger: code fired automatically on INSERT/UPDATE/DELETE or DDL/LOGON events.
- SQL injection: never concatenate user input; use bind variables (`WHERE id = :id`) and input validation.

### 8.8 PL/SQL block
```sql
DECLARE        -- optional
  v_x NUMBER := 0;
BEGIN
  v_x := v_x + 1;
EXCEPTION      -- optional
  WHEN NO_DATA_FOUND THEN DBMS_OUTPUT.PUT_LINE('no rows');
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
```
Four programs they asked (learn to write these by hand):
```sql
-- Factorial
DECLARE n NUMBER := 5; f NUMBER := 1;
BEGIN
  FOR i IN 1..n LOOP f := f * i; END LOOP;
  DBMS_OUTPUT.PUT_LINE(f);
END;
/

-- Function returning sum of two numbers
CREATE OR REPLACE FUNCTION add_two(a NUMBER, b NUMBER) RETURN NUMBER IS
BEGIN
  RETURN a + b;
END;
/

-- Even or odd
DECLARE n NUMBER := 7;
BEGIN
  IF MOD(n, 2) = 0 THEN DBMS_OUTPUT.PUT_LINE('even');
  ELSE DBMS_OUTPUT.PUT_LINE('odd'); END IF;
END;
/

-- Cursor: print employees
DECLARE
  CURSOR c IS SELECT name, salary FROM employees;
  v_name employees.name%TYPE;
  v_sal  employees.salary%TYPE;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_name, v_sal;
    EXIT WHEN c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_name || ' ' || v_sal);
  END LOOP;
  CLOSE c;
END;
/
```

### 8.9 Rapid-fire (SQL/DBMS)
Q: Types of joins? Q: WHERE vs HAVING? (HAVING filters after grouping/aggregates) Q: Union vs Union All vs Join? Q: Primary vs foreign vs unique key? Q: Delete vs truncate vs drop? Q: What is normalization - 1NF/2NF/3NF? Q: What is ACID? Q: What is an index and when is it bad? Q: B-tree vs bitmap? Q: View vs materialized view? Q: Procedure vs function? Q: What is a cursor? Q: What is a trigger? Q: DDL vs DML vs DCL vs TCL? Q: How do you find duplicates? Q: How do you optimize a slow query? (execution plan, indexes on filter/join columns, avoid functions on indexed columns, avoid SELECT *, pagination, stats, reduce subqueries, proper joins, partitioning for huge tables) Q: How do you prevent SQL injection? Q: What is a transaction? Q: What is a deadlock in DB? (two sessions waiting on each other's locks - Oracle auto-detects and rolls back one)

---

## 9. REST APIs

### 9.1 Core
- REST: resource-oriented HTTP API. Principles: client-server, stateless (each request carries everything needed), cacheable, uniform interface, layered.
- Resource naming: nouns, plural, `/employees/42/orders`.
- Methods:
  - GET - read, safe and idempotent, no body.
  - POST - create, not idempotent.
  - PUT - full replace, idempotent.
  - PATCH - partial update, not necessarily idempotent.
  - DELETE - remove, idempotent.
- Status codes: 200 OK, 201 Created, 204 No Content, 301 Moved, 400 Bad Request, 401 Unauthorized (not authenticated), 403 Forbidden (authenticated but not allowed), 404 Not Found, 405 Method Not Allowed, 409 Conflict, 415 Unsupported Media Type, 422 Unprocessable Entity, 429 Too Many Requests, 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable.
- JSON vs XML: JSON is lighter, native to JavaScript, easier to parse; XML is verbose but supports schemas/namespaces and is common in enterprise/SOAP.
- REST vs SOAP: REST is architectural style over HTTP with JSON, stateless, flexible; SOAP is a protocol with strict XML envelope + WSDL, built-in standards for security/transactions, heavier.
- Auth: Basic (user:pass base64 - only over HTTPS), API key header, OAuth2 (token flow), JWT bearer (signed token with claims).
- Design extras: versioning (`/v1/`), pagination (`?page=2&size=20` or cursor), filtering, rate limiting, idempotency keys, consistent error JSON.

### 9.2 Calling an AI service from Python (they may ask you to write this)
```python
import requests

def ask_llm(prompt, api_key):
    url = "https://api.example.com/v1/chat"          # or an OCI GenAI endpoint
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"model": "llama-3", "messages": [{"role": "user", "content": prompt}],
               "temperature": 0.2, "max_tokens": 300}
    try:
        resp = requests.post(url, json=payload, headers=headers, timeout=30)
        resp.raise_for_status()                       # 4xx/5xx -> exception
        return resp.json()["choices"][0]["message"]["content"]
    except requests.exceptions.Timeout:
        return "Request timed out - retry with backoff"
    except requests.exceptions.HTTPError as e:
        return f"API error {resp.status_code}: {e}"
```
Mention: timeouts, retries with exponential backoff, logging, secrets in environment variables (never in code), parsing JSON, validating the response.

### 9.3 Rapid-fire (REST)
Q: What is REST? Q: GET vs POST? Q: Which methods are idempotent? Q: 401 vs 403? Q: 400 vs 422? Q: REST vs SOAP? Q: JSON vs XML? Q: How do you secure an API? Q: What is JWT? Q: What is pagination? Q: How do you handle a failing API call? Q: What is an API gateway? Q: How would you integrate an LLM into an existing app? (backend service -> API client with auth, prompt template, timeout/retry, validation, logging, fallback)

---

## 10. OS, Networks, SDLC, Testing

### OS
- Process vs thread: a process has its own memory space and resources; a thread shares memory within a process - threads are lighter, but need synchronization.
- Deadlock 4 conditions: mutual exclusion, hold and wait, no preemption, circular wait. Prevent by breaking one: resource ordering, timeouts, avoid holding while waiting.
- Banker's algorithm: deadlock avoidance - only grant a resource if the system stays in a safe state.
- Scheduling: FCFS, SJF, Round Robin, priority.
- Memory: paging (fixed pages), segmentation (variable), virtual memory + page faults, thrashing.
- Context switch, race condition, semaphore vs mutex.

### Networks
- OSI 7 layers (mnemonic: Please Do Not Throw Sausage Pizza Away): Physical, Data link, Network, Transport, Session, Presentation, Application. TCP/IP 4 layers.
- TCP vs UDP: TCP is connection-oriented, ordered, reliable with acks/retransmits - use for HTTP, email; UDP is connectionless, fast, unreliable - streaming, DNS, games.
- TCP 3-way handshake: SYN -> SYN-ACK -> ACK.
- HTTP vs HTTPS: HTTPS = HTTP + TLS encryption.
- DNS resolves names to IPs. Common ports: 80 HTTP, 443 HTTPS, 22 SSH, 3306 MySQL, 1521 Oracle listener.

### SDLC
- Phases: requirement gathering, analysis/design, development, testing, deployment, maintenance.
- Waterfall: sequential, each phase finishes before the next; good when requirements are fixed (e.g. regulatory projects).
- Agile/Scrum: iterative 2-week sprints, backlog, user stories, daily standup, sprint review and retrospective; good when requirements evolve.
- V-model: testing paired with each development phase.

### Testing (they ask this often)
- Unit: one function/class in isolation (developer). Integration: modules together. System: the whole product. UAT: the customer validates against real business requirements before go-live.
- Black box: test behaviour without looking at code (equivalence partitioning, boundary values). White box: test internals/paths/coverage.
- Verification: are we building the product right (reviews, specs)? Validation: are we building the right product (does it meet user needs - UAT)?
- Regression: ensure new changes did not break old features.
- Bug life cycle: new -> assigned -> fixed -> retest -> verified -> closed; Jira tracks it.

---

## 11. Consulting skills: UAT and go-live

The JD explicitly says "Support user acceptance testing (UAT) and go-live activities". Have a story for each.

### UAT
- Purpose: the customer confirms the system meets business requirements in a near-production environment.
- Your job as a consultant: prepare test cases/scenarios with the customer, set up test data, walk users through them, log defects, triage severity with the team, re-test fixes, report status daily.
- Exit criteria: all critical/high scenarios pass, known issues accepted, sign-off document.

### Go-live
- Cutover plan: freeze changes, migrate data, configure production, run scripts in order, with rollback steps.
- Checklist: backups verified, smoke tests, user access, training done, support channel ready.
- Hypercare: first days/weeks after go-live - bug watch, quick fixes, daily check-ins.
- Post go-live: handover to support, documentation, lessons learned.

### Scenario answers
- "The client says a feature is broken a day before go-live." -> Reproduce, classify severity, check if it is a config/data issue vs code, communicate honestly with the customer and lead, fix + regression test, or agree a workaround and log it. Never hide it.
- "You disagree with a senior consultant." -> Ask for the reasoning, back your view with a small test or data, if still disagreed, follow the decision once made and note the risk.
- "You have two deadlines at once." -> Clarify priority with the manager, break tasks down, communicate early, deliver the critical path first.

---

## 12. Company/domain questions

| Question | Short answer |
|---|---|
| What is Oracle's main business? | Database, cloud infrastructure (OCI), business applications (Fusion ERP/HCM/SCM), plus Java and NetSuite; consulting and support services. |
| What is OCI? | Oracle Cloud Infrastructure - compute, storage, networking, databases, AI services; regions worldwide including India. |
| What is OFSS? | Oracle Financial Services Software - separate listed subsidiary that builds banking products like FLEXCUBE. Associate Consultant roles there often work on banking implementations. |
| What is FLEXCUBE? | OFSS's core banking product suite (retail, corporate, treasury). |
| What is APEX? | Oracle Application Express - low-code web app builder on the Oracle DB. |
| What is Oracle 23ai? | The AI-focused DB release with AI Vector Search, Select AI, and JSON-relational duality. |
| What is OCI Generative AI? | Managed service for LLMs, embeddings, RAG agents and fine-tuning. |
| Where does Oracle hire in India? | Hyderabad (HQ for many units), Bengaluru, Mumbai, Pune, Chennai, Noida/Gurugram for some units. |
| Who are Oracle's competitors? | Microsoft, AWS, Google Cloud, SAP, Salesforce, Snowflake, Workday. |

If asked about the domain (banking/telecom for OFSS), keep it simple: "I am happy to learn the domain; my job as a consultant is to translate business needs into technical solutions, and the product training will come fast."

---

## 13. HR / final round - model answers

### Why Oracle?
"Three reasons. First, Oracle is one of the few companies where I would work across the whole stack - database, cloud and applications - instead of a narrow slice. Second, the Associate Consultant role is customer-facing, so I would learn the product and the business problem at the same time, which is the fastest way to grow. Third, I have used <Oracle-adjacent tech / Java / SQL / AI tools> in my project <name>, and Oracle's AI direction - OCI GenAI, vector search in the database - is exactly where I want to build my career."

### Why this role / consulting?
"I like explaining technical things to people. In my project I did <demo/documentation/coordination>, and the part I enjoyed most was turning a vague requirement into a working solution. Consulting is that, at scale, for real customers."

### Strengths
Pick 2-3 with evidence: fast learner (e.g. learned X for a project in a week), debugging persistence, clear communication.

### Weakness (formula)
Real weakness + self-awareness + action + progress.
Example: "I used to dive straight into coding before fully understanding the requirement. I now spend the first five minutes writing down inputs, edge cases and expected output - it has cut my rework noticeably."

### Where do you see yourself in 5 years?
"Doing consulting in a product area I have mastered - ideally leading a module or a small team for a customer - and mentoring juniors the way I hope to be mentored now."

### Relocation / joining
"Yes, I am willing to relocate anywhere in India and can join as required." (Only say what is true, but decide this beforehand.)

### Salary question
"I understand this is a fresher role at Oracle's standard package - I am more focused on the learning and the career path. If there is an official band for the role, I am happy with it."

### Do you have questions for me?
Always yes:
1. "What does the first six months look like for an Associate Consultant here?"
2. "Which product or customer domain is this opening for, and what would success look like in year one?"

---

## 14. Final checklist (tick before you sleep)

- [ ] Resume: every line you can explain for 5 minutes (project, tech, metric).
- [ ] One-line intro + "Why Oracle" rehearsed out loud.
- [ ] 4 STAR stories ready.
- [ ] RAG pipeline drawable from memory.
- [ ] 10 SQL queries writable by hand.
- [ ] Merge sort, binary search, linked-list reverse, LCS writable from memory.
- [ ] OOP four pillars + HashMap internals explainable.
- [ ] REST methods/status codes + one Python API call example.
- [ ] 2 questions to ask the interviewer.
- [ ] Identity proof, resume copies, formal clothes, stable internet and a charged laptop for an online round.
- [ ] Sleep 7+ hours. Confidence beats cramming.

All the best - you have got this.
