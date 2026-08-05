# Real-World Tradeoffs

Senior interviewers at 15-20 LPA companies rarely want a "correct" architecture - they want to see you weigh trade-offs the way a working engineer does. This note collects the trade-off frameworks you must be fluent in.

## Monolith vs microservices

- **Monolith**: one deployable. Simple to develop and operate, single source of truth for the DB; hard to scale hot paths independently; team coupling grows.
- **Microservices**: independently deployable services. Scale and team ownership improve; but you pay for distributed systems complexity: network failures, data consistency, observability, orchestration.
- Decision rule: start monolith; extract services at a clear seam (bounded context, independent scaling need, team boundaries). Most Indian product companies run a modular monolith + a few services.

## Sync vs async

- **Synchronous**: request-response, simpler to reason about; blocking and latency-sensitive.
- **Async (queues/events)**: decoupled, resilient to spikes, retryable; but eventual consistency, harder debugging, more moving parts.
- Examples: emails, notifications, media processing, order fulfillment - async. Payments auth, login - sync with idempotency.

## SQL vs NoSQL

- SQL when: relations, joins, transactions, ad-hoc analytics, strong consistency.
- NoSQL when: flexible schema, massive writes, horizontal scaling by default, document/key-value/wide-column/graph shapes.
- Real systems are polyglot: Postgres for core + Redis for cache + Elasticsearch for search + Kafka for events.

## Consistency vs availability

- CAP is the framing: network partitions happen; choose CP (banking, inventory) or AP (feeds, chat) per feature - not per system.
- Strong vs eventual consistency: which operations tolerate seconds of staleness?
- Idempotency and outbox patterns reconcile async writes with reliability.

## Latency vs throughput vs cost

- Faster reads cost money (cache, replicas, CDN) - spend where user-facing latency matters.
- Batch and compress before optimizing the network; most "slow" systems are slow on IO, not CPU.
- Cost engineering: right-size instances, autoscale, tiered storage (hot/warm/cold).

## Common interview questions

- "When would you pick Kafka over a simple queue, and when not?"
- "Why did your team move from monolith to services - and what broke?"
- "How do you guarantee no duplicate payments with async processing?"
- "Should the news feed be eventually consistent?"
- "Your cache went down - what happens to your system?"

## Tips and edge cases

- Build a personal table of trade-offs: SQL/NoSQL, sync/async, monolith/microservices, strong/eventual - memorize two pros and two cons each.
- Every answer should end with the cost: "the trade-off is X".
- Mention real examples: Zomato's order flow, Flipkart's inventory, WhatsApp's message delivery - grounded examples impress.
- When asked "which is better?", answer "it depends on these three factors..." - never an absolute.

## Further Reading

- [Microservices - Martin Fowler](https://martinfowler.com/articles/microservices.html) - The definitive article on when they make sense.
- [Microservices - Wikipedia](https://en.wikipedia.org/wiki/Microservices) - Benefits and challenges.
- [CAP Theorem - Wikipedia](https://en.wikipedia.org/wiki/CAP_theorem) - The consistency-availability framing.
- [The Twelve-Factor App](https://12factor.net/) - Backend design trade-offs distilled.
