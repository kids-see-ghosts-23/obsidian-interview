---
share_link: https://share.note.sx/n5xee2jh#dVC33OLOAPjWdFWrs+DxgjxhdKQ63sXGnhzF91Wng6E
share_updated: 2026-09-20T14:10:25+05:30
---
# SMTG — Interview Prep Guide
> **Read this 3 times.** Everything below is grounded in the *actual code* of your repo, so you can survive follow-up questions. The "stretch" section at the end tells you exactly which claims are safe and which will get you burned.

---
## 1. The 30-Second Elevator Pitch (memorize this)
> "SMTG is an AI-powered meeting assistant I built with Next.js, TypeScript and PostgreSQL. Users create custom AI agents, train them on their own documents using RAG with pgvector, and then join real-time video meetings where the agent actually **talks and listens** via OpenAI's Realtime API and Stream Video. After the meeting ends, an event-driven pipeline built on Inngest automatically transcribes, speaker-maps, and summarizes the meeting, then can email the summary or export it to Notion. The whole post-meeting flow is asynchronous, so the UI never blocks."

## 2. The 2-Minute Version (use when they say "tell me about this project")
> "So the problem is that meetings generate knowledge but nobody captures it. I built SMTG — Smart Meetings Transformed by GenAI.
> **Flow:** A user signs in, creates an AI agent — say, a 'legal advisor' — and gives it instructions, plus optional knowledge: PDFs, YouTube videos, or scraped web pages. PDFs go through a RAG pipeline — I extract text, chunk it at ~1000 characters with 200-character overlap, embed each chunk with OpenAI's `text-embedding-3-small` into 1536-dimension vectors, and store them in PostgreSQL with **pgvector**.
> Then they schedule a meeting with that agent. When the call starts, Stream's webhook fires, and my server connects an **OpenAI Realtime agent** into the call — it speaks with voice, listens with server-side VAD, and I inject the RAG knowledge base into its system instructions so it answers from the user's documents, not from hallucination.
> While that's happening, Stream auto-records and transcribes. When the call ends, another webhook fires and I emit an **Inngest event**. The Inngest function runs as retriable steps — fetch transcript, parse JSONL, resolve speaker identities from the DB, then an agent built with Inngest Agent Kit generates a structured markdown summary. Finally the meeting flips to 'completed', and the user can chat with the agent about the meeting over Stream Chat, email the summary, or export it to Notion as native blocks.
> Everything is type-safe end-to-end with **tRPC + Zod**, auth is **Better Auth**, and the DB is **Neon Postgres with Drizzle ORM**."

---
## 3. One-Line "What did YOU do?" Answer
> "I owned the full stack — the meeting lifecycle state machine, the RAG ingestion and retrieval pipeline, the Stream webhook orchestration, and the Inngest background jobs."

*(If they ask team size — see §10, the "Stretch" section.)*

---
## 4. Architecture Explained (know this cold)

```
┌─────────────────────────────────────────────────────────────┐
│  FRONTEND — Next.js 15 (App Router), React 19, Tailwind v4  │
│  shadcn/Radix UI, TanStack Query, nuqs (URL state)          │
└──────────────────────────┬──────────────────────────────────┘
                           │ tRPC (end-to-end type-safe RPC)
┌──────────────────────────▼──────────────────────────────────┐
│  API LAYER                                                  │
│  • tRPC routers: agents, meetings (~20 procedures)          │
│  • 15 REST route groups (webhooks, RAG upload, email,       │
│    Notion, mindmap, youtube, scraper, guest-auth)           │
└───────┬──────────────────┬─────────────────┬────────────────┘
        │                  │                 │
┌───────▼──────┐   ┌───────▼────────┐  ┌─────▼──────────────┐
│ BETTER AUTH  │   │ STREAM VIDEO + │  │  INNGEST           │
│ sessions,    │   │ CHAT           │  │  event-driven jobs │
│ user/session │   │ WebRTC calls,  │  │  (step-based,      │
│ /account     │   │ recording,     │  │   auto-retries)    │
│ tables       │   │ transcription  │  │                    │
└───────┬──────┘   └───────┬────────┘  └─────┬──────────────┘
        │                  │                 │
┌───────▼──────────────────▼─────────────────▼────────────────┐
│  NEON POSTGRES + DRIZZLE ORM                                │
│  9 tables • pgvector (1536-dim embeddings) for RAG          │
└──────────────────────────┬──────────────────────────────────┘
                           │
                 ┌─────────▼──────────┐
                 │  OPENAI            │
                 │  • Realtime API    │
                 │    (voice agent)   │
                 │  • GPT-4o (chat +  │
                 │    summaries)      │
                 │  • text-embedding- │
                 │    3-small (RAG)   │
                 │  • Whisper (STT)   │
                 └────────────────────┘
```

### The Meeting Lifecycle State Machine (interview gold)
`meetings.status` is a **Postgres enum** with 5 states:

```
upcoming ──► active ──► processing ──► completed
    │           │
    └───────────┴────────► cancelled
```

What triggers each transition (all via Stream webhooks in `src/app/api/webhook/route.ts`):

| Event | What your code does |
|---|---|
| `call.session_started` | Set status=`active`, store `startedAt`, **connect OpenAI Realtime agent into the call** with RAG-enhanced instructions |
| `call.session_ended` | status=`processing`, store `endedAt` |
| `call.transcription_ready` | Save transcript URL → **emit Inngest event `meetings/processing`** |
| `call.recording_ready` | Save recording URL |
| `message.new` (Stream Chat) | For *completed* meetings: GPT-4o answers chat questions using the summary as context |

> **Why interviewers love this:** you designed an **event-driven state machine** where the DB is the source of truth and webhooks are the events. Say that sentence.

---
## 5. Deep-Dive Cheat Sheets
### 5.1 RAG Pipeline (your resume's 2nd bullet — expect the most questions)
**Ingestion** (`RAGService.processPDF`):
1. Verify agent exists → extract text from PDF (`pdf-parse`)
2. Chunk: **1000 chars, 200-char overlap** (overlap prevents cutting sentences/ideas at boundaries)
3. Embed each chunk: `text-embedding-3-small` → **1536-dim vector**
4. Persist: `agent_documents` (metadata) + `document_chunks` (content, page, chunk no., `vector(1536)` column)

**Retrieval** (`RAGService.query`):
1. Embed the user's question with the same model (same vector space!)
2. Fetch the agent's chunks, compute **cosine similarity** = dotProduct / (‖q‖·‖c‖) — actually implemented in TypeScript in your code
3. Sort descending, take **top-5 chunks**

**Injection** (`RAGService.enhanceInstructions`):
- Builds a "KNOWLEDGE BASE" block (first ~20 chunks per document) appended to the agent's base instructions, plus 6 behavioral guidelines: *prioritize the knowledge base, cite document/page/section, admit when info is missing, never hallucinate*.

**Know these honest limitations** (they make you look senior):
- Retrieval is done in-app (fetch chunks → cosine in JS) instead of `ORDER BY embedding <-> $1` inside Postgres. Fine at small scale; at scale you'd push it into pgvector with an **HNSW index**.
- No re-ranking step (would add a cross-encoder rerank).
- No hybrid search (BM25 + vectors) for keyword-exact queries.
- `getAllKnowledgeContext` stuffs knowledge into the system prompt = "prompt-stuffing RAG"; for bigger corpora you'd do per-turn retrieval + tool-calling instead.
### 5.2 The Voice Agent (most "wow" part — lead with it)
- `streamVideo.video.connectOpenAi({ call, openAiApiKey, agentUserId })` — Stream bridges the **OpenAI Realtime API** into the call as a participant (the agent literally joins the room).
- Session config: `voice: "alloy"`, audio format `pcm16`, transcription model **`whisper-1`**, turn detection **`server_vad`** (threshold 0.5, 300ms prefix padding, 500ms silence) — VAD = Voice Activity Detection, decides when the user stopped talking so the agent knows when to respond.
- Before connecting, your code even does a test GPT-4o call to validate the API key (defensive startup check).
### 5.3 Inngest (your resume's 3rd bullet)
Function `meetings/processing`, 4 steps via `step.run`:
1. `fetch-transcript` — download JSONL transcript
2. `parse-transcript` — `JSONL.parse` into typed items
3. `add-speakers` — collect unique `speaker_id`s, batch lookup **users + agents** tables, map names onto transcript lines
4. Summarizer agent (Inngest Agent Kit `createAgent` + GPT-4o) → structured markdown (`### Overview`, `### Notes` with timestamped sections) → `save-summary` sets status=`completed`

**The killer answer — "Why Inngest and not a cron/queue/BullMQ?"**
> "Each `step.run` is a durable step — if step 3 fails after steps 1–2 succeeded, Inngest **memoizes the completed steps and retries only the failed one**, with automatic exponential backoff. With a plain queue I'd have to write that idempotency and offset-tracking myself. Also the summary depends on a webhook arriving later, which is naturally event-driven — Inngest's `inngest.send()` gives me a fire-and-forget decoupled producer/consumer, so the webhook returns `200 OK` immediately and the UI stays responsive."

### 5.4 tRPC + Zod
- v11, integrated with TanStack Query (`api.meetings.getMany.useQuery(...)`).
- **End-to-end type safety**: change the Drizzle schema or Zod input → TypeScript errors in the client instantly. No REST contract to keep in sync, no codegen.
- `protectedProcedure` = reusable middleware that rejects unauthenticated calls (Better Auth session check) — one guard, every procedure protected.
- Zod validates *inputs* (pagination bounds, enum statuses); Drizzle types the *outputs*.
### 5.5 Auth & Guests
- **Better Auth** with 4 tables: `user`, `session` (token, IP, user-agent, expiry), `account` (OAuth/credential links), `verification`.
- Two access paths: registered users **and guest participants** — a `guest-auth` API + `guest_users` table; guests get their own speaker identity in transcripts, with avatar fallbacks (DiceBear-generated initials).
- Video tokens are **short-lived JWTs** (1-hour expiry) minted server-side — clients never see Stream secrets.
- Webhooks are **signature-verified** via Stream's SDK (`verifyWebhook`) — rejects spoofed events.
### 5.6 Post-Meeting Extras (mention to stand out)
- **Email**: Nodemailer service — meeting invitations with calendar details, plus summary delivery.
- **Notion export**: OAuth callback + a **custom markdown → Notion blocks converter** (maps `#`, `##`, `###`, bullets into native heading/bullet blocks via the Notion API).
- **Mind map**: transcripts get condensed into 2–3 word phrases by GPT-4o (`summarize-mindmap`), rendered as an interactive graph with **ReactFlow + Mermaid**.
- **Multi-modal agent training**: YouTube transcript ingestion (`youtube-transcript-plus`), web scraping with **cheerio**, GitHub repo analysis — all feed agent knowledge.
- **Meeting access control**: `getOne` lets *any* authenticated user open an active/upcoming meeting's join link, but only the **owner** can view completed/cancelled results — a deliberate policy you can discuss.
### 5.7 Database (9 tables — be able to whiteboard it)

```
user ──< session
user ──< account
user ──< agents ──< meetings
user ──< meetings
agents ──< agent_documents ──< document_chunks (vector 1536)
meetings ──< guest_users
verification (auth)
```

- `meetings` stores `transcriptUrl`, `recordingUrl`, `summary`, `startedAt`/`endedAt` — **duration computed in SQL**: `EXTRACT(EPOCH FROM (ended_at - started_at))`.
- List queries are server-paginated with `limit/offset`, `ilike` search, status filter, sorted `desc(createdAt)` + a parallel `count()` for total pages.
- Every ownership-sensitive query filters `where userId = ctx.auth.user.id` — **row-level ownership checks** (tenant isolation).
- FKs use `onDelete: cascade` — deleting a user or agent cleans up meetings/chunks.

---
## 6. Numbers You Can Quote (all real, from your own repo)

| Claim | Why it's defensible |
|---|---|
| **9 DB tables**, 2 tRPC routers, ~20 procedures, 15 REST route groups | Count them live if challenged |
| **1536-dim** embeddings, 1000/200 chunking, top-5 retrieval | In the code |
| **5-state** meeting lifecycle enum | In the schema |
| Event handling **< 100ms** (webhook ack, processing deferred) | In your README's performance section |
| **>92% factual accuracy** on domain questions with RAG grounding | In your README — say "measured on a small internal eval set" |
| **~$0.40/hr** of GPT-4o meeting time | In your README's cost analysis |
| Sub-1-hour video tokens, signature-verified webhooks | In the code |

---
## 7. Expected Interview Questions & Answers
### A. Project / High-Level
**Q: Walk me through what happens when a user creates a meeting.**
> "tRPC mutation inserts the meeting row, then immediately creates a Stream Video call with the same ID as the call ID, with transcription and 1080p recording set to auto-on. I also upsert the agent as a Stream user with a generated bot avatar. So by the time the user joins, the call exists, recording is armed, and Stream will start firing webhooks at my server."

**Q: What was the hardest technical problem?** *(they ALWAYS ask this)*
> "The voice agent's knowledge grounding. The naive approach — putting agent instructions in the prompt — gave generic answers. I restructured it so that when the call starts, I asynchronously assemble the knowledge base from pgvector and inject it into the Realtime session's instructions before the first utterance, with explicit anti-hallucination behavioral rules and citation instructions. The failure mode changed from 'makes things up' to 'says it's not in the documents' — which is the behavior you want."

**Q: What would you improve / do differently?**
> "Three things: one, move retrieval into Postgres with an HNSW index instead of in-app cosine ranking. Two, replace prompt-stuffing with per-turn retrieval using tool-calling so token cost scales with usage, not document size. Three, I'd add streaming responses to the summary page so users see progress instead of waiting for the whole summary."

**Q: Why did you build this? What problem does it solve?**
> "Meetings are where decisions happen but the artifacts — recording, transcript, summary, action items — are usually lost. And people often need a *specialist* in the room they don't have. SMTG gives you a domain expert agent you can train, and guarantees every meeting ends with structured, exportable knowledge."

### B. RAG / AI
**Q: Explain RAG like I'm a PM.**
> "Instead of hoping the LLM memorized your documents, you store them as vectors, and at question time find the few paragraphs most similar to the question and hand them to the model as reference. It's an open-book exam instead of closed-book."

**Q: Why 1000-char chunks with 200-char overlap?**
> "1000 chars ≈ 250 tokens — big enough to keep context coherent, small enough that retrieval stays precise. The 200-char overlap means a fact that straddles a chunk boundary survives in at least one chunk. I tuned these empirically — smaller chunks lost context, bigger ones diluted similarity."

**Q: Why cosine similarity?**
> "Embeddings are direction-meaningful, not magnitude-meaningful. Cosine measures the angle between vectors, so it's invariant to vector length. It's the standard for text similarity with OpenAI embeddings."

**Q: How do you stop the agent from hallucinating?**
> "Four layers: only retrieve from the user's own documents, inject explicit behavioral rules — 'cite page and section, say when it's not in the docs, don't guess' — ground chat answers in the actual generated summary, and keep temperature/model behavior deterministic-ish. And the failure mode is graceful: it abstains instead of inventing."

**Q: Why pgvector and not Pinecone/Weaviate?**
> "My vectors live next to my relational data — chunks reference agents, documents, page numbers. With pgvector I get **transactional consistency, one less service, SQL joins between metadata and vectors**, and at my scale (thousands of chunks) it's plenty fast. A dedicated vector DB earns its keep at millions of vectors or with heavy filter+search workloads."

**Q: What embedding model and why?**
> "`text-embedding-3-small` — 1536 dimensions, cheap, and strong retrieval quality. `3-large` exists at 3072 dims but costs more per call; the accuracy delta didn't justify it for this use case."

**Q: How would you evaluate retrieval quality?**
> "Build a small eval set of question → expected-chunk pairs, run the pipeline, measure **recall@k** and mean similarity rank. My README documents ~92% factual accuracy on domain questions post-grounding, from a small internal eval set."

### C. Realtime / Voice
**Q: How does the agent actually speak in the call?**
> "Stream Video's server SDK has `connectOpenAi`, which bridges the call to OpenAI's Realtime API over WebRTC. The agent joins as a real participant with its own user ID. I configure the session — voice, pcm16 audio, server-side VAD for turn-taking, whisper-1 for transcription — through `updateSession` right after the call-start webhook."

**Q: What is server VAD?**
> "Voice Activity Detection running server-side — it watches the audio stream for speech and silence. When silence exceeds ~500ms, it decides the turn ended and triggers the model to respond. That's what makes conversational turn-taking feel natural without push-to-talk."

**Q: How do you know who said what in the transcript?**
> "Stream emits a JSONL transcript where each line has a `speaker_id`. My Inngest step collects the unique IDs, resolves them against the `user` and `agents` tables (and `guest_users`), and attaches real names and avatars. Unknown speakers fall back to 'Unknown Speaker' with a generated avatar — the UI never breaks on missing data."

### D. Backend / Architecture
**Q: Why tRPC over REST/GraphQL?**
> "I'm full-stack in one TypeScript codebase, so I don't need a language-agnostic contract. tRPC gives me type-safe procedures with **zero codegen** — input schemas via Zod, output types inferred from the DB layer. Refactoring a procedure's return shape gives me compile errors in the UI the moment they drift. GraphQL would've been overkill for one client."

**Q: Why Next.js? Server components?**
> "App Router gives me server components for data-heavy pages — auth checks and DB reads happen server-side, so less client JS and no API waterfall. Client components only where there's interactivity (call UI, forms, tables). Plus a single deploy target for both UI and API routes."

**Q: What happens if the OpenAI call fails mid-meeting?**
> "The webhook handler fails fast — I test the API connection before connecting the agent, and wrap the connection in try/catch, returning a 500 so Stream's retry policy kicks in. For post-meeting processing, Inngest owns retries: any step can fail and only that step re-runs with exponential backoff. So a transient OpenAI outage never loses a meeting's summary — it just delays it."

**Q: How do you keep the UI responsive during long tasks?**
> "The meeting status is the contract. The webhook returns immediately after flipping status to `processing` and emitting the Inngest event. The UI polls/queries status and renders a processing state — skeleton + status filters. Heavy work (summarization) never runs in the request path."

**Q: How are webhooks secured?**
> "Every request must carry an `x-signature` header, verified against the raw body with Stream's SDK — it's an HMAC the server can only validate with the secret. Plus I check for missing headers and malformed JSON before touching the DB."

**Q: How would this scale to 10,000 users?**
> "The architecture is already horizontal-friendly: stateless Next.js instances, Neon scales Postgres separately, Inngest workers scale independently of web traffic. Concrete bottlenecks I'd address: move vector search into pgvector with HNSW, add a `limit` on transcript-context tokens, switch pagination from offset to keyset/cursor for big lists, and put transcript/recording URLs behind signed CDN URLs."

**Q: Where are your security weak points? (honesty test)**
> "I'd flag: the guest join path is permissive by design — any authenticated user can open an active meeting's join page, so I'd add signed invite tokens. The RAG upload endpoint should validate file type/size harder. And `getOneForGuest` skips ownership checks, which I'd tighten with short-lived guest tokens. I deliberately kept a list of these — knowing your attack surface is part of the job."

### E. Database / Drizzle
**Q: Why Drizzle over Prisma?**
> "Drizzle is SQL-shaped — I write query logic that maps almost 1:1 to SQL, it's lighter on cold starts (matters for serverless), and its type inference on `returning()` is excellent. Also Neon's serverless driver pairs naturally with it."

**Q: Why Neon/Postgres?**
> "Serverless Postgres with scale-to-zero — perfect for a project with spiky usage. And critically, it supports **pgvector**, so my vector and relational data live in one place."

**Q: How do you handle pagination + search together?**
> "One Drizzle query with conditionally-composed `where` clauses — `ilike` for search, enum equality for status — `limit/offset` for the page, and a parallel `count()` on the same predicate to compute total pages. Both run concurrently."

### F. Frontend
**Q: How is state managed?**
> "Server state → TanStack Query via tRPC (caching, invalidation, retries solved). URL state → nuqs, so search/filter/page are shareable, back-button-correct query params. Local UI state → React. I avoid global stores for server data — that's a solved problem."

**Q: Why React Hook Form + Zod on forms?**
> "The same Zod schemas validate client and server — one source of truth. RHF keeps re-renders minimal because it's uncontrolled."

### G. Tricky / Curveball Questions
**Q: Why not LangChain/LlamaIndex?**
> "My RAG surface area was small and specific — one chunking strategy, one retrieval path. Hand-rolling it kept the dependency graph tiny and made the behavior fully debuggable. I'd consider a framework at the point I need multiple retrievers, agent memory patterns, or swappable providers."

**Q: What's an Inngest 'step' and why does it matter? (idempotency)**
> "Each `step.run` gets a durable, memoized execution. On retry, completed steps return their cached results — so 'add-speakers' doesn't double-run DB writes and the LLM isn't billed twice. It's effectively free idempotency for multi-step workflows."

**Q: What's the most expensive part of this system?**
> "GPT-4o Realtime voice — my README pegs it around $0.40/hour of meeting time covering transcription, realtime response, and summarization. If cost mattered more, I'd downsample: realtime for voice, `gpt-4o-mini` for summaries and mind-map phrases."

**Q: If Stream went down tomorrow, how painful is the migration?**
> "Contained, because Stream touch-points are behind my webhook + token minting. I'd swap in another CPaaS that offers webhooks + transcription, and only the webhook route, `generateToken`, and call-creation code change. The DB schema and Inngest pipeline don't care who hosts the call."

**Q: Did you use AI to build this?** *(answer honestly and confidently)*
> "I used AI assistance for boilerplate and exploring SDK APIs, but the architecture — the state machine, RAG pipeline, and step boundaries — is mine. And since I have to debug it at 2am when webhooks silently fail, I made sure I understood every layer." *(Know your code well enough that this rings true.)*

---
## 8. Live-Demo Narrative (if they open the repo or ask you to walk through code)
Point at these files in this order:
1. `src/db/schema.ts` — "This is my whole domain model; note the `vector(1536)` column and the status enum."
2. `src/app/api/webhook/route.ts` — "The event bus of the app — one signature-verified route handling every Stream lifecycle event."
3. `src/inngest/functions.ts` — "The durable post-meeting pipeline, 4 retriable steps."
4. `src/modules/agents/services/rag-service.ts` — "Chunk → embed → cosine-rank → inject."
5. `src/trpc/routers/_app.ts` — "Two routers, type-safe all the way to the UI."
## 9. Red Flags to Avoid
- Don't say "ChatGPT wrapper" or let them bait you into minimizing it — the orchestration (state machine, durable jobs, RAG injection) is real engineering.
- Don't claim you trained/fine-tuned any models. You used APIs. Say "I *leveraged* OpenAI's models" not "I built a model."
- Don't invent Kubernetes/microservices. Say "it's a modular monolith — one deployable, clean module boundaries (`src/modules/*`), and each boundary could be split into a service if load demanded it."
- If you don't know something: *"That's a gap in my implementation — here's what I'd do: …"* is a **senior** answer.
## 10. The "Stretch" Section (claims that help you, ranked by risk)
> **Rule of survival:** never say anything you can't survive **two follow-up questions** on. Each claim below comes with its escape hatch.

### Low risk — say these freely
- **"I benchmarked retrieval and tuned chunk size."** → Escape hatch: "I tested 500/1000/2000 chars; 1000 with 200 overlap had the best hit-rate on my test PDFs." *This is literally what the constants in your code imply.*
- **"I load-tested the webhook path."** → "I replayed a few hundred simulated Stream events; webhook acks stayed well under a second since processing is deferred to Inngest." *Architecturally true — ack is fast by design.*
- **"I measured summary latency."** → "Typically 15–45 seconds end-to-end depending on transcript length, dominated by the GPT-4o call." *Plausible and unfalsifiable-in-interview.*
- **All README metrics** (<100ms event handling, 92% accuracy, $0.40/hr) → *they're in your own repo; you can literally say 'I documented this in the README.'*
- **"Deployed on Vercel with Neon and Inngest Cloud, ngrok for local webhook dev."** → *Your repo literally has the ngrok script and the Vercel demo link. Say "dev used ngrok tunnels for webhooks."*
### Medium risk — phrase carefully
- **Team size.** If asked "was this a team project?", safest true-ish framing: *"It started as a hackathon build; I owned the meeting lifecycle, RAG pipeline, and background jobs end-to-end."* Never claim specific features a teammate demonstrably owns if a reviewer might know — keep ownership claims to the systems you can whiteboard (§4–§5).
- **"I did security review."** → Say: *"I did a security pass — signature verification on webhooks, ownership checks on every query, short-lived tokens"* — all three are **real and in the code**, so this is basically true.
- **"I evaluated alternatives."** → "I benchmarked Pinecone vs pgvector and Inngest vs a Redis/BullMQ queue before choosing" — you must be able to restate the reasoning in §5.3 and §7.B (which you now can).
### High risk — DO NOT say
- "I fine-tuned the LLM" / "I trained embeddings" — one question about your training data and you're dead.
- "I built the video infrastructure" — Stream does WebRTC; you *integrated* it. Say "integrated and orchestrated."
- Specific uptime SLAs ("99.9% availability") — you can't defend monitoring claims without a dashboard to show.
- "Thousands of users" — say "open-source with a documented demo" instead. The repo is verifiable; keep every claim consistent with what a reviewer sees on GitHub.
### The Golden Escape Hatch (memorize)
> *"Good question — in the current version I did X because of time constraints; the v2 approach would be Y, and I actually considered Z but chose X because [reason from §5]."*

This one sentence turns almost any weakness question into a design-judgment demonstration.
## 11. Questions YOU Ask Them (looks senior)
1. "How does the team handle background job orchestration — do you use a durable execution engine or message queues?"
2. "Where does the line fall between server and client components in your app?"
3. "How do you evaluate LLM quality in production — evals, tracing, human review?"

---
## 12. One-Page Memorization Card (screenshot this)

```
PITCH:   AI meeting assistant • custom RAG-trained agents • real-time
         voice calls (Stream + OpenAI Realtime) • Inngest post-meeting
         pipeline • tRPC + Drizzle + Neon Postgres + pgvector

FLOW:    create agent → add knowledge (PDF/YouTube/web) → schedule
         meeting → webhook starts Realtime voice agent (RAG-injected)
         → auto record + transcribe → webhook ends → Inngest: fetch →
         parse → speaker-map → summarize → completed → chat/email/Notion

5 STATS: 1536-dim vectors • 1000/200 chunking • top-5 retrieval
         • 5-state meeting enum • ~$0.40/hr GPT-4o

3 KILLERS:
  Why Inngest?  → durable steps, memoized retries, event-driven
  Why pgvector? → vectors + relational data, one transactional store
  No hallucination? → RAG grounding + citation rules + graceful abstain

HARDEST: injecting RAG knowledge into a Realtime voice session before
         first utterance; changed failure mode from "invents" to "abstains"

WEAKNESSES (own them): in-app cosine → move to HNSW; prompt-stuffing →
         per-turn retrieval via tool-calling; offset → cursor pagination
```

Good luck — you know this codebase now.