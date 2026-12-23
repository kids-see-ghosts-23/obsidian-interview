# GoComet Assignment - Database Schema for a Large System (Approach + Defence)

> Updated for the reported assignment: **design the database schema for a large system**.
> Primary DB: **PostgreSQL**, aligned with the JD (**FastAPI + ReactJS + PostgreSQL + REST/JSON**; good-to-have **Neo4j**, **Celery + RabbitMQ/Redis**).
> Rule: **choice → reason → trade-off → what changes at scale.** Only claim what you actually wrote in the ERD/DDL.

---

## 1. The 60-second answer (generic template — fill for tomorrow's prompt)

> "The assignment was to design the database schema for a large **[logistics / marketplace / whatever the prompt says]** system. I started from the **requirements and access patterns** — actors, core flows, expected read/write mix, data volume, retention and consistency needs — rather than jumping to tables.
>
> I grouped the domain into bounded areas: **identity/tenancy, core domain entities, workflow/events, documents, billing, and audit**. Then I built the ERD: entities, relationships, cardinalities, primary/foreign keys and uniqueness rules. I normalized the write model to **3NF**, added constraints (FK, NOT NULL, UNIQUE, CHECK), and used **JSONB only for genuinely sparse/extensible attributes**, not core relational data.
>
> For **PostgreSQL**, I designed indexes from the actual queries: tenant-scoped composite indexes, FK indexes, partial indexes for active/open records, and GIN/BRIN only where the data type justified it. Multi-tenancy is **shared schema with `tenant_id` on every tenant-owned table** and tenant-prefixed composite keys/indexes.
>
> For **large scale**, I documented the growth plan: **time-range partitioning for append-only event/audit tables, keyset pagination instead of deep OFFSET, read replicas for reporting, materialized views/summary tables for dashboards, archiving old partitions, connection pooling, and sharding only when a single primary is exhausted — with `tenant_id` as the shard key**.
>
> I also covered **transactions and concurrency** (short transactions, optimistic versioning/row locks, idempotency keys, transactional outbox for reliable events), and **zero-downtime migrations** with Alembic using expand-contract. The FastAPI backend maps to it with SQLAlchemy + Pydantic schemas, and React consumes paginated REST endpoints backed by those indexes. I've documented the trade-offs and what I'd verify with `EXPLAIN ANALYZE` on seeded data."

**20-second version:**
> "Requirement + access patterns first → ERD in 3NF with full constraints → PostgreSQL with tenant-scoped composite/partial indexes chosen from queries → scale via time partitioning, keyset pagination, read replicas, summary tables, and sharding by tenant only when needed. Trade-offs documented."

---

## 2. Step-by-step approach (say this if asked "walk me through how you designed it")

1. **Clarify scope & assumptions**
   - Actors/roles, core user flows, must-have entities.
   - Read/write ratio, list/search/dashboard queries, multi-tenant or single company.
   - Volumes: tenants, records/day, rows/year, retention (e.g. "50M events/year"), latency needs.
   - Consistency requirements (money/inventory vs analytics), compliance/PII.
   - Explicitly list **out of scope** (e.g. full-text search service, data warehouse).
2. **Domain model before tables**
   - Nouns → entities; verbs → relationships/workflows; cardinalities (1:1, 1:N, M:N with junction table).
   - Group into bounded areas (see §3) so the ERD is readable.
   - Choose aggregate boundaries: what must be written atomically in one transaction.
3. **Keys & identity**
   - Surrogate PK on every table (`id`), natural keys as `UNIQUE` constraints (e.g. `(tenant_id, shipment_no)`).
   - Pick **UUIDv7/ULID** (ordered, globally unique, safe for distributed/API exposure) or **bigint identity** (smaller, faster indexes, simpler). State trade-off; don't mix randomly.
   - `tenant_id` on every tenant-owned table (even child tables that could reach tenant via join — avoids joins in authorization and enables tenant-prefixed indexes/partitioning).
   - `idempotency_keys` / unique external IDs for webhook/retry safety.
4. **Normalize first (3NF)**
   - Separate reference/lookup tables (statuses, currencies, roles) or `TEXT + CHECK` for simple low-churn sets.
   - Master data separated from transactional data; audit/event tables append-only.
   - Denormalize only with a named reason: read performance, snapshot correctness (e.g. price at order time), or audit immutability.
5. **Constraints are part of the design**
   - `NOT NULL`, `FOREIGN KEY` with deliberate `ON DELETE` (`RESTRICT` default; `CASCADE` only for true child rows), `UNIQUE`, `CHECK` (amount >= 0, valid status/period), partial unique indexes (`WHERE deleted_at IS NULL`).
   - DB constraints are the last line of defense; app validation (Pydantic) is UX, not a replacement.
6. **Index from access patterns, not from columns**
   - Write each important query first (`WHERE`, `JOIN`, `ORDER BY`, `LIMIT`), then design the index.
   - Composite order: **equality columns first, then range/sort column** — e.g. `(tenant_id, status, created_at DESC)` for `WHERE tenant_id=? AND status=? ORDER BY created_at DESC`.
   - FK columns get indexes (Postgres does not auto-index FKs).
   - Partial indexes for common subsets (`WHERE status IN ('open','overdue')`); covering `INCLUDE` only when it removes heap fetches; GIN for JSONB/arrays/FTS/trgm; BRIN for huge append-only time-ordered tables.
   - Every extra index costs write throughput + storage — justify each one.
7. **Lifecycle, audit, concurrency**
   - `created_at`/`updated_at` (`timestamptz`), soft delete `deleted_at` (with partial indexes/uniques) or status/archive for immutable records.
   - Append-only events/audit log; transactional outbox for reliable integration events.
   - Short transactions, optimistic locking (`version` column) or `SELECT ... FOR UPDATE` for contested rows, unique constraints for idempotency, consistent lock order.
8. **Scale & operations plan** (see §6)
   - Partition append-only/time-series tables; archive/detach old partitions; keyset pagination; read replicas for reporting; materialized views for dashboards; PgBouncer; caching; sharding only with a clear shard key.
9. **Validate & document**
   - Run DDL on real PostgreSQL, seed representative data, run key queries with `EXPLAIN ANALYZE`.
   - Document ERD, table dictionary, access-pattern → index mapping, assumptions, capacity math, trade-offs, and what you'd test at higher volume.

---

## 3. Large-system schema blueprint (generic bounded areas)

Adapt entity names to the actual prompt; this structure covers most large operational systems.

| Area | Typical tables | Key design points |
|---|---|---|
| **Tenancy & identity** | `tenants`, `users`, `memberships(tenant_id,user_id,role)`, `roles/permissions` or role column, `sessions/refresh_tokens`, `api_keys` | Global user identity vs tenant membership M:N; unique `(tenant_id, email)` or global email with memberships; tenant-scoped authorization |
| **Core domain** | Depends on prompt — e.g. `shipments`, `orders`, `quotes/rfqs`, `vendors/customers`, `products` | Surrogate PK + business-number unique per tenant; status; money as `bigint` minor units + `char(3)` currency (or `numeric(12,2)`); refs to tenant/owner; `version` column |
| **Workflow / children** | `shipment_legs`, `shipment_events`, `order_items`, `assignments`, `status_history` | Junction/line tables use composite unique or PK; append-only event tables never updated in place |
| **Documents / media** | `documents(id, tenant_id, entity_type, entity_id, storage_key, mime, size_bytes, checksum, uploaded_by, created_at)` | Metadata in Postgres; blobs in object storage (S3/GCS) — never large BYTEA in the OLTP DB |
| **Billing** | `invoices`, `invoice_lines`, `payments`, `quotes` | Integer minor units or `numeric`; unique invoice number per tenant; partial index for open/overdue; immutable posted records (credit notes instead of edits) |
| **Events / audit** | `audit_logs`, `shipment_events`, `outbox_events` | Append-only, range-partitioned by month; no cascading deletes; worker consumes outbox |
| **Config / extensibility** | `tenant_settings`, JSONB `metadata` columns where sparse | Keep tenant-varying config out of rigid columns; don't hide relational fields in JSONB |

**Multi-tenancy choice to defend:**
> "Shared schema, shared database: `tenant_id` on every tenant-owned row, composite unique keys `(tenant_id, business_key)`, and every list index prefixed with `tenant_id`. That keeps migrations and cross-tenant operations simple for a SaaS. Trade-off: one noisy tenant can affect others → mitigate with connection limits/rate limits, and large tenants can move to a dedicated DB/shard later. Dedicated DB-per-tenant means thousands of schemas/migrations and harder global reporting; I wouldn't start there."
> Optionally mention **Row-Level Security (RLS)** as defense-in-depth: set `app.tenant_id` per transaction and reset on pooled connections; app still filters by `tenant_id` because RLS with transaction pooling adds operational complexity.

---

## 4. Worked example — GoComet-style logistics platform (adapt to prompt)

**Entities**
- `tenants` — freight forwarders/enterprise customers (tenant).
- `users`, `memberships` — global users, tenant-scoped roles (`admin`, `ops`, `viewer`).
- `vendors` / `customers` — carriers, suppliers, buyers per tenant.
- `shipments` — central order/consignment record (status, origin/destination, cargo, owner, money).
- `shipment_legs` — multi-leg routing (sequence, mode, carrier, origin/destination, ETD/ETA).
- `shipment_events` — tracking/status events (append-only, high volume).
- `quotes` (+ `quote_lines`) — RFQ responses from vendors (validity window, amount, currency).
- `invoices` (+ `invoice_lines`) and `payments` — billing.
- `documents` — BOL/invoice PDFs metadata.
- `audit_logs` — who changed what.
- `outbox_events` — events to publish to Celery/RabbitMQ/Redis for notifications/indexing/Neo4j sync.

**Core DDL snippet (Postgres)**

```sql
CREATE TABLE tenants (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  slug TEXT NOT NULL UNIQUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE memberships (
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  role TEXT NOT NULL CHECK (role IN ('admin','ops','viewer')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, user_id)
);
CREATE INDEX memberships_user_idx ON memberships (user_id);

CREATE TABLE shipments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_no TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('draft','booked','in_transit','delivered','cancelled')),
  amount_minor BIGINT NOT NULL CHECK (amount_minor >= 0),
  currency CHAR(3) NOT NULL,
  created_by UUID REFERENCES users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  deleted_at TIMESTAMPTZ,
  version INT NOT NULL DEFAULT 0,
  UNIQUE (tenant_id, shipment_no)
);

-- list: tenant + optional status filter, newest first, active only
CREATE INDEX shipments_tenant_created_idx
  ON shipments (tenant_id, created_at DESC, id DESC)
  WHERE deleted_at IS NULL;
CREATE INDEX shipments_tenant_status_created_idx
  ON shipments (tenant_id, status, created_at DESC)
  WHERE deleted_at IS NULL;
CREATE INDEX shipments_tenant_idx ON shipments (tenant_id);

-- append-only tracking events, monthly partitions
CREATE TABLE shipment_events (
  id BIGINT GENERATED ALWAYS AS IDENTITY,
  tenant_id UUID NOT NULL,
  shipment_id UUID NOT NULL REFERENCES shipments(id),
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL DEFAULT '{}',
  occurred_at TIMESTAMPTZ NOT NULL,
  PRIMARY KEY (id, occurred_at)          -- partition key must be in PK
) PARTITION BY RANGE (occurred_at);
-- + CREATE TABLE shipment_events_2026_12 PARTITION OF shipment_events
--     FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');

CREATE INDEX shipment_events_timeline_idx
  ON shipment_events (tenant_id, shipment_id, occurred_at DESC);

CREATE TABLE invoices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_id UUID REFERENCES shipments(id),
  invoice_no TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('draft','open','paid','overdue','void')),
  total_minor BIGINT NOT NULL CHECK (total_minor >= 0),
  currency CHAR(3) NOT NULL,
  due_date DATE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, invoice_no)
);
-- partial index: only open/overdue invoices matter for collections
CREATE INDEX invoices_open_due_idx
  ON invoices (tenant_id, due_date)
  WHERE status IN ('open','overdue');

CREATE TABLE audit_logs (
  id BIGINT GENERATED ALWAYS AS IDENTITY,
  tenant_id UUID NOT NULL,
  actor_id UUID,
  entity_type TEXT NOT NULL,
  entity_id UUID NOT NULL,
  action TEXT NOT NULL,
  diff JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (id, created_at)
) PARTITION BY RANGE (created_at);
```

**Index reasoning to speak out loud**
- Every tenant query starts with `tenant_id`; composite indexes put equality columns first, then sort (`created_at DESC`), plus `id` tiebreaker for stable keyset pagination.
- FK columns indexed: `memberships(user_id)`, `shipments(tenant_id)`, line/child tables' parent IDs, `shipment_events(tenant_id, shipment_id, ...)`.
- Partial indexes for hot subsets (`WHERE deleted_at IS NULL`, `status IN ('open','overdue')`) reduce index size and write cost.
- `shipment_events` and `audit_logs` are append-only → range partition by time, easy archive/drop old partitions; query always includes time range.
- JSONB only in `payload`/`diff`; GIN index only if we query inside payload (normally we don't).
- Unique constraints `(tenant_id, shipment_no)` / `(tenant_id, invoice_no)` protect duplicates and also serve lookup queries.
- Money stored as integer minor units + currency code (or `numeric(12,2)`); never `float`. Timestamps `timestamptz` (UTC).

---

## 5. Transactions, concurrency & reliability

- **Atomic writes:** e.g. creating a shipment with legs + initial event + outbox event in **one transaction**; rollback on any failure.
- **Concurrency:** optimistic locking with `version INT` (`UPDATE ... WHERE id=? AND version=?`) for edit conflicts; `SELECT ... FOR UPDATE` when a row must be locked (e.g. available capacity); lock rows in consistent order to avoid deadlocks.
- **Idempotency:** unique key on `(tenant_id, idempotency_key)` or external provider event ID so retries/webhooks don't double-create.
- **Transactional outbox:** write `outbox_events` row in same transaction as business change; a worker publishes to RabbitMQ/Redis/Celery and marks published. Avoids "DB committed but event lost".
- **No hot counters:** don't update one dashboard counter row on every event; append events and aggregate via summary table/materialized view/async job.
- **Isolation:** default READ COMMITTED is enough for most OLTP; use stronger isolation or explicit locks only where invariants demand it — state trade-off.
- **Soft delete:** `deleted_at` + partial unique/indexes; preserve history/audit. Do not cascade-delete financial/audit rows (`RESTRICT`).

---

## 6. Scaling a large schema (answer for "what happens at 1M / 100M / 1B rows?")

1. **Measure first** — `pg_stat_statements`, `EXPLAIN (ANALYZE, BUFFERS)`; find sequential scans, N+1 queries, missing indexes, slow sorts.
2. **Indexes that match workload** — composite/partial/covering; avoid over-indexing write-heavy tables; consider BRIN for huge append-only timestamp tables.
3. **Keyset/cursor pagination** — `WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT 50`; avoid large `OFFSET` (scans + discards). Cursor returned to React as `nextCursor`.
4. **Partition big tables** — RANGE by month for events/audit/outbox; drop/detach/archive old partitions to cold storage; partition maintenance plan. Remember Postgres requires partition key in PK/unique constraints.
5. **Read replicas** — route reporting/read-only/exports off the primary; accept replication lag; writes stay on primary. Use separate pool for analytics.
6. **Materialized views / summary tables** — dashboard aggregates refreshed periodically (`REFRESH MATERIALIZED VIEW CONCURRENTLY` needs unique index); trade-off: staleness vs speed.
7. **Archival & retention** — PII/data-retention policy; delete/export by tenant; move cold data to object storage/warehouse.
8. **Connection management** — PgBouncer transaction pooling; don't hold DB sessions open; keep transactions short.
9. **Search** — start with Postgres FTS (`tsvector` + GIN) or `pg_trgm` for wildcard names/numbers; external search engine only if relevance/scale demands.
10. **Caching (Redis)** — hot read-heavy responses/dashboard aggregates, rate limits, session/token revocation; invalidate on writes; never source of truth.
11. **Async work (Celery + Redis/RabbitMQ)** — exports, notifications, document processing, integration sync; status table in Postgres for job progress.
12. **Sharding** — last resort. Choose shard key that keeps most queries single-shard (**`tenant_id`** for multi-tenant SaaS; avoid sharding by timestamp if tenants are active). Cross-tenant analytics → warehouse/read replica. `tenant_id` hash sharding scales writes; huge tenants may need dedicated shard/DB. Vanilla Postgres has no built-in sharding (use Citus/app-level); mention operational cost and resharding pain.
13. **Noisy tenant isolation** — per-tenant rate limits/quotas, separate heavy tenant to dedicated DB/shard; monitor per-tenant usage.
14. **Neo4j (good-to-have)** — only if the product's core value is multi-hop relationship traversal (e.g. supplier → shipment → route → invoice graph / recommendation); keep Postgres as source of truth and sync via outbox/CDC. Otherwise FKs + joins are enough.

**Capacity sanity example (state assumptions):** 100k events/day ≈ 36.5M rows/year; event row ~400 bytes + index overhead ≈ ~20–30 GB/year → monthly partitions ~3M rows each; archive partitions > 12–18 months. (Use arithmetic, not invented precision; say "order of magnitude".)

---

## 7. Zero-downtime migrations & operations (bonus points)

- **Alembic** versioned migrations for FastAPI/SQLAlchemy.
- **Expand → migrate → contract:** add new nullable column/table → deploy code writing both → backfill in batches → switch reads → drop old column/table later.
- **Safe index/constraint creation:** `CREATE INDEX CONCURRENTLY` (cannot run inside a transaction block); `ADD CONSTRAINT ... NOT VALID` then `VALIDATE CONSTRAINT` to reduce lock time on big tables.
- **Backups/DR:** automated snapshots + PITR (WAL archiving); test restore, not just backup.
- **Least privilege:** app role has DML only, migrations role owns DDL; read-only role for replicas/reporting.
- **PII/security:** classify personal data columns, restrict access, mask in logs, retention/deletion process; encryption at rest/in transit.
- **Observability:** slow query logs, `pg_stat_statements`, replication lag, connection pool saturation, partition sizes, bloat/vacuum monitoring.

---

## 8. How this maps to the JD stack (FastAPI + React + Postgres)

- **SQLAlchemy 2.0 models** mirror tables; relationships (`selectinload`) avoid N+1; Alembic owns migrations; Pydantic schemas separate API models from ORM rows.
- **FastAPI API design:** list endpoints expose server-side filters/sort/pagination matching indexes (`tenant_id, status, created_at`); keyset cursor for large/infinite lists; 201/200/204/4xx status codes; validation before DB writes.
- **React:** server state via React Query/`fetch` with cursor-based `useInfiniteQuery` or paginated query keys; filter/sort params exactly match indexed columns; debounce search; loading/error/empty states; optimistic updates invalidated on mutation.
- **Redis:** cache dashboard aggregates/idempotency/rate limits; **Celery/RabbitMQ:** outbox consumer, notifications, exports, sync; **Neo4j:** optional read model for graph queries; **OpenAPI docs** generated from FastAPI as part of deliverables.
- **Frontend note:** React doesn't define schema, but its list/filter/search screens are what justify composite/partial indexes — show you thought about query paths from UI → API → SQL.

---

## 9. Submission format (what to hand in for the assignment)

1. **Assumptions & scope** — actors, core flows, volumes, multi-tenancy, consistency needs, out-of-scope.
2. **ERD** — diagram (dbdiagram.io / Mermaid) with PK/FK/cardinality; group by bounded area.
3. **DDL** — runnable PostgreSQL schema (tables, constraints, indexes, partitions, seed).
4. **Data dictionary** — table/column types, nullability, defaults, meaning, enum/check values.
5. **Access pattern → index mapping table** — query (with `WHERE/ORDER BY`), chosen index, why it helps, what it costs.
6. **Normalization & denormalization note** — 3NF baseline; any JSONB/materialized/summary design and why.
7. **Scaling & operations plan** — partitioning/archival, keyset pagination, replicas, caching, pooling, sharding key, migrations, backup, monitoring.
8. **Transactions & integrity** — atomic flows, locking/optimistic concurrency, idempotency, outbox.
9. **Security/PII & retention** — roles, sensitive data, deletion/retention.
10. **Trade-offs / alternatives considered** — Postgres vs Mongo/Neo4j, shared schema vs DB-per-tenant, soft delete, sharding, etc.
11. **Optional proof** — seed 100k–1M dummy rows, run top queries with `EXPLAIN ANALYZE`, paste plans; include sample SQL queries (reporting, list, dashboard).
12. **Open questions** — things you'd clarify with product/business.

**Quick checklist:** every FK indexed? every list query has a matching index? unique constraints present? money/timestamps correct types? status values constrained? soft-delete respected in uniques/indexes? tenant_id everywhere? partition keys in PK/unique? append-only tables immutable? migration path safe? README/ERD runnable?

---

## 10. Defence Q&A bank (schema-focused)

1. **Why PostgreSQL over MongoDB/NoSQL?** Core data is relational with FKs, joins, transactions, money/billing invariants; Postgres gives constraints + JSONB flexibility when needed. Document-only or massive flexible schemas would favor MongoDB.
2. **Why not Neo4j for everything?** Most operations are CRUD/list/aggregate on entities that need transactions/constraints; Neo4j is good-to-have when multi-hop relationship traversal is the core workload (or as a read model synced from Postgres).
3. **Why 3NF then denormalize?** Normalize first to prevent update anomalies and duplicate truth; denormalize deliberately (snapshot fields, summary tables/materialized views) only where read performance/audit justifies the sync cost.
4. **Why surrogate keys? UUID vs bigint?** Stable FK/API identifier, decouples from changeable business keys. UUIDv7/ULID is globally unique/ordered, safe across services and non-enumerable; bigint is smaller/faster index. Pick one consistently and defend.
5. **Why shared schema multi-tenancy?** Simpler migrations/ops/cross-tenant admin; `tenant_id` + composite indexes enforce isolation. Trade-off noisy neighbor → quotas/rate limits and dedicated shards for huge tenants. Schema/DB-per-tenant is heavier but stronger isolation.
6. **Why `(tenant_id, status, created_at)` index?** equality cols first, then sort; matches list screen query. Leftmost prefix also helps tenant+status queries; separate `(tenant_id, created_at)` handles no-status filters.
7. **Do you index every FK?** Index the ones used in joins/lookups/deletes; FKs aren't auto-indexed in Postgres. Unused FK indexes still cost writes, so justify by query.
8. **Why partial/covering/GIN/BRIN?** Partial: only active/open subset matters, smaller index. Covering `INCLUDE`: index-only scan for selected columns. GIN: JSONB/array/FTS/trgm queries. BRIN: huge append-only timestamp tables where block ranges correlate with time.
9. **What breaks at 1B rows?** Sequential scans, big OFFSET, index bloat/vacuum, storage, backup/restore time, single-primary writes. Fix: partition/archive, keyset pagination, read replicas/warehouse, pooling, then sharding by `tenant_id`.
10. **Partitioning trade-offs?** Better pruning/archival and smaller indexes/partitions, but PK/unique must include partition key, query must filter on partition key, more partitions to manage, cross-partition queries slower. Don't partition small tables.
11. **How do you keep money/time correct?** Integer minor units + currency code (or `numeric`), never float; `timestamptz` UTC, convert in UI, store user timezone separately for display/notification rules.
12. **How do you audit changes?** Append-only `audit_logs`/`shipment_events` with actor/entity/action/diff/timestamp; ideally written in same transaction/trigger; partition by time; immutable records, no cascading deletes.
13. **How do you guarantee events aren't lost?** Transactional outbox: business write + outbox row in one transaction; relay worker publishes to RabbitMQ/Redis/Celery with retry/idempotent consumers. In-process FastAPI BackgroundTasks aren't durable across restarts.
14. **How do you handle concurrent edits?** Optimistic `version` check for normal edits; `SELECT ... FOR UPDATE` for contested invariants (capacity/seat/stock); unique constraints for duplicates/races; consistent lock order.
15. **When JSONB?** Sparse optional attributes, external payload snapshots, tenant-specific config where querying isn't central; not for fields needing FK/constraints/heavy filtering. GIN only when queried.
16. **Soft delete vs hard delete?** Soft delete (`deleted_at`) keeps history/audit, requires partial indexes/uniques and app filters; financial/audit records should be immutable/voided rather than deleted. PII deletion requirements may require anonymization/hard delete workflow.
17. **How do you handle schema migrations with zero downtime?** Alembic + expand-contract, concurrent indexes, `NOT VALID` constraints then validate, batched backfill, feature flags/dual writes; never a destructive lock-heavy migration in peak.
18. **Read replica lag?** Route reporting/exports to replica, writes + read-after-write checks to primary; UX must tolerate eventual freshness; never use replica for checkout/invoice write decisions.
19. **How would you shard if forced?** Shard by `tenant_id` (most queries single-tenant, co-locate data); consistent hash/range mapping in routing layer; cross-shard analytics to warehouse; huge tenant → dedicated shard; resharding is painful, so delay until measured.
20. **How did you validate the design?** Ran DDL, seeded data, `EXPLAIN ANALYZE` on top queries to confirm index usage; checked constraints reject invalid writes; measured query plans/sizes. If not run, say honestly what you'd test.
21. **How does FastAPI/React use this?** SQLAlchemy mappings + Pydantic schemas + cursor/list endpoints matching indexes; React Query/`useInfiniteQuery` sends cursor/filter params; indexes are chosen from those screens' queries.
22. **What would you improve with more time?** Seed realistic volume + EXPLAIN plans, load test partition pruning, RLS defense-in-depth, PgBouncer config, deletion/retention automation, more rigorous capacity math, data dictionary review.

---

## 11. Handling challenges (schema version)

When they push back ("why not table X?", "this will be slow at scale", "why denormalized here?"):

1. **Acknowledge + restate:** "Fair — a single `tenant_id` index won't help a status-filtered list sorted by date."
2. **Give reasoning + evidence:** "I added `(tenant_id, status, created_at DESC)` because the list query filters status and sorts by date; I verified with `EXPLAIN`."
3. **Name the trade-off:** "That costs extra write/storage on status updates, which is acceptable because status changes are rare compared to reads."
4. **Concede limits and propose fix:** "If write volume were much higher, I'd drop the partial secondary index and use partitioning/caching; for deep pages I'd switch OFFSET to keyset."
5. **If genuinely missed:** "You're right, I didn't handle soft-deleted rows in the unique constraint. I'd make it a partial unique index `WHERE deleted_at IS NULL`." — honesty + fix beats bluffing.

**Never:** claim you benchmarked if you didn't, say a design has no downsides, or invent production numbers. Say "my assumption is X; I'd validate with Y."

---

## 12. One-liners to keep ready

- *"Normalize for write integrity, denormalize only with a measured read reason."*
- *"Indexes are designed from queries, not from columns."*
- *"`tenant_id` comes first in tenant-owned composite keys/indexes."*
- *"Append-only data gets partitioned by time and archived; mutable operational data stays normalized."*
- *"Keyset pagination instead of OFFSET at scale."*
- *"Sharding by `tenant_id` is the last step, not the first."*
- *"DB constraints are truth; app validation is UX."*
- *"Choice → reason → trade-off → what I'd change at 10x/1B rows."*

---

## 13. Full example + end-to-end walkthrough (appendix)

> This is a complete worked answer you can adapt to tomorrow's prompt. It extends the §4 logistics example into a full large-system schema and shows **how to present it in 5 minutes**.
> **Example prompt:** *"Design the database schema for a large multi-tenant freight-forwarding / shipment-tracking platform."* If the actual prompt is different, keep the method and replace the entities.

### 13.1 Example requirements & assumptions (state these first)

- **Tenants:** 5,000 freight-forwarder companies; **users:** ~250k; multi-tenant SaaS with strict tenant isolation.
- **Scale:** ~5M shipments/year, ~5 legs per shipment, ~20 tracking events per shipment → **~100M events/year**; ~4M invoices/year.
- **Read/write:** ~90–95% reads (lists, tracking views, dashboards); writes moderate; events append-heavy.
- **Retention:** 12–18 months hot in PostgreSQL; older events/audit archived/detached; invoices retained per finance policy.
- **Consistency:** money/invoice/payment data must be transactional and exact; dashboards may be eventually consistent; tracking events are append-only.
- **Stack assumption:** PostgreSQL primary + FastAPI/SQLAlchemy/Alembic; React consumes paginated REST APIs; Redis for cache/rate limits; Celery + RabbitMQ/Redis for async; Neo4j only as optional read model for graph queries.

### 13.2 ERD (main tables)

```mermaid
erDiagram
    TENANTS ||--o{ MEMBERSHIPS : has
    USERS ||--o{ MEMBERSHIPS : joins
    TENANTS ||--o{ CUSTOMERS : owns
    TENANTS ||--o{ VENDORS : owns
    TENANTS ||--o{ SHIPMENTS : owns
    TENANTS ||--o{ RFQS : owns
    TENANTS ||--o{ QUOTES : owns
    TENANTS ||--o{ INVOICES : owns
    TENANTS ||--o{ DOCUMENTS : owns
    TENANTS ||--o{ AUDIT_LOGS : records
    TENANTS ||--o{ OUTBOX_EVENTS : emits
    CUSTOMERS ||--o{ SHIPMENTS : places
    SHIPMENTS ||--|{ SHIPMENT_LEGS : has
    SHIPMENTS ||--o{ SHIPMENT_EVENTS : tracks
    SHIPMENTS ||--o{ RFQS : requests
    RFQS ||--o{ QUOTES : receives
    VENDORS ||--o{ QUOTES : submits
    VENDORS ||--o{ SHIPMENT_LEGS : carries
    SHIPMENTS ||--o{ INVOICES : billed
    INVOICES ||--|{ INVOICE_LINES : contains
    INVOICES ||--o{ PAYMENTS : paid_by
    INVOICES ||--o{ DOCUMENTS : attaches
    SHIPMENTS ||--o{ DOCUMENTS : attaches
```

*`locations` is a shared reference table (ports/warehouses) referenced by shipments and legs; omitted from the diagram for readability.*

### 13.3 Table dictionary (key columns + why)

| Table | Key columns / constraints | Design note |
|---|---|---|
| `tenants` | `id PK`, `slug UNIQUE` | Root tenant record; every tenant-owned row carries `tenant_id` |
| `users` | `id PK`, `email UNIQUE`, `password_hash` | Global identity; users join tenants through `memberships` |
| `memberships` | `(tenant_id, user_id) PK`, `role CHECK('admin','ops','viewer')`, index `user_id` | M:N user↔tenant; supports multi-tenant users |
| `locations` | `id PK`, `code UNIQUE`, `country_code` | Shared reference data; small, cacheable |
| `customers` | `id PK`, `UNIQUE(tenant_id, code)`, `deleted_at` | Tenant's customers; soft delete + partial index |
| `vendors` | `id PK`, `UNIQUE(tenant_id, code)`, `type CHECK(...)` | Carriers/warehouses/customs brokers/suppliers |
| `shipments` | `id PK`, `UNIQUE(tenant_id, shipment_no)`, `tenant_id FK`, `status`, `customer_id`, `version`, `deleted_at` | Central aggregate; current status + `latest_event_at` are **read-optimized projections** of events |
| `shipment_legs` | `id PK`, `UNIQUE(shipment_id, seq)`, `mode`, carrier FK, ETD/ETA | Ordered child rows; child reached via shipment (no duplicated `tenant_id`) |
| `shipment_events` | `id`, `occurred_at` in `PK(id, occurred_at)`, `tenant_id`, `shipment_id FK`, `event_type`, `payload JSONB` | Append-only, **range-partitioned monthly**; source of truth for tracking history |
| `rfqs` | `id PK`, `shipment_id FK`, `status`, `deadline` | Request for quotation per shipment |
| `quotes` | `id PK`, `rfq_id FK`, `vendor_id FK`, `amount_minor`, `currency`, `valid_until`, index `(tenant_id,status,valid_until)` | Partial unique index ensures **one accepted quote per RFQ** |
| `invoices` | `id PK`, `UNIQUE(tenant_id, invoice_no)`, `status`, `total_minor`, `currency`, `due_date`, `version` | Financial record: draft/open/paid/overdue/void, no hard delete |
| `invoice_lines` | `id PK`, `invoice_id FK`, `quantity NUMERIC(12,3)`, `line_total_minor` | Line amounts; invoice total checked in transaction |
| `payments` | `id PK`, `invoice_id FK`, `UNIQUE(tenant_id, provider_reference)` | Provider ref uniqueness = webhook/retry idempotency |
| `documents` | `id PK`, nullable `shipment_id`/`invoice_id` with XOR CHECK, `storage_key UNIQUE` | Blobs in object storage; Postgres stores metadata only |
| `audit_logs` | `PK(id, created_at)`, actor, entity, action, `diff JSONB` | Append-only, monthly partitions; index by tenant+entity+time |
| `outbox_events` | `PK id`, `status`, `available_at`, `payload JSONB` | Written in same transaction as business change; worker publishes to Celery/RabbitMQ/Redis |

### 13.4 Reference DDL (complete example — adapt names/columns to prompt)

*Core `tenants`, `users`, `memberships`, `shipments`, `invoices`, `audit_logs`, `shipment_events` were shown in §4; this is the full set with the extra tables and relationships used in the walkthrough.*

```sql
-- Shared reference data
CREATE TABLE locations (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  country_code CHAR(2) NOT NULL
);

-- Identity / tenancy (same as §4 + customers/vendors)
CREATE TABLE customers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  code TEXT NOT NULL,
  name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  deleted_at TIMESTAMPTZ,
  UNIQUE (tenant_id, code)
);
CREATE INDEX customers_tenant_idx ON customers (tenant_id) WHERE deleted_at IS NULL;

CREATE TABLE vendors (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  code TEXT NOT NULL,
  name TEXT NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('carrier','customs_broker','warehouse','supplier')),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','inactive')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  deleted_at TIMESTAMPTZ,
  UNIQUE (tenant_id, code)
);
CREATE INDEX vendors_tenant_idx ON vendors (tenant_id) WHERE deleted_at IS NULL;
-- optional wildcard name search:
-- CREATE EXTENSION IF NOT EXISTS pg_trgm;
-- CREATE INDEX vendors_name_trgm_idx ON vendors USING gin (name gin_trgm_ops) WHERE deleted_at IS NULL;

CREATE TABLE shipments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_no TEXT NOT NULL,
  customer_id UUID REFERENCES customers(id),
  origin_location_id BIGINT REFERENCES locations(id),
  destination_location_id BIGINT REFERENCES locations(id),
  status TEXT NOT NULL CHECK (status IN ('draft','booked','in_transit','delivered','cancelled')),
  latest_event_at TIMESTAMPTZ,
  amount_minor BIGINT NOT NULL CHECK (amount_minor >= 0),
  currency CHAR(3) NOT NULL,
  created_by UUID REFERENCES users(id),
  version INT NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  deleted_at TIMESTAMPTZ,
  UNIQUE (tenant_id, shipment_no)
);
CREATE INDEX shipments_tenant_created_idx
  ON shipments (tenant_id, created_at DESC, id DESC) WHERE deleted_at IS NULL;
CREATE INDEX shipments_tenant_status_created_idx
  ON shipments (tenant_id, status, created_at DESC, id DESC) WHERE deleted_at IS NULL;
CREATE INDEX shipments_customer_idx ON shipments (tenant_id, customer_id) WHERE deleted_at IS NULL;

CREATE TABLE shipment_legs (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  shipment_id UUID NOT NULL REFERENCES shipments(id) ON DELETE CASCADE,
  seq SMALLINT NOT NULL CHECK (seq > 0),
  mode TEXT NOT NULL CHECK (mode IN ('sea','air','road','rail')),
  carrier_vendor_id UUID REFERENCES vendors(id),
  origin_location_id BIGINT REFERENCES locations(id),
  destination_location_id BIGINT REFERENCES locations(id),
  etd TIMESTAMPTZ,
  eta TIMESTAMPTZ,
  status TEXT NOT NULL CHECK (status IN ('planned','in_transit','completed','cancelled')),
  UNIQUE (shipment_id, seq)
);
CREATE INDEX shipment_legs_carrier_idx ON shipment_legs (carrier_vendor_id);

CREATE TABLE shipment_events (
  id BIGINT GENERATED ALWAYS AS IDENTITY,
  tenant_id UUID NOT NULL,
  shipment_id UUID NOT NULL REFERENCES shipments(id),
  event_type TEXT NOT NULL,
  location_id BIGINT REFERENCES locations(id),
  payload JSONB NOT NULL DEFAULT '{}',
  occurred_at TIMESTAMPTZ NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (id, occurred_at)
) PARTITION BY RANGE (occurred_at);
-- Example monthly partition (others created ahead of time by migration/pg_partman):
CREATE TABLE shipment_events_2026_12 PARTITION OF shipment_events
  FOR VALUES FROM ('2026-12-01 00:00:00+00') TO ('2027-01-01 00:00:00+00');
CREATE INDEX shipment_events_timeline_idx
  ON shipment_events (tenant_id, shipment_id, occurred_at DESC);

CREATE TABLE rfqs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_id UUID NOT NULL REFERENCES shipments(id),
  status TEXT NOT NULL CHECK (status IN ('open','awarded','cancelled','expired')),
  deadline TIMESTAMPTZ NOT NULL,
  created_by UUID REFERENCES users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX rfqs_tenant_status_idx ON rfqs (tenant_id, status, deadline);
CREATE INDEX rfqs_shipment_idx ON rfqs (shipment_id);

CREATE TABLE quotes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  rfq_id UUID NOT NULL REFERENCES rfqs(id) ON DELETE CASCADE,
  vendor_id UUID NOT NULL REFERENCES vendors(id),
  amount_minor BIGINT NOT NULL CHECK (amount_minor >= 0),
  currency CHAR(3) NOT NULL,
  valid_until TIMESTAMPTZ,
  status TEXT NOT NULL CHECK (status IN ('submitted','accepted','rejected','withdrawn','expired')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX quotes_rfq_idx ON quotes (rfq_id);
CREATE INDEX quotes_vendor_idx ON quotes (vendor_id);
CREATE INDEX quotes_tenant_status_valid_idx ON quotes (tenant_id, status, valid_until);
-- only one accepted quote per RFQ (DB-enforced business rule)
CREATE UNIQUE INDEX quotes_one_accepted_per_rfq_idx ON quotes (rfq_id) WHERE status = 'accepted';

CREATE TABLE invoices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_id UUID REFERENCES shipments(id),
  invoice_no TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('draft','open','paid','overdue','void')),
  currency CHAR(3) NOT NULL,
  total_minor BIGINT NOT NULL CHECK (total_minor >= 0),
  issued_at TIMESTAMPTZ,
  due_date DATE,
  version INT NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  deleted_at TIMESTAMPTZ,
  UNIQUE (tenant_id, invoice_no)
);
CREATE INDEX invoices_tenant_due_idx
  ON invoices (tenant_id, due_date) WHERE status IN ('open','overdue') AND deleted_at IS NULL;
CREATE INDEX invoices_shipment_idx ON invoices (shipment_id);

CREATE TABLE invoice_lines (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  invoice_id UUID NOT NULL REFERENCES invoices(id) ON DELETE CASCADE,
  description TEXT NOT NULL,
  quantity NUMERIC(12,3) NOT NULL CHECK (quantity > 0),
  unit_amount_minor BIGINT NOT NULL CHECK (unit_amount_minor >= 0),
  line_total_minor BIGINT NOT NULL CHECK (line_total_minor >= 0),
  currency CHAR(3) NOT NULL
);
CREATE INDEX invoice_lines_invoice_idx ON invoice_lines (invoice_id);

CREATE TABLE payments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  invoice_id UUID NOT NULL REFERENCES invoices(id),
  amount_minor BIGINT NOT NULL CHECK (amount_minor > 0),
  currency CHAR(3) NOT NULL,
  method TEXT NOT NULL CHECK (method IN ('bank_transfer','card','other')),
  provider_reference TEXT,
  status TEXT NOT NULL CHECK (status IN ('pending','succeeded','failed','refunded')),
  paid_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, provider_reference)
);
CREATE INDEX payments_invoice_idx ON payments (invoice_id);

CREATE TABLE documents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  shipment_id UUID REFERENCES shipments(id),
  invoice_id UUID REFERENCES invoices(id),
  doc_type TEXT NOT NULL CHECK (doc_type IN ('bill_of_lading','invoice','packing_list','customs','other')),
  file_name TEXT NOT NULL,
  storage_key TEXT NOT NULL UNIQUE,
  mime_type TEXT NOT NULL,
  size_bytes BIGINT NOT NULL CHECK (size_bytes >= 0),
  checksum_sha256 CHAR(64),
  uploaded_by UUID REFERENCES users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CHECK ((shipment_id IS NOT NULL) <> (invoice_id IS NOT NULL))
);
CREATE INDEX documents_shipment_idx ON documents (shipment_id) WHERE shipment_id IS NOT NULL;
CREATE INDEX documents_invoice_idx ON documents (invoice_id) WHERE invoice_id IS NOT NULL;
CREATE INDEX documents_tenant_idx ON documents (tenant_id, created_at DESC);

CREATE TABLE audit_logs (
  id BIGINT GENERATED ALWAYS AS IDENTITY,
  tenant_id UUID NOT NULL,
  actor_user_id UUID,
  entity_type TEXT NOT NULL,
  entity_id UUID NOT NULL,
  action TEXT NOT NULL,
  diff JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (id, created_at)
) PARTITION BY RANGE (created_at);
CREATE INDEX audit_logs_entity_idx
  ON audit_logs (tenant_id, entity_type, entity_id, created_at DESC);

CREATE TABLE outbox_events (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  aggregate_type TEXT NOT NULL,
  aggregate_id UUID NOT NULL,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','published','failed')),
  attempts INT NOT NULL DEFAULT 0,
  available_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  published_at TIMESTAMPTZ
);
CREATE INDEX outbox_pending_idx ON outbox_events (available_at) WHERE status = 'pending';
```

### 13.5 Access pattern → index mapping (the table interviewers love)

| User flow / query | Query shape | Index / constraint that serves it |
|---|---|---|
| Login | `users WHERE email = $1` | `UNIQUE(users.email)` |
| My tenants | `memberships WHERE user_id = $1` | `memberships_user_idx(user_id)` |
| Shipment list (no status filter), keyset page | `WHERE tenant_id=$1 AND deleted_at IS NULL AND (created_at,id) < ($2,$3) ORDER BY created_at DESC, id DESC LIMIT 50` | `shipments_tenant_created_idx (tenant_id, created_at DESC, id DESC) WHERE deleted_at IS NULL` |
| Shipment list filtered by status, keyset page | `WHERE tenant_id=$1 AND status=$2 AND deleted_at IS NULL AND (created_at,id) < ($3,$4) ORDER BY created_at DESC, id DESC LIMIT 50` | `shipments_tenant_status_created_idx (tenant_id, status, created_at DESC, id DESC) WHERE deleted_at IS NULL` |
| Shipment by business number | `WHERE tenant_id=$1 AND shipment_no=$2` | `UNIQUE(tenant_id, shipment_no)` |
| Shipment detail by id | `WHERE id=$1 AND tenant_id=$2` (tenant check mandatory) | PK on `id` + `tenant_id` check in app/RLS |
| Legs of shipment | `WHERE shipment_id=$1 ORDER BY seq` | `UNIQUE(shipment_id, seq)` |
| Tracking timeline (last 30 days) | `WHERE tenant_id=$1 AND shipment_id=$2 AND occurred_at >= $3 ORDER BY occurred_at DESC` | `shipment_events_timeline_idx (tenant_id, shipment_id, occurred_at DESC)` + partition pruning |
| Open RFQs | `WHERE tenant_id=$1 AND status='open' AND deadline > now()` | `rfqs_tenant_status_idx (tenant_id, status, deadline)` |
| Quotes for RFQ | `WHERE rfq_id=$1` | `quotes_rfq_idx(rfq_id)` |
| At most one accepted quote | concurrent accepts on same RFQ | `UNIQUE quotes_one_accepted_per_rfq_idx(rfq_id) WHERE status='accepted'` |
| Open invoices by due date | `WHERE tenant_id=$1 AND status IN ('open','overdue') AND deleted_at IS NULL ORDER BY due_date` | `invoices_tenant_due_idx (tenant_id, due_date) WHERE status IN ('open','overdue') AND deleted_at IS NULL` |
| Invoice lines / payments | `WHERE invoice_id=$1` | `invoice_lines_invoice_idx`, `payments_invoice_idx` |
| Vendor name search (optional) | `name ILIKE '%acme%'` | GIN `vendors_name_trgm_idx` (`pg_trgm`) |
| Documents for shipment/invoice | `WHERE shipment_id=$1` / `WHERE invoice_id=$1` | partial `documents_shipment_idx` / `documents_invoice_idx` |
| Outbox worker (pending jobs) | `status='pending' AND available_at <= now()` | `outbox_pending_idx (available_at) WHERE status='pending'` + `FOR UPDATE SKIP LOCKED` |
| Audit trail for an entity | `WHERE tenant_id=$1 AND entity_type=$2 AND entity_id=$3 ORDER BY created_at DESC` | `audit_logs_entity_idx` + time range for partition pruning |

### 13.6 Representative queries to show in the interview

**A. Keyset pagination (fast deeper pages):**

```sql
SELECT id, shipment_no, status, created_at
FROM shipments
WHERE tenant_id = $1
  AND status = 'in_transit'
  AND deleted_at IS NULL
  AND (created_at, id) < ($2, $3)
ORDER BY created_at DESC, id DESC
LIMIT 50;
```
- Matches `shipments_tenant_status_created_idx`; `EXPLAIN` should show **Index Scan** on it (plus maybe limit).
- Bad version: `OFFSET 50000 LIMIT 50` scans/discards 50k rows and gets slower with depth.
- API returns `{items, nextCursor}`; React `useInfiniteQuery` or "Load more" sends cursor back.

**B. Tracking status update + event + outbox in one transaction:**

```sql
BEGIN;

INSERT INTO shipment_events (tenant_id, shipment_id, event_type, occurred_at, payload)
VALUES ($tenant_id, $shipment_id, $event_type, $occurred_at, $payload_jsonb);

UPDATE shipments
SET status = $new_status,
    latest_event_at = $occurred_at,
    updated_at = now()
WHERE id = $shipment_id AND tenant_id = $tenant_id;

INSERT INTO outbox_events (tenant_id, aggregate_type, aggregate_id, event_type, payload)
VALUES ($tenant_id, 'shipment', $shipment_id, 'shipment.status_changed', $event_jsonb);

COMMIT;
```
- Current `status`/`latest_event_at` on `shipments` is deliberate denormalized read state so list/dashboard queries don't scan events; history remains in `shipment_events`, so projection can be rebuilt.
- Outbox row is committed atomically → no lost event to Celery/RabbitMQ.

**C. Worker claims pending outbox events safely:**

```sql
SELECT id, event_type, payload
FROM outbox_events
WHERE status = 'pending' AND available_at <= now()
ORDER BY id
LIMIT 50
FOR UPDATE SKIP LOCKED;
```
- Multiple Celery workers can poll safely; `SKIP LOCKED` avoids duplicate processing/lock contention; mark `published`/`attempts += 1` in same transaction.

**D. Dashboard counts (use summary/materialized view at scale):**

```sql
SELECT status, count(*) AS cnt
FROM shipments
WHERE tenant_id = $1 AND deleted_at IS NULL
GROUP BY status;
```
- Fine at small volume with `(tenant_id, status, ...)` index/bitmap scan; at large volume don't run live counts per request → periodic summary table/materialized view refreshed concurrently, cached in Redis; UI accepts slight staleness.

### 13.7 The 5-minute spoken walkthrough (rehearse once out loud)

> **0:00–0:45 — Requirements & assumptions.** "I assumed a multi-tenant SaaS: 5,000 tenants, ~5M shipments/year and ~100M tracking events/year. Reads dominate, financial data needs strict consistency, tracking events are append-only, 12–18 months hot data. I'll list out-of-scope items like a data warehouse as assumptions."
>
> **0:45–2:15 — ERD & bounded areas.** "I split the schema into tenancy/identity (`tenants`, `users`, `memberships`), master data (`customers`, `vendors`, `locations`), core shipment (`shipments`, `shipment_legs`, `shipment_events`), procurement (`rfqs`, `quotes`), finance (`invoices`, `invoice_lines`, `payments`), documents, and audit/outbox. `users` are global and join tenants via `memberships`, so one login can work across tenants. `shipments` is the aggregate root; legs and events hang off it."
>
> **2:15–3:15 — Keys, constraints & normalization.** "Surrogate UUID keys for entities and composite PK `(tenant_id, user_id)` for memberships; natural business numbers are unique per tenant like `UNIQUE(tenant_id, shipment_no)`. All tables are 3NF; money is integer minor units + currency; timestamps are `timestamptz` UTC. Constraints encode business rules: CHECKs on statuses, FK restrict/cascade decisions, one accepted quote per RFQ via partial unique index, and `version` columns for optimistic edits. JSONB is only in event payloads/audit diffs, not core columns."
>
> **3:15–4:15 — Indexes from access patterns.** "Every tenant list starts with `tenant_id`. Shipment list without filter uses `(tenant_id, created_at DESC, id DESC) WHERE deleted_at IS NULL`; with status filter uses `(tenant_id, status, created_at DESC, id DESC) WHERE deleted_at IS NULL`. Tracking timeline uses `(tenant_id, shipment_id, occurred_at DESC)` and queries always include a time range so monthly partitions prune. Open invoices have a partial index on due date. FK columns used in joins/lookups are indexed. I'd show `EXPLAIN ANALYZE` on seeded data to verify index scans and no seq scans on big tables."
>
> **4:15–5:00 — Scale, concurrency & trade-offs.** "`shipment_events` and `audit_logs` are monthly range partitions; old partitions are detached/archived. Lists use keyset pagination, not deep OFFSET. Read replicas take reports/dashboards, materialized views/summary tables serve aggregates, PgBouncer pools connections. Payments use a unique provider reference for idempotency; outbox events are written in the same transaction and consumed with `FOR UPDATE SKIP LOCKED`. I use Postgres as source of truth; Neo4j would only be an optional read model for multi-hop graph queries if needed. Sharding by `tenant_id` is the last resort only when a single primary is exhausted."
>
> **Then stop and invite questions** — "Which part would you like me to go deeper on: the ERD, indexes, or scaling?"

### 13.8 Capacity math to keep in your pocket (order-of-magnitude)

- **Shipments:** 5M/year × ~300 B/row ≈ 1.5 GB/year + indexes → roughly 5–10 GB/year with text/index overhead; over 5 years ~25–50 GB. Fine on one primary with proper indexes.
- **Shipment events:** 100M/year × ~300–400 B (with JSONB payload + indexes) ≈ 40–60 GB/year; **monthly partition ≈ 8M rows / 3–5 GB**; keep 12–18 months hot (~50–90 GB), archive older partitions to object storage/warehouse.
- **Invoices/lines/payments:** ~4M invoices/year × ~400 B ≈ 2 GB/year + lines/payments few GB/year — small compared to events.
- **Audit logs:** proportional to writes, similar append-only treatment; partition monthly and archive.
- **Outbox:** keep tiny by deleting/marking published rows after retention (e.g. 7 days); partial pending index stays small.
- Say **"these are estimates from assumed row sizes; I'd confirm with actual `pg_total_relation_size` and `EXPLAIN (ANALYZE, BUFFERS)`."**

### 13.9 Trade-offs to mention without being asked

1. **Current status on `shipments` vs event history:** duplicating `status`/`latest_event_at` is intentional read optimization; source of truth = events; update in same transaction; periodic reconciliation if needed.
2. **`tenant_id` denormalized on some child tables** (`shipment_events`, `quotes`, `invoices`, `documents`, audit) for tenant-prefixed indexes/partition pruning; `shipment_legs` reaches tenant via `shipments` to avoid redundant columns. State why each choice was made.
3. **Documents with two nullable FKs + XOR check** gives FK integrity for shipment/invoice docs; if many more entity types need attachments, I'd switch to dedicated attachment tables or a generic polymorphic table and accept losing FK enforcement.
4. **Shared schema multi-tenancy** vs database-per-tenant: shared schema keeps migrations/ops/global queries simple; noisy-tenant isolation via quotas/rate limits + move huge tenants to dedicated shard/DB if needed.
5. **`UNIQUE(tenant_id, shipment_no)`** cannot be used directly for `WHERE tenant_id=? ORDER BY created_at`; separate composite index is still needed — constraints serve uniqueness/lookup, not sorting.
6. **No sharding in the initial design:** replicas + partitioning + archiving + caching handle the stated scale; sharding adds major operational cost and should be triggered by measured write/storage limits.

### 13.10 Follow-ups they might ask on this exact example

- *"Why is `tenant_id` on `shipment_events` if `shipment_id` already tells us the tenant?"* → avoids join for tenant isolation/authorization and enables `(tenant_id, shipment_id, occurred_at)` index/partition pruning; accept small denormalization consistency risk (always written from shipment's tenant).
- *"How do you ensure one accepted quote?"* → partial unique index + transaction that updates RFQ status; race-safe at DB level.
- *"What if shipment status update and event insert fail separately?"* → single transaction; outbox same transaction; retries idempotent via event/outbox processing.
- *"How do you archive a partition?"* → detach/export old monthly partitions; queries constrained by time range avoid hitting archive table; app keeps recent partitions attached.
- *"Why not Neo4j?"* → Postgres handles transactional core with constraints; graph queries would be an extra read model fed from outbox/CDC if relationship traversal becomes central.
- *"How would React/FastAPI use this?"* → SQLAlchemy models map tables, Pydantic schemas for API; React Query list hooks send tenant/status/cursor/limit params matching indexes; mutations invalidate queries and are committed transactionally.

