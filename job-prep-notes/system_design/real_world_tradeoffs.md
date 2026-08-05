# Real-World Tradeoffs

## Table of Contents

- [Monolith vs microservices](#monolith-vs-microservices)
- [Sync vs async](#sync-vs-async)
- [SQL vs NoSQL](#sql-vs-nosql)
- [Consistency vs availability](#consistency-vs-availability)
- [Latency vs throughput vs cost](#latency-vs-throughput-vs-cost)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Senior interviewers at 15-20 LPA companies rarely want a "correct" architecture - they want to see you weigh trade-offs the way a working engineer does. This note collects the trade-off frameworks you must be fluent in. The golden habit: end every answer with "and the trade-off is X". Nothing signals senior thinking faster.

## Monolith vs microservices

- **Monolith**: one deployable. Simple to develop and operate, single source of truth for the DB; hard to scale hot paths independently; team coupling grows.
- **Microservices**: independently deployable services. Scale and team ownership improve; but you pay for distributed systems complexity: network failures, data consistency, observability, orchestration.
- Decision rule: start monolith; extract services at a clear seam (bounded context, independent scaling need, team boundaries). Most Indian product companies run a modular monolith + a few services.

The classic trap: candidates propose microservices for everything. Flip it — ask "what problem does splitting into services actually solve here?" If the answer is "team velocity" or "independent scaling of one hot path", it is justified; if it is "sounds modern", it is not.

## Sync vs async

- **Synchronous**: request-response, simpler to reason about; blocking and latency-sensitive.
- **Async (queues/events)**: decoupled, resilient to spikes, retryable; but eventual consistency, harder debugging, more moving parts.
- Examples: emails, notifications, media processing, order fulfillment - async. Payments auth, login - sync with idempotency.

A good mental test: "does the user need the answer before I respond?" If not, queue it. Message queues and their guarantees are covered in [scalability](scalability.md); idempotency in [API design](api_design.md).

## SQL vs NoSQL

- SQL when: relations, joins, transactions, ad-hoc analytics, strong consistency.
- NoSQL when: flexible schema, massive writes, horizontal scaling by default, document/key-value/wide-column/graph shapes.
- Real systems are polyglot: Postgres for core + Redis for cache + Elasticsearch for search + Kafka for events.

The deep comparison — store types, when to pick which, and the CAP framing — is in [SQL vs NoSQL](../databases_sql/sql_vs_nosql.md) and [CAP theorem](../databases_sql/cap_theorem.md).

## Consistency vs availability

- CAP is the framing: network partitions happen; choose CP (banking, inventory) or AP (feeds, chat) per feature - not per system.
- Strong vs eventual consistency: which operations tolerate seconds of staleness?
- Idempotency and outbox patterns reconcile async writes with reliability.

## Latency vs throughput vs cost

- Faster reads cost money (cache, replicas, CDN) - spend where user-facing latency matters.
- Batch and compress before optimizing the network; most "slow" systems are slow on IO, not CPU.
- Cost engineering: right-size instances, autoscale, tiered storage (hot/warm/cold).

## Common Interview Questions

- "When would you pick Kafka over a simple queue, and when not?"
- "Why did your team move from monolith to services - and what broke?"
- "How do you guarantee no duplicate payments with async processing?"
- "Should the news feed be eventually consistent?"
- "Your cache went down - what happens to your system?"

## Common mistakes beginners make

- Answering "which is better?" with an absolute — the right answer is "it depends on these three factors".
- Picking technologies without naming what you give up.
- Ignoring cost and operational complexity in the answer.
- Proposing microservices for a system that fits one deployable.
- Treating consistency as binary (strong vs eventual) and missing middle grounds like read-your-writes.

## Quick revision summary

- Monolith first; extract at clear seams. Async when the user does not need an immediate answer.
- SQL: relations/transactions. NoSQL: flexible schema/horizontal scale. Polyglot in practice.
- CAP: choose CP or AP per feature; partitions are unavoidable.
- End every trade-off answer with the cost: "the trade-off is X".

## Tips and Edge Cases

- Build a personal table of trade-offs: SQL/NoSQL, sync/async, monolith/microservices, strong/eventual - memorize two pros and two cons each.
- Every answer should end with the cost: "the trade-off is X".
- Mention real examples: Zomato's order flow, Flipkart's inventory, WhatsApp's message delivery - grounded examples impress.
- When asked "which is better?", answer "it depends on these three factors..." - never an absolute.
- Apply the same discipline to your [projects](../projects/project_architecture.md) — being able to defend a real choice beats reciting theory.

## Further Reading

- [Microservices - Martin Fowler](https://martinfowler.com/articles/microservices.html) - The definitive article on when they make sense.
- [Microservices - Wikipedia](https://en.wikipedia.org/wiki/Microservices) - Benefits and challenges.
- [CAP Theorem - Wikipedia](https://en.wikipedia.org/wiki/CAP_theorem) - The consistency-availability framing.
- [The Twelve-Factor App](https://12factor.net/) - Backend design trade-offs distilled.

## Related Topics

- [scalability.md](scalability.md)
- [high_level_design.md](high_level_design.md)
- [sql_vs_nosql.md](../databases_sql/sql_vs_nosql.md)
- [api_design.md](api_design.md)
- [cap_theorem.md](../databases_sql/cap_theorem.md)
- [hash_tables.md](../dsa/hash_tables.md)
- [project_architecture.md](../projects/project_architecture.md)
- [backend.md](../web_development/backend.md)
- [frameworks_libraries.md](../web_development/frameworks_libraries.md)

*Generated by job-prep-cli on 2026-08-05.*
