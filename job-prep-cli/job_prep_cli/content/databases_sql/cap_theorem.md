# CAP Theorem

The CAP theorem is the framework for every distributed-system database question in 15-20 LPA interviews. Interviewers check that you understand it precisely - including the common misunderstanding.

## The theorem

In a distributed system, when a **network partition** occurs (nodes cannot talk to each other), you must choose between:

- **Consistency**: every read returns the latest write.
- **Availability**: every request receives a response (possibly stale).
- **Partition tolerance**: the system keeps operating despite the partition.

**CAP says: during a partition, you can have at most two - and since partitions are inevitable, you really choose between C and A.** The third is not a free choice; it is forced.

## The common misunderstanding

CAP is NOT "pick 2 of 3 at all times". Without a partition, a well-designed system provides both C and A. The choice of CP vs AP only matters when the network splits. Also, CAP consistency is about linearizability of a single operation - different from ACID's consistency (which includes constraints and transactions).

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
- Real systems are polyglot: strong consistency where money is involved, eventual where feeds are fine.
- Related: the PACELC extension - even without a partition, you trade latency (L) vs consistency (C) - worth naming in senior interviews.

## Common interview questions

- Explain CAP with an example of each choice.
- Is a single-node database CAP-compliant? (Trivially yes - no partition possible.)
- Why can't you have all three? (Partitions are unavoidable; you must favor one.)
- What consistency does DynamoDB default to? (Eventual; tunable.)
- How does a leader-based replicated DB behave under partition? (Fails over or refuses writes - CP-leaning.)

## Tips and edge cases

- Start with the definition of a partition - most candidates skip it and confuse themselves.
- Use concrete systems: ZooKeeper (CP), Cassandra (AP) - and say what the trade-off costs each.
- Name PACELC to differentiate yourself; then explain it briefly.
- Relate CAP to system-design answers: "this feature needs CP because money/state, that one is AP because feed".

## Further Reading

- [CAP Theorem - Wikipedia](https://en.wikipedia.org/wiki/CAP_theorem) - History and formal statement.
- [CAP Theorem - IBM](https://www.ibm.com/topics/cap-theorem) - Clear practical explanation.
- [CAP Theorem Revisited - Kleppmann](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html) - Why CP/AP labels are simplistic.
- [PACELC - Wikipedia](https://en.wikipedia.org/wiki/PACELC_theorem) - The latency-consistency trade-off.
