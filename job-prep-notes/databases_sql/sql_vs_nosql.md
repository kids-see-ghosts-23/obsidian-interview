# SQL vs NoSQL

## Table of Contents

- [Relational (SQL)](#relational-sql)
- [NoSQL store types](#nosql-store-types)
- [The decision framework (memorize this order)](#the-decision-framework-memorize-this-order)
- [Redis, MongoDB, Cassandra quick notes](#redis-mongodb-cassandra-quick-notes)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


"SQL or NoSQL for this feature?" is a mandatory system-design question at 15-20 LPA companies. Interviewers want a decision framework, not a favorite religion - and concrete knowledge of Redis, MongoDB and Cassandra. Think of it as choosing between a structured ledger (SQL: fixed columns, strict rules, easy to audit) and a loose notebook (NoSQL: flexible notes, fast to scribble, harder to cross-check).

## Relational (SQL)

- Fixed schema (tables, columns, types), enforced with constraints.
- Joins, transactions, ACID (see [ACID properties](acid_properties.md)), rich query language, mature tooling.
- Strengths: relations and referential integrity, ad-hoc analytics, strong consistency.
- Weaknesses: vertical scaling, schema migrations are disruptive, joins get expensive at scale.

## NoSQL store types

- **Key-Value** (Redis, Memcached, DynamoDB): O(1) lookups, caches, sessions, leaderboards.
- **Document** (MongoDB, CouchDB): JSON-like documents, flexible schema, good for content, catalogs, user profiles.
- **Columnar / Wide-column** (Cassandra, HBase, Bigtable): massive write throughput, time-series, IoT, event logs.
- **Graph** (Neo4j): relationships first - social graphs, fraud detection, recommendation paths.

## The decision framework (memorize this order)

Choose SQL when:

- Data is highly relational and queries need joins.
- Transactions and strong consistency matter (payments, inventory, accounting).
- You need ad-hoc analytics and reporting.

Choose NoSQL when:

- Schema is evolving fast or documents are natural (profiles, catalogs, posts).
- Write/read scale demands horizontal sharding by default.
- The workload is simple lookups or scans (KV, time-series).
- Consistency can be relaxed (feeds, logs, analytics).

Real systems are polyglot - Postgres for core + Redis for cache + Elasticsearch for search + Kafka for events + S3 for blobs. This is the same pragmatism covered in [real-world tradeoffs](../system_design/real_world_tradeoffs.md).

## Redis, MongoDB, Cassandra quick notes

- **Redis**: in-memory KV with rich types (lists, sets, sorted sets, hashes), TTL, pub/sub, streams; the default cache/queue/rate-limiter.
- **MongoDB**: document store with flexible schema, indexes, replica sets and sharding; great for catalogs and logs; consistency tunable.
- **Cassandra**: wide-column, AP, partition-key design drives everything (avoid hot partitions, denormalize heavily); built for multi-datacenter writes.

The CAP behaviour behind these choices is in [CAP theorem](cap_theorem.md): Cassandra is AP by default, ZooKeeper and most SQL primaries are CP — say which when asked.

## Common Interview Questions

- When would you use MongoDB over Postgres, and vice versa?
- Your e-commerce cart needs to scale - SQL or NoSQL?
- How do you store a social feed? (Often: KV/document for the feed, SQL for the money)
- Why do companies use multiple databases?
- What is the CAP behavior of each NoSQL store?

## Common mistakes beginners make

- Answering with a single database name instead of walking the framework.
- Claiming NoSQL "doesn't support transactions" (Redis and MongoDB both support transactions in some form).
- Forgetting schema migrations as a real cost of SQL at scale.
- Choosing NoSQL "for scale" when the bottleneck is a missing index, not the database type.
- Ignoring join and aggregation needs (analytics in SQL is far easier — see [GROUP BY and aggregations](group_by_aggregations.md)).

## Quick revision summary

- SQL: relations, transactions, analytics, strong consistency — vertical scale.
- NoSQL: flexible schema, horizontal scale, simple lookups — KV, document, wide-column, graph.
- Walk the framework: relations? transactions? read/write ratio? scale? consistency?
- Polyglot persistence is the real-world default; start SQL, add stores as needed.

## Tips and Edge Cases

- Never answer with a single database name - walk the framework: relations? transactions? read/write ratio? scale?
- Mention the migration cost: going SQL -> NoSQL is expensive; start SQL, add specialized stores as the workload demands.
- Say "polyglot persistence" - it signals senior-level pragmatism.
- Know one deep example per store: Redis sorted sets for leaderboards, Cassandra wide rows for time series, MongoDB aggregation pipeline for analytics.
- Schema design for both families connects to [normalization](normalization.md) and index choices in [DBMS internals](../core_cs/dbms_internals.md).

## Further Reading

- [NoSQL - Wikipedia](https://en.wikipedia.org/wiki/NoSQL) - Taxonomy of store types.
- [NoSQL Explained - MongoDB](https://www.mongodb.com/resources/basics/databases/nosql-explained) - Why and when.
- [Redis - Wikipedia](https://en.wikipedia.org/wiki/Redis) - Data structures and use cases.
- [SQL vs NoSQL - AWS](https://aws.amazon.com/compare/the-difference-between-relational-non-relational-database/) - Practical comparison.

## Related Topics

- [cap_theorem.md](cap_theorem.md)
- [real_world_tradeoffs.md](../system_design/real_world_tradeoffs.md)
- [normalization.md](normalization.md)
- [joins.md](joins.md)
- [acid_properties.md](acid_properties.md)
- [group_by_aggregations.md](group_by_aggregations.md)
- [high_level_design.md](../system_design/high_level_design.md)
- [project_based_design.md](../system_design/project_based_design.md)

*Generated by job-prep-cli on 2026-08-05.*
