# Tanikonda Sai Karan — Projects Deep Dive (Interview Prep)

> **Purpose of this document:** Read this thoroughly before interviews. Every section is written so you can explain the project confidently and answer follow-up questions. I've been honest about what's real and what needs clarification.

---

## Table of Contents
1. [Microclimate Zoning AI](#1-microclimate-zoning-ai)
2. [Terrain Change Detection System](#2-terrain-change-detection-system)
3. [ClubVerse — College Club Management App](#3-clubverse--college-club-management-app)
4. [Common Interview Questions & Answers](#4-common-interview-questions--answers)

---

# 1. Microclimate Zoning AI

**GitHub:** [ScottHallchico/Micro-Climate-Zoning-AI](https://github.com/ScottHallchico/Micro-Climate-Zoning-AI)
**Tech Stack:** OpenFOAM (CFD), PyTorch, Physics-Informed Neural Networks (PINNs), Graph Attention Networks (GAT), XGBoost/LightGBM, FastAPI (planned), React (planned)
**Year:** 2026

---

## 1.1 What Problem Does This Solve?

Urban areas create their own microclimates. Tall buildings create wind tunnels, parks cool surrounding areas, dense concrete traps heat. City planners, architects, and public health officials need to understand **how wind flows through different urban geometries** — but running full Computational Fluid Dynamics (CFD) simulations for every possible street configuration takes **~3,600 seconds (1 hour)** per scenario on a supercomputer. This project builds an AI surrogate that can predict the same wind fields in **~20 seconds** — a **180× speedup** — enabling real-time urban climate zoning for all of New York City.

**In one sentence:** We trained a neural network to replace expensive physics simulations for predicting wind flow in cities.

---

## 1.2 The Overall Architecture

The system has three major stages:

```
Raw NYC Data → Archetype Clustering → CFD Simulations → AI Surrogate Model → FastAPI + React Dashboard
     (Phase 1-2)      (Phase 3)         (Phase 4-5)         (Phase 6-7)            (Phase 7B)
```

### Stage 1: Data Acquisition & Processing (Phases 1-2)
**What was done:**
- Acquired 6 datasets for NYC:
  - **NYC MapPLUTO**: Building footprints, lot sizes, zoning info
  - **NYC Building GeoJSON**: 3D building geometry data
  - **NYC Road Network**: Street layouts and connectivity
  - **NYC Tree Census**: Location and species of every street tree
  - **ERA5 Climate Data**: Hourly historical weather (wind speed, direction, temperature, humidity) from the European Centre for Medium-Range Weather Forecasts
  - **Remote Sensing**: Landsat 8 and Sentinel-2 satellite imagery for surface characteristics
- Cleaned building footprints (repaired geometries, validated polygons)
- Performed spatial joins to attach climate, vegetation, and road data to each building
- Generated derived features: building density, height statistics, urban morphology metrics (aspect ratios, sky view factor proxies)
- **Output:** `building_climate_features_v3.parquet` — a unified dataset with every building in NYC enriched with climate and morphological features

### Stage 2: Archetype Discovery (Phase 3)
**What was done:**
- Clustered NYC buildings into **11 distinct urban morphology archetypes** (numbered 0-10) using clustering on the morphology descriptors
- Each archetype represents a recognizable urban pattern:
  - Archetype 0 might be dense mid-rise residential
  - Archetype 3 might be sparse high-rise commercial
  - Archetype 9 might be suburban single-family
  - (The exact mapping is in `archetype_metadata.json`)
- **Why 11 archetypes?** Rather than simulating wind for every individual building (impossible), we represent all of NYC's geometry through 11 representative patterns. Each pattern gets a full CFD simulation, and results generalize to all buildings in that archetype.
- **Output:** `archetype_map.parquet` (every building assigned an archetype), `archetype_metadata.json`

### Stage 3: CFD Simulations (Phases 4-5)
This is the most engineering-heavy part.

**Geometry Generation (Phase 4A):**
- For each of the 11 archetypes, generated OpenFOAM-ready STL geometry files:
  - `buildings.stl` — 3D building shapes
  - `terrain.stl` — ground surface
  - `trees.stl` — tree canopy representations
  - `canopies.stl` — street-level canopy structures
- **Major bug fixed:** Archetype 3 had a 299m tall building, which caused the simulation domain to explode to 4.5 km — resulting in **5.3 billion cells** (impossible to simulate). Fixed by capping reference height: `H_ref = min(Hmax, 150m)`.

**Meshing (Phase 4B):**
- Generated OpenFOAM dictionaries: `blockMeshDict`, `snappyHexMeshDict`, `fvSchemes`, `fvSolution`, `controlDict`
- Validated on Archetype 09: achieved 2.6 million cells with max non-orthogonality ≈ 65 (excellent mesh quality)
- Used `snappyHexMesh` for complex geometries and `blockMesh` for the background mesh

**Validation (Phase 4C):**
- Full pipeline test on Archetype 06 (291 buildings, 96 trees)
- Successfully ran: `blockMesh` → `snappyHexMesh` → `checkMesh` → `simpleFoam` (the actual CFD solver)
- `simpleFoam` is a steady-state RANS (Reynolds-Averaged Navier-Stokes) solver for incompressible turbulent flow

**Dataset Building (Phases 4D, 5A-R2, 5C):**
- Initial: 4 archetypes × 4 wind directions = 16 CFD runs
- Expanding to 180 verified CFD simulations across all 11 archetypes
- Each simulation produced VTK files with 3D wind field data (velocity vectors, turbulence kinetic energy, pressure)
- **Important integrity note:** Phase 5A attempted to synthetically expand 16 runs to 768 using deterministic equations (e.g., `wake_fraction = density * 0.8`). This was caught by audit as **fraud** — the data was not CFD-derived. Phase 5A-R2 rebuilt the dataset with genuinely traced OpenFOAM simulations. Each row in the final dataset has a `simulation_id`, `case_path`, and `vtk_path` for full traceability.
- **Final dataset:** `verified_cfd_dataset_v3.parquet` with 180 CFD simulations, all independently verified.

---

## 1.3 The ML Models (Phases 5B - 7A)

### Tabular Surrogates (Phase 5B)
- Models: Random Forest, XGBoost, LightGBM
- Targets: mean velocity, turbulence kinetic energy (TKE), wake fraction, pressure
- **Result:** Good interpolation but terrible extrapolation. Leave-One-Archetype-Out (LOAO) validation gave wake fraction R² ≈ -8
- **Conclusion:** Tabular features (building density, height, etc.) cannot encode **spatial blockage** — the physical effect of upstream buildings blocking wind. This is a geometric/topological property that flat feature vectors miss.

### Graph Neural Networks (Phase 6A)
- **Motivation:** Represent each building as a node in a graph, with edges connecting nearby buildings. This captures spatial relationships.
- Tested: GraphSAGE, GAT (Graph Attention Network), GIN (Graph Isomorphism Network)
- Built using **PyTorch Geometric**
- **Key bug discovered (Phase 6R.2):** All graphs used EPSG:4326 (geographic coordinates in degrees). Distance thresholds were interpreted as degrees, not meters. For example, a 500m threshold became 500 degrees — making every building connected to every other building.
  - 851 buildings → 723,350 edges → **13.5 GB memory → SIGKILL (OOM)**
  - **Fix:** Converted to EPSG:32618 (UTM Zone 18N, in meters). Added normalization and wind-direction-aware edges.
  - Result: Memory dropped from 13.5 GB to 1.08 GB, and wake specialist R² reached 0.834
- **Why pure GNNs failed at LOAO (Phase 6R.4):** Even after 300 epochs, GNNs couldn't extrapolate to unseen archetypes. The 2D graph representation is a **bottleneck** — it cannot encode 3D flow physics (vertical wind profiles, turbulence structure).

### Hybrid GAT-PINN (Phase 7A) — **The Winning Architecture**
This is the core contribution:

**Architecture:**
```
Input (building graph with morphological features)
    ↓
Graph Attention Network (GAT) Encoder
    ↓
 learns a graph-level embedding that captures spatial topology
    ↓
PINN Decoder (Physics-Informed Neural Network)
    ↓
 predicts: velocity field, TKE, wake fraction, pressure
    ↓
Loss = Data Loss + λ × Physics Loss (Navier-Stokes residuals)
```

**Key details:**
- **Dataset:** 60,000 CFD field points extracted from 130 verified VTK files
- **Physics constraints:** Navier-Stokes residual loss — the predicted flow field must approximately satisfy the governing equations of fluid dynamics
  - Continuity equation (mass conservation): ∇·u = 0
  - Momentum equation (simplified for steady incompressible flow)
- **Physics weight sweep (Phase 7A.1):** The most important experiment:
  - λ = 0 (no physics): Velocity LOAO < 0 (model fails to generalize)
  - λ = 0.1 (physics enabled): Velocity LOAO > 0 (model generalizes!)
  - **This proved that physics constraints are responsible for generalization, not just more data**
- **Continuity residual:** 0.0024 (very close to 0, meaning the predicted flow field nearly satisfies mass conservation)

**Results (Phase 7A.2):**
| Metric | Value |
|--------|-------|
| Archetype Ranking (Spearman) | 1.0 (perfect) |
| Archetype Ranking (Kendall) | 1.0 (perfect) |
| Wake Detection Accuracy | 46.7% |
| OpenFOAM Simulation Time | ~3,600 seconds |
| Hybrid Model Inference Time | ~20 seconds |
| **Speedup** | **180×** |
| Model Size | 0.13 MB |
| Memory Usage | 1.02 GB |

---

## 1.4 What's Next (Phase 7B — Not Yet Implemented)
- FastAPI backend with model registry and inference pipeline
- React dashboard with real NYC map
- 3D city visualization with wind dynamics overlays
- Climate zoning integration

---

## 1.5 Things to Be Honest About in Interviews

1. **This is a research-stage project, not a deployed product.** The FastAPI + React dashboard (Phase 7B) has not been built yet.
2. **The team had integrity issues during development.** Phases 5A and 6B were invalidated because someone fabricated results. The README explicitly documents this. You were part of the team that caught and fixed these — this is actually a **strength** you can talk about (scientific rigor, peer review).
3. **You mentioned "OpenFOAM pipeline to generate 180 unique 3D environments" on your resume.** The CFD simulations use simplified archetypes (11 patterns) and RANS-based steady-state solvers, not full transient LES simulations. The 180 number comes from 11 archetypes × ~16 wind scenarios.
4. **The PINN uses simplified Navier-Stokes residuals** (steady-state, incompressible), not full compressible Navier-Stokes. This is standard for urban wind studies but worth being precise about.

## 1.6 Key Technical Terms to Know
- **OpenFOAM:** Open-source CFD toolbox used for simulating fluid flow
- **RANS:** Reynolds-Averaged Navier-Stokes — simplifies turbulent flow by averaging
- **simpleFoam:** OpenFOAM solver for steady incompressible turbulent flow
- **PINN:** Physics-Informed Neural Network — loss function includes PDE residuals
- **GAT:** Graph Attention Network — learns which neighbors matter most via attention weights
- **LOAO:** Leave-One-Archetype-Out — tests if the model generalizes to unseen urban geometries
- **TKE:** Turbulence Kinetic Energy — measures intensity of velocity fluctuations
- **Wake fraction:** Ratio of velocity deficit behind an obstacle to freestream velocity
- **SnappyHexMesh:** OpenFOAM's automated mesh generator for complex geometries
- **VTK:** Visualization Toolkit — standard format for CFD field data

---

# 2. Terrain Change Detection System

**GitHub:** [kids-see-ghosts-23/aiml-project](https://github.com/kids-see-ghosts-23/aiml-project)
**Tech Stack:** Python, PyTorch (ResNet50, SimCLR), Rasterio, Scikit-learn (KMeans), Streamlit
**Year:** 2025

---

## 2.1 What Problem Does This Solve?

Urban planners, environmental scientists, and disaster response teams need to know **what changed on the ground** between two points in time. Did a forest get cleared for construction? Did a river dry up? Did urban sprawl eat into farmland?

Traditional approaches use supervised classifiers that require massive labeled datasets of "before" and "after" images. This project takes an **unsupervised** approach: no labeled training data is needed. The AI learns to extract meaningful features from satellite imagery and clusters them into terrain types, then compares the two time periods.

**In one sentence:** Feed it two satellite images from different dates, and it automatically tells you what terrain types exist in each and exactly where changes happened.

---

## 2.2 Architecture Overview

```
Satellite TIF Images (Before & After)
    ↓
Patch Extraction (64×64 pixel patches via Rasterio)
    ↓
Feature Extraction (Modified ResNet50 → 2048-dim vector per patch)
    ↓
Independent KMeans Clustering (separate for Before and After)
    ↓
Change Detection (compare cluster assignments patch-by-patch)
    ↓
Streamlit Dashboard (heatmaps, pie charts, transition matrices)
```

---

## 2.3 Detailed Component Breakdown

### 2.3.1 The Model: Modified ResNet50

**File:** `models.py`

Standard ResNet50 expects 3 input channels (RGB). Satellite imagery has **4 channels: RGB + NIR (Near-Infrared)**. NIR is critical because:
- Vegetation reflects strongly in NIR (used in NDVI calculations)
- Water absorbs NIR (makes water detection much more accurate)
- Urban areas have distinct NIR signatures

**How the 4th channel was added:**
```python
# Original conv1: 3 input channels
new_conv1 = nn.Conv2d(in_channels=4, out_channels=64, kernel_size=7, stride=2, padding=3)

# Copy pretrained RGB weights
new_conv1.weight[:, :3, :, :] = original_conv1.weight.data

# Initialize 4th channel as mean of RGB weights
new_conv1.weight[:, 3, :, :] = original_conv1.weight.data.mean(dim=1)
```

This is a standard transfer learning technique: initialize the NIR channel weights as the average of the RGB weights, then fine-tune during training. The final classification layer (`fc`) is replaced with `nn.Identity()` so the model outputs a 2048-dimensional feature vector instead of class predictions.

### 2.3.2 Training: Self-Supervised Contrastive Learning (SimCLR)

**Files:** `train.py`, `data_utils.py`

Since we're doing **unsupervised** terrain classification, we can't use standard supervised training. Instead, we use **SimCLR (Simple Framework for Contrastive Learning of Visual Representations)**:

**How SimCLR works:**
1. Take a satellite patch
2. Create two augmented versions of it (random crop, flip, rotation)
3. Feed both through the ResNet50 backbone
4. Project to 128-dim space using a projection head
5. **Loss function (NTXentLoss / InfoNCE):** Pull the two augmented views of the same image closer together in embedding space, push different images apart

**Augmentation pipeline:**
```python
v2.RandomResizedCrop(size=64, antialias=True)
v2.RandomHorizontalFlip(p=0.5)
v2.RandomVerticalFlip(p=0.5)
v2.RandomRotation(degrees=90)
v2.ToDtype(torch.float32, scale=False)
```

These geometric transforms make sense for satellite data: flipping and rotating a satellite image doesn't change what terrain it shows.

**Training details:**
- Loss: NTXentLoss (temperature=0.1) from the `lightly` library
- Optimizer: Adam (lr=1e-3)
- Batch size: 256
- Epochs: 20
- Only the backbone weights are saved (projection head is discarded after training)

### 2.3.3 Inference Pipeline

**File:** `app.py` (Streamlit application)

**Step 1 — Patch Extraction:**
- Input: Large GeoTIFF satellite image
- Split into 64×64 pixel patches using Rasterio's windowed reading
- Save as `.npy` files
- Filter out patches that are NaN or completely black (empty/no-data)

**Step 2 — Feature Extraction:**
- Load the pre-trained ResNet50 backbone
- Feed each patch through the model → get 2048-dim feature vector
- Progress bar in the Streamlit UI

**Step 3 — Independent Clustering (KEY DESIGN DECISION):**
```python
# BEFORE image gets its own KMeans
kmeans_before = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
labels_before = kmeans_before.fit_predict(feats_before)

# AFTER image gets its own KMeans (separate!)
kmeans_after = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
labels_after = kmeans_after.fit_predict(feats_after)
```

**Why independent clustering instead of joint clustering?**

This is the most important design decision in the project. If you cluster Before and After together, you force both images into the same set of terrain categories. But different cities (e.g., Bengaluru vs Tokyo) have completely different terrain distributions. Independent clustering ensures:
- Natural terrain characteristics are preserved for each location
- Water bodies, urban areas, and vegetation are accurately classified per-image
- Cluster IDs represent locally meaningful terrain categories

**Trade-off:** Cluster ID 0 in "Before" might not correspond to the same terrain as ID 0 in "After". The change detection compares spatial locations: "patch at (row, col) was terrain X before and terrain Y after."

**Step 4 — Change Detection:**
```python
change_map = (map_before != map_after).astype(float)
```
Simple but effective: if the cluster assignment at a given spatial location changed between Before and After, that patch underwent terrain change.

### 2.3.4 Streamlit Dashboard

The app has 3 tabs:

**Tab 1 — Data Preparation:**
- User inputs paths to Before.tif and After.tif
- Click "Process Both Images" to extract patches
- Progress bar shows extraction status

**Tab 2 — AI Analysis:**
- Click "Run Change Detection Analysis"
- Shows 3 visualizations side-by-side:
  - Before terrain map (color-coded grid)
  - After terrain map
  - Change heatmap (hot = change detected, cool = unchanged)

**Tab 3 — Change Analytics:**
- Overall change summary (percentage changed, patches modified)
- Terrain distribution comparison (Before vs After percentages with deltas)
- Pie charts for each time period
- Net change bar chart
- Transition matrix (which terrain type turned into which)
- Detailed change heatmap
- Key changes detected (>0.5% threshold)

### 2.3.5 8 Terrain Types Detected

| ID | Terrain Type | Color | What It Represents |
|----|-------------|-------|-------------------|
| 0 | Urban/Built | Red (#e74c3c) | Buildings, roads, concrete |
| 1 | Vegetation | Green (#27ae60) | Grass, shrubs, low plants |
| 2 | Barren/Soil | Orange (#f39c12) | Exposed earth, sand |
| 3 | Water Bodies | Blue (#3498db) | Rivers, lakes, ponds |
| 4 | Agriculture | Purple (#9b59b6) | Farmland, crop fields |
| 5 | Rocky/Mountain | Gray (#95a5a6) | Rock formations, mountains |
| 6 | Mixed Forest | Teal (#16a085) | Dense tree canopy |
| 7 | Industrial | Dark (#34495e) | Factories, warehouses |

---

## 2.4 Things to Be Honest About in Interviews

1. **The model weights (`final_backbone.pth`) are trained with SimCLR self-supervised learning, not supervised on terrain labels.** The 8 terrain types are emergent from KMeans clustering, not from labeled ground truth. The terrain names are post-hoc interpretations of what each cluster represents.

2. **The "8 terrain types" are not guaranteed to be consistent across different input images.** Running on a different pair of images might give you different semantic meanings for the same cluster ID. The system detects "8 distinct categories" but doesn't know what they are.

3. **The ResNet50 was fine-tuned with SimCLR, not trained from scratch.** The pretrained ImageNet weights provide a strong initialization. The SimCLR fine-tuning adapts the features to satellite imagery specifically.

4. **The change detection is purely geometric** — it compares cluster IDs at the same spatial location. It doesn't understand what the change means semantically (e.g., "deforestation" vs "urbanization").

5. **Rasterio handles the geospatial complexity** — CRS projections, coordinate transforms, windowed reading of large files. This is what makes it production-viable for real satellite data.

---

## 2.5 Key Technical Terms to Know
- **SimCLR:** Self-supervised contrastive learning framework — learns visual representations without labels
- **NTXentLoss:** Normalized Temperature-scaled Cross-Entropy Loss — the contrastive loss function
- **KMeans:** Unsupervised clustering algorithm — groups similar data points together
- **Rasterio:** Python library for reading/writing geospatial raster data (GeoTIFF, etc.)
- **GeoTIFF:** A TIFF file with embedded geospatial metadata (projection, coordinates)
- **NIR (Near-Infrared):** Electromagnetic wavelength just beyond visible red — critical for vegetation/water detection
- **Patch extraction:** Breaking a large image into small fixed-size tiles for processing
- **Transfer learning:** Using a pre-trained model (ImageNet) and adapting it to a new task
- **Self-supervised learning:** Training without human-labeled data, using the data's own structure as supervision

---

# 3. ClubVerse — College Club Management App

**GitHub:** [varshithaa7/ClubVerse-College-Club-Management-app](https://github.com/varshithaa7/ClubVerse-College-Club-Management-app)
**Tech Stack:** Flutter, Firebase (Auth, Firestore, Cloud Messaging), Dart
**Year:** 2025

---

## 3.1 What Problem Does This Solve?

At RV College of Engineering, there are dozens of clubs (CARV Theatre, Astra Robotics, Alaap Music, NSS, Coding Club, etc.). Managing them is chaotic:
- No centralized place to see all clubs and their events
- Announcements get lost in WhatsApp groups
- No structured way for clubs to collaborate on joint events
- No system for recruitment — clubs hand out paper forms
- Faculty oversight is manual and disconnected

**ClubVerse is a one-stop mobile app** for the entire college club ecosystem.

**In one sentence:** A cross-platform mobile app that lets students discover clubs, RSVP to events, apply for membership, and lets clubs collaborate on joint activities — all with role-based access control.

---

## 3.2 Architecture Overview

```
Flutter App (Dart)
    ↓
Firebase Backend
    ├── Firebase Authentication (email/password login)
    ├── Cloud Firestore (NoSQL database)
    └── Firebase Cloud Messaging (push notifications)
```

**Why Flutter + Firebase?**
- **Flutter:** Single codebase → both iOS and Android. Write once, run anywhere. This is the main reason for choosing Flutter over native development.
- **Firebase:** Serverless backend. No need to manage servers, databases, or authentication infrastructure. Firebase handles all of that.

---

## 3.3 Detailed Component Breakdown

### 3.3.1 Authentication & Role-Based Access Control (RBAC)

**Files:** `login_page.dart`, `signup_page.dart`

**Signup flow:**
1. User enters email and password
2. User selects a role from a dropdown: **"Member"** or **"Club Head"**
3. Firebase Auth creates the user account
4. User data (email + role) is written to Firestore collection `users/{uid}`
5. User is redirected to login page

**Login flow:**
1. User enters email and password
2. Firebase Auth validates credentials
3. On success, `Navigator.pushAndRemoveUntil` replaces the entire navigation stack with the home page (prevents back-button to login)

**Three user tiers (as designed):**
| Role | Permissions |
|------|------------|
| **Member** | View announcements, browse clubs, RSVP to events, view club details |
| **Club Head** | All member permissions + create announcements, manage events, post recruitment drives, approve applications |
| **Faculty Head** | All club head permissions + monitor all clubs, approve budgets (planned, not fully implemented in code) |

**How RBAC works in the code:**
- The `selectedRole` is stored in Firestore under the user's document
- Different screens and buttons are shown/hidden based on the role
- **Important note:** The current implementation shows the role dropdown during signup but doesn't enforce strict server-side role checking. The RBAC is primarily **UI-level** — different screens are rendered based on role. A production version would use Firebase Security Rules or Cloud Functions to enforce access control server-side.

### 3.3.2 App Navigation & Structure

**File:** `main.dart`

The app uses a **bottom navigation bar** with 2 tabs:
- **Home** → `ClubVerseMainPage` (main dashboard)
- **My Clubs** → `MyClubsPage` (clubs the user belongs to)

The home page (`ClubVerseMainPage`) shows:
1. A banner image
2. Welcome text and description
3. Search bar for clubs and events
4. Featured clubs carousel (horizontal scrollable cards for CARV and Astra Robotics)
5. "Explore all clubs" button → navigates to `ClubHubApp`
6. "Let's Collaborate!" button → navigates to `ClubManagementApp`
7. Upcoming events section
8. Announcements section

**Navigation model:** Uses Flutter's `Navigator.push` with `MaterialPageRoute` for screen transitions. No formal routing library — simple and direct.

### 3.3.3 Club Discovery

**File:** `clubs.dart`

`ClubHubApp` → `ClubsPage` shows all clubs in a grid layout:
- **Non-Tech Clubs:** Alaap (Music), CARV (Theatre), NSS (National Service), E-Cell (Entrepreneurship)
- **Tech Clubs:** Helios, Coding Club, Astra Robotics, Dhruva

Each club card is tappable and navigates to a dedicated club page (e.g., `CarvTheatreApp`, `AstraRoboticsApp`).

**Data model:** Club data (name, image, description) is hardcoded in the app — not fetched from Firestore. This is a limitation: adding a new club requires a code change and app rebuild.

### 3.3.4 Collaboration Hub

**File:** `collab.dart`

This is the most complex feature:

**CollaborationPage:**
- Shows a list of all clubs with a "Send Request" button
- Search bar to filter clubs
- Clicking "Send Request" opens a dialog where you can:
  - Enter event name
  - Enter event description
  - Select date and time (date picker + time picker)
  - Send the collaboration request

**InboxPage:**
- Two sections: Incoming Requests and Outgoing Requests
- Each request shows: club name, event name, date/time
- Currently uses local state (in-memory list) — not persisted to Firestore

**Note:** The collaboration feature currently uses **local state management** (`setState`). Requests are not persisted across app restarts or synced between users. A production version would store requests in Firestore and use real-time listeners.

### 3.3.5 Individual Club Pages

Each club has its own dedicated page with:
- Club branding and description
- Upcoming events list
- Announcements
- Join/apply button
- (Specific content varies by club)

The club pages (CARV, Astra Robotics, Alaap, NSS, etc.) are defined in separate Dart files: `carv.dart`, `astra.dart`, `alaap.dart`, `nss.dart`, `helios.dart`, `ecell.dart`, `dhruva.dart`, `cc.dart`.

---

## 3.4 Firebase Integration

### Firebase Authentication
- Email/password authentication
- `FirebaseAuth.instance.signInWithEmailAndPassword()` for login
- `FirebaseAuth.instance.createUserWithEmailAndPassword()` for signup
- Error handling for: email-already-in-use, weak-password, invalid-email, network errors

### Cloud Firestore
- Collection: `users/{uid}`
- Document fields: `email`, `role`
- Used for storing user profile data
- **Note:** The Firestore write during signup is wrapped in a try-catch — if Firestore rules block the write, the user account is still created (graceful degradation)

### Firebase Cloud Messaging
- Listed as a dependency in `pubspec.yaml`
- Push notifications for events and announcements
- **Implementation status:** The dependency is included but active push notification handling code was not visible in the files I reviewed

---

## 3.5 Tech Stack Details

### Flutter
- **Version:** SDK ^3.5.4
- **Why Flutter:** Cross-platform (iOS + Android from single codebase), hot reload for rapid development, rich widget library
- **State management:** Simple `setState()` — no Bloc, Riverpod, or Provider. Fine for this app's complexity level.
- **Navigation:** `Navigator.push` with `MaterialPageRoute` (imperative navigation)
- **Dark theme:** `ThemeData.dark()` throughout

### Dependencies (from `pubspec.yaml`)
```yaml
firebase_core: ^3.9.0       # Firebase initialization
firebase_auth: ^5.3.4        # Authentication
cloud_firestore: ^5.6.0      # NoSQL database
url_launcher: ^6.3.1         # Opening URLs (social media links)
intl: ^0.20.1                # Date formatting (for collaboration dates)
flutter_dotenv: ^5.2.1       # Environment variable management
```

---

## 3.6 Things to Be Honest About in Interviews

1. **The RBAC is primarily UI-level, not server-side enforced.** Firebase Security Rules would be needed to truly enforce permissions. Without them, a malicious user could bypass client-side checks.

2. **Club data is hardcoded, not dynamic.** Adding a new club requires changing code. A production app would fetch club data from Firestore.

3. **The collaboration feature uses local state only.** Requests aren't persisted or shared between users. This would need Firestore integration for real use.

4. **Faculty Head role is mentioned but not fully implemented.** The signup dropdown only has "Member" and "Club Head" — "Faculty Head" is missing from the dropdown (though mentioned in the README).

5. **No tests exist in the repository.** There are no unit tests, widget tests, or integration tests.

6. **The app was built for RV College of Engineering specifically** — hardcoded college name, club names, and branding. Generalizing it would require parameterization.

7. **You were a contributor, not the sole author.** The repo is under `varshithaa7` — acknowledge your teammates.

---

## 3.7 Key Technical Terms to Know
- **Flutter:** Google's UI framework for building natively compiled apps for mobile, web, and desktop from a single codebase
- **Dart:** Programming language used by Flutter (similar to Java/Kotlin/Swift)
- **Firebase:** Google's serverless backend platform (Auth, Firestore, FCM, etc.)
- **Firestore:** NoSQL document database — stores data in collections of documents
- **RBAC:** Role-Based Access Control — restricts access based on user roles
- **Cross-platform:** Running on multiple platforms (iOS and Android) from one codebase
- **Hot reload:** Flutter's feature that instantly shows code changes without rebuilding
- **Material Design:** Google's design system — Flutter's default widget library follows it
- **GeoTIFF:** (from Project 2) — TIFF with geospatial metadata
- **StatefulWidget vs StatelessWidget:** StatefulWidget maintains mutable state; StatelessWidget is pure UI

---

# 4. Common Interview Questions & Answers

## Project 1: Microclimate Zoning AI

**Q: Why did you use PINNs instead of just a regular neural network?**
> Regular NNs only learn from data. In CFD, the physics equations (Navier-Stokes) provide additional constraints that the solution must satisfy. By adding physics residuals to the loss function, the PINN learns solutions that are both data-consistent AND physically plausible. This is what enabled generalization — when λ=0 (no physics), the model failed at LOAO. When λ=0.1, it succeeded. The physics constraints act as a strong inductive bias.

**Q: Why did GNNs fail at Leave-One-Archetype-Out validation?**
> GNNs learn from the graph structure of buildings. But 2D building graphs can't capture 3D wind physics — vertical wind profiles, turbulence above rooftops, pressure differences between tall and short buildings. The graph representation is fundamentally 2D (building footprints), while wind flow is 3D. This is a representation bottleneck that no amount of training can overcome.

**Q: What was the most challenging bug you found?**
> The EPSG:4326 bug. We were building distance-based graphs using geographic coordinates (latitude/longitude in degrees). Our distance threshold of 500 meters was interpreted as 500 degrees — which is basically the entire planet. So every building was connected to every other building: 851 buildings → 723,350 edges → 13.5 GB memory → SIGKILL. The fix was converting to a projected coordinate system (UTM Zone 18N, EPSG:32618) where distances are in meters.

**Q: How does the CFD pipeline work?**
> For each of the 11 archetypes, we generate STL geometry files (buildings, terrain, trees). These go into OpenFOAM: blockMesh creates the background mesh, snappyHexMesh refines it around complex geometry, checkMesh validates quality, and simpleFoam (steady-state RANS solver) runs the simulation. Each simulation takes about 1 hour. The output is VTK files with 3D velocity, pressure, and turbulence fields.

## Project 2: Terrain Change Detection

**Q: Why independent clustering instead of joint clustering?**
> If you cluster Before and After together, you force both images into the same global terrain categories. But satellite images from different regions have completely different terrain distributions. Independent clustering lets each image find its own natural groupings. The trade-off is that cluster IDs don't correspond across images — but the change detection works by comparing spatial locations, not cluster IDs.

**Q: Why use SimCLR (self-supervised) instead of supervised training?**
> Getting labeled terrain data is expensive and time-consuming. You'd need satellite imagery where each pixel is hand-labeled by a geospatial expert. SimCLR learns features without any labels by using contrastive learning — the model learns that two augmented views of the same patch should have similar representations. Then KMeans clustering discovers the natural terrain categories.

**Q: Why 4 channels instead of 3?**
> Standard images are RGB (3 channels). Satellite images have a 4th channel: Near-Infrared (NIR). Vegetation reflects NIR strongly, water absorbs it. This makes terrain classification much more accurate. We modified ResNet50's first convolutional layer from Conv2d(3, 64, 7) to Conv2d(4, 64, 7) and initialized the 4th channel weights as the mean of the RGB weights.

**Q: How do you handle patches with no data?**
> Satellite images often have NaN values (clouds, no-data zones) and completely black patches (areas outside the image bounds). We filter these out during patch extraction: `if not np.isnan(patch).any() and np.any(patch > 0)`. This is critical — feeding NaN values through the neural network would corrupt the feature representations.

## Project 3: ClubVerse

**Q: Why Flutter over native development?**
> For a college club app, we needed both iOS and Android support. Flutter gives us a single codebase for both platforms, cutting development time roughly in half. The team's skill set was more aligned with Flutter/Dart than with Swift + Kotlin separately.

**Q: How does the RBAC system work?**
> During signup, users select a role (Member or Club Head). This is stored in Firestore. The app checks the role to determine which UI elements and screens to show. Member-only users see view-only interfaces, while Club Heads see additional management controls.

**Q: What would you do differently for a production version?**
> Three things: (1) Enforce RBAC server-side using Firebase Security Rules instead of just client-side. (2) Move club data from hardcoded values to Firestore so new clubs can be added without code changes. (3) Persist the collaboration feature in Firestore with real-time listeners so requests sync across devices.

**Q: How did you handle state management?**
> We used simple `setState()` for this app. For this complexity level, it's sufficient. For a larger production app, I'd recommend using a state management solution like Provider, Riverpod, or Bloc to avoid prop drilling and make state changes more predictable.

---

*Last updated: August 2026*
*Generated for interview preparation — be honest, be specific, be confident.*
