# Interview Buzzwords — One-Liners with Full Forms
> Format: **Full form (ABBREVIATION)** — one-line explanation you can say out loud.
> Grouped by project. If you can't explain it in one line, don't say it in the interview.

---

## 🔁 SMTG — AI Meeting Assistant

| Term (Abbreviation) | One-line explanation |
|---|---|
| **Retrieval-Augmented Generation (RAG)** | Retrieve relevant chunks of the user's own documents and hand them to the model as reference — an open-book exam instead of closed-book. |
| **pgvector** | A Postgres extension that stores vectors, so embeddings and relational data live in one transactional database. |
| **Embedding** | Text turned into a list of numbers where similar meanings sit close together — so similarity becomes math. |
| **Cosine similarity** | Similarity as the angle between two vectors — 1 means same meaning; I rank chunks and take the top 5. |
| **Hierarchical Navigable Small World (HNSW)** | An index structure that makes vector search fast in Postgres — the upgrade I'd add over in-app cosine ranking. |
| **BM25** | A keyword-based ranking function — the classic half of "hybrid search" alongside vectors. |
| **recall@k** | Of the truly relevant chunks, what fraction appear in my top-k retrieved results — how I'd evaluate retrieval. |
| **tRPC** | Type-safe frontend→backend calls with zero codegen — change the backend, TypeScript errors appear in the UI instantly. |
| **Zod** | A TypeScript-first schema validator — the same schema validates client forms and server inputs. |
| **Drizzle ORM** | An SQL-shaped TypeScript ORM — my query logic maps almost 1:1 to SQL with full type inference. |
| **Neon** | Serverless Postgres with scale-to-zero — spiky project usage, and it supports pgvector. |
| **Better Auth** | The authentication library I used — sessions, users, OAuth accounts in dedicated tables. |
| **JavaScript Object Notation Lines (JSONL)** | One JSON object per line — the format Stream's transcripts come in, parsed line by line. |
| **Inngest** | Durable background jobs — each step is memoized and retried independently with backoff; the UI never blocks. |
| **Idempotency** | The property that re-running an operation produces the same result — memoized Inngest steps give it to me free. |
| **Exponential backoff** | Retrying with growing delays (1s, 2s, 4s…) so a failing service isn't hammered. |
| **Webhook** | A reverse API call — Stream *calls my server* when something happens, instead of me polling. |
| **Hash-based Message Authentication Code (HMAC)** | A signature proving a webhook really came from Stream — verified against the raw body with Stream's secret. |
| **JSON Web Token (JWT)** | A signed, self-contained token — I mint 1-hour video tokens server-side so clients never see Stream secrets. |
| **Voice Activity Detection (VAD)** | Detects when the user stopped talking so the voice agent knows when to respond — server-side, 500ms silence threshold. |
| **OpenAI Realtime API** | A speech-to-speech model session — my agent joins the video call as a real participant that talks and listens. |
| **Whisper** | OpenAI's speech-to-text model — the transcription layer of the voice session. |
| **Web Real-Time Communication (WebRTC)** | The browser technology for real-time audio/video — Stream Video provides it; I integrated it. |
| **OAuth** | Delegated authorization — how users connect their Notion workspace so I can export on their behalf. |
| **Nodemailer** | The Node.js email library — sends meeting invitations and summary delivery emails. |
| **Representational State Transfer (REST)** | The standard HTTP API style (GET/POST, resources, stateless) — my 15 route groups follow it. |
| **TanStack Query** | The data-fetching/cache layer for React — server state (caching, retries, invalidation) solved. |
| **nuqs** | A library for URL query-param state — search/filter/page are shareable and back-button correct. |
| **shadcn/Radix** | The component system — accessible, unstyled primitives styled with Tailwind. |
| **React Hook Form (RHF)** | Uncontrolled form library that keeps re-renders minimal, paired with Zod validation. |
| **Unicode Locale Identifier (ilike)** | Actually Postgres `ILIKE` — case-insensitive search used in my paginated list queries. |
| **Server-side rendering (SSR) / React Server Components (RSC)** | Pages render on the server — auth checks and DB reads happen server-side, less client JavaScript. |

---

## 🌬️ Microclimate Zoning AI

| Term (Abbreviation) | One-line explanation |
|---|---|
| **Computational Fluid Dynamics (CFD)** | Simulating airflow by solving fluid equations on millions of tiny 3D cells — accurate but ~1 hour per scenario. |
| **OpenFOAM** | The open-source CFD toolkit that ran my simulations. |
| **blockMesh** | OpenFOAM's tool that builds the coarse background mesh (the box of air around the city). |
| **snappyHexMesh** | Refines that mesh around building geometry — where the flow actually happens. |
| **checkMesh** | The mesh quality gate — my max non-orthogonality ≈ 65 means cells aren't too skewed. |
| **simpleFoam** | OpenFOAM's steady-state incompressible RANS solver — the physics engine of each run. |
| **Reynolds-Averaged Navier–Stokes (RANS)** | Averages chaotic turbulence into statistical quantities, making wind simulation tractable. |
| **Large Eddy Simulation (LES)** | Simulates every swirl individually — brutally expensive; I'm RANS, not LES (don't overclaim). |
| **Navier–Stokes equations** | The governing equations of fluid motion — continuity (mass) plus momentum. |
| **Continuity equation (∇·u = 0)** | Mass conservation — what flows into a cell flows out; my residual was 0.0024. |
| **Physics-Informed Neural Network (PINN)** | A network whose loss includes physics equations — predictions must approximately satisfy conservation laws. |
| **Graph Attention Network (GAT)** | A GNN that learns *weights* per neighbor — mine learned to listen to upstream buildings that block wind. |
| **Graph Neural Network (GNN)** | A network over a graph — each building/node mixes in its neighbors' embeddings layer by layer. |
| **PyTorch Geometric (PyG)** | The library for GNNs in PyTorch — GraphSAGE, GAT, GIN. |
| **Leave-One-Archetype-Out (LOAO)** | Hold out one entire archetype, train on the rest — cross-validation for unseen urban geometry. |
| **R² (coefficient of determination)** | 1.0 = perfect, 0 = no better than predicting the mean, negative = worse — my tabular model hit −8. |
| **Turbulence Kinetic Energy (TKE)** | The intensity of velocity fluctuations — how turbulent the air is at a point. |
| **Wake fraction** | How much wind speed drops behind an obstacle — the wake region behind buildings. |
| **Surrogate model** | An ML model trained to imitate the simulator — pay CFD cost once, infer in ~20 seconds (180× speedup). |
| **Inductive bias** | Prior knowledge baked into a model that shrinks its hypothesis space — physics residuals are exactly this. |
| **Automatic differentiation (autodiff)** | Frameworks compute derivatives of the network w.r.t. inputs — how I get ∇·u on the predicted field. |
| **Steady-state** | The solver runs until the flow stops changing — no time dimension. |
| **Incompressible flow** | Air density treated as constant — valid at urban wind speeds. |
| **Stereolithography (STL)** | A 3D geometry file format of triangles — buildings.stl, terrain.stl, trees.stl. |
| **Visualization Toolkit (VTK)** | The file format OpenFOAM results were exported to — my 60,000 field points came from 130 verified VTKs. |
| **ERA5** | ECMWF's hourly historical climate reanalysis — wind, temperature, humidity as *input* data (not forecasting). |
| **European Centre for Medium-Range Weather Forecasts (ECMWF)** | The institution that produces ERA5 climate reanalysis data. |
| **MapPLUTO** | NYC's building footprint/lot/zoning dataset — one of my six fused sources. |
| **Landsat 8 / Sentinel-2** | Satellite imagery sources providing surface characteristics. |
| **Coordinate Reference System (CRS)** | How coordinates map to the Earth — my bug: degrees (EPSG:4326) vs meters (EPSG:32618). |
| **Universal Transverse Mercator (UTM)** | A projected coordinate system measured in meters — the fix for my distance-math bug. |
| **EPSG** | The registry of coordinate system codes — EPSG:4326 is lat/long degrees; EPSG:32618 is UTM Zone 18N meters. |
| **K-Means Clustering (KMeans)** | Unsupervised grouping: assign points to nearest of k centroids, recompute, repeat — I used k=11 archetypes. |
| **Spearman / Kendall correlation** | Rank-correlation metrics — does the model rank archetypes' windiness in the right order? Mine: 1.0. |
| **XGBoost / LightGBM** | Gradient-boosted tree libraries — my tabular baselines that failed LOAO (no spatial blockage). |
| **Latin Hypercube Sampling (LHS)** | A smart way to spread sample points across a design space — part of the invalidated active-learning phase. |
| **Gaussian Process (GP)** | A probabilistic model giving uncertainty estimates — used to decide where to simulate next. |
| **Expected Improvement (EI)** | An acquisition function — picks the next simulation point with the best expected gain. |
| **Parquet** | A columnar file format — efficient storage for my big per-building feature tables. |

---

## 🛰️ Terrain Change Detection

| Term (Abbreviation) | One-line explanation |
|---|---|
| **Near-Infrared (NIR)** | An invisible 4th band — vegetation reflects it hard, water absorbs it; the channel that separates terrain types. |
| **Normalized Difference Vegetation Index (NDVI)** | (NIR − Red)/(NIR + Red) — the classic vegetation-health formula built from my input bands. |
| **GeoTIFF** | A TIFF image with map coordinates embedded — every pixel knows where it is on Earth. |
| **Rasterio** | The Python library for reading geospatial rasters — windowed reading keeps huge scenes memory-safe. |
| **Raster data** | A grid of pixels holding numbers — satellite imagery (vs vector: points/lines/polygons). |
| **Red, Green, Blue (RGB)** | The three visible channels — what humans see, insufficient for terrain separation alone. |
| **Simple Contrastive Learning of Visual Representations (SimCLR)** | Self-supervised training: two augmented views of the same patch are pulled together, others pushed apart. |
| **Normalized Temperature-scaled Cross-Entropy (NT-Xent)** | SimCLR's loss — temperature 0.1 sharpens the push-apart on hard negatives. |
| **Self-supervised learning (SSL)** | No human labels — the data supervises itself through structure (augmentation pairs). |
| **Residual Network, 50 layers (ResNet50)** | A 50-layer CNN with skip connections — pretrained on ImageNet, my feature extractor. |
| **Fully connected layer (fc)** | The final classifier layer — I replaced it with `Identity` to get a 2048-dim description vector instead. |
| **Identity layer** | A layer that just passes input through — turns the classifier into a feature extractor. |
| **Transfer learning** | Starting from pretrained ImageNet weights instead of random — edges/textures/shapes come for free. |
| **Data augmentation** | Random transforms (crop, flip, rotate) creating training variety — geometric only, since satellites don't care about orientation. |
| **Not a Number (NaN)** | The value for missing/corrupt pixels — NaN patches are filtered before training ("model only sees real ground"). |
| **Extract, Transform, Load (ETL)** | The data pipeline: read GeoTIFFs → cut/filter patches → build the feature tables. |
| **Adaptive Moment Estimation (Adam)** | The optimizer — adaptive learning rates, used at lr 1e-3 for 20 epochs. |
| **K-Means (KMeans)** | Clustering into k groups by distance to centroids — k=8, run *independently* per time period. |
| **Silhouette score** | Does each point sit close to its own cluster and far from others (−1 to +1) — how I sanity-checked k. |
| **Elbow method** | Plot within-cluster variance vs k and find the bend — the other half of choosing k=8. |
| **Hungarian matching** | An optimal assignment algorithm — my v2 fix to align cluster IDs across time periods. |
| **Convolutional Neural Network (CNN)** | Slides learned filters across an image — early layers see edges, deeper layers see structure. |
| **Multi-Layer Perceptron (MLP)** | A plain stack of dense layers — SimCLR's projection head (discarded after training). |
| **Projection head** | The small MLP SimCLR trains through — thrown away afterward; the backbone is what you keep. |
| **U-Net** | The pixel-precise segmentation architecture — the v2 upgrade beyond 64×64 patches. |
| **NVIDIA Graphics Processing Unit (GPU)** | The hardware that made batch-256 SimCLR training feasible. |

---

## 🎓 ClubVerse

| Term (Abbreviation) | One-line explanation |
|---|---|
| **Flutter** | Google's UI toolkit for cross-platform mobile apps from one Dart codebase. |
| **Dart** | The language Flutter apps are written in. |
| **Firebase** | Google's backend-as-a-service — auth, database, hosting. |
| **Firebase Cloud Firestore** | A realtime NoSQL document database — schema-flexible, syncs live, great for fast-changing club data. |
| **Role-Based Access Control (RBAC)** | Permissions from a single source of truth (role field + rules), not scattered if-statements. |
| **Software Development Kit (SDK)** | A packaged set of tools/libraries for a platform — Firebase's SDK handled auth plumbing. |

---

## 🧰 General / Cross-project

| Term (Abbreviation) | One-line explanation |
|---|---|
| **Application Programming Interface (API)** | The contract that lets two programs talk — endpoints in, structured data out. |
| **Representational State Transfer (REST)** | HTTP API style — resources at URLs, standard verbs, stateless requests. |
| **Structured Query Language (SQL)** | The language of relational databases — joins, filters, aggregations. |
| **ACID (Atomicity, Consistency, Isolation, Durability)** | The four transaction guarantees that keep a relational database trustworthy. |
| **Object-Relational Mapping (ORM)** | Lets you write database queries in your programming language with type safety — Drizzle for me. |
| **Create, Read, Update, Delete (CRUD)** | The four basic data operations every backend exposes. |
| **Content Delivery Network (CDN)** | Edge servers that serve static assets close to users — where I'd put recordings/URLs at scale. |
| **Hypertext Transfer Protocol (HTTP)** | The request/response protocol of the web — status codes are its vocabulary (200 OK, 202 accepted, 422 bad input). |
| **Hypertext Transfer Protocol Secure (HTTPS)** | HTTP encrypted with TLS — everything real traffic uses. |
| **Transport Layer Security (TLS)** | The encryption layer under HTTPS. |
| **Uniform Resource Locator (URL)** | The address of a resource on the web. |
| **JavaScript Object Notation (JSON)** | The text format APIs speak — objects, arrays, key-value pairs. |
| **Extensible Markup Language (XML)** | An older tagged document format — JSON's predecessor. |
| **Continuous Integration / Continuous Deployment (CI/CD)** | Automated pipelines that test and ship code on every push. |
| **Extract, Transform, Load (ETL)** | Moving data from sources, cleaning it, and loading it somewhere useful — both my ML projects live or die by it. |
| **Machine Learning (ML)** | Systems that learn patterns from data instead of being explicitly programmed. |
| **Artificial Intelligence (AI)** | The broader field of machines doing human-like cognitive tasks. |
| **Large Language Model (LLM)** | A transformer trained on massive text — GPT-4o, which I use for summaries and chat. |
| **Temperature (LLM setting)** | Controls randomness of output — lower is more deterministic; I keep it low for grounded answers. |
| **Hallucination** | When an LLM confidently invents facts — RAG grounding plus citation rules is my defense. |
| **Prompt stuffing** | Cramming all context into the system prompt — my current approach; per-turn retrieval via tool-calling is the fix. |
| **Fine-tuning** | Continuing to train a pretrained model on your data — I *fine-tuned* ResNet50; I did **not** train from scratch. |
| **Overfitting** | Memorizing the training data instead of learning the pattern — fails on anything new. |
| **Generalization** | Performing well on data never seen in training — LOAO is my test for it. |
| **Cross-validation** | Rotating held-out splits to test honestly — LOAO is my domain-specific version. |
| **Data leakage** | Information from outside the training setup contaminating it — joint clustering of Before/After would cause it. |
| **Unsupervised learning** | Finding structure without labels — clustering, SimCLR. |
| **Supervised learning** | Learning from labeled examples — what I *didn't* have in the Terrain project. |
| **Feature vector** | A list of numbers describing one item — 2048-dim per satellite patch. |
| **Epoch** | One full pass through the training data. |
| **Batch size** | How many examples the model sees per update step — 256 for SimCLR (more negatives = better). |
| **Learning rate** | The step size of gradient descent — 1e-3 with Adam. |

---

> **Usage rule:** say the abbreviation *after* the full form the first time ("a Physics-Informed Neural Network — a PINN — …"), then abbreviate freely. It instantly sounds fluent instead of memorized.
