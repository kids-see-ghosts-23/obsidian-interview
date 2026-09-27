---
share_link: https://share.note.sx/gg45issk#FuBx6fLQO40LTxDD1i7NrgBb1x31cBlGPAg1cLQ+vYw
share_updated: 2026-09-04T00:25:25+05:30
---
# SQL & DBMS — First-Person Answers

> You already have the reference in `oa.md`. This file is the *spoken* answers + the queries you're most likely to be asked to write. When asked to write a query, **talk through it out loud** — the interviewer grades your reasoning, not just the answer.

---

## Concept Questions

## Q: Explain the different joins.

"All joins combine two tables using a key. **INNER JOIN** returns only rows with a match on both sides. **LEFT JOIN** returns every row from the left table, with matches from the right, or NULLs where there's no match. **RIGHT JOIN** is the mirror image. **FULL OUTER JOIN** returns everything from both sides, NULL where either side lacks a match. I use LEFT JOIN most in practice, when I want all of a base table — say, all customers — even if some have no orders."

## Q: GROUP BY vs HAVING vs WHERE — what's the difference?

"WHERE filters rows *before* grouping — conditions on individual rows. GROUP BY groups rows and lets me aggregate — counts, sums, averages per group. HAVING filters the *groups after* aggregation — conditions on aggregate values. So: 'WHERE status = active' first, then group, then 'HAVING COUNT(*) > 10' to keep only busy departments. WHERE can't use aggregates; HAVING can."

## Q: What is the difference between RANK, DENSE_RANK, and ROW_NUMBER?

"All three are window functions that number rows within a partition. **ROW_NUMBER** gives each row a unique sequential number, even for ties. **RANK** gives the same number to ties and then skips — 1, 2, 2, 4. **DENSE_RANK** gives ties the same number but doesn't skip — 1, 2, 2, 3. I'd use RANK when I want a true 'position' like top-3 with ties, and ROW_NUMBER when I need a unique row identifier, like picking one row per customer."

## Q: What is an index? When would you add one?

"An index is a data structure — usually a B-tree — that lets the database find rows without scanning the whole table, like a book's index. Reads get much faster, but writes get slower and storage grows, because the index must be maintained. I'd index columns used heavily in WHERE, JOIN, and ORDER BY with high selectivity. I wouldn't index small tables, low-selectivity columns like a boolean, or write-heavy tables."

## Q: What are ACID properties?

"Atomicity — a transaction is all-or-nothing; if any step fails, everything rolls back. Consistency — the database moves from one valid state to another, constraints always hold. Isolation — concurrent transactions don't interfere, as if they ran one after another. Durability — once committed, changes survive a crash. These matter for anything with money or critical records, and they're why transactional databases beat loose alternatives for correctness."

## Q: Primary key vs foreign key?

"A primary key uniquely identifies each row in its table — not null, unique, one per table. A foreign key references the primary key of another table, enforcing referential integrity — you can't have an order pointing at a nonexistent customer. That link is what makes relational data trustworthy."

## Q: What is normalization?

"Normalization removes redundancy to prevent update anomalies. 1NF: atomic values, no repeating groups. 2NF: 1NF plus no partial dependency on a composite key. 3NF: 2NF plus no transitive dependency — non-key attributes depend only on the key. In practice I design to 3NF for operational databases, and I'd denormalize selectively — like adding precomputed aggregates — for analytics speed."

## Q: What is the difference between WHERE and HAVING with an example?

"WHERE filters rows before grouping. Example: SELECT department, COUNT(*) FROM employees WHERE salary > 50000 GROUP BY department — counts only high earners per department. HAVING filters groups: add HAVING COUNT(*) > 5 to keep only departments with more than 5 high earners."

---

## Query Questions (practice writing + narrating these)

## Q: Write a query for the second-highest salary.

```sql
-- Option 1: offset
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;

-- Option 2: window function (handles ties, more readable intent)
SELECT DISTINCT salary
FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) ranked
WHERE rnk = 2;
```

**Narration:** "First I sort salaries descending and skip the top one. Using DISTINCT handles multiple people earning the top salary. With the window version, DENSE_RANK gives ties the same rank without gaps, so rank 2 is the true second-highest salary."

## Q: Find employees earning more than their department's average.

```sql
SELECT e.name, e.salary, e.department
FROM employees e
INNER JOIN (
  SELECT department, AVG(salary) AS avg_salary
  FROM employees
  GROUP BY department
) d ON e.department = d.department
WHERE e.salary > d.avg_salary;
```

**Narration:** "I compute each department's average in a subquery, join it back on department, and filter to employees above it. A window-function alternative: AVG(salary) OVER (PARTITION BY department) avoids the join entirely."

## Q: Get the top 3 highest-paid employees per department.

```sql
SELECT department, name, salary
FROM (
  SELECT department, name, salary,
         DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
  FROM employees
) ranked
WHERE rnk <= 3;
```

## Q: Find departments with no employees (show which join).

```sql
SELECT d.name
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.id
WHERE e.id IS NULL;
```

**Narration:** "LEFT JOIN keeps all departments; unmatched ones have NULL employee id — those are the empty departments."

## Q: Compute a running total of sales.

```sql
SELECT sale_date, amount,
       SUM(amount) OVER (ORDER BY sale_date) AS running_total
FROM sales;
```

## Q: Duplicate detection — list customers with duplicate emails.

```sql
SELECT email, COUNT(*) AS cnt
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;
```

---

## DBMS Quick Bits

- **Views:** virtual tables from a query — encapsulate complex logic, restrict access to columns. Example: a `high_earners` view hides raw salary columns from junior users.
- **Stored procedures:** reusable SQL logic on the server — faster for repeated complex operations, centralizes business rules.
- **Clustered vs non-clustered index:** clustered determines physical row order (one per table, usually the PK); non-clustered is a separate structure pointing to rows (many allowed).
- **SQL vs NoSQL (have this ready — you list both on your resume):** "SQL is relational — schemas, joins, ACID — great for structured business data and analytics. NoSQL like MongoDB is schema-flexible and scales horizontally, great for fast-changing documents — which is why I used Firestore for ClubVerse's real-time features. In a ZS analytics context, most client work is SQL-based, but I'm comfortable with both."