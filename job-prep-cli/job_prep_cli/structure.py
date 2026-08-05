"""Topic registry: folder structure, titles, descriptions and curated related links.

Every topic maps to a content template at
``job_prep_cli/content/<section>/<filename>``. The ``related`` tuple holds
vault-root-relative paths to sibling notes; the generator converts them into
per-note relative Markdown links (Obsidian-friendly).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from typing import Tuple


@dataclass(frozen=True)
class Topic:
    filename: str
    title: str
    description: str
    related: Tuple[str, ...]


SECTIONS: dict[str, list[Topic]] = {
    "dsa": [
        Topic("arrays.md", "Arrays",
              "Core array operations, subarray problems, two pointers, sliding window, Kadane's algorithm and common interview patterns.",
              ("dsa/binary_search.md", "dsa/sorting_searching.md",
               "dsa/sliding_window_two_pointers.md", "dsa/hash_tables.md")),
        Topic("strings.md", "Strings",
              "String manipulation, anagrams, palindromes, substring search, KMP and Rabin-Karp, and pattern problems.",
              ("dsa/sliding_window_two_pointers.md", "dsa/trie.md",
               "dsa/hash_tables.md", "dsa/recursion_backtracking.md")),
        Topic("linked_lists.md", "Linked Lists",
              "Singly, doubly and circular lists; fast and slow pointers; reversal; cycle detection; merging and LRU caches.",
              ("dsa/stacks_queues.md", "dsa/trees.md", "dsa/hash_tables.md", "dsa/graphs.md")),
        Topic("stacks_queues.md", "Stacks and Queues",
              "LIFO and FIFO structures, monotonic stacks, deques, implementations and classic applications.",
              ("dsa/stack_based_problems.md", "dsa/linked_lists.md",
               "dsa/graphs.md", "dsa/recursion_backtracking.md")),
        Topic("hash_tables.md", "Hash Tables",
              "Hash functions, collision resolution, load factor, and applications in caching and counting problems.",
              ("dsa/arrays.md", "dsa/strings.md", "dsa/linked_lists.md",
               "dsa/dynamic_programming.md")),
        Topic("trees.md", "Trees",
              "Binary trees, BSTs, traversals, AVL rotations, segment trees, Fenwick trees, LCA and tree-view problems.",
              ("dsa/graphs.md", "dsa/recursion_backtracking.md",
               "dsa/dynamic_programming.md", "dsa/binary_search.md")),
        Topic("heaps.md", "Heaps and Priority Queues",
              "Binary heaps, heapify, heap sort, top-K problems, k-way merge and median of a stream.",
              ("dsa/sorting_searching.md", "dsa/greedy.md",
               "dsa/graphs.md", "dsa/trees.md")),
        Topic("binary_search.md", "Binary Search",
              "Classic binary search and its variants: rotated arrays, first/last occurrence, peak element and binary search on answer.",
              ("dsa/sorting_searching.md", "dsa/arrays.md",
               "dsa/trees.md", "dsa/math_number_theory.md")),
        Topic("graphs.md", "Graphs",
              "Representations, BFS and DFS, topological sort, shortest paths (Dijkstra, Bellman-Ford, Floyd-Warshall), MST and union-find.",
              ("dsa/trees.md", "dsa/dynamic_programming.md",
               "dsa/recursion_backtracking.md", "dsa/stacks_queues.md", "dsa/greedy.md")),
        Topic("recursion_backtracking.md", "Recursion and Backtracking",
              "Recursion trees, base cases, the backtracking template, permutations, combinations, N-Queens and Sudoku.",
              ("dsa/dynamic_programming.md", "dsa/trees.md",
               "dsa/graphs.md", "dsa/strings.md")),
        Topic("dynamic_programming.md", "Dynamic Programming",
              "Top-down vs bottom-up, state definition, knapsack, LCS, LIS, matrix chain multiplication and common patterns.",
              ("dsa/recursion_backtracking.md", "dsa/greedy.md",
               "dsa/graphs.md", "dsa/arrays.md")),
        Topic("greedy.md", "Greedy Algorithms",
              "The greedy choice property, interval scheduling, Huffman coding, and knowing when greedy is safe.",
              ("dsa/dynamic_programming.md", "dsa/sorting_searching.md",
               "dsa/graphs.md", "dsa/heaps.md")),
        Topic("sliding_window_two_pointers.md", "Sliding Window and Two Pointers",
              "Fixed and variable-size windows, the two-pointer pattern, longest substring and subarray problems.",
              ("dsa/arrays.md", "dsa/strings.md",
               "dsa/hash_tables.md", "dsa/binary_search.md")),
        Topic("sorting_searching.md", "Sorting and Searching",
              "Comparison of sorting algorithms, stability, in-place sorting, counting and radix sort, and search techniques.",
              ("dsa/arrays.md", "dsa/binary_search.md", "dsa/heaps.md", "dsa/greedy.md")),
        Topic("bit_manipulation.md", "Bit Manipulation",
              "Bitwise operators, XOR tricks, set/clear/toggle bits, counting set bits, power of two and masks.",
              ("dsa/math_number_theory.md", "dsa/arrays.md", "dsa/hash_tables.md")),
        Topic("math_number_theory.md", "Math and Number Theory",
              "Prime testing, the sieve of Eratosthenes, GCD and Euclid, modular arithmetic and fast exponentiation.",
              ("dsa/bit_manipulation.md", "dsa/binary_search.md",
               "dsa/dynamic_programming.md")),
        Topic("trie.md", "Trie",
              "Prefix trees, insert/search/prefix operations, autocomplete, word search and compression notes.",
              ("dsa/strings.md", "dsa/hash_tables.md",
               "dsa/trees.md", "dsa/recursion_backtracking.md")),
        Topic("stack_based_problems.md", "Stack-Based Problems",
              "Balanced parentheses, infix/postfix conversion, largest rectangle in a histogram, next greater element and min stack.",
              ("dsa/stacks_queues.md", "dsa/arrays.md", "dsa/dynamic_programming.md")),
    ],
    "system_design": [
        Topic("low_level_design.md", "Low-Level Design",
              "SOLID principles, design patterns (Singleton, Factory, Observer, Strategy), UML and machine-coding round practice.",
              ("oop/classes_objects.md", "oop/inheritance.md", "oop/polymorphism.md",
               "system_design/high_level_design.md", "oop/abstraction.md")),
        Topic("high_level_design.md", "High-Level Design",
              "Designing URL shorteners, chat systems, Uber, Netflix and WhatsApp: requirements, capacity estimation and architecture.",
              ("system_design/scalability.md", "system_design/api_design.md",
               "system_design/real_world_tradeoffs.md", "system_design/project_based_design.md")),
        Topic("scalability.md", "Scalability",
              "Caching, CDNs, load balancing, sharding, replication, vertical vs horizontal scaling and consistency models.",
              ("system_design/high_level_design.md", "databases_sql/cap_theorem.md",
               "cloud_devops/basics.md", "system_design/real_world_tradeoffs.md")),
        Topic("api_design.md", "API Design",
              "RESTful conventions, status codes, versioning, rate limiting, pagination, and GraphQL vs REST.",
              ("web_development/backend.md", "system_design/high_level_design.md",
               "web_development/authentication_authorization.md", "system_design/scalability.md")),
        Topic("project_based_design.md", "Project-Based Design",
              "Applying design skills to real projects: architecture decisions, module breakdown and trade-off discussions.",
              ("system_design/low_level_design.md", "system_design/high_level_design.md",
               "projects/project_architecture.md", "system_design/real_world_tradeoffs.md")),
        Topic("real_world_tradeoffs.md", "Real-World Tradeoffs",
              "Monolith vs microservices, sync vs async, SQL vs NoSQL, and how products actually make these calls.",
              ("system_design/scalability.md", "system_design/high_level_design.md",
               "databases_sql/sql_vs_nosql.md", "system_design/api_design.md")),
    ],
    "oop": [
        Topic("classes_objects.md", "Classes and Objects",
              "Classes, objects, constructors, the memory model, and real-life examples in Java and Python.",
              ("oop/encapsulation.md", "oop/inheritance.md",
               "oop/overloading_overriding.md", "system_design/low_level_design.md")),
        Topic("inheritance.md", "Inheritance",
              "IS-A relationships, method resolution, multiple inheritance and the diamond problem, composition vs inheritance.",
              ("oop/polymorphism.md", "oop/abstraction.md",
               "oop/overloading_overriding.md", "oop/classes_objects.md")),
        Topic("polymorphism.md", "Polymorphism",
              "Compile-time and runtime polymorphism, virtual functions, static vs dynamic binding, and duck typing.",
              ("oop/inheritance.md", "oop/overloading_overriding.md",
               "oop/abstraction.md", "oop/classes_objects.md")),
        Topic("encapsulation.md", "Encapsulation",
              "Data hiding, access modifiers, getters and setters, and why encapsulation improves maintainability.",
              ("oop/classes_objects.md", "oop/abstraction.md",
               "oop/inheritance.md", "system_design/low_level_design.md")),
        Topic("abstraction.md", "Abstraction",
              "Abstract classes vs interfaces, hiding implementation details, and design-by-contract.",
              ("oop/encapsulation.md", "oop/inheritance.md",
               "oop/polymorphism.md", "system_design/low_level_design.md")),
        Topic("overloading_overriding.md", "Overloading and Overriding",
              "Method overloading, method overriding, covariant return types, and static vs dynamic dispatch.",
              ("oop/polymorphism.md", "oop/inheritance.md", "oop/classes_objects.md")),
    ],
    "databases_sql": [
        Topic("joins.md", "SQL Joins",
              "Inner, outer, cross and self joins; join algorithms (nested loop, hash, merge); and join pitfalls.",
              ("databases_sql/group_by_aggregations.md", "databases_sql/normalization.md",
               "databases_sql/sql_vs_nosql.md")),
        Topic("group_by_aggregations.md", "GROUP BY and Aggregations",
              "GROUP BY, HAVING, aggregate functions, window functions and common analytical queries.",
              ("databases_sql/joins.md", "databases_sql/normalization.md",
               "databases_sql/sql_vs_nosql.md")),
        Topic("acid_properties.md", "ACID Properties",
              "Atomicity, consistency, isolation, durability, and how databases enforce them.",
              ("databases_sql/transactions_isolation.md", "databases_sql/cap_theorem.md",
               "core_cs/dbms_internals.md")),
        Topic("transactions_isolation.md", "Transactions and Isolation",
              "Transactions, isolation levels, dirty/non-repeatable/phantom reads, and locking behaviour.",
              ("databases_sql/acid_properties.md", "core_cs/dbms_internals.md",
               "databases_sql/cap_theorem.md")),
        Topic("cap_theorem.md", "CAP Theorem",
              "Consistency, availability and partition tolerance, and how distributed systems choose among them.",
              ("databases_sql/sql_vs_nosql.md", "system_design/scalability.md",
               "databases_sql/acid_properties.md")),
        Topic("sql_vs_nosql.md", "SQL vs NoSQL",
              "Relational vs NoSQL databases, NoSQL store types, and when to pick which (Redis, MongoDB, Cassandra).",
              ("databases_sql/cap_theorem.md", "system_design/real_world_tradeoffs.md",
               "databases_sql/normalization.md", "databases_sql/joins.md")),
        Topic("normalization.md", "Normalization",
              "1NF to BCNF, functional dependencies, denormalization and practical trade-offs.",
              ("databases_sql/joins.md", "databases_sql/group_by_aggregations.md",
               "databases_sql/sql_vs_nosql.md")),
    ],
    "core_cs": [
        Topic("operating_system.md", "Operating Systems",
              "Processes and threads, scheduling, synchronization (mutex, semaphore, monitor), deadlock, paging and virtual memory.",
              ("core_cs/dbms_internals.md", "core_cs/computer_networks.md",
               "system_design/scalability.md")),
        Topic("computer_networks.md", "Computer Networks",
              "OSI and TCP/IP, TCP vs UDP, handshakes, flow and congestion control, DNS, HTTP/HTTPS and sockets.",
              ("core_cs/operating_system.md", "web_development/backend.md",
               "cloud_devops/basics.md", "web_development/authentication_authorization.md")),
        Topic("dbms_internals.md", "DBMS Internals",
              "B+ trees, indexing, concurrency control, two-phase locking, dirty reads and write-ahead logging.",
              ("databases_sql/acid_properties.md", "databases_sql/transactions_isolation.md",
               "core_cs/operating_system.md", "databases_sql/cap_theorem.md")),
    ],
    "web_development": [
        Topic("frontend.md", "Frontend Development",
              "HTML5, CSS3, JavaScript ES6+, the DOM, async/await, React hooks, context, Redux, Angular and Vue.",
              ("web_development/backend.md", "web_development/frameworks_libraries.md",
               "web_development/authentication_authorization.md", "projects/project_ideas.md")),
        Topic("backend.md", "Backend Development",
              "Node.js/Express, Django, Spring Boot, REST, GraphQL, WebSockets, cookies, sessions and server architecture.",
              ("web_development/frontend.md", "web_development/authentication_authorization.md",
               "system_design/api_design.md", "web_development/frameworks_libraries.md")),
        Topic("frameworks_libraries.md", "Frameworks and Libraries",
              "Choosing frameworks, the ecosystem overview, testing libraries and build tooling.",
              ("web_development/frontend.md", "web_development/backend.md",
               "web_development/authentication_authorization.md")),
        Topic("authentication_authorization.md", "Authentication and Authorization",
              "JWT, OAuth 2.0, cookies vs tokens, sessions, SSO, RBAC and common security pitfalls.",
              ("web_development/backend.md", "system_design/api_design.md",
               "cloud_devops/basics.md", "core_cs/computer_networks.md")),
    ],
    "cloud_devops": [
        Topic("basics.md", "Cloud Basics (AWS)",
              "EC2, S3, Lambda, IAM, VPC basics, pricing models and the shared responsibility model.",
              ("cloud_devops/docker.md", "cloud_devops/kubernetes.md",
               "cloud_devops/ci_cd.md", "system_design/scalability.md")),
        Topic("docker.md", "Docker",
              "Images, containers, Dockerfile, layers, volumes, networking, compose and best practices.",
              ("cloud_devops/kubernetes.md", "cloud_devops/ci_cd.md",
               "cloud_devops/basics.md", "projects/deploying_projects.md")),
        Topic("kubernetes.md", "Kubernetes",
              "Pods, deployments, services, configmaps, scaling, rolling updates and cluster concepts.",
              ("cloud_devops/docker.md", "cloud_devops/basics.md",
               "cloud_devops/ci_cd.md", "projects/deploying_projects.md")),
        Topic("ci_cd.md", "CI/CD",
              "GitHub Actions, Jenkins, pipelines, automated testing and deployment strategies.",
              ("cloud_devops/basics.md", "cloud_devops/docker.md",
               "cloud_devops/kubernetes.md", "version_control/git.md")),
    ],
    "projects": [
        Topic("project_ideas.md", "Project Ideas",
              "E-commerce, social media, blog platform, URL shortener and other resume-ready projects with tech stacks.",
              ("projects/project_architecture.md", "projects/deploying_projects.md",
               "web_development/frontend.md", "web_development/backend.md")),
        Topic("project_architecture.md", "Project Architecture",
              "Organizing code, layering, API design, database schema design and code-review readiness.",
              ("projects/project_ideas.md", "projects/deploying_projects.md",
               "system_design/high_level_design.md", "system_design/low_level_design.md")),
        Topic("deploying_projects.md", "Deploying Projects",
              "Deploying to AWS/Vercel/Railway, environment config, CI/CD hooks, monitoring and cost control.",
              ("cloud_devops/basics.md", "cloud_devops/docker.md",
               "cloud_devops/ci_cd.md", "projects/project_architecture.md")),
    ],
    "resume_interview": [
        Topic("resume_guidelines.md", "Resume Guidelines",
              "One-page resume craft, ATS keywords, quantifying impact, and mistakes that cost interviews.",
              ("resume_interview/portfolio_tips.md", "resume_interview/hr_behavioral.md",
               "resume_interview/company_wise_insights.md", "resume_interview/negotiation_tips.md",
               "projects/project_ideas.md")),
        Topic("portfolio_tips.md", "Portfolio Tips",
              "GitHub profile, project walkthroughs, READMEs, blog posts and building an online presence.",
              ("resume_interview/resume_guidelines.md", "projects/project_ideas.md",
               "resume_interview/company_wise_insights.md")),
        Topic("hr_behavioral.md", "HR and Behavioral Rounds",
              "The STAR method, common HR questions, tell-me-about-yourself, and handling salary discussions early.",
              ("resume_interview/resume_guidelines.md", "resume_interview/negotiation_tips.md",
               "resume_interview/company_wise_insights.md")),
        Topic("puzzles_brainteasers.md", "Puzzles and Brain Teasers",
              "Classic probability, weighing and logical puzzles commonly asked in product-company rounds.",
              ("aptitude_reasoning/logical_reasoning.md", "aptitude_reasoning/quantitative.md",
               "dsa/math_number_theory.md")),
        Topic("company_wise_insights.md", "Company-Wise Insights",
              "Interview formats at MAANG, Flipkart, Zomato, unicorns, and switching from service-based to product companies.",
              ("resume_interview/hr_behavioral.md", "resume_interview/negotiation_tips.md",
               "resume_interview/resume_guidelines.md")),
        Topic("negotiation_tips.md", "Salary Negotiation",
              "Negotiating in the 15-20 LPA bracket, anchors, competing offers and total-compensation breakdown.",
              ("resume_interview/company_wise_insights.md", "resume_interview/hr_behavioral.md",
               "resume_interview/resume_guidelines.md")),
    ],
    "aptitude_reasoning": [
        Topic("quantitative.md", "Quantitative Aptitude",
              "Percentages, profit and loss, speed and time, probability, permutations and combinations with shortcut methods.",
              ("aptitude_reasoning/logical_reasoning.md", "aptitude_reasoning/verbal_ability.md",
               "dsa/math_number_theory.md")),
        Topic("logical_reasoning.md", "Logical Reasoning",
              "Blood relations, seating arrangements, syllogisms, series and puzzle-based reasoning.",
              ("aptitude_reasoning/quantitative.md", "aptitude_reasoning/verbal_ability.md",
               "resume_interview/puzzles_brainteasers.md")),
        Topic("verbal_ability.md", "Verbal Ability",
              "Reading comprehension, grammar, sentence correction, synonyms and antonyms for placement tests.",
              ("aptitude_reasoning/quantitative.md", "aptitude_reasoning/logical_reasoning.md")),
    ],
    "version_control": [
        Topic("git.md", "Git and Version Control",
              "Core git commands, branching strategies, pull requests, code reviews and resolving conflicts.",
              ("cloud_devops/ci_cd.md", "projects/deploying_projects.md",
               "projects/project_architecture.md")),
    ],
}

SECTION_LABELS: dict[str, str] = {
    "dsa": "Data Structures & Algorithms",
    "system_design": "System Design",
    "oop": "Object-Oriented Programming",
    "databases_sql": "Databases & SQL",
    "core_cs": "Core Computer Science",
    "web_development": "Web Development",
    "cloud_devops": "Cloud & DevOps",
    "projects": "Projects",
    "resume_interview": "Resume & Interview Prep",
    "aptitude_reasoning": "Aptitude & Reasoning",
    "version_control": "Version Control",
}


def all_topics() -> list[tuple[str, Topic]]:
    """Every (section, topic) pair in canonical order."""
    return [
        (section, topic)
        for section, topics in SECTIONS.items()
        for topic in topics
    ]


def resolve(query: str) -> list[tuple[str, Topic]]:
    """Resolve a user-supplied topic string to (section, topic) pairs.

    Accepted forms: 'arrays', 'dsa/arrays', 'dsa/arrays.md', or a whole
    section such as 'dsa'.
    """
    q = query.strip().lower().rstrip("/")
    if "/" in q:
        section, name = q.split("/", 1)
        name = name.removesuffix(".md")
        if section in SECTIONS:
            matches = [t for t in SECTIONS[section] if t.filename == name + ".md"]
            return [(section, matches[0])] if matches else []
        return []
    if q in SECTIONS:
        return [(q, t) for t in SECTIONS[q]]
    for section, topics in SECTIONS.items():
        for t in topics:
            if t.filename == q or Path(t.filename).stem == q:
                return [(section, t)]
    return []


def topics_for_existing_notes(notes_dir: Path) -> list[tuple[str, Topic]]:
    """Return topics whose notes already exist on disk (used by `update`)."""
    existing: list[tuple[str, Topic]] = []
    for section, topics in SECTIONS.items():
        for t in topics:
            if (notes_dir / section / t.filename).exists():
                existing.append((section, t))
    return existing
