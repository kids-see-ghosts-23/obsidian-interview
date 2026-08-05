# Job Preparation Notes

A complete, interlinked Markdown knowledge base for software engineers targeting a 15-20 LPA role in the current Indian job market.

**Last updated:** 2026-08-05

## Sections

### Data Structures & Algorithms (`dsa/`)

- [arrays.md](dsa/arrays.md) - Core array operations, subarray problems, two pointers, sliding window, Kadane's algorithm and common interview patterns.
- [strings.md](dsa/strings.md) - String manipulation, anagrams, palindromes, substring search, KMP and Rabin-Karp, and pattern problems.
- [linked_lists.md](dsa/linked_lists.md) - Singly, doubly and circular lists; fast and slow pointers; reversal; cycle detection; merging and LRU caches.
- [stacks_queues.md](dsa/stacks_queues.md) - LIFO and FIFO structures, monotonic stacks, deques, implementations and classic applications.
- [hash_tables.md](dsa/hash_tables.md) - Hash functions, collision resolution, load factor, and applications in caching and counting problems.
- [trees.md](dsa/trees.md) - Binary trees, BSTs, traversals, AVL rotations, segment trees, Fenwick trees, LCA and tree-view problems.
- [heaps.md](dsa/heaps.md) - Binary heaps, heapify, heap sort, top-K problems, k-way merge and median of a stream.
- [binary_search.md](dsa/binary_search.md) - Classic binary search and its variants: rotated arrays, first/last occurrence, peak element and binary search on answer.
- [graphs.md](dsa/graphs.md) - Representations, BFS and DFS, topological sort, shortest paths (Dijkstra, Bellman-Ford, Floyd-Warshall), MST and union-find.
- [recursion_backtracking.md](dsa/recursion_backtracking.md) - Recursion trees, base cases, the backtracking template, permutations, combinations, N-Queens and Sudoku.
- [dynamic_programming.md](dsa/dynamic_programming.md) - Top-down vs bottom-up, state definition, knapsack, LCS, LIS, matrix chain multiplication and common patterns.
- [greedy.md](dsa/greedy.md) - The greedy choice property, interval scheduling, Huffman coding, and knowing when greedy is safe.
- [sliding_window_two_pointers.md](dsa/sliding_window_two_pointers.md) - Fixed and variable-size windows, the two-pointer pattern, longest substring and subarray problems.
- [sorting_searching.md](dsa/sorting_searching.md) - Comparison of sorting algorithms, stability, in-place sorting, counting and radix sort, and search techniques.
- [bit_manipulation.md](dsa/bit_manipulation.md) - Bitwise operators, XOR tricks, set/clear/toggle bits, counting set bits, power of two and masks.
- [math_number_theory.md](dsa/math_number_theory.md) - Prime testing, the sieve of Eratosthenes, GCD and Euclid, modular arithmetic and fast exponentiation.
- [trie.md](dsa/trie.md) - Prefix trees, insert/search/prefix operations, autocomplete, word search and compression notes.
- [stack_based_problems.md](dsa/stack_based_problems.md) - Balanced parentheses, infix/postfix conversion, largest rectangle in a histogram, next greater element and min stack.

### System Design (`system_design/`)

- [low_level_design.md](system_design/low_level_design.md) - SOLID principles, design patterns (Singleton, Factory, Observer, Strategy), UML and machine-coding round practice.
- [high_level_design.md](system_design/high_level_design.md) - Designing URL shorteners, chat systems, Uber, Netflix and WhatsApp: requirements, capacity estimation and architecture.
- [scalability.md](system_design/scalability.md) - Caching, CDNs, load balancing, sharding, replication, vertical vs horizontal scaling and consistency models.
- [api_design.md](system_design/api_design.md) - RESTful conventions, status codes, versioning, rate limiting, pagination, and GraphQL vs REST.
- [project_based_design.md](system_design/project_based_design.md) - Applying design skills to real projects: architecture decisions, module breakdown and trade-off discussions.
- [real_world_tradeoffs.md](system_design/real_world_tradeoffs.md) - Monolith vs microservices, sync vs async, SQL vs NoSQL, and how products actually make these calls.

### Object-Oriented Programming (`oop/`)

- [classes_objects.md](oop/classes_objects.md) - Classes, objects, constructors, the memory model, and real-life examples in Java and Python.
- [inheritance.md](oop/inheritance.md) - IS-A relationships, method resolution, multiple inheritance and the diamond problem, composition vs inheritance.
- [polymorphism.md](oop/polymorphism.md) - Compile-time and runtime polymorphism, virtual functions, static vs dynamic binding, and duck typing.
- [encapsulation.md](oop/encapsulation.md) - Data hiding, access modifiers, getters and setters, and why encapsulation improves maintainability.
- [abstraction.md](oop/abstraction.md) - Abstract classes vs interfaces, hiding implementation details, and design-by-contract.
- [overloading_overriding.md](oop/overloading_overriding.md) - Method overloading, method overriding, covariant return types, and static vs dynamic dispatch.

### Databases & SQL (`databases_sql/`)

- [joins.md](databases_sql/joins.md) - Inner, outer, cross and self joins; join algorithms (nested loop, hash, merge); and join pitfalls.
- [group_by_aggregations.md](databases_sql/group_by_aggregations.md) - GROUP BY, HAVING, aggregate functions, window functions and common analytical queries.
- [acid_properties.md](databases_sql/acid_properties.md) - Atomicity, consistency, isolation, durability, and how databases enforce them.
- [transactions_isolation.md](databases_sql/transactions_isolation.md) - Transactions, isolation levels, dirty/non-repeatable/phantom reads, and locking behaviour.
- [cap_theorem.md](databases_sql/cap_theorem.md) - Consistency, availability and partition tolerance, and how distributed systems choose among them.
- [sql_vs_nosql.md](databases_sql/sql_vs_nosql.md) - Relational vs NoSQL databases, NoSQL store types, and when to pick which (Redis, MongoDB, Cassandra).
- [normalization.md](databases_sql/normalization.md) - 1NF to BCNF, functional dependencies, denormalization and practical trade-offs.

### Core Computer Science (`core_cs/`)

- [operating_system.md](core_cs/operating_system.md) - Processes and threads, scheduling, synchronization (mutex, semaphore, monitor), deadlock, paging and virtual memory.
- [computer_networks.md](core_cs/computer_networks.md) - OSI and TCP/IP, TCP vs UDP, handshakes, flow and congestion control, DNS, HTTP/HTTPS and sockets.
- [dbms_internals.md](core_cs/dbms_internals.md) - B+ trees, indexing, concurrency control, two-phase locking, dirty reads and write-ahead logging.

### Web Development (`web_development/`)

- [frontend.md](web_development/frontend.md) - HTML5, CSS3, JavaScript ES6+, the DOM, async/await, React hooks, context, Redux, Angular and Vue.
- [backend.md](web_development/backend.md) - Node.js/Express, Django, Spring Boot, REST, GraphQL, WebSockets, cookies, sessions and server architecture.
- [frameworks_libraries.md](web_development/frameworks_libraries.md) - Choosing frameworks, the ecosystem overview, testing libraries and build tooling.
- [authentication_authorization.md](web_development/authentication_authorization.md) - JWT, OAuth 2.0, cookies vs tokens, sessions, SSO, RBAC and common security pitfalls.

### Cloud & DevOps (`cloud_devops/`)

- [basics.md](cloud_devops/basics.md) - EC2, S3, Lambda, IAM, VPC basics, pricing models and the shared responsibility model.
- [docker.md](cloud_devops/docker.md) - Images, containers, Dockerfile, layers, volumes, networking, compose and best practices.
- [kubernetes.md](cloud_devops/kubernetes.md) - Pods, deployments, services, configmaps, scaling, rolling updates and cluster concepts.
- [ci_cd.md](cloud_devops/ci_cd.md) - GitHub Actions, Jenkins, pipelines, automated testing and deployment strategies.

### Projects (`projects/`)

- [project_ideas.md](projects/project_ideas.md) - E-commerce, social media, blog platform, URL shortener and other resume-ready projects with tech stacks.
- [project_architecture.md](projects/project_architecture.md) - Organizing code, layering, API design, database schema design and code-review readiness.
- [deploying_projects.md](projects/deploying_projects.md) - Deploying to AWS/Vercel/Railway, environment config, CI/CD hooks, monitoring and cost control.

### Resume & Interview Prep (`resume_interview/`)

- [resume_guidelines.md](resume_interview/resume_guidelines.md) - One-page resume craft, ATS keywords, quantifying impact, and mistakes that cost interviews.
- [portfolio_tips.md](resume_interview/portfolio_tips.md) - GitHub profile, project walkthroughs, READMEs, blog posts and building an online presence.
- [hr_behavioral.md](resume_interview/hr_behavioral.md) - The STAR method, common HR questions, tell-me-about-yourself, and handling salary discussions early.
- [puzzles_brainteasers.md](resume_interview/puzzles_brainteasers.md) - Classic probability, weighing and logical puzzles commonly asked in product-company rounds.
- [company_wise_insights.md](resume_interview/company_wise_insights.md) - Interview formats at MAANG, Flipkart, Zomato, unicorns, and switching from service-based to product companies.
- [negotiation_tips.md](resume_interview/negotiation_tips.md) - Negotiating in the 15-20 LPA bracket, anchors, competing offers and total-compensation breakdown.

### Aptitude & Reasoning (`aptitude_reasoning/`)

- [quantitative.md](aptitude_reasoning/quantitative.md) - Percentages, profit and loss, speed and time, probability, permutations and combinations with shortcut methods.
- [logical_reasoning.md](aptitude_reasoning/logical_reasoning.md) - Blood relations, seating arrangements, syllogisms, series and puzzle-based reasoning.
- [verbal_ability.md](aptitude_reasoning/verbal_ability.md) - Reading comprehension, grammar, sentence correction, synonyms and antonyms for placement tests.

### Version Control (`version_control/`)

- [git.md](version_control/git.md) - Core git commands, branching strategies, pull requests, code reviews and resolving conflicts.

## How to use

- Open this folder in any Markdown editor (Obsidian recommended - the relative links work out of the box).
- Every note links to related topics; the `## Related Topics` section at the bottom is computed automatically from backlinks across all notes.
- Rebuild the whole set with `job-prep generate --all`, refresh timestamps with `job-prep update`, and search notes with `job-prep search <query>`.

*Generated by job-prep-cli on 2026-08-05.*
