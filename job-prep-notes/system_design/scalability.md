# Scalability

## Table of Contents

- [Vertical vs horizontal scaling](#vertical-vs-horizontal-scaling)
- [Caching (the first lever you pull)](#caching-the-first-lever-you-pull)
- [CDN](#cdn)
- [Load balancing](#load-balancing)
- [Sharding and replication](#sharding-and-replication)
- [Consistency models](#consistency-models)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Scalability questions separate 15-20 LPA candidates from juniors. Interviewers want to hear the vocabulary - caching, CDN, load balancing, sharding, replication - applied correctly to a system's read/write profile. Think of scaling like a food truck business: one truck (vertical) can only cook so fast; multiple trucks with a shared ordering system (horizontal) is how you serve a crowd.

## Vertical vs horizontal scaling

- **Vertical**: bigger machine (more CPU/RAM). Simple, but has a hard ceiling and creates a single point of failure.
- **Horizontal**: more machines behind a load balancer. Stateless servers scale infinitely; databases and state are the hard part.

Rule of thumb: scale horizontally for servers; keep state (sessions, queues) in distributed stores like Redis.

## Caching (the first lever you pull)

- **Cache-aside (lazy loading)**: read cache; on miss, read DB and populate cache. Most common; stale data possible.
- **Write-through**: write cache then DB - consistent, but write latency increases.
- **Write-back**: write cache, flush to DB later - fast writes, risk of loss.
- Eviction policies: LRU (most common), LFU, TTL-based.
- Hit ratio targets: 90%+ for hot data. Cache the hot 20% (80/20 rule).
- Distributed caches: Redis (rich types, persistence), Memcached (simple, fast).

The cache-aside flow is a 4-step dance worth narrating: 1) try cache, 2) on hit return, 3) on miss read DB, 4) populate cache with TTL. When the interviewer asks "what happens if the cache dies?", the answer is "the DB takes the full load — we design for that with replicas and a stampede guard (locking/backoff)".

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

Consistent hashing in one line: instead of `hash(key) % n` (which remaps nearly everything when n changes), place servers and keys on a hash ring and assign each key to the next server clockwise — adding a node only remaps a fraction of keys. This is why it beats naive modulo for cache clusters.

## Consistency models

- **Strong consistency**: all readers see the latest write (single-node or quorum).
- **Eventual consistency**: replicas converge over time (NoSQL, CDN, DNS).
- **Read-your-writes** and **monotonic reads** are practical middle grounds.
- The formal framing is [CAP theorem](../databases_sql/cap_theorem.md) — and the real lesson is choosing per feature, not per system.

## Common Interview Questions

- How would you scale a read-heavy system (news feed, product catalog)?
- How would you scale a write-heavy system (logging, chat, metrics)?
- Design a distributed cache.
- How do you handle hot keys and hotspot shards?
- Explain consistent hashing and why it beats naive modulo.

## Common mistakes beginners make

- Scaling the database before adding a cache (cache first — it is cheaper and usually enough).
- Treating all state as local (sessions on the app server break horizontal scaling).
- Picking sharding when read replicas would do — sharding is the last resort, not the first.
- Ignoring hot keys: even consistent hashing needs a "hot key fan-out" strategy.
- Forgetting that every cache adds a staleness window — state the trade-off out loud.
- No failure-mode planning: cache stampede, thundering herd, replication lag.

## Quick revision summary

- Vertical = bigger box; horizontal = more boxes; state must live outside the boxes.
- Cache first (cache-aside + TTL), then read replicas, then CDN for static, then sharding.
- Consistent hashing > modulo for distributed caches.
- Every scaling move trades consistency, cost, or complexity — name it.

## Tips and Edge Cases

- Quantify before proposing: "reads are 10x writes, so read replicas and cache first".
- Every scaling decision trades consistency, cost or complexity - name the trade-off.
- Know the failure modes: cache stampede (use locking/backoff), replication lag, thundering herd.
- Draw the flow: client -> LB -> servers -> cache -> DB -> replicas.
- Your resume projects can show these in miniature — see [project-based design](project_based_design.md) and [deploying projects](../projects/deploying_projects.md).

## Further Reading

- [Scalability - Wikipedia](https://en.wikipedia.org/wiki/Scalability) - Core concepts.
- [System Design Primer - Scalability](https://github.com/donnemartin/system-design-primer#system-design-topics) - Caching, load balancing, sharding sections.
- [Consistent Hashing - Wikipedia](https://en.wikipedia.org/wiki/Consistent_hashing) - Sharding technique.
- [Caching Strategies - AWS](https://aws.amazon.com/caching/) - Patterns and best practices.

## Related Topics

- [high_level_design.md](high_level_design.md)
- [cap_theorem.md](../databases_sql/cap_theorem.md)
- [basics.md](../cloud_devops/basics.md)
- [real_world_tradeoffs.md](real_world_tradeoffs.md)
- [operating_system.md](../core_cs/operating_system.md)
- [project_based_design.md](project_based_design.md)
- [backend.md](../web_development/backend.md)

*Generated by job-prep-cli on 2026-08-05.*
