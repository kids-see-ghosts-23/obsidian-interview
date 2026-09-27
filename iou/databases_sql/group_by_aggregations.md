# GROUP BY and Aggregations

## Table of Contents

- [Aggregates and GROUP BY](#aggregates-and-group-by)
- [The WHERE vs HAVING trap](#the-where-vs-having-trap)
- [Window functions (the 15-20 LPA differentiator)](#window-functions-the-15-20-lpa-differentiator)
- [Running total example](#running-total-example)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Aggregation queries - GROUP BY, HAVING and window functions - are the backbone of analytics questions in 15-20 LPA interviews. Interviewers test whether you can move from "filter rows" to "compute over groups". Think of it like sorting laundry into piles (GROUP BY = pile per category) and then reporting one number per pile (SUM, COUNT, AVG).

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

Read the query left to right but execute it bottom-up: take active employees -> group by department -> keep only departments with > 10 -> pick the columns -> order by average salary.

- `COUNT(*)` counts rows; `COUNT(col)` counts non-NULL values; `COUNT(DISTINCT col)` counts distinct non-NULL.
- `NULL` is excluded from aggregates (a classic trap: `AVG` ignores NULLs).

## The WHERE vs HAVING trap

`WHERE` runs before grouping, so it can only filter raw rows. `HAVING` runs after grouping, so it can filter on aggregates. Classic mistake: `WHERE COUNT(*) > 5` — invalid, because COUNT does not exist yet. The mental check: "can I compute this per-row, or only per-group?"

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

The key difference from GROUP BY: GROUP BY collapses rows (you lose the individual rows), window functions keep every row and attach the computed value. When the question says "with each row's ..." or "rank each ...", it is a window function.

## Running total example

```sql
SELECT date, amount,
       SUM(amount) OVER (ORDER BY date) AS running_total
FROM sales;
```

Each row keeps its own amount and gets a cumulative sum up to that date — the "running total" pattern that powers cumulative sales questions.

## Common Interview Questions

- Second highest salary - `DENSE_RANK` + filter, or `OFFSET 1 LIMIT 1`.
- Department-wise average salary and count.
- Top 3 products by revenue per category (window function).
- Cumulative sales over time (running total).
- Employees above their department average (window function + outer query).
- Find duplicate emails - `GROUP BY ... HAVING COUNT(*) > 1`.
- Rows in one table not in another — combine with [joins](joins.md).

## Common mistakes beginners make

- Selecting non-grouped, non-aggregated columns in a GROUP BY query.
- Using WHERE to filter groups (should be HAVING) or HAVING to filter rows (should be WHERE).
- Assuming AVG/SUM ignore NULLs correctly without checking.
- Reaching for GROUP BY when the question needs window functions (row-level detail preserved).
- Forgetting `COUNT(DISTINCT ...)` exists for distinct counting.

## Quick revision summary

- Aggregates collapse rows; GROUP BY defines the buckets; HAVING filters buckets.
- WHERE (pre-group) vs HAVING (post-group) — never mix them up.
- Window functions keep rows: RANK/DENSE_RANK/ROW_NUMBER, LAG/LEAD, running totals.
- Execution order: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT.

## Tips and Edge Cases

- Distinguish `WHERE` (pre-group) vs `HAVING` (post-group) without hesitation.
- `SELECT` order of execution: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT. State it when asked.
- Window functions run after GROUP BY/HAVING; you cannot use them in WHERE.
- Always handle ties when the question implies ranking.
- Aggregation queries pair with [normalization](normalization.md) (well-normalized schemas make aggregates predictable) and [SQL vs NoSQL](sql_vs_nosql.md) (analytics is a SQL strength).

## Further Reading

- [Aggregate Functions - PostgreSQL Docs](https://www.postgresql.org/docs/current/tutorial-agg.html) - GROUP BY and HAVING.
- [SQL GROUP BY - W3Schools](https://www.w3schools.com/sql/sql_groupby.asp) - Interactive examples.
- [Window Functions - PostgreSQL Docs](https://www.postgresql.org/docs/current/tutorial-window.html) - The definitive window function tutorial.
- [Window Functions - Mode SQL Tutorial](https://mode.com/sql-tutorial/sql-window-functions/) - Ranking and running totals explained.

## Related Topics

- [joins.md](joins.md)
- [normalization.md](normalization.md)
- [sql_vs_nosql.md](sql_vs_nosql.md)

*Generated by job-prep-cli on 2026-08-05.*
