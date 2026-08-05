# Scalability

Scalability questions separate 15-20 LPA candidates from juniors. Interviewers want to hear the vocabulary - caching, CDN, load balancing, sharding, replication - applied correctly to a system's read/write profile.

## Vertical vs horizontal scaling

- **Vertical**: bigger machine (more CPU/RAM). Simple, but has a hard ceiling and creates a single point of failure.
- **Horizontal**: more machines behind a load balancer. Stateless servers scale infinitely; databases and state are the hard part.

Rule of thumb: scale horizontally for servers; keep state (sessions, queues) in distributed stores like Redis.

## Caching

- **Cache-aside (lazy loading)**: read cache; on miss, read DB and populate cache. Most common; stale data possible.
- **Write-through**: write cache then DB - consistent, but write latency increases.
- **Write-back**: write cache, flush to DB later - fast writes, risk of loss.
- Eviction policies: LRU (most common), LFU, TTL-based.
- Hit ratio targets: 90%+ for hot data. Cache the hot 20% (80/20 rule).
- Distributed caches: Redis (rich types, persistence), Memcached (simple, fast).

## CDN

- Edge servers cache static content (images, videos, JS bundles) close to users.
- Push vs pull: static assets pre-pushed; dynamic content pulled and cached by rules.
- Reduces origin load and latency; not for personalized dynamic content (or use edge computing).

## Load balancing

- Layer 4 (transport) vs Layer 7 (application/HTTP).
- Algorithms: round robin, least connections, weighted, IP hash (sticky sessions).
- Health checks, graceful drain, DNS round-robin fallback.

## Sharding and replication

- **Replication**: copies for reads (read replicas) and durability (failover). Leader-based vs leaderless (quorum).
- **Sharding (partitioning)**: split data across machines.
  - Range-based (user_id 1-1M on shard 1): simple, but hot keys and skewed ranges.
  - Hash-based (consistent hashing): even distribution, minimal reshuffling on node add/remove.
- Trade-off: cross-shard joins and transactions become expensive - denormalize and design for the shard key.

## Consistency models

- **Strong consistency**: all readers see the latest write (single-node or quorum).
- **Eventual consistency**: replicas converge over time (NoSQL, CDN, DNS).
- **Read-your-writes** and **monotonic reads** are practical middle grounds.

## Common interview questions

- How would you scale a read-heavy system (news feed, product catalog)?
- How would you scale a write-heavy system (logging, chat, metrics)?
- Design a distributed cache.
- How do you handle hot keys and hotspot shards?
- Explain consistent hashing and why it beats naive modulo.

## Tips and edge cases

- Quantify before proposing: "reads are 10x writes, so read replicas and cache first".
- Every scaling decision trades consistency, cost or complexity - name the trade-off.
- Know the failure modes: cache stampede (use locking/backoff), replication lag, thundering herd.
- Draw the flow: client -> LB -> servers -> cache -> DB -> replicas.

## Further Reading

- [Scalability - Wikipedia](https://en.wikipedia.org/wiki/Scalability) - Core concepts.
- [System Design Primer - Scalability](https://github.com/donnemartin/system-design-primer#system-design-topics) - Caching, load balancing, sharding sections.
- [Consistent Hashing - Wikipedia](https://en.wikipedia.org/wiki/Consistent_hashing) - Sharding technique.
- [Caching Strategies - AWS](https://aws.amazon.com/caching/) - Patterns and best practices.
