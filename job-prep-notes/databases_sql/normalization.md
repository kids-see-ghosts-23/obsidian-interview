# Normalization

## Table of Contents

- [Core concepts](#core-concepts)
- [The normal forms](#the-normal-forms)
- [The classic 2NF walkthrough](#the-classic-2nf-walkthrough)
- [The 3NF to BCNF distinction](#the-3nf-to-bcnf-distinction)
- [Denormalization](#denormalization)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Normalization questions test whether you understand schema design principles - and interviewers at 15-20 LPA companies love the 1NF to BCNF ladder plus the denormalization counterpoint. Think of it as decluttering a spreadsheet: you split one messy sheet into several clean ones so a fact lives in exactly one place, and changing it once changes it everywhere.

## Core concepts

Normalization removes redundancy and anomalies by organizing data into related tables. Redundancy causes three **update anomalies**: insertion (can't store a fact without another), deletion (deleting one fact loses another), and update (changing a fact requires many rows).

Key vocabulary: **functional dependency** (A -> B: A determines B), **candidate key**, **primary key**, **foreign key**.

## The normal forms

- **1NF**: atomic values, no repeating groups (each cell holds one value; no comma-separated lists).
- **2NF**: 1NF + no partial dependency - every non-key attribute depends on the whole composite key.
- **3NF**: 2NF + no transitive dependency - non-key attributes do not depend on other non-key attributes.
- **BCNF**: every determinant is a candidate key. Stronger than 3NF; resolves remaining anomalies (e.g., overlapping candidate keys).

```text
Problem: (StudentID, CourseID) -> StudentName, CourseName
  StudentName depends on StudentID only        -> partial dependency (2NF violation)
  CourseName depends on CourseID only          -> partial dependency (2NF violation)
Fix: split into Students, Courses, Enrollments tables.
```

## The classic 2NF walkthrough

One table `Enrollment(StudentID, CourseID, StudentName, CourseName)` stores both student facts and course facts mixed with the enrollment fact. Because the key is composite (StudentID + CourseID), StudentName depends only on part of the key — a partial dependency.

Fix: three tables — `Students(StudentID, StudentName)`, `Courses(CourseID, CourseName)`, and `Enrollments(StudentID, CourseID)` with both as foreign keys. Now updating a student's name touches exactly one row, and the [joins](joins.md) that recombine this data are cheap and correct.

## The 3NF to BCNF distinction

3NF allows a non-key attribute to determine another non-key attribute only if... actually, the cleanest statement: 3NF removes transitive dependencies (A -> B -> C means C depends on the key only through B), while BCNF goes further and demands every determinant be a candidate key. The classic BCNF example has overlapping candidate keys: `(student, subject)` and `(student, teacher)` where teacher -> subject. It satisfies 3NF but violates BCNF.

## Denormalization

- Denormalization reintroduces redundancy deliberately to speed up reads (fewer joins, faster queries) - the standard trade at scale.
- Techniques: precomputed summary columns, materialized views, caching, storing denormalized documents (NoSQL style).
- Rule: normalize for correctness and writes; denormalize (or cache) for read-heavy paths, and keep the source of truth normalized.

## Common Interview Questions

- Normalize this table to 3NF (the classic exercise).
- What is a functional dependency?
- 3NF vs BCNF - difference and example.
- When would you denormalize?
- What anomalies does normalization prevent?

## Common mistakes beginners make

- Fixing 1NF/2NF issues in the wrong order (you must satisfy each lower form first).
- Thinking 3NF and BCNF are the same (BCNF is stricter).
- Over-normalizing every schema, then complaining about slow joins (denormalize deliberately).
- Ignoring the anomalies story — interviewers love insertion/deletion/update named by name.
- Forgetting that NULL and default handling changes when you split tables.

## Quick revision summary

- 1NF: atomic cells. 2NF: no partial deps on composite keys. 3NF: no transitive deps. BCNF: every determinant is a candidate key.
- Anomalies: insertion, deletion, update — all caused by redundancy.
- Normalize for writes/correctness; denormalize + cache for hot reads.
- Schema design connects to [joins](joins.md), [aggregations](group_by_aggregations.md), and index choices in [DBMS internals](../core_cs/dbms_internals.md).

## Tips and Edge Cases

- Practice normalizing one messy table (orders with product names embedded) to 3NF on paper before interviews.
- State anomalies by name (insertion, deletion, update) - it shows precision.
- BCNF example to remember: a table with overlapping candidate keys (e.g., (student, subject) and (student, teacher) both keys).
- In system design, schema sketches should be at least 3NF, then denormalize the hot read paths explicitly.
- The SQL/NoSQL trade-off is the practical extension — see [SQL vs NoSQL](sql_vs_nosql.md).

## Further Reading

- [Database Normalization - Wikipedia](https://en.wikipedia.org/wiki/Database_normalization) - All normal forms with examples.
- [Normal Forms in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/normal-forms-in-dbms/) - Ladder explained.
- [Functional Dependency - Wikipedia](https://en.wikipedia.org/wiki/Functional_dependency) - Formal foundation.
- [Denormalization - Wikipedia](https://en.wikipedia.org/wiki/Denormalization) - When and why.

## Related Topics

- [joins.md](joins.md)
- [group_by_aggregations.md](group_by_aggregations.md)
- [sql_vs_nosql.md](sql_vs_nosql.md)
- [dbms_internals.md](../core_cs/dbms_internals.md)
- [project_architecture.md](../projects/project_architecture.md)
- [project_based_design.md](../system_design/project_based_design.md)

*Generated by job-prep-cli on 2026-08-05.*
