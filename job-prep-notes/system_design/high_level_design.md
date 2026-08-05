# High-Level Design

## Table of Contents

- [The universal framework (the skeleton you never skip)](#the-universal-framework-the-skeleton-you-never-skip)
- [Estimation essentials (memorize the constants)](#estimation-essentials-memorize-the-constants)
- [Classic designs (practice the pattern, not the product)](#classic-designs-practice-the-pattern-not-the-product)
- [Key components (know one line each)](#key-components-know-one-line-each)
- [URL shortener walkthrough (the "hello world" of HLD)](#url-shortener-walkthrough-the-hello-world-of-hld)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


High-level design (HLD) rounds at Amazon, Google, Flipkart and unicorns determine the 15-20 LPA bracket. Interviewers evaluate your structured approach more than the final architecture: requirements, estimation, components, data model, APIs, and trade-offs. The good news: every HLD follows the same skeleton, and the building blocks (cache, queue, shard, replica) are the ones covered in the [scalability](scalability.md) note.

## The universal framework (the skeleton you never skip)

1. **Clarify requirements** - functional (features) and non-functional (scale, latency, availability, consistency). Ask questions for 5 minutes; the interviewer is judging whether you can scope.
2. **Back-of-envelope estimation** - QPS, storage, bandwidth, cache size. Rough numbers are fine — the point is showing you can size a system.
3. **High-level API design** - endpoints, request/response.
4. **Data model** - entities, storage choice (SQL vs NoSQL — see [SQL vs NoSQL](../databases_sql/sql_vs_nosql.md)).
5. **High-level architecture** - components and how they connect (draw the diagram).
6. **Deep dives** - where the interviewer points (caching, sharding, messaging).
7. **Trade-offs and bottlenecks** - what would you improve?

## Estimation essentials (memorize the constants)

- Daily active users x requests per user = daily QPS. Peak = daily x 2-3x.
- 1 million seconds in ~11.5 days; 86,400 seconds/day.
- A request ~ 1 KB average; 10,000 QPS x 1 KB x 86400 = ~864 GB/day.
- Store per-user data in KBs; mention "80/20 rule" for caching (20% of data serves 80% of reads).
- 1 million users, 10 req/day -> ~115 QPS average — comfortably handled by a handful of servers; you rarely need exotic scaling at this level.

## Classic designs (practice the pattern, not the product)

- **URL shortener**: hash the long URL (base62 of a counter or MD5 prefix); store in a KV store with TTL; redirects are read-heavy - cache aggressively. The API design note's [rate limiting](api_design.md) applies here for spammy shorten requests.
- **Chat system (WhatsApp)**: WebSockets for realtime, message queues for fan-out, last-seen and delivery receipts, encryption mention.
- **Uber**: drivers push location via WebSocket, ride matching, dispatch to nearby drivers, surge pricing, payments.
- **Netflix**: video streaming with CDN edge caching, microservices per domain, recommendation pipeline, DRM.
- **TinyURL vs Pastebin vs Instagram vs Twitter**: variations of feed, storage and caching designs - practice the pattern, not the product.

## Key components (know one line each)

- **Load balancer**: distribute traffic (Layer 4 vs Layer 7).
- **Web/API servers**: stateless - put session in Redis.
- **Cache**: Redis/Memcached; cache-aside vs write-through.
- **Message queue**: Kafka/RabbitMQ - decouple producers and consumers, buffer spikes.
- **Database**: primary-replica, sharding, read replicas.
- **CDN**: serve static assets from edge locations.
- **Search**: index with Elasticsearch for search-heavy designs.

Each of these is a deep-dive topic on its own — the [scalability](scalability.md) note has caching, CDN, load balancing, sharding and replication in detail.

## URL shortener walkthrough (the "hello world" of HLD)

1. Requirements: shorten URLs, redirect back, analytics, expiry. 100M new URLs/day, 100:1 read:write.
2. Estimation: writes ~1,160 QPS; reads ~116K QPS. Storage: 100M x 0.5 KB/day ~ 50 GB/day, ~18 TB/year.
3. API: `POST /shorten {url}` -> `{short_url}`, `GET /:code` -> 302 redirect.
4. Data model: `(code, long_url, user_id, created_at, expires_at)` in a KV store or SQL table with `code` as primary key.
5. Architecture: app servers -> cache (Redis) -> DB (with replicas). Shorten writes to primary; redirect reads hit cache first, then replicas.
6. Code generation: base62-encode a monotonically increasing counter (collision-free) or hash + collision check.
7. Deep dive: cache hit ratio, what happens when a code is deleted, geo-replication for redirect latency.

## Common Interview Questions

- Design a URL shortener.
- Design WhatsApp / a chat system.
- Design Uber / a ride-sharing app.
- Design Netflix / a video streaming platform.
- Design a news feed (Twitter/Instagram).
- Design a payment system (idempotency, double-spend prevention).
- Design a rate limiter, a distributed cache, or a notification service.

## Common mistakes beginners make

- Jumping to a diagram before stating requirements and numbers.
- Picking a database without saying "reads are X, writes are Y".
- Ignoring single points of failure (one DB, one cache, one queue).
- Designing for 100x scale with no cost or complexity acknowledgment.
- Forgetting non-functional requirements like latency budgets and availability targets.
- Not finishing with "what would I do differently at 10x" — the senior-level closer.

## Quick revision summary

- Skeleton: requirements -> estimation -> APIs -> data model -> architecture -> deep dives -> trade-offs.
- Constants: 86,400 s/day, 1 MB ~ 1 KB/request, peak = 2-3x average.
- Components: LB, stateless servers, cache, queue, DB + replicas, CDN, search.
- Read-heavy: cache + replicas + CDN. Write-heavy: queue + sharding + async workers.

## Tips and Edge Cases

- Always draw the diagram on the whiteboard; a picture communicates faster than words.
- Say "reads are X, writes are Y" before choosing the database.
- Mention single points of failure and how you remove them (replicas, queues, multiple AZs).
- Finish with "what would I do differently at 10x scale" - it shows senior-level thinking.
- The same patterns apply to your resume projects — [project-based design](project_based_design.md) connects them.

## Further Reading

- [System Design Primer - GitHub](https://github.com/donnemartin/system-design-primer) - The definitive free resource.
- [System Design Tutorial - GeeksforGeeks](https://www.geeksforgeeks.org/system-design-tutorial/) - Structured study path.
- [Designing a URL Shortener - System Design Primer](https://github.com/donnemartin/system-design-primer/blob/master/solutions/system_design/pastebin/README.md) - Full worked example.
- [Grokking System Design](https://www.educative.io/courses/grokking-modern-system-design-interview-for-engineers-managers) - Popular course for Indian product interviews.

## Related Topics

- [scalability.md](scalability.md)
- [api_design.md](api_design.md)
- [real_world_tradeoffs.md](real_world_tradeoffs.md)
- [project_based_design.md](project_based_design.md)
- [computer_networks.md](../core_cs/computer_networks.md)
- [hash_tables.md](../dsa/hash_tables.md)
- [trie.md](../dsa/trie.md)
- [project_ideas.md](../projects/project_ideas.md)

*Generated by job-prep-cli on 2026-08-05.*
