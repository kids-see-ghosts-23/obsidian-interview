# DBMS Internals

## Table of Contents

- [Storage and indexing](#storage-and-indexing)
- [Query execution basics](#query-execution-basics)
- [Concurrency control](#concurrency-control)
- [Write-Ahead Logging (WAL)](#write-ahead-logging-wal)
- [Reader-writer problem](#reader-writer-problem)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


DBMS internals questions separate strong 15-20 LPA candidates: B+ trees, indexing, concurrency control, two-phase locking and write-ahead logging. Interviewers probe how databases actually work under the hood. Think of the database as a library: the index is the card catalog that lets you find a book without walking every shelf, the log is the librarian's notebook that records every move so nothing is lost after a power cut.

## Storage and indexing

- **B+ tree**: the default index structure. All keys in internal nodes, all data in leaf nodes, leaves linked for range scans; fan-out keeps height at 3-4 levels even for millions of rows.
- **Hash index**: O(1) equality lookups, no range scans - used where equality dominates.
- **Primary vs secondary index**: primary organizes the table (clustered), secondary points to rows.
- **Composite indexes**: leftmost-prefix rule - a query can use the index if it covers a prefix of the indexed columns.
- **Covering index**: includes all columns a query needs - no table lookup at all.
- When an index hurts: writes get slower (index maintenance), storage grows.

Why B+ tree and not a BST? A BST with millions of nodes has height ~30+; each level is a disk read (slow). A B+ tree node holds hundreds of keys (high fan-out), so height stays at 3-4 — that is 3-4 disk reads to find any row, plus free range scans via the linked leaves. This one answer ("fan-out keeps height tiny on disk") is worth its weight in gold.

## Query execution basics

- **EXPLAIN/EXECUTION PLAN**: seq scan vs index scan vs index-only scan; optimizer chooses by statistics.
- Why queries go slow: missing index (seq scan), functions on indexed columns, `LIKE '%x'`, cardinality misestimation.

The classic trap question: `WHERE lower(name) = 'x'` is slow even with an index on name because the function breaks the index — the database cannot use the B+ tree when the column is transformed. Mention functional indexes as the fix.

## Concurrency control

- **Locks**: shared (S) and exclusive (X); lock compatibility; two-phase locking.
- **Two-Phase Locking (2PL)**: growing phase (acquire), shrinking phase (release). Strict 2PL (release at commit) gives recoverability - this is what databases use.
- **MVCC**: readers see snapshots, writers create new versions - read/write don't block each other; the basis of Postgres and InnoDB isolation.
- **Dirty read / non-repeatable read / phantom** arise when locks or snapshots are too weak - see [transactions and isolation](../databases_sql/transactions_isolation.md) for the full anomaly matrix.

## Write-Ahead Logging (WAL)

- Before any page is modified, the change is appended to the log; the log must reach stable storage before the transaction commits.
- Recovery: replay the log (redo committed) and undo uncommitted - guarantees durability + atomicity after a crash.
- Group commit batches fsyncs for throughput; that is why durable commits are slower than pure memory writes.

The order matters: log first, data second. If the DB crashes after logging but before writing the data page, recovery redoes the change. If it crashes before the commit record hits the log, the transaction is undone. This single mechanism powers both [durability and atomicity](../databases_sql/acid_properties.md).

## Reader-writer problem

Classic synchronization issue in the DB context: multiple readers allowed, writers need exclusivity.

- Reader-preference: readers never wait - writers starve.
- Writer-preference: new readers wait if a writer is queued.
- Databases solve it with MVCC: readers never block writers at all - snapshots.

## Common Interview Questions

- Why do databases use B+ trees instead of BSTs or hash tables? (Disk IO: fan-out and range scans.)
- Explain two-phase locking and what it guarantees.
- How does MVCC differ from lock-based concurrency?
- What is WAL and why does it matter? (Durability/atomicity after crash)
- Why is my query with `WHERE lower(name) = 'x'` slow? (Function breaks index usage)
- What is a covering index?

## Common mistakes beginners make

- Saying B+ trees are "like BSTs but balanced" without the disk-IO fan-out story.
- Confusing the log with the data file (log is append-only, sequential).
- Claiming MVCC "removes" the need for locks (writes still need coordination).
- Forgetting the leftmost-prefix rule for composite indexes.
- Mixing up redo (replay committed) and undo (roll back uncommitted).

## Quick revision summary

- B+ tree: high fan-out, height 3-4, linked leaves for range scans.
- Indexes: covering index = no table lookup; functions on columns break index usage.
- Strict 2PL gives serializability; MVCC gives isolation without blocking readers.
- WAL: log before data; redo committed, undo uncommitted after a crash.
- Real systems: Postgres/InnoDB = B+ tree + MVCC; Cassandra = LSM (write-optimized).

## Tips and Edge Cases

- Link DBMS internals to interview questions you already know: B+ tree answers "why range scans", WAL answers "durability", MVCC answers "isolation".
- Mention the leftmost-prefix rule and covering indexes - both are frequent practical questions.
- Be ready to draw a B+ tree with fan-out 3 and explain why height stays tiny.
- Name real systems: Postgres/MySQL InnoDB use B+ trees and MVCC; Cassandra uses LSM trees (write-optimized).
- Combine with the SQL layer: index design decisions connect to [joins](../databases_sql/joins.md) and [normalization](../databases_sql/normalization.md).

## Further Reading

- [Database System Concepts - CMU 15-445](https://15445.courses.cs.cmu.edu/fall2023/) - The canonical DB internals course.
- [B+ Tree - Wikipedia](https://en.wikipedia.org/wiki/B%2B_tree) - Structure and operations.
- [Two-Phase Locking - Wikipedia](https://en.wikipedia.org/wiki/Two-phase_locking) - Protocol detail.
- [Write-Ahead Logging - PostgreSQL Docs](https://www.postgresql.org/docs/current/wal-intro.html) - How WAL works in practice.

## Related Topics

- [acid_properties.md](../databases_sql/acid_properties.md)
- [transactions_isolation.md](../databases_sql/transactions_isolation.md)
- [operating_system.md](operating_system.md)
- [cap_theorem.md](../databases_sql/cap_theorem.md)
- [joins.md](../databases_sql/joins.md)
- [normalization.md](../databases_sql/normalization.md)
- [sql_vs_nosql.md](../databases_sql/sql_vs_nosql.md)
- [binary_search.md](../dsa/binary_search.md)
- [trees.md](../dsa/trees.md)

*Generated by job-prep-cli on 2026-08-05.*
