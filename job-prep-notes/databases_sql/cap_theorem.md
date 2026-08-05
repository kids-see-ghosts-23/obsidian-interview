# CAP Theorem

## Table of Contents

- [The theorem](#the-theorem)
- [The common misunderstanding](#the-common-misunderstanding)
- [CP vs AP in practice](#cp-vs-ap-in-practice)
- [From CAP to the real world](#from-cap-to-the-real-world)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


The CAP theorem is the framework for every distributed-system database question in 15-20 LPA interviews. Interviewers check that you understand it precisely - including the common misunderstanding. Think of two bank branches connected by a broken phone line: if a customer deposits at branch A while branch B cannot hear about it, do you tell branch B's customer "yes, here's your balance" (availability, maybe stale) or "sorry, I can't confirm" (consistency)? CAP says you must pick one during the outage.

## The theorem

In a distributed system, when a **network partition** occurs (nodes cannot talk to each other), you must choose between:

- **Consistency**: every read returns the latest write.
- **Availability**: every request receives a response (possibly stale).
- **Partition tolerance**: the system keeps operating despite the partition.

**CAP says: during a partition, you can have at most two - and since partitions are inevitable, you really choose between C and A.** The third is not a free choice; it is forced.

## The common misunderstanding

CAP is NOT "pick 2 of 3 at all times". Without a partition, a well-designed system provides both C and A. The choice of CP vs AP only matters when the network splits. Also, CAP consistency is about linearizability of a single operation - different from ACID's consistency (which includes constraints and transactions; see [ACID properties](acid_properties.md)).

## CP vs AP in practice

- **CP systems**: during a partition, some nodes reject requests to avoid serving stale data. Examples: ZooKeeper, etcd, MongoDB (with default settings), HBase, most banking systems.
- **AP systems**: during a partition, nodes keep answering, possibly with stale or conflicting data, resolving later. Examples: Cassandra, DynamoDB (default), CouchDB, DNS, most caches, chat/feeds.

```text
Partition happens!
  CP: "I cannot guarantee the latest value, so I refuse this read"  -> 503
  AP: "Here is the latest value I have"                             -> 200 (maybe stale)
```

## From CAP to the real world

- Distributed databases choose a base behavior, not a permanent state: DynamoDB and Cassandra are "eventually consistent AP" by default with tunable consistency (QUORUM reads raise consistency).
- Real systems are polyglot: strong consistency where money is involved, eventual where feeds are fine. This per-feature choice is the same instinct you apply in [scalability](../system_design/scalability.md) and [real-world tradeoffs](../system_design/real_world_tradeoffs.md).
- Related: the PACELC extension - even without a partition, you trade latency (L) vs consistency (C) - worth naming in senior interviews.

## Common Interview Questions

- Explain CAP with an example of each choice.
- Is a single-node database CAP-compliant? (Trivially yes - no partition possible.)
- Why can't you have all three? (Partitions are unavoidable; you must favor one.)
- What consistency does DynamoDB default to? (Eventual; tunable.)
- How does a leader-based replicated DB behave under partition? (Fails over or refuses writes - CP-leaning.)

## Common mistakes beginners make

- Saying "pick any 2 of 3" — the choice is only forced during a partition.
- Confusing CAP consistency with ACID consistency.
- Calling a single-node DB "CP" as if it made a choice (it never faces a partition).
- Forgetting that availability means "a response", not "the correct response".
- Treating a database as permanently CP or AP (DynamoDB/Cassandra are tunable).

## Quick revision summary

- Partition happens -> choose C or A; partitions are inevitable so P is not optional.
- CP: refuse to be stale (ZooKeeper, banking). AP: answer anyway (Cassandra, feeds).
- CAP consistency = linearizability of one operation; ACID consistency = constraints/transactions.
- PACELC: even without partitions, latency vs consistency trade-offs exist.

## Tips and Edge Cases

- Start with the definition of a partition - most candidates skip it and confuse themselves.
- Use concrete systems: ZooKeeper (CP), Cassandra (AP) - and say what the trade-off costs each.
- Name PACELC to differentiate yourself; then explain it briefly.
- Relate CAP to system-design answers: "this feature needs CP because money/state, that one is AP because feed".
- The practical store-level consequences appear in [SQL vs NoSQL](sql_vs_nosql.md).

## Further Reading

- [CAP Theorem - Wikipedia](https://en.wikipedia.org/wiki/CAP_theorem) - History and formal statement.
- [CAP Theorem - IBM](https://www.ibm.com/topics/cap-theorem) - Clear practical explanation.
- [CAP Theorem Revisited - Kleppmann](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html) - Why CP/AP labels are simplistic.
- [PACELC - Wikipedia](https://en.wikipedia.org/wiki/PACELC_theorem) - The latency-consistency trade-off.

## Related Topics

- [sql_vs_nosql.md](sql_vs_nosql.md)
- [scalability.md](../system_design/scalability.md)
- [acid_properties.md](acid_properties.md)
- [real_world_tradeoffs.md](../system_design/real_world_tradeoffs.md)

*Generated by job-prep-cli on 2026-08-05.*
