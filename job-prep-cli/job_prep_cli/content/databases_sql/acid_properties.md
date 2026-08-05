# ACID Properties

ACID is the contract that makes relational databases trustworthy, and it anchors transaction questions at every 15-20 LPA company. Interviewers ask for definitions, examples, and how databases enforce each letter.

## The four properties

- **Atomicity**: a transaction is all-or-nothing. If any statement fails, the whole transaction rolls back. Enforced via undo logs / rollback segments.
- **Consistency**: a transaction moves the database from one valid state to another - constraints, triggers, foreign keys hold before and after. (Note: this is DB consistency, different from CAP's consistency.)
- **Isolation**: concurrent transactions do not interfere; each sees a consistent view per the isolation level.
- **Durability**: once committed, changes survive crashes - enforced via write-ahead logging (WAL): the commit record hits disk before the transaction is acknowledged.

## How databases enforce ACID

- **Atomicity + Durability**: write-ahead log (redo/undo). State first, data later.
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

A money transfer is the canonical example: partial transfer (debit without credit) must be impossible.

## ACID vs the real world

- ACID is expensive at scale: locks and logging limit write throughput.
- NoSQL systems relax ACID (BASE: Basically Available, Soft state, Eventually consistent) to scale horizontally - see cap_theorem.md and sql_vs_nosql.md.
- Distributed transactions use two-phase commit (2PC) to preserve atomicity across nodes - at a coordination cost.

## Common interview questions

- Explain each ACID property with a real example.
- How does a database guarantee durability? (WAL)
- What happens if the system crashes mid-transaction? (Undo/redo recovery)
- ACID vs BASE - when is each appropriate?
- How does MVCC provide isolation without blocking readers?

## Tips and edge cases

- Give one concrete scenario per property (money transfer for atomicity, power cut for durability).
- Be precise: consistency in ACID is not the same as consistency in CAP - saying so directly is a strong signal.
- Mention WAL and MVCC by name - they are the "how" that separates 15-20 LPA answers.
- Know your DB: Postgres default isolation is Read Committed with MVCC; MySQL InnoDB uses REPEATABLE READ by default.

## Further Reading

- [ACID - Wikipedia](https://en.wikipedia.org/wiki/ACID) - Formal definitions and examples.
- [ACID Properties in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/acid-properties-in-dbms/) - Interview-focused explainer.
- [Write-Ahead Logging - PostgreSQL Docs](https://www.postgresql.org/docs/current/wal-intro.html) - How durability is achieved.
- [MVCC - Wikipedia](https://en.wikipedia.org/wiki/Multiversion_concurrency_control) - Isolation without read blocking.
