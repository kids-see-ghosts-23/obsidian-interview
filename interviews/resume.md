---
share_link: https://share.note.sx/vtxih3yj#UysVvUQvDx2sK4LJeCrkosWbrUdRikIpFOv1oLw86Cs
share_updated: 2026-09-04T00:25:03+05:30
---
# Resume Deep-Dive — Every Question They Could Ask

> Rule: for every bullet on your resume, be ready to answer *"Why did you do it this way?"* and *"What was your specific contribution?"* Your GitHub links are under different owners — expect team questions. **Replace every `[FILL: ...]` with your real detail before the interview.**

## 30-second summaries (have these memorized)

- **Microclimate Zoning AI:** "CFD is too expensive to run city-wide, so I built a hybrid — clustered NYC into 11 urban archetypes, generated 180 simulated environments with OpenFOAM, and trained a physics-informed neural network that predicts wind flow using both data and fluid equations."
- **Terrain Change Detection:** "No labels, so I used contrastive learning (SimCLR) on RGB+NIR satellite patches to learn features, then KMeans to classify 8 terrain types — clustering each time period independently to avoid data leakage."
- **ClubVerse:** "A Flutter + Firebase college club app with 3 user roles, role-based dashboards, and real-time event workflows."

---

# Microclimate Zoning AI

## Q: Walk me through this project.

"I worked on predicting urban wind flow at city scale. The problem: CFD solvers like OpenFOAM are accurate but far too expensive to run for an entire city. So the approach had three stages. First, I synthesized NYC geospatial data with ERA5 climate data and clustered the city into 11 urban morphology archetypes — essentially building typologies based on height, density, and street geometry. Second, we automated an OpenFOAM pipeline to generate and validate 180 unique 3D urban environments as training data. Third, I designed a **physics-informed neural network** trained on 60,000 CFD field points — its loss combines data error with Stokes-flow residuals, so the model respects fluid mechanics even where data is sparse. We also built XGBoost and LightGBM baselines to compare against, and wrapped everything in a FastAPI + React app so the results can be queried."

## Q: What is a PINN? Explain it like I'm a client.

"A PINN — physics-informed neural network — is a neural network whose training loss has two parts: how well it matches the measured data, and how well it satisfies the known physics equations. So instead of learning purely from data, it's guided by physics. Think of it as a student learning from both a textbook — the physics — and practice problems — the data. That's valuable when data is expensive or sparse, because the physics fills the gaps."

## Q: Why Stokes residuals and not full Navier-Stokes?

"At the micro-urban scale, wind speeds are low enough that the flow is approximately incompressible creeping flow, where the Stokes equations — Navier-Stokes with the inertia terms removed — are a good approximation. Stokes residuals are cheaper to compute and much more stable to train against. Full Navier-Stokes would be more general, but embedding it stably in a loss function is significantly harder. If we wanted faster, larger-scale flows, that would be my first upgrade."

## Q: Why 11 archetypes? How did you choose k?

"We clustered on urban form features — [FILL: e.g., building height, density, street width, green fraction]. We picked 11 using [FILL: the elbow method / silhouette score — say which]. The idea is that each archetype represents a distinct building typology, so we can simulate representative environments instead of every single block."

## Q: What was your specific role in the team?

"[FILL: honest answer — e.g., 'I owned the PINN, the dataset synthesis, and the baseline models. A teammate handled the OpenFOAM automation, and another built the front end.'] I also drove the decision to use physics-informed learning after reading papers on it."

## Q: What were the biggest challenges?

"Three. One — reconciling data formats: geospatial data, climate reanalysis, and CFD meshes all come in different coordinate systems and resolutions; most of the work was the pipeline, not the model. Two — PINN training is finicky: if the physics residual dominates the data loss, the model ignores the data, so we had to tune the loss weighting carefully. Three — compute limits on 60,000 field points forced us to be smart about batching and sampling."

## Q: What metric did you use to evaluate the PINN?

"[FILL: e.g., RMSE / MAE against held-out CFD field points, plus qualitative comparison of flow fields.] I'd also compare against the XGBoost/LightGBM baselines to show what the physics constraint actually buys."

## Q: Why XGBoost/LightGBM if you already had a PINN?

"They served as [FILL: baselines / comparison models]. A tree-based model on the same features shows whether the physics-informed architecture is actually adding value beyond a strong traditional model. In a client setting, that comparison matters — you don't deploy a complex model unless it beats the simple one."

## Q: How did the FastAPI + React part work?

"The trained model is served through a FastAPI backend that takes location inputs and returns predicted wind fields, with a React front end for exploration. It made the research usable — [FILL: who used it / what the demo showed]."

## Q: What would you improve?

"Three upgrades. One — move from Stokes to full Navier-Stokes to handle faster flows. Two — validate against real wind sensor data, not just simulated CFD, because the model is only as good as its training distribution. Three — the 11-archetype approach loses variation within an archetype, so I'd cluster finer or use continuous urban embeddings instead of hard clusters."

---

# Terrain Change Detection System

## Q: Walk me through this project.

"The goal was detecting terrain change over time from satellite imagery — but we had no labels, so supervised learning was out. I architected an unsupervised pipeline. First, a custom **4-channel ResNet50** that takes RGB plus near-infrared — NIR is excellent for distinguishing vegetation and soil. I trained it with **SimCLR contrastive learning**, which learns rich spatial features by pulling augmented views of the same image together and pushing different images apart. Then, instead of a classifier, I ran independent **KMeans clustering** on the extracted features to classify 8 terrain types. A key detail: I clustered each temporal dataset independently, so cluster assignments from one time period couldn't influence another — that's the 'data leakage' elimination. The whole ETL — turning large raw TIFFs into thousands of 64×64 patches — I built with Rasterio."

## Q: What is SimCLR? Explain contrastive learning simply.

"SimCLR is a self-supervised technique: take an image, create two different augmented views of it — crops, color jitter, flips — and train the network so those two views map close together, while views of *different* images map far apart. The model never sees labels; it learns 'what makes an image itself' — which forces it to learn meaningful features. After that, the encoder can be used for clustering or fine-tuned with a small labeled set."

## Q: Why unsupervised + KMeans instead of a supervised classifier?

"Because we had no labeled terrain data for the study area — labeling satellite imagery is extremely expensive and requires domain experts. KMeans on learned features is a practical way to get terrain segmentation without labels. It's also a strength: the approach transfers to new regions without needing new labels, just re-running the clustering."

## Q: What is data leakage here, and how did you avoid it?

"Data leakage means information from outside the training set contaminates the model. In this project, the risk was: if I clustered both time periods together, the cluster *identities* from period A could influence assignments in period B, so change detection would be circular. I avoided it by running KMeans independently on each temporal dataset, so each period's terrain types emerge on their own, and changes are real differences — not artifacts of a shared clustering."

## Q: Why RGB + NIR as a 4-channel input?

"NIR — near-infrared — is strongly reflected by healthy vegetation and absorbed by water, so it separates vegetation, soil, and water much better than RGB alone. Since two of the eight terrain types are vegetation-related, that extra channel materially improves the features."

## Q: How did you validate the clusters? How do you know 8 is right?

"[FILL: e.g., silhouette score + elbow analysis, plus qualitative checks against known geography.] The real validation for a change-detection product is whether the detected changes match ground truth — I'd also sanity-check against known events, like a construction site or a burned area."

## Q: What would you improve?

"Three things. One — independent clustering means cluster IDs don't correspond across time periods, so 'change' requires matching clusters across time; I'd add a feature-matching step to align them. Two — I'd move from patch-level clustering to segmentation. Three — I'd evaluate with ground-truth change labels on a small subset, since right now validation is mostly qualitative."

---

# ClubVerse — College Club Management App

## Q: Walk me through this project.

"ClubVerse is a cross-platform college club management app built with Flutter and Firebase. It has three user tiers — Members, Club Heads, and Faculty. I architected the **role-based access control**: Firebase Authentication combined with security rules that dynamically route each role to its own dashboard and permissions. I also engineered the real-time workflows — event management, joint-club collaborations, and application processing — which update live through Firestore. The shared Flutter codebase meant 100% of the code served both iOS and Android."

## Q: Explain how the RBAC works.

"Every user authenticates through Firebase Auth and carries a role — Member, Club Head, or Faculty. Firebase Security Rules enforce what each role can read and write — for example, only a Club Head can approve an application, and only Faculty can see financial data. On the client side, the app routes each role to a different dashboard on login. Role-based access means permissions live in one place — the rules — instead of scattered if-statements in the UI."

## Q: How did the real-time features work?

"Firestore listeners — the app subscribes to collections like events and applications, and any change pushes to connected clients automatically. So if a Club Head approves an event, every member's app updates without a refresh. That's what made joint-club collaborations feel real-time."

## Q: What was your specific contribution?

"[FILL: honest split — e.g., 'I built the RBAC layer and the event workflows; a teammate handled the UI design.'] We had three people — [FILL: their names/roles if asked]. I also [FILL: e.g., wrote the Firebase rules, set up the auth flows]."

## Q: What was the hardest bug or challenge?

"[FILL: real example — e.g., 'Debugging Firebase security rules — a rule that looked correct was silently blocking a write, and the error only appeared in production logs. I learned to test rules in the emulator before deploying.'] Another challenge was Flutter state management across role-switched dashboards."

---

# General Resume Questions

## Q: What is the hardest problem you've solved?

"I'd say making the PINN actually train well. Physics-informed networks are notorious for the physics term overwhelming the data term. I diagnosed it by plotting the two loss components separately — saw the physics residual dominating — and fixed it by weighting the losses and normalizing the residual. That debugging process — forming a hypothesis, isolating variables, measuring — is something I genuinely enjoy."

## Q: Which project are you most proud of and why?

"The Microclimate project. It's the one where I went deepest technically — I had to understand CFD, PINNs, and geospatial data — and it's the one closest to what I want to do: using analytics for real-world decisions like urban planning."

## Q: How would a client or consultant actually use these models? *(consulting-framing test)*

"For the microclimate project: an urban planner or real-estate client could use predicted wind fields to decide building placement, ventilation, or pedestrian comfort — before spending money on detailed CFD. For the terrain project: an agriculture or insurance client could detect deforestation, crop changes, or flood damage automatically from satellite images. That translation from model to decision is what I'm excited about at ZS."

## Q: If you could redo one project, what would you change?

"I'd redo the validation strategy on the terrain project — I'd have collected a small labeled subset for ground truth, because right now I can't quantify how good the change detection actually is. That lesson — define the evaluation metric before building — is one I carry into every project now."