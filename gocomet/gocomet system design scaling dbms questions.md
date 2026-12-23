# GoComet — System Design, Scaling & DBMS Questions (with Answers)

> **Scope:** interview-stage prep only (no OA questions). Covers the **system design + scalability**, **DBMS/SQL**, and **HLD/LLD** questions reported in GoComet interviews (2023–2026), mapped to the JD stack: **Python FastAPI + ReactJS + PostgreSQL + Neo4j (good to have) + Celery with RabbitMQ/Redis + REST/JSON + Git + Docker/CI-CD**.
>
> **How to use:** §1 gives the universal answer template, §2 the numbers, §3 the building blocks, §4 the scaling playbook, §5 DBMS core, §6 answers to every reported system-design/LLD question, §7 the full-stack one-pager, §8 last-minute rapid-fire.
>
> **Related files:** `gocomet dsa quick solutions.md` (DSA) · `gocomet hackathon british auction explained.md` (British Auction schema + extension logic) · `gocomet interview questions.md` (sourced Q&A) · `gocomet revision bank.md` (one-day revision).

---

## 0. Reported questions map (what to prioritise)

| Topic | Reported question / hint | Where answered |
|---|---|---|
| **Full-stack HLD** | Shipment tracking dashboard / quotation–RFQ system; cover API, schema, caching, async jobs, real-time updates, uploads, scaling, observability | §6.1, §6.2, §7 |
| **Scaling / DB** | Backend API reading from DB becomes slow as data grows — mitigate with query optimisation | §4, §5.4 |
| **Rate limiting** | One client sends high volume, impacts others — mitigate; best-fit algorithm | §6.9 |
| **Concurrency** | Multi-threaded system hangs due to deadlocks; some operations fail due to race conditions — detect + mitigate | §6.10, §5.6 |
| **Observability** | Production failures but logs don't help debug — redesign logging; types of logs | §6.11 |
| **Uploads** | Uploads fail above ~10 GB with 1M users — design upload service | §6.8 |
| **Autocomplete** | Design word suggestion / autocomplete for keyboards (Trie etc.) | §6.3 |
| **HLD** | Design Google Maps | §6.5 |
| **HLD** | Design a URL shortener | §6.4 |
| **HLD** | Design a multi-region ride-sharing app | §6.6 |
| **HLD** | Social-media feature to count likes and comments | §6.7 |
| **Data migration** | Change data structure of existing data — migrate old data and handle live incoming data | §5.11, §6.17 |
| **DB / schema** | Slipwise schema; schema after DSA; design delivery slip tracker; SQL joins + indexing | §5, §6.13 |
| **LLD** | ATM withdrawal or parking lot | §6.14 |
| **LLD/fun** | Basic chess system; car window + button connectivity and logic | §6.15–6.16 |
| **Caching** | Redis use cases in a high-traffic web app | §6.12 |
| **Frontend/API** | Fetch/parse complex JSON; API performance optimisation | §6.18 |
| **LLD/backend** | API references / small backend questions after DSA | §1, §3, §8 |
| **SQL** | 2nd highest, joins, GROUP BY + HAVING, duplicates, top-N per group, overlap, query optimisation | §5.12 |

**Reporting sources:** GD Full Stack Developer Intern – Python (FastAPI) + React (12 Nov 2026, R2 System Design + Scalability) · LeetCode Discuss – GoComet SDE-2 Technical (18 Jan 2025) · GfG – Backend Developer Internship + Full Time (Oct 2024, Round 3) · GD – Backend Developer Intern (Jan 2025) and Software Engineer, Backend Intern (Mar/Apr 2025) · GfG – SDE (May 2023), GD – SDE (Oct 2023, Google Maps) · Dataford / OpenGrind / RogueWorkers 2026 compiled guides · AB – Software Developer (Oct 2024) · GD – Full Stack Intern (Nov 2026). Treat Dataford/OpenGrind/RogueWorkers extras as high-probability prep, not confirmed exact questions.

---

## 1. Universal HLD answer template (25–30 min)

Use this for **every** design question, even if you only get 10 minutes.

### Step 1 — Clarify (2 min)
Ask 4–6 sharp questions, write the answers as assumptions:
1. **Who uses it & core flows?** (e.g. buyer, supplier, ops; read vs write heavy)
2. **Scale?** DAU, requests/day, read:write ratio, data size, growth.
3. **Non-functional needs?** Latency target, availability, consistency vs availability.
4. **Must-have vs out of scope?** e.g. skip auth/payments/analytics unless asked.
5. **Any special rule?** (auction extension semantics, file size, tenant isolation)

Say: *"I'll assume X, Y, Z — tell me if you want me to change them."* Don't design in silence.

### Step 2 — Back-of-envelope estimate (2 min)
- Avg QPS = daily requests ÷ 86,400 (~10⁵). Peak = 2–5× avg.
- Storage = rows × size × replication factor; add 20–50% index overhead.
- Bandwidth = QPS × response size.
- Show one calculation, then round. Details in §2.

### Step 3 — API contract (2–3 min)
Write 3–5 endpoints, method + path + key request/response fields:
```
POST   /api/v1/rfqs               {name, bid_start_at, bid_close_at, forced_close_at, ...}
GET    /api/v1/rfqs?cursor=&status=
GET    /api/v1/rfqs/{id}
POST   /api/v1/rfqs/{id}/bids     {carrier_name, freight, origin, destination, transit_days, validity_date}
```
Mention: versioned (`/v1`), JWT/session auth, tenant-scoped authorisation, pagination, idempotency key on create/submit, standard status codes and error shape.

### Step 4 — Data model (3 min)
- Entities + relationships (1:N, M:N), SQL schema sketch with PK/FK/UNIQUE/CHECK.
- Which values are **mutable** vs **append-only history** vs **derived**.
- 2–3 indexes matching your exact access patterns; say which query each index serves.
- For auction: `rfqs`, `bids`, `auction_extensions` (see §6.1 and the hackathon file).

### Step 5 — High-level architecture (5 min)
Draw:
```
client → CDN → load balancer / API gateway → stateless API instances
                                   ├→ cache (Redis)
                                   ├→ primary DB + read replicas
                                   ├→ queue → workers (Celery)
                                   ├→ object storage (signed URLs)
                                   └→ external services / webhooks
observability: logs + metrics + traces
```
Label what is **sync** vs **async**, where **state** lives, and why each component exists.

### Step 6 — Deep dive + bottlenecks + trade-offs (5–10 min)
- Pick the 1–2 hardest parts and give exact logic: transaction boundaries, lock order, cache invalidation, fan-out, matching, rate-limit algorithm, upload flow.
- Then: what breaks first at 10× traffic? What do you monitor? How does it degrade?
- State trade-offs explicitly: *"Strong consistency here costs latency; for this feature eventual consistency is fine because…"*

### 60-second opening script (memorise)
> "Before designing, let me clarify: the core flow is X, read:write is roughly A:B, we need p95 under 200 ms and high availability. I'll assume 1M daily users → ~230 RPS average, peak ~1,000 RPS. At a high level I'd go with a stateless FastAPI layer behind a load balancer, PostgreSQL as source of truth with a primary + read replicas, Redis for caching/rate limits, RabbitMQ or Redis with Celery workers for async work, and object storage with pre-signed URLs for files. I'll now detail the API, schema and the hardest part, which is Y."

### How to answer LLD questions (ATM/parking lot etc.)
1. Clarify scope and core use cases.
2. Identify classes + responsibilities (write names).
3. Relationships: inheritance/interface/composition.
4. Key methods + main flow (pseudo-code).
5. Concurrency/persistence/edge cases.
6. Patterns + SOLID: Strategy (pricing/allocation), Factory, State, Observer, Repository. Avoid Singleton unless justified; mention thread safety and testing.

---

## 2. Numbers cheat sheet (back-of-envelope)

### 2.1 Useful conversions
| Rule | Value |
|---|---|
| 1 day | 86,400 s ≈ 10⁵ s |
| 1M requests/day | ≈ 12 RPS average |
| 10M requests/day | ≈ 116 RPS average |
| 100M requests/day | ≈ 1,160 RPS average |
| 1B requests/day | ≈ 11,600 RPS average |
| Peak factor | 2–5× average (or 10× for flash sales) |
| 1 KB × 1M rows | 1 GB |
| 1 KB × 1B rows | 1 TB |
| 1M users × 100 MB | 100 TB (check storage like a hawk) |
| Base62, 7 chars | 62⁷ ≈ 3.5 trillion URLs |

### 2.2 Approximate latencies (state as rough estimates)
| Operation | Time |
|---|---|
| L1 cache ref | ~1 ns |
| Main memory ref | ~100 ns |
| SSD random read | ~100 µs |
| Same-AZ network round trip | ~0.5 ms |
| Redis GET (same AZ) | < 1 ms |
| Indexed Postgres query | ~1–10 ms |
| Disk seek | ~5–10 ms |
| Cross-region round trip | ~50–150 ms |

### 2.3 Worked capacity example — GoComet-style shipment dashboard
**Assumptions:** 1M DAU; 20 dashboard/detail reads per user per day; 50M total shipments; 20 events per shipment; 0.5 KB per event.

- Reads/day = 20M → **~230 RPS avg** → **~700–1,200 RPS peak**.
- If 90% of reads hit cache → DB sees ~70–120 RPS peak (plus detail pages).
- Shipments: 50M × 1 KB = **50 GB** raw → ~75 GB with indexes.
- Events: 50M × 20 = 1B events × 0.5 KB = **500 GB** raw → ~700 GB with indexes → **partition by month**, archive old partitions.
- If growth is 2×/year, plan partitioning/cold storage from day one; not a bigger single box.
- Queue: 20M notifications/day ≈ 230/s — Celery workers consume asynchronously and smooth spikes.

**In an interview:** say the assumptions, do the arithmetic aloud, then draw the conclusion ("so reads dominate; cache + read replicas + indexes matter; events dominate storage; partition them").

### 2.4 Connection pool sizing
- Each API worker holds a pool; total DB connections = `instances × workers × pool_size`.
- Postgres `max_connections` is finite (~100–500 default/typical). Don't give every pod 100 connections.
- Use **PgBouncer** (transaction pooling) between app and DB for many short-lived app connections; keep actual Postgres connections modest.
- Pool size ≈ small multiple of DB CPU cores per instance, tuned by load test. In SQLAlchemy: `pool_size`, `max_overflow`, `pool_pre_ping=True`, `pool_recycle`.

---

## 3. Building blocks — what to say and when

### 3.1 Load balancer + stateless API
- Client → LB/API gateway → N app instances. No sticky sessions; **state in DB/Redis/object storage**, not process memory.
- Enables horizontal scaling, rolling deploys, health checks, TLS termination, coarse rate limits.
- Auto-scale on CPU/RPS/latency; add DB connections to scaling checklist (the DB is often the bottleneck).
- Background workers scale independently from API.

### 3.2 PostgreSQL (source of truth)
- Strong relational integrity, ACID transactions, rich SQL, JSONB when flexible.
- **Primary** handles writes + critical reads; **read replicas** serve dashboards/reports/listings. Async replicas have **replication lag** → read-after-write problems; route critical read to primary or make the user wait on own writes.
- Use migrations (Alembic) in CI/CD; backups/PITR; monitoring slow queries, locks, connections, replication lag, bloat.
- For high write volume: batch, archive, partition; shard only when single-primary write capacity is exhausted.

### 3.3 Redis (cache + ephemeral coordination)
**Usage patterns:**
| Use | How | Key notes |
|---|---|---|
| Cache-aside | read cache → miss → DB → `SETEX key ttl value` | TTL + random jitter; delete cache after write commit (or write-through) |
| Sessions / JWT denylist | strings/JSON, TTL | Redis restart should not lose critical sessions unless acceptable; use AOF if needed |
| Rate limiting | INCR/expire or Lua token bucket | Atomic Lua script; per user/API key/route |
| Leaderboards / ranks | sorted set `ZADD`, `ZREVRANGE` | score = total price (negate for lowest); tie-break in app or composite score |
| Counters / dedupe | `INCR`, `SET NX EX` | Idempotency keys, like counters, dedupe window |
| Distributed lock | `SET key token NX PX ttl` + Lua check-and-delete; fencing token | Best-effort; DB/unique constraints for correctness |
| Pub/sub / streams | `PUBLISH`/`SUBSCRIBE`, Streams | Real-time fan-out across WebSocket servers; Celery broker option |
| Geo | `GEOADD`, `GEOSEARCH` | Nearby drivers/ports with geohash precision |
| HyperLogLog | `PFADD`/`PFCOUNT` | Approx unique counts, tiny memory |

**Rules:** always set TTL; prevent **stampede** (single-flight lock per key); prevent **penetration** (negative caching / Bloom filter); prevent **avalanche** (jitter TTLs, local fallback); watch big keys and hot keys; use `SCAN` not `KEYS` in production; Redis is single-threaded per node — keep operations O(1)/O(log n), don't send huge values; configure `maxmemory-policy` (e.g. `allkeys-lru` for cache) and monitor hit ratio. It's not a substitute for a relational DB for complex queries/source-of-truth data.

### 3.4 Celery + RabbitMQ / Redis (async work)
- **Broker** (RabbitMQ or Redis) passes task messages; **workers** execute; optional **result backend** stores status/results.
- Use for: email/notifications, invoice parsing, report generation, carrier sync, virus scanning, image/PDF processing, billing jobs, scheduled work (`celery beat`).
- API returns **202 Accepted** + job id; client polls status or gets WebSocket/SSE notification.
- Reliability: **enqueue after DB commit** (avoid "task ran before transaction committed"); better use **transactional outbox**; **idempotent task** keyed by business id; retries with exponential backoff + jitter + max retries; `acks_late=True` so a crashed worker redelivers; dead-letter queue; set visibility timeout/result expiry; don't put huge payloads in messages (pass IDs).
- Celery gives **at-least-once** delivery, not exactly-once → design idempotent consumers.

### 3.5 Message queues / event streaming: RabbitMQ vs Kafka
| | RabbitMQ | Kafka |
|---|---|---|
| Model | Queue, message deleted after ack; smart routing | Append-only log, retained; consumers track offset |
| Best for | Task queues, work distribution, retries | Event streams, analytics, replay, fan-out to many consumers |
| Ordering | Per-queue (roughly) | Per-partition |
| Use in GoComet context | Celery tasks (notifications, parsing) | Carrier/shipment event pipelines, click/audit streams |

Say: *"For task distribution I'd use RabbitMQ/Redis with Celery; for high-volume event history/replay I'd use Kafka and batch into a warehouse."*

### 3.6 Outbox pattern (DB + queue without dual-write bugs)
1. In one DB transaction: update business row + insert into `outbox(id, aggregate_id, event_type, payload, status, created_at)`.
2. A relay/worker (or Debezium CDC) reads new outbox rows and publishes to the broker.
3. Mark sent; consumer dedupes on `event_id` (at-least-once).
This prevents "DB committed but message lost" or "message sent but transaction rolled back". Good to mention in RFQ extension and shipment-event designs.

### 3.7 Object storage + CDN (uploads/downloads)
- Store files in S3/GCS/Azure Blob, **not** in Postgres; store metadata (key, size, checksum, owner, status) in DB.
- API only authorises + returns **pre-signed URLs**; bytes go directly between client and storage.
- Large files → **multipart upload** with part URLs, ETags, retries, checksum, complete/abort; lifecycle rule cleans incomplete uploads.
- Downloads via CDN with signed URLs if private; set content-type/Content-Disposition carefully.
- Scan files asynchronously for malware; never trust file name/content-type.

### 3.8 Real-time updates: polling vs SSE vs WebSocket
| Option | Direction | Fit |
|---|---|---|
| Polling (2–5 s) | client asks repeatedly | Simplest, good for dashboards/auction countdown, some wasted requests |
| SSE | server → client over HTTP | One-way live updates, auto-reconnect, simpler than WS, works with proxies |
| WebSocket | bidirectional | Chat, live location, collaborative editing, low-latency two-way |

At scale: WebSocket servers are stateful → route/sticky sessions by user/room or use a pub/sub backplane (Redis) so any instance can push; keep auth on connect; heartbeats; backpressure. **Never trust client clock** — server sends close times/remaining seconds.

### 3.9 Observability
- **Logs** (structured JSON, central store), **metrics** (RPS, p50/p95/p99 latency, error rate, saturation; Prometheus/Grafana), **traces** (OpenTelemetry/Jaeger; span per service/DB query).
- Correlation ID (`X-Request-ID` / `traceparent`) propagated through FastAPI middleware, background tasks and outbound calls.
- Alerts on symptoms (error rate, latency SLO burn, queue depth, replication lag, DB connections, disk), not just CPU.
- Audit log is separate from debug logs: append-only "who changed what and when" for compliance.

### 3.10 Resilience patterns
- Timeouts on every external call; retries with backoff+jitter only for idempotent operations; circuit breaker; bulkhead (separate pools/queues per tenant or dependency); rate limits; graceful degradation (show cached/stale data, disable non-critical features); health/readiness probes; graceful shutdown.
- **Idempotency:** client sends `Idempotency-Key`; server stores key + result (+ request hash) in a unique table; retry returns same response; safe for payment/bid/booking creation.
- **CAP/PACELC:** during a partition choose consistency or availability; PACELC adds latency-vs-consistency trade-off even when no partition. Most dashboards/listings can be eventually consistent; bid acceptance, payments, inventory need strong consistency at the row/transaction level.

<!-- CONTINUE -->
