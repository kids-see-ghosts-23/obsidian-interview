# Transactions and Isolation

Transaction isolation levels and their anomalies are a favorite deep-dive topic in 15-20 LPA interviews at Amazon, Flipkart and unicorns. The standard question: "explain isolation levels and what anomalies each prevents."

## Transactions

A transaction groups multiple operations into one atomic unit (BEGIN, COMMIT, ROLLBACK). ACID properties (see acid_properties.md) govern them. The interesting problems appear when transactions run concurrently.

## The three read anomalies

- **Dirty read**: reading a value written by an uncommitted transaction, which may roll back.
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

- **Pessimistic**: locking - shared (S) locks for reads, exclusive (X) locks for writes; lock until commit. See dbms_internals.md.
- **Optimistic**: MVCC - readers never block writers; the database keeps multiple versions of rows and readers see a snapshot (Postgres uses this even at Read Committed, snapshot per statement).

```sql
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT balance FROM accounts WHERE id = 1;   -- reads snapshot
UPDATE accounts SET balance = balance + 100 WHERE id = 1;
COMMIT;
```

## Common interview questions

- Explain the four isolation levels with the anomalies each prevents.
- What is a dirty read? Give an example.
- Read Committed vs Repeatable Read - what is the difference?
- How does MVCC provide repeatable reads?
- Your system has a race on an inventory count - which isolation level and why?

## Tips and edge cases

- Memorize the anomaly matrix - it is the highest-leverage table in this topic.
- Use concrete examples (bank balance, inventory count) for each anomaly.
- Note the default isolation levels of Postgres (Read Committed) and MySQL (Repeatable Read).
- Mention that higher isolation = lower concurrency, and the answer is usually "the lowest level that prevents your specific anomaly".

## Further Reading

- [Transaction Isolation - PostgreSQL Docs](https://www.postgresql.org/docs/current/transaction-iso.html) - Authoritative with anomaly examples.
- [Isolation (Database Systems) - Wikipedia](https://en.wikipedia.org/wiki/Isolation_(database_systems)) - The anomaly matrix.
- [Transaction Isolation Levels - GeeksforGeeks](https://www.geeksforgeeks.org/transaction-isolation-levels-dbms/) - Interview explainer.
- [SQL Standard Isolation Levels - Microsoft](https://learn.microsoft.com/en-us/sql/odbc/reference/develop-app/transaction-isolation-levels) - Vendor-neutral table.
