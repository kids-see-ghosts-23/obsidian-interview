# ACID Properties

## Table of Contents

- [The four properties](#the-four-properties)
- [How databases enforce ACID](#how-databases-enforce-acid)
- [Transaction examples](#transaction-examples)
- [ACID vs the real world](#acid-vs-the-real-world)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


ACID is the contract that makes relational databases trustworthy, and it anchors transaction questions at every 15-20 LPA company. Interviewers ask for definitions, examples, and how databases enforce each letter. Think of ACID as a bank's rules for money: every transfer is all-or-nothing, the ledger always balances, customers don't see each other's half-finished transactions, and a power cut never erases a completed transfer.

## The four properties

- **Atomicity**: a transaction is all-or-nothing. If any statement fails, the whole transaction rolls back. Enforced via undo logs / rollback segments.
- **Consistency**: a transaction moves the database from one valid state to another - constraints, triggers, foreign keys hold before and after. (Note: this is DB consistency, different from CAP's consistency.)
- **Isolation**: concurrent transactions do not interfere; each sees a consistent view per the isolation level.
- **Durability**: once committed, changes survive crashes - enforced via write-ahead logging (WAL): the commit record hits disk before the transaction is acknowledged.

The money-transfer story covers all four in one example: debiting one account and crediting another must happen together (atomicity), balances must stay valid (consistency), concurrent withdrawals must not corrupt each other (isolation), and a committed transfer must survive a power cut (durability).

## How databases enforce ACID

- **Atomicity + Durability**: write-ahead log (redo/undo). State first, data later. The recovery mechanism is detailed in [DBMS internals](../core_cs/dbms_internals.md).
- **Isolation**: locks (shared/exclusive), multiversion concurrency control (MVCC - Postgres, MySQL InnoDB keep old row versions).
- **Consistency**: declarative constraints (UNIQUE, FOREIGN KEY, CHECK) plus application logic.

## Transaction examples

```sql
BEGIN;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;   -- both succeed together
-- ... or ROLLBACK; -- neither happens
```

A money transfer is the canonical example: partial transfer (debit without credit) must be impossible. If the second UPDATE fails, the whole transaction rolls back — the account is never left in a half-transferred state.

## ACID vs the real world

- ACID is expensive at scale: locks and logging limit write throughput.
- NoSQL systems relax ACID (BASE: Basically Available, Soft state, Eventually consistent) to scale horizontally - see [CAP theorem](cap_theorem.md) and [SQL vs NoSQL](sql_vs_nosql.md).
- Distributed transactions use two-phase commit (2PC) to preserve atomicity across nodes - at a coordination cost.

## Common Interview Questions

- Explain each ACID property with a real example.
- How does a database guarantee durability? (WAL)
- What happens if the system crashes mid-transaction? (Undo/redo recovery)
- ACID vs BASE - when is each appropriate?
- How does MVCC provide isolation without blocking readers?

## Common mistakes beginners make

- Saying ACID's consistency is the same as CAP's consistency (it is not — say so explicitly).
- Forgetting the "commit record hits disk first" detail of durability.
- Claiming isolation requires serial execution (MVCC disproves it).
- Confusing undo (atomicity) with redo (durability) in recovery.
- Describing BASE as "not ACID" without the trade-off (availability vs consistency).

## Quick revision summary

- A: all-or-nothing (undo log). C: valid states (constraints). I: no interference (locks/MVCC). D: survives crashes (WAL).
- Money transfer = the canonical example for all four.
- WAL: log before data; recovery redoes committed, undoes uncommitted.
- ACID costs write throughput; BASE trades consistency for availability at scale.

## Tips and Edge Cases

- Give one concrete scenario per property (money transfer for atomicity, power cut for durability).
- Be precise: consistency in ACID is not the same as consistency in CAP - saying so directly is a strong signal.
- Mention WAL and MVCC by name - they are the "how" that separates 15-20 LPA answers.
- Know your DB: Postgres default isolation is Read Committed with MVCC; MySQL InnoDB uses REPEATABLE READ by default.
- Isolation levels and their anomalies are the natural follow-up — see [transactions and isolation](transactions_isolation.md).

## Further Reading

- [ACID - Wikipedia](https://en.wikipedia.org/wiki/ACID) - Formal definitions and examples.
- [ACID Properties in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/acid-properties-in-dbms/) - Interview-focused explainer.
- [Write-Ahead Logging - PostgreSQL Docs](https://www.postgresql.org/docs/current/wal-intro.html) - How durability is achieved.
- [MVCC - Wikipedia](https://en.wikipedia.org/wiki/Multiversion_concurrency_control) - Isolation without read blocking.

## Related Topics

- [transactions_isolation.md](transactions_isolation.md)
- [cap_theorem.md](cap_theorem.md)
- [dbms_internals.md](../core_cs/dbms_internals.md)
- [sql_vs_nosql.md](sql_vs_nosql.md)

*Generated by job-prep-cli on 2026-08-05.*
