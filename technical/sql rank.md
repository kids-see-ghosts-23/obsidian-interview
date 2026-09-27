# Ranking Problems — The One Template That Solves 90% of Them

> Every ranking question is: **"number the rows inside each group, then filter on that number."**
> If you memorize ONE skeleton, you can solve second-highest, top-N-per-group, latest-per-user, Nth-highest — all of them.

---

## The 3 functions (memorize this difference table)

| Function | Ties share the number? | Gaps after ties? | Example (salaries: 100, 90, 90, 80) | Use it when... |
|---|---|---|---|---|
| `ROW_NUMBER()` | No — every row unique | n/a | 1, 2, 3, 4 | You need **exactly one row** per group (latest order per customer, top 1 per dept) |
| `RANK()` | Yes | Yes — skips | 1, 2, 2, 4 | True **position** (leaderboard: "3rd place" is impossible with 2 people tied for 2nd) |
| `DENSE_RANK()` | Yes | No — no skips | 1, 2, 2, 3 | **Top N with ties included** (top 3 depts even if 4 depts tie at #3) |

**Memory hook:** "RANK leaves **gaps**, DENSE_RANK is **dense** (no gaps), ROW_NUMBER doesn't care about ties at all."

---

## The universal template

```sql
SELECT <cols>
FROM (
  SELECT <cols>,
         DENSE_RANK() OVER (PARTITION BY <group_col> ORDER BY <sort_col> DESC) AS rnk
  FROM <table>
) t
WHERE rnk <= N;      -- or rnk = N for "the Nth one"
```

**Fill in 3 blanks, and the question is done:**

1. **`PARTITION BY`** — what is "per ___"? *Per department → PARTITION BY department.* No group in the question → **drop PARTITION BY** (whole table is one group).
2. **`ORDER BY`** — what defines "best/top/highest/latest"? Highest salary → `salary DESC`. Earliest date → `date ASC`.
3. **Which function** — from the table above.

---

## The 5 classic questions, all the same skeleton

### 1. Second-highest salary (no group)
```sql
SELECT DISTINCT salary
FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 2;
```
**Why DENSE_RANK + DISTINCT?** Two people earning 100 shouldn't make 90 the "3rd" salary. `DENSE_RANK` gives 90 rank 2; `DISTINCT` collapses the tie at rank 2 to one row.

### 2. Top 3 highest-paid per department (the #1 asked one)
```sql
SELECT department, name, salary
FROM (
  SELECT department, name, salary,
         DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk <= 3;
```
**Why DENSE_RANK not ROW_NUMBER?** If 2 people tie for 3rd, ROW_NUMBER would cut one of them. DENSE_RANK keeps both.

### 3. Latest order for each customer (exactly one row each)
```sql
SELECT customer_id, order_id, order_date
FROM (
  SELECT customer_id, order_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
  FROM orders
) t
WHERE rn = 1;
```
**Why ROW_NUMBER?** You want *one* order per customer — unique numbering is exactly what you need.

### 4. Nth-highest salary (generalize #1)
```sql
SELECT DISTINCT salary
FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 5;   -- 5th highest
```

### 5. Employees above their department average (rank vs aggregate — don't mix them up)
```sql
SELECT name, salary, department
FROM (
  SELECT name, salary, department,
         AVG(salary) OVER (PARTITION BY department) AS dept_avg
  FROM employees
) t
WHERE salary > dept_avg;
```
This isn't a rank, but it's the same shape: **aggregate inside the window, filter outside.**

---

## 30-second decision checklist (say this out loud during the interview)

> "First, what's the **group** — that goes in PARTITION BY. Second, what makes something 'top' — that's the ORDER BY. Third, do ties need to **share a rank** (RANK/DENSE_RANK) or do I need **exactly one row** (ROW_NUMBER)? Then I wrap it in a subquery and filter on the rank column."

Interviewers grade the **narrated reasoning**, not just the final SQL — walk through these three decisions as you write.

---

## If they say "no window functions" (rare, but know it)

Second-highest without a window:
```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```
Top-3-per-dept without a window (correlated count): for each employee, count how many people in the same dept earn more — keep those with fewer than 3:
```sql
SELECT e.name, e.salary, e.department
FROM employees e
WHERE (
  SELECT COUNT(DISTINCT e2.salary)
  FROM employees e2
  WHERE e2.department = e.department AND e2.salary > e.salary
) < 3;
```

---

## Watch-out traps

- **Forgetting DISTINCT** on "Nth highest salary" when ties exist → you'll get duplicate rows.
- **Using ROW_NUMBER for "top N with ties"** → you silently drop a tied row.
- **PARTITION BY on the wrong column** → ranks computed per dept instead of globally (or vice versa).
- **Filtering on rnk inside the inner query** → window functions can't be used in WHERE in the same SELECT. That's *why* the subquery wrapper exists — always filter outside.
- **ORDER BY direction** — highest = DESC, lowest/earliest = ASC. Sounds obvious, easy to flip under pressure.