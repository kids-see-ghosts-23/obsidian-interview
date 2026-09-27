# ALL PROJECTS — Master Interview Cheat Sheet
> Covers all 4 resume projects: **SMTG • Microclimate Zoning AI • Terrain Change Detection • ClubVerse**
> Part 1 = the 10-minute revision cheat sheet (SMTG SHORT style). Part 2 = the one-page memorization card to screenshot.
> Deep dives live in the individual files: `SMTG.md`/`SMTG SHORT.md`, `MICROCLIMATE.md`, `TERRAIN.md`, `CLUBVERSE.md`.

---

# PART 1 — THE 10-MINUTE CHEAT SHEET

## THE PITCHES (one per project — say it, then STOP talking)

**SMTG — AI Meeting Assistant**
> "An AI meeting assistant. You create your own AI agent, train it on your documents using RAG, then join a **real video call** where it speaks and listens via OpenAI's Realtime API. After the call, an Inngest background pipeline transcribes, speaker-maps, and summarizes automatically — email it or export to Notion. The UI never blocks."

**Microclimate Zoning AI — Wind Prediction Surrogate**
> "Wind simulations (CFD) take ~1 hour per neighborhood — impossible city-wide. We clustered NYC into 11 urban archetypes, ran 180 verified OpenFOAM simulations for training data, and trained a **hybrid GAT + physics-informed neural network** that predicts the same wind fields in ~20 seconds — **180× faster**. The λ sweep proved the physics term is what makes it generalize."

**Terrain Change Detection — Unsupervised Satellite Analysis**
> "Detects what changed on the ground between two satellite images **with zero labels**. A 4-channel ResNet50 (RGB + NIR) is trained with SimCLR contrastive learning, then independent KMeans per time period classifies 8 terrain types — clustered independently to eliminate data leakage. A Streamlit dashboard shows change maps and transition matrices."

**ClubVerse — College Club App**
> "A Flutter + Firebase club management app for my college with 3 user roles. I worked on role-based access control — auth flows, role stored in Firestore, role-driven screens — plus the club discovery and collaboration hub. I can also tell you exactly what I'd harden for production."

---

## THE FLOWS (if they say "how does it work end to end?")

**SMTG (6 steps, slowly):**
1. User creates an AI agent + gives it documents (PDFs, YouTube, web)
2. PDF → chunked (1000 chars / 200 overlap) → embedded (1536-dim) → **pgvector** in Postgres = **RAG**
3. User schedules a meeting with the agent
4. Call starts → **webhook** → OpenAI Realtime agent joins the call, answers from the trained docs
5. Call auto-records + transcribes; call ends → webhook → **Inngest** event
6. Inngest steps: fetch transcript → parse → map speakers → GPT-4o summary → status "completed" → chat/email/Notion

**Microclimate (3 stages):**
1. **Data:** 6 NYC datasets fused → every building enriched with climate + morphology features
2. **Simulate:** 11 archetypes → STL geometry → OpenFOAM (blockMesh → snappyHexMesh → checkMesh → simpleFoam) → **180 verified CFD sims**
3. **Learn:** tabular failed (LOAO R² −8) → GNNs better (0.834 after CRS fix) → **hybrid GAT-PINN** with Navier-Stokes residual loss wins; λ=0 fails, λ=0.1 generalizes

**Terrain (4 steps):**
1. GeoTIFF (RGB+NIR) → **64×64 patches** via Rasterio, filter NaN/black
2. Each patch → modified ResNet50 → **2048-dim feature**
3. **Independent KMeans(k=8)** on Before, separate KMeans on After
4. Same (row,col) + different cluster = **change** → heatmap + transition matrix

**ClubVerse (5 steps):**
1. Signup: email + password + role → Firebase Auth → `users/{uid}={email, role}` in Firestore
2. Login: auth validates → navigation stack cleared → role-driven screens render
3. Member: browse clubs, RSVP, view announcements
4. Club Head: + create announcements, manage events, approve applications, send collab requests
5. Firebase underneath: Auth + Firestore + Cloud Messaging

---

## BUZZWORD DEFINITIONS (the words they verify — one sentence each)

| Term | Your one-sentence answer | Project |
|---|---|---|
| **RAG** | "Retrieve relevant chunks of the user's own documents and hand them to the model as reference — open-book exam instead of closed-book." | SMTG |
| **Embedding** | "Text as a list of numbers where similar meanings sit close together — so similarity becomes math." | SMTG |
| **pgvector** | "A Postgres extension that stores vectors — my vectors and relational data live in one transactional database." | SMTG |
| **Cosine similarity** | "Similarity as the angle between vectors — 1 = same meaning; I rank chunks and take top-5." | SMTG |
| **Webhook** | "A reverse API call — Stream *calls my server* when something happens, instead of me polling." | SMTG |
| **tRPC** | "Type-safe frontend→backend calls with zero codegen — change the backend, TypeScript errors appear in the UI instantly." | SMTG |
| **Inngest** | "Durable background jobs — each step is memoized and retried independently with backoff; the UI never blocks." | SMTG |
| **VAD** | "Voice activity detection — detects when the user stopped talking so the voice agent knows when to respond." | SMTG |
| **CFD** | "Simulating fluid flow numerically — chop space into millions of cells and solve the fluid equations in each." | Micro |
| **OpenFOAM / simpleFoam** | "Open-source CFD toolbox; simpleFoam is its steady-state RANS solver for incompressible turbulent flow." | Micro |
| **RANS** | "Reynolds-averaged Navier-Stokes — averages turbulence into statistics instead of simulating every swirl." | Micro |
| **PINN** | "A neural network whose loss includes physics-equation residuals — it can't predict solutions that violate mass conservation." | Micro |
| **GAT** | "Graph Attention Network — learns *weights* for which neighbors matter; ours learned to listen to upstream buildings." | Micro |
| **LOAO** | "Leave-One-Archetype-Out — hold out a whole archetype to test generalization to unseen urban geometry." | Micro |
| **R²** | "1 = perfect, 0 = no better than predicting the mean, negative = worse — our tabular model scored −8 on unseen archetypes." | Micro |
| **Archetype** | "A representative urban pattern — dense mid-rise, sparse high-rise — that stands in for thousands of similar blocks." | Micro |
| **SimCLR** | "Self-supervised contrastive learning — two augmented views of the same image are pulled together, different images pushed apart; no labels." | Terrain |
| **NT-Xent loss** | "The contrastive loss — a temperature-scaled cross-entropy over 'which two views are the same image?'" | Terrain |
| **NIR** | "Near-infrared — vegetation reflects it, water absorbs it; separates terrain classes RGB can't." | Terrain |
| **KMeans** | "Unsupervised clustering — assign points to nearest centroid, recompute centroids, repeat until stable." | Terrain |
| **Data leakage** | "Outside information contaminating the dataset — here, clustering both periods jointly would let period A define period B's categories." | Terrain |
| **Silhouette score** | "Cluster-quality metric from −1 to +1 — are points close to their own cluster and far from others?" | Terrain |
| **Flutter** | "Google's UI toolkit — one Dart codebase, natively compiled to iOS and Android, draws every pixel itself." | ClubVerse |
| **Firestore** | "Firebase's NoSQL document database — collections of documents with real-time listeners built in." | ClubVerse |
| **RBAC** | "Role-based access control — permissions attach to roles (Member/Club Head/Faculty), not individuals." | ClubVerse |
| **Security Rules** | "Firebase's server-side enforcement layer — the production fix for UI-level role checks." | ClubVerse |
| **StatefulWidget / setState** | "A widget with mutable state; setState marks it dirty and Flutter re-runs build to redraw." | ClubVerse |

---

## "WHY X AND NOT Y?" (the killers per project)

**SMTG**
- **Why Inngest, not cron/queue?** → "Event-driven — runs when 'transcription ready' arrives; each step retried independently with memoized results. A cron polls blindly; a queue makes me write idempotency myself."
- **Why pgvector, not Pinecone?** → "Vectors live next to my relational data — transactional consistency, one less service, SQL joins between metadata and vectors. Dedicated vector DBs earn their keep at millions of vectors."
- **Why tRPC, not REST?** → "One TypeScript codebase, zero codegen, end-to-end types. For third parties I'd use REST — this app is its own client."
- **Why not just ChatGPT?** → "A generic bot doesn't know your documents or attend your meeting. My agents are per-user specialists *inside the video call*."

**Microclimate**
- **Why PINN, not a regular network?** → "λ=0 (no physics) failed LOAO; λ=0.1 generalized. Physics residuals are an inductive bias — the model can't predict solutions violating mass conservation."
- **Why GNN at all, if it failed?** → "It got us from 'no spatial structure' to 'local interactions modeled' (wake R² 0.585 → 0.834). Its LOAO failure *diagnosed* the problem: 2D graphs can't carry 3D flow — that's what pointed to PINNs."
- **Why 11 archetypes?** → "Coverage vs compute trade-off — enough typologies to represent NYC, few enough to actually run CFD. Unsupervised KMeans on morphology features."
- **Why not simulate everything?** → "One scenario = one hour. Zoning decisions need thousands of scenarios interactively. 180× speedup turns wind into a decision tool."

**Terrain**
- **Why SimCLR, not supervised?** → "No labels — expert pixel-labeling is prohibitively expensive. Augmentation pairs are free supervision."
- **Why independent clustering?** → "Joint clustering = period A's categories define period B's = circular change detection. Independent keeps each period natural; comparison is spatial, not by ID."
- **Why 4 channels?** → "Vegetation reflects NIR, water absorbs it — 3 of my 8 classes are vegetation-related; RGB alone can't separate them."
- **Why KMeans, not a classifier?** → "No labels to train a classifier on. KMeans discovers the groups; humans name them post-hoc."

**ClubVerse**
- **Why Flutter?** → "One codebase for iOS + Android, hot reload, single student team. Pixel-perfect consistency beat native feel for this use case."
- **Why Firebase?** → "Serverless — auth, database, and notifications without managing servers; real-time listeners built in."
- **Why Firestore, not SQL?** → "Document-shaped data (a user = one doc), read-heavy, minimal joins. Deeply relational data with transactions would push me to SQL."
- **Why setState, not Bloc?** → "App complexity didn't justify it. Choosing the simplest tool that works is also an engineering decision — I know exactly when I'd migrate."

---

## THE 5 NUMBERS PER PROJECT (quote and defend)

| Project | Numbers |
|---|---|
| **SMTG** | 1536-dim vectors • 1000/200 chunking • top-5 retrieval • 5-state meeting enum • ~$0.40/hr GPT-4o |
| **Micro** | 11 archetypes • 180 verified sims • 60,000 field points • 180× speedup (3600s→20s) • λ: 0 fails / 0.1 works |
| **Terrain** | 4 bands (RGB+NIR) • 64×64 patches • 2048-dim features • 8 clusters • batch 256 / 20 epochs / temp 0.1 |
| **ClubVerse** | 3 roles • 8 clubs • 2 nav tabs • 6 dependencies • 100% shared iOS+Android code |

---

## THE HARDEST PROBLEM (they always ask — have one per project)

- **SMTG:** "Grounding the voice agent in the user's documents. Fixed by injecting RAG knowledge into the Realtime session instructions at call start, with anti-hallucination rules. Failure mode changed from 'invents' to 'abstains'."
- **Micro:** "Models failing on unseen archetypes. Tabular → no spatial blockage; GNN → 2D can't encode 3D flow; fix = physics residuals in the loss. Each failure was a representation diagnostic."
- **Terrain:** "Data prep trustworthiness — inconsistent georeferencing taught the model artifacts. Rebuilt the ETL with validation before training. Lesson: validate data before modeling."
- **ClubVerse:** "Scope discipline — shipping the Member/Club Head loop end to end while consciously deferring Faculty workflows. And knowing precisely which corners were cut."

---

## HONEST WEAKNESSES (own them before they find them — one per project)

- **SMTG:** "In-app cosine retrieval → I'd move it into Postgres with an HNSW index; prompt-stuffing → per-turn retrieval via tool-calling."
- **Micro:** "Research-stage (no API/UI yet) • wake detection 46.7% • validated on simulation, not real sensors • RANS, not LES."
- **Terrain:** "No ground truth — validation is qualitative • cluster IDs don't correspond across periods • patch-level, not pixel-level • change is geometric, not semantic."
- **ClubVerse:** "UI-only RBAC (production = Security Rules) • hardcoded club data • collaboration inbox is local state, not persisted • no tests."

*(Volunteering one weakness + its fix per project is the single most senior move available to a fresher.)*

---

## FRESHER RULES (apply to all 4 projects)

1. **Don't use a word you can't define.** Every term above has a one-sentence answer — if yours is longer or vaguer, re-read it.
2. **"Leveraged / integrated," never "built / trained."** You leveraged OpenAI, Stream, OpenFOAM, Firebase. You *built* pipelines, schemas, and loss designs. One follow-up question separates the two.
3. **Short answers, then silence.** 2–3 sentences. Let them drive. Rambling is the #1 fresher tell.
4. **If you don't know:** *"I haven't implemented that — my understanding is [basic idea], and it's something I'd want to learn."* Honest + curious beats bluffing, every time.
5. **Caught in a gap? Don't double down.** *"I tuned it empirically and kept what worked"* is true, modest, and sufficient.
6. **Team projects:** claim only what you can whiteboard right now. "I worked on X; I can go deep on anything I owned" is a strong, safe sentence.

---

## CROSS-PROJECT CONNECTIONS (drop these when you want to sound 2 years more experienced)

- **"Inductive bias"** appears twice: Micro's physics residual *is* an inductive bias; Terrain's geometric augmentation *is* one for satellite data. Same concept, two domains — say that sentence.
- **"Event-driven vs polling":** SMTG's webhooks and Inngest events are the same idea applied twice — the system reacts to state changes instead of polling. 
- **"Leakage":** Terrain avoids cross-period leakage by independent clustering; SMTG avoids hallucination by retrieval grounding. Both are "don't let outside information contaminate the answer."
- **"Evaluation design":** Micro's LOAO, SMTG's status-machine contract, Terrain's (missing!) ground truth — the mature lesson across all three: *define how you'll know it works before you build it.*
- **"Simplest tool that works":** ClubVerse's setState, SMTG's hand-rolled RAG, Micro's KMeans for k — you chose pragmatism three times with a named upgrade path each time. That's engineering judgment, not limitation.

---

# PART 2 — THE ONE-PAGE MEMORIZATION CARD (screenshot this)

```
╔══════════════════════════════════════════════════════════════════╗
║  SMTG — AI MEETING ASSISTANT                                      ║
║  agents + video calls + auto-summaries via webhooks + Inngest     ║
║  FLOW:  agent → RAG (pgvector) → call (Realtime+VAD) → record     ║
║         → Inngest: fetch→parse→speakers→summarize → completed     ║
║  KILLERS: Inngest = durable memoized steps | pgvector = 1 store   ║
║           hallucination → RAG grounding + citation rules          ║
║  STATS: 1536-d • 1000/200 chunks • top-5 • 5-state enum • $0.40/hr║
║  WEAK:  in-app cosine → HNSW • prompt-stuffing → per-turn RAG     ║
╠══════════════════════════════════════════════════════════════════╣
║  MICROCLIMATE — WIND SURROGATE (180× faster than CFD)             ║
║  LADDER: tabular (LOAO R² −8) → GNN (0.834 after CRS bug)         ║
║          → hybrid GAT+PINN ✅ physics = inductive bias            ║
║  PROOF:  λ=0 LOAO fails • λ=0.1 works = "physics generalizes"     ║
║  BUG:    EPSG:4326 degrees → 500m=500° → 723k edges, OOM →        ║
║          reproject UTM meters → 1.08 GB, R² 0.834                 ║
║  STATS: 6 datasets • 11 archetypes • 180 sims • 60k pts • 1.0 rank║
║  WEAK:  research-stage • wake 46.7% • sim-validated • RANS        ║
╠══════════════════════════════════════════════════════════════════╣
║  TERRAIN — UNSUPERVISED CHANGE DETECTION (zero labels)            ║
║  FLOW:  RGB+NIR GeoTIFF → 64×64 patches (Rasterio) → ResNet50     ║
║         (conv1 3→4ch, NIR=mean(RGB)) → 2048-d → KMeans(8)         ║
║         independently per period → spatial compare → Streamlit    ║
║  KILLERS: SimCLR NT-Xent temp 0.1 • independent clustering =      ║
║           no leakage • NIR separates vegetation/water             ║
║  TRADE:  cluster IDs don't match across periods → compare         ║
║          spatially • names are post-hoc interpretations           ║
║  WEAK:  no ground truth • patch-level • geometric change only     ║
╠══════════════════════════════════════════════════════════════════╣
║  CLUBVERSE — FLUTTER + FIREBASE CLUB APP (3 roles)                ║
║  FLOW:  signup (email+pw+role) → Auth → users/{uid}={email,role}  ║
║         → login clears stack → role-driven screens                ║
║  KILLERS: graceful degradation on signup write • RBAC = UX,       ║
║           Security Rules = security • setState = simplest tool    ║
║  STATS: 3 roles • 8 clubs • 2 tabs • 6 deps • 100% shared code    ║
║  WEAK:  UI-only RBAC • hardcoded data • collab inbox local state  ║
╠══════════════════════════════════════════════════════════════════╣
║  UNIVERSAL RULES                                                  ║
║  • leveraged ≠ built  • short answers, then stop                  ║
║  • volunteer the weakness + its fix  • name your gap first        ║
║  • stuck? "Let me think for a second" is allowed                  ║
║  • escape hatch: "v1 did X for [reason]; v2 would be Y; I         ║
║    considered Z but chose X because…"                             ║
╚══════════════════════════════════════════════════════════════════╝
```

You built these. You read the code. Go get it.
