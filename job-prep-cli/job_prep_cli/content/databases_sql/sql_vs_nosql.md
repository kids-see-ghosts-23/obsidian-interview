# SQL vs NoSQL

"SQL or NoSQL for this feature?" is a mandatory system-design question at 15-20 LPA companies. Interviewers want a decision framework, not a favorite religion - and concrete knowledge of Redis, MongoDB and Cassandra.

## Relational (SQL)

- Fixed schema (tables, columns, types), enforced with constraints.
- Joins, transactions, ACID (see acid_properties.md), rich query language, mature tooling.
- Strengths: relations and referential integrity, ad-hoc analytics, strong consistency.
- Weaknesses: vertical scaling, schema migrations are disruptive, joins get expensive at scale.

## NoSQL store types

- **Key-Value** (Redis, Memcached, DynamoDB): O(1) lookups, caches, sessions, leaderboards.
- **Document** (MongoDB, CouchDB): JSON-like documents, flexible schema, good for content, catalogs, user profiles.
- **Columnar / Wide-column** (Cassandra, HBase, Bigtable): massive write throughput, time-series, IoT, event logs.
- **Graph** (Neo4j): relationships first - social graphs, fraud detection, recommendation paths.

## The decision framework

Choose SQL when:

- Data is highly relational and queries need joins.
- Transactions and strong consistency matter (payments, inventory, accounting).
- You need ad-hoc analytics and reporting.

Choose NoSQL when:

- Schema is evolving fast or documents are natural (profiles, catalogs, posts).
- Write/read scale demands horizontal sharding by default.
- The workload is simple lookups or scans (KV, time-series).
- Consistency can be relaxed (feeds, logs, analytics).

Real systems are polyglot - Postgres for core + Redis for cache + Elasticsearch for search + Kafka for events + S3 for blobs.

## Redis, MongoDB, Cassandra quick notes

- **Redis**: in-memory KV with rich types (lists, sets, sorted sets, hashes), TTL, pub/sub, streams; the default cache/queue/rate-limiter.
- **MongoDB**: document store with flexible schema, indexes, replica sets and sharding; great for catalogs and logs; consistency tunable.
- **Cassandra**: wide-column, AP, partition-key design drives everything (avoid hot partitions, denormalize heavily); built for multi-datacenter writes.

## Common interview questions

- When would you use MongoDB over Postgres, and vice versa?
- Your e-commerce cart needs to scale - SQL or NoSQL?
- How do you store a social feed? (Often: KV/document for the feed, SQL for the money)
- Why do companies use multiple databases?
- What is the CAP behavior of each NoSQL store?

## Tips and edge cases

- Never answer with a single database name - walk the framework: relations? transactions? read/write ratio? scale?
- Mention the migration cost: going SQL -> NoSQL is expensive; start SQL, add specialized stores as the workload demands.
- Say "polyglot persistence" - it signals senior-level pragmatism.
- Know one deep example per store: Redis sorted sets for leaderboards, Cassandra wide rows for time series, MongoDB aggregation pipeline for analytics.

## Further Reading

- [NoSQL - Wikipedia](https://en.wikipedia.org/wiki/NoSQL) - Taxonomy of store types.
- [NoSQL Explained - MongoDB](https://www.mongodb.com/resources/basics/databases/nosql-explained) - Why and when.
- [Redis - Wikipedia](https://en.wikipedia.org/wiki/Redis) - Data structures and use cases.
- [SQL vs NoSQL - AWS](https://aws.amazon.com/compare/the-difference-between-relational-non-relational-database/) - Practical comparison.
