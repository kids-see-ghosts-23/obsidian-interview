# Normalization

Normalization questions test whether you understand schema design principles - and interviewers at 15-20 LPA companies love the 1NF to BCNF ladder plus the denormalization counterpoint.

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

## Denormalization

- Denormalization reintroduces redundancy deliberately to speed up reads (fewer joins, faster queries) - the standard trade at scale.
- Techniques: precomputed summary columns, materialized views, caching, storing denormalized documents (NoSQL style).
- Rule: normalize for correctness and writes; denormalize (or cache) for read-heavy paths, and keep the source of truth normalized.

## Common interview questions

- Normalize this table to 3NF (the classic exercise).
- What is a functional dependency?
- 3NF vs BCNF - difference and example.
- When would you denormalize?
- What anomalies does normalization prevent?

## Tips and edge cases

- Practice normalizing one messy table (orders with product names embedded) to 3NF on paper before interviews.
- State anomalies by name (insertion, deletion, update) - it shows precision.
- BCNF example to remember: a table with overlapping candidate keys (e.g., (student, subject) and (student, teacher) both keys).
- In system design, schema sketches should be at least 3NF, then denormalize the hot read paths explicitly.

## Further Reading

- [Database Normalization - Wikipedia](https://en.wikipedia.org/wiki/Database_normalization) - All normal forms with examples.
- [Normal Forms in DBMS - GeeksforGeeks](https://www.geeksforgeeks.org/normal-forms-in-dbms/) - Ladder explained.
- [Functional Dependency - Wikipedia](https://en.wikipedia.org/wiki/Functional_dependency) - Formal foundation.
- [Denormalization - Wikipedia](https://en.wikipedia.org/wiki/Denormalization) - When and why.
