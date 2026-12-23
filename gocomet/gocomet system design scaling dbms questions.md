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

**Rewrite with keyset pagination (stable, unique tiebeaker):**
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

<!-- CONTINUE -->
