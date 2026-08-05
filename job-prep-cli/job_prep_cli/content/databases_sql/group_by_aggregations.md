# GROUP BY and Aggregations

Aggregation queries - GROUP BY, HAVING and window functions - are the backbone of analytics questions in 15-20 LPA interviews. Interviewers test whether you can move from "filter rows" to "compute over groups".

## Aggregates and GROUP BY

- Aggregate functions: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. They collapse many rows into one.
- `GROUP BY <cols>` buckets rows by those columns; every selected column must be grouped or aggregated.
- `HAVING` filters groups after aggregation; `WHERE` filters rows before grouping.

```sql
SELECT department, COUNT(*) AS employees, AVG(salary) AS avg_salary
FROM employees
WHERE status = 'active'
GROUP BY department
HAVING COUNT(*) > 10
ORDER BY avg_salary DESC;
```

- `COUNT(*)` counts rows; `COUNT(col)` counts non-NULL values; `COUNT(DISTINCT col)` counts distinct non-NULL.
- `NULL` is excluded from aggregates (a classic trap: `AVG` ignores NULLs).

## Window functions (the 15-20 LPA differentiator)

Window functions compute over a frame of rows while keeping all rows - no collapsing:

```sql
SELECT name, department, salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank,
       SUM(salary) OVER (PARTITION BY department) AS dept_total
FROM employees;
```

- `ROW_NUMBER()` - unique rank; `RANK()` - gaps on ties; `DENSE_RANK()` - no gaps.
- `LAG`/`LEAD` - previous/next row; `FIRST_VALUE`/`LAST_VALUE` - frame boundaries.
- `SUM(...) OVER (ORDER BY ...)` - running total (cumulative).
- `PARTITION BY` = grouping for the window; `ORDER BY` = ordering inside the window.

## Common interview questions

- Second highest salary - `DENSE_RANK` + filter, or `OFFSET 1 LIMIT 1`.
- Department-wise average salary and count.
- Top 3 products by revenue per category (window function).
- Cumulative sales over time (running total).
- Employees above their department average (window function + outer query).
- Find duplicate emails - `GROUP BY ... HAVING COUNT(*) > 1`.

## Tips and edge cases

- Distinguish `WHERE` (pre-group) vs `HAVING` (post-group) without hesitation.
- `SELECT` order of execution: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT. State it when asked.
- Window functions run after GROUP BY/HAVING; you cannot use them in WHERE.
- Always handle ties when the question implies ranking.

## Further Reading

- [Aggregate Functions - PostgreSQL Docs](https://www.postgresql.org/docs/current/tutorial-agg.html) - GROUP BY and HAVING.
- [SQL GROUP BY - W3Schools](https://www.w3schools.com/sql/sql_groupby.asp) - Interactive examples.
- [Window Functions - PostgreSQL Docs](https://www.postgresql.org/docs/current/tutorial-window.html) - The definitive window function tutorial.
- [Window Functions - Mode SQL Tutorial](https://mode.com/sql-tutorial/sql-window-functions/) - Ranking and running totals explained.
