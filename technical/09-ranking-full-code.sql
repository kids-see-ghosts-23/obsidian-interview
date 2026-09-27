-- ============================================================
-- RANKING PROBLEMS — FULL RUNNABLE CHEAT SHEET (SQLite/MySQL/Postgres)
-- Copy the whole file into an online SQL editor and run it.
-- Every classic ranking question + answer is below.
-- ============================================================

-- ---------- 1. Setup: sample data ----------
CREATE TABLE employees (
  id INT,
  name VARCHAR(50),
  department VARCHAR(50),
  salary INT
);

INSERT INTO employees VALUES
  (1, 'Alice',   'Engg',   100),
  (2, 'Bob',     'Engg',    90),
  (3, 'Carol',   'Engg',    90),   -- ties with Bob
  (4, 'Dave',    'Engg',    80),
  (5, 'Eve',     'Sales',  120),
  (6, 'Frank',   'Sales',  110),
  (7, 'Grace',   'Sales',  110),   -- ties with Frank
  (8, 'Heidi',   'HR',      95);

-- ---------- 2. See the difference between the 3 functions ----------
SELECT name, department, salary,
       ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS row_num,
       RANK()       OVER (PARTITION BY department ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dense_rnk
FROM employees
ORDER BY department, salary DESC;
-- Engg:  Alice(100): 1,1,1 | Bob(90): 2,2,2 | Carol(90): 3,2,2 | Dave(80): 4,4,3

-- ---------- 3. Second-highest salary overall (no group -> no PARTITION BY) ----------
SELECT DISTINCT salary
FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 2;
-- -> 110 (not affected by Alice's single 100 at top, ties handled)

-- ---------- 4. Nth-highest salary (change rnk = 5 for 5th) ----------
SELECT DISTINCT salary
FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk = 3;
-- -> 95

-- ---------- 5. Top 3 highest-paid per department ----------
SELECT department, name, salary
FROM (
  SELECT department, name, salary,
         DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk <= 3
ORDER BY department, rnk;

-- ---------- 6. Top 1 per department (highest paid in each dept) ----------
SELECT department, name, salary
FROM (
  SELECT department, name, salary,
         ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rn
  FROM employees
) t
WHERE rn = 1;

-- ---------- 7. Latest order per customer (exactly one row each) ----------
-- (create a quick orders table to see it)
CREATE TABLE orders (customer_id INT, order_id INT, order_date DATE);
INSERT INTO orders VALUES
  (1, 101, '2026-01-01'), (1, 102, '2026-02-15'), (2, 103, '2026-03-01');

SELECT customer_id, order_id, order_date
FROM (
  SELECT customer_id, order_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
  FROM orders
) t
WHERE rn = 1;

-- ---------- 8. Running total of salary per department ----------
SELECT name, department, salary,
       SUM(salary) OVER (PARTITION BY department ORDER BY salary DESC) AS dept_running
FROM employees;

-- ---------- 9. Employees above their department average ----------
SELECT name, department, salary
FROM (
  SELECT name, department, salary,
         AVG(salary) OVER (PARTITION BY department) AS dept_avg
  FROM employees
) t
WHERE salary > dept_avg;

-- ---------- 10. No window functions fallback: 2nd highest ----------
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- ---------- 11. No window functions: top 3 per dept (correlated count) ----------
SELECT e.name, e.department, e.salary
FROM employees e
WHERE (
  SELECT COUNT(DISTINCT e2.salary)
  FROM employees e2
  WHERE e2.department = e.department AND e2.salary > e.salary
) < 3
ORDER BY e.department, e.salary DESC;