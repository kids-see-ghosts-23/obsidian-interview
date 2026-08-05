# DBMS Internals

DBMS internals questions separate strong 15-20 LPA candidates: B+ trees, indexing, concurrency control, two-phase locking and write-ahead logging. Interviewers probe how databases actually work under the hood.

## Storage and indexing

- **B+ tree**: the default index structure. All keys in internal nodes, all data in leaf nodes, leaves linked for range scans; fan-out keeps height at 3-4 levels even for millions of rows.
- **Hash index**: O(1) equality lookups, no range scans - used where equality dominates.
- **Primary vs secondary index**: primary organizes the table (clustered), secondary points to rows.
- **Composite indexes**: leftmost-prefix rule - a query can use the index if it covers a prefix of the indexed columns.
- **Covering index**: includes all columns a query needs - no table lookup at all.
- When an index hurts: writes get slower (index maintenance), storage grows.

## Query execution basics

- **EXPLAIN/EXECUTION PLAN**: seq scan vs index scan vs index-only scan; optimizer chooses by statistics.
- Why queries go slow: missing index (seq scan), functions on indexed columns, `LIKE '%x'`, cardinality misestimation.

## Concurrency control

- **Locks**: shared (S) and exclusive (X); lock compatibility; two-phase locking.
- **Two-Phase Locking (2PL)**: growing phase (acquire), shrinking phase (release). Strict 2PL (release at commit) gives recoverability - this is what databases use.
- **MVCC**: readers see snapshots, writers create new versions - read/write don't block each other; the basis of Postgres and InnoDB isolation.
- **Dirty read / non-repeatable read / phantom** arise when locks or snapshots are too weak - see transactions_isolation.md.

## Write-Ahead Logging (WAL)

- Before any page is modified, the change is appended to the log; the log must reach stable storage before the transaction commits.
- Recovery: replay the log (redo committed) and undo uncommitted - guarantees durability + atomicity after a crash.
- Group commit batches fsyncs for throughput; that is why durable commits are slower than pure memory writes.

## Reader-writer problem

Classic synchronization issue in the DB context: multiple readers allowed, writers need exclusivity.

- Reader-preference: readers never wait - writers starve.
- Writer-preference: new readers wait if a writer is queued.
- Databases solve it with MVCC: readers never block writers at all - snapshots.

## Common interview questions

- Why do databases use B+ trees instead of BSTs or hash tables? (Disk IO: fan-out and range scans.)
- Explain two-phase locking and what it guarantees.
- How does MVCC differ from lock-based concurrency?
- What is WAL and why does it matter? (Durability/atomicity after crash)
- Why is my query with `WHERE lower(name) = 'x'` slow? (Function breaks index usage)
- What is a covering index?

## Tips and edge cases

- Link DBMS internals to interview questions you already know: B+ tree answers "why range scans", WAL answers "durability", MVCC answers "isolation".
- Mention the leftmost-prefix rule and covering indexes - both are frequent practical questions.
- Be ready to draw a B+ tree with fan-out 3 and explain why height stays tiny.
- Name real systems: Postgres/MySQL InnoDB use B+ trees and MVCC; Cassandra uses LSM trees (write-optimized).

## Further Reading

- [Database System Concepts - CMU 15-445](https://15445.courses.cs.cmu.edu/fall2023/) - The canonical DB internals course.
- [B+ Tree - Wikipedia](https://en.wikipedia.org/wiki/B%2B_tree) - Structure and operations.
- [Two-Phase Locking - Wikipedia](https://en.wikipedia.org/wiki/Two-phase_locking) - Protocol detail.
- [Write-Ahead Logging - PostgreSQL Docs](https://www.postgresql.org/docs/current/wal-intro.html) - How WAL works in practice.
