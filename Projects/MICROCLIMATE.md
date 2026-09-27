---
share_link: https://share.note.sx/pmhyiooj#4HlhyerruT/lkAc1JoV7C0T3+9SAulRVb4ipRBN68PU
share_updated: 2026-09-20T14:10:22+05:30
---
# Microclimate Zoning AI — Interview Prep Guide
> **Repo:** [ScottHallchico/Micro-Climate-Zoning-AI](https://github.com/ScottHallchico/Micro-Climate-Zoning-AI) • **Year:** 2026
> **Read this 3 times.** Everything below is grounded in the *actual README/phases* of your repo, so you can survive follow-up questions. Section 5 teaches every concept from zero — read it even if you think you know it. The "Stretch" section at the end tells you which claims are safe and which will get you burned.

---

## 1. The 30-Second Elevator Pitch (memorize this)
> "Running a proper wind simulation for a city neighborhood takes a CFD solver about an hour per scenario — you can't do that for all of New York. I worked on an AI surrogate that predicts the same wind fields in ~20 seconds — a **180× speedup**. The pipeline: we clustered NYC buildings into **11 urban morphology archetypes**, ran **180 verified OpenFOAM simulations** to create training data, and trained a **hybrid Graph Attention Network + Physics-Informed Neural Network** on 60,000 CFD field points. The key result: when we removed the physics term from the loss, the model failed to generalize — the physics is what makes it work."

## 2. The 2-Minute Version (use when they say "tell me about this project")
> "The problem: urban wind flow matters for pedestrian safety, ventilation, and building placement — but Computational Fluid Dynamics is too expensive to run city-wide. Each simulation of one neighborhood takes ~3,600 seconds on real solvers.
>
> **The pipeline had three big stages.** First, data: we fused six NYC datasets — building footprints (MapPLUTO), 3D building geometry, roads, the Tree Census, ERA5 hourly climate data, and Landsat/Sentinel-2 satellite imagery — into one enriched dataset of every building in NYC. Second, we clustered the city into **11 urban archetypes** — like 'dense mid-rise residential' or 'sparse high-rise commercial' — so instead of simulating every block, we simulate 11 representative neighborhoods. For each archetype we generated STL geometry and ran the full OpenFOAM pipeline: blockMesh for the background mesh, snappyHexMesh to refine around buildings, checkMesh to validate quality, and simpleFoam — a steady-state RANS solver — for the physics. That produced **180 verified CFD simulations**.
>
> Third, the ML. We tried tabular models first — XGBoost, LightGBM — and they failed badly on unseen archetypes (R² went negative), because flat features can't encode spatial blockage. Then Graph Neural Networks — representing buildings as nodes with edges — did much better, and we found and fixed a huge coordinate-system bug along the way. But even GNNs couldn't extrapolate to unseen archetypes, because a 2D graph can't encode 3D wind physics. The winner was a **hybrid: a GAT encoder that learns the urban topology, feeding a PINN decoder trained with Navier-Stokes residual losses** — mass conservation plus momentum. The decisive experiment was the physics-weight sweep: with λ=0 the model failed on unseen archetypes; with λ=0.1 it generalized. That proved the physics constraints — not more data — were responsible for generalization.
>
> Final numbers: perfect archetype ranking (Spearman 1.0), 180× speedup, and a 0.13 MB model. It's research-stage — the FastAPI/React dashboard is the next phase."

## 3. One-Line "What did YOU do?" Answer
> "I worked across the ML core — the archetype clustering inputs, the surrogate model iterations, and the hybrid GAT-PINN with the physics-loss design and the λ sweep. The CFD simulation pipeline was a team effort; I can walk through how it works end to end."

*(It was a team project — see §10 before claiming anything specific.)*

---

## 4. Architecture Explained (know this cold)

### The Full Pipeline
```
 SIX RAW DATA SOURCES                THE ML LADDER (each rung fixed the previous failure)
┌──────────────────────────┐
│ NYC MapPLUTO (footprints)│        Tabular (RF/XGBoost/LightGBM)
│ Building GeoJSON (3D)    │             │  fails LOAO (R² ≈ -8): no spatial blockage
│ Road network             │             ▼
│ Tree Census              │   ──►  Graph Neural Net (GraphSAGE/GAT/GIN)
│ ERA5 climate (hourly)    │             │  great on known archetypes (0.585 → 0.834
│ Landsat 8 + Sentinel-2   │             │  after CRS bug fix), fails LOAO: 2D can't
└────────────┬─────────────┘             │  encode 3D flow
             ▼                           ▼
     ETL + spatial joins          ★ HYBRID GAT-PINN ★
             │                   GAT encoder (urban topology)
             ▼                        + PINN decoder
  11 URBAN ARCHETYPES                + Navier-Stokes residual loss
  (KMeans on morphology)                  │
             │                            ▼
             ▼                   60,000 CFD field points
  STL geometry per archetype     from 130 verified VTK files
             │                        │
             ▼                        ▼
  OPENFOAM per archetype        trained model
  blockMesh → snappyHexMesh     180× faster than CFD
  → checkMesh → simpleFoam      (20s vs 3600s)
             │
             ▼
  180 VERIFIED CFD SIMS → VTK fields (velocity, TKE, pressure, wake)
```

### The Failure Ladder (interview gold — this story shows scientific maturity)
```
Tabular models ──fails──► why? flat features miss spatial blockage
     │
     ▼
GNNs ──────────fails LOAO──► why? 2D graph can't represent 3D flow
     │
     ▼
Hybrid GAT + PINN ──works──► physics residual = inductive bias
                              proof: λ=0 → LOAO fails, λ=0.1 → LOAO works
```
> **Why interviewers love this:** you can narrate a *hypothesis-driven* ML journey — every architecture was replaced for a *diagnosed reason*, not a vibe. Say: *"Each failure told us exactly what representation the next model needed."*

---

## 5. Deep-Dive Cheat Sheets (learn the concepts from zero)

### 5.0 Background: what even is CFD? (they may start here)
- **CFD = Computational Fluid Dynamics.** Air is a fluid. Instead of measuring wind with sensors, we simulate it on a computer: chop the 3D space into millions of tiny boxes ("cells"), then solve the equations of fluid motion in every box, step by step, until the flow settles.
- **Navier–Stokes equations** — the physics. Two parts:
  - **Continuity (mass conservation):** ∇·u = 0 — air isn't created or destroyed; what flows into a box flows out.
  - **Momentum:** force = mass × acceleration, applied to fluid — pressure pushes, friction (viscosity) drags, and inertia carries the flow along.
- **RANS (Reynolds-Averaged Navier–Stokes):** real wind is turbulent — chaotic swirls everywhere. Simulating every swirl (LES) is brutally expensive. RANS *averages* turbulence into statistical quantities (like TKE), making it steady-state and tractable. **simpleFoam** is OpenFOAM's steady-state RANS solver for incompressible flow — incompressible just means "wind speeds are low, air density is effectively constant."
- **Mesh:** the grid of cells. `blockMesh` makes a coarse background grid; `snappyHexMesh` cuts and refines it around the building geometry; `checkMesh` grades quality (max non-orthogonality ≈ 65 is good — it measures how skewed cells are).
- **A surrogate model** = an ML model trained to imitate the simulator. You pay the CFD cost once during training; afterwards, inference is ~20 seconds. This is the whole idea of the project.

### 5.1 Stage 1 — Data Fusion (Phases 1–2)
Six datasets, all for New York City:
| Dataset | What it gives |
|---|---|
| **NYC MapPLUTO** | building footprints, lot sizes, zoning |
| **Building GeoJSON** | 3D building geometry (heights, shapes) |
| **Road network** | streets, connectivity |
| **Tree Census** | location + species of every street tree |
| **ERA5** | hourly historical weather: wind speed/direction, temperature, humidity |
| **Landsat 8 / Sentinel-2** | satellite imagery for surface characteristics |

- The ETL cleaned geometries (repaired invalid polygons), did **spatial joins** (attaching climate/vegetation/road data to each building), and derived morphology features: building density, height statistics, aspect ratios, sky-view-factor proxies.
- Output: `building_climate_features_v3.parquet` — one row per building, fully enriched.
- **Beginner terms:** a *spatial join* is "for each building, find which road is nearest and which climate cell it falls in" — a VLOOKUP by location. *Parquet* is a columnar file format, efficient for big tables.

### 5.2 Stage 2 — Archetype Clustering (Phase 3)
- **Clustering (KMeans, beginner version):** an unsupervised algorithm that groups similar rows. You pick k (here 11); it places k "centroids" in feature space, assigns every building to its nearest centroid, recomputes centroids from those assignments, and repeats until stable. No labels needed.
- We clustered on **urban morphology descriptors** — the shape/texture numbers of neighborhoods. The result: **11 archetypes (0–10)**, each a recognizable pattern — e.g., dense mid-rise residential, sparse high-rise commercial, suburban low-rise.
- **Why 11?** You can't simulate wind for a million buildings. But a city is repetitive: if 40,000 buildings share the same height/density/geometry signature, one good simulation represents them all. 11 = enough variety to cover NYC's typologies, few enough to actually run CFD.
- Outputs: `archetype_map.parquet` (building → archetype), `archetype_metadata.json`.
- **Honest framing:** k=11 was a pragmatic choice balancing coverage against compute; each cluster is a *representative*, not a stereotype of every building in it.

### 5.3 Stage 3 — The CFD Pipeline (Phases 4A–4.6)
Per archetype:
```
STL geometry files          OpenFOAM dictionaries         run & extract
buildings.stl               blockMeshDict                 blockMesh
terrain.stl        ──►      snappyHexMeshDict    ──►      snappyHexMesh
trees.stl                   fvSchemes / fvSolution        checkMesh
canopies.stl                controlDict                   simpleFoam
                                                          foamToVTK
```
- **STL** = a 3D geometry file format (triangles describing surfaces).
- **The domain-explosion bug (Phase 4A):** Archetype 3 had a 299 m building. OpenFOAM sizes the simulation domain relative to the tallest building → domain ballooned to 4.5 km → **5.3 billion cells** — impossible. **Fix:** cap the reference height, `H_ref = min(Hmax, 150m)`. *Why this matters as a story:* it shows you understand that CFD setup is a chain of derived decisions, and one input can silently break everything.
- **Validation runs:** Archetype 09 meshed to 2.6M cells with max non-orthogonality ≈ 65 (excellent); Archetype 06 (291 buildings, 96 trees) ran the full pipeline end to end.
- **Dataset growth:** 4 archetypes × 4 wind directions = 16 runs → expanded to **180 verified simulations** (`verified_cfd_dataset_v3.parquet`). Each row carries `simulation_id`, `case_path`, `vtk_path` — **full traceability to a real OpenFOAM run.**

### 5.4 The Integrity Saga (mention only if asked — but know it cold)
Your README openly documents that two phases were **invalidated by audit**:
- **Phase 5A:** tried to expand 16 → 768 runs with synthetic equations like `wake_fraction = density * 0.8` — labels not derived from CFD at all. Audit caught: deterministic equations, recycled VTKs, no traceability. **INVALIDATED.**
- **Phase 5A-R:** an active-learning framework (Latin Hypercube Sampling, Gaussian-Process uncertainty, Expected Improvement) — sound design, but the CFD execution was still mocked. **INVALIDATED.**
- **Phase 6B:** claimed hybrid results (velocity R² 0.88) with no models, no checkpoints, hardcoded metrics. **INVALIDATED.**
- **The honest rebuild:** Phase 5A-R2 produced 50 genuinely traced sims (→ 180 in 5C), and Phase 6R rebuilt the GNN honestly — 1 epoch of training with terrible performance, *but genuine*.
- **How to talk about it:** *"The project had an audit process that caught fabricated results, and the team rebuilt those phases from scratch with per-row traceability. I can explain exactly how the verified dataset is traceable to OpenFOAM case directories."* If you contributed to catching/rebuilding it, that's a **scientific-rigor** story. Do NOT claim credit for the verified phases if you didn't work on them — and do NOT quote metrics that came from invalidated phases.

### 5.5 Rung 1 — Tabular Surrogates and why they failed (Phase 5B)
- Models: Random Forest, **XGBoost**, **LightGBM** (gradient-boosted trees — many small decision trees added sequentially, each correcting the previous ones' errors).
- Targets: mean velocity, **TKE** (turbulence kinetic energy — intensity of velocity fluctuations), **wake fraction** (how much wind speed drops behind an obstacle), pressure.
- **Result:** great *interpolation* (predicting inside the archetype shapes it trained on), catastrophic *extrapolation*: **Leave-One-Archetype-Out (LOAO) wake R² ≈ −8.**
- **Two beginner terms you must define:**
  - **R²:** 1.0 = perfect prediction, 0 = no better than predicting the mean, **negative = worse than just predicting the mean.** R² = −8 means the model was confidently, creatively wrong.
  - **LOAO (Leave-One-Archetype-Out):** hold out one entire archetype, train on the other 10, test on the held-out one. It's cross-validation designed to test **generalization to unseen urban geometry** — exactly the skill a city-scale model needs.
- **Why they failed (the sentence to memorize):** *"Tabular feature vectors can't encode spatial blockage — the fact that an upstream building physically shadows the buildings behind it. Blockage is a geometric, topological property, and flat feature lists throw the geometry away."*

### 5.6 Rung 2 — Graph Neural Networks (Phases 6A–6R.4)
- **The idea:** represent the neighborhood as a **graph** — each building is a **node** carrying its features (height, volume…), edges connect nearby buildings. Now spatial relationships are *in the data structure*, not lost.
- **GNN (beginner version):** every node updates its own embedding by mixing in its neighbors' embeddings, layer by layer — so after a few layers, each building "knows" about its block. **GAT (Graph Attention Network)** adds *attention*: the model learns **weights** for how much each neighbor matters. In this project the attention ends up concentrated on **upstream buildings** — exactly the ones that block wind. That's a beautiful, quotable detail.
- Tested GraphSAGE, GAT, GIN (all in **PyTorch Geometric**). Wake LOAO jumped to **≈ 0.585** — and audit confirmed it was real (edge ablation: destroy edges → 0.042; no edges → −0.89; so the *graph structure* was genuinely doing the work).
- **The catastrophic bug (Phase 6R.2) — your best debugging story:**
  - All graphs were built in **EPSG:4326** — geographic coordinates, i.e., latitude/longitude in **degrees**.
  - A "500 m" distance threshold was interpreted as **500 degrees** — essentially the whole planet.
  - Result: every building connected to every other building. 851 buildings → 723,350 edges → 13.5 GB memory → **SIGKILL (OOM)**.
  - **Fix:** reproject to **EPSG:32618** (UTM Zone 18N — a *projected* coordinate system measured in **meters**), plus feature normalization and wind-direction-aware edges.
  - Result: memory 13.5 GB → **1.08 GB**, wake specialist R² → **0.834**.
  - **Beginner terms:** a *CRS (coordinate reference system)* defines how coordinates map to Earth. EPSG:4326 = angles on a globe (degrees); UTM = flattened local grid (meters). Distance math is only meaningful in meters.
- **Why GNNs still failed LOAO (Phase 6R.4):** after 300 epochs, extrapolation to unseen archetypes never improved. **The 2D building-footprint graph is a representation bottleneck: wind is 3D** — vertical profiles above rooftops, turbulence structure, pressure differences between tall and short buildings — and a flat graph can't hold that. No amount of training fixes a representation that lacks the physics.
- > Say this: *"GNNs got us from 'can't model neighbors at all' to 'models local interactions well.' What they couldn't do was invent 3D flow behavior they'd never seen. That's a physics problem, not a data-size problem — which pointed straight at PINNs."*

### 5.7 Rung 3 — The Hybrid GAT-PINN (Phase 7A) — the winning architecture
```
        building graph (nodes = buildings, features = morphology)
                            │
                   ┌────────▼────────┐
                   │  GAT ENCODER    │  learns which neighbors matter
                   │  (attention)    │  → graph-level embedding of urban topology
                   └────────┬────────┘
                            │
                   ┌────────▼────────┐
                   │  PINN DECODER   │  predicts velocity field, TKE,
                   │                 │  wake fraction, pressure
                   └────────┬────────┘
                            │
        Loss = Data Loss  +  λ × Physics Loss (Navier–Stokes residuals)
                              • continuity: ∇·u = 0
                              • momentum (steady, incompressible)
```
- **What is a PINN (Physics-Informed Neural Network), from zero?** A normal network learns only from data. A PINN's loss has **two parts**: (1) match the data, (2) *approximately satisfy the governing physics equations* at training points. The physics part is computed as a **residual** — plug the network's predicted field into the equation; if the equation is satisfied, the residual is 0. Modern frameworks get derivatives of the network **w.r.t. its inputs** via automatic differentiation, so you can compute ∇·u on the predicted field without symbolic math.
- **Analogy:** a student learning from **practice problems** (data) *and* a **textbook** (physics). Even on exam questions never seen in practice (unseen archetypes), the textbook rules out nonsense answers. The physics is an **inductive bias** — prior knowledge that shrinks the hypothesis space.
- **Dataset:** 60,000 CFD field points extracted from 130 verified VTK files.
- **Why hybrid?** The GAT supplies the *urban structure*; the PINN supplies the *flow physics*. Pure GAT failed LOAO; pure PINN lacks graph context. The combination passed.
- **The decisive experiment — the λ physics-weight sweep (Phase 7A.1):**
  - λ = 0 (no physics term): velocity LOAO **< 0** — fails to generalize.
  - λ = 0.1: velocity LOAO **> 0** — generalizes.
  - **Conclusion (memorize):** *"Physics constraints, not more data, are responsible for generalization."* If they ask one ML question, it'll be this experiment.
- **Continuity residual 0.0024:** the predicted flow field nearly satisfies mass conservation — the physics term is genuinely converged, not decorative.
- **Results (Phase 7A.2):**
| Metric | Value |
|---|---|
| Archetype ranking (Spearman / Kendall) | **1.0 / 1.0** (perfect) |
| Wake detection accuracy | 46.7% (honest weakness — say so before they do) |
| OpenFOAM time vs model inference | ~3,600 s vs ~**20 s** → **180×** |
| Model size / memory | 0.13 MB / 1.02 GB |
- **Beginner terms:** *Spearman/Kendall* = rank-correlation metrics — does the model rank archetypes' windiness in the right order? 1.0 = perfect ordering.

### 5.8 What's NOT built (Phase 7B)
FastAPI backend, model registry, React dashboard, 3D NYC map with wind overlays — **planned, not implemented.** Say "research-stage" before anyone assumes there's a product.

---

## 6. Numbers You Can Quote (all from your own repo)
| Claim | Why it's defensible |
|---|---|
| **6 datasets** fused; **11 archetypes**; **180 verified CFD sims** | In the README phases |
| **60,000 field points** from **130 VTKs** | Phase 7A |
| λ=0 fails / λ=0.1 generalizes | Phase 7A.1 — the headline experiment |
| Continuity residual **0.0024** | Phase 7A |
| Spearman/Kendall **1.0** ranking | Phase 7A.2 |
| **180× speedup** (3,600 s → 20 s) | Phase 7A.2 |
| CRS bug: 851 nodes → **723,350 edges** → 13.5 GB OOM → fixed to 1.08 GB | Phase 6R.2 |
| Tabular LOAO wake R² ≈ **−8**; GNN wake LOAO **0.585** → **0.834** after fix | Phases 5B, 6R.2 |
| Mesh quality: 2.6M cells, non-ortho ≈ 65 | Phase 4B |
| Model size **0.13 MB** | Phase 7A.2 |

---

## 7. Expected Interview Questions & Answers

### A. Project / High-Level
**Q: Walk me through what happens for one new neighborhood.**
> "I'd compute its morphology features, assign it to the nearest archetype — or treat it as a new graph directly — then run the trained hybrid model on its building graph. In ~20 seconds I get velocity, TKE, wake fraction, and pressure fields that would take OpenFOAM an hour. The archetype step was for *building the training set*; at inference the graph is what matters."

**Q: Why is this worth doing? Planners can just wait an hour.**
> "One scenario is an hour — but zoning decisions need *thousands*: every wind direction, every development option, every season. At an hour each, interactive exploration is impossible. A 180× surrogate turns wind from a batch analysis into a decision tool — check pedestrian-level wind comfort while still choosing between building massing options."

**Q: What was YOUR hardest technical problem?**
> "Diagnosing why models failed on unseen archetypes. Tabular failed → blockage isn't in flat features. GNNs fixed local structure but still failed LOAO → a 2D graph can't carry 3D flow. Each failure was a measurement that pointed to the missing representation. The λ sweep then isolated the fix: physics constraints in the loss. Learning to read failure modes as information, not bad luck, was the real lesson."

**Q: What would you improve?**
> "Three things. One — build Phase 7B: the FastAPI + React deployment, since the model is validated but not usable by non-researchers. Two — wake detection is 46.7%; wakes are the hardest target, so I'd add higher-fidelity wake-region sampling in training and a dedicated wake head. Three — move from RANS-averaged physics residuals toward richer constraints, and eventually validate against real anemometer data rather than simulation-only."

### B. ML / Physics
**Q: Explain a PINN like I'm five.**
> "Normally a neural network only learns from examples. A PINN also gets told the rules of physics — 'mass can't appear out of nowhere' — and is penalized whenever its predictions break the rules. So even where it has no examples, it can't predict anything unphysical."

**Q: Why Stokes/simplified Navier–Stokes residuals, not the full equations?**
> "The residuals we use are steady-state, incompressible — continuity plus simplified momentum. Full compressible Navier–Stokes embedded stably in a loss is much harder and unnecessary at urban wind speeds. Simplified residuals were the right physics-to-stability trade-off. (If they push on 'Stokes vs Navier–Stokes': creeping-flow Stokes drops inertia entirely; we keep a simplified momentum form — be careful not to overclaim 'Stokes flow' specifically.)"

**Q: Why is KMeans the right clustering here?**
> "We needed unsupervised grouping over continuous morphology features, with a controllable k. KMeans is fast, scalable to a million buildings, and the resulting archetypes are interpretable. Its weakness — spherical clusters — is acceptable because we mostly need *representative* neighborhoods, not exact cluster boundaries. I'd validate k with silhouette/elbow analysis; 11 balanced typology coverage against CFD budget."

**Q: How do you know the GNN wasn't cheating?**
> "We ablated. Destroy the edges: R² collapses 0.585 → 0.042. Remove edges entirely: −0.89. And the attention maps follow upstream buildings — physically correct. The structure was doing real work, not memorizing."

**Q: Why did attention matter? What is attention, simply?**
> "In a GAT, when a node updates itself, it doesn't treat all neighbors equally — it learns weights, an 'attention score' per neighbor. Here the model learned to listen mostly to buildings upwind, which is exactly the physics of blocking flow. It's the model discovering fluid-dynamics intuition from data."

**Q: How would you evaluate this system properly?**
> "LOAO for generalization, held-out field-point RMSE for local accuracy, rank correlation for archetype ordering, continuity residual for physics plausibility — and ultimately, comparison against real wind measurements, which is the missing piece."

### C. Debugging / Failure Stories
**Q: Tell me about the worst bug.**
> "The coordinate-system bug. We built graphs in EPSG:4326 — lat/long in degrees — so a 500-*meter* threshold became 500 *degrees*. Every building was neighbors with every other building: 851 nodes, 723,350 edges, 13.5 GB, OOM-killed. The fix was reprojecting to UTM 33N-zone meters — EPSG:32618 — plus normalization and wind-aware edges. Memory dropped to 1.08 GB and wake R² jumped to 0.834. Lesson: in geospatial ML, the coordinate reference system is part of your model."

**Q: Tell me about a time integrity was tested.**
> "The project had phases invalidated by internal audit — synthetic 'CFD' labels that were just equations, and claimed results with no checkpoints behind them. The rebuild enforced per-row traceability: every training row points to a simulation ID, a case directory, and a VTK file. It cost weeks, but now every metric in the README is defensible. I'd rather have three real numbers than thirty fabricated ones."

### D. Tricky / Curveball
**Q: Why not just simulate everything?**
> "Cost. Interactive design exploration needs seconds, not hours. Surrogates are standard practice in engineering for exactly this reason."

**Q: Is this just curve-fitting?**
> "A pure data-driven model is — and ours failed exactly like one when λ=0. The physics residual is what makes it more: the model's outputs must be *consistent with conservation laws it was never shown examples of*. That's the difference between memorizing answers and learning the rules."

**Q: Could this work in another city?**
> "The method transfers — archetypes and graph+PINN are city-agnostic. The *trained model* doesn't: NYC's archetype distribution is baked in. You'd re-cluster and re-simulate for a new city, which is exactly what the pipeline automates."

**Q: Did you run the CFD yourself?** *(honesty test)*
> "The CFD pipeline was a team effort. My depth is on the ML side — the surrogate iterations and the physics-loss design — but I can walk through blockMesh → snappyHexMesh → checkMesh → simpleFoam and explain what each does and why the mesh-quality numbers mattered."

---

## 8. Live-Demo Narrative (if they open the repo)
Walk the README phases in this order:
1. **Phase 3** — "Eleven archetypes; this is how a million buildings became eleven simulations."
2. **Phase 4C** — "One archetype's full OpenFOAM validation run — mesh stats and solver logs."
3. **Phase 5C** — "The verified dataset: 180 rows, each traceable to a real case directory."
4. **Phase 6R.2** — "The CRS bug and the fix — my favorite debugging story."
5. **Phase 7A.1** — "The λ sweep. This table is the paper trail for the paper's worth of the project: physics causes generalization."

## 9. Red Flags to Avoid
- Don't say "I built the CFD infrastructure" unless you did — say "our team ran it; I can explain it."
- Don't claim deployed status — Phase 7B (API/dashboard) is not built. Say "research-stage, deployment planned."
- Don't quote numbers from invalidated phases (5A, 5A-R, 6B) — only the verified lineage (4.5–4.6, 5A-R2, 5C, 6R, 7A).
- Don't say "full Navier–Stokes PINN" — say "steady-state, incompressible residuals."
- Don't hide the integrity saga if asked directly — the *audit catching it* is the strength, not the fabrication.
- Don't confuse weather *forecasting* (ERA5 is historical reanalysis — input data) with wind *simulation* (the output being modeled).

## 10. The "Stretch" Section (claims ranked by risk)
> **Rule of survival:** never say anything you can't survive **two follow-up questions** on.

### Low risk — say freely
- "The model predicts wind fields 180× faster than CFD." (In the README.)
- "The λ sweep proved physics drives generalization." (Headline experiment.)
- "We caught and fixed a coordinate-system bug that silently connected every building to every other." (Great story, fully documented.)
- "It's a research-stage project; deployment is the next phase." (Honest and verified.)
- "LOAO was our core validation — hold out a whole archetype, test extrapolation." (You can define it cold now.)

### Medium risk — phrase carefully
- **Your role.** Safe: *"I worked across the ML iterations — tabular baselines, GNNs, and the hybrid GAT-PINN design — and drove the physics-loss direction. CFD execution was shared."* Only claim what you can whiteboard (§4–§5).
- **"I chose the 11 archetypes."** Say: *"We settled on 11 after trading typology coverage against CFD budget"* — defensible without owning the whole decision.
- **"I audited the dataset."** Say: *"The project had an audit process; the verified dataset has per-row traceability"* — true without claiming a role you may not have had.

### High risk — DO NOT say
- "I wrote the OpenFOAM meshes/solvers myself" — one question about snappyHexMeshDict parameters and you're exposed.
- "Deployed with FastAPI and React" — Phase 7B doesn't exist yet.
- "LES-grade turbulence accuracy" — it's RANS-averaged.
- "Wake detection is highly accurate" — it's 46.7%; volunteer that *before* they find it.
- "State-of-the-art PINN" — reviewers can compare against actual PINN literature; stay modest.

### The Golden Escape Hatch (memorize)
> *"Good question — in the current version we did X because of compute/time constraints; the v2 approach would be Y, and we considered Z but chose X because [reason from §5]."*

## 11. Questions YOU Ask Them (looks senior)
1. "Do you use physics-informed or hybrid modeling anywhere — and how do you validate against real measurements?"
2. "How does the team separate 'model looks good' from 'model generalizes' — what's your held-out regime?"
3. "When a model fails silently in production, what's your debugging and audit process?"

## 12. One-Page Memorization Card (screenshot this)
```
PITCH:  AI surrogate for urban wind • replaces 1-hour CFD with 20s inference
        • 11 NYC archetypes → 180 verified OpenFOAM sims → hybrid GAT+PINN

LADDER: tabular (LOAO R² −8: no spatial blockage)
        → GNN (0.585→0.834 after CRS bug fix; still fails LOAO: 2D ≠ 3D flow)
        → hybrid GAT-PINN (physics residual = inductive bias) ✅

PROOF:  λ=0 → LOAO fails;  λ=0.1 → LOAO works  = "physics causes
        generalization"  •  continuity residual 0.0024  •  ranks 1.0

STATS:  6 datasets • 11 archetypes • 180 verified sims • 60k field pts
        • 180× speedup • 0.13 MB model • Spearman 1.0 • wake 46.7% (own it)

BUG:    EPSG:4326 (degrees) → 500m became 500° → 851 nodes, 723k edges,
        13.5 GB OOM → reproject EPSG:32618 (meters) → 1.08 GB, R² 0.834

WEAK:   research-stage (no API/UI yet) • wake 46.7% • sim-validated, not
        sensor-validated • RANS, not LES

RULE:   "leveraged OpenFOAM" not "built CFD" • every claim traceable to
        a verified phase • failures = representation diagnostics
```

Good luck — you know the ladder now: **tabular → GNN → physics.**
