# SQL Joins

Joins are the most tested SQL concept in 15-20 LPA interviews at product companies. Expect a write-the-query question and a "how does the database actually join" follow-up. Master both the syntax and the algorithms.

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

## Join algorithms (how databases do it)

- **Nested loop join**: for each row in the outer table, scan the inner. O(n*m); fine for small inputs.
- **Hash join**: build a hash table on the smaller table, probe with the larger - O(n + m), the default for equi-joins in Postgres.
- **Merge join**: sort both inputs by the join key, then merge - great for already-sorted or indexed data.
- Indexes turn nested loops into index lookups; the optimizer chooses the plan - mention "EXPLAIN" to analyze it.

## Common interview questions

- Employees whose manager earns less than them (self join).
- Customers who never ordered (left join + NULL check).
- Second-highest salary per department (join + window function).
- Rows in A but not in B (LEFT JOIN ... WHERE B.id IS NULL, or NOT IN/NOT EXISTS).
- Department with the highest average salary.

```sql
-- Rows in employees but not in payroll
SELECT e.*
FROM employees e
LEFT JOIN payroll p ON e.id = p.emp_id
WHERE p.emp_id IS NULL;
```

## Tips and edge cases

- Always qualify columns (`e.name`, not `name`) to avoid ambiguity.
- Watch for fan-out: a join multiplies rows when the right side has duplicates - count the expected rows.
- `ON` vs `WHERE`: for LEFT JOINs, filters on the right table in `WHERE` turn it back into an INNER JOIN - put them in `ON`.
- For "not in B" prefer `NOT EXISTS` over `NOT IN` when NULLs are possible.

## Further Reading

- [SQL JOIN - GeeksforGeeks](https://www.geeksforgeeks.org/sql-join-set-1-inner-left-right-and-full-joins/) - Syntax and diagrams.
- [Join (SQL) - Wikipedia](https://en.wikipedia.org/wiki/Join_(SQL)) - Algorithms and semantics.
- [SQL Joins - W3Schools](https://www.w3schools.com/sql/sql_join.asp) - Quick interactive reference.
- [SQL JOINs Explained - Visual](https://joins.spathon.com/) - Visual guide to every join type.
