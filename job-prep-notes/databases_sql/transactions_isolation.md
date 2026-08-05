# Transactions and Isolation

## Table of Contents

- [Transactions](#transactions)
- [The three read anomalies](#the-three-read-anomalies)
- [Isolation levels (SQL standard)](#isolation-levels-sql-standard)
- [How isolation is implemented](#how-isolation-is-implemented)
- [The inventory race (a concrete interview scenario)](#the-inventory-race-a-concrete-interview-scenario)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Transaction isolation levels and their anomalies are a favorite deep-dive topic in 15-20 LPA interviews at Amazon, Flipkart and unicorns. The standard question: "explain isolation levels and what anomalies each prevents." Think of two cashiers working on the same ledger: without rules, one might read a half-entered entry (dirty read), see a different balance a minute later (non-repeatable read), or count different rows after a refund (phantom). Isolation levels are those rules.

## Transactions

A transaction groups multiple operations into one atomic unit (BEGIN, COMMIT, ROLLBACK). ACID properties (see [ACID properties](acid_properties.md)) govern them. The interesting problems appear when transactions run concurrently.

## The three read anomalies

- **Dirty read**: reading a value written by an uncommitted transaction, which may roll back. Like trusting a cashier who hasn't finished and might void the entry.
- **Non-repeatable read**: within one transaction, the same row reads different values because another transaction committed an update in between.
- **Phantom read**: within one transaction, the same query returns different row sets because another transaction inserted/deleted rows in between.

## Isolation levels (SQL standard)

| Level                    | Prevents dirty | Prevents non-repeatable | Prevents phantom |
| ------------------------ | -------------- | ----------------------- | ---------------- |
| Read Uncommitted         | No             | No                      | No               |
| Read Committed           | Yes            | No                      | No               |
| Repeatable Read          | Yes            | Yes                     | No*              |
| Serializable             | Yes            | Yes                     | Yes              |

- **Read Uncommitted**: reads see uncommitted data. Rarely used.
- **Read Committed**: each statement sees only committed data - default in Postgres and Oracle.
- **Repeatable Read**: the transaction sees a stable snapshot of rows it read - default in MySQL InnoDB.
- **Serializable**: strongest - transactions behave as if run one after another; uses range locks or SSI (serializable snapshot isolation).

*MySQL's InnoDB at REPEATABLE READ actually prevents phantoms for its snapshot reads via MVCC + gap locks.

## How isolation is implemented

- **Pessimistic**: locking - shared (S) locks for reads, exclusive (X) locks for writes; lock until commit. See [DBMS internals](../core_cs/dbms_internals.md).
- **Optimistic**: MVCC - readers never block writers; the database keeps multiple versions of rows and readers see a snapshot (Postgres uses this even at Read Committed, snapshot per statement).

```sql
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT balance FROM accounts WHERE id = 1;   -- reads snapshot
UPDATE accounts SET balance = balance + 100 WHERE id = 1;
COMMIT;
```

## The inventory race (a concrete interview scenario)

Two users buy the last item with count = 1. At READ COMMITTED, both reads might see 1, both decrement, and you oversell. At SERIALIZABLE (or SELECT ... FOR UPDATE at lower levels), the second transaction blocks until the first commits, then sees count = 0. This is the classic "which isolation level and why" answer: pick the lowest level that prevents your specific anomaly.

## Common Interview Questions

- Explain the four isolation levels with the anomalies each prevents.
- What is a dirty read? Give an example.
- Read Committed vs Repeatable Read - what is the difference?
- How does MVCC provide repeatable reads?
- Your system has a race on an inventory count - which isolation level and why?

## Common mistakes beginners make

- Mixing up non-repeatable read (row value changes) with phantom read (row set changes) — a row value vs a set of rows.
- Claiming SERIALIZABLE means "no concurrency" (it serializes the effect, not the execution).
- Forgetting the defaults: Postgres = Read Committed, MySQL = Repeatable Read.
- Treating MVCC as "no locks at all" (write-write conflicts still need coordination).
- Answering "which level?" with the strongest one instead of "the lowest that prevents my anomaly".

## Quick revision summary

- Dirty = uncommitted data; non-repeatable = row changed; phantom = rows added/removed.
- Matrix: RC fixes dirty; RR fixes non-repeatable; Serializable fixes phantom.
- Defaults: Postgres RC, MySQL RR (with MVCC + gap locks preventing phantoms there).
- Pessimistic = locks; optimistic = MVCC snapshots; pick the lowest level that suffices.

## Tips and Edge Cases

- Memorize the anomaly matrix - it is the highest-leverage table in this topic.
- Use concrete examples (bank balance, inventory count) for each anomaly.
- Note the default isolation levels of Postgres (Read Committed) and MySQL (Repeatable Read).
- Mention that higher isolation = lower concurrency, and the answer is usually "the lowest level that prevents your specific anomaly".

## Further Reading

- [Transaction Isolation - PostgreSQL Docs](https://www.postgresql.org/docs/current/transaction-iso.html) - Authoritative with anomaly examples.
- [Isolation (Database Systems) - Wikipedia](https://en.wikipedia.org/wiki/Isolation_(database_systems)) - The anomaly matrix.
- [Transaction Isolation Levels - GeeksforGeeks](https://www.geeksforgeeks.org/transaction-isolation-levels-dbms/) - Interview explainer.
- [SQL Standard Isolation Levels - Microsoft](https://learn.microsoft.com/en-us/sql/odbc/reference/develop-app/transaction-isolation-levels) - Vendor-neutral table.

## Related Topics

- [acid_properties.md](acid_properties.md)
- [dbms_internals.md](../core_cs/dbms_internals.md)
- [cap_theorem.md](cap_theorem.md)
- [operating_system.md](../core_cs/operating_system.md)

*Generated by job-prep-cli on 2026-08-05.*
