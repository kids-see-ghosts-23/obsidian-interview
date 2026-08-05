# High-Level Design

High-level design (HLD) rounds at Amazon, Google, Flipkart and unicorns determine the 15-20 LPA bracket. Interviewers evaluate your structured approach more than the final architecture: requirements, estimation, components, data model, APIs, and trade-offs.

## The universal framework

1. **Clarify requirements** - functional (features) and non-functional (scale, latency, availability, consistency).
2. **Back-of-envelope estimation** - QPS, storage, bandwidth, cache size.
3. **High-level API design** - endpoints, request/response.
4. **Data model** - entities, storage choice.
5. **High-level architecture** - components and how they connect (draw the diagram).
6. **Deep dives** - where the interviewer points (caching, sharding, messaging).
7. **Trade-offs and bottlenecks** - what would you improve?

## Estimation essentials

- Daily active users x requests per user = daily QPS. Peak = daily x 2-3x.
- 1 million seconds in ~11.5 days; 86,400 seconds/day.
- A request ~ 1 KB average; 10,000 QPS x 1 KB x 86400 = ~864 GB/day.
- Store per-user data in KBs; mention "80/20 rule" for caching (20% of data serves 80% of reads).

## Classic designs

- **URL shortener**: hash the long URL (base62 of a counter or MD5 prefix); store in a KV store with TTL; redirects are read-heavy - cache aggressively.
- **Chat system (WhatsApp)**: WebSockets for realtime, message queues for fan-out, last-seen and delivery receipts, encryption mention.
- **Uber**: drivers push location via WebSocket, ride matching, dispatch to nearby drivers, surge pricing, payments.
- **Netflix**: video streaming with CDN edge caching, microservices per domain, recommendation pipeline, DRM.
- **TinyURL vs Pastebin vs Instagram vs Twitter**: variations of feed, storage and caching designs - practice the pattern, not the product.

## Key components

- **Load balancer**: distribute traffic (Layer 4 vs Layer 7).
- **Web/API servers**: stateless - put session in Redis.
- **Cache**: Redis/Memcached; cache-aside vs write-through.
- **Message queue**: Kafka/RabbitMQ - decouple producers and consumers, buffer spikes.
- **Database**: primary-replica, sharding, read replicas.
- **CDN**: serve static assets from edge locations.
- **Search**: index with Elasticsearch for search-heavy designs.

## Common interview questions

- Design a URL shortener.
- Design WhatsApp / a chat system.
- Design Uber / a ride-sharing app.
- Design Netflix / a video streaming platform.
- Design a news feed (Twitter/Instagram).
- Design a payment system (idempotency, double-spend prevention).
- Design a rate limiter, a distributed cache, or a notification service.

## Tips and edge cases

- Always draw the diagram on the whiteboard; a picture communicates faster than words.
- Say "reads are X, writes are Y" before choosing the database.
- Mention single points of failure and how you remove them (replicas, queues, multiple AZs).
- Finish with "what would I do differently at 10x scale" - it shows senior-level thinking.

## Further Reading

- [System Design Primer - GitHub](https://github.com/donnemartin/system-design-primer) - The definitive free resource.
- [System Design Tutorial - GeeksforGeeks](https://www.geeksforgeeks.org/system-design-tutorial/) - Structured study path.
- [Designing a URL Shortener - System Design Primer](https://github.com/donnemartin/system-design-primer/blob/master/solutions/system_design/pastebin/README.md) - Full worked example.
- [Grokking System Design](https://www.educative.io/courses/grokking-modern-system-design-interview-for-engineers-managers) - Popular course for Indian product interviews.
