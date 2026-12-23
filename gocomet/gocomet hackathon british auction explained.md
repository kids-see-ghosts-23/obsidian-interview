# GoComet Hackathon — British Auction in RFQ System (Simplified Explanation)

> **Assignment:** Build an RFQ (Request for Quotation) system with British Auction–style bidding.
> **Duration:** 24 hours | **Team:** 2–4 members.
> **What this file does:** starts with the **database-schema-first approach + reference DDL (§0)**, then explains each requirement in plain English, the exact extension logic with worked examples, API/UI suggestions, assumptions to document, and a 24h build/test plan.

---

## 0. FIRST DELIVERABLE — Database schema: approach + reference schema

> The hackathon starts with **database schema design** — do this before writing APIs or UI. Below is the schema-design approach, requirement→schema mapping, full reference DDL, invariants, indexes, and how to defend it.

### 0.1 What the first deliverable should contain
1. **ERD** (entities, relationships, cardinalities)
2. **Runnable DDL** (tables, keys, constraints, indexes, seed/sample inserts)
3. **Data dictionary** — table/column, type, nullability, meaning
4. **Business-rule mapping** — which validation/invariant is enforced where (DB constraint vs service transaction)
5. **Query/access-pattern mapping** — listing page, details page, leaderboard, activity log, bid insert
6. **Assumptions** — boundary behavior, multiple bids per supplier, ranking tie-break
7. **Concurrency/scaling note** — how bid submission stays correct when two bids arrive together

### 0.2 Step-by-step schema design approach (schema first, UI later)

1. **Read the requirements and list read/write paths first.**
   - Writes: create RFQ, submit bid, extend auction (updates RFQ close + inserts extension log).
   - Reads: auction listing (lowest bid, current close, forced close, status), details page (leaderboard/ranks, quote details, config, activity log).
2. **Extract entities (nouns) → tables.**
   - RFQ / auction configuration + timestamps → `rfqs`
   - Quote submission / bid → `bids` (append-only history)
   - Time extension log → `auction_extensions` (append-only audit)
   - Supplier ranking (L1, L2, L3…), current lowest bid, auction status → **derived** (not stored) to avoid stale/contradictory data
4. **Define relationships & cardinality.**
   - One `rfq` → many `bids` (`rfq_id` FK)
   - One `rfq` → many `auction_extensions` (`rfq_id` FK)
   - One triggering `bid` → at most one actual extension (`bid_id` FK + UNIQUE)
5. **Separate immutable vs mutable state.**
   - Immutable after creation: `bid_start_at`, `initial_bid_close_at`, `forced_bid_close_at`, config (`X`, `Y`, trigger flags), `reference_id`.
   - Mutable: `current_bid_close_at` (only ever increases, clamped at forced close), `updated_at`.
   - Append-only: `bids`, `auction_extensions` (never update/delete history).
6. **Choose keys & data types.**
   - Surrogate PKs (`UUID` or `BIGINT`), natural business key `reference_id UNIQUE`.
   - Timestamps: `TIMESTAMPTZ` (store UTC); dates like pickup/validity: `DATE`.
   - Money/charges: `NUMERIC(14,2)` (or integer minor units) with `CHECK >= 0`; never float.
   - Minutes: `INT` with `CHECK > 0`.
   - Trigger settings: three booleans on `rfqs` — `trigger_on_bid`, `trigger_on_any_rank_change`, `trigger_on_l1_change`.
7. **Translate validation rules into DB constraints (and service logic where cross-row).**
   - DB `CHECK`s: `forced_bid_close_at > initial_bid_close_at`, `initial_bid_close_at > bid_start_at`, `current_bid_close_at BETWEEN initial_bid_close_at AND forced_bid_close_at`, charges >= 0, transit > 0, `total_price = freight + origin + destination`, X/Y > 0.
   - Cross-row/transaction rules: bid only when active, lowering rule per supplier, ranking/trigger detection, extension clamp `min(currentClose + Y, forcedClose)` → enforce inside locked service transaction (row lock on `rfqs`).
8. **Design indexes from the exact queries.**
   - Listing: `rfqs` ordered/current close index; lowest bid derived with `bids` ranking index.
   - Details leaderboard: `bids (rfq_id, total_price ASC, submitted_at ASC, id ASC)`.
   - Per-supplier latest bid/revision check: `bids (rfq_id, carrier_name, submitted_at DESC)`.
   - Extension/activity history: `auction_extensions (rfq_id, created_at)`.
9. **Plan concurrency & integrity.**
   - Submit bid transaction: `SELECT ... FROM rfqs WHERE id = ? FOR UPDATE` → validate active → snapshot old ranking → insert bid → compute new ranking/triggers → clamp/extend `rfqs.current_bid_close_at` → insert `auction_extensions` → commit.
   - `UNIQUE(bid_id)` on extensions guarantees one +Y extension per bid event even if multiple triggers match.
10. **Validate the schema before building features.**
    - Run DDL; insert seed RFQs; test constraints reject invalid rows; run leaderboard/listing/activity queries; confirm indexes used (`EXPLAIN` for larger data); document assumptions.

### 0.3 Requirement → schema mapping (how requirements land in tables)

| Requirement | Stored in / derived from | Enforcement / note |
|---|---|---|
| RFQ creation fields + reference ID | `rfqs` (`name`, `reference_id UNIQUE`, `bid_start_at`, `initial_bid_close_at`, `current_bid_close_at`, `forced_bid_close_at`, `pickup_service_date`) | NOT NULL + CHECKs; `forced > initial close > start` |
| British Auction config X, Y, triggers | `rfqs.trigger_window_minutes`, `extension_minutes`, `trigger_on_bid`, `trigger_on_any_rank_change`, `trigger_on_l1_change` | `CHECK > 0`; flags default true; config fixed per RFQ |
| Quote submission fields | `bids` (`carrier_name`, `freight_charge`, `origin_charge`, `destination_charge`, `total_price`, `transit_time_days`, `validity_date`, `submitted_at`) | NOT NULL/CHECKs; total = sum of charges |
| Forced close > close | `rfqs` | DB `CHECK (forced_bid_close_at > initial_bid_close_at)` |
| Extension never crosses forced close | `rfqs.current_bid_close_at` + `auction_extensions` | Service computes `min(currentClose + Y, forcedClose)` under row lock; DB `CHECK current_bid_close_at <= forced_bid_close_at` |
| Extension triggers & reasons | `auction_extensions` (`bid_id`, `old_close_at`, `new_close_at`, `trigger_types`, `reason`, `created_at`) | Append-only; one row per actual extension; unique per triggering bid |
| Lowest bid / L1, L2, L3… | **Derived** from `bids` (latest/lowest bid per `carrier_name`) | Query-time ranking (`ROW_NUMBER()`); avoids stale stored rank |
| Auction status Active/Closed/Force Closed | **Derived** from `now` vs `current_bid_close_at` / `forced_bid_close_at` | No status column to drift; compute on read/API |
| Activity log (bids + extensions + reason) | Merge of `bids` + `auction_extensions` ordered by time | Or write a separate unified `activity_logs` table if preferred |

**Why this schema is clean:** mutable state is minimal (`rfqs.current_bid_close_at`), history is append-only (`bids`, `auction_extensions`), and everything that can be derived (ranking, lowest bid, status, activity feed) is computed from source-of-truth rows.

### 0.4 ERD

```mermaid
erDiagram
    RFQS ||--o{ BIDS : "receives (1:N)"
    RFQS ||--o{ AUCTION_EXTENSIONS : "logs (1:N)"
    BIDS ||--o| AUCTION_EXTENSIONS : "triggers (0..1)"
```

### 0.5 Reference PostgreSQL DDL (complete first deliverable)

```sql
-- Use UUID PKs (or BIGINT identity if preferred). For SQLite/MySQL keep same
-- columns/constraints and adapt UUID/timestamptz types. All timestamps stored in UTC.

CREATE TABLE rfqs (
  id UUID PRIMARY KEY,
  name TEXT NOT NULL CHECK (length(trim(name)) > 0),
  reference_id TEXT NOT NULL UNIQUE,
  bid_start_at TIMESTAMPTZ NOT NULL,
  initial_bid_close_at TIMESTAMPTZ NOT NULL,   -- original close (never mutated)
  current_bid_close_at TIMESTAMPTZ NOT NULL,   -- mutable; extended by Y (clamped to forced close) in bid transaction
  forced_bid_close_at TIMESTAMPTZ NOT NULL,    -- hard cap (never crossed)
  pickup_service_date DATE NOT NULL,
  trigger_window_minutes INT NOT NULL CHECK (trigger_window_minutes > 0),
  extension_minutes INT NOT NULL CHECK (extension_minutes > 0),
  trigger_on_bid BOOLEAN NOT NULL DEFAULT TRUE,
  trigger_on_any_rank_change BOOLEAN NOT NULL DEFAULT TRUE,
  trigger_on_l1_change BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CHECK (initial_bid_close_at > bid_start_at),
  CHECK (forced_bid_close_at > initial_bid_close_at),
  CHECK (current_bid_close_at >= initial_bid_close_at),
  CHECK (current_bid_close_at <= forced_bid_close_at)
);
CREATE INDEX rfqs_current_close_idx ON rfqs (current_bid_close_at);
CREATE INDEX rfqs_created_idx ON rfqs (created_at DESC);

CREATE TABLE bids (
  id UUID PRIMARY KEY,
  rfq_id UUID NOT NULL REFERENCES rfqs(id) ON DELETE CASCADE,
  carrier_name TEXT NOT NULL CHECK (length(trim(carrier_name)) > 0),
  freight_charge NUMERIC(14,2) NOT NULL CHECK (freight_charge >= 0),
  origin_charge NUMERIC(14,2) NOT NULL CHECK (origin_charge >= 0),
  destination_charge NUMERIC(14,2) NOT NULL CHECK (destination_charge >= 0),
  total_price NUMERIC(14,2) NOT NULL CHECK (total_price >= 0),
  transit_time_days INT NOT NULL CHECK (transit_time_days > 0),
  validity_date DATE NOT NULL,
  submitted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CHECK (total_price = freight_charge + origin_charge + destination_charge)
);
-- per-supplier latest bid / revision check:
CREATE INDEX bids_rfq_supplier_latest_idx
  ON bids (rfq_id, carrier_name, submitted_at DESC, id DESC);
-- leaderboard / ranking order (tie-break earlier bid, then id):
CREATE INDEX bids_rfq_total_idx
  ON bids (rfq_id, total_price ASC, submitted_at ASC, id ASC);
-- timeline / activity order:
CREATE INDEX bids_rfq_submitted_idx ON bids (rfq_id, submitted_at, id);

CREATE TABLE auction_extensions (
  id UUID PRIMARY KEY,
  rfq_id UUID NOT NULL REFERENCES rfqs(id) ON DELETE CASCADE,
  bid_id UUID NOT NULL UNIQUE REFERENCES bids(id),  -- at most one extension per bid event
  old_close_at TIMESTAMPTZ NOT NULL,
  new_close_at TIMESTAMPTZ NOT NULL,
  trigger_types TEXT NOT NULL,   -- e.g. 'BID_RECEIVED,ANY_RANK_CHANGE,L1_CHANGE'
  reason TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CHECK (new_close_at > old_close_at)
);
CREATE INDEX auction_extensions_rfq_idx
  ON auction_extensions (rfq_id, created_at, id);
```

**Optional unified activity feed** (if you prefer one table instead of merging `bids` + `auction_extensions`): add `activity_logs(id, rfq_id, type CHECK IN ('BID_SUBMITTED','AUCTION_EXTENDED'), bid_id, old_close_at, new_close_at, reason, metadata JSONB, created_at)` — but keep `bids`/`auction_extensions` as source of truth.

### 0.6 30-second schema defence (say this when asked why the schema looks like this)

> "Three tables: `rfqs` stores the RFQ fields, auction config, immutable initial/forced close times, and the single mutable value `current_bid_close_at`. `bids` is append-only quote history with charges/transit/validity and a CHECK that total equals the sum of charges. `auction_extensions` is append-only extension history with old/new close, trigger types, reason, and a unique `bid_id` enforcing at most one +Y per bid. Rank/L1/status are **derived** at read time so they can't drift out of sync. All hard validation rules are DB CHECKs; extension clamping, active-window check, ranking comparison and the update happen in one transaction holding a `FOR UPDATE` lock on the RFQ row."

### 0.7 Schema validation checklist (run before UI/backend work)

- [ ] DDL runs cleanly on fresh DB (add seed RFQ + bids + one extension).
- [ ] Insert RFQ with `forced_bid_close_at <= initial_bid_close_at` → rejected.
- [ ] Insert RFQ with `current_bid_close_at > forced_bid_close_at` → rejected.
- [ ] Insert bid with negative charge / zero transit / wrong total → rejected.
- [ ] Insert duplicate `reference_id` → rejected.
- [ ] Insert second extension for same `bid_id` → rejected by UNIQUE.
- [ ] Leaderboard query returns L1, L2, L3 with correct tie-break.
- [ ] Listing query returns current lowest bid, current close, forced close, computed status.
- [ ] Activity query returns bids + extensions chronologically with old→new close and reason.
- [ ] Two concurrent bids: row lock serializes; each bid evaluated against latest `current_bid_close_at`.

### 0.8 Scaling note (if asked "is this schema ready for large scale?")

- Core design is OLTP-clean: normalized entities, append-only history, derived ranking/status, FK + CHECK integrity, composite indexes matching queries.
- For very high volume: partition `bids` / `auction_extensions` by time or `rfq_id` hash; archive old RFQs/bids; read replicas for listing/reporting; keep writes on primary. Row lock is per RFQ, so different auctions proceed in parallel; only bids within the same RFQ serialize (which is exactly what correctness needs).
- Don't add Redis/Neo4j/sharding in the 24h MVP — mention them as next-step scaling tools only if the design/requirements ask.

---

## 1. What you are building (plain English)

A normal **RFQ**: a buyer creates a request (e.g. shipment from Mumbai to Dubai), and multiple suppliers submit quotes (price, transit time, validity). The buyer compares quotes and picks one.

A **British Auction** here adds live, open, reverse-auction style competition:

- Suppliers submit **lower and lower** prices to beat each other.
- The lowest-price supplier is ranked **L1**, next **L2**, **L3**, etc.
- Every bid and ranking is **visible to everyone**.
- If a bid / ranking change happens **very close to closing time**, the auction **gets extra time** so nobody wins by sniping at the last second.
- There is a **hard deadline — Forced Bid Close Time**. No extension can cross it. After it, bidding stops permanently.

**One-line product idea:** an RFQ platform where suppliers compete transparently, late activity auto-extends the deadline, and a forced close caps everything.

---

## 2. Go through the requirements one by one

### 2.1 Problem statement
Design a simplified RFQ system supporting:
1. **Automatic bid-time extensions**
2. **Forced close rules**
3. **Configurable auction behavior** (per RFQ)
4. **Clear visibility of auction progress** (listing + details pages)

### 2.2 Product goals / success metrics (what the judges want to see conceptually)
- Transparent & fair supplier competition → open leaderboard, visible bid/extension history.
- Prevent last-minute sniping → rolling trigger window + extension.
- Encourage more bids → extra time when activity is high; ranking visibility pushes suppliers to bid.
- Better final pricing → descending bids and competition drive L1 price down.
- Success metrics from prompt: **# of bids per RFQ** and **final price improvement vs non-extended auctions** — in a hackathon, show these as optional stats/demo numbers, not core logic.

### 2.3 Core functional requirements

**RFQ creation form fields**
- RFQ Name / Reference ID
- Bid Start Date & Time
- Bid Close Date & Time (initial close; changes when extended)
- Forced Bid Close Date & Time (**must be later than Bid Close Time**)
- Pickup / Service Date
- British Auction config: Trigger Window **X** minutes, Extension **Y** minutes, and trigger checkboxes (see §2.4).

**Quote submission form fields**
- Carrier Name
- Freight Charges
- Origin Charges
- Destination Charges
- Transit Time
- Quote Validity
- *(Total price = freight + origin + destination charges — used for ranking.)*

### 2.4 British Auction configuration options (per RFQ)

| Config | Meaning | Example |
|---|---|---|
| **Trigger Window (X minutes)** | Start monitoring bidding activity in the last X minutes before the **current** Bid Close Time | X = 10, close = 6:00 PM → monitor 5:50–6:00 |
| **Extension Duration (Y minutes)** | If triggered, add Y minutes to current Bid Close Time | Y = 5 → 6:00 becomes 6:05 |
| **Trigger a — Bid Received** | Any new valid bid submitted inside the trigger window extends the auction | bid at 5:55 → extend |
| **Trigger b — Any Rank Change** | Any change in supplier ranking inside the window extends the auction | B underbids A → ranks change → extend |
| **Trigger c — L1 Rank Change** | Only extends when the **lowest bidder (L1)** changes inside the window | C becomes new L1 → extend |

- Each RFQ can enable a **subset** of triggers via checkboxes/flags.
- If **multiple triggers** match the same bid, add **Y only once** for that bid (not 2Y/3Y).
- **After extension, the trigger window moves with the new close time** — e.g. close becomes 6:05, X=10 → next monitored window is 5:55–6:05. Any qualifying activity in that new window can extend again (rolling), always capped at forced close.

### 2.5 Validation rules (must enforce)
1. `Forced Bid Close Time > Bid Close Time` (strictly later).
2. `Bid Close Time > Bid Start Time` (obvious but include).
3. Extensions must **never exceed Forced Bid Close Time** → `newClose = min(currentClose + Y, forcedClose)`.
4. Bids only accepted when auction is active (`start <= now < currentClose` and `now < forcedClose`).
5. Reject invalid quote fields (empty carrier, negative charges, zero/negative transit time, invalid/expired validity if required).
6. X and Y must be positive integers (minutes).
7. Pickup/Service date must be a valid date (recommended: on/after bid close or at least not before start — document choice).

### 2.6 Pages required

**Auction Listing Page**
For all British Auctions show:
- RFQ Name / ID
- Current Lowest Bid (L1 price + supplier)
- Current Bid Close Time (updated live after extension)
- Forced Close Time
- Auction Status: **Active / Closed / Force Closed**

**Auction Details Page** (for selected RFQ)
- All supplier bids (and ranking **L1, L2, L3…** sorted by price)
- Quote details: carrier, freight/origin/destination charges, total, transit time, validity
- Auction configuration: X, Y, enabled triggers
- **Activity log:** bid submissions + time extensions + reason for each extension
- Quote submission form (disabled/hidden when not active)

**Also needed:** RFQ creation page/form (from core functional requirements), even though not listed as a separate page.

---

## 3. Auction time rules — exact algorithm

### 3.1 Auction status states

| Status | When |
|---|---|
| **Active** | `now >= bid_start_at` and `now < current_bid_close_at` (and before forced close) |
| **Closed** | `now >= current_bid_close_at` and auction did **not** end at the forced-close cap (normal close; current close earlier than forced close) |
| **Force Closed** | `now >= current_bid_close_at` where current close was clamped to `forced_bid_close_at` (i.e. `current_bid_close_at == forced_bid_close_at`) |
| *(Optional)* Scheduled/Upcoming | `now < bid_start_at` — not in the spec's 3 statuses; either disallow future start for simplicity or show "Scheduled" additionally and reject bids until start |

> Simpler implementation: compute status **dynamically on read** from `now`, `current_bid_close_at`, and `forced_bid_close_at`. No cron job needed to flip status; bid validation uses the same `now`.

### 3.2 Extension algorithm (evaluate on every new bid, inside a DB transaction)

```
BEGIN
  lock RFQ row (SELECT ... FOR UPDATE)         -- serialize concurrent bids
  now = server current UTC time

  if now < rfq.bid_start_at: reject "Auction not started"
  if now >= rfq.current_bid_close_at or now >= rfq.forced_bid_close_at:
       reject "Auction closed"

  validate quote fields
  total = freight + origin + destination

  old_ranking = rank(current best bid per supplier)   -- ordered supplier list + totals
  insert new bid
  new_ranking = rank(include new bid)
                                     -- order by total ASC, tie-break earlier bid time, then id

  in_window = now >= rfq.current_bid_close_at - X minutes
              (and now <= rfq.current_bid_close_at)

  reasons = []
  if in_window:
      if trigger_on_bid:
          reasons.add("Bid received within last X minutes")
      if trigger_on_any_rank_change and old_ranking != new_ranking:
          reasons.add("Supplier ranking changed")
      if trigger_on_l1_change and old_L1_supplier != new_L1_supplier:
          reasons.add("Lowest bidder (L1) changed")

  if reasons is not empty:                       -- one extension per bid event
      old_close = rfq.current_bid_close_at
      new_close = min(old_close + Y minutes, rfq.forced_bid_close_at)
      if new_close > old_close:
          update rfq.current_bid_close_at = new_close
          insert extension log(old_close, new_close, reasons, bid_id, now)
      else:
          -- already at forced close: no time added; optionally log "triggered but capped"

  insert bid activity log
COMMIT
```

### 3.3 Important rules / edge behavior
- **One extension per bid event:** if bid received + rank change + L1 change all fire together → still only `+Y`.
- **Rolling window:** window is always relative to the **current** close time. After extending 6:00 → 6:05 with X=10, new window is 5:55–6:05.
- **Never re-evaluate the same old bid** against the new window — otherwise one bid could trigger endless extensions immediately. Each bid is evaluated once when submitted.
- **Forced cap:** `new_close = min(current_close + Y, forced_close)`. If 6:10 + 5 would be 6:15 and forced is 6:13 → close becomes 6:13 (adds only 3 min). Show actual added time in log/reason.
- **At cap:** if already at forced close and a bid arrives before it, extension attempt adds 0; optionally log "capped at forced close". Bids stop at forced close.
- **Server time is authoritative** (UTC in DB, display in user timezone). Never trust client clock.
- **Atomicity/concurrency:** row lock on RFQ while submitting bid prevents two simultaneous bids near close from corrupting rankings/close time/extensions.

### 3.4 Worked timeline example (memorize this flow)

Config: **Bid start 5:00 PM, initial close 6:00 PM, forced close 6:15 PM, X=10, Y=5, all 3 triggers ON.**

| # | Time | Bid | Before ranking | After ranking | Trigger(s) | Close change |
|---|---|---|---|---|---|---|
| 1 | 5:40 | A = 1000 | — | A L1 | Outside window (5:50–6:00) → none | 6:00 stays |
| 2 | 5:55 | B = 950 | A L1 | B L1, A L2 | Bid + rank changed + L1 changed | 6:00 → 6:05 |
| 3 | 6:03 | C = 900 | B L1, A L2 | C L1, B L2, A L3 | Inside new window 5:55–6:05: all 3 | 6:05 → 6:10 |
| 4 | 6:08 | A = 880 | C L1, B L2, A L3 | A L1, C L2, B L3 | Inside 6:00–6:10: all 3 | 6:10 → 6:15 |
| 5 | 6:13 | B = 870 | A L1, C L2, B L3 | B L1, A L2, C L3 | Inside 6:05–6:15; attempt 6:20 → **clamp 6:15** | 6:15 stays (capped) |
| — | ≥6:15 | any bid | — | — | Auction **Force Closed** → reject | — |

Activity log should show entries for bids 1–5 and extension entries for bids 2 (+5), 3 (+5), 4 (+5), and optionally bid 5 "trigger detected, capped at forced close".

### 3.5 Trigger-type comparison examples

Current ranking: **A 100 (L1), B 110 (L2), C 120 (L3)**.

| New bid | New ranking | Rank changed? | L1 changed? | Extension if only… |
|---|---|---|---|---|
| C bids 115 | A 100 L1, B 110 L2, C 115 L3 | No (same order) | No | Bid-received only |
| C bids 105 | A 100 L1, C 105 L2, B 110 L3 | Yes (B/C swap) | No | Any-rank trigger |
| B bids 95 | B 95 L1, A 100 L2, C 120 L3 | Yes | Yes (A→B) | Any-rank + L1 |
| A bids 90 | A 90 L1, B 110 L2, C 120 L3 | No (same supplier L1) | No (still A) | Bid-received only |
| D (new) bids 130 | A, B, C, D at L4 | Ranking list changed (new entrant) | No | Any-rank if new entrant counted (see assumptions) |

**Tie handling:** equal total price → **earlier bid keeps better rank** (then `id` as final tiebreak). Example: A bids 100 at 5:20, B bids 100 at 5:55 → A stays L1, B is L2.

**Only-L1 example:** X=10, Y=5, close 6:00, forced 6:15, **only trigger c enabled**. A=100 L1, B=110 L2, C=120 L3.
- 5:55 B bids 105 → order A, B, C (unchanged), L1 unchanged → **no extension**, close stays 6:00.
- 5:57 C bids 95 → order C L1, A L2, B L3; L1 changed A→C → **extend to 6:05**.

---

## 4. Rank / bid handling rules (assumptions to document)

The prompt leaves a few details open; choose simple rules, implement consistently, and state them in your README:

1. **Multiple bids per supplier:** British auction = suppliers can keep lowering price. Recommended:
   - Keep every bid row (append-only history for activity log), and
   - Define supplier's **current bid = latest (lowest) bid**.
   - Reject a new bid from the same supplier if `new_total >= their_previous_total` (strictly lower required) — matches "continuously lower prices". First bid has no restriction.
   - Alternative if you don't reject: rank by each supplier's **lowest** bid; document either.
2. **Ranking basis:** ascending `total_price`; tie-break earlier bid `submitted_at`, then `id`.
3. **"Any rank change":** compare ordered supplier list before vs after. Decide whether a **new supplier entering** counts as a change. Recommended simple rule: any difference in the ordered list (including new entrant) = change; state this clearly.
4. **"L1 rank change":** compare previous `L1 supplier` vs new `L1 supplier`. Same supplier lowering own price is NOT an L1 change.
5. **First bid:** old ranking empty → new ranking has one supplier. Recommended: counts as ranking creation, so rank/L1 triggers can fire if enabled (still only one +Y max). Document this; bid-received trigger handles it too if enabled.
6. **Bid validity:** must be a valid date; recommended reject already-past validity date. Don't overcomplicate.
7. **Currency:** single currency assumed; display clearly.
8. **Time boundaries:** define clearly, e.g. bids accepted while `now < current_bid_close_at`; trigger window inclusive `now >= current_bid_close_at - X` and `now < current_bid_close_at`. Ensure window check and bid acceptance use the same consistent boundary.
9. **Bid start:** if `now < bid_start_at`, reject bids; listing may show Scheduled or simply not accept bids until start.

---

## 5. Schema implementation notes — ranking, lowest bid & activity feed

> Full schema, ERD, constraints and DDL are in **§0** (schema-first deliverable). This section is only the query/implementation detail for the pages.

### 5.1 Current supplier bid / leaderboard query (PostgreSQL)

Rules from §4: keep all bids as history; each supplier's **current** bid = latest bid (must be lower than their previous bid by service rule). Rank suppliers by total ascending, tie-break earlier bid time, then id:

```sql
WITH current_bids AS (
  SELECT DISTINCT ON (carrier_name)
    id, carrier_name, total_price, freight_charge, origin_charge,
    destination_charge, transit_time_days, validity_date, submitted_at
  FROM bids
  WHERE rfq_id = $1
  ORDER BY carrier_name, submitted_at DESC, id DESC
)
SELECT
  ROW_NUMBER() OVER (ORDER BY total_price ASC, submitted_at ASC, id ASC) AS rank,
  id, carrier_name, total_price, freight_charge, origin_charge,
  destination_charge, transit_time_days, validity_date, submitted_at
FROM current_bids
ORDER BY rank;
```

- `rank = 1` is **L1** (lowest). Tie on `total_price` → earlier `submitted_at` ranks higher, then `id`.
- If you allow a supplier to submit any price without a lowering rule, replace the `DISTINCT ON` pick with each supplier's **lowest** bid (and its earliest timestamp) — document the choice.
- `bids_rfq_total_idx` serves the final ordering; `bids_rfq_supplier_latest_idx` serves the per-supplier latest lookup.

### 5.2 Listing page query (lowest bid + close times)

```sql
SELECT
  r.id, r.name, r.reference_id,
  r.current_bid_close_at, r.forced_bid_close_at,
  l1.carrier_name AS lowest_supplier,
  l1.total_price  AS lowest_bid,
  CASE
    WHEN now() >= r.current_bid_close_at
         AND r.current_bid_close_at >= r.forced_bid_close_at THEN 'FORCE_CLOSED'
    WHEN now() >= r.current_bid_close_at THEN 'CLOSED'
    WHEN now() < r.bid_start_at THEN 'UPCOMING'
    ELSE 'ACTIVE'
  END AS status
FROM rfqs r
LEFT JOIN LATERAL (
  SELECT b.carrier_name, b.total_price
  FROM bids b
  WHERE b.rfq_id = r.id
  ORDER BY b.total_price ASC, b.submitted_at ASC, b.id ASC
  LIMIT 1
) l1 ON TRUE
ORDER BY r.created_at DESC;
```
*(If applying the per-supplier latest rule strictly, L1 = first row of the §5.1 ranked CTE; for hackathon data either is equivalent when bids strictly lower. For large data, precompute a current-bids view/summary table.)*

### 5.3 Activity log feed (bids + extensions, chronological)

```sql
SELECT 'BID_SUBMITTED' AS type, b.submitted_at AS created_at,
       b.id AS bid_id, b.carrier_name,
       b.total_price, NULL::timestamptz AS old_close_at,
       NULL::timestamptz AS new_close_at, NULL::text AS reason
FROM bids b
WHERE b.rfq_id = $1

UNION ALL

SELECT 'AUCTION_EXTENDED', e.created_at, e.bid_id,
       NULL, NULL, e.old_close_at, e.new_close_at,
       e.reason || ' [' || e.trigger_types || ']'
FROM auction_extensions e
WHERE e.rfq_id = $1

ORDER BY created_at, bid_id NULLS LAST;
```

- Extension rows always have `new_close_at > old_close_at`; reason/trigger_types explain which trigger fired.
- If an extension attempt is capped at forced close (no time added), don't insert into `auction_extensions` (check constraint requires actual increase). If you want it visible, log it in an optional `activity_logs` table with type `EXTENSION_CAPPED` — but keep `auction_extensions` as actual extensions only.

### 5.4 Ranking storage trade-off (defendable point)
- **Derived ranking (recommended):** query-time `ROW_NUMBER()`, no rank columns to keep in sync, impossible for rank and bids to disagree; cost is a sort per read (small per RFQ; index helps).
- **Stored rank:** fast reads on huge data but requires updating every affected supplier's rank on each bid; race-prone; needs transaction/locking and rebuild job. For this hackathon, derive; at large scale, cache/read-model it (materialized view/Redis) if measured. 


---

## 6. Minimal REST API (suggested)

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/rfqs` | Create RFQ with British Auction config + validations |
| `GET` | `/api/rfqs` | Listing: name/id, current lowest bid, current close, forced close, computed status |
| `GET` | `/api/rfqs/{id}` | Details: RFQ config, ranking/leaderboard, all bids, activity feed, status |
| `POST` | `/api/rfqs/{id}/bids` | Submit quote; transaction + validation + extension engine; returns extension result |
| *(optional)* | `GET` | `/api/rfqs/{id}/activity` | If not bundled in details |

**Response tip for UI:** `POST /bids` returns `{ bid, rankings, current_bid_close_at, extended: true/false, extension: { old_close, new_close, triggers, reason } }` so details page can show a toast like "Auction extended to 6:05 PM — bid received in last 10 min".

---

## 7. UI details (what each screen shows)

### Listing page
- Table/cards: **RFQ Name/ID | L1 (supplier + total) | Current Bid Close | Forced Close | Status badge**.
- Show "Extended" tag if `current_bid_close_at != initial_bid_close_at`.
- Active/Closed/Force Closed badge colors; auto-refresh every 2–5s (polling is enough) or SSE/WebSocket optional.
- Button: "Create RFQ".

### Details page
- Header: RFQ name/ref, pickup/service date, bid start, current close (countdown), forced close, status.
- Config summary: X, Y, enabled triggers.
- **Leaderboard / bids sorted by price:** rank badge L1/L2/L3, carrier, total, freight/origin/destination charges, transit time, validity, submitted time. Highlight L1.
- **Bid history:** all submissions in time order (append-only).
- **Activity log:** chronological entries:
  - Bid submitted — supplier, total, time
  - Time extended — old close → new close, minutes added, reason/trigger (e.g. "Bid received in last 10 minutes", "Supplier ranking changed (B → L1)", "L1 changed A → B")
- **Quote submission form** (only when active): Carrier Name, Freight, Origin, Destination, Transit Time, Validity → submit; show total live; show API validation errors clearly.
- Polling/live refresh keeps close time/countdown and leaderboard current.

### Create RFQ page
- RFQ Name, Reference ID (auto-generate if blank), Bid Start, Bid Close, Forced Bid Close, Pickup/Service Date, Trigger Window X, Extension Y, trigger checkboxes.
- Client-side checks: forced > bid close, close > start, X>0, Y>0; server re-validates everything.

---

## 8. Edge cases & test checklist (run these before demo)

| # | Test | Expected |
|---|---|---|
| 1 | Create RFQ with forced close <= bid close | Rejected with clear error |
| 2 | Bid before bid start | Rejected |
| 3 | Bid at 5:40 with close 6:00, X=10 | Accepted, no extension |
| 4 | Bid at 5:55 with close 6:00, X=10, bid trigger ON | Extended to 6:05, log old/new/reason |
| 5 | Same bid triggers bid + rank + L1 | Only **one** +Y added |
| 6 | Close 6:10, forced 6:13, Y=5, triggered | New close = 6:13 (clamped), log actual added 3 min |
| 7 | Current close == forced close, bid triggers | No time added; optional capped log; status Force Closed at time |
| 8 | Only L1 trigger enabled, non-L1 bid in window | No extension |
| 9 | Only L1 trigger enabled, new L1 in window | Extension |
| 10 | Bid after current close (before forced) | Rejected; status Closed |
| 11 | Bid after forced close | Rejected; status Force Closed |
| 12 | Ranking order / tie handling | Sorted by total; earlier bid wins tie |
| 13 | Same supplier submits higher bid | Rejected (if lowering rule implemented) |
| 14 | Activity log | Shows bids + each extension with old→new close and reason |
| 15 | Listing page | Shows updated lowest bid, current close, status |
| 16 | Two simultaneous bids near close | Row lock serializes; both processed correctly; extension evaluated per bid |
| 17 | Timezone | Server UTC; display consistent; no client-time reliance |
| 18 | Future bid start | No bids accepted before start |

---

## 9. 24-hour hackathon plan (team 2–4)

**Suggested stack:** Next.js/React frontend + FastAPI (or Node/Express) backend + PostgreSQL (or SQLite for speed) — preferred FastAPI/React since that's the JD stack. Keep it simple: REST + polling.

| Phase | Time | Work |
|---|---|---|
| **Schema deliverable** | 0–2h | **Schema first:** ERD + DDL + data dictionary + constraints/index plan + assumptions; validate DDL and seed an RFQ; review/freeze schema before APIs/UI; then scaffold API contract/repo |
| Core CRUD + UI shell | 2–8h | Create RFQ (validations), listing page, details page shell, quote form, bid insert/display |
| Auction engine | 8–14h | Transactional `submit_bid`: lock RFQ, rank before/after, trigger checks, clamp extension, extension logs; backend unit tests |
| UI polish + activity | 14–19h | Config checkboxes/X/Y on create, leaderboard L1/L2/L3, activity log, quote details, countdown/live polling, status badges |
| Testing & hardening | 19–22h | Run §8 checklist, test concurrency, seed demo data, fix bugs, error messages |
| Demo prep | 22–24h | README with assumptions, deploy if possible, 3–5 min demo script, backup local run |

**Team split (if 3–4):** backend/auction engine + DB (1–2), frontend pages/polling (1), QA/test data/readme/demo + validation edge cases (1, can also help frontend). With 2: one backend+DB, one frontend, swap testing/demo together.

**Polish priorities:** correct extension engine + forced cap + activity log > leaderboard > live refresh > fancy styling > optional auth. Skip auth/payments/advanced analytics unless core is done.

---

## 10. Demo script (3–5 minutes)

1. Create an RFQ live with **X=2 min, Y=1 min, bid close in ~3 min, forced close ~+5 min**, all triggers on.
2. Show validation error when forced close <= bid close.
3. Submit a bid **outside** window (earlier) → no extension, leaderboard shows L1.
4. Wait until trigger window, submit another supplier's lower bid → show close time extends +1 min, activity log reason, rank shift L1/L2.
5. Submit a bid that changes only a lower rank vs one that changes L1; explain trigger config difference (mention if only L1 trigger were enabled).
6. Submit bids until extension reaches forced close → show capped/no extra time.
7. Show listing page status transitions and frozen bids after close.
8. Show activity log and explain concurrency lock + rollback safety.

---

## 11. One-paragraph summary to keep in your head

> "We built an RFQ platform with British Auction bidding: buyers create RFQs with a bid start, current close, hard forced close, trigger window X, extension Y, and three configurable triggers (any bid, any rank change, L1 change). On each bid, inside one DB transaction with an RFQ row lock, we validate the auction is active and the quote fields, rank suppliers by total price, detect old-vs-new ranking changes, and if we're in the last X minutes before current close and a trigger matches, extend current close by Y capped at forced close, logging each extension with its reason. Bids are rejected after close/forced close; status is derived as Active/Closed/Force Closed. The UI shows listing and details pages with leaderboard, quote details, config, activity log, and live-refreshing timers."
