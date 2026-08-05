# SQL Joins

## Table of Contents

- [The join types](#the-join-types)
- [Venn diagram memory trick](#venn-diagram-memory-trick)
- [Join algorithms (how databases do it)](#join-algorithms-how-databases-do-it)
- [Common Interview Questions](#common-interview-questions)
- [The ON vs WHERE trap](#the-on-vs-where-trap)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Joins are the most tested SQL concept in 15-20 LPA interviews at product companies. Expect a write-the-query question and a "how does the database actually join" follow-up. Master both the syntax and the algorithms. Think of two guest lists: INNER keeps only people on both lists, LEFT keeps everyone from list A plus any matches from list B, and CROSS pairs every person on A with every person on B.

## The join types

- **INNER JOIN**: rows matching in both tables.
- **LEFT JOIN**: all rows from the left table + matches from the right (NULLs where no match).
- **RIGHT JOIN**: mirror of left.
- **FULL OUTER JOIN**: all rows from both sides (NULLs where missing on either side).
- **CROSS JOIN**: every row of A paired with every row of B (cartesian).
- **SELF JOIN**: a table joined to itself (employee-manager, follower graphs).

```sql
SELECT e.name, d.name AS department
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.id;
```

A mental model: INNER keeps the intersection, LEFT keeps all of A, FULL keeps everything, CROSS multiplies.

## Venn diagram memory trick

- INNER = the overlapping circle only.
- LEFT = the whole left circle (overlap filled from the right).
- FULL = both circles entirely.
- To find "rows in A but not B": LEFT JOIN + `WHERE B.id IS NULL`.

## Join algorithms (how databases do it)

- **Nested loop join**: for each row in the outer table, scan the inner. O(n*m); fine for small inputs.
- **Hash join**: build a hash table on the smaller table, probe with the larger - O(n + m), the default for equi-joins in Postgres.
- **Merge join**: sort both inputs by the join key, then merge - great for already-sorted or indexed data.
- Indexes turn nested loops into index lookups; the optimizer chooses the plan - mention "EXPLAIN" to analyze it.

The "how" behind these — B+ tree indexes that make lookups fast — lives in [DBMS internals](../core_cs/dbms_internals.md). Saying "the optimizer picks hash join because the tables are large and unsorted, and I would verify with EXPLAIN" is a 15-20 LPA level answer.

## Common Interview Questions

- Employees whose manager earns less than them (self join).
- Customers who never ordered (left join + NULL check).
- Second-highest salary per department (join + window function — see [GROUP BY and aggregations](group_by_aggregations.md)).
- Rows in A but not in B (LEFT JOIN ... WHERE B.id IS NULL, or NOT IN/NOT EXISTS).
- Department with the highest average salary.

```sql
-- Rows in employees but not in payroll
SELECT e.*
FROM employees e
LEFT JOIN payroll p ON e.id = p.emp_id
WHERE p.emp_id IS NULL;
```

## The ON vs WHERE trap

For LEFT JOINs, a filter on the right table in `WHERE` turns the join back into an INNER JOIN (the non-matching rows get filtered out). To keep all left rows while filtering, put the condition in the `ON` clause:

```sql
-- Keeps all employees, matching only active payroll rows
LEFT JOIN payroll p ON e.id = p.emp_id AND p.status = 'active'
```

This is the single most-asked join edge case — rehearse it.

## Common mistakes beginners make

- Always qualify columns (`e.name`, not `name`) to avoid ambiguity.
- Watch for fan-out: a join multiplies rows when the right side has duplicates - count the expected rows.
- `ON` vs `WHERE`: for LEFT JOINs, filters on the right table in `WHERE` turn it back into an INNER JOIN - put them in `ON`.
- For "not in B" prefer `NOT EXISTS` over `NOT IN` when NULLs are possible.
- Forgetting that `COUNT(*)` after a join counts joined rows, not left rows (use `COUNT(DISTINCT ...)` or pre-aggregate).

## Quick revision summary

- INNER = intersection; LEFT = all A; FULL = both; CROSS = cartesian; SELF = join to itself.
- Algorithms: nested loop (small), hash (default equi-join), merge (sorted).
- WHERE on right table kills LEFT JOIN semantics — use ON.
- NULL-safe "not in": NOT EXISTS beats NOT IN.

## Tips and Edge Cases

- Always qualify columns (`e.name`, not `name`) to avoid ambiguity.
- Watch for fan-out: a join multiplies rows when the right side has duplicates - count the expected rows.
- `ON` vs `WHERE`: for LEFT JOINs, filters on the right table in `WHERE` turn it back into an INNER JOIN - put them in `ON`.
- For "not in B" prefer `NOT EXISTS` over `NOT IN` when NULLs are possible.
- Joins assume a sensible schema — a well-`[normalized](normalization.md)` design keeps join keys clean.

## Further Reading

- [SQL JOIN - GeeksforGeeks](https://www.geeksforgeeks.org/sql-join-set-1-inner-left-right-and-full-joins/) - Syntax and diagrams.
- [Join (SQL) - Wikipedia](https://en.wikipedia.org/wiki/Join_(SQL)) - Algorithms and semantics.
- [SQL Joins - W3Schools](https://www.w3schools.com/sql/sql_join.asp) - Quick interactive reference.
- [SQL JOINs Explained - Visual](https://joins.spathon.com/) - Visual guide to every join type.

## Related Topics

- [group_by_aggregations.md](group_by_aggregations.md)
- [normalization.md](normalization.md)
- [sql_vs_nosql.md](sql_vs_nosql.md)
- [dbms_internals.md](../core_cs/dbms_internals.md)

*Generated by job-prep-cli on 2026-08-05.*
