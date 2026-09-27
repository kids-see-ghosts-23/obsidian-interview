---
share_link: https://share.note.sx/ceqpr2v1#Ue+G/1bGOGJbI5djdUWfcS8iFalCrZhqL/MhI9U8S2U
share_updated: 2026-09-16T10:46:20+05:30
---

# Short Notes

Concise revision notes compiled from the PDFs in `pdfs(short)` — Computer Networks, DBMS, OOP, and Operating Systems.

---

# 1. Computer Networks

## Network Basics
- **Network types (by area):** PAN (Bluetooth, personal range) → LAN (home/office/building) → MAN (city, e.g., cable TV) → WAN (country/continent; the Internet is the largest WAN) → GAN (global, satellites).
- **Node:** any communicating device (PC, printer, server, modem). **Link:** the connection (wired/wireless + protocols) between two nodes.
- **VPN:** private WAN built over the public internet via a secure encrypted tunnel. Types: **Access VPN** (remote mobile users), **Site-to-Site VPN** — Intranet VPN (connects offices) and Extranet VPN (connects suppliers/customers/partners). Cheaper than dedicated WAN, encrypts traffic, hides identity.

## Network Topologies
| Topology | Key points |
|---|---|
| **Bus** | All nodes on one central cable; cheap; main cable failure kills whole network |
| **Star** | All nodes connect to a central node; robust, easy troubleshooting; central node failure = network failure; most common (home/office) |
| **Ring** | Each node connects to exactly 2 others; one node failure can break the ring; rare, costly |
| **Mesh** | Node connects to many nodes; very robust; expensive, hard to manage |
| **Tree** | Star networks joined by a bus; main bus failure damages all |
| **Hybrid** | Combination of topologies; mixes strengths, cancels drawbacks |

## IPv4
- 32-bit address, 4 octets of 8 bits (0–255 each). Classes by first octet:
  - **A:** 0.0.0.0 – 127.255.255.255 (large networks)
  - **B:** 128.0.0.0 – 191.255.255.255 (medium)
  - **C:** 192.0.0.0 – 223.255.255.255 (LAN)
  - **D:** 224.0.0.0 – 239.255.255.255 (multicasting)
  - **E:** 240.0.0.0 – 255.255.255.254 (R&D, reserved)
- **Private IPs:** 10.x.x.x (A), 172.16–31.x.x (B), 192.168.x.x (C) — non-routable.
- **Special:** 127.x.x.x = loopback (network testing).

## OSI vs TCP/IP
| OSI (7 layers) | TCP/IP (4 layers) |
|---|---|
| Physical (bits), Data Link (frames), Network (packets), Transport (segments), Session, Presentation, Application | Link, Internet, Transport, Application |
| Fixed boundaries, vertical approach, low reliability | Flexible, no strict boundaries, horizontal approach, high reliability |

- Order to remember: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way.

## Protocols & Ports
| Protocol | Purpose | Default port |
|---|---|---|
| HTTP | Web transfer, stateless, over TCP | 80 |
| HTTPS | HTTP + SSL/TLS encryption | 443 |
| SMTP | Sending email (End-to-End + Store-and-Forward) | 25 |
| DNS | Translates domain names → IPs | 53 |
| DHCP | Auto-assigns IP/subnet/DNS config | 67 |
| ICMP | Error reporting & diagnostics (ping) | 7 (echo) |
| FTP | File transfer | 21 (control) — PDF says 27 |
| ARP | IP address → MAC address resolution | — |

- **TCP:** connection-oriented, 3-way handshake, reliable, ordered, error-checked, heavy; used by HTTP, FTP, SMTP, HTTPS.
- **UDP:** connectionless, no handshake, fast, lightweight, unreliable; used by DNS, SNMP, RIP, TFTP, RTP.
- **MAC address:** 48/64-bit physical address embedded in NIC, data-link layer. **IP address:** logical, 4-byte (IPv4)/16-byte (IPv6), network layer.
- **Router** connects similar networks (network layer); **gateway** can connect dissimilar networks too. **Hub** = physical layer, half-duplex, collisions, dumb; **Switch** = data-link layer, full-duplex, intelligent, GBPS.
- **ipconfig** (Windows) vs **ifconfig** (Linux/Mac/UNIX) — view/configure network interfaces.
- **Firewall:** monitors and filters incoming/outgoing traffic between private network and internet.
- **Casting:** Unicast (1→1), Anycast (1→nearest of many, CDNs), Multicast (1→subset), Broadcast (1→all; ARP/DHCP use it).
- **google.com flow:** browser cache → OS cache → DNS lookup (UDP) → TCP 3-way handshake → HTTP request → server response → browser renders (+caches).

---

# 2. DBMS & SQL

## Basics
- **DBMS** = software to store/retrieve data with security; solves file-system problems: redundancy & inconsistency, difficult access, data isolation, integrity, atomicity, concurrency, security.
- **ER Model:** Entity Sets, Attributes, Relationship Sets.
  - **Strong entity** — has a primary key. **Weak entity** — no primary key; has a **discriminator** (partial key, dashed underline).
  - **Relationship degree:** Unary (1 entity set), Binary (2), Ternary (3), N-ary (n).
  - **Cardinality:** 1:1, 1:N, N:1, M:N.
  - **Attribute types:** Simple (age), Composite (name/address), Multi-valued (phone/email), Derived (age from DOB), Key (roll no).

## Constraints
- **Domain** — atomic values from attribute's domain.
- **Tuple uniqueness** — all tuples unique.
- **Key** — primary key unique & not null.
- **Entity integrity** — no primary-key attribute can be null.
- **Referential integrity** — foreign key values must exist in referenced relation or be null.

## Keys
- **Super key** — any attribute set that uniquely identifies tuples.
- **Candidate key** — minimal super key.
- **Primary key** — chosen candidate key; unique + NOT NULL.
- **Alternate key** — unused candidate keys.
- **Foreign key** — references primary key of another (referenced) relation.
- **Composite key** — primary key made of multiple attributes.
- **Unique key** — unique, non-updatable, may allow one NULL.

## Functional Dependency & Decomposition
- **X → Y:** tuples with same X value have same Y value. **Trivial** if Y ⊆ X, else **non-trivial**.
- **Decomposition** = splitting a relation into sub-relations. Must be **lossless** (join reconstructs original) and **dependency-preserving** (FDs survive).

## Normalization
| Form | Rule |
|---|---|
| **1NF** | Every cell atomic (single-valued) |
| **2NF** | 1NF + no partial dependency (part of candidate key → non-prime attribute) |
| **3NF** | 2NF + no transitive dependency (non-superkey → non-prime attribute) |
| **BCNF** | 3NF + for every non-trivial FD A→B, A is a super key |

## Transactions & ACID
- **Transaction** = single logical unit of work (Read/Write ops).
- **States:** Active → Partially Committed → Committed (or Failed → Aborted) → Terminated.
- **ACID:**
  - **Atomicity** — all or nothing.
  - **Consistency** — DB consistent before/after.
  - **Isolation** — concurrent executions = serial execution result.
  - **Durability** — committed changes persist even after failure.

## Schedules & Serializability
- **Serial** — one at a time; always consistent/recoverable. **Non-serial** — interleaved; may be inconsistent.
- **Serializable** — non-serial but equivalent to some serial schedule. Types: **Conflict** (swap non-conflicting ops to get serial) and **View** serializability.
- **Irrecoverable** — dirty read + commits before the writer. **Recoverable** — commit delayed till writer commits/rolls back.
- **Cascading** — one failure forces many rollbacks; **Cascadeless** — no reading uncommitted data; **Strict** — no read OR write until writer finishes.

## Relational Algebra
- **Basic:** σ selection (rows), π projection (columns), × cross product, ∪ union, − minus, ρ rename.
- **Extended:** ∩ intersection, ⋈ joins (conditional, equi, natural), outer joins (left/right/full fill unmatched with NULL), ÷ division (tuples in A related to *every* tuple in B).

## Indexing & Trees
- **Primary index** — on ordered primary-key file; block accesses ≈ log₂Bᵢ + 1.
- **Clustering index** — on non-key ordered field. **Secondary index** — extra access path.
- **B-tree** — keys + data pointers at every level; order P → internal nodes have ⌈P/2⌉–P children, ⌈P/2⌉–1 to P–1 keys.
- **B+ tree** — records only in leaves; shallower ⇒ faster search; non-leaf order > leaf order.

## SQL Command Families
- **DDL:** CREATE, ALTER, DROP, TRUNCATE, RENAME
- **DML:** SELECT, INSERT, UPDATE, DELETE, MERGE (upsert)
- **DCL:** GRANT, REVOKE
- **TCL:** COMMIT, ROLLBACK, SAVEPOINT

## SQL Quick Syntax
```sql
SELECT DISTINCT column FROM table WHERE condition
ORDER BY column ASC|DESC;

SELECT * FROM t WHERE a IN (1,2,3) AND b BETWEEN 10 AND 20
AND c LIKE 'a_%o';   -- % = many chars, _ = one char

SELECT col, COUNT(*) FROM t GROUP BY col HAVING COUNT(*) > 5;

SELECT * FROM t1 INNER|LEFT|RIGHT|FULL JOIN t2 ON t1.k = t2.k;

-- NULL: use IS NULL / IS NOT NULL, never =
-- TOP n (SQL Server) / LIMIT n (MySQL) / FETCH FIRST n ROWS ONLY (Oracle)
-- UNION removes duplicates; UNION ALL keeps them
-- DELETE removes rows (structure intact); TRUNCATE removes all + deallocates space
```

---

# 3. Object Oriented Programming (C++)

## Core Pillars
- **Class** — user-defined type; logical blueprint, no memory until instantiated.
- **Object** — run-time instance of a class; `new` allocates on heap (address in stack), without `new` object sits on stack.
- **Encapsulation** — data + functions in one unit; private attributes + public getters/setters → data hiding.
- **Abstraction** — expose essential features, hide unnecessary details.
- **Inheritance** — derived class reuses/extends base class. Types: **Single, Multiple** (2+ bases), **Hierarchical** (many children, one base), **Multilevel** (chain), **Hybrid** (mix).
- **Polymorphism** — one interface, many forms:
  - **Compile-time (static):** function overloading (same name, different params/return), operator overloading.
  - **Runtime (dynamic):** function overriding via `virtual` functions — call resolved at runtime based on the object a base pointer points to.

## Constructors & Destructors
- **Constructor** — same name as class, auto-invoked at object creation. Types: default, parameterized, **copy** (`go(go &i)`).
- **Destructor** — `~ClassName()`, auto-invoked at object destruction, only one per class. Constructed in order, destructed in reverse.
- **`this` pointer** — refers to current instance (`this->data = x`).

## Special Members
- **Friend function** — non-member that can access private/protected members; must be listed in class; takes objects as args; accesses members via object (`k.a * k.b`).
- **Virtual function** — base-class function redefined in derived; runtime binding through base pointer. **Cannot be static**; class can have virtual destructor but **no virtual constructor**.
- **Pure virtual** — `virtual void show() = 0;` no body, placeholder; a class with one is an **abstract class** (can't instantiate).
- **Aggregation** — HAS-A relationship; one class holds a reference to another.

## Access Specifiers
| Specifier | Inside class | Derived class | Outside |
|---|---|---|---|
| private | ✔ | ✘ | ✘ |
| protected | ✔ | ✔ | ✘ |
| public | ✔ | ✔ | ✔ |

## Misc
- **Namespaces** — avoid name conflicts; `namespace Add { ... }` accessed as `Add::add()`.
- `delete` frees one object; `delete[]` frees an array.
- **Overloading** = static binding (same method, different args); **Overriding** = dynamic binding (same signature, base ↔ child).
- Virtual inheritance → only one copy of a base shared across the hierarchy (solves diamond problem).

## OOP Basics — Quick-fire (general, language-agnostic)
- **4 Pillars:** Encapsulation (bundle + hide data), Abstraction (hide implementation, show behavior), Inheritance (reuse parent code), Polymorphism (one interface, many forms).
- **Abstract class vs Interface:**
  - Abstract class — *what an object IS*; can have state (fields) + implemented + abstract methods; single inheritance only.
  - Interface — *what an object CAN DO*; pure contract (no state); a class can implement many.
- **Association vs Aggregation vs Composition** (HAS-A relationships):
  - Association — general "uses/knows" relation.
  - Aggregation — weak HAS-A; child can exist without parent (Department *has* Professors).
  - Composition — strong HAS-A; child dies with parent (House *has* Rooms).
- **Overloading vs Overriding:** overloading = same name, different signatures, compile-time; overriding = same signature, parent↔child, runtime.
- **Shallow vs Deep copy:** shallow copies references (both objects share inner objects); deep copies the whole object graph.
- **Coupling & Cohesion:** low coupling (classes independent) + high cohesion (class does one job well) = good design.
- **SOLID Principles:**
  - **S**ingle Responsibility — one class, one reason to change.
  - **O**pen/Closed — open for extension, closed for modification.
  - **L**iskov Substitution — child class must be usable wherever parent is expected.
  - **I**nterface Segregation — many small interfaces > one fat interface.
  - **D**ependency Inversion — depend on abstractions, not concrete classes.
- **Diamond problem:** class inherits from two classes that share a common base → ambiguity; solved by virtual inheritance (C++) / default methods rules (Java 8+) / interfaces only (Python MRO).
- **Static vs dynamic binding:** static resolved at compile time (overloading, private/static/final methods); dynamic at runtime (overriding via vtable).

---

# 4. Operating Systems

## OS Types
- **Batch** — similar jobs queued; executed one after another.
- **Multiprogramming** — CPU switches to another job when current waits (e.g., on I/O); CPU never idle.
- **Multitasking** — multiprogramming + fast switching; user can interact with each program.
- **Time sharing** — interactive, user instructions via keyboard, OS responds.
- **Real time** — dedicated systems with strict deadlines.

## Processes & Threads
- **Process** = program in execution; represented by **PCB**.
- **Times:** Completion (CT), Arrival (AT), Burst (BT)
  - **TAT = CT − AT**
  - **WT = TAT − BT**
- **Thread** = lightweight process; basic unit of CPU utilization. Own: PC, registers, stack. Shares with sibling threads: code, data, files, signals.
- **fork():** n fork calls → **2ⁿ − 1** child processes. User threads (user-implemented) vs Kernel threads (OS-implemented).

## CPU Scheduling
| Algorithm | Idea |
|---|---|
| FCFS | By arrival order |
| SJF | Shortest burst first |
| SRTF | Preemptive SJF (shortest remaining time) |
| Round Robin | Fixed time slice, cyclic |
| Priority (non-preemptive) | Highest priority first; tie → arrival order |
| HRRN | (WT + BT)/BT highest; avoids starvation |
| MLQ | Separate queues per priority; top queue drains first |
| MLFQ | Processes move between queues based on CPU usage |

## Critical Section & Synchronization
- **Critical section** — code touching shared variables. Solution must satisfy:
  1. **Mutual exclusion** — only one process inside at a time
  2. **Progress** — selection can't be postponed indefinitely
  3. **Bounded waiting** — limit on how often others jump the queue
- **Race condition** — output depends on access order.
- **Semaphore** — integer lock; **binary** (0/1, mutex) vs **counting** (unrestricted range). **Mutex** = mutual exclusion key for producer/consumer style access.

## Deadlock
- All 4 necessary conditions must hold: **Mutual exclusion, Hold & wait, No preemption, Circular wait**.
- **Handling:** prevention/avoidance (**Banker's algorithm**), detection & recovery, or ignore (ostrich — Windows & UNIX approach).

## Memory Management
- **Overlays** — keep only needed instructions in memory. **Swapping** — swap out time-slice-expired processes.
- **Allocation:** Fixed vs Variable partitions; variable: **First fit** (first hole that fits), **Best fit** (smallest adequate hole), **Worst fit** (largest hole). Best fit ≠ always best results.
- **Paging** — fixed-size frames (physical) = pages (logical); removes external fragmentation. **Segmentation** — user-view variable-size segments.
- **Page fault** — interrupt when a page isn't in physical memory.

## Page Replacement
| Algorithm | Notes |
|---|---|
| FIFO | Replace oldest page; suffers **Belady's anomaly** (more frames can mean *more* faults) |
| Optimal | Replace page not used for longest future time; benchmark only, not implementable |
| LRU | Replace least recently used; practical approximation of optimal |

## Disk Scheduling
- **Seek time** (move arm to track) + **Rotational latency** (sector under head) + **Transfer time** = **Disk access time**.
- Algorithms: **FCFS**, **SSTF** (shortest seek first), **SCAN** (elevator — go to end, reverse), **C-SCAN** (circular scan — jump back to start), **LOOK** (SCAN but reverse at last request), **C-LOOK** (C-SCAN but jump from last request).

## Key Terms
- **Monolithic kernel** — everything in one executable; **Microkernel** — minimal services in kernel; **Macro kernel** — mix of both.
- **Re-entrancy** — one code copy shared by many users; code can't modify itself, per-user local data.
- **Demand paging** — load/swap pages only when needed.
- **Virtual memory** — execute processes bigger than physical memory.
- **RAID** — redundant array of independent disks, 7 levels.
- **Logical address** — generated by CPU; **Physical address** — seen by memory unit.
- **Fragmentation** — internal (fixed-size allocations) vs external (variable-size).
- **Spooling** — queue I/O jobs (e.g., printer) on disk.
- **Starvation** — process waits indefinitely for resources; **Aging** — technique to prevent it.
- **Thrashing** — CPU spends more time swapping pages than executing.
- Multithreading benefits: responsiveness, resource sharing, economy, multiprocessing utilization.

---

# 5. System Design Basics
- **Scalability** — handle more load. **Vertical scaling** (bigger machine: simple, but a hard limit + single point of failure) vs **Horizontal scaling** (more machines: near-limitless, but needs load balancing + handles failure).
- **Latency vs Throughput** — latency = time for one request; throughput = requests/sec handled.
- **Availability vs Consistency:**
  - **CAP theorem** — under a network partition you pick: **CP** (consistent, e.g., banking) or **AP** (available, e.g., social feeds). Never both + partition tolerance.
  - Strong / eventual consistency trade-off.
- **Redundancy & Replication** — duplicate components/data so failure of one doesn't kill the system; improves availability and read throughput.

## Key Building Blocks
- **Load Balancer** — distributes traffic across servers (Round Robin, least connections, IP hash). Sits at L4 (transport) or L7 (application).
- **Caching** — keep hot data in fast storage. Layers: browser → CDN → app cache (Redis/Memcached) → DB cache. Strategies: cache-aside (most common), write-through, write-behind. **Evictions:** LRU/LFU. Watch for: cache stampede, invalidation, TTLs.
- **CDN** — geographically distributed servers serving static content from the edge; cuts latency and origin load.
- **Databases — SQL vs NoSQL:**
  - SQL (Postgres/MySQL) — structured schema, ACID, joins, complex queries.
  - NoSQL — document (MongoDB), key-value (Redis/DynamoDB), wide-column (Cassandra), graph (Neo4j); scales horizontally, flexible schema, eventual consistency.
- **Database scaling:**
  - **Replication** — leader-follower (reads scale, failover); multi-leader; leaderless.
  - **Sharding/Partitioning** — split data across machines by key (user_id, hash, range); removes hotspots; makes cross-shard queries/joins painful.
  - **Indexing** — speeds up reads, slows writes (see DBMS notes above).
  - **Denormalization** — duplicate data to avoid joins; read-heavy systems.
- **Message Queues (Kafka/RabbitMQ/SQS)** — async decoupling between services; absorbs traffic spikes; enables retries. **Push vs pull** consumers. Trade-off: added complexity + eventual consistency.
- **API design:** REST (resource-based, stateless, HTTP verbs) vs gRPC (binary proto, fast, internal services) vs GraphQL (client picks fields, single endpoint). Idempotency for safe retries; pagination for lists; rate limiting (token bucket / leaky bucket).
- **Proxy types:** forward proxy (sits in front of clients), reverse proxy (Nginx — in front of servers: TLS, compression, rate limiting, routing).
- **DNS round-robin, health checks, heartbeats** — basic failover machinery.

## Consistent Hashing (classic interview topic)
- Naive `hash(key) % N` breaks when N changes (almost all keys remap).
- Hash both keys **and servers** onto a ring; each key goes to the next server clockwise. Adding/removing a server moves only **~1/N** of keys.
- **Virtual nodes** — each physical server appears many times on the ring → smoother distribution, handles heterogeneous machines. Used by DynamoDB, Cassandra.

## Storage, Blob & Misc
- **Blob storage** (S3) — unstructured objects (images, videos); metadata in a DB, objects in blob store.
- **UUID vs auto-increment ID:** UUID needs no coordination (good for sharding) but is big/unordered (bad for B-tree locality); auto-increment needs a central authority.
- **Watch/Long-polling vs WebSockets:** client-pull (polling → long-poll) vs server-push (WebSockets — full duplex, needs sticky connections/LB support).
- **Distributed transactions:** 2-phase commit (blocking, heavy) vs **Saga** (sequence of local transactions + compensating actions) — prefer sagas in microservices.
- **Monitoring:** logs → metrics → traces (observability trio); alerting on SLIs/SLOs.

## Back-of-Envelope Numbers (memorize roughly)
| Operation | Latency |
|---|---|
| RAM access | ~100 ns |
| SSD read | ~100 µs |
| Network (same DC) | ~0.5 ms |
| Cross-continent RTT | ~150 ms |
| HDD seek | ~10 ms |

- 1 day ≈ 86,400 s ≈ 10⁵ s → 100 req/s ≈ 8.6M req/day.
- Quick capacity recipe: QPS estimate → peak ×3 → storage/day → 5-year storage → memory for cache (80/20 rule: cache ~20% of daily reads).
