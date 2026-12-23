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

---

## 4. Scaling playbook — "API slows down as the DB grows" (reported)

> **Reported question (LC – GoComet SDE-2 Technical, 18 Jan 2025):** "A backend API that retrieves records from a database becomes increasingly slow as the database grows. How do you mitigate it?" Expected in terms of query optimisation.

### 4.1 60-second answer
> "I'd measure first, not guess. Turn on slow query logging/`pg_stat_statements`, pick the worst endpoint, and run `EXPLAIN (ANALYZE, BUFFERS)` on its query to see whether it's a sequential scan, sorting to disk, huge rows examined, or an N+1 pattern. Most often the fix is a missing composite index matching the `WHERE` + `ORDER BY`, removing `SELECT *`, fixing N+1 with joins/eager loading, and replacing deep `OFFSET` pagination with keyset pagination. If data volume is the issue, I'd add caching in Redis, read replicas for reads, partition/archive old rows, and move heavy work to async workers. Then I'd re-run `EXPLAIN` and measure p95 latency to confirm."

### 4.2 End-to-end diagnostic flow
1. **Reproduce & scope** — which endpoint, which filter/sort, how slow (p95/p99), did it grow with row count?
2. **Measure** — APM/metrics; slow query log (`log_min_duration_statement`), `pg_stat_statements` sorted by total exec time/mean time; `pg_stat_activity` for active/blocked queries; check DB CPU/IO/connections.
3. **Inspect plan** — `EXPLAIN (ANALYZE, BUFFERS) SELECT ...;` Look for:
   - `Seq Scan` on a big table with a selective filter (`Rows Removed by Filter` large)
   - estimated rows vs actual rows far off (stale stats → `ANALYZE`)
   - `Sort` spilling to disk (`external merge Disk`)
   - Nested Loop with large outer input
   - `Buffers: shared read` high (cache miss)
4. **Fix in increasing cost order** — query/index → schema → caching/replicas → partitioning/sharding.
5. **Verify** — same query, compare plan and latency; add regression test/alert.

### 4.3 Worked fix — slow shipment listing
```sql
-- Problem: deep offset, SELECT *, index only on company_id
SELECT *
FROM shipments
WHERE company_id = :company_id AND status = 'IN_TRANSIT'
ORDER BY created_at DESC
LIMIT 20 OFFSET 20000;
```
Problems: `OFFSET 20000` scans/sorts 20,020 rows and discards 20,000; `SELECT *` heavy; sort; maybe only `(company_id)` indexed.

**Add a composite index matching equality columns + sort:**
```sql
CREATE INDEX CONCURRENTLY shipments_company_status_created_idx
  ON shipments (company_id, status, created_at DESC, id DESC);
```
(For a production migration use `CONCURRENTLY`; for the hackathon plain `CREATE INDEX` is fine.)

**Rewrite with keyset pagination (stable, unique tiebreaker):**
```sql
SELECT id, reference_no, status, eta, created_at
FROM shipments
WHERE company_id = :company_id
  AND status = 'IN_TRANSIT'
  AND (created_at, id) < (:last_created_at, :last_id)   -- last row from previous page
ORDER BY created_at DESC, id DESC
LIMIT 20;
```
(Often written expanded: `created_at < :ts OR (created_at = :ts AND id < :id)`; with the composite index both forms let Postgres seek directly to the right position. Always include a unique tiebreaker or pages can skip/duplicate rows.)

- **OFFSET**: O(offset + limit), fine for small/admin pages; deep pages are slow and unstable under concurrent inserts.
- **Keyset**: O(log n + limit), stable under inserts, no random access to page 500 — use infinite scroll/"next page"; use a covering index/`INCLUDE (status, eta)` for index-only scans if measured.

**Don't fetch `SELECT *`** — list only needed columns and map to a slim response model.

### 4.4 N+1 queries
Symptom: one query for 20 shipments then 20 queries for each shipment's carrier/events. Happens with ORM lazy loading.
```python
# Bad (lazy load)
shipments = await session.scalars(select(Shipment).limit(20))
for s in shipments:
    print(s.carrier.name)   # fires a query per shipment

# Fix 1: explicit eager load
from sqlalchemy.orm import selectinload
shipments = await session.scalars(
    select(Shipment).options(selectinload(Shipment.carrier)).limit(20)
)

# Fix 2: batch IDs (if you don't need ORM graph)
rows = await session.execute(select(Carrier).where(Carrier.id.in_(carrier_ids)))
```
Detect via query count per request in tests/middleware or APM span count.

### 4.5 Other SQL-level optimisations
- Use `EXISTS` / `NOT EXISTS` instead of `IN (subquery)` in many cases; beware `NOT IN` with NULLs → returns no rows.
- Sargable predicates: don't wrap indexed columns in functions (`WHERE lower(email) = ...` needs an expression index; `WHERE created_at::date = ...` defeats the index — use range `created_at >= :day AND created_at < :day + interval '1 day'`).
- Only count when needed: `COUNT(*)` over millions per page load is expensive → cached counters, approximate counts, or "has next page" via `LIMIT page_size + 1`.
- Bulk insert with `COPY` for large imports; `INSERT ... ON CONFLICT` for upserts; execute in batches inside a transaction.
- Avoid long transactions holding locks; keep transactions short and lock scope small.
- Avoid unbounded `IN (...)` lists; chunk them.
- `ANALYZE` after large data changes; regular autovacuum; watch index bloat.
- Window functions/CTEs are fine, but materialised CTEs (PG 12+ can inline) may re-execute; check the plan.
- `UNION ALL` instead of `UNION` when duplicates aren't a concern (no sort/dedup).
- Avoid `ORDER BY RANDOM()` on big tables.

### 4.6 Schema / architecture-level scaling ladder
| Level | Trigger | Fix |
|---|---|---|
| Query | Slow plan, missing index, N+1 | Index, rewrite query, eager loading, keyset pagination |
| Schema | Table too big/slow | Normalise/denormalise deliberately, summary tables, materialised views, counters |
| Storage | Hundreds of millions of rows, old data cold | **Partition** by time/tenant; archive/detach old partitions; cold storage/warehouse |
| Reads | Primary CPU/connections saturated | Redis cache (TTL + invalidation + stampede protection), read replicas for listing/reporting, CDN for static |
| Writes | Primary can't keep up | Batch/async writes, queue, partition, reduce indexes, then **shard** by tenant/entity |
| Heavy work | Request blocked by CPU/IO | Celery workers, precompute, batch jobs, offline builds |
| Connections | Too many app workers | PgBouncer, smaller pools, reduce per-request connections |
| Multi-tenant noise | One customer dominates | Per-tenant rate limits/quotas, separate queues/workers, bulkheads |

### 4.7 What breaks at each stage (say this)
- **1M rows:** usually fine with basic indexes; N+1 and OFFSET start hurting.
- **100M rows:** single-table indexes still work but vacuum/storage/maintenance grow; partition time-series (events/audit), archive old data; materialise dashboard aggregates; cache.
- **1B+ rows / high QPS:** partition + shard by tenant or entity, keep transactions scoped to one shard; CQRS/read models for cross-tenant analytics; Kafka/CDC to warehouse; avoid cross-shard joins on the hot path.
- Always mention **measurement** and **reversibility** ("add index concurrently, monitor write impact, roll back if needed").

### 4.8 "Optimise this query" mini-framework
1. State what the query returns and its cardinality.
2. Check join keys are indexed; start from the most selective filter.
3. Push filters early, avoid functions on indexed columns, avoid `DISTINCT` masking a duplicate join.
4. Confirm sort order matches an index; add composite `(equality cols, range/sort col)`.
5. Estimate rows scanned vs returned; compare with `EXPLAIN (ANALYZE, BUFFERS)`.
6. Say the trade-off: index speeds reads, slows writes and uses storage.

---

## 5. DBMS core (SQL + transactions + indexing + scale)

### 5.1 SQL vs NoSQL vs graph — choosing
| Option | Strength | Use when | Watch out |
|---|---|---|---|
| **PostgreSQL (relational)** | ACID transactions, joins, constraints, rich SQL, JSONB | Core business data: users, RFQs, bids, shipments, invoices, payments | Sharding/very high write throughput requires work |
| **Redis** | In-memory speed, TTL, atomic ops | Cache, counters, locks, rate limits, leaderboards, pub/sub | Volatile/eviction; not complex query store |
| **MongoDB/document** | Flexible schema, horizontal scaling | Rapidly changing/semi-structured documents, catalog-like data | Duplication, weak joins, app-enforced integrity unless carefully designed |
| **Neo4j/graph** | Multi-hop relationships, path queries | Supplier–lane–carrier–route recommendations, fraud rings, dependencies (GoComet: good to have) | Another system to keep in sync; don't replace Postgres source of truth |
| **Elasticsearch/OpenSearch** | Full-text search, geospatial facets | Search over shipments/places/logs | Near-real-time, not source of truth |
| **Kafka** | Durable event log/streaming | Event pipelines/analytics/replay | Not a request-response DB |
| **Warehouse (Snowflake/BigQuery/ClickHouse)** | OLAP on huge data | Reports/aggregations | Not OLTP |

**Answer line:** *"Start with PostgreSQL as the transactional source of truth. Add Redis for hot reads/coordination, a search index if full-text/faceted queries demand it, a graph DB only if multi-hop relationship queries are core, and a warehouse/CDC for analytics. Avoid polyglot persistence unless the access pattern justifies it."*

### 5.2 SQL logical order of execution
```
FROM / JOIN → WHERE → GROUP BY → HAVING → SELECT (aliases, window functions)
→ DISTINCT → ORDER BY → LIMIT / OFFSET
```
Consequences: `WHERE` cannot use SELECT aliases (except in some DBs); `HAVING` filters groups; window functions run after `WHERE`/`GROUP BY` but before `ORDER BY`; `ORDER BY` can use SELECT aliases. Know this cold — it comes up with "why can't I use alias in WHERE?" and `GROUP BY` questions.

### 5.3 Joins + join algorithms
- **INNER** matching rows only · **LEFT** all left + matched right (NULLs) · **RIGHT** mirror · **FULL OUTER** all rows · **CROSS** Cartesian · **SELF** table to itself · **SEMI/ANTI** `EXISTS`/`NOT EXISTS`.
- Algorithms: **nested loop** (good when inner side indexed/small), **hash join** (large unsorted inputs, equality join), **merge join** (sorted inputs, range/inequality joins can use merge). Indexes turn nested loop lookups cheap.
- Join on indexed keys; composite indexes support join + filter.
- Anti-join patterns: `LEFT JOIN ... WHERE right.id IS NULL` or `NOT EXISTS`; beware `NOT IN` when the subquery returns NULL.
- Duplicate rows can arise from 1:N joins → use `DISTINCT` deliberately or pre-aggregate; don't use `DISTINCT` to hide a wrong join.

### 5.4 Indexing deep dive
**What it is:** an auxiliary ordered structure (default **B-tree** in PostgreSQL; also Hash, GIN, GiST, BRIN) mapping key values → row locations. Turns O(n) scans into O(log n) lookups/range scans.

**Command patterns:**
```sql
CREATE INDEX idx ON shipments (company_id, status, created_at DESC, id DESC); -- composite
CREATE INDEX idx ON bids (rfq_id, carrier_name, submitted_at DESC) WHERE status = 'ACTIVE'; -- partial
CREATE INDEX idx ON bids (rfq_id, total_price) INCLUDE (carrier_name, submitted_at); -- covering
CREATE INDEX idx ON users (lower(email));          -- expression index → query must match expression
CREATE UNIQUE INDEX idx ON bids (rfq_id, idempotency_key); -- enforce idempotency
CREATE INDEX idx ON events USING BRIN (event_time); -- huge append-only time-ordered table
EXPLAIN (ANALYZE, BUFFERS) SELECT ...;              -- measure plan before/after
```
- **Composite index `(a, b, c)`:** leftmost-prefix rule — serves filters on `a`, `(a,b)`, `(a,b,c)`, and ordering that matches the index on those prefixes. Not efficiently usable for `b` or `c` alone. Equality columns first, then range/sort columns (e.g. `(company_id, status, created_at DESC, id DESC)`).
- **Covering index / `INCLUDE`:** query is answered from the index alone (index-only scan) if visibility map allows; reduces heap fetch. Small `INCLUDE` columns only.
- **Partial index:** index only hot subset (e.g. active shipments, unprocessed outbox rows) → smaller, cheaper writes; query predicate must match to use it.
- **Expression index:** for `lower(email)`, `(payload->>'status')`, etc.; query must use the same expression to match.
- **Unique constraint/index:** enforces business rules (reference ID, one active row, one extension per bid, idempotency key); also gives a fast lookup. Remember: multiple NULLs are allowed in a standard UNIQUE (Postgres) — use `NULLS NOT DISTINCT` (PG 15+) or partial index if needed.
- **Primary key:** unique + non-null; in InnoDB it's clustered (rows stored with PK) while PostgreSQL uses a heap + separate indexes; don't overclaim "clustered index in Postgres" — mention `CLUSTER` is a one-time rewrite.
- **Foreign key:** enforces referential integrity, but **PostgreSQL does not auto-create an index on the FK column** — index it yourself if you join/delete by it. `ON DELETE CASCADE/RESTRICT/SET NULL`.
- **GIN:** JSONB containment, arrays, full-text search. **GiST:** ranges/geometry, exclusion constraints (e.g. no overlapping bookings using `tstzrange` + `EXCLUDE USING gist`). **BRIN:** very large append-only tables with correlated physical order (tiny index, lossy). **Hash:** equality only; rarely needed — B-tree is the default.
- **When indexes hurt:** every INSERT/UPDATE/DELETE maintains all indexes → write amplification, WAL, storage, vacuum work; low-selectivity columns (e.g. boolean) alone aren't useful; too many overlapping indexes; small tables (seq scan is cheaper). Drop unused indexes.
- **When an index is not used:** function on column, implicit type cast, leading wildcard `LIKE '%foo'`, `OR` across poorly indexed columns (often), stale stats, low selectivity, query returns most of the table, order mismatch. Check `EXPLAIN`.
- **Maintenance:** `ANALYZE` updates planner stats; autovacuum removes dead tuples/bloat after MVCC updates/deletes; `pg_stat_user_indexes` shows unused indexes; `CREATE INDEX CONCURRENTLY` avoids blocking writes (cannot run inside a transaction block).

### 5.5 ACID, isolation levels, anomalies
**ACID:**
- **Atomicity:** all statements in a transaction commit or none (WAL + undo/rollback).
- **Consistency:** constraints/application invariants hold before and after; note ACID "C" ≠ CAP "C".
- **Isolation:** concurrent transactions don't see each other's partial work; controlled by isolation level/MVCC/locks.
- **Durability:** committed data survives crashes (WAL fsynced; replication for machine loss).

**Isolation levels (SQL standard / PostgreSQL behaviour):**
| Level | Dirty read | Non-repeatable read | Phantom read | Notes |
|---|---|---|---|---|
| Read Uncommitted | possible | possible | possible | Not offered in PG (treated as Read Committed) |
| **Read Committed** (PG default) | no | possible | possible | Each statement sees a fresh snapshot of committed data |
| **Repeatable Read** | no | no | possible (standard); PG snapshot also avoids phantoms | PG can abort with serialization error if conflicting update |
| **Serializable** | no | no | no | As if transactions ran serially; abort with `40001` → **retry** |

**Anomalies to name:**
- **Dirty read:** reading uncommitted data from another transaction.
- **Non-repeatable read:** same row read twice returns different values because another transaction committed an update.
- **Phantom read:** same range query run twice returns new rows inserted by another transaction.
- **Lost update:** two transactions read the same value and both write increments → one overwrites the other (e.g. `stock = stock - 1` race). Fix: atomic `UPDATE ... SET stock = stock - 1`, row lock, or optimistic version check.
- **Write skew:** two transactions read overlapping data and write disjoint rows, jointly violating an invariant (e.g. two doctors both go off-call when at least one must remain). Fix: `SERIALIZABLE` (retry) or explicit locking/materialised conflict.

**MVCC in PostgreSQL:** updates create new row versions; old versions remain visible to older snapshots and are cleaned by `VACUUM`. Readers don't block writers and vice versa (mostly); `SELECT ... FOR UPDATE` takes row locks for write-intent transactions. Long transactions delay vacuum → bloat.

### 5.6 Concurrency control: locks, deadlocks, race conditions
- **Pessimistic locking:** `SELECT ... FROM rfqs WHERE id = :id FOR UPDATE;` locks the row until commit. Serializes concurrent writers for that RFQ. Add `NOWAIT`/`SKIP LOCKED`/`lock_timeout` as appropriate. `SKIP LOCKED` is great for job queues.
- **Optimistic concurrency:** read `version`; `UPDATE ... SET version = version + 1 WHERE id = :id AND version = :old`; if 0 rows affected → conflict/retry. Good for low-contention edits (RFQ settings, profile), not for high-contention auctions unless retry loop.
- **Atomic updates:** `UPDATE accounts SET balance = balance - :amt WHERE id = :id AND balance >= :amt` avoids read-modify-write race in app.
- **Unique constraints** are a concurrency primitive: `INSERT ... ON CONFLICT DO NOTHING` prevents duplicate bids/rows/extension logs.
- **Advisory locks** (`pg_advisory_xact_lock`) for application-level coordination not tied to a row; distributed lock in Redis only with TTL + token/fencing, not a correctness substitute.
- **Deadlock:** cycle of transactions each waiting for a lock held by another. Conditions (Coffman): mutual exclusion, hold-and-wait, no preemption, circular wait. PostgreSQL detects after `deadlock_timeout`, aborts one transaction with `40P01`; app should **retry** with backoff.
- **Prevent deadlocks:** consistent lock ordering (e.g. always lock RFQ then bid rows; order multi-row updates by PK); keep transactions short; acquire locks late; avoid user/network calls inside transactions; use timeouts (`SET LOCAL lock_timeout = '2s'`, `statement_timeout`); use one atomic statement where possible; `FOR UPDATE SKIP LOCKED` for workers. For auctions, a single RFQ row lock is the natural serialization point.
- **Race condition fixes:** mutex/atomic/CAS, immutable data, unique constraints, DB transaction + row lock, idempotency keys, single-writer per aggregate; test with concurrent threads/processes.

### 5.7 Normalization and denormalization
- **1NF:** atomic columns, no repeating groups/multi-valued cells (use child table/JSONB only deliberately).
- **2NF:** 1NF + no partial dependency on part of a composite key.
- **3NF:** 2NF + no transitive dependency (non-key column depending on another non-key column).
- **BCNF:** every determinant is a candidate key.
- **Denormalise** deliberately for read-heavy paths: summary counts, materialised views, copied carrier name into shipment event for history, precomputed leaderboard/cache. Cost: write complexity, staleness, consistency jobs. State the reason and who keeps it in sync.
- JSONB in PostgreSQL: good for flexible raw payloads (carrier webhook payload, OCR output) while keeping frequently queried/core fields as normalised columns with indexes. Don't dump the whole domain in one JSON blob.

### 5.8 Keys, constraints, NULLs, types
- PK vs UNIQUE: PK non-null and one per table; UNIQUE allows multiple NULLs in PG (unless `NULLS NOT DISTINCT`).
- FK actions: `RESTRICT`/`NO ACTION` (protect parent), `CASCADE` (delete children), `SET NULL`.
- CHECK for domain invariants (`amount >= 0`, `forced_close > initial_close`, `total = freight + origin + destination`), NOT NULL + defaults.
- Prefer **NUMERIC/DECIMAL** for money (never float); minor-unit integers also fine. `TIMESTAMPTZ` in UTC for instants, `DATE` for dates, `INTERVAL` for durations. `TEXT` over arbitrary `VARCHAR(n)` in PG unless a length limit is a real business rule.
- UUID vs BIGINT: `BIGINT IDENTITY` compact/index-friendly; random UUIDv4 large and random (index bloat/fragmentation); UUIDv7/ULID time-ordered if UUIDs are needed for distributed generation/external exposure. Don't expose sequential IDs if enumeration is a risk (or accept it and authorise every access).
- `NULL` semantics: `NULL = NULL` is unknown; use `IS NULL`; `COUNT(col)` skips NULLs; `COALESCE`; `NOT IN` with NULL returns no rows → use `NOT EXISTS`.
- Soft delete (`deleted_at`): preserves audit/history, but every query must filter and unique constraints need partial indexes (`UNIQUE (email) WHERE deleted_at IS NULL`).

### 5.9 Replication (read scaling + high availability)
- **Primary → replica(s)** streaming WAL (physical replication) or logical replication per table.
- **Asynchronous** (default): commit returns before replica receives → **replication lag** → stale reads. **Synchronous**: primary waits for replica ack → lower durability risk, higher write latency.
- Use cases: read replicas for dashboards/lists/reporting; failover standby for HA; cross-region replica for DR/local reads.
- **Read-your-writes problem:** user writes then immediately reads from a lagging replica and doesn't see the change. Fixes: route that read to primary; sticky primary for a short window; track LSN/write timestamp and wait for replica to catch up; client passes last-seen version; for critical flows (bid accepted → show leaderboard) read from primary or compute from the write response.
- **Replication ≠ backup:** backups/PITR (point-in-time recovery) still needed; test restore. Failover needs orchestration (Patroni/managed service) and app reconnect logic.
- Replication does **not** scale writes — all writes still hit the primary.

### 5.10 Partitioning vs sharding
| | Partitioning | Sharding |
|---|---|---|
| What | Split a large table into smaller pieces (usually within one DB instance) | Split data across multiple independent DB instances/nodes |
| Types | RANGE (time), LIST (region/status), HASH (tenant_id) | Hash/range/list/directory-based; consistent hashing with virtual buckets |
| Benefits | Smaller indexes, partition pruning, easy archive/drop of old partitions, parallel maintenance/vacuum | Scales storage + write throughput beyond one node; isolation/fault containment |
| Cost | Queries must include partition key to prune; more planning/migration work | Cross-shard joins/transactions become hard; resharding; distributed IDs; routing layer; rebalancing/hot shards |
| When | Time-series/events/audit/logs growing large | Single primary exhausted (write QPS/storage) even after indexing, caching, replicas, partitioning |

- PostgreSQL declarative partitioning:
```sql
CREATE TABLE shipment_events (
  id BIGINT GENERATED ALWAYS AS IDENTITY,
  shipment_id UUID NOT NULL,
  event_time TIMESTAMPTZ NOT NULL,
  payload JSONB NOT NULL,
  PRIMARY KEY (id, event_time)
) PARTITION BY RANGE (event_time);

CREATE TABLE shipment_events_2026_12 PARTITION OF shipment_events
  FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');
```
  Note: the partition key must be part of the primary key/unique constraints. Archive = detach/drop old partition (fast, avoids huge DELETE + vacuum).
- **Shard key** criteria: high cardinality, evenly distributed, present in most queries/transactions, stable (never changes), aligns with isolation boundaries → typically `tenant_id/company_id` (multi-tenant SaaS) or `user_id`/`rfq_id`. `created_at` alone often causes hot recent-shard; hash of tenant avoids range hotspots.
- Cross-shard queries: scatter-gather or precomputed aggregates; cross-shard transactions need 2PC/Saga or avoid by sharding by tenant so a transaction stays within one shard. Global unique IDs: Snowflake/UUIDv7/sequence-with-offset; directory table for code → shard routing (e.g. URL shortener).
- **Neo4j / search index / cache** are read models — PostgreSQL remains source of truth; sync via outbox/CDC; accept eventual consistency and idempotent replay.

### 5.11 Live data migration / changing existing data structure (reported)
> **Reported question (RogueWorkers 2026):** "If you had to change the data structure of existing data, how would you migrate the previous data and handle data flowing in during migration?"

**Expand → migrate → contract (zero/low downtime):**
1. **Expand:** add new column/table/index alongside old (nullable/defaulted, backward-compatible); deploy code that still reads old.
2. **Dual-write:** new writes write both old and new representations in the **same transaction** (or write to old + outbox → async projector to new); ensure any live event generated during migration is captured.
3. **Backfill:** copy historical rows in idempotent, rate-limited batches with a checkpoint: `WHERE id > :last AND migrated = false ORDER BY id LIMIT 5000` (or by PK ranges/updated_at). Can pause/resume; monitor lag/load; run on replicas/low traffic; use `UPDATE ... WHERE ...` in small transactions.
4. **Verify:** row counts, checksums, dual-read shadow comparison (read both, log mismatches, return old until confident).
5. **Switch reads:** feature flag/canary percentage; keep old path for instant rollback.
6. **Contract:** after soak/retention, stop writing old; drop old column/table in a later deploy. Use online DDL techniques:
   - `ALTER TABLE ... ADD COLUMN` nullable/defaulted is fast (PG 11+ constant default is metadata-only);
   - create indexes `CONCURRENTLY`;
   - add constraint `NOT VALID`, then `VALIDATE CONSTRAINT` (less blocking than validating all rows at once);
   - avoid long `ACCESS EXCLUSIVE` locks; set `lock_timeout` for migrations.
7. **Rollback plan + monitoring:** backfill progress, mismatch count, error rate, lag; feature flags to flip back; don't delete old data until confidence window passes.
8. **Distributed context:** exactly-once is impossible with at-least-once queues → idempotent writers using unique keys/upsert; outbox for reliable event publishing; version the schema/events.

### 5.12 SQL query bank (must be able to write by hand)
Assume `employees(id, name, dept_id, manager_id, salary)`, `departments(dept_id, dept_name)`, `users(id, name, email)`, `orders(id, user_id, created_at)`.

**Joins & self join**
```sql
-- employee + department
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON d.dept_id = e.dept_id;

-- employees earning more than their manager (self join)
SELECT e.name, e.salary, m.name AS manager, m.salary AS mgr_salary
FROM employees e
JOIN employees m ON m.id = e.manager_id
WHERE e.salary > m.salary;

-- employees per department, only departments with > 3 employees, highest first
SELECT d.dept_name, COUNT(*) AS headcount
FROM employees e JOIN departments d ON d.dept_id = e.dept_id
GROUP BY d.dept_name
HAVING COUNT(*) > 3
ORDER BY headcount DESC;

-- users with no orders (anti-join; safer than NOT IN with NULLs)
SELECT u.id, u.name
FROM users u
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.user_id = u.id);
```

**Top-N / ranking**
```sql
-- 2nd highest salary (NULL if no 2nd)
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Nth highest distinct salary (e.g. 3rd)
SELECT salary FROM (
  SELECT DISTINCT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
  FROM employees
) t WHERE rnk = 3;

-- top 2 salaries per department (keep ties: DENSE_RANK; exactly 2 rows: ROW_NUMBER)
SELECT * FROM (
  SELECT e.*, d.dept_name,
         DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
  FROM employees e JOIN departments d ON d.dept_id = e.dept_id
) t WHERE rnk <= 2;

-- running total of payments
SELECT id, amount,
       SUM(amount) OVER (ORDER BY paid_at, id) AS running_total
FROM payments;
```

**Duplicates, gaps, aggregates**
```sql
-- find duplicate emails
SELECT email, COUNT(*) AS cnt FROM users GROUP BY email HAVING COUNT(*) > 1;

-- delete duplicates keeping the lowest id (Postgres)
DELETE FROM users u
USING users d
WHERE u.email = d.email AND u.id > d.id;

-- employees earning above their department average
SELECT e.name, e.salary, e.dept_id
FROM employees e
WHERE e.salary > (
  SELECT AVG(x.salary) FROM employees x WHERE x.dept_id = e.dept_id
);

-- conditional aggregation
SELECT dept_id,
       COUNT(*) AS total,
       COUNT(*) FILTER (WHERE salary > 100000) AS high_earners
FROM employees GROUP BY dept_id;

-- gaps of more than 1 in order ids
SELECT id + 1 AS gap_start, next_id - 1 AS gap_end
FROM (SELECT id, LEAD(id) OVER (ORDER BY id) AS next_id FROM orders) t
WHERE next_id > id + 1;

-- seats with 3+ consecutive ids
SELECT MIN(id) AS start_id, MAX(id) AS end_id, COUNT(*) AS length
FROM (SELECT id, id - ROW_NUMBER() OVER (ORDER BY id) AS grp FROM seats) t
GROUP BY grp HAVING COUNT(*) >= 3;
```

**Intervals**
```sql
-- pairs of overlapping intervals per user (a.id < b.id counts each pair once)
SELECT a.user_id, COUNT(*) AS overlapping_pairs
FROM bookings a
JOIN bookings b
  ON a.user_id = b.user_id
 AND a.id < b.id
 AND a.start_date <= b.end_date
 AND b.start_date <= a.end_date
GROUP BY a.user_id;
```
For "count for each interval how many others overlap", self-join without `a.id < b.id` and `GROUP BY a.id`. State which question you're answering.

**Upsert / pagination / locking**
```sql
-- upsert counter
INSERT INTO counters (key, value) VALUES (:key, 1)
ON CONFLICT (key) DO UPDATE SET value = counters.value + 1;

-- keyset page
SELECT id, name, created_at FROM users
WHERE (created_at, id) < (:last_created_at, :last_id)
ORDER BY created_at DESC, id DESC
LIMIT 20;

-- claim jobs safely (Postgres)
SELECT id FROM jobs
WHERE status = 'PENDING'
ORDER BY created_at
LIMIT 10
FOR UPDATE SKIP LOCKED;
```

**Optimisation talking points for any query:** largest table, filter selectivity, indexed join keys, avoid `SELECT *`, avoid `DISTINCT` to hide wrong joins, avoid functions on indexed columns, `EXISTS` vs `IN`, check `EXPLAIN (ANALYZE, BUFFERS)`.

### 5.13 DBMS rapid-fire (one-line answers)
| Question | Answer |
|---|---|
| DELETE vs TRUNCATE vs DROP | DELETE: row-by-row, WHERE allowed, triggers, rollback-able, slower; TRUNCATE: deallocates all rows fast, no WHERE, resets identity optionally, typically needs table lock; DROP: removes table structure + data |
| WHERE vs HAVING | WHERE filters rows before grouping; HAVING filters groups after GROUP BY (aggregates) |
| UNION vs UNION ALL | UNION removes duplicates (sort/hash cost); UNION ALL keeps all → use unless dedupe needed |
| INNER vs LEFT JOIN | Inner = matches only; LEFT = all left rows + NULLs where no match |
| EXISTS vs IN | EXISTS stops at first match and handles NULLs safely; IN builds a list (fine for small static lists) but `NOT IN` with NULL yields no rows |
| PK vs UNIQUE | PK = non-null unique identifier, one per table; UNIQUE allows multiple NULLs in PG and can exist many per table |
| Clustered vs nonclustered index | Clustered = table rows stored in index order (InnoDB PK); nonclustered = separate structure pointing to rows (Postgres heap indexes) |
| Composite index rule | Leftmost prefix; equality cols first, then range/sort; e.g. `(a,b,c)` helps `a`, `(a,b)`, `(a,b,c)`, not `b` |
| Covering index | Index includes all columns needed by query (`INCLUDE`) → index-only scan |
| Partial index | Index only rows matching a predicate; smaller/faster, predicate must match query |
| Why not index every column? | Writes maintain every index, more storage, WAL, vacuum overhead; planner may not use low-selectivity indexes |
| B-tree vs hash index | B-tree supports equality + ranges + ordering; hash only equality (rarely worth it in PG) |
| GIN vs GiST vs BRIN | GIN: JSONB/arrays/full-text; GiST: ranges/geo/exclusion constraints; BRIN: huge append-only ordered data |
| MVCC | Multi-version concurrency control: updates create new row versions, readers see a consistent snapshot without blocking writers; VACUUM removes dead versions |
| ACID | Atomicity, Consistency, Isolation, Durability |
| Isolation levels | Read Uncommitted < Read Committed (PG default) < Repeatable Read < Serializable; higher = fewer anomalies, more retries/aborts |
| Dirty/non-repeatable/phantom | Read uncommitted data / same row changes between reads / same range query gains rows |
| Write skew | Two txns read overlapping data, write disjoint rows, jointly break invariant → Serializable or explicit lock |
| Optimistic vs pessimistic locking | Optimistic: version/CAS, retry on conflict, good for low contention; pessimistic: lock first (`FOR UPDATE`), blocks others, good for high contention correctness |
| Deadlock conditions | Mutual exclusion, hold-and-wait, no preemption, circular wait; break ordering/timeouts; DB aborts with 40P01 → retry |
| `FOR UPDATE SKIP LOCKED` | Lock and claim unlocked rows only → job queue pattern without workers fighting |
| Replication sync vs async | Sync waits for replica ack (safer, slower); async returns immediately (faster, risk of lag/data loss on failover) |
| Replication vs sharding | Replication copies data (read scaling/HA); sharding splits data (write/storage scaling) |
| Partition vs shard | Partition = split table inside one DB; shard = split across DB nodes |
| Shard key | High cardinality, uniform, stable, appears in common queries; e.g. tenant/company id |
| Materialized view | Precomputed query result stored physically; must be refreshed; good for dashboards, stale by design |
| View vs materialized view | View = saved query executed on read; materialized = stored snapshot refreshed periodically |
| WAL | Write-ahead log: changes written/fsynced to log before data pages → durability + crash recovery + replication stream |
| VACUUM / bloat | Reclaims dead tuple space and updates visibility map; long transactions/too few autovacuums cause bloat |
| N+1 query | 1 query for parents + N for children (lazy load); fix with joins/eager loading/batch fetch |
| Keyset vs OFFSET | Keyset seeks by last row's sort key, stable O(log n + limit); OFFSET scans/skips rows, slow at depth, unstable |
| Connection pooling | Reuse DB connections; PgBouncer transaction pooling for many app workers; avoid per-request connections |
| SQL injection prevention | Parameterised queries/ORM binds, never string concatenation; least-privilege DB user; validate input; escape only as defence-in-depth |
| Soft delete trade-offs | Keeps history/audit but queries must filter, indexes/unique constraints need partial indexes, data grows; hard delete for ephemeral data |
| `COUNT(*)` cost | Full scan of matching rows (index-only if lucky); expensive on large tables → counters/approximates for UI |
| Foreign key index in PG | Not created automatically on referencing column — add it if you join/delete by FK |
| `NULL` gotchas | `NULL = NULL` unknown; `COUNT(col)` ignores NULL; `NOT IN` with NULL yields empty; use `IS NULL`, `COALESCE`, `NOT EXISTS` |
| Money type | `NUMERIC(14,2)` or integer minor units; never FLOAT/REAL |
| Timestamps | Store `TIMESTAMPTZ` in UTC; convert at display; never trust client clock for server rules |
| Graph DB use | Multi-hop relationships (supplier→lane→carrier→route, recommendations/fraud); keep Postgres transactional source of truth |
| Multi-tenancy options | Shared tables + `tenant_id` (cheap, every query must filter, RLS helps) vs schema-per-tenant vs DB-per-tenant (isolation, heavier ops); pick based on compliance/size |
| OLTP vs OLAP | OLTP: short transactions, point reads/writes, normalised; OLAP: big scans/aggregations, columnar/warehouse, denormalised |
| CAP / PACELC | Under partition choose Consistency or Availability; else trade Latency vs Consistency |
| BASE | Basically Available, Soft state, Eventual consistency — NoSQL/distributed systems alternative framing |

---

## 6. Reported system design & LLD questions — model answers

> Format for each: **what they ask → clarifying questions → design/answer → deep dive/trade-offs**. Adapt length to time available.

### 6.1 Design an RFQ / quotation system with British Auction bidding (Full-stack HLD + scalability)
**Reported context:** GD Full Stack Developer Intern – Python (FastAPI) + React (12 Nov 2026), R2 System Design + Scalability; also the closest match to the 24h British Auction assignment. Full requirement + extension algorithm + complete DDL are in `gocomet hackathon british auction explained.md` (§0 schema, §3 algorithm). Here is how to present it as an HLD.

**Clarify:** buyer creates RFQ with start/close/forced close + trigger window X + extension Y + trigger flags; suppliers submit quotes (carrier, freight/origin/destination charges, transit days, validity); public L1/L2/L3 ranking; automatic extension in last X minutes; never past forced close; listing + details pages + activity log. Assume single currency, server UTC, unauthenticated demo or simple role auth.

**Functional requirements:** create RFQ (validation), list auctions (current lowest bid, current close, forced close, status), details (sorted bids/ranks, quote details, config, activity log), submit quote, auto-extend per triggers, enforce forced close, reject invalid bids.

**Non-functional:** correctness under concurrent bids (no double extension/rank corruption), low read latency, auditability, high availability for reads; p95 bid submit < 300 ms in demo; transactional integrity > fancy features.

**API:**
```
POST /api/v1/rfqs                  → create + validate; 201
GET  /api/v1/rfqs?cursor=&status=  → listing
GET  /api/v1/rfqs/{id}             → config + ranking + bids + activity + status
POST /api/v1/rfqs/{id}/bids        → submit quote; executes extension engine; 201 + updated state/extension result
GET  /api/v1/rfqs/{id}/activity    → optional separate feed
WS/SSE /api/v1/rfqs/{id}/stream    → optional live updates; polling every 2–5s is fine
```

**Schema (summary):**
- `rfqs(id, name, reference_id UNIQUE, bid_start_at, initial_bid_close_at, current_bid_close_at, forced_bid_close_at, pickup_service_date, trigger_window_minutes, extension_minutes, trigger_on_bid, trigger_on_any_rank_change, trigger_on_l1_change, created_at, updated_at)`
- `bids(id, rfq_id FK, carrier_name, freight_charge, origin_charge, destination_charge, total_price, transit_time_days, validity_date, submitted_at, created_at)` — append-only history, CHECK total = sum of charges, CHECK charges >= 0, transit > 0.
- `auction_extensions(id, rfq_id FK, bid_id UNIQUE FK, old_close_at, new_close_at, trigger_types, reason, created_at)` — append-only audit; `UNIQUE(bid_id)` enforces one +Y per bid event; CHECK `new_close_at > old_close_at`.
- Indexes: `bids (rfq_id, total_price, submitted_at, id)`, `bids (rfq_id, carrier_name, submitted_at DESC)`, `auction_extensions (rfq_id, created_at)`.
- **Ranking/L1/status are derived** from source-of-truth rows, not stored → can't go stale. (At huge scale derive a read model/cache, see below.)

**Bid submission (single DB transaction):**
1. `SELECT ... FROM rfqs WHERE id = :id FOR UPDATE` — lock this RFQ's row; different RFQs proceed in parallel.
2. `now = DB/server UTC` (not client time); reject if before start, at/after current close, or at/after forced close.
3. Validate quote fields; compute `total`; check supplier's new total is strictly lower than their own previous bid (assumption — document it).
4. Snapshot ranking (latest bid per `carrier_name`, ordered by total ASC, submitted_at ASC, id ASC); insert bid; recompute ranking.
5. If `now >= current_close - X minutes` (and before close): evaluate enabled triggers: bid received, any rank change, L1 supplier change. Collect reasons; **one +Y max per bid event** even if multiple triggers fire.
6. `new_close = min(current_close + Y, forced_close)`; if `new_close > current_close`, update `rfqs.current_bid_close_at`, insert extension row with old/new close, reason, trigger types. If already at forced close, no actual extension row (optional capped log elsewhere).
7. Insert bid/audit; commit. On error → rollback everything (no half-extended state).
8. Return new state so UI shows toast: "Extended to 6:05 PM — bid received in last 10 minutes".

**Time/status handling:** status derived on read: `ACTIVE` if started and `now < current_close`; `CLOSED` if `now >= current_close` and not at forced cap; `FORCE_CLOSED` if ended at forced close (`current_close == forced_close`); optional `UPCOMING` if before start. No cron is needed to flip status. If you want "auction closed" notifications, a Celery ETA task can send them, but it must **re-check** current close in DB because the auction may have extended — DB check in `submit_bid` is the only authority.

**Caching / real-time at scale:**
- Listing/detail reads: cache in Redis with short TTL (1–3 s) or a read model; **never** use cache for bid acceptance/close checks.
- Leaderboard: indexed query is tiny per RFQ; optionally maintain Redis sorted set `ZADD rfq:{id}:bids score=total member=bid_id` (score needs careful encoding/tie-break; Postgres remains truth) for O(log n) rank reads at huge fan-out.
- Live updates: WebSocket/SSE with Redis pub/sub backplane, or polling every 2–5 s; clients compute countdown from server-provided `current_bid_close_at` + `server_now` offset.
- Do not serve critical post-write reads from an async replica (lag can show old close time/leaderboard); route to primary or wait for LSN.

**Scale/failure discussion:**
- Hot RFQ: all bids for one RFQ serialize on its row lock — that's correct and fine at hackathon scale (hundreds/thousands of bids); different RFQs scale horizontally. For extreme write throughput, partition/queue bids per RFQ (single-writer actor) and batch rank updates, but correctness first.
- Read scale: index-backed leaderboard/list queries, replicas for listing, cache, archive old RFQs; `bids`/`extensions` append-only → partition by time if huge.
- Idempotency: `Idempotency-Key` on bid submit + unique `(rfq_id, idempotency_key)` → network retry doesn't double-insert or double-extend.
- Observability: bids/RFQ, extensions, p95 submit latency, lock waits, trigger counts; audit log gives full explainability.
- Security: authenticate buyer/supplier, authorize supplier acts as their carrier, validate inputs server-side, rate-limit bid submissions, parameterised SQL.

**One-liner trade-offs:** strong consistency per RFQ via row lock vs availability/latency; derived ranks vs stored ranks (derived avoids drift, costs sort per read); caching for reads vs authoritative transaction; one extension per bid event (simple, predictable) vs compounding triggers (rejected as exploit-prone).

---

### 6.2 Design a shipment tracking dashboard / logistics platform (GoComet domain)
**Reported context:** GD Full Stack Intern (Nov 2026) R2 System Design + Scalability; GoComet product context (GoTrack/GoShipment).

**Clarify:** B2B multi-tenant; shipper ops users see shipments/predictive ETAs/exceptions; carriers send tracking events via webhook/API; documents (invoice, BL, packing list); notifications; dashboard filters by status/lane/customer; read-heavy.

**APIs:**
```
GET  /api/v1/shipments?cursor=&status=&lane_id=&q=&eta_from=&eta_to=
GET  /api/v1/shipments/{id}                → summary + latest events + documents
GET  /api/v1/shipments/{id}/events?cursor= → timeline (cursor pagination)
POST /api/v1/internal/shipments/{id}/events → carrier webhook/internal ingestion (signature verified)
POST /api/v1/shipments/{id}/documents/presign → signed upload URL
GET  /api/v1/shipments/summary             → cached counts by status/exceptions
```

**Schema:**
- `shipments(id, company_id, reference_no, shipper_id, carrier_id, lane_id, status, origin_port, dest_port, etd, eta, created_at, updated_at, version)` — current projection for fast reads.
- `shipment_events(id, shipment_id, company_id, event_type, location, event_time, received_at, carrier_event_id, payload JSONB)` — append-only; `UNIQUE(carrier_id, carrier_event_id)` for dedupe.
- `shipment_documents(id, shipment_id, company_id, key, filename, content_type, size, checksum, status, uploaded_at)`.
- `companies/users` for tenancy; optional `lanes`, `ports`.
- Indexes: `shipments (company_id, status, eta)`; `shipments (company_id, created_at DESC, id DESC)`; `shipment_events (shipment_id, event_time, id)`; `shipment_events` partition by month when huge; `(company_id, ...)` on every hot query to isolate tenants.

**Write flow (carrier webhook):**
1. Verify signature/token; parse payload; validate with Pydantic.
2. Insert event with dedupe unique constraint (idempotent if carrier retries) and update `shipments` projection status/eta in **one transaction**; optionally write outbox row.
3. Publish domain event asynchronously (outbox relay or Celery after commit) → notifications, exception detection, analytics.
4. Respond **200/202 quickly** (<200 ms); never do heavy parsing or outbound calls inline.
5. Invalid carrier retries: exponential backoff on their side; our dedupe ensures single effect; dead-letter for poison payloads.

**Read flow:** dashboard uses indexed filters + keyset pagination on `shipments`; summary counts from Redis / counter table; detail reads shipment + recent events (limit N); list pages hit read replicas or cache. Full event history loaded via cursor.
- Search by reference/container with Postgres trigram/full-text (`pg_trgm`/`tsvector` GIN) initially; OpenSearch if cross-entity faceted search is needed.
- Documents/uploads via pre-signed multipart URLs, stored in object storage, metadata in DB; invoice parsing async via Celery (OCR/LLM), result `parsed_json JSONB` + status.

**Real-time:** WebSocket/SSE for ops dashboard to show new events/exceptions. Multiple API instances → Redis pub/sub backplane; connection gateway authenticates JWT and subscribes to `company:{id}` channels. Polling fallback every few seconds. Ensure authorisation per company; never broadcast other tenants' events.

**Scale/bottlenecks:** events table is the giant → time partitioning + archive; dashboard projection avoids `GROUP BY` over all events per load; read replicas for listing/reporting; cache summary; Celery workers scale independently; per-tenant rate limits so one carrier's webhook flood doesn't starve others (separate queues/bulkhead); multi-AZ DB + PITR backups; DR via cross-region replica.

**Observability:** ingestion lag, webhook failure rate, duplicate rate, time-to-visible in dashboard, queue depth, DB slow queries, replication lag. Audit trail for status changes (who/what/when) separate from debug logs.

**Trade-offs:** precomputed `shipments.status` projection can drift → single transaction with event insert + rebuildable from events; eventual notifications acceptable; replica reads can lag → route "just updated" reads to primary or show "syncing" indicator.

---

### 6.3 Design word suggestion / autocomplete for keyboards
**Reported:** GfG – GoComet Backend Developer Internship + Full Time (Oct 2024), Round 3 System Design.
**Clarify:** on-device vs server; suggestions for current prefix; top-k by frequency/recency; personalisation; multilingual; latency target (<50 ms ideally); offline support.
**Core DS:** **Trie** (prefix tree) with node = `children{char: Node}`, `is_word`, `top_k` precomputed suggestions (word, score). Query: walk prefix in O(L) then return `top_k` at that node. Rank by score = α·global frequency + β·recency decay + optional personalisation. Compress via radix tree/DAWG for memory; alternatively hash map prefix → top-k.
**Build & update:** offline batch job computes trie snapshot from typing/search logs (aggregate counts, sort, top-k per node), version it, push to app clients/edge and load server. Incremental updates via queue/streams update counts; periodic rebuild (e.g., hourly/daily) to keep trie consistent; blue/green versioned index files. Per-user personalisation small local trie/recent-words list merged at query time.
**Architecture:** client local trie for instant common prefixes; API `GET /suggest?prefix=&locale=&limit=10` hits Redis cache → trie server / precomputed map; CDN for static snapshot chunks; server sharding by language/region or hash of prefix; popular prefix cache.
**Quality:** typos via edit-distance/trigram fallback; next-word prediction separate model; cases/diacritics normalization; privacy — anonymise/aggregate logs, opt-in personalisation; handle new words/slang via incremental counts.
**Trade-offs:** precomputed top-k makes reads O(L) but stale until rebuild; full personal trie expensive; always return sensible fallback (recent/popular word).

**Code sketch (interview):**
```python
class TrieNode:
    __slots__ = ("children", "top")
    def __init__(self):
        self.children = {}   # char -> TrieNode
        self.top = []        # [(score, word)] precomputed top-k

class Autocomplete:
    def __init__(self, k=5):
        self.root = TrieNode(); self.k = k
    def add(self, word, score):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        # simplest: rebuild top lists offline; online insertion can keep heap per node
    def suggest(self, prefix):
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if not node: return []
        return [w for _, w in node.top]
```

---

### 6.4 Design a URL shortener
**Reported:** OpenGrind – GoComet most asked in last 12 months (Dec 2026).
**Clarify:** create short link + redirect; custom alias? expiry? analytics? read:write ratio is huge (100:1+); availability > strict consistency.
**API:**
```
POST /api/v1/urls   {long_url, custom_alias?, expires_at?} → 201 {code, short_url}
GET  /{code}         → 302 Location: long_url (301 if no analytics); 404 unknown/expired
GET  /api/v1/urls/{code}/stats
DELETE /api/v1/urls/{code}   (soft disable)
```
**Key generation:** base62 encode integer ID/counter; 7 chars ≈ 3.5 trillion. Counter allocated in ranges from DB sequence/Redis/Zookeeper to app nodes → no collisions, deterministic; add offset/shuffle to avoid guessable sequential aliases. Alternative hash(long_url + salt) and retry collision; or custom alias with UNIQUE constraint. Do not use random collision-prone 6-char strings at scale without uniqueness check/retry.
**Schema:** `urls(id BIGINT PK, code TEXT UNIQUE NOT NULL, long_url TEXT NOT NULL, owner_id, created_at, expires_at, is_active BOOLEAN)` + `click_events` stream/aggregates. Index on `code` unique (also serves lookups).
**Read flow:** `GET /{code}` → Redis cache `code → url` → DB on miss → cache with TTL → validate active/expiry → 302. Analytics: publish click event (Kafka/Redis Stream/Celery) asynchronously; aggregate counts periodically — don't write a DB row per click synchronously. 301 vs 302: 301 lets browsers cache (less load, inaccurate analytics); 302 keeps tracking.
**Scale:** redirects read-heavy → Redis + read replicas or sharded PostgreSQL by hash(code) / ID ranges; app stateless behind LB; CDN can't cache arbitrary redirects unless edge key-value; rate-limit creation per API key/IP; scan/malware blocking via Safe Browsing/allowlist; cleanup expired links via lazy check + periodic job or TTL table; abuse reporting. Return 404 for disabled/expired (don't leak). If code→shard directory: small lookup table or deterministic shard = hash(code) % N.
**Trade-offs:** sequential IDs compact but enumerable (offset/scramble); random codes need collision checks; strong consistency for custom alias uniqueness (DB unique constraint) vs eventual cache.

---

### 6.5 Design Google Maps
**Reported:** GD – GoComet SDE (Oct 2023), system design round "design google map".
**Clarify & scope:** pick 2–3: place search/geocoding, directions/routing, live traffic/ETA, map tiles. At scale: billions of tiles/day, huge road graph, location queries, updates.
**High-level components:**
```
Client → API gateway / edge
  ├→ Tile service → CDN (pre-rendered vector/raster tiles by z/x/y; immutable, cacheable)
  ├→ Place/Search + Geocoding service → geospatial index (H3/geohash/S2/QuadTree + inverted text index / Elasticsearch)
  ├→ Routing service → road graph + contraction hierarchies / A* / time-dependent weights
  ├→ Traffic ingestion (Kafka/stream processing) → update edge speeds → routing + ETA service
  └→ Location/live services (optional) → streaming updates, nearby search
```
**Place search:** index places by name/category + geo cell; query nearby via geohash/H3 cell + neighbor cells, filter/rank by distance, rating, personalisation; text match in inverted index; cache popular queries (prefix + city) in Redis; shard index by region.
**Routing:** graph: nodes intersections, edges road segments with length, speed limit, one-way, turn restrictions; **Dijkstra** baseline, **A*** with straight-line heuristic; at planet scale precompute **contraction hierarchies / ALT landmarks** or partition-based routing; time-dependent edge weights from live traffic + historical patterns; cache frequent routes/CDN; return alternatives; ETA model uses historical speeds + live updates.
**Tiles:** pre-render at zoom levels 0–20; served from CDN; versioned map data; only update affected tiles. Vector tiles reduce bandwidth.
**Live traffic:** stream GPS probes/phone locations → aggregate speeds per segment (privacy-preserving/anonymised) → Kafka → stream processor → edge weights. Accept eventual consistency (seconds–minutes stale); availability preferred; degrade to historical speeds if live feed unavailable.
**Scale/DR:** partition data by region/geo cell; replicate graph/index; read-only replicas; multi-region serving near users; routing across regions requires boundary graph connections; incremental map/traffic updates; monitor latency, tile cache hit ratio, routing p95, traffic lag.
**Trade-offs:** exact shortest path with live traffic costs compute → precomputation/caching trade freshness; slightly stale ETA acceptable; offline maps snapshot trade freshness for availability.

---

### 6.6 Design a multi-region ride-sharing application (HLD)
**Reported:** Dataford 2026 GoComet Software Engineer guide.
**Clarify:** riders request rides; drivers broadcast location; matching nearby driver; trip lifecycle; pricing/surge; payments/notifications; multi-city/country; strong correctness for matching/payments, eventual for live location/ETA.
**Core components:** Rider/Driver app → API gateway/WebSocket gateway → Location service, Matching service, Trip service, Pricing, Payment, Notification. Geospatial store: Redis GEO / H3 cells / PostGIS; trip DB (Postgres) sharded by city/region; Kafka for location/event streams; Redis pub/sub for live updates.
**Driver location flow:** driver app sends location every 2–5 s → WebSocket gateway → in-memory geo store (H3 cell → driver IDs; Redis GEOADD) with heartbeat TTL; historical trips sampled into DB only. Don't write every ping to Postgres.
**Matching flow:** rider request → find candidate drivers in nearby H3 cells (expand ring if few) → filter availability/vehicle type/rating → send offers to top N drivers with timeout → first accept wins → atomically reserve driver:
```sql
UPDATE drivers SET status = 'RESERVED', current_trip_id = :trip
WHERE id = :driver_id AND status = 'AVAILABLE';
-- 1 row updated → success; else offer next driver
```
(Or conditional Redis/DB lock with fencing token.) Create trip row in `REQUESTED/ASSIGNED` state atomically; cancel outstanding offers. Idempotency key on request prevents double booking.
**Trip state machine:** `REQUESTED → ASSIGNED/DRIVER_ARRIVING → DRIVER_ARRIVED → IN_PROGRESS → COMPLETED` plus `CANCELLED`; append state transitions to `trip_events` (audit); persist version for optimistic concurrency; payments idempotent; receipts async.
**Multi-region:** **cell-based architecture** — each city/region is a cell with its own API, Redis, DB shard, matching workers; users routed to their current city cell via global routing/GeoDNS; trip data pinned to the cell where it started (if rider travels, requests for active trip still route to trip's cell); global services (auth, user profile, payments) replicated; cross-region event stream (Kafka) for analytics/notifications/late consistency; region failure → degrade outside trip, active trips handled via replicated state/emergency procedures. Keep per-region quotas.
**Scale/hot spots:** partition by city/H3; hot city shard → split cells by geohash; surge pricing per cell; matching queue per city; rate-limit location updates; horizontal WebSocket gateways with sticky by driver/trip or Redis backplane. Monitor match latency, offer acceptance, driver availability, location staleness.
**Trade-offs:** strong consistency for driver reservation (prevent double assignment) via atomic conditional update; eventual consistency for location/ETA; multi-region complexity only where needed.

---

### 6.7 Design social-media likes and comments counting
**Reported:** Dataford 2026 GoComet guide.
**Clarify:** posts by users; like/unlike (one like per user per post); comments (optionally threaded); display counts on feed/post; high read traffic; likes/comments can be eventually consistent for display.
**Schema:**
```sql
likes(post_id BIGINT, user_id BIGINT, created_at TIMESTAMPTZ,
      PRIMARY KEY (post_id, user_id));
comments(id BIGINT PK, post_id BIGINT, user_id BIGINT, parent_id BIGINT NULL,
         body TEXT CHECK (length(body) > 0),
         created_at TIMESTAMPTZ, deleted_at TIMESTAMPTZ NULL);
CREATE INDEX comments_post_time_idx ON comments (post_id, created_at, id);
post_counters(post_id BIGINT PRIMARY KEY, like_count BIGINT DEFAULT 0,
              comment_count BIGINT DEFAULT 0, updated_at TIMESTAMPTZ);
```
- Composite PK `(post_id, user_id)` prevents duplicate likes and supports "did this user like" lookups.
- Index `(post_id, created_at, id)` serves comment pages with keyset pagination.
- For thread replies add index `(parent_id, created_at)`; fetch top-level comments then replies.
**Like/unlike flow (idempotent):**
- Like: `INSERT INTO likes ... ON CONFLICT DO NOTHING`; if inserted → `INCR post:{id}:likes` in Redis (or `UPDATE post_counters SET like_count = like_count + 1`). At scale Redis counter with periodic flush to DB; on read return DB count + Redis delta, or cache counts with TTL.
- Unlike: `DELETE ... WHERE post_id = :p AND user_id = :u`; if row deleted → decrement.
- Idempotent retry: repeated like does nothing; use unique constraint as source of truth.
- Reconcile job: recompute counts from `likes`/`comments` periodically to correct drift; show approximate counts ("1.2k") if acceptable.
**Feed/read scaling:** fan-out-on-write for normal users (insert post id into followers' timeline cache/table via queue workers), pull/merge for celebrity accounts (huge fan-out); hybrid threshold; timelines in Redis sorted sets with cursor; comments cache first page in Redis; read replicas. Cursor pagination not OFFSET.
**Abuse/moderation:** rate-limit likes/comments per user/IP, dedupe spam, async moderation queue, soft-delete for audit.
**Scale:** partition likes/comments by `post_id` (hash) or time; archive; avoid `COUNT(*)` per post in feed — use counters. Trade-offs: cached counters can drift from truth; eventual vs exact counts; fan-out write cost vs read cost.

---

### 6.8 Design large file uploads — 10 GB file, 1M users (failures above threshold)
**Reported:** LC – GoComet SDE-2 Technical (18 Jan 2025).
**Clarify:** file types/sizes (10 GB invoices/videos/logs), upload success requirement, resumability, security scanning, processing, multi-tenant quotas; target near-zero buffering in API.
**Key insight:** **never proxy the file through the API server.** API coordinates metadata/auth; bytes go client → object storage directly.
**Flow:**
1. `POST /api/v1/uploads` with `{filename, size_bytes, content_type, sha256}` → auth/tenant quota/rate limit → create `uploads` row (status `INITIATED`) → create S3/GCS multipart session → return `upload_id` + pre-signed URLs per part (or one per request for large # parts), expiry, part size.
   ```json
   {"upload_id":"...","part_size":52428800,"parts":[{"part_number":1,"url":"https://..."}]}
   ```
   Client may request part URLs in batches instead of all 200 at once.
2. Client uploads parts in parallel (4–8) directly to object storage, retries failed parts with backoff, collects ETags. 10 GB ÷ 50 MB = 200 parts (S3 supports up to 10k parts). Pre-signed URL scope limited to `tenant/{id}/uploads/{upload_id}/part-{n}`, short TTL.
3. `POST /api/v1/uploads/{id}/complete` with `[{part_number, etag}, ...]`; server/idempotent check verifies all parts + size/checksum (S3 computes ETag; verify stored checksum) → finalize object → status `UPLOADED` → enqueue processing (virus scan, OCR/parse, thumbnails) via Celery/queue; respond 202.
4. `GET /api/v1/uploads/{id}/status` → `INITIATED | UPLOADING | UPLOADED | SCANNING | PROCESSED | FAILED`; UI polls or subscribes SSE/WebSocket.
5. On failure/abort: `DELETE /api/v1/uploads/{id}` aborts multipart; storage lifecycle rule aborts incomplete multipart after N days.
**Why this fixes 10 GB failures:** API request size stays tiny (no body limit issue, no worker timeout), object storage handles multipart/resumable/retries/throughput; upload scales horizontally with storage service; presigned URLs expire quickly; retries don't restart whole upload.
**Security:** authenticate/authorise each step; validate tenant ownership of upload ID; verify content-type/size server-side after upload; scan for malware and quarantine; never execute uploaded files; signed short-lived download URLs / CDN only for public; checksum integrity; quota per tenant (10 GB × 1M users = 10 PB — budget/quota/retention essential!); encrypt at rest/TLS; audit logs.
**Scale/cost:** object storage lifecycle tiers (standard → infrequent → glacier/delete); dedupe optional by checksum; limit concurrent uploads per user; CDN for downloads; don't store blobs in Postgres; metadata DB indexes on `(tenant_id, status, created_at)`. Celery workers process asynchronously with idempotency (same upload processed once) and retries; dead-letter for poison files. Monitor completion rate, part failures, scan latency, storage/cost per tenant.

---

### 6.9 Rate limiting — one noisy client impacting others
**Reported:** LC – GoComet SDE-2 Technical (18 Jan 2025): "Your API is being hit by a high volume of requests from a single client, impacting other users. How do you mitigate it? What is the best-fit rate-limiting algorithm?"
**Layers:** API gateway/WAF coarse per-IP limits + app-level per API key/user/tenant/route cost weights; per-tenant quotas; concurrency caps (bulkheads) per downstream; circuit breakers; queue with backpressure; graceful degradation (shed low-priority traffic); return **429 Too Many Requests** with `Retry-After` and `X-RateLimit-Limit/Remaining/Reset` headers.
**Algorithm comparison:**
| Algorithm | How | Pros | Cons |
|---|---|---|---|
| Fixed window counter | Count per fixed minute; reset at boundary | Simple, low memory | Burst at window edges (2× allowed across boundary) |
| Sliding window log | Store timestamps of each request, drop old | Exact | Memory heavy per user |
| Sliding window counter | Weighted previous + current window | Good approximation, low memory | Approximate at edges |
| **Token bucket** | Bucket capacity = burst; tokens refill at steady rate; each request costs tokens | Allows controlled bursts, smooth average, O(1) state | Two parameters to tune; distributed needs atomic storage |
| Leaky bucket | Queue/bucket drains at constant rate | Smooth output | Bursts get queued/delayed, adds latency |

**Best fit:** **token bucket** per API key/user + separate bucket per tenant/route for weighted expensive endpoints (e.g., export/report costs 5 tokens, normal GET 1). E.g., capacity 100 burst, refill 20/s. If request exceeds bucket → 429 with `Retry-After`; expose headers.
**Distributed implementation:** Redis + **Lua script** (atomic read-refill-check-decrement) using Redis server `TIME`; key per scope with TTL; Redis Cluster sharding by key; fail strategy if Redis unavailable (fail-open for read-only low-risk endpoints with local fallback limit; fail-closed for auth/payment writes) — state decision.
```lua
-- KEYS[1]=bucket key; ARGV: capacity, refill_per_sec, cost
local capacity = tonumber(ARGV[1])
local refill = tonumber(ARGV[2])
local cost = tonumber(ARGV[3])
local t = redis.call('TIME')
local now_ms = tonumber(t[1]) * 1000 + math.floor(tonumber(t[2]) / 1000)
local data = redis.call('HMGET', KEYS[1], 'tokens', 'ts')
local tokens = tonumber(data[1]) or capacity
local last_ms = tonumber(data[2]) or now_ms
tokens = math.min(capacity, tokens + math.max(0, now_ms - last_ms) / 1000.0 * refill)
if tokens < cost then
  redis.call('HSET', KEYS[1], 'tokens', tokens, 'ts', now_ms)
  redis.call('PEXPIRE', KEYS[1], math.ceil(capacity / refill * 1000) + 1000)
  return {0, math.ceil((cost - tokens) / refill * 1000)}   -- allowed?, retry_after_ms
end
tokens = tokens - cost
redis.call('HSET', KEYS[1], 'tokens', tokens, 'ts', now_ms)
redis.call('PEXPIRE', KEYS[1], math.ceil(capacity / refill * 1000) + 1000)
return {1, 0}
```
- Edge cases: NAT/shared IPs (prefer API key + IP as combined signal, not IP alone); clock skew (use Redis TIME); hot key sharding if one key overwhelms a Redis shard; client retry storms (respect `Retry-After`, add jitter); differentiate 401/403 vs 429; don't rate-limit health checks; log/metric throttled counts; 429 response with consistent JSON.
- **If the noisy client is already in:** identify via metrics/logs (API key/IP, endpoint distribution), apply stricter quota / block temporarily, isolate with per-tenant queue/bulkhead, autoscale/limit concurrency for protection, contact/notify if abuse.

---

### 6.10 Deadlocks and race conditions in a multi-threaded system
**Reported:** LC – GoComet SDE-2 Technical (18 Jan 2025): "A system with multiple threads occasionally hangs due to deadlocks and some operations fail due to race conditions. How do you mitigate this? How do you detect the deadlock first?"
**Deadlock:** set of threads/transactions each waiting for a resource held by another, forming a cycle; none can proceed. Four necessary conditions: mutual exclusion, hold-and-wait, no preemption, circular wait. Remove any one.
**Examples to say:**
- Thread A locks `account1`, then waits for `account2`; Thread B locks `account2`, then waits for `account1`.
- DB: `UPDATE orders ...` then `UPDATE inventory ...` in opposite order in two requests.
- Lock upgrade: two transactions hold shared locks and both try to upgrade to exclusive.
- Auction race: two simultaneous bids both read close time, compute extension, both add Y → compounding bug (fix with row lock).
**How to detect first:**
- **Metrics/alerts:** latency spikes, request timeouts, threads stuck, lock wait time (`pg_locks`, `pg_stat_activity` with `wait_event_type='Lock'`); Postgres logs deadlock details after `deadlock_timeout`; app logs error codes `40P01` (deadlock) and `40001` (serialization failure).
- **Thread dump:** Python `faulthandler.dump_traceback_later(...)` or send SIGUSR1 (with faulthandler registered) / `py-spy dump --pid`; JVM `jstack`; `gdb`; `threading.enumerate()` + stack dump. Look for threads blocked in `lock.acquire()`/DB driver waiting.
- **DB view:** query `pg_stat_activity` for blocked PIDs and `pg_blocking_pids(pid)` (Postgres) or `pg_locks` joins to find wait-for chains; wait-for graph cycle detection is how DBs detect deadlocks. InnoDB `SHOW ENGINE INNODB STATUS`.
- **Reproduce in tests:** stress test with N concurrent threads/processes and instrument lock order; race detectors (TSan, Go `-race`); deterministic unit test using barriers/timeouts.
**Prevention / mitigation:**
1. **Consistent lock ordering** (e.g., always lock accounts by ascending id; lock RFQ row before touching bids); or acquire all needed locks once.
2. **Timeouts + retries:** `lock_timeout`/`statement_timeout`, `try_lock(timeout)`, retry transactions aborted with 40P01/40001 with exponential backoff + jitter.
3. **Reduce lock scope/time:** short transactions, no network calls/user input while holding locks, use atomic SQL / one statement.
4. **Choose concurrency strategy:** pessimistic row lock (`SELECT ... FOR UPDATE`) when contention is real and correctness matters (auction submit); optimistic `version` CAS when conflicts are rare; single-writer/actor/queue per aggregate to eliminate shared memory races.
5. **Avoid shared mutable state:** immutability, thread-local state, message passing (queue), actor model; in Python, the GIL does NOT make compound operations atomic (`x += 1` has read-modify-write race); use `threading.Lock`, `queue.Queue`, `concurrent.futures`, or DB constraints; for async code, don't `await` between read and write without a lock/transaction.
6. **DB constraints and unique indexes** resolve race conditions definitively: e.g. unique booking slot, unique `(post_id, user_id)` like, `UNIQUE(bid_id)` extension, conditional update `WHERE version = :v`.
7. **Concurrency tests** in CI; targeted load test; monitor p99 latency + deadlock counters after fix.
**Race condition examples/fixes:**
| Race | Symptom | Fix |
|---|---|---|
| Lost update on counter/balance | increments silently lost | atomic `UPDATE SET x = x + 1` / `FOR UPDATE` / Redis `INCR` |
| Check-then-act (seat available?) | double booking | unique constraint + transaction; atomic conditional update |
| Two bids near close | wrong extension/rank | lock RFQ row `FOR UPDATE`, re-read state inside txn |
| Duplicate submit (retry) | duplicate order/bid | idempotency key + unique index |
| Read-modify-write without lock (Python threads) | corrupted in-memory state | lock/CAS/single writer; avoid shared state or use multiprocessing-safe structures |

---

### 6.11 Logging redesign — production failures with insufficient logs
**Reported:** LC – GoComet SDE-2 Technical (18 Jan 2025): "A backend system occasionally fails in production, but logs do not provide enough information to debug. How would you redesign logging? How many types of logs are there?"
**What's wrong with typical logs:** unstructured text, no request correlation across services, missing context (user/tenant, route, latency, error code), secrets/PII leaked, inconsistent levels, logs only at start/end, no central aggregation/dashboards, no sampling → too noisy or missing key events.
**Structured log record (JSON, stdout):**
```json
{
  "ts": "2026-12-23T10:15:30.123Z",
  "level": "ERROR",
  "service": "shipment-api",
  "env": "prod",
  "version": "2026.12.23-1",
  "request_id": "req_01J...",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "tenant_id": "t_123",
  "user_id": "u_456",
  "route": "GET /api/v1/shipments/{id}",
  "method": "GET",
  "status": 500,
  "latency_ms": 1832,
  "error": {"type": "DBTimeout", "code": "57014", "message": "statement timeout", "stack": "..."},
  "region": "ap-south-1"
}
```
Rules: ISO-8601 UTC timestamps; machine-parseable fields; consistent event names; **never log passwords/tokens/PII/whole payloads**; redact at source; stack traces only at error boundary; log business events + errors, not debug lines in hot loops; async/non-blocking logging.
**Correlation:** middleware generates/propagates request ID (`X-Request-ID`) and W3C `traceparent`; FastAPI middleware stores in contextvar; pass to DB/HTTP clients/outbound calls and Celery task headers; return request ID in error responses so users can quote it. (OpenTelemetry SDK/instrumentation automates tracing across FastAPI, SQLAlchemy/asyncpg, httpx, Celery.)
**Types of logs (say 6–8):**
1. **Application/error logs** — business events, exceptions, stack traces, validation failures.
2. **Access logs** — method, path, status, latency, client IP/user agent, request ID.
3. **Audit logs** — append-only who-did-what-when on critical entities: RFQ created, bid submitted, auction extended, shipment status changed, invoice approved; old/new values or diff; separate retention/tamper-evident (important for finance/logistics).
4. **Security logs** — auth successes/failures, authorization denials, rate-limit hits, suspicious/file-scan events.
5. **Debug/trace logs** — verbose dev/troubleshooting (sampled in prod, feature-flagged).
6. **Metrics** — not logs but observability: counters/histograms/gauges (RPS, error rate, p95/p99 latency, queue depth, DB pool, cache hit ratio); Prometheus/StatsD.
7. **Distributed traces** — spans across API → DB → cache → external service, with duration/status (Jaeger/Tempo/OpenTelemetry); find where latency/failure happened.
8. **Slow-query/DB logs** — `log_min_duration_statement`, `auto_explain`, `pg_stat_statements`; deadlock/lock logs; replication errors.
**Pipeline:** app → stdout JSON → collector (Fluent Bit/Vector/OTel Collector) → central store (Loki/Elasticsearch/CloudWatch) with indexed fields (`service`, `trace_id`, `tenant_id`, `level`) → dashboards (Grafana/Kibana) + alerts (error rate, p95 latency, 5xx spike, queue lag). Retention tiers (hot 7–30 days, cold S3); sampling for debug; rate-limit noisy loggers; backpressure so logging doesn't take down app.
**Debugging workflow to describe:** alert fires → grab trace_id from error response/Sentry → open trace (which span failed: DB query? external carrier?) → filter logs by trace_id + surrounding context → check slow-query log + DB metrics + deployment history → isolate cause → rollback/fix/hotfix → add regression test + alert + runbook.
**Answer close:** *"In FastAPI I'd add request-ID/OTel middleware, log structured JSON to stdout in both API and Celery workers, emit an audit row for critical business changes in the same DB transaction, expose Prometheus metrics, and ship everything centrally with trace linkage. That turns 'something failed' into 'request X failed in DB span Y with error Z'."*

---

### 6.12 Redis use cases in a high-traffic web application
**Reported:** Dataford 2026 GoComet Full Stack Engineer guide.
**Top use cases (with concrete examples):**
1. **Cache-aside for read-heavy data:** shipment detail, RFQ listing, user profile, config. Flow: `GET cache` → miss → DB → `SET key json EX ttl+jitter`; on write, update DB then delete cache (or publish invalidation). Cache hit ratio tracked.
2. **Sessions/tokens:** store session JSON or refresh-token state with TTL; JWT denylist for logout/revocation (short TTL); OTP/verification codes with TTL.
3. **Rate limiting:** token bucket counters via Lua (see §6.9); per user/API key/tenant.
4. **Counters & dedupe:** `INCR` like/view counts, `SET NX EX` idempotency keys, dedupe recent events, OTP attempt limits.
5. **Leaderboards/rankings:** sorted sets — `ZADD rfq:{id}:bids total bid_id`, `ZRANGE ... WITHSCORES`; for lowest price store negative score or use lex/score composite; tie-break in application/DB. Great for top-N but DB remains source of truth.
6. **Distributed locks / leases:** `SET lock:{resource} token NX PX 30000`; release with Lua compare-and-delete; fencing token/DB constraint for correctness; not a substitute for a DB transaction when correctness is critical. Redlock caveats under clock skew/GC pauses.
7. **Pub/Sub for real-time:** fan out bid/shipment updates across WebSocket instances; Redis Streams for durable consumer groups (or Kafka for bigger scale). Pub/Sub is fire-and-forget.
8. **Queues:** Celery broker using Redis lists or RabbitMQ; task dedupe/visibility caveats (RabbitMQ often preferred for task queues).
9. **Geo:** `GEOADD drivers ...`, `GEOSEARCH` nearby drivers/ports; H3/geohash cells in sorted sets.
10. **Approximate counting:** HyperLogLog for unique visitors; Bloom filters (RedisBloom) for "has this been seen" (username availability, spam).
11. **Temporary state / workflows:** cart, draft, multi-step form state, auction countdown snapshot, pagination cursors, short-lived invite codes.
**Operational talking points:** TTL everywhere; maxmemory policy (`allkeys-lru`/`volatile-lru`); avoid `KEYS *` (use `SCAN`); avoid big keys/hot keys (split or local cache); pipelining/Lua for atomic multi-step; persistence (RDB/AOF) and whether losing data is acceptable; Sentinel/Cluster for HA; monitor hit ratio, memory, evictions, latency. Redis is single-threaded per shard → O(N) commands block everyone.

---

### 6.13 Design a delivery-slip tracker / Slipwise schema
**Reported:** GD – GoComet Backend Developer Intern (24 Jan 2025) "design schema for Slipwise app"; GD – Backend Intern (Apr 2025) system design lite for delivery-slip tracker; AB – Software Developer (Oct 2024) schema after DSA; GD – Backend Intern (Mar 2025) written test.
**Clarify first:** what is a "slip"? For GoComet/logistics, interpret as a **delivery/despatch slip** attached to a shipment/order: created by a user for a customer, contains line items, moves through statuses (draft → dispatched → delivered/returned/cancelled), can have payments. Confirm with interviewer; if they mean expense/receipt scanner, mention the alternate schema (receipts with OCR JSONB) and proceed with the chosen one.
**API:**
```
POST   /api/v1/slips                 {customer_id, items:[{description, qty, unit_price}], ...} → 201
GET    /api/v1/slips?cursor=&status=&customer_id=
GET    /api/v1/slips/{id}            → header + items + payments + status history
PATCH  /api/v1/slips/{id}/status     {status} (validated transition) → 200
POST   /api/v1/slips/{id}/payments   {amount, method, reference} (idempotency key)
```
**Schema:**
```sql
users(id, name, email UNIQUE, phone, role, password_hash, created_at);
customers(id, name, phone, email, address, gstin, created_at);
slips(
  id, slip_no TEXT UNIQUE NOT NULL, customer_id FK customers,
  created_by FK users, status TEXT CHECK (status IN
    ('draft','dispatched','delivered','returned','cancelled')),
  total_amount NUMERIC(12,2) NOT NULL CHECK (total_amount >= 0),
  due_date DATE, notes TEXT, version INT NOT NULL DEFAULT 0,
  created_at, updated_at, dispatched_at, delivered_at
);
slip_items(
  id, slip_id FK slips ON DELETE CASCADE, description TEXT NOT NULL,
  quantity INT NOT NULL CHECK (quantity > 0),
  unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0)
);
payments(
  id, slip_id FK slips, amount NUMERIC(12,2) CHECK (amount > 0),
  method TEXT, reference TEXT, idempotency_key TEXT UNIQUE, paid_at
);
slip_status_history(
  id, slip_id FK slips, from_status TEXT, to_status TEXT NOT NULL,
  changed_by FK users, note TEXT, changed_at
);
```
- **Total** can be a generated column/trigger or computed in service inside the transaction from items; add a reconciliation check rather than trusting client total.
- **Indexes:** FK columns; `slips(customer_id, created_at DESC, id DESC)` for customer history; partial `slips(status) WHERE status IN ('draft','dispatched')` for active work; `slip_items(slip_id)`; `slip_status_history(slip_id, changed_at)`; `payments(slip_id)`.
- **Status transition rules:** enforce allowed state machine in service under lock; record every change in history (who/what/when); reject invalid transitions (e.g., delivered → draft); optimistic version check if concurrent editors.
- **Payments:** idempotency key + unique constraint prevents double charge on retry; transaction inserts payment + updates paid status; never log card/account secrets.
- **Scale:** keyset pagination for slip lists; summary counters per customer; archive closed slips; read replica for reports; Redis cache for dashboard counts; Celery for notifications/PDF generation; soft delete only if audit requires; event/outbox for downstream systems.
- **Legacy/alternate receipt-scanner interpretation:** `receipts(id, user_id, image_key, merchant, receipt_date, total, currency, raw_json JSONB, status)` + `receipt_items(id, receipt_id, description, qty, price)` + categories; image in object storage, OCR async via Celery; raw OCR JSONB, normalised totals indexed; same patterns (kms/expenses).

---

### 6.14 Low-level design: ATM withdrawal / Parking lot
**Reported:** GD – Software Engineer, Backend Intern (5 Mar 2025) technical round: "low-level design (e.g., ATM withdrawal, parking lot)".
**How to structure LLD answers:** requirements → classes/interfaces → relationships → method flow/state machine → concurrency/persistence → patterns/SOLID → edge cases/tests.

#### ATM withdrawal
**Clarify:** card + PIN, balance check, withdrawal, deposit/transfer optional; denominations; daily limit; receipt; bank network; concurrency (same account from two ATMs); hardware failures.
**Entities/classes:** `ATM`, `Card`, `Account`, `BankService` (interface), `CashDispenser`, `Transaction`, `Receipt`, `Denomination`.
- `Account` balance/limits, `debit(amount)` guarded; `CashDispenser.dispense(amount)` picks notes (greedy for canonical denominations 500/200/100/50; mention DP/backtracking if arbitrary denominations), tracks cash inventory; `ATM` state machine: `IDLE → CARD_INSERTED → AUTHENTICATED → SELECTING → PROCESSING → DISPENSING → EJECTING`; `BankService` authenticates PIN hash + authorises.
**Flow:** insert card → authenticate (PIN, wrong-PIN attempts, retain card after 3 failures) → select withdrawal → check daily limit/multiple of 100 → **debit account in a DB transaction** (balance check + update atomic) → dispense notes (if dispenser fails, reverse/reconcile — use transaction record `PENDING` then `COMPLETED`/`REVERSED`) → print receipt → eject card.
**Concurrency/correctness:** row lock/atomic conditional update on account (`UPDATE accounts SET balance = balance - :amt WHERE id = :id AND balance >= :amt`), `SELECT ... FOR UPDATE` in a transaction; idempotency key per withdrawal request; never allow negative balance; two ATMs → both go through bank DB lock; cash inventory updated atomically; receipt/reconciliation job for `PENDING` transactions. Note the distributed ATM/cash consistency problem honestly: ideally reserve/debit → dispense → finalize; if dispense fails, compensating refund transaction; log all states for audit.
**Patterns:** State (ATM states), Strategy (dispense algorithm/limits), Repository (accounts/transactions), Factory (transaction types); SOLID single responsibility per class.

#### Parking lot
**Clarify:** multi-floor lot; spot sizes (SMALL/MEDIUM/LARGE or BIKE/CAR/TRUCK); vehicles of sizes; allocation rule (e.g., bikes/small cars prefer floor 1; large vehicles only floor 2); pricing by vehicle type/hour; entry/exit tickets; payment at exit; capacity display.
**Classes:** `ParkingLot` (floors, entry/exit gates), `Floor`, `ParkingSpot` (id, floor, size, status), `Vehicle` (license_plate, type), `Ticket` (id, vehicle, spot, entry_time, exit_time, amount, status), `Payment`, `PricingStrategy` (interface, hourly by vehicle type), `AllocationStrategy` (interface, default: nearest free compatible spot; premium rule).
**Allocation flow:** find compatible free spot (maintain free set per floor/size, ordered set) → mark `OCCUPIED` atomically → issue ticket. On exit: compute fee = ceil(hours) × rate (or capped daily), collect payment (idempotent), mark spot `FREE`, open gate, return receipt/ticket closed.
**DB schema:** `parking_lots`, `floors`, `spots(id, floor_id, size, status)`, `vehicles(license_plate UNIQUE, type)`, `tickets(id, vehicle_id, spot_id, entry_time, exit_time, amount, status)`, `payments(ticket_id, amount, method, idempotency_key UNIQUE, paid_at)`.
**Concurrency/correctness:** two gates assigning same spot → DB transaction + row lock or `UPDATE spots SET status='OCCUPIED' WHERE id=:id AND status='FREE'` and check rows affected; partial unique index on active ticket per spot (`UNIQUE(spot_id) WHERE status='ACTIVE'`); payment idempotency; lost ticket handling; grace period; capacity counters in Redis with periodic reconciliation; avoid double-charge.
**Patterns:** Strategy (pricing/allocation), Factory (vehicle/spot types), Observer (display boards/notifications), State (ticket status), Repository. SOLID: pricing changes without touching allocation.
**Edge cases:** full lot, incompatible size, concurrent entry/exit, payment failure/gate failure, power outage (offline mode/audit), overstay, lost ticket, reserved/VIP spots, max daily fee. Tests: allocate/free cycles, parallel booking, pricing boundaries.

---

### 6.15 Design a basic chess system
**Reported:** Dataford 2026 GoComet guide.
**Clarify:** two-player online game with legal move validation + check/checkmate; persistence/replay; optional clock, matchmaking, Elo; not chess engine AI.
**Model:**
- `Board` 8×8 of `Square`/optional `Piece`; `Piece` (color, type, position) with subclasses `King, Queen, Rook, Bishop, Knight, Pawn` **Strategy/Command** for pseudo-legal move generation.
- `Move` (from, to, promotion, captured piece, castling/en-passant flags, timestamp).
- `Game` state: board, side to move, castling rights, en-passant target, half-move clock, move history, status (`WAITING`, `ACTIVE`, `CHECK`, `CHECKMATE`, `STALEMATE`, `DRAW`, `RESIGNED`, `TIMEOUT`).
- `MoveValidator`: generate pseudo-legal moves; apply on a copy/simulate to ensure own king not left in check; then opponent has no legal moves → checkmate/stalemate; validate castling (rights, path empty, king not in/through/into check), en passant (last move was double pawn push), promotion; optional 50-move rule/threefold repetition/insufficient material — mention as optional.
**Server architecture:** authoritative game server; one game room/actor per game; REST create/join `POST /games`, `POST /games/{id}/join`; moves via WebSocket (`{type:"move", from, to, promotion}`) or POST; server validates and broadcasts new state/move to both; reconnect sends full state + history. Persist `games(id, white_id, black_id, status, fen/state JSONB, version, ...)` and `moves(game_id, ply, san/uci, fen_after, created_at)` append-only for replay; update with optimistic `version` (one move at a time per game). Use clocks with server timestamps/heartbeats; flag on timeout.
**Scale/edge cases:** games independent → shard by game_id; WebSocket gateway + Redis pub/sub per game; timer deadlines via scheduled jobs/queue; disconnect grace/reconnect; draw offers/resignation; spectators receive broadcasts read-only; cheating/anti-engine optional. Trade-off: authoritative server validation cost vs trust; store all moves → replay/audit.
**Testing:** unit tests per piece (incl. edge cases: castling blocked by check, en passant only immediately, pawn promotion all pieces, pinned piece can't move, checkmate/stalemate), perft counts for initial positions; game-state serialisation.

---

### 6.16 Design a car window system (button connectivity + logic)
**Reported:** Dataford 2026 GoComet guide.
**Clarify:** four windows; local switches + driver master controls; child lock; auto up/down (one-touch); anti-pinch safety; ignition/vehicle power state; CAN bus communication; fail-safe.
**State machine per window:** `CLOSED`, `OPENING`, `OPEN`, `CLOSING`, `STOPPED` (manual hold released), `FAULT`; events: local button press/release, master button press/release, position limit switch/encoder, motor current sense (pinch), timeout, child-lock status, power-off, comms timeout.
**Logic:**
- Debounce switch inputs (10–50 ms); manual press moves while held; release stops; one-touch auto open/close via relay/controller with hold-to-run safety.
- **Child lock:** rear local switches ignored when enabled; master controls still work; state reported to display.
- **Anti-pinch:** during close, monitor motor current/encoder speed; if obstacle detected → stop + reverse/open a margin; fail-safe.
- **Master priority:** driver commands override rear requests; ignore conflicting local input during motion unless stop command.
- **CAN bus:** switch modules send frames `{window_id, command, counter, checksum}`; controller sends status; heartbeat/timeouts → stop motor (fail-safe); CRC/sequence to detect stale/duplicate frames; retries bounded.
- **Power loss/ignition off:** stop and latch; after power restore never auto-close unexpectedly; require input; preserve calibration/position if possible.
**LLD:** `WindowController` (per window state machine), `Motor` (interface: moveUp/moveDown/stop, current/position feedback), `SwitchInput` (debounced events), `MasterController`, `ChildLock`, `CanBus` (send/receive with checksum), `PinchDetector`, `WindowState` enum; interfaces for testability (mock motor/CAN).
**Patterns/SOLID:** State (window states), Strategy (optional auto-reverse policy), Observer (status updates to display), Command (CAN commands), dependency inversion for hardware. **Edge cases/tests:** press both local+master, rapid press/release, child lock toggled mid-motion, obstacle while closing, CAN frame loss, low voltage, sensor failure, simultaneous windows, ignition cycle. **Priority:** safety > comfort (pinch reverse must always work; fail-safe on uncertainty).

---

### 6.17 Live data migration during structural change
**Reported:** RogueWorkers 2026. Full phased answer in **§5.11 (expand → dual-write/backfill → verify/shadow-read → switch → contract)**. Interview one-liner:
> "I'd avoid a big-bang migration. Expand schema first with backward-compatible columns/tables, dual-write old and new in the same transaction or via an outbox, backfill history in idempotent rate-limited batches with checkpoints, verify with counts/checksums and shadow reads, switch reads behind a feature flag, keep rollback ready, then remove the old structure in a later deploy. Live events are handled idempotently via unique keys, and DDL uses online techniques like concurrent indexes and `NOT VALID`→`VALIDATE` constraints."

Also mention tools/methods if asked: Alembic/Flyway/Liquibase versioned migrations, gh-ost/pt-online-schema-change/`pg_repack` for large online table rebuilds, Debezium CDC for streaming changes to a new store, dual-write wrapper/repository layer, migration state table with checkpoints.

---

### 6.18 API fetching/parsing complex JSON + API performance
**Reported:** Dataford 2026 GoComet Full Stack Engineer guide.
**Fetching (React/frontend):**
```js
const controller = new AbortController();
const res = await fetch(url, { signal: controller.signal, headers: { Authorization: `Bearer ${token}` } });
if (!res.ok) { /* inspect status; throw typed error */ }
const data = await res.json();
// validate shape (zod) before rendering; map to view model; handle loading/error/empty states
```
- Timeouts via `AbortController`; cancel on unmount or when filters change (avoid stale response overwriting new one).
- Retry only idempotent GET/network errors/5xx with exponential backoff + jitter; don't blindly retry POST; respect `Retry-After` on 429.
- Validate untrusted JSON (runtime validation: zod/custom guards/Pydantic on server); parse dates/numbers carefully; don't assume nested fields exist; defensive optional chaining + defaults; handle large payloads (pagination/streaming if huge).
- React Query/SWR for caching, dedupe, background refetch; loading/error/empty states; optimistic updates for likes/mutations with rollback; error boundaries.
**API performance:**
- **Request less:** pagination (keyset), sparse fields/sparingly selected columns, avoid over-fetching graphs; compress with gzip/brotli; HTTP/2 keep-alive.
- **Request smarter:** debounce/throttle search/typing; cancel stale requests; batch/parallel independent calls (`Promise.all`) instead of sequential waterfalls; prefetch on hover/route load; virtualise long lists; code-split/lazy load heavy routes/components; memoise expensive computations; avoid unnecessary React re-renders (stable keys, memo/useMemo/useCallback where measured).
- **Server side:** indexes + optimised SQL (see §4), caching layer (Redis/CDN/HTTP `Cache-Control`/ETag), read replicas, async jobs for heavy work, connection pooling, response shaping/DTOs, GZip middleware in FastAPI, load testing with k6/Locust, monitor p95 end-to-end.
- **Baseline:** measure with browser devtools/lighthouse/APM before optimising; aim for perceived speed (skeletons, optimistic UI) plus actual latency improvements.

---

## 7. Full-stack one-pager — FastAPI + React + PostgreSQL + Redis + Celery (JD stack)

### 7.1 Architecture diagram to draw on the whiteboard
```
                        ┌──────────────────────────────┐
                        │   CDN (static JS/CSS/images)  │
                        └──────────────────────────────┘
 Browser (React SPA)
   │ HTTPS / JSON (fetch/axios, React Query)
   ▼
 Load balancer / API gateway  (TLS, auth, coarse rate limit, request ID)
   │
   ├─► FastAPI instances (stateless, autoscaled, Uvicorn/Gunicorn)
   │      ├─ Pydantic validation, JWT auth, tenant scoping
   │      ├─ async SQLAlchemy/asyncpg ─► PgBouncer ─► PostgreSQL primary
   │      │                                           ├─► read replicas (lists/reports)
   │      │                                           └─► backups/PITR
   │      ├─ Redis: cache, rate limits, locks, pub/sub, idempotency, counters
   │      ├─ RabbitMQ/Redis broker ─► Celery workers (invoice parsing, emails, reports)
   │      ├─ Object storage S3/GCS: presigned multipart uploads, documents, invoices
   │      ├─ WebSocket/SSE gateway ◄─► Redis pub/sub (live bid/shipment updates)
   │      └─ External APIs: carriers, OCR/LLM, payment (timeouts + retries)
   │
   └─► Observability: JSON logs → Loki/ELK · Prometheus/Grafana metrics · OTel traces · audit DB table
```
- **React → LB:** static assets cached on CDN; API calls JSON with auth token; polling/SSE/WebSocket for live pages; optimistic UI + error states.
- **FastAPI:** routes (`APIRouter` per domain), dependency injection for DB session/current user, Pydantic request/response models, middleware for request ID/logging/CORS, exception handlers returning consistent error shape. Blocking I/O in `async def` blocks the loop → use async drivers (asyncpg/httpx) or run sync work in threadpool; heavy work → Celery.
- **PostgreSQL:** source of truth; migrations via Alembic; transactions for multi-row invariants; indexes per access pattern; `EXPLAIN` on slow queries.
- **Redis:** never the only copy of critical business data; cache-aside with TTL+jitter and explicit invalidation on writes.
- **Celery:** tasks idempotent (business key), retries with backoff, result status stored for polling; scheduled jobs via beat; pass IDs not huge payloads.
- **Deploy/CI-CD (basics):** Docker images for API and worker; CI runs lint + tests + migrations check; deploy stateless containers; health/readiness probes; rolling deploy with backward-compatible migrations; secrets via env/secret manager, never in git; structured logs to stdout. Git: small PRs, reviews, meaningful commits.

### 7.2 What to say for each layer when asked "how would you scale this?"
| Layer | Scaling move | Failure mode to mention |
|---|---|---|
| React/CDN | CDN + immutable hashed assets, code splitting | Stale cached HTML/JS → versioned filenames |
| API | stateless horizontal scale behind LB, autoscale on RPS/CPU | DB connection exhaustion, slow downstream → pool limits/timeouts |
| PostgreSQL reads | indexes, cache, read replicas, materialised summaries | replica lag → critical reads from primary |
| PostgreSQL writes | batch, partition, archive, shard by tenant | cross-shard transactions; hot tenants |
| Redis | cluster/sharding, local cache, TTL+jitter | stampede/hot key/eviction; fail-open fallback strategy |
| Queue/workers | scale workers independently, per-tenant queues, DLQ | at-least-once duplicates → idempotency; backlog → autoscale on queue depth |
| Object storage | native multipart/CDN/lifecycle | orphaned uploads → abort/lifecycle rules |
| Real-time | pub/sub backplane, sticky routing, polling fallback | connection storms, missed messages → reconnect + snapshot |
| Observability | SLOs/alerts, trace sampling | noisy alerts, log cost → sampling/retention tiers |

### 7.3 Per-request flow (example: submit bid)
1. React send `POST /api/v1/rfqs/{id}/bids` with JWT + `Idempotency-Key`; button disabled during request; optimistic UI optional, always reconcile with response.
2. LB → FastAPI; middleware assigns request_id, auth dependency resolves user/tenant; Pydantic validates payload.
3. Service starts DB transaction; `SELECT ... FOR UPDATE` RFQ row; validate time/status; insert bid; compute ranks/triggers; clamp extension; insert log; commit (or rollback on any error).
4. After commit: publish update (Redis pub/sub → WS/SSE) and/or enqueue async notification via Celery **after commit** (or via outbox).
5. Response includes new `current_bid_close_at`, rankings, `extended`, reason → UI toast + leaderboard/activity update.
6. Metrics/logs record latency, extension trigger; trace spans API → DB transaction → post-commit publish.

### 7.4 Security checklist (quick hits)
- Authentication vs authorisation: JWT/session for authN; **per-object/per-tenant check** on every read/write (IDOR is a classic bug). Roles: buyer vs supplier vs admin.
- Passwords hashed with bcrypt/argon2; secrets not logged; short-lived tokens + refresh/revocation as needed; secure cookie flags if cookies.
- Parameterised queries/ORM binds → SQL injection; validate/sanitise input with Pydantic; output escaping handled by React (avoid `dangerouslySetInnerHTML`).
- CORS restricted to frontend origin; security headers; HTTPS everywhere; rate limits on auth and expensive endpoints; file uploads signed/scanned/type-checked.
- Never trust client timestamps/prices/totals — recompute and validate server-side.
- Audit log for critical mutations; no PII/secrets in logs; backups encrypted and restore-tested.

### 7.5 SLO / monitoring examples
- SLOs: 99.9% successful requests; p95 read < 200 ms; p95 bid submit < 300 ms; webhook processing lag < 30 s; zero data loss for committed writes.
- Alerts: 5xx rate > 1% for 5 min; p95 latency above SLO; DB connections > 80%; replication lag; queue depth/oldest task; dead-letter growth; disk/storage quota; deadlocks spike.

### 7.6 Likely follow-ups & crisp answers
- **"Why FastAPI over Flask/Django?"** Async ASGI, Pydantic validation, automatic OpenAPI docs, dependency injection, good for typed REST APIs; Django for batteries/admin; Flask simpler/sync.
- **"How do you handle file uploads?"** Pre-signed multipart direct-to-object-storage; metadata in DB; async scan/parse; never proxy large files.
- **"How do you keep DB + cache consistent?"** Cache-aside; write DB then invalidate/delete cache; short TTL + jitter; versioned keys; accept brief staleness for reads; never cache critical transactional decisions.
- **"How do you handle duplicate task execution?"** Idempotency key/business key unique constraint, upsert `ON CONFLICT DO NOTHING`, track processed message ids, retries safe.
- **"How do you do pagination in API + React?"** Cursor-based response `{items, next_cursor}`; React Query `useInfiniteQuery`/load more; stable unique sort; no deep OFFSET.
- **"What is your testing strategy?"** Unit tests for domain logic (pure functions/auction extension), API tests with TestClient + test DB, concurrency test for bids/bookings, contract tests, e2e smoke on demo flow, load test hot endpoints.
- **"How would you migrate to microservices?"** Not by default; keep modular monolith first; split only around scaling/team boundaries (e.g. upload/processing, notifications, matching) with clear APIs/events and outbox; distributed complexity (tracing, retries, consistency) must be justified.

---

## 8. Last-minute rapid-fire (say the bold phrase)

### System design & scaling
- **Start with requirements + estimates** before drawing boxes.
- **Scale reads:** index → cache → read replica → CDN. **Scale writes:** batch → queue → partition → shard; **replication doesn't scale writes**.
- **Stateless API** behind LB; sticky state is an anti-pattern (except WebSocket backplane/sticky sessions where needed).
- **Cache-aside** default; write DB then delete cache; **TTL + jitter**; stampede = single-flight/lock per key; penetration = negative cache/Bloom; avalanche = jitter + fallback.
- **Cache invalidation is hard** → accept bounded staleness for reads; transactional correctness stays in DB.
- **Queue everything slow/retryable** (emails, parsing, reports, notifications); return **202 + job id**; idempotent consumers; **outbox** for DB + message atomicity.
- **At-least-once delivery** is the norm → design idempotency; exactly-once is a myth at app level.
- **Read replica lag** → read-your-writes problem; critical reads go to primary.
- **Keyset pagination** ≠ OFFSET; keyset O(log n + limit) and stable, needs unique tiebreaker.
- **N+1** fixed by joins/eager loading/batch IDs.
- **Indexing rule:** equality columns first, then range/sort; don't index low-selectivity columns alone; indexes cost writes/storage.
- **Hot partition** → split by finer key (hash/tenant/time bucket), cache hot key, queue writes.
- **Sharding key:** high cardinality, uniform, stable, in common queries, keeps transactions on one shard.
- **Backpressure** protects systems: queues with bounded size, rate limits, concurrency caps, circuit breakers, timeouts.
- **Back-of-envelope:** 1M/day ≈ 12 RPS; peak 2–5×; 1 KB × 1M = 1 GB; 1 day ≈ 10⁵ s.
- **Observability:** logs (what happened), metrics (how much/how fast), traces (where time went) + audit log for business actions.
- **SLO:** SLI = measured indicator (p95 latency, error rate); SLO = target; error budget = allowed failure.
- **CAP/PACELC:** under partition choose C or A; else latency vs consistency. Financial/booking invariants need strong consistency; dashboards can be eventually consistent.
- **Idempotency key** + unique DB constraint makes retries safe (payments, bids, bookings).
- **Rate limiting:** token bucket (burst capacity + steady refill) is the common choice; 429 + `Retry-After`; atomic Redis Lua.
- **Redis:** cache, sessions, counters, rate limits, locks, leaderboards (ZSET), geo, pub/sub, queues/streams; not primary DB for complex queries.
- **Celery:** broker (RabbitMQ/Redis) + workers + optional result backend; acks_late, retries/backoff, DLQ, idempotent tasks, beat scheduler.
- **Kafka vs RabbitMQ:** log/replay/streaming vs work queue/task distribution.
- **WebSocket vs SSE vs polling:** two-way stateful vs server-push over HTTP vs simplest polling; pub/sub backplane for multiple WS instances.
- **Uploads:** pre-signed multipart direct to object storage; API stores metadata; async scan/process; lifecycle abort.
- **Real-time auction correctness:** serialise bids per RFQ with a DB row lock + single transaction; cache reads only; never trust client clock.
- **Payment/booking race:** conditional atomic update (`WHERE status='AVAILABLE'`) or `UNIQUE` constraint + transaction; check affected rows.
- **Deadlock:** cycle of waits; prevent by lock ordering/timeouts/short txns; DB aborts with 40P01 → retry; detect via thread dump/pg_locks.
- **Optimistic vs pessimistic:** version/CAS for rare conflicts; `FOR UPDATE` for high-contention invariants.
- **Migration:** expand → dual-write → backfill batches → verify/shadow-read → switch → contract; online DDL.
- **Graceful degradation:** serve cached/stale read data, disable non-critical features, shed low-priority traffic before total outage.
- **Security:** authN vs authZ, tenant check on every query (IDOR), parameterised SQL, validate at boundary, secrets out of logs/repo.

### DBMS one-liners
- **ACID:** Atomicity (all/none), Consistency (constraints/invariants), Isolation (concurrent txns), Durability (survives crash via WAL).
- **Isolation:** Read Committed default in PG (per-statement snapshot); Repeatable Read (per-txn snapshot); Serializable (retry on 40001).
- **Anomalies:** dirty read, non-repeatable read, phantom, lost update, write skew.
- **MVCC:** readers don't block writers; VACUUM cleans dead tuples; long txns cause bloat.
- **Index:** B-tree default; composite leftmost prefix; covering index via INCLUDE; partial/expression/GIN/GiST/BRIN special cases; slows writes.
- **JOIN algorithms:** nested loop (indexed inner), hash (large equality), merge (sorted/range).
- **Normalization:** 1NF atomic, 2NF no partial dependency, 3NF no transitive dependency, BCNF every determinant is candidate key; denormalise deliberately for reads.
- **Constraints:** PK, UNIQUE (multiple NULLs allowed in PG), FK (index it yourself in PG!), CHECK, NOT NULL, exclusion constraints (GiST ranges).
- **DELETE vs TRUNCATE vs DROP:** row-by-row/WHERE/triggers/rollback-able vs fast all-rows vs removes table.
- **`EXPLAIN (ANALYZE, BUFFERS)`** shows actual plan/time/reads; look for seq scans, row estimate errors, disk sorts, high buffers.
- **Keyset pagination:** `(created_at, id) < (:ts, :id)`; OFFSET scans and discards.
- **`FOR UPDATE SKIP LOCKED`:** queue workers claim jobs without contention.
- **Replication ≠ backup ≠ sharding:** replicas copy (read scale/HA), backups restore, shards split (write scale).
- **Partitioning:** same DB, prune/archive by partition key; key must be in PK/unique constraints.
- **NULL traps:** `NULL = NULL` unknown; `COUNT(col)` skips NULLs; `NOT IN` + NULL breaks; use `NOT EXISTS`/`COALESCE`.
- **Money:** NUMERIC(14,2)/minor units, never float. **Time:** TIMESTAMPTZ UTC, server authoritative.
- **N+1:** one query for parents + N for children → eager load/joins/batching.
- **Connection pooling:** PgBouncer; total connections = instances × workers × pool; don't exhaust Postgres.

### 30-second closers
- **"Why not just add more servers?"** Stateless API scales easily; DB and hot state don't — optimise queries/indexes, cache, replicate, partition/shard; more servers can make DB contention worse.
- **"How do you choose consistency?"** By invariant: money/bid acceptance/inventory → strong (transaction + lock/unique); dashboards/feeds/search/analytics → eventual with bounded staleness.
- **"What would you monitor first?"** Error rate, p95/p99 latency, DB slow queries/connections/locks, queue depth/lag, cache hit ratio, replication lag, external dependency failures.
- **"What would you do with 10× traffic tomorrow?"** Measure/bottleneck first; cache + read replicas + worker scaling + DB indexing; then partition/sharding and async anything not on critical path.
- **"What's the simplest thing that works?"** PostgreSQL with good schema/indexes, a stateless FastAPI app, Redis cache where measured, Celery for async, object storage for files. Complexity only when a measured bottleneck demands it.

---

## 9. Sources
- [GfG — GoComet Backend Developer Internship + Full Time (Oct 2024)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-backend-developer-internship-full-time/) — Round 3 system design: word suggestion/autocomplete keyboard; SQL joins.
- [GfG — GoComet Interview Experience for SDE (May 2023)](https://www.geeksforgeeks.org/interview-experiences/gocomet-interview-experience-for-sde/) — SQL GROUP BY/ORDER BY.
- [Glassdoor — GoComet Full Stack Developer Intern – Python (FastAPI) + React (12 Nov 2026)](https://www.glassdoor.com/Interview/GoComet-Interview-E1654627-RVW106299422.htm) — R2 System Design + Scalability (full-stack scenario).
- [Glassdoor — GoComet Backend Intern questions (Nov 2024, Mar 2025, Jan 2024)](https://www.glassdoor.co.in/Interview/GoComet-Backend-Intern-Interview-Questions-EI_IE1654627.0,7_KO8,22.htm) — Slipwise schema; system design lite.
- [Glassdoor — GoComet Software Engineer, Backend Intern questions (Mar 2025, Mar 2026)](https://www.glassdoor.co.in/Interview/GoComet-Software-Engineer-Backend-Intern-Interview-Questions-EI_IE1654627.0,7_KO8,40.htm) — LLD ATM/parking lot; written backend/DB/frontend test; API basics.
- [Glassdoor — GoComet Software Engineer questions (2024–2026)](https://www.glassdoor.co.in/Interview/GoComet-Software-Engineer-Interview-Questions-EI_IE1654627.0,7_KO8,25.htm) — Google Maps round.
- [LeetCode Discuss — GoComet SDE-2 Technical Interview (18 Jan 2025)](https://leetcode.com/discuss/post/6297637/gocomet-sde-2-technical-interview-by-nit-iwj3/) — slow API as DB grows; rate limiting; deadlocks/races; logging redesign; 10 GB uploads.
- [Dataford — GoComet Full Stack Engineer guide (2026)](https://dataford.io/interview-guides/gocomet/full-stack-engineer) / [Software Engineer guide](https://dataford.io/interview-guides/gocomet/software-engineer) — Redis use cases, API fetching/performance, ride-sharing, car window, chess, social likes/comments, schema/indexing topics (compiled guides: treat as high-probability prep).
- [OpenGrind — GoComet interview questions (Dec 2026)](https://opengrind.dev/companies/gocomet) — URL shortener frequently asked.
- [RogueWorkers — GoComet interviews (2026)](https://rogueworkers.com/company/gocomet/interviews) — live data migration question.
- [AmbitionBox — GoComet Software Developer (Oct 2024)](https://www.ambitionbox.com/interviews/gocomet-interview-questions/software-developer) — schema after DSA.

> **Note:** Dataford/OpenGrind/RogueWorkers are compiled guides; questions listed there are treated as high-probability practice, not guaranteed exact wording for this drive. Everything in §4/§5 is standard PostgreSQL/backend fundamentals you can defend from first principles.

