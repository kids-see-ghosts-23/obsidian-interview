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
