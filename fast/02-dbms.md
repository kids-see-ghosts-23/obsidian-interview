# DBMS — Complete Interview Guide

> Covers everything from SQL basics to advanced topics like transactions, indexing, and normalization. Every concept includes examples and common interview questions.

---

## Table of Contents
1. [Database Fundamentals](#1-database-fundamentals)
2. [SQL Basics](#2-sql-basics)
3. [SQL Joins](#3-sql-joins)
4. [Aggregate Functions & Grouping](#4-aggregate-functions--grouping)
5. [Subqueries](#5-subqueries)
6. [Normalization](#6-normalization)
7. [Indexing](#7-indexing)
8. [Transactions & ACID](#8-transactions--acid)
9. [Concurrency Control](#9-concurrency-control)
10. [SQL vs NoSQL](#10-sql-vs-nosql)
11. [Advanced Topics](#11-advanced-topics)
12. [Top 30 Interview Questions & Answers](#12-top-30-interview-questions)

---

## 1. Database Fundamentals

### What is a Database?
An organized collection of structured data stored electronically. Think of it as a digital filing system.

### DBMS (Database Management System)
Software that interacts with users, applications, and the database itself to capture and analyze data.
- **Examples:** MySQL, PostgreSQL, Oracle, MongoDB, Redis

### Relational Database (RDBMS)
Data is stored in **tables** (relations) with rows (tuples) and columns (attributes). Tables can be linked via **keys**.

```
Table: Students                    Table: Courses
+----+-------+------+             +----+----------+--------+
| id | name  | dept |             | id | title    | credits|
+----+-------+------+             +----+----------+--------+
| 1  | Karan | CS   |             | 1  | DSA      | 4      |
| 2  | Rahul | EE   |             | 2  | DBMS     | 3      |
| 3  | Priya | CS   |             | 3  | OS       | 4      |
+----+-------+------+             +----+----------+--------+
```

### Schema vs Instance
- **Schema:** The structure/blueprint (table definitions, data types, constraints). Changes rarely.
- **Instance:** The actual data at a particular moment. Changes with every INSERT/UPDATE/DELETE.

### Keys:
```
Super Key     → Any set of columns that uniquely identifies a row
Candidate Key → Minimal super key (no redundant columns)
Primary Key   → Chosen candidate key (unique, not null)
Foreign Key   → Column in one table that references primary key of another table
Composite Key → Primary key made of multiple columns
Unique Key    → Like primary key but allows NULL values
```

### Example:
```sql
CREATE TABLE Students (
    student_id INT PRIMARY KEY,          -- Primary Key
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,           -- Unique Key
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)  -- Foreign Key
);
```

### Relational Model Concepts:
```
Relation    = Table
Tuple       = Row
Attribute   = Column
Domain      = Set of allowed values for a column
Cardinality = Number of rows
Degree      = Number of columns
```

---

## 2. SQL Basics

### DDL (Data Definition Language) — Structure
```sql
CREATE TABLE Students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT CHECK (age >= 18),
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE Students ADD COLUMN phone VARCHAR(15);
ALTER TABLE Students DROP COLUMN phone;
ALTER TABLE Students MODIFY COLUMN name VARCHAR(200);
RENAME TABLE Students TO Learners;

DROP TABLE Students;  -- deletes structure + data
TRUNCATE TABLE Students;  -- deletes all data, keeps structure (faster than DELETE)
```

### DML (Data Manipulation Language):
```sql
-- INSERT
INSERT INTO Students (name, email, dept_id) VALUES ('Karan', 'karan@mail.com', 1);
INSERT INTO Students (name, email, dept_id) VALUES 
    ('Rahul', 'rahul@mail.com', 2),
    ('Priya', 'priya@mail.com', 1);

-- UPDATE
UPDATE Students SET email = 'new@mail.com' WHERE student_id = 1;
UPDATE Students SET dept_id = 1 WHERE dept_id = 2;  -- update multiple rows

-- DELETE
DELETE FROM Students WHERE student_id = 1;
DELETE FROM Students;  -- deletes ALL rows (but structure remains)
```

### DQL (Data Query Language):
```sql
SELECT * FROM Students;
SELECT name, email FROM Students WHERE dept_id = 1;
SELECT DISTINCT dept_id FROM Students;  -- remove duplicates
SELECT name FROM Students ORDER BY name ASC;
SELECT name FROM Students ORDER BY name DESC;
SELECT * FROM Students LIMIT 5;  -- first 5 rows
SELECT * FROM Students LIMIT 5 OFFSET 10;  -- skip 10, take 5 (pagination)
```

### DCL (Data Control Language):
```sql
GRANT SELECT, INSERT ON Students TO 'user'@'localhost';
REVOKE INSERT ON Students FROM 'user'@'localhost';
```

### TCL (Transaction Control Language):
```sql
BEGIN TRANSACTION;
UPDATE Accounts SET balance = balance - 1000 WHERE id = 1;
UPDATE Accounts SET balance = balance + 1000 WHERE id = 2;
COMMIT;  -- save changes
-- or
ROLLBACK;  -- undo changes
```

---

## 2. SQL Basics

### Data Types:
```
MySQL:
├── INT, BIGINT, SMALLINT, TINYINT
├── FLOAT, DOUBLE, DECIMAL(10,2)
├── VARCHAR(255), TEXT, MEDIUMTEXT
├── DATE, TIME, DATETIME, TIMESTAMP
├── BOOLEAN (actually TINYINT(1))
└── BLOB (binary data)

PostgreSQL (additional):
├── SERIAL (auto-increment)
├── UUID
├── JSON, JSONB
├── ARRAY
└── ENUM
```

### WHERE Clause Operators:
```sql
-- Comparison
WHERE age = 22
WHERE age != 22
WHERE age > 21
WHERE age >= 18
WHERE age < 30
WHERE age BETWEEN 18 AND 30

-- Pattern matching
WHERE name LIKE 'Karan%'    -- starts with Karan
WHERE name LIKE '%ran'      -- ends with ran
WHERE name LIKE '%ran%'     -- contains ran
WHERE name LIKE 'K_ar_'     -- K + any char + ar + any char

-- Set membership
WHERE dept_id IN (1, 2, 3)
WHERE dept_id NOT IN (1, 2)

-- NULL checks
WHERE email IS NULL
WHERE email IS NOT NULL

-- Logical operators
WHERE age > 18 AND dept_id = 1
WHERE age > 18 OR dept_id = 1
WHERE NOT (age > 18)
```

### ORDER BY:
```sql
SELECT * FROM Students ORDER BY name ASC;       -- A to Z
SELECT * FROM Students ORDER BY name DESC;      -- Z to A
SELECT * FROM Students ORDER BY dept_id, name;  -- primary: dept, secondary: name
SELECT * FROM Students ORDER BY 2 DESC;         -- order by 2nd column
```

### LIMIT / OFFSET:
```sql
-- MySQL / PostgreSQL
SELECT * FROM Students LIMIT 10;           -- first 10 rows
SELECT * FROM Students LIMIT 10 OFFSET 20; -- skip 20, take 10

-- SQL Server
SELECT TOP 10 * FROM Students;
```

---

## 3. SQL Joins

### Visual Guide:
```
Table A              Table B
+----+------+       +----+--------+
| id | name |       | id | course |
+----+------+       +----+--------+
| 1  | A    |       | 1  | DSA    |
| 2  | B    |       | 2  | DBMS   |
| 3  | C    |       | 4  | OS     |
+----+------+       +----+--------+
```

### INNER JOIN (most common):
Returns only rows that have matching values in **both** tables.
```sql
SELECT s.name, c.course
FROM Students s
INNER JOIN Enrollments e ON s.student_id = e.student_id
INNER JOIN Courses c ON e.course_id = c.course_id;
```
```
Result: Only students who are enrolled in courses
+------+--------+
| name | course |
+------+--------+
| A    | DSA    |
| B    | DBMS   |
+------+--------+
```

### LEFT JOIN (LEFT OUTER JOIN):
Returns **all rows from left table** + matching rows from right table. NULL for non-matching.
```sql
SELECT s.name, c.course
FROM Students s
LEFT JOIN Enrollments e ON s.student_id = e.student_id;
```
```
Result: All students, even those not enrolled
+------+--------+
| name | course |
+------+--------+
| A    | DSA    |
| B    | DBMS   |
| C    | NULL   |  ← not enrolled
+------+--------+
```

### RIGHT JOIN (RIGHT OUTER JOIN):
Returns **all rows from right table** + matching rows from left table.
```sql
SELECT s.name, c.course
FROM Students s
RIGHT JOIN Enrollments e ON s.student_id = e.student_id;
```

### FULL OUTER JOIN:
Returns **all rows from both tables**. NULL where no match.
```sql
SELECT s.name, c.course
FROM Students s
FULL OUTER JOIN Enrollments e ON s.student_id = e.student_id;
```
```
Result: All students and all enrollments
+------+--------+
| name | course |
+------+--------+
| A    | DSA    |
| B    | DBMS   |
| C    | NULL   |
| NULL | PHD    |  ← enrollment without student
+------+--------+
```

### CROSS JOIN:
Returns **Cartesian product** — every row from A paired with every row from B.
```sql
SELECT s.name, c.course
FROM Students s
CROSS JOIN Courses c;
-- If 3 students and 3 courses → 9 rows
```

### SELF JOIN:
Joining a table with itself.
```sql
-- Find employees and their managers
SELECT e.name AS employee, m.name AS manager
FROM Employees e
INNER JOIN Employees m ON e.manager_id = m.employee_id;
```

### NATURAL JOIN:
Joins on columns with the **same name** in both tables automatically.
```sql
SELECT * FROM Students NATURAL JOIN Departments;
-- Automatically joins on dept_id (common column name)
```

### Join Summary Table:
| Join Type | What it returns |
|-----------|----------------|
| INNER JOIN | Only matching rows from both tables |
| LEFT JOIN | All from left + matching from right |
| RIGHT JOIN | All from right + matching from left |
| FULL OUTER JOIN | All from both tables |
| CROSS JOIN | Cartesian product (every combination) |
| SELF JOIN | Table joined with itself |

### Common Join Patterns:
```sql
-- Find students not enrolled in any course
SELECT s.name
FROM Students s
LEFT JOIN Enrollments e ON s.student_id = e.student_id
WHERE e.student_id IS NULL;

-- Find courses with no students
SELECT c.course_name
FROM Courses c
LEFT JOIN Enrollments e ON c.course_id = e.course_id
WHERE e.student_id IS NULL;

-- Find students enrolled in ALL courses (division)
SELECT s.name
FROM Students s
WHERE NOT EXISTS (
    SELECT c.course_id FROM Courses c
    WHERE NOT EXISTS (
        SELECT e.course_id FROM Enrollments e
        WHERE e.student_id = s.student_id AND e.course_id = c.course_id
    )
);
```

---

## 4. Aggregate Functions & Grouping

### Aggregate Functions:
```sql
SELECT COUNT(*) FROM Students;                    -- total rows
SELECT COUNT(DISTINCT dept_id) FROM Students;     -- unique departments
SELECT AVG(age) FROM Students;                    -- average age
SELECT MAX(age), MIN(age) FROM Students;          -- max and min
SELECT SUM(balance) FROM Accounts;                -- total balance
SELECT GROUP_CONCAT(name SEPARATOR ', ') FROM Students;  -- MySQL: concatenate names
```

### GROUP BY:
```sql
-- Count students per department
SELECT dept_id, COUNT(*) as student_count
FROM Students
GROUP BY dept_id;

-- Average age per department
SELECT dept_id, AVG(age) as avg_age
FROM Students
GROUP BY dept_id;

-- Multiple groupings
SELECT dept_id, gender, COUNT(*)
FROM Students
GROUP BY dept_id, gender;
```

### HAVING (filters groups, not rows):
```sql
-- Departments with more than 5 students
SELECT dept_id, COUNT(*) as cnt
FROM Students
GROUP BY dept_id
HAVING COUNT(*) > 5;

-- Departments where average age > 22
SELECT dept_id, AVG(age) as avg_age
FROM Students
GROUP BY dept_id
HAVING AVG(age) > 22;
```

### WHERE vs HAVING:
```sql
-- WHERE filters BEFORE grouping
-- HAVING filters AFTER grouping

SELECT dept_id, COUNT(*) as cnt
FROM Students
WHERE age >= 18          -- filters individual students first
GROUP BY dept_id
HAVING COUNT(*) >= 5;    -- then filters groups
```

### ORDER BY with Aggregates:
```sql
-- Top 3 departments by student count
SELECT dept_id, COUNT(*) as cnt
FROM Students
GROUP BY dept_id
ORDER BY cnt DESC
LIMIT 3;
```

### Window Functions (Advanced — asked in product companies):
```sql
-- Rank students within each department by age
SELECT name, dept_id, age,
    RANK() OVER (PARTITION BY dept_id ORDER BY age DESC) as rank,
    ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY age DESC) as row_num,
    DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY age DESC) as dense_rank
FROM Students;

-- Running total
SELECT name, balance,
    SUM(balance) OVER (ORDER BY student_id) as running_total
FROM Accounts;

-- Difference from department average
SELECT name, dept_id, age,
    age - AVG(age) OVER (PARTITION BY dept_id) as diff_from_avg
FROM Students;
```

**RANK vs DENSE_RANK vs ROW_NUMBER:**
```
Values: 100, 90, 90, 80

RANK:        1, 2,  2,  4  (skips 3 — gap after tie)
DENSE_RANK:  1, 2,  2,  3  (no gap)
ROW_NUMBER:  1, 2,  3,  4  (always unique)
```

---

## 5. Subqueries

### Types:

#### Scalar Subquery (returns single value):
```sql
SELECT name, age
FROM Students
WHERE age > (SELECT AVG(age) FROM Students);
```

#### Row Subquery (returns single row):
```sql
SELECT *
FROM Students
WHERE (dept_id, age) = (SELECT dept_id, age FROM Students WHERE name = 'Karan');
```

#### Table Subquery (returns multiple rows):
```sql
-- IN operator
SELECT *
FROM Students
WHERE dept_id IN (SELECT dept_id FROM Departments WHERE building = 'Main');

-- EXISTS (more efficient for large datasets)
SELECT *
FROM Students s
WHERE EXISTS (
    SELECT 1 FROM Enrollments e
    WHERE e.student_id = s.student_id
    AND e.course_id = 1
);
```

#### Correlated Subquery (references outer query):
```sql
-- Find students older than average in their department
SELECT name, dept_id, age
FROM Students s1
WHERE age > (
    SELECT AVG(age)
    FROM Students s2
    WHERE s2.dept_id = s1.dept_id  -- correlated!
);
```

#### Subquery in FROM clause (derived table):
```sql
SELECT dept_id, avg_age
FROM (
    SELECT dept_id, AVG(age) as avg_age
    FROM Students
    GROUP BY dept_id
) AS dept_averages
WHERE avg_age > 22;
```

### EXISTS vs IN:
```
EXISTS:
├── Checks if subquery returns ANY rows
├── Stops at first match (short-circuit)
├── Better when subquery result is large
└── Can reference outer query (correlated)

IN:
├── Compares value against list of results
├── Fetches ALL results first
├── Better when subquery result is small
└── Cannot reference outer query
```

---

## 6. Normalization

### What is Normalization?
Process of organizing database tables to **reduce redundancy** and **improve data integrity**. Goal: minimize duplication and dependency.

### Problems Without Normalization:
```
Unnormalized table:
+----+-------+------+----------+-------------+
| id | name  | dept | courses  | instructor  |
+----+-------+------+----------+-------------+
| 1  | Karan | CS   | DSA,OS   | Prof. A     |
| 2  | Rahul | CS   | DSA,OS   | Prof. A     |  ← repeated data!
+----+-------+------+----------+-------------+

Problems:
1. UPDATE ANOMALY: If Prof. A changes name, must update every row
2. INSERTION ANOMALY: Can't add a new course without a student
3. DELETION ANOMALY: If Karan drops all courses, we lose Prof. A's info
```

### 1NF (First Normal Form):
**Rule:** Each cell must contain a single, atomic (indivisible) value. No repeating groups.

```
❌ Violates 1NF:
+----+-------+----------+
| id | name  | courses  |
+----+-------+----------+
| 1  | Karan | DSA, OS  |  ← multiple values in one cell
+----+-------+----------+

✅ Satisfies 1NF:
+----+-------+---------+
| id | name  | course  |
+----+-------+---------+
| 1  | Karan | DSA     |
| 1  | Karan | OS      |  ← each cell has one value
+----+-------+---------+
```

### 2NF (Second Normal Form):
**Rule:** Must be in 1NF + **no partial dependencies** (every non-key column must depend on the ENTIRE primary key).

```
❌ Violates 2NF (composite key: student_id + course_id):
+------------+-----------+-------+---------+
| student_id | course_id | name  | course  |
+------------+-----------+-------+---------+
| 1          | 1         | Karan | DSA     |
+------------+-----------+-------+---------+
'name' depends only on student_id (partial dependency)
'course' depends only on course_id (partial dependency)

✅ Satisfies 2NF:
Table 1: Students(student_id, name)
Table 2: Courses(course_id, course_name)
Table 3: Enrollments(student_id, course_id)
```

### 3NF (Third Normal Form):
**Rule:** Must be in 2NF + **no transitive dependencies** (non-key column doesn't depend on another non-key column).

```
❌ Violates 3NF:
+----+-------+---------+--------+
| id | name  | dept_id | building|
+----+-------+---------+--------+
| 1  | Karan | 1       | Main   |
+----+-------+---------+--------+
'building' depends on 'dept_id', not directly on 'id'
This is: id → dept_id → building (transitive dependency)

✅ Satisfies 3NF:
Students(id, name, dept_id)
Departments(dept_id, dept_name, building)
```

### BCNF (Boyce-Codd Normal Form):
**Rule:** Must be in 3NF + **for every functional dependency X → Y, X must be a superkey**.

```
Example violation:
Table: CourseInstructor(instructor, course, department)

Functional dependencies:
- instructor → department (each instructor belongs to one dept)
- course → instructor (each course has one instructor)

But: instructor is NOT a super key (instructor alone doesn't uniquely identify a row)

BCNF violation because: instructor → department, but instructor is not a superkey
```

### Normalization Summary:
```
1NF → Atomic values (no multi-valued cells)
2NF → No partial dependencies (non-key depends on FULL primary key)
3NF → No transitive dependencies (non-key doesn't depend on other non-keys)
BCNF → Every determinant is a candidate key
```

### When to Denormalize:
Sometimes you **intentionally violate** normalization for performance:
- Read-heavy systems (data warehouses, analytics)
- When JOINs are too expensive
- Caching frequently accessed data
- When query performance matters more than storage

---

## 7. Indexing

### What is an Index?
A data structure that speeds up data retrieval at the cost of additional storage and slower writes. Think of it like a book's index — instead of reading every page, you look up the page number.

### Without Index:
```sql
SELECT * FROM Students WHERE name = 'Karan';
-- Full table scan: checks EVERY row → O(n)
```

### With Index:
```sql
CREATE INDEX idx_name ON Students(name);
SELECT * FROM Students WHERE name = 'Karan';
-- Index lookup → O(log n) for B-tree
```

### Types of Indexes:

#### B-Tree Index (default, most common):
```
Structure: Balanced tree
Best for: Range queries, equality, sorting

         [50]
        /    \
    [20,30]  [60,80]
   / | \     / | \
 [5] [25] [55] [70] [90]

Search for 25: Root → Left child → Middle child → Found! (3 steps)
For 1 million rows: ~20 steps (log₂ 1,000,000 ≈ 20)
```

#### Hash Index:
```
Structure: Hash table
Best for: Exact equality (=), NOT for range queries

hash('Karan') → bucket 7 → [Karan's data]
hash('Rahul') → bucket 3 → [Rahul's data]

Lookup: O(1) average case
But: Can't do WHERE name > 'K' (no range support)
```

#### Clustered vs Non-Clustered Index:

```
Clustered Index:
├── Determines physical order of data on disk
├── Only ONE per table (like a phone book sorted by name)
├── Table data IS the index (leaf nodes contain actual data)
└── Usually on primary key

Non-Clustered Index:
├── Separate structure from data
├── Multiple per table (up to 999 in SQL Server)
├── Leaf nodes contain pointers to actual data rows
└── Like a book's index at the back

Analogy:
- Clustered = dictionary (words are sorted, data is inline)
- Non-clustered = index at back of textbook (page numbers pointing to content)
```

#### Composite Index:
```sql
-- Index on multiple columns
CREATE INDEX idx_dept_age ON Students(dept_id, age);

-- Useful for:
SELECT * FROM Students WHERE dept_id = 1;           -- ✅ uses index
SELECT * FROM Students WHERE dept_id = 1 AND age > 20;  -- ✅ uses index
SELECT * FROM Students WHERE age > 20;               -- ❌ can't use (dept_id not specified)
```

#### Covering Index:
```sql
-- Index contains all columns needed by the query
-- Query can be answered entirely from the index (no table lookup)

CREATE INDEX idx_covering ON Students(dept_id, age, name);

SELECT name FROM Students WHERE dept_id = 1;
-- ✅ "covering" — index has dept_id (for WHERE) and name (for SELECT)
```

### When to Use Indexes:
```
✅ Use indexes when:
├── Column is frequently used in WHERE clauses
├── Column is used in JOIN conditions
├── Column is used in ORDER BY / GROUP BY
├── Table is large (millions of rows)
└── Read-heavy workload

❌ Don't use indexes when:
├── Table is small (< 1000 rows)
├── Column has low cardinality (few unique values, e.g., gender)
├── Write-heavy workload (indexes slow down INSERT/UPDATE/DELETE)
├── Column is rarely used in queries
└── You need to index every column (waste of space)
```

### Index Interview Questions:
- **Q: Why not index every column?**
  Each index consumes storage, slows down writes (every INSERT must update all indexes), and the query optimizer might not even use all indexes.

- **Q: What is the time complexity of B-tree lookup?**
  O(log n). For 1 million rows: ~20 comparisons. For 1 billion: ~30 comparisons.

- **Q: When does the database NOT use an index?**
  When scanning the full table is faster (small table), when the query returns a large percentage of rows, or when the index isn't selective enough.

---

## 8. Transactions & ACID

### What is a Transaction?
A sequence of operations performed as a single logical unit of work. Either ALL operations succeed, or NONE of them do.

```sql
BEGIN TRANSACTION;
    UPDATE Accounts SET balance = balance - 1000 WHERE id = 1;
    UPDATE Accounts SET balance = balance + 1000 WHERE id = 2;
COMMIT;
```

### ACID Properties:

#### A — Atomicity
"All or nothing." Either all operations in the transaction complete, or none of them do.

```
Transaction: Transfer $1000 from Account A to Account B
Step 1: Debit A by $1000
Step 2: Credit B by $1000

If Step 2 fails → Step 1 is rolled back
Database is never in an inconsistent state
```

#### C — Consistency
The database moves from one **valid state** to another. All constraints, rules, and triggers are satisfied.

```
Before: A = $5000, B = $3000 (total = $8000)
After:  A = $4000, B = $4000 (total = $8000)  ← still consistent
Money isn't created or destroyed — just transferred
```

#### I — Isolation
Concurrent transactions don't interfere with each other. Each transaction appears to run in isolation.

```
Transaction 1: Read A's balance ($5000)
Transaction 2: A spends $1000, A's balance = $4000
Transaction 1: Still sees $5000 (isolation level determines this)
```

#### D — Durability
Once committed, data survives system failures (power loss, crashes). Stored in non-volatile memory (disk, WAL).

```
COMMIT → data is written to disk (Write-Ahead Logging)
Even if server crashes immediately after COMMIT, data is safe
```

### Transaction States:
```
Active → Partially Committed → Committed
   ↓
Failed → Aborted (after ROLLBACK)
```

### Concurrency Problems:

#### 1. Lost Update
```
T1 reads A = 100
T2 reads A = 100
T1 writes A = 110
T2 writes A = 120  ← T1's update is LOST!
```

#### 2. Dirty Read
```
T1 reads A = 100
T1 writes A = 200
T2 reads A = 200  ← reads T1's uncommitted value
T1 ROLLBACK  ← A is back to 100
T2 used wrong value!
```

#### 3. Non-Repeatable Read
```
T1 reads A = 100
T2 updates A = 200, COMMIT
T1 reads A = 200  ← different from first read!
```

#### 4. Phantom Read
```
T1 reads all students where age > 20 → 5 rows
T2 inserts a new student (age = 25), COMMIT
T1 reads again → 6 rows!  ← phantom row appeared
```

### Isolation Levels:
```
Level                | Dirty Read | Non-Repeatable | Phantom
---------------------|-----------|----------------|--------
Read Uncommitted     | Yes       | Yes            | Yes
Read Committed       | No        | Yes            | Yes
Repeatable Read      | No        | No             | Yes
Serializable         | No        | No             | No
```

- **Read Uncommitted:** Can read uncommitted data from other transactions (fastest, least safe)
- **Read Committed:** Can only read committed data (default in most databases)
- **Repeatable Read:** Same query always returns same result within a transaction
- **Serializable:** Full isolation, transactions appear serial (slowest, safest)

---

## 9. Concurrency Control

### Locking:

#### Shared Lock (S-lock):
- Multiple transactions can **read** simultaneously
- But no transaction can **write**
- `SELECT ... LOCK IN SHARE MODE` (MySQL)

#### Exclusive Lock (X-lock):
- Only one transaction can **read or write**
- `SELECT ... FOR UPDATE` (MySQL)

```
Compatibility Matrix:
         | S-lock | X-lock
---------|--------|-------
S-lock   |  ✅    |  ❌
X-lock   |  ❌    |  ❌
```

### Two-Phase Locking (2PL):
```
Growing Phase: Transaction acquires locks (can't release any)
Shrinking Phase: Transaction releases locks (can't acquire any)

Lock point: The moment all locks are acquired (end of growing phase)
```

### Deadlock:
```
T1 locks A, waits for B
T2 locks B, waits for A
→ Both wait forever → DEADLOCK

Detection: Wait-for graph — if cycle exists, deadlock detected
Resolution: Kill one transaction (the "victim")
Prevention: Lock ordering (always lock A before B)
Timeout: If waiting too long, abort
```

### MVCC (Multi-Version Concurrency Control):
```
Used by: PostgreSQL, MySQL (InnoDB), Oracle

Each write creates a new version of the row
Readers see a consistent snapshot without blocking writers
Writers don't block readers

Example:
Row has versions: v1 (age=20), v2 (age=25)
T1 (started before update) sees v1
T2 (started after update) sees v2
Both can proceed simultaneously!
```

---

## 10. SQL vs NoSQL

### SQL (Relational):
```
Structure:  Tables with rows and columns
Schema:     Fixed schema (define before inserting)
Scaling:    Vertical (bigger server)
ACID:       Full ACID compliance
Query:      SQL language
Best for:   Complex queries, relationships, transactions
Examples:   MySQL, PostgreSQL, Oracle, SQL Server
```

### NoSQL (Non-Relational):

#### Document Store:
```
Structure:  JSON/BSON documents
Schema:     Flexible (each document can have different fields)
Best for:   Content management, user profiles
Examples:   MongoDB, CouchDB

Example document:
{
    "_id": "123",
    "name": "Karan",
    "courses": ["DSA", "DBMS"],
    "address": {
        "city": "Bangalore",
        "state": "KA"
    }
}
```

#### Key-Value Store:
```
Structure:  Key → Value pairs
Best for:   Caching, sessions, real-time data
Examples:   Redis, DynamoDB, Memcached

SET user:123 '{"name": "Karan"}'
GET user:123
```

#### Column-Family:
```
Structure:  Columns grouped into families
Best for:   Analytics, time-series data, write-heavy
Examples:   Cassandra, HBase, ScyllaDB
```

#### Graph Database:
```
Structure:  Nodes and edges (relationships)
Best for:   Social networks, recommendation engines
Examples:   Neo4j, Amazon Neptune

(Alice) --FRIEND-->(Bob) --FRIEND-->(Charlie)
```

### SQL vs NoSQL Comparison:
| Feature | SQL | NoSQL |
|---------|-----|-------|
| Schema | Fixed | Dynamic |
| Relationships | Strong (JOINs) | Weak or none |
| ACID | Yes | Eventual consistency |
| Scaling | Vertical | Horizontal |
| Query language | SQL | Varies (MongoDB uses JSON queries) |
| Best for | Complex queries, transactions | Large scale, flexible data |
| Examples | MySQL, PostgreSQL | MongoDB, Redis, Cassandra |

### When to use what:
```
Use SQL when:
├── Data has clear relationships
├── ACID compliance is critical (banking, e-commerce)
├── Complex queries with JOINs
├── Data structure is stable
└── Reporting and analytics

Use NoSQL when:
├── Data structure changes frequently
├── Need horizontal scaling (billions of rows)
├── High write throughput (logs, IoT)
├── Simple key-based lookups
└── Real-time applications (caching, sessions)
```

---

## 11. Advanced Topics

### Views:
```sql
-- Virtual table based on a query
CREATE VIEW CS_Students AS
SELECT name, age, email
FROM Students
WHERE dept_id = 1;

-- Use like a regular table
SELECT * FROM CS_Students WHERE age > 22;

-- Views don't store data (unless materialized)
-- They're saved queries that run when accessed
```

### Stored Procedures:
```sql
-- Precompiled SQL code stored in the database
DELIMITER //
CREATE PROCEDURE GetStudentsByDept(IN dept INT)
BEGIN
    SELECT * FROM Students WHERE dept_id = dept;
END //
DELIMITER ;

-- Call it
CALL GetStudentsByDept(1);
```

### Triggers:
```sql
-- Automatically execute code when a table is modified
CREATE TRIGGER after_insert_student
AFTER INSERT ON Students
FOR EACH ROW
BEGIN
    INSERT INTO AuditLog(action, student_id, timestamp)
    VALUES ('INSERT', NEW.student_id, NOW());
END;
```

### CTEs (Common Table Expressions):
```sql
-- Temporary named result set
WITH DeptStats AS (
    SELECT dept_id, COUNT(*) as cnt, AVG(age) as avg_age
    FROM Students
    GROUP BY dept_id
)
SELECT *
FROM DeptStats
WHERE cnt > 5;
```

### Query Execution Order:
```
1. FROM        (which table)
2. JOIN        (combine tables)
3. WHERE       (filter rows)
4. GROUP BY    (group rows)
5. HAVING      (filter groups)
6. SELECT      (choose columns)
7. DISTINCT    (remove duplicates)
8. ORDER BY    (sort)
9. LIMIT/OFFSET (pagination)
```

```sql
-- Example:
SELECT dept_id, COUNT(*) as cnt
FROM Students          -- 1. from Students
WHERE age > 18         -- 2. filter: age > 18
GROUP BY dept_id       -- 3. group by dept
HAVING COUNT(*) > 5    -- 4. filter groups
ORDER BY cnt DESC      -- 5. sort
LIMIT 3;               -- 6. take top 3
```

### EXPLAIN / Query Optimization:
```sql
-- See how MySQL executes a query
EXPLAIN SELECT * FROM Students WHERE name = 'Karan';

-- Shows: which indexes are used, row estimates, join types
-- Key things to look for:
-- type: ALL (bad — full scan) vs ref (good — index used)
-- rows: how many rows examined
-- Extra: "Using filesort" (bad) vs "Using index" (good — covering index)
```

---

## 12. Top 30 Interview Questions & Answers

**Q1: What is the difference between DELETE, TRUNCATE, and DROP?**
> | Feature | DELETE | TRUNCATE | DROP |
> |---------|--------|----------|------|
> | What | Removes specific rows | Removes ALL rows | Removes table entirely |
> | WHERE | ✅ Can use | ❌ Cannot | ❌ Cannot |
> | Speed | Slow (logs each row) | Fast (deallocates pages) | Fastest |
> | Rollback | ✅ Can rollback | ❌ Cannot (in most DBs) | ❌ Cannot |
> | Auto-increment | Not reset | Reset | N/A |
> | Triggers | ✅ Fires | ❌ Doesn't fire | N/A |

**Q2: What is the difference between WHERE and HAVING?**
> `WHERE` filters individual rows before grouping. `HAVING` filters groups after `GROUP BY`. You can't use aggregate functions in `WHERE` but you can in `HAVING`.

**Q3: What is a primary key vs foreign key?**
> **Primary key** uniquely identifies each row in a table (unique + not null, only one per table). **Foreign key** is a column in one table that references the primary key of another table (enforces referential integrity, can be multiple, can be null).

**Q4: What is normalization? Explain 1NF, 2NF, 3NF.**
> Normalization is organizing tables to reduce redundancy. **1NF:** atomic values, no repeating groups. **2NF:** in 1NF + no partial dependencies (non-key depends on entire primary key). **3NF:** in 2NF + no transitive dependencies (non-key doesn't depend on another non-key).

**Q5: When would you denormalize?**
> When read performance matters more than write performance: data warehouses, analytics dashboards, caching frequently accessed data, or when JOINs across many tables are too slow.

**Q6: What is an index? When should you use one?**
> An index is a data structure (usually B-tree) that speeds up data retrieval. Use on columns frequently used in WHERE, JOIN, ORDER BY. Don't use on small tables, low-cardinality columns, or write-heavy tables.

**Q7: What is the difference between clustered and non-clustered index?**
> **Clustered index** determines the physical order of data — only one per table (usually on primary key). **Non-clustered index** is a separate structure with pointers to data — multiple allowed per table. Clustered is faster for range queries; non-clustered is better for selective lookups.

**Q8: Explain ACID properties.**
> **Atomicity:** all or nothing. **Consistency:** data stays valid. **Isolation:** concurrent transactions don't interfere. **Durability:** committed data survives crashes. Together they guarantee reliable transaction processing.

**Q9: What is a deadlock? How do you prevent it?**
> Two transactions waiting for each other's locks forever. Prevention: always acquire locks in same order, use lock timeouts, minimize transaction duration, avoid user input during transactions.

**Q10: What are isolation levels?**
> Rules for how transactions see each other's changes. From least to most strict: Read Uncommitted (dirty reads possible), Read Committed (only committed data), Repeatable Read (same query → same result), Serializable (full isolation, emulates serial execution).

**Q11: What is the difference between INNER JOIN and LEFT JOIN?**
> INNER JOIN returns only rows with matches in both tables. LEFT JOIN returns all rows from the left table plus matching rows from the right (NULL for non-matches).

**Q12: What is a correlated subquery?**
> A subquery that references columns from the outer query. It executes once for each row in the outer query. Can be slow — often replaceable with JOINs.

**Q13: What is the difference between UNION and UNION ALL?**
> UNION combines results and removes duplicates (slower). UNION ALL combines results without removing duplicates (faster). Use UNION ALL unless you specifically need deduplication.

**Q14: What is a view?**
> A virtual table defined by a query. Doesn't store data — the query runs every time the view is accessed. Useful for simplifying complex queries, security (hiding columns), and abstraction.

**Q15: What is a stored procedure?**
> A precompiled collection of SQL statements stored in the database. Benefits: faster execution (precompiled), reduced network traffic, centralized logic, security.

**Q16: What is the difference between MyISAM and InnoDB?**
> | Feature | MyISAM | InnoDB |
> |---------|--------|--------|
> | ACID | No | Yes |
> | Transactions | No | Yes |
> | Row-level locking | No (table lock) | Yes |
> | Foreign keys | No | Yes |
> | Crash recovery | Poor | Good |
> | Speed | Faster for reads | Balanced |

**Q17: What is a covering index?**
> An index that contains all the columns needed by a query. The query can be answered entirely from the index without accessing the table data. Very fast.

**Q18: What is the difference between SQL and NoSQL?**
> SQL: structured tables, fixed schema, ACID, JOINs, vertical scaling. NoSQL: flexible documents/key-value, dynamic schema, eventual consistency, horizontal scaling. Use SQL for complex queries and transactions; NoSQL for scale and flexibility.

**Q19: What is MVCC?**
> Multi-Version Concurrency Control — each transaction sees a snapshot of the database at a specific point in time. Writers create new versions; readers see old versions. Allows concurrent reads and writes without blocking.

**Q20: What is the difference between CHAR and VARCHAR?**
> CHAR is fixed-length (always stores N characters, padded with spaces). VARCHAR is variable-length (stores actual characters + length byte). Use CHAR for fixed-size data (country codes), VARCHAR for variable-size (names, emails).

**Q21: What is a cursor?**
> A database object for traversing rows one at a time in a result set. Generally discouraged — set-based operations (SQL) are much faster than row-by-row processing with cursors.

**Q22: What is a composite key?**
> A primary key made of two or more columns. Used when no single column uniquely identifies a row. Example: `PRIMARY KEY (student_id, course_id)` in an Enrollments table.

**Q23: What is referential integrity?**
> The rule that foreign key values must match an existing primary key value in the referenced table (or be NULL). Prevents orphaned records. Enforced by the database via foreign key constraints.

**Q24: What is a transaction log?**
> A file that records all changes made to the database. Used for: recovery after crash (redo uncommitted changes), replication, auditing. Every INSERT/UPDATE/DELETE is logged before being applied (Write-Ahead Logging).

**Q25: What is database sharding?**
> Splitting a large database across multiple servers by a shard key. Example: users with IDs 1-1M on Server A, 1M-2M on Server B. Enables horizontal scaling but adds complexity (cross-shard queries, distributed transactions).

**Q26: What is replication?**
> Copying data from one database server to another. Types: master-slave (reads from slave, writes to master), master-master (both can read/write). Used for: high availability, read scaling, backup.

**Q27: What is the N+1 query problem?**
> Fetching 1 record then N related records individually instead of one JOIN. Example: fetch 100 students, then for each student fetch their department — 101 queries instead of 1. Fix: use JOINs or eager loading.

**Q28: What is optimistic vs pessimistic locking?**
> **Pessimistic:** acquire lock before operation, release after. Safe but slow (blocks other transactions). **Optimistic:** no lock, check for conflicts at commit time. Faster but may need retry. Use pessimistic when conflicts are frequent; optimistic when rare.

**Q29: What is the difference between INNER JOIN and WHERE clause for joining?**
> Functionally equivalent for INNER JOINs. `SELECT * FROM A, B WHERE A.id = B.id` gives same result as `SELECT * FROM A INNER JOIN B ON A.id = B.id`. But explicit JOIN syntax is preferred — clearer intent, and only way to do LEFT/RIGHT/FULL JOINs.

**Q30: How do you find duplicate records in SQL?**
```sql
-- Find duplicate emails
SELECT email, COUNT(*) as cnt
FROM Students
GROUP BY email
HAVING COUNT(*) > 1;

-- Find all rows that have duplicates
SELECT *
FROM Students
WHERE email IN (
    SELECT email FROM Students
    GROUP BY email HAVING COUNT(*) > 1
);

-- Delete duplicates (keep one)
DELETE FROM Students
WHERE id NOT IN (
    SELECT MIN(id) FROM Students
    GROUP BY email
);
```

---

## Practice SQL Queries

Try these on LeetCode SQL or HackerRank:

```sql
-- 1. Second highest salary
SELECT MAX(salary) as SecondHighestSalary
FROM Employees
WHERE salary < (SELECT MAX(salary) FROM Employees);

-- 2. Department top 3 salaries
SELECT d.name AS Department, e.name AS Employee, e.salary
FROM Employees e
JOIN Departments d ON e.departmentId = d.id
WHERE 3 > (
    SELECT COUNT(DISTINCT e2.salary)
    FROM Employees e2
    WHERE e2.departmentId = e.departmentId AND e2.salary > e.salary
);

-- 3. Consecutive numbers
SELECT DISTINCT l1.Num AS ConsecutiveNums
FROM Logs l1
JOIN Logs l2 ON l1.Id = l2.Id - 1
JOIN Logs l3 ON l1.Id = l3.Id - 2
WHERE l1.Num = l2.Num AND l2.Num = l3.Num;

-- 4. Employees earning more than their managers
SELECT e.name AS Employee
FROM Employees e
JOIN Employees m ON e.managerId = m.id
WHERE e.salary > m.salary;

-- 5. Delete duplicate emails
DELETE p1 FROM Person p1
INNER JOIN Person p2
WHERE p1.email = p2.email AND p1.id > p2.id;
```


The `DENSE_RANK()` window function is the most robust method. It correctly handles ties (duplicate salaries) by assigning the same rank to identical values without skipping numbers. 

```sql
SELECT salary 
FROM (
    SELECT salary, 
           DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
    FROM employees
) ranked_salaries
WHERE salary_rank = N; -- Replace N with your number (e.g., 3 for 3rd highest)
```


---

*This covers ~95% of DBMS questions asked in interviews. Practice writing queries by hand — interviewers often ask you to write SQL on a whiteboard or paper.*
