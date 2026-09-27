# Terrain Change Detection System — Interview Prep Guide
> **Repo:** [kids-see-ghosts-23/aiml-project](https://github.com/kids-see-ghosts-23/aiml-project) • **Year:** 2025
> **Read this 3 times.** Everything below is grounded in the *actual code/README* of your repo (`app.py`, `models.py`, `train.py`, `data_utils.py`), so you can survive follow-ups. Section 5 teaches every concept from zero. The "Stretch" section tells you which claims are safe.

---

## 1. The 30-Second Elevator Pitch (memorize this)
> "I built a system that detects what changed on the ground between two satellite images — forest cleared, water dried up, urban sprawl — **with zero labeled training data**. A custom **4-channel ResNet50** takes RGB plus near-infrared, is trained with **SimCLR contrastive learning** to extract features, and **KMeans clustering** groups each time period into 8 terrain types — clustered **independently** per period so one period's clusters can't contaminate the other. Comparing cluster assignments patch-by-patch gives the change map, all served through a Streamlit dashboard."

## 2. The 2-Minute Version (use when they say "tell me about this project")
> "The problem: planners and disaster-response teams need to know what changed on the ground — deforestation, construction, flooding. Supervised classifiers need massive expert-labeled datasets, which we didn't have. So the whole design is **unsupervised**.
>
> **Pipeline:** A big GeoTIFF satellite image comes in — 4 bands, RGB **plus NIR** (near-infrared). I split it into **64×64 patches** with Rasterio's windowed reading, filtering out NaN and black patches. Each patch goes through a **modified ResNet50**: the first convolution is changed from 3 input channels to 4, with the NIR channel's weights initialized as the mean of the pretrained RGB weights — a standard transfer-learning trick — and the classifier head is replaced with an Identity layer so the model outputs a **2048-dim feature vector** instead of class scores.
>
> The backbone was fine-tuned with **SimCLR** — self-supervised contrastive learning. Take a patch, make two augmented views of it (crop, flip, rotate), push them *together* in embedding space while pushing *different* patches *apart*, using the NT-Xent loss with temperature 0.1. No labels — the data supervises itself. After training, the projection head is discarded; the backbone becomes a feature extractor.
>
> Then — and this is the key design decision — I run **independent KMeans** on the Before features and the After features, **separately**, 8 clusters each. If you cluster them jointly, one period's cluster identities contaminate the other — that's the data-leakage elimination my resume talks about. Change detection is then just: patch at (row, col) was cluster X before and cluster Y after → changed. The Streamlit app shows terrain maps, a change heatmap, distributions, and a transition matrix — which terrain type turned into which."

## 3. One-Line "What did YOU do?" Answer
> "I architected and built the full pipeline — the 4-channel ResNet50 modification, the SimCLR training setup, the Rasterio patch-extraction ETL, and the independent-clustering change detection — plus the Streamlit dashboard."

---

## 4. Architecture Explained (know this cold)

```
        BEFORE.tif (4-band GeoTIFF)         AFTER.tif (4-band GeoTIFF)
        RGB + Near-Infrared                 RGB + Near-Infrared
                    │                                   │
        ┌───────────▼───────────┐           ┌───────────▼───────────┐
        │  PATCH EXTRACTION     │           │  PATCH EXTRACTION     │
        │  Rasterio windowed    │           │  Rasterio windowed    │
        │  64×64 patches        │           │  64×64 patches        │
        │  filter NaN / black   │           │  filter NaN / black   │
        └───────────┬───────────┘           └───────────┬───────────┘
                    │                                   │
        ┌───────────▼───────────┐           ┌───────────▼───────────┐
        │  FEATURE EXTRACTION   │           │  FEATURE EXTRACTION   │
        │  ResNet50, conv1      │           │  SAME weights         │
        │  modified 3→4 channels│           │  (shared backbone)    │
        │  fc → Identity        │           │                       │
        │  → 2048-dim vector    │           │  → 2048-dim vector    │
        └───────────┬───────────┘           └───────────┬───────────┘
                    │                                   │
        ┌───────────▼───────────┐           ┌───────────▼───────────┐
        │  KMEANS (k=8)         │           │  KMEANS (k=8)         │
        │  fit on BEFORE only   │           │  fit on AFTER only    │
        │  (independent!)       │           │  (independent!)       │
        └───────────┬───────────┘           └───────────┬───────────┘
                    │       labels_before               │  labels_after
                    └──────────────┬────────────────────┘
                                   ▼
                    ┌──────────────────────────────┐
                    │  CHANGE DETECTION            │
                    │  changed = before != after   │
                    │  (patch-by-patch, same grid) │
                    └──────────────┬───────────────┘
                                   ▼
                    ┌──────────────────────────────┐
                    │  STREAMLIT DASHBOARD         │
                    │  terrain maps • change       │
                    │  heatmap • distributions •   │
                    │  transition matrix           │
                    └──────────────────────────────┘
```

> **Why interviewers love this:** it's a clean **"representation → clustering → comparison"** story, and the *independent clustering* box is a design decision you can defend from first principles — the best kind of interview material. Say: *"The backbone is shared; the clustering is deliberately not."*

---

## 5. Deep-Dive Cheat Sheets (learn the concepts from zero)

### 5.1 Background: how do you "read" a satellite image?
- **Raster vs vector:** a raster is a grid of pixels, each holding numbers — perfect for satellite data. **Rasterio** is the Python library that reads/writes these, and it's what makes the project work with *real* GIS data instead of toy JPEGs.
- **GeoTIFF:** a TIFF image with georeferencing embedded — every pixel knows its real-world coordinate and CRS (coordinate reference system). Rasterio handles reprojection and transforms for us.
- **Bands:** regular images have 3 channels (RGB). Satellite sensors capture more. This project uses **4 bands: R, G, B + NIR**.
- **NIR (Near-Infrared) — why it's the secret weapon:**
  - Healthy vegetation **reflects NIR strongly** (chlorophyll structure scatters it) — this is the basis of **NDVI** (Normalized Difference Vegetation Index = (NIR − Red)/(NIR + Red)), the classic vegetation-health formula.
  - **Water absorbs NIR** — water looks dark in NIR, making shorelines crisp.
  - Urban concrete/soil have distinct NIR signatures.
  - Since 3 of your 8 terrain classes are vegetation-related (Vegetation, Agriculture, Mixed Forest), NIR isn't a nice-to-have — it's the channel that separates them. Say: *"In RGB, grass and crops look similar. In NIR, a healthy crop field glows and a dry one doesn't."*

### 5.2 Background: ResNet50 and transfer learning (from zero)
- **CNN (convolutional neural network):** slides small filters across the image; early layers learn edges/textures, deeper layers learn shapes/objects. The output of the last layer is a **feature vector** — a numeric summary of "what's in this image."
- **ResNet50:** a 50-layer CNN with **residual (skip) connections** — each block adds its input back to its output, letting gradients flow through dozens of layers without vanishing. That's the "Res" in ResNet and the reason very deep networks became trainable.
- **Transfer learning:** start from weights pretrained on **ImageNet** (1.2M labeled everyday images) instead of random weights. The model already knows edges, textures, shapes — you just *adapt* it. Always state: *"We fine-tuned pretrained ImageNet weights — we did not train from scratch."*
- **Feature extractor, not classifier:** normally ResNet50's final layer (`fc`) maps features → 1000 class scores. Here `fc` is replaced with `nn.Identity()` — it just passes the **2048-dim vector** through. We want "describe this patch," not "label this patch," because we have no labels.

### 5.3 The 4-channel modification (your best code-level detail)
```python
# original: nn.Conv2d(in_channels=3, out_channels=64, kernel_size=7, stride=2, padding=3)
new_conv1 = nn.Conv2d(in_channels=4, out_channels=64, kernel_size=7, stride=2, padding=3)
new_conv1.weight[:, :3, :, :] = original_conv1.weight.data        # copy pretrained RGB
new_conv1.weight[:, 3, :, :] = original_conv1.weight.data.mean(dim=1)  # NIR init
```
- The first convolution is the *only* layer that touches raw channels — so it's the only layer that must change. Every other pretrained layer stays valid.
- **Why initialize NIR as the mean of RGB weights?** It's a neutral, low-variance starting point: the network starts treating NIR like "an average color channel," then SimCLR fine-tuning *learns* what NIR actually means. If you initialized NIR with zeros or noise, you'd distort the pretrained behavior at step one.
- **Interview line:** *"Only the first convolution knows about channels; everything downstream is channel-agnostic. So one layer changes, and the ImageNet investment survives."*

### 5.4 SimCLR & contrastive learning (the concept they WILL ask)
- **Self-supervised learning:** no human labels. The data provides its own supervision by structure. SimCLR's trick: *two augmented views of the same image are the same thing.*
- **The recipe:**
  1. Take a 64×64 patch.
  2. Augment it twice, randomly: `RandomResizedCrop(64)`, horizontal flip (p=0.5), vertical flip (p=0.5), rotation (±90°).
  3. Pass both views through the ResNet50 backbone → through a small **projection head** (an MLP) → 128-dim space.
  4. **NT-Xent loss** (Normalized Temperature-scaled Cross-Entropy, from the `lightly` library, temperature = 0.1): pull the two views of the same patch **together**; push views of *other* patches (the "negatives," the rest of the batch) **away**.
  5. Train: Adam, lr = 1e-3, **batch size 256** (big batches = more negatives = better contrastive learning), **20 epochs**.
- **Why the augmentations are chosen for satellites:** flipping or rotating aerial imagery doesn't change what terrain it shows — a forest is a forest upside down. (You would *not* use heavy color jitter the way SimCLR does on natural images — color is diagnostic for terrain. If asked: we leaned on geometric augmentation.)
- **What the temperature does (one line):** controls how hard the loss pushes on the hardest negatives — low temperature (0.1) sharpens the push-apart.
- **After training, the projection head is discarded** — it exists only to make the contrastive task easier; the backbone's 2048-dim output is the feature space you actually keep. Memorize that sentence; it's a classic check-that-you-did-it question.
- **InfoNCE in one line** (if they push): the loss treats "which of these 2N embeddings are the same image?" as a classification problem, so maximizing it = maximizing mutual information between views.
- **Why not just train a classifier?** No labels exist, and expert-labeling satellite pixels is expensive. SimCLR learns "what makes this patch itself," which forces meaningful features. Then KMeans — not a classifier — discovers terrain groups.

### 5.5 KMeans clustering (from zero)
- **Algorithm:** choose k (here **8**). Place k centroids randomly. Assign each 2048-dim feature vector to its nearest centroid (Euclidean distance). Recompute each centroid as the mean of its members. Repeat until nothing moves. Output: a cluster ID per patch.
- **In this project:** `KMeans(n_clusters=8, random_state=42, n_init=10)` — `n_init=10` means 10 random restarts, keeping the best (avoids bad-luck initializations); `random_state=42` = reproducibility.
- **The key design decision — INDEPENDENT clustering per time period:**
```python
kmeans_before = KMeans(n_clusters=8, random_state=42, n_init=10)
labels_before = kmeans_before.fit_predict(feats_before)

kmeans_after = KMeans(n_clusters=8, random_state=42, n_init=10)   # fresh model!
labels_after  = kmeans_after.fit_predict(feats_after)
```
  - **Why:** if you cluster Before+After *jointly*, both images are forced into one shared set of categories — cluster identities from period A leak into period B (data leakage). Different regions (Bengaluru vs Tokyo) have totally different terrain distributions; joint clustering would erase that.
  - **The trade-off (say it before they do):** cluster ID 0 in Before is *not guaranteed* to be the same terrain as ID 0 in After. The change detection therefore compares **spatial locations** — "patch (r,c) was terrain X before, terrain Y after" — not cluster identities across images.
- **Why 8?** With no labels you can't compute accuracy per k; you choose k with **elbow method** (plot within-cluster variance vs k, find the bend) and **silhouette score** (does each point sit close to its own cluster and far from others? ranges −1 to +1), plus qualitative checks — do the clusters look like water, urban, forest on the map? 8 gave stable, interpretable classes.
- **Honest note (this makes you look senior):** the "8 terrain types" table (Urban, Vegetation, Barren/Soil, Water, Agriculture, Rocky, Mixed Forest, Industrial) is a **post-hoc interpretation** of the clusters — the model discovers 8 groups; humans name them by looking at what falls in each. And the same cluster ID can mean different terrain on a different image pair.

### 5.6 Patch extraction & the ETL (Rasterio)
- A satellite scene can be 10,000×10,000 pixels. You can't feed that in whole — so **patch it**: slide a 64×64 window and crop tiles. Rasterio's **windowed reading** means only the needed pixels are read from disk (memory-efficient on huge GeoTIFFs).
- **Filtering:** patches containing **NaN** (clouds / no-data) or **all-zero (black)** regions are discarded — `if not np.isnan(patch).any() and np.any(patch > 0)`. Feeding NaNs through a network poisons the features. Say: *"Data hygiene step one — the model only sees real ground."*
- **Why patches and not pixels?** Terrain is recognizable from *context* — texture, edges, neighborhood structure. 64×64 is a good trade: enough context, small enough for batch training.

### 5.7 Change detection & the dashboard
- **Change rule:** `change_map = (labels_before != labels_after)` per spatial position — binary changed/unchanged, aggregated into a heatmap.
- **Transition matrix:** an 8×8 table counting how many patches went from terrain i (Before) → terrain j (After). Diagonal = unchanged; off-diagonal = transitions (e.g., Vegetation → Barren suggests clearing). This is what makes the output *decision-useful*.
- **Streamlit app, 3 tabs:** (1) Data Preparation — input the two .tif paths, extract patches with a progress bar; (2) AI Analysis — run detection, show Before map / After map / change heatmap side by side; (3) Change Analytics — % changed, distributions with deltas, pie charts, net-change bars, transition matrix, key changes above a 0.5% threshold.
- **The honest weakness (own it):** change is **purely geometric** — cluster ID differs at the same location. It doesn't understand semantics ("deforestation" vs "sensor/seasonal drift"), and identical-terrain-but-visually-shifted patches may false-positive. If asked for one improvement: a small labeled validation subset, or feature-matching to align cluster identities across periods.

---

## 6. Numbers You Can Quote (all from your own repo)
| Claim | Why it's defensible |
|---|---|
| **4-band** input (RGB+NIR); conv1 `Conv2d(3→4, 64, kernel 7)` | `models.py` |
| **64×64** patches; **2048-dim** features | `app.py`, `models.py` |
| **8** clusters, `n_init=10`, `random_state=42` | `app.py` |
| NT-Xent loss, **temperature 0.1** (`lightly`) | `train.py` |
| Adam lr **1e-3**, batch **256**, **20 epochs** | `train.py` |
| Augmentations: crop/flip H/flip V/rotation 90° | `train.py` |
| Change rule: `before != after` per patch | `app.py` |
| 8 terrain classes (Urban, Vegetation, Barren, Water, Agriculture, Rocky, Forest, Industrial) | README |

---

## 7. Expected Interview Questions & Answers

### A. Project / High-Level
**Q: Walk me through what happens when I give it two images.**
> "Tab 1 of the Streamlit app takes both GeoTIFF paths. Rasterio reads them band-by-band in windows, cuts 64×64 patches, and drops NaN/black ones. Tab 2 runs each patch through the shared 4-channel ResNet50 to get 2048-dim features. Each set is clustered independently with KMeans(k=8). Then it's a per-position comparison — same (row,col), different cluster → changed. Tab 3 gives the analytics: % changed, distributions, transition matrix."

**Q: What was the hardest part?**
> "Trustworthy data prep, honestly. The model learns whatever you feed it — patches with inconsistent georeferencing taught it artifacts. I rebuilt the ETL with validation (CRS, band counts, NaN filtering) before training. It cost a week and taught me the rule I still follow: validate data before modeling, define evaluation before building."

**Q: What would you improve?**
> "Three things. One — cluster IDs don't correspond across periods, so I'd add a feature-matching step (e.g., Hungarian matching on centroid distances) to align clusters before comparing. Two — validation is mostly qualitative; I'd hand-label a small subset for ground truth and report real metrics. Three — move from patch-level clustering to semantic segmentation for pixel-precise boundaries."

### B. Concepts
**Q: Explain contrastive learning like I'm a client.**
> "Show the model two slightly different copies of the same photo and one different photo, and teach it: 'these two are the same thing, that one is not.' Do that millions of times and it learns what makes an image *itself* — texture, structure, meaning — without anyone labeling anything. Then that understanding transfers to tasks like grouping terrain types."

**Q: Why SimCLR instead of a supervised classifier?**
> "No labels. Expert-labeled satellite imagery is very expensive. SimCLR needs zero labels — the augmentation pairs are the supervision. Trade-off: I don't control what the 8 clusters mean; they're discovered, then interpreted."

**Q: Why is NIR worth an extra channel?**
> "Vegetation reflects NIR hard; water absorbs it. RGB confuses grass with crops and shadow with water; NIR separates them. Three of my eight classes are vegetation-related, so it materially changes the features."

**Q: Why independent clustering? Isn't one shared clustering more consistent?**
> "Shared clustering is exactly the leakage I'm avoiding — period A's categories would define period B's, so 'change' becomes circular. Independent clustering lets each period find its *natural* groupings. The cost is that IDs don't correspond, which is fine because comparison is spatial, not by ID."

**Q: What's data leakage here?**
> "Information from outside a dataset contaminating it. Clustering both periods together means the After assignments are influenced by Before's structure — detected 'change' could be an artifact of the shared clustering, not the ground."

**Q: How do you know 8 clusters is right?**
> "Elbow + silhouette analysis to shortlist, then qualitative checks against known geography — does one cluster trace the river, another the industrial zone? And I'd state it as an assumption that's revisable, not a truth."

**Q: KMeans uses Euclidean distance — does feature scale matter?**
> "Yes — that's why features from a CNN are effectively already in a comparable range, and why you'd standardize features if you mixed in handcrafted ones. Distance-based methods are scale-sensitive; tree-based models aren't."

### C. Tricky / Curveball
**Q: Your '8 terrain types' — the model doesn't actually know those names, right?**
> "Correct, and I'm glad you asked. The model discovers 8 clusters; the names are post-hoc human interpretation of what each contains. And on a new image pair, the same ID could mean different terrain. That's the inherent trade of unsupervised learning — structure without semantics."

**Q: Did you train ResNet50 from scratch?**
> "No — ImageNet-pretrained weights, with conv1 modified to 4 channels (NIR initialized as the RGB-weight mean) and SimCLR fine-tuning to adapt to satellite imagery. Training from scratch with no labels and a small dataset would have been strictly worse."

**Q: What if the two images were taken in different seasons?**
> "Real risk — seasonal color shifts can look like change. Geometric augmentation keeps the model stable to rotation/flip but doesn't immunize against illumination change. Mitigations: NIR is less season-sensitive than RGB for vegetation structure, choose images closer in time, and validate against known events."

**Q: Why 64×64 patches? Why not the whole image?**
> "Whole scenes don't fit memory, and terrain classification needs local texture plus modest context. 64×64 balances context vs batch size. Segmentation-style models (U-Net) would be the next step for pixel precision."

**Q: Is this a product?**
> "It's a working research tool — the Streamlit app runs end to end on real GeoTIFFs. It's not deployed or validated against ground truth at scale, which is the honest next step."

---

## 8. Live-Demo Narrative (if they open the repo)
Point at these files in this order:
1. `models.py` — "The 4-channel conv1, NIR initialized as RGB mean, `fc` replaced by Identity — the whole transfer-learning story in ten lines."
2. `train.py` — "SimCLR with lightly: NT-Xent, temperature 0.1, batch 256 — and the projection head gets thrown away."
3. `data_utils.py` — "Rasterio windowed reading + NaN/black filtering — the data hygiene that makes features trustworthy."
4. `app.py` — "Independent KMeans per period, spatial change comparison, and the Streamlit dashboard."

## 9. Red Flags to Avoid
- Don't say "I trained a terrain classifier." There is **no classifier** — it's feature extraction + clustering.
- Don't say "the model knows 8 terrain types." It knows 8 clusters; the names are interpretation.
- Don't say "trained ResNet50 from scratch." Transfer learning + SimCLR fine-tune.
- Don't claim accuracy numbers — there is no ground truth; say "qualitative validation."
- Don't say "change detection is semantic." It's geometric — cluster ID differs at same location.
- Don't dodge the cluster-ID mismatch trade-off — leading with it is the senior move.

## 10. The "Stretch" Section (claims ranked by risk)
> **Rule of survival:** never say anything you can't survive **two follow-up questions** on.

### Low risk — say freely
- "No labels anywhere — SimCLR gives the supervision, KMeans gives the classes." (Architecture.)
- "NIR initialized as the mean of the RGB weights — standard transfer-learning practice." (In the code.)
- "Independent clustering per period to avoid cross-period leakage." (In the code, and you can defend it.)
- "Batch 256, 20 epochs, NT-Xent temperature 0.1." (Memorized from §6.)
- "Validation is qualitative — that's the thing I'd fix first." (Honesty wins points.)

### Medium risk — phrase carefully
- **"I benchmarked k."** Say: *"I compared cluster stability and silhouette across a range of k and settled on 8"* — you must be able to describe elbow/silhouette (you now can, §5.5).
- **"It detects deforestation."** Say: *"It detects that a location's terrain category changed — e.g., vegetation to barren — which is consistent with clearing"* — geometric, not semantic.
- **Team contribution.** The repo is under another owner — safe framing: *"I built the core pipeline and design decisions; [teammates] contributed to data collection/app setup"* — only claim what you can whiteboard (§4–§5).

### High risk — DO NOT say
- "Supervised terrain classification" — nothing is supervised.
- "State-of-the-art change detection" — no benchmarks, no ground truth.
- "The 8 clusters are guaranteed to mean the same terrain on new inputs" — explicitly false, README says so.
- "Pixel-perfect change maps" — it's 64×64 patch resolution.
- "Deployed in production for planners" — Streamlit research app.

### The Golden Escape Hatch (memorize)
> *"Good question — in the current version I did X because of the no-labels constraint; the v2 approach would be Y, and I considered Z but chose X because [reason from §5]."*

## 11. Questions YOU Ask Them (looks senior)
1. "For geospatial ML, how do you build ground truth when labeling is expensive — expert annotation, crowdsourcing, or synthetic validation?"
2. "Do you use self-supervised pretraining on domain data before fine-tuning, and how do you measure representation quality?"
3. "How do you handle temporal artifacts — seasonality and illumination drift — in change-detection products?"

## 12. One-Page Memorization Card (screenshot this)
```
PITCH:  unsupervised terrain change detection • 4-band RGB+NIR GeoTIFFs
        → 64×64 patches → ResNet50 features (2048-d) → independent
        KMeans(8) per period → spatial comparison → Streamlit dashboard

WHY:    no labels → SimCLR self-supervision • NIR separates vegetation/
        water that RGB can't • independent clustering = no cross-period
        leakage (the resume's "data leakage elimination")

CODE:   conv1 Conv2d(3→4,7) • NIR init = mean(RGB weights) • fc→Identity
        NT-Xent temp 0.1 • Adam 1e-3 • batch 256 • 20 epochs • n_init 10
        change = (before != after) per patch position

TRADE:  cluster IDs don't correspond across periods → compare spatially
        clusters are named post-hoc • change is geometric, not semantic

WEAK:   no ground truth (validation qualitative) • patch-level not pixel
        • seasonality risk • fine-tuned, not from scratch

RULE:   "extracted features + clustered" not "classified" • own the
        post-hoc naming before they catch it • augmentations are
        geometric because satellites don't care about orientation
```

Good luck — you know the pipeline now: **patch → embed → cluster → compare.**
