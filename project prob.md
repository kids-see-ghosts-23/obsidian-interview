# Project Interview Questions, Threats, and Defensive Answers

**Projects covered:**

1. SMTG — AI-Powered Meeting Assistant
2. Microclimate Zoning AI
3. Terrain Change Detection System
4. ClubVerse — College Club Management App

**Purpose of this file**

Your resume has already been submitted, so the goal is not to rewrite it. The goal is to explain the submitted claims accurately, precisely, and confidently while making the project sound deep without claiming more than you can defend.

This document contains:

- Likely project interview questions.
- Clear spoken answers.
- Deep follow-up questions.
- Red flags and technical weaknesses.
- Safe ways to explain unfinished or prototype components.
- Answers that preserve the resume's impressive scope without inventing facts.

**Scope note:** No preparation document can guarantee that you can answer every possible interview question. This file covers the most likely project questions and the concepts directly connected to your four projects. You still need separate practice for live coding, SQL/DBMS, OOP, OS, networking, cloud/API basics, HR, and HSBC values.

> **Important rule:** Do not fabricate implementation details, metrics, ownership, deployment, or production behavior. If a claim is not true, narrow it honestly: “The resume summarizes the overall project; personally, I owned this specific part,” or “This is a research prototype; the serving dashboard is the next phase.” Precision is safer than a confident lie because technical interviewers usually ask follow-up questions designed to expose invented knowledge.

---

# 1. The Best Answering Strategy

## 1.1 Use the four-part project answer

For every project, answer in this order:

1. **Problem:** What problem are you solving?
2. **Architecture:** What are the main components and data flow?
3. **Your contribution:** What did you personally implement or investigate?
4. **Result and limitation:** What worked, what did not, and what would you improve?

Example opening:

> “The project solves urban wind-flow prediction. I worked primarily on the data pipeline and the physics-informed model. The pipeline integrates geospatial and climate data, generates representative city archetypes, runs OpenFOAM simulations, and trains a PINN on the resulting CFD fields. The model showed better generalization when physics residuals were added, although the system is still a research prototype rather than a production deployment.”

## 1.2 Explain the resume as a compact summary

If the resume wording is broader than the implementation, use phrases such as:

- “The resume summarizes the overall research pipeline. More precisely, the 180 cases were generated across 11 morphology archetypes and different wind conditions.”
- “The current implementation is a research prototype. FastAPI and React are the planned serving and visualization layer.”
- “The eight terrain types are unsupervised clusters with post-hoc interpretations, not manually labeled ground-truth classes.”
- “The current RBAC implementation is role-aware at the application/UI layer; server-side enforcement through Firebase Security Rules is the production hardening step.”
- “I contributed to the team project and owned the following part of the implementation.”

These answers clarify the claim without making you look defensive.

## 1.3 Know the difference between three things

| Phrase | Meaning | Safe example |
|---|---|---|
| **Implemented** | You personally wrote or configured it | “I implemented the Rasterio patch-extraction pipeline.” |
| **Contributed to** | You worked as part of a team | “I contributed to the model-training and evaluation code.” |
| **Planned** | Designed but not completed | “The FastAPI and React serving layer is planned.” |

Never use “implemented” for something you only planned.

## 1.4 If you do not know an answer

Use this structure:

> “I have not worked deeply with that exact component. In this project, I worked on X. If I needed to implement Y, I would first clarify the requirements, study the relevant interface or documentation, build a small prototype, and then integrate it with tests and validation. I would not want to claim experience I do not have.”

This is a strong engineering answer, not a weakness.

---

# 2. Your 60-Second Self-Introduction

Use a version close to this and personalize it:

> “I am Tanikonda Sai Karan, a third-year B.E. Information Science student at RV College of Engineering, expected to graduate in 2027, with a current GPA of 8.02. My strongest area is problem solving and application development, supported by 330-plus LeetCode problems and a maximum rating of 1670. My projects span different domains: an AI meeting assistant with RAG and realtime voice, a CFD and machine-learning project for urban wind-flow prediction, an unsupervised satellite-imagery change-detection system, and a Flutter application for college-club management. In SMTG, I worked on the meeting lifecycle, RAG ingestion and retrieval, Stream webhook orchestration, and Inngest background workflows; in Microclimate, I worked with OpenFOAM-generated data and physics-informed learning; in the terrain project, I worked with SimCLR, ResNet, KMeans, and geospatial raster processing; and in ClubVerse, I worked on mobile application workflows and Firebase-based authentication and data handling. I am interested in software engineering because I enjoy turning real-world problems into reliable, testable systems.”

Do not memorize every word. Memorize the structure.

---

# 3. Cross-Project Questions

## Q1. Which project are you most proud of?

**Answer:**

> “The Microclimate project is my strongest technical project because it combines data engineering, simulation, machine learning, and scientific validation. The most interesting result was that adding physics residuals improved generalization to unseen urban archetypes. I am also proud of the data-integrity work: synthetic or non-CFD-derived results were rejected, and the final data was rebuilt with traceable simulation outputs.”

If the integrity work was not personally performed, say:

> “I participated in reviewing the data provenance and validation process. I did not personally build every part of the pipeline.”

## Q2. Which project best represents software engineering?

**Answer:**

> “ClubVerse is the most application-oriented project because it has users, roles, authentication, navigation, data storage, and user workflows. Microclimate is the most technically complex project, while Terrain is the strongest data-processing and machine-learning project.”

## Q3. Which language are you most comfortable in?

**Answer:**

> “Python is my primary language because most of my data-processing and machine-learning work is in Python. I am also comfortable with the core concepts of Java, C, and C++, but Python is the language I would choose for an interview unless the interviewer requires another one.”

Only say this if you can write Python code without notes.

## Q4. Did you build all of these projects alone?

**Answer:**

> “No. These were team projects. I owned and contributed to specific modules rather than claiming every component. I can explain my exact contribution clearly, including the parts I designed, implemented, debugged, and tested.”

Never say “I built everything” if the repository ownership or project notes show otherwise.

## Q5. What was your most difficult technical problem?

**Answer using the EPSG bug:**

> “The most difficult bug occurred while constructing graphs for the urban-flow model. We were using EPSG:4326 coordinates, which are latitude and longitude in degrees, but our edge-building code treated a distance threshold as if it were in meters. A 500-meter threshold therefore became roughly 500 degrees and connected nearly every building. The graph grew to hundreds of thousands of edges and consumed about 13.5 GB of memory. I diagnosed the problem by checking the coordinate system and edge counts, converted the data to EPSG:32618, where distances are in meters, and re-ran the graph construction. Memory dropped to about 1.08 GB. The lesson was to validate units and coordinate reference systems before building spatial graphs.”

## Q6. What was your biggest failure?

**Answer:**

> “I initially focused on improving the model before fully validating the data pipeline. In the terrain project, inconsistent georeferencing and patch artifacts could affect the learned features. I had to add validation for coordinate systems, band counts, NaN values, and patch quality, then retrain. It cost time, but it taught me to validate data and define evaluation criteria before optimizing a model.”

Only use this if it matches your actual experience.

## Q7. How do you measure whether a project is successful?

**Answer:**

> “I separate technical, product, and data-quality metrics. For a machine-learning project, I look at validation performance, generalization, runtime, and failure cases. For an application, I look at correctness, user workflows, authorization, reliability, and test coverage. For a data pipeline, I check data provenance, validation, completeness, and reproducibility.”

## Q8. How do you handle an unfamiliar technology during an interview?

**Answer:**

> “I clarify the requirement, identify the smallest unknown, build a small example, and study the official documentation around that specific problem. I avoid trying to learn an entire framework superficially. In a project, I would use a prototype, tests, logs, and a clear rollback or fallback plan.”

## Q9. What would you improve if you had more time?

**Answer:**

> “I would improve testing, observability, documentation, and production security. For Microclimate, I would implement the FastAPI serving layer and dashboard. For Terrain, I would add cluster alignment and stronger evaluation. For ClubVerse, I would enforce authorization server-side with Firebase Security Rules or Cloud Functions, persist collaboration requests, and add automated tests.”

## Q10. Why should we hire you?

**Answer:**

> “I bring a combination of DSA ability, strong project exposure, and willingness to learn the reliability and compliance requirements of banking software. I am comfortable breaking an unfamiliar problem into smaller parts, validating assumptions, and asking for help early. I would bring curiosity and accountability while learning the domain.”

---

# 4. Microclimate Zoning AI

## 4.1 Resume claim being explained

The resume says:

> “Synthesized multimodal NYC geospatial and ERA5 climate datasets, clustering the city into 11 distinct urban morphology archetypes for macroscale climate analysis.”
>
> “Automated an OpenFOAM pipeline to generate and validate a dataset of 180 unique 3D urban environments.”
>
> “Designed a PINN trained on 60,000 CFD field points, integrating Stokes residuals to predict 3D wind flow.”

More precise interpretation:

- The project integrated NYC geospatial and ERA5 climate data.
- It represented urban patterns using 11 morphology archetypes.
- It generated approximately 180 OpenFOAM simulation cases across those archetypes and wind conditions.
- It trained a PINN on sampled CFD field points.
- The physics term should be described using the exact equations in the implementation: continuity and the relevant simplified momentum/fluid-dynamics residuals.

## 4.2 Thirty-second explanation

> “Microclimate Zoning AI is a research project that predicts urban wind flow more quickly than running a full CFD simulation for every building configuration. I integrated NYC geospatial and ERA5 data, represented the city using 11 morphology archetypes, generated OpenFOAM simulation cases, and trained a physics-informed model on the resulting CFD fields. The main goal was to use the physics equations as an additional training constraint so the model could generalize to unseen urban geometries.”

## 4.3 Two-minute explanation

> “The problem is that full CFD simulations are expensive, while real urban environments contain thousands of buildings and many possible wind directions. I first integrated building footprints, roads, trees, satellite information, and ERA5 weather data. I then represented similar urban forms as 11 archetypes instead of simulating every individual building configuration. For each representative geometry, the OpenFOAM pipeline generated STL files, created a mesh, checked mesh quality, and ran a steady-state solver. The resulting VTK files contained velocity, pressure, and turbulence fields. I sampled around 60,000 points from the simulation outputs and trained a PINN with a data-loss term plus a physics-residual term. In experiments, the physics constraint improved leave-one-archetype-out generalization. The project is still research-stage; the serving API and React visualization are the next production layer.”

## Q1. What problem does this project solve?

**Answer:**

> “Full CFD is accurate but expensive. Urban planners or simulation engineers may need to evaluate many geometries and wind conditions. The project attempts to train a surrogate model that approximates the expensive simulation while using physics constraints to reduce the amount of labeled CFD data required.”

## Q2. Why not simply use a normal neural network?

**Answer:**

> “A normal neural network learns only from the input-output examples. It can fit the observed simulation data but may produce physically implausible fields and generalize poorly to unseen geometries. A PINN adds a physics loss based on the governing equations, so the model is penalized when its predicted field violates continuity or momentum constraints.”

## Q3. What is a PINN?

**Answer:**

> “A Physics-Informed Neural Network is a neural network trained with both data loss and physics loss. Conceptually:

```text
L_total = L_data + lambda * L_physics
```

`L_data` compares predictions with CFD observations. `L_physics` measures how much the predicted field violates the governing fluid equations. The physics term acts as an inductive bias and can improve generalization when the dataset is limited.”

## Q4. What exactly is your physics loss?

**Answer:**

> “I would describe the implemented loss precisely as a data term plus a physics term. The physics term includes the continuity residual and the relevant simplified momentum residual for the steady incompressible flow assumptions used in the project. The exact weighting and normalization should be stated from the implementation rather than guessed. In a detailed answer, I would show:

```text
physics loss =
    continuity residual
  + momentum residual
```

The total objective combines that with the CFD field-point prediction error using the physics weight lambda.”

**Important correction:** If the code uses continuity and simplified Navier–Stokes residuals, do not casually call them “Stokes residuals.” Say:

> “The resume uses a compact physics label; more precisely, the implementation uses continuity and the simplified steady incompressible momentum equations.”

If the implementation truly uses Stokes residuals, then explain the exact Stokes equations and the assumptions behind them.

## Q5. What is the difference between data loss and physics loss?

**Answer:**

> “Data loss asks whether the prediction matches observations. Physics loss asks whether the complete predicted field is internally consistent with the governing equations. A model can have a low data loss but violate physics, or have moderate data loss while remaining physically plausible.”

## Q6. Why use a PINN instead of XGBoost or LightGBM?

**Answer:**

> “XGBoost and LightGBM are strong baselines for tabular features, but flat feature vectors do not naturally represent spatial topology and three-dimensional flow fields. The graph and PINN approach can encode relationships between buildings and the surrounding flow. The tree models are still useful because they are simpler and provide a strong comparison.”

## Q7. What is a GAT?

**Answer:**

> “A Graph Attention Network represents buildings as nodes and nearby spatial relationships as edges. Instead of giving every neighbor equal importance, attention weights learn which neighboring buildings are most relevant to the prediction. This lets the model focus on interactions that matter for local flow behavior.”

## Q8. Did you use a GAT in the final model?

**Answer if true:**

> “Yes. The final hybrid architecture used a GAT encoder to capture spatial relationships and a PINN decoder to impose fluid-physics constraints. The GAT learned graph-level representations, while the PINN component predicted flow-related fields and added the physics loss.”

If the final model did not use GAT, say:

> “GAT was one of the architectures I evaluated. The final winning model and its components should be described separately from the baselines I tested.”

## Q9. Why did the GNN alone fail to generalize?

**Answer:**

> “The graph representation was primarily two-dimensional, based on building footprints and spatial relationships, while wind flow is three-dimensional. It could not fully represent vertical wind profiles, pressure differences, or turbulence above rooftops. We therefore used the graph representation together with a physics-informed decoder and explicitly treated the representation limitation as part of the limitation of the current model.”

## Q10. What is LOAO?

**Answer:**

> “Leave-One-Archetype-Out validation holds out one complete morphology archetype during training and tests the model on that unseen archetype. This is stronger than randomly splitting individual field points because nearby points from the same simulation can leak information into the training set.”

## Q11. Why not randomly split the 60,000 points?

**Answer:**

> “Randomly splitting points from the same CFD case can cause leakage because neighboring points and the same simulation are highly correlated. A better split is by simulation case or archetype, so the test set represents genuinely unseen conditions.”

## Q12. What was the effect of the physics weight lambda?

**Answer:**

> “The lambda sweep was the important experiment. With lambda equal to zero, the model relied only on data and generalized poorly in leave-one-archetype-out validation. With a nonzero physics weight, the model generalized better. The exact value should be quoted from the experiment, but the important point is that the improvement came from the physics constraint rather than simply adding more data.”

## Q13. How did you validate the CFD simulations?

**Answer:**

> “The pipeline included geometry checks, mesh generation, mesh-quality validation through `checkMesh`, and solver execution through `simpleFoam`. I also inspected the VTK outputs and checked physical trends such as flow behavior around obstacles. This is not the same as validating against perfect ground truth, so the final claim should be described as simulation-pipeline and physical-consistency validation.”

## Q14. What is OpenFOAM?

**Answer:**

> “OpenFOAM is an open-source computational fluid dynamics toolbox. It uses text-based dictionaries and mesh files to configure and run simulations. In this project, it was used to generate and solve airflow around simplified urban geometries.”

## Q15. What is `simpleFoam`?

**Answer:**

> “`simpleFoam` is a steady-state OpenFOAM solver for incompressible turbulent flow using the RANS approach. It solves the averaged flow equations until the residuals and convergence criteria indicate that the solution has stabilized.”

## Q16. What is RANS?

**Answer:**

> “RANS stands for Reynolds-Averaged Navier–Stokes. Instead of resolving every turbulent fluctuation, it models turbulent effects using averaged quantities and closure models. It is computationally cheaper than fully resolving transient turbulence, but it is an approximation and is not equivalent to a full LES simulation.”

## Q17. What is `snappyHexMesh`?

**Answer:**

> “`snappyHexMesh` refines a background hexahedral mesh around STL geometry. It is useful when buildings, trees, or other obstacles do not align neatly with the background mesh. The resulting mesh needs to be checked for non-orthogonality, skewness, and other quality measures.”

## Q18. What are STL and VTK files?

**Answer:**

> “STL stores the surface geometry of the buildings and other objects. VTK stores simulation fields such as velocity, pressure, and turbulence values. STL is input geometry for the CFD mesh, while VTK is the simulation output used for training and analysis.”

## Q19. What was the 180x speedup?

**Answer:**

> “The reported comparison is approximately 3,600 seconds for an OpenFOAM simulation versus approximately 20 seconds for model inference, giving a rough 180x speedup for the compared workloads. This is a workload-specific comparison, not a universal guarantee. The answer should state the hardware, input size, whether preprocessing is included, and whether the comparison is per simulation or batch inference.”

## Q20. What was the largest bug you found?

Use the EPSG answer from the cross-project section.

## Q21. What was the second important data issue?

**Answer:**

> “The project also had to ensure that every training row was traceable to a real CFD output. We rejected synthetic expansion that was not derived from OpenFOAM and rebuilt the dataset with simulation IDs, case paths, and VTK paths. This was important because a larger-looking dataset is not useful if its provenance is incorrect.”

## Q22. How did you prevent data leakage?

**Answer:**

> “I grouped validation by archetype or simulation case rather than randomly splitting neighboring points. I also kept data provenance for each row so that every training example could be traced back to its source simulation.”

## Q23. What are the limitations of the current model?

**Answer:**

> “The current model uses simplified urban archetypes and steady-state RANS simulations, so it does not represent every real city geometry or all transient turbulence effects. The graph representation is also limited in its ability to encode the complete three-dimensional flow. Finally, the serving API and dashboard are not yet the main completed component. Future work would include richer 3D representations, broader validation data, better uncertainty estimates, and a production serving layer.”

## Q24. Is the FastAPI and React part completed?

**Safe answer:**

> “The current work is the research and data pipeline. FastAPI and React are the planned serving and visualization layer. The current version produces model artifacts and analysis outputs; a production version would expose inference through an API and provide a dashboard.”

Do not claim a deployed dashboard if it has not been built.

## Q25. Explain the project to a non-technical person.

**Answer:**

> “Imagine that the city is made of many different building shapes. Running a full airflow simulation for every possible shape is expensive. We group similar shapes into representative examples, run the expensive simulations for those examples, and train a faster model to estimate the airflow for similar buildings. The physics equations act like a set of rules that the model must follow, helping it produce results that are not only similar to the training data but also physically sensible.”

## Q26. What would you build next?

**Answer:**

> “I would first package the trained model and preprocessing logic behind a versioned inference API. Then I would add input validation, model monitoring, confidence or uncertainty estimates, caching, and a dashboard for exploring predictions. I would also evaluate the model on additional cities and wind conditions before making performance claims.”

---

# 5. Terrain Change Detection System

## 5.1 Thirty-second explanation

> “This project detects changes between two dates of satellite imagery without requiring manually labeled terrain data. I used Rasterio to extract geospatial patches, modified a ResNet-50 encoder to accept RGB plus NIR, trained the encoder with SimCLR self-supervision, and then applied KMeans to discover terrain groups. The pipeline produces before-and-after cluster maps and a change map for corresponding spatial locations.”

## 5.2 Two-minute explanation

> “The goal was to detect terrain changes such as vegetation loss, construction, or water-body changes without a large labeled dataset. I converted large GeoTIFF files into 64-by-64 patches using Rasterio and filtered invalid or empty patches. Since satellite imagery has four useful channels, I modified the first convolution of ResNet-50 from three channels to RGB plus NIR. I fine-tuned the encoder using SimCLR: two augmented views of the same patch are pulled together in embedding space, while representations of different patches are pushed apart. I then used KMeans to cluster the learned feature vectors. Finally, I compared cluster assignments across spatially aligned before-and-after images to produce a change map. The eight clusters are unsupervised terrain groups with post-hoc interpretations, not guaranteed ground-truth semantic labels.”

## Q1. Why is this project unsupervised?

**Answer:**

> “The project did not require manually labeled terrain classes. The model learned representations from the image data itself using self-supervised learning, and KMeans discovered groups in those representations. The terrain names were assigned later based on visual and feature analysis, so the system is better described as unsupervised clustering than supervised classification.”

## Q2. What is SimCLR?

**Answer:**

> “SimCLR is a self-supervised contrastive learning framework. For each image, we create two different augmented views. Both views pass through the same encoder. The loss encourages the two views of the same image to have similar representations and encourages representations of different images to be separated.”

## Q3. What is NTXentLoss?

**Answer:**

> “NTXent is the normalized temperature-scaled cross-entropy loss used as the contrastive objective. A pair of views from the same image is a positive pair; views from different images are negatives. The temperature parameter controls how sharply the model distinguishes positives from negatives. In this project, the loss was implemented with the `lightly` library.”

## Q4. Why use augmentations for satellite images?

**Answer:**

> “Satellite images have orientation and position variation, so horizontal or vertical flips and 90-degree rotations can preserve the terrain semantics while producing different views. These augmentations help prevent the encoder from relying only on absolute pixel position or orientation. The augmentation choices should still be validated for the specific remote-sensing task.”

## Q5. Why use four channels instead of three?

**Answer:**

> “Standard ResNet-50 expects RGB, but the satellite images included a Near-Infrared channel. Vegetation tends to reflect strongly in NIR, while water absorbs NIR more strongly. This gives the model information that is not available in RGB alone.”

## Q6. How did you modify ResNet-50?

**Answer:**

> “I changed the first convolution from three input channels to four. The original RGB pretrained weights were copied into the first three input channels, and the fourth NIR-channel weights were initialized using an average of the RGB-channel weights. The original classification layer was replaced with an identity layer so the model produced a 2048-dimensional feature vector for clustering.”

## Q7. Was the model trained from scratch?

**Answer:**

> “No. It used ImageNet-pretrained ResNet-50 weights as initialization and was fine-tuned for the satellite-imagery representation using SimCLR. The final terrain groups were not obtained from a supervised terrain classifier.”

## Q8. What is KMeans?

**Answer:**

> “KMeans partitions feature vectors into `k` groups. It initializes centroids, assigns each vector to its nearest centroid, recomputes the centroids as the means of their assigned vectors, and repeats until the assignments stabilize. Because KMeans uses distances, feature scaling is important.”

## Q9. How did you choose eight clusters?

**Answer:**

> “The choice of eight should be justified using the actual project analysis, such as the elbow method, silhouette score, stability across runs, and qualitative inspection. I would not claim that eight is universally correct. It is a project-specific choice for the selected imagery and feature space.”

## Q10. Why did you run KMeans independently on the two images?

**Answer:**

> “Independent clustering lets each image form groups based on its own local distribution instead of forcing both images into one global set of categories. The trade-off is that cluster IDs are not automatically semantically aligned: cluster zero in the before image may not correspond to cluster zero in the after image. Therefore, the current output is a prototype change-detection approach, and a production version should align clusters using centroid similarity, assignment matching, or a carefully designed joint model.”

This is one of the most important answers in the project.

## Q11. If cluster IDs are not aligned, how can you detect real changes?

**Answer:**

> “The current prototype compares spatially aligned cluster assignments and is therefore detecting changes in representation assignments, not proving that the semantic class changed. To make the semantic comparison stronger, I would align the two sets of clusters, use a shared embedding and cluster space, or use a supervised/domain-specific classifier if labels become available.”

Do not claim that independent KMeans alone guarantees semantic change detection.

## Q12. What does “eliminating data leakage” mean here?

**Answer:**

> “The main concern is not using information from the later image when constructing representations for the earlier image. I would use temporal separation, avoid mixing test scenes into training, and split by scene or location rather than by random patches. Patches from the same large image are correlated, so a random patch split can overestimate performance.”

## Q13. How did Rasterio help?

**Answer:**

> “Rasterio reads geospatial raster files and exposes their dimensions, coordinate reference system, and metadata. Its windowed reading allows large TIFF files to be processed in smaller spatial blocks instead of loading the entire image into memory at once.”

## Q14. How did you handle missing values and black patches?

**Answer:**

> “During patch extraction, I filtered patches containing NaN values and patches that were completely black or represented no-data regions. This prevents invalid values from corrupting the neural-network features. The exact filter should be described from the implementation, but the important point is data validation before modeling.”

## Q15. What is a GeoTIFF?

**Answer:**

> “A GeoTIFF is a TIFF image that includes geospatial metadata such as the coordinate reference system, transform, and spatial extent. The metadata tells us how pixel coordinates correspond to real-world locations.”

## Q16. Why are coordinates important in this project?

**Answer:**

> “Comparing two images by array position is only valid if the images are aligned to the same spatial reference system and grid. If their coordinate systems or spatial extents differ, the same array index may refer to different physical locations. The pipeline must validate CRS, transform, bounds, resolution, and patch alignment before comparing images.”

## Q17. What is the difference between clustering and classification?

**Answer:**

> “Classification predicts a label from a known set of classes, usually using labeled training examples. Clustering discovers groups without labels. In this project, the encoder was self-supervised and KMeans discovered groups. Naming those groups as terrain types was a post-hoc interpretation, not proof of ground-truth classification.”

## Q18. How would you evaluate the system without labels?

**Answer:**

> “I would combine quantitative and qualitative evaluation: silhouette score or other clustering metrics, stability under different random seeds, visual inspection, transition matrices, and consistency checks across scenes. I would also compare the system against manually reviewed sample regions if expert labeling becomes available.”

## Q19. What is the biggest limitation?

**Answer:**

> “The largest limitation is semantic alignment. Independent KMeans can produce different cluster IDs for similar terrain across the two dates, and the model does not know that cluster three means forest in one image and water in another. The current result is therefore a change-in-representation prototype, not a fully validated semantic change classifier.”

## Q20. What would you improve next?

**Answer:**

> “I would add cluster alignment, use a common feature space, evaluate on multiple geographic regions, introduce expert-reviewed labels when available, add data-versioning and reproducible experiment tracking, and test the full pipeline with automated data-quality checks.”

## Q21. Explain the project to a non-technical person.

**Answer:**

> “The system compares satellite images from two dates. It cuts both images into small pieces and uses a self-learning computer vision model to convert each piece into a numerical description. It then groups similar pieces together. If a location is assigned to a different group in the later image, the system marks that location as a possible change. The current version detects changes in learned groups; making the group names perfectly consistent across different images is a future improvement.”

---

# 6. ClubVerse — College Club Management App

## 6.1 Thirty-second explanation

> “ClubVerse is a Flutter-based college-club management application. It supports club discovery, announcements, events, memberships, applications, and collaboration-request workflows. I worked on application flows, Firebase Authentication integration, and role-aware navigation for different users. The project is a prototype, and some data and collaboration state are currently local or hardcoded.”

## 6.2 Two-minute explanation

> “The application was built to centralize college-club information instead of relying only on scattered WhatsApp groups and paper forms. Flutter was selected so the same codebase could target Android and iOS. Firebase Authentication handles user identity, while Firestore is used for user profile data and application-related information. The UI uses role information to show different navigation and management controls. The current implementation is primarily a role-aware application prototype: stronger server-side authorization, persistent collaboration requests, dynamic club data, and automated tests would be the next production improvements.”

## Q1. Why did you choose Flutter?

**Answer:**

> “Flutter allowed us to maintain most of the application logic and UI in one codebase for both Android and iOS. For a college application with a small team and limited time, avoiding two separate native codebases reduced development overhead. The trade-off is that platform-specific functionality may still require native integrations.”

## Q2. Why did you choose Firebase?

**Answer:**

> “Firebase provided authentication, a document database, and potentially messaging without requiring us to manage all server infrastructure ourselves. That was suitable for a prototype. For a banking or enterprise production system, we would need stronger governance, auditability, private infrastructure, and more explicit security controls.”

## Q3. What is Firebase Authentication?

**Answer:**

> “Firebase Authentication manages user identity. It can provide email/password authentication and issue authenticated sessions or tokens. Authentication answers who the user is; authorization answers what the user is allowed to do.”

## Q4. What is Cloud Firestore?

**Answer:**

> “Cloud Firestore is a NoSQL document database. Data is organized into collections and documents, and clients can subscribe to real-time changes. It is useful for flexible application data, but its consistency, querying, security, and cost characteristics must be considered for critical workloads.”

## Q5. What is RBAC?

**Answer:**

> “Role-Based Access Control assigns permissions to roles such as Member, Club Head, or Faculty Head. The application checks the user's role and displays the corresponding controls. Authentication establishes identity; RBAC determines the permitted actions.”

## Q6. Is your RBAC secure?

**Honest answer:**

> “The current prototype implements authentication and role-aware application behavior, but the main authorization checks are currently at the application/UI layer. A user who modifies the client could potentially bypass those checks. For production, I would enforce permissions using Firebase Security Rules or trusted server-side Cloud Functions, and never rely on hiding a button as security.”

## Q7. Which roles are actually implemented?

**Answer if the current code only implements two roles:**

> “The design has three tiers: Member, Club Head, and Faculty Head. The current implementation primarily supports Member and Club Head flows. The Faculty Head tier was designed but not fully implemented. I would describe it as a three-tier design with two roles currently functional.”

Do not claim all three are fully implemented if the project notes say otherwise.

## Q8. Why store the user's role in Firestore?

**Answer:**

> “The role needs to be associated with the user identity. In the current prototype, the user document stores information such as email and role, and the application uses it to decide which UI elements and navigation paths to show. In production, the role should be controlled by trusted server-side logic so a user cannot simply edit their own role document.”

## Q9. How do you protect a Member from accessing Club Head actions?

**Answer:**

> “In the current app, the UI does not show those actions to Members. In a production system, UI hiding is not enough; every privileged read or write must be authorized by Firebase Security Rules or a trusted backend. The server must verify the user's authenticated identity and role before allowing the operation.”

## Q10. Why is `setState` sufficient for this prototype?

**Answer:**

> “The application is relatively small and most state is local to a screen, so `setState` is understandable and avoids introducing another state-management dependency. As screens and shared state grow, I would consider Provider, Riverpod, Bloc, or another predictable state-management solution.”

## Q11. What is the problem with hardcoded club data?

**Answer:**

> “Hardcoded data makes the prototype simple, but adding a club requires a code change and rebuild. A production version would store club profiles, events, announcements, and membership rules in Firestore or another backend, with validation and access rules.”

## Q12. Are collaboration requests persistent?

**Answer if the current version uses local state:**

> “The collaboration workflow is currently a prototype using local in-memory state. Requests disappear when the app restarts and are not synchronized between users. A production version would persist requests in Firestore and use real-time listeners or a backend API.”

## Q13. How would you redesign ClubVerse for production?

**Answer:**

> “I would first move all club and collaboration data to Firestore, enforce authorization with Security Rules, use Cloud Functions for privileged operations, and add input validation. Then I would add unit tests for business logic, widget tests for Flutter screens, integration tests for login and event workflows, structured logging, error monitoring, and pagination or indexes for large collections.”

## Q14. What is the difference between authentication and authorization?

**Answer:**

> “Authentication verifies identity: who is the user? Authorization determines permissions: what may that user do? Firebase Authentication addresses the first. Firestore Security Rules or backend authorization addresses the second.”

## Q15. How would you store a user role safely?

**Answer:**

> “The client should not be allowed to promote itself. A trusted backend or controlled administrative process should assign roles, and the authorization layer should verify the role on every privileged request. Firestore Security Rules can compare the authenticated user ID with the requested resource and allowed role.”

## Q16. Why not use MySQL or PostgreSQL?

**Answer:**

> “Firebase was selected for the prototype because it provided authentication, document storage, and low infrastructure management. SQL databases can be a better choice when the application needs strong relational constraints, complex transactions, and reporting. A production architecture should be chosen from the data and consistency requirements rather than from familiarity alone.”

## Q17. How would you test the app?

**Answer:**

> “I would use a layered strategy: unit tests for validation and role-permission logic, widget tests for screens and navigation, and integration tests for signup, login, event creation, RSVP, and collaboration flows. Firebase emulators would allow testing authentication and Firestore rules without affecting production data.”

## Q18. What was your personal contribution?

**Answer:**

> “I contributed to the Flutter application workflows and Firebase integration for the parts I owned. I can describe the exact screens, authentication flow, role handling, and data operations I implemented. The repository was a team project, so I do not claim sole ownership of every feature.”

## Q19. Explain ClubVerse to a non-technical person.

**Answer:**

> “It is an app that gives students one place to discover clubs, see events, apply for memberships, and receive announcements. Club heads can manage their own activities, while administrators can oversee more. The current version demonstrates the core mobile and Firebase workflows, while some advanced collaboration and authorization features are still being developed.”

## Q20. What would you improve first?

**Answer:**

> “I would improve authorization first because it affects data security and user trust. I would add server-enforced Firebase Security Rules, move collaboration requests to persistent storage, and then add automated tests. Security should be addressed before adding more screens.”

---

# 7. SMTG — AI-Powered Meeting Assistant

## 7.1 Resume claim being explained

The submitted resume says:

> “Built a full-stack AI meeting platform using Next.js, React, TypeScript, tRPC, and PostgreSQL, supporting custom agent creation, authentication, meeting scheduling, and management.”
>
> “Integrated pgvector-based retrieval-augmented generation and Stream Video/Chat to deliver knowledge-grounded conversations, real-time calls, recordings, and transcription.”
>
> “Orchestrated asynchronous post-meeting workflows with Inngest for AI summaries, retryable processing, email delivery, and Notion export while keeping the user interface responsive.”

The public GitHub README and project documentation describe SMTG as a meeting platform with:

- Next.js 15, React 19, and TypeScript.
- tRPC and Zod for type-safe API procedures.
- PostgreSQL/Neon with Drizzle ORM and pgvector.
- Better Auth for authentication.
- Stream Video and Stream Chat.
- OpenAI APIs for real-time interaction, transcription, and summaries.
- Inngest for asynchronous post-meeting processing.
- Nodemailer for meeting invitations and summary email.
- Notion export.
- A five-state meeting lifecycle.

Use “integrated,” “orchestrated,” and “contributed to” unless you personally implemented every layer.

## 7.2 Thirty-second explanation

> “SMTG is an AI meeting assistant. A user creates a specialized agent, gives it instructions and optional documents, and schedules a meeting. The document pipeline extracts text, chunks it, creates embeddings, and stores them in PostgreSQL using pgvector. When the call starts, a Stream webhook connects an OpenAI Realtime agent to the video room so it can participate using the user's knowledge. After the meeting, Stream produces a recording and transcript, an Inngest background workflow maps speakers and generates a summary, and the user can email or export the result to Notion.”

## 7.3 Two-minute explanation

> “The main problem is that meeting knowledge is often lost after the call. SMTG lets a user create an agent with custom instructions and knowledge sources such as PDFs, YouTube transcripts, or web content. For PDFs, the RAG pipeline extracts the text, splits it into chunks, generates embeddings, and stores document metadata and vectors in PostgreSQL through pgvector. At meeting time, the application retrieves relevant chunks and injects them into the agent's instructions. Stream Video handles the real-time room, and the OpenAI Realtime integration allows the agent to listen and speak. Stream also provides transcription and recording. When the call ends, a webhook updates the meeting state and emits an Inngest event. The background function fetches the JSONL transcript, parses it, maps speaker IDs to users, agents, and guests, and asks GPT-4o to create a structured summary. The UI only displays the meeting state, so long-running work does not block the request. Email and Notion are downstream integrations.”

## 7.4 Architecture

```text
Next.js/React UI
      |
      | tRPC + Zod
      v
Next.js API routes and tRPC routers
      |
      +--> Better Auth
      +--> Stream Video/Chat
      +--> OpenAI Realtime and GPT APIs
      +--> Inngest event processing
      |
      v
Neon PostgreSQL + Drizzle ORM
      |
      +--> users, sessions, accounts
      +--> agents, meetings, guest users
      +--> agent documents
      +--> document chunks + pgvector embeddings
```

The important design choice is that PostgreSQL is the source of truth for application data, while external services provide specialized capabilities:

- Stream provides communication infrastructure.
- OpenAI provides AI models and realtime interaction.
- Inngest provides durable event processing.
- PostgreSQL stores relational data and vector chunks.

You integrated these services; you did not build WebRTC, the OpenAI models, or a general-purpose queue from scratch.

## 7.5 Meeting lifecycle

The documented meeting states are:

```text
upcoming → active → processing → completed
     |          |
     +----------+------→ cancelled
```

### State meanings

- **Upcoming:** Meeting is scheduled but not started.
- **Active:** The call has started.
- **Processing:** The call ended and transcript/summary work is underway.
- **Completed:** The post-meeting workflow has finished.
- **Cancelled:** The meeting was cancelled.

### Q1. Why use a state machine instead of a boolean `isCompleted` flag?

**Answer:**

> “A meeting has several distinct stages. A single boolean cannot distinguish an upcoming meeting from one that is still being processed, and it cannot represent cancellation cleanly. The enum makes valid states explicit, supports status-specific UI, and gives the webhook handlers and Inngest workflow a shared contract.”

### Q2. What is the source of truth for meeting state?

**Answer:**

> “The PostgreSQL meeting record is the source of truth. Webhooks and background jobs update it, and the UI reads the current state through the meeting API. This is better than keeping the important state only inside a client component.”

### Q3. What happens when a meeting is created?

**Answer:**

> “The protected meeting mutation validates the meeting name and agent ID with Zod, creates a meeting row, initializes a Stream Video call using the meeting ID, enables automatic transcription and recording, and registers the agent as a Stream user with an avatar. The initial database state is `upcoming`.”

### Q4. What happens when the call starts?

**Answer:**

> “Stream sends a `call.session_started` webhook. The server verifies the webhook, updates the meeting to `active`, records `startedAt`, and connects the OpenAI Realtime agent to the Stream call with RAG-enhanced instructions.”

### Q5. What happens when the call ends?

**Answer:**

> “The `call.session_ended` webhook stores the end time and changes the status to `processing`. The application does not wait synchronously for transcription and summarization.”

### Q6. What happens when transcription is ready?

**Answer:**

> “The webhook stores the transcript URL and emits an Inngest `meetings/processing` event. The webhook can return quickly after validating and recording the event, while the background worker performs the expensive processing.”

### Q7. What happens when the recording is ready?

**Answer:**

> “The `call.recording_ready` event stores the recording URL in the meeting record. The recording can later be displayed from the meeting detail view.”

### Q8. What happens when processing finishes?

**Answer:**

> “The Inngest workflow fetches the transcript, parses it, resolves speaker identities, generates a structured Markdown summary with GPT-4o, stores the summary, and changes the meeting status to `completed`.”

## 7.6 RAG and document ingestion

### Q9. What is RAG?

**Answer:**

> “Retrieval-Augmented Generation means retrieving relevant information from a private knowledge base at question time and giving that information to the model as context. It is like an open-book exam: the model does not have to rely only on what it memorized during training.”

### Q10. What happens when a PDF is uploaded?

**Answer:**

> “The server verifies the agent and file, extracts text from the PDF, splits the text into chunks, creates an embedding for each chunk, and stores the document metadata, chunk text, page number, chunk number, and vector in PostgreSQL.”

### Q11. Why use 1,000-character chunks with 200-character overlap?

**Answer:**

> “The 1,000-character chunk is a practical compromise between context and retrieval precision. The 200-character overlap helps preserve information when a sentence or idea crosses a chunk boundary. The values should be described as a project choice, not as a universal optimum.”

### Q12. What is an embedding?

**Answer:**

> “An embedding is a numerical vector representing text in a semantic space. Similar meanings tend to be close together, so a question can be compared with document chunks mathematically.”

### Q13. Which embedding model did you use?

**Answer based on the current project documentation:**

> “The current agent documentation lists `text-embedding-3-small` with 1,536-dimensional embeddings. Before the interview, verify the actual code and environment configuration because one older database document refers to an older embedding name. In the interview, quote the model actually used by the running code.”

Do not confidently name two different models. The resume does not require the model name, so it is safer to say “a 1,536-dimensional OpenAI embedding model configured in the project.”

### Q14. What is pgvector?

**Answer:**

> “pgvector is a PostgreSQL extension that adds vector types and vector similarity operations. It lets me keep document metadata and embeddings in the same relational database, which simplifies ownership queries and transactional updates.”

### Q15. Why pgvector instead of Pinecone or Weaviate?

**Answer:**

> “The project needs both relational metadata and vector search. With pgvector, the vector chunks remain linked to agents, documents, pages, and users in PostgreSQL. At the project's scale, this is simpler and avoids another service. At millions of vectors or much heavier search workloads, a specialized vector database could be justified.”

### Q16. How does retrieval work?

**Answer:**

> “The question is embedded using the same embedding model. The system compares the question vector with the agent's document chunk vectors using cosine similarity, sorts the results, and returns the top relevant chunks. The retrieved context is then added to the agent instructions.”

### Q17. Why cosine similarity?

**Answer:**

> “Cosine similarity compares the angle between two vectors rather than their raw magnitude. For text embeddings, semantic direction is usually more useful than vector length, so cosine similarity is a standard retrieval measure.”

### Q18. What does top-five retrieval mean?

**Answer:**

> “The system returns the five chunks with the highest similarity scores. This limits irrelevant context and controls prompt size. The value five is a project default that can be tuned using an evaluation set.”

### Q19. How do you prevent hallucination?

**Answer:**

> “RAG reduces hallucination by grounding the answer in retrieved documents, but it does not guarantee correctness. I also add behavioral instructions to prioritize the knowledge base, cite the document/page when possible, and admit when the answer is not present. The system should abstain rather than invent an answer.”

### Q20. Does RAG completely eliminate hallucinations?

**Answer:**

> “No. Retrieval can return the wrong chunk, the model can misinterpret a chunk, and the source documents can contain errors. RAG improves grounding and traceability, but production systems also need evaluation, citations, access control, monitoring, and human review for high-impact decisions.”

### Q21. Why not fine-tune the model?

**Answer:**

> “The knowledge changes when documents change. With RAG, I update the index instead of retraining the model. Fine-tuning is more suitable for teaching a model a behavior, output style, or specialized task. RAG and fine-tuning are complementary rather than mutually exclusive.”

### Q22. What is prompt stuffing in this project?

**Answer:**

> “The current implementation builds a knowledge-base block from document chunks and appends it to the system instructions. That works for a small knowledge base, but for larger documents it can increase token cost and dilute the most relevant information. A v2 design would retrieve per turn and expose retrieval through a tool call.”

### Q23. How would you improve RAG?

**Answer:**

> “I would move similarity search into PostgreSQL using an HNSW index, add a reranking model, use hybrid lexical-plus-vector search, retrieve only relevant chunks per turn, and evaluate recall@k, citation correctness, answer faithfulness, and abstention behavior.”

### Q24. How would you evaluate retrieval quality?

**Answer:**

> “I would create a small evaluation set containing questions and expected supporting chunks. I would measure recall at k, the rank of the correct chunk, answer faithfulness, citation correctness, and whether the system correctly abstains when the answer is absent. The README's reported accuracy should be described as a small internal evaluation, not a universal benchmark.”

### Q25. What does “92% factual accuracy” mean?

**Answer if it is in the repository:**

> “That figure is documented as a small internal evaluation of domain questions after grounding. It is not a general production guarantee, and I would not present it as proof that every query is correct. A larger evaluation with documented questions and scoring would be the next step.”

## 7.7 Realtime voice and Stream integration

### Q26. How does the AI agent actually speak in the meeting?

**Answer:**

> “Stream Video provides the real-time call infrastructure. The server-side Stream integration connects an OpenAI Realtime agent to the call as a participant. The agent receives audio, generates a response, and sends audio back into the room. I integrated and orchestrated this capability; I did not build the underlying WebRTC stack.”

### Q27. What is VAD?

**Answer:**

> “Voice Activity Detection detects when a participant is speaking and when speech has paused. Server-side VAD lets the Realtime session decide when the user's turn has ended and the agent should respond. This is different from push-to-talk, where the user manually controls turn-taking.”

### Q28. What is the role of `connectOpenAi`?

**Answer:**

> “It is the integration point that connects the OpenAI Realtime agent to the Stream call. My application supplies the call, API configuration, agent identity, and session instructions. Stream handles the communication bridge, while OpenAI handles the realtime model interaction.”

### Q29. Did you build WebRTC?

**Answer:**

> “No. I integrated Stream's WebRTC-based communication service. My work was the application-side orchestration, token generation, webhook handling, session configuration, and user experience around the call.”

### Q30. What is a webhook?

**Answer:**

> “A webhook is a reverse API callback. Instead of my server repeatedly polling Stream to ask whether something happened, Stream sends an HTTP request to my server when a call starts, ends, or produces a transcript. This is event-driven and avoids unnecessary polling.”

### Q31. Which webhook events are important?

**Answer:**

> “The important events are `call.session_started`, `call.session_ended`, `call.transcription_ready`, `call.recording_ready`, and `message.new`. Each event maps to a meeting state change or follow-up action.”

### Q32. How are webhooks secured?

**Answer:**

> “The webhook handler verifies the Stream signature using the server-side secret and the raw request body. It also checks required headers and parses the payload before updating the database. A webhook without a valid signature should be rejected.”

### Q33. How do you prevent duplicate webhook processing?

**Answer:**

> “Webhook handlers should be idempotent. I would use the provider event ID or a unique event key, record processed events, and make state updates conditional. Inngest steps should also be designed so retries do not duplicate expensive work or database writes.”

### Q34. How is speaker identification handled?

**Answer:**

> “The transcript contains speaker IDs. The post-meeting workflow collects unique speaker IDs, looks them up in the user, agent, and guest-user tables, and maps each transcript line to a name and avatar. Unknown speakers receive a fallback identity so the UI does not break.”

### Q35. Why store the transcript URL instead of the full transcript?

**Answer:**

> “The transcript is generated asynchronously by Stream. Storing the URL keeps the meeting row small and lets the processing workflow fetch the file when needed. For a production system, I would also consider object storage, retention policies, encryption, and signed access URLs.”

## 7.8 Inngest and asynchronous workflows

### Q36. What is Inngest?

**Answer:**

> “Inngest is a durable event-driven execution platform. A webhook or application event triggers a function, and the function executes one or more steps outside the request path. It provides retries, visibility, and durable step state.”

### Q37. Why use Inngest instead of running summary generation in the API request?

**Answer:**

> “Summary generation can take several seconds or minutes and depends on external APIs. If it ran inside the request, the HTTP request could time out and the user interface would be blocked. The webhook can update the state to processing and return quickly while Inngest handles the long-running work.”

### Q38. Why Inngest instead of a simple cron job?

**Answer:**

> “A cron job polls on a schedule even when no transcript is ready. The meeting workflow is naturally event-driven: processing should start when the transcription-ready event arrives. Inngest also provides durable step state and retries.”

### Q39. Why Inngest instead of a plain queue such as BullMQ?

**Answer:**

> “A queue requires application code to manage job state, retries, idempotency, and offsets. Inngest models the workflow as durable steps, so completed steps can be memoized and a failed step can be retried without repeating successful work. The trade-off is dependency on an external platform and less low-level control.”

### Q40. What are the four post-meeting steps?

**Answer:**

> “The workflow fetches the transcript, parses the JSONL into typed transcript items, maps speaker IDs to users and agents, and generates a structured summary. The summary is saved and the meeting status becomes completed.”

### Q41. What does “retryable processing” mean?

**Answer:**

> “If a transient network or model-service failure occurs, the failed step can be retried with backoff. Completed steps should not need to be repeated. This makes the workflow more reliable than a one-shot request that fails permanently after one exception.”

### Q42. What if the OpenAI API fails during summarization?

**Answer:**

> “The Inngest step fails and is retried according to the workflow's retry policy. The meeting remains in processing until the workflow succeeds or reaches a defined failure policy. I would also add structured logs, an error status, and a user-visible retry or support path.”

### Q43. How do you keep the UI responsive?

**Answer:**

> “The UI treats meeting status as a contract. It shows upcoming, active, processing, or completed based on server data. The webhook does not wait for the summary, and the client does not need to maintain a long-running request.”

### Q44. What is idempotency?

**Answer:**

> “An operation is idempotent when repeating it does not create an incorrect additional effect. For example, saving the same summary twice should not create two summaries, and retrying a completed workflow should not rebill the model or duplicate emails. I would use unique event keys, conditional state updates, and database constraints where appropriate.”

## 7.9 API, database, and authentication

### Q45. What is tRPC?

**Answer:**

> “tRPC lets the frontend call typed backend procedures as if they were local functions. Input schemas are validated with Zod, and TypeScript infers the output types from the server router. This is useful because the frontend and backend are in the same TypeScript codebase.”

### Q46. Why tRPC instead of REST?

**Answer:**

> “The application controls both the client and server, so a language-agnostic public API contract is not necessary. tRPC gives end-to-end type inference without maintaining a separate OpenAPI contract. For public APIs or clients in other languages, REST or GraphQL may be more appropriate.”

### Q47. What is Zod?

**Answer:**

> “Zod is a TypeScript-first schema library used to validate runtime input. TypeScript types disappear at runtime, so Zod ensures the server validates values such as meeting names, agent IDs, pagination limits, email addresses, and enum values before using them.”

### Q48. What is Drizzle ORM?

**Answer:**

> “Drizzle is a TypeScript-friendly SQL ORM. It keeps the query model close to SQL while providing typed schemas, insert/update inference, and composable query expressions. I chose it because the application benefits from explicit relational queries and serverless-friendly behavior.”

### Q49. Why Neon PostgreSQL?

**Answer:**

> “Neon provides managed PostgreSQL with serverless scaling and supports pgvector, which lets relational data and embeddings live in one database. That was a strong fit for this project because documents need both metadata relationships and vector retrieval.”

### Q50. What are the main database tables?

**Answer:**

> “The schema includes authentication tables such as user, session, account, and verification; application tables such as agents, meetings, and guest_users; and RAG tables such as agent_documents and document_chunks. The relationships connect users to agents and meetings, agents to documents, and documents to chunks.”

### Q51. Explain the main relationships.

**Answer:**

> “A user owns agents and meetings. An agent can be used by meetings and has many agent documents. Each agent document has many chunks. Meetings can have guest users, and each meeting stores lifecycle fields, transcript and recording URLs, and the generated summary.”

### Q52. How are ownership checks implemented?

**Answer:**

> “Protected procedures verify the Better Auth session, and queries for user-owned resources include the authenticated user ID in the database predicate. The client is not trusted to decide ownership; the server filters by the session user.”

### Q53. How does pagination work?

**Answer:**

> “The server accepts bounded page and page-size values, builds search and status filters, fetches the current page, and runs a count query using the same predicate. The response includes total and total pages. The UI stores the filters in URL parameters so the view is shareable and the back button behaves correctly.”

### Q54. What is Better Auth?

**Answer:**

> “Better Auth is the authentication library used for user accounts, sessions, email verification, password reset, and OAuth flows. It stores session and account information in PostgreSQL and exposes authentication endpoints that the Next.js application integrates with.”

### Q55. What is the difference between a session and a video token?

**Answer:**

> “The Better Auth session identifies the user to my application. The Stream token authorizes that user to join a particular Stream call or chat. They serve different systems and should not be confused.”

### Q56. How are guest users supported?

**Answer:**

> “A guest can receive meeting-specific access information and a short-lived Stream token. The guest identity is stored separately so transcript speaker mapping can distinguish the guest from registered users and agents. The guest path should be tightened with signed invite tokens and stricter meeting validation.”

### Q57. What are the security weaknesses in the current version?

**Answer:**

> “I would flag several areas: the guest join path is intentionally permissive, the upload path needs stronger file-type and size validation, and some internal API documentation shows endpoints that should require authentication. I would add signed invite tokens, centralized authorization middleware, rate limiting, strict content validation, audit logs, and secret scanning.”

### Q58. How do you protect API keys?

**Answer:**

> “Server secrets belong in environment variables and must never be exposed to the browser. The client can receive a public API key or short-lived scoped token where required, but the Stream secret, OpenAI key, database URL, and auth secret remain server-side.”

### Q59. How would you test SMTG?

**Answer:**

> “I would use unit tests for RAG chunking, speaker mapping, state transitions, authorization, and markdown conversion; integration tests for agent creation, meeting creation, webhook processing, and Inngest steps; and mocked tests for OpenAI and Stream responses. I would also test duplicate webhooks, failed external API calls, expired tokens, unauthorized meeting access, and malformed transcript data.”

## 7.10 Frontend and architecture questions

### Q60. Why Next.js?

**Answer:**

> “Next.js provides the frontend, server-side data access, and API routes in one TypeScript application. The App Router allows server components for data-heavy pages and client components for interactive call and form experiences. It also gives the project one deployment target for the web application and backend routes.”

### Q61. Why React?

**Answer:**

> “React supports reusable components and a clear state-driven UI. In this project, React components handle the meeting list, agent forms, call lobby, active call, transcript, summary, and filters.”

### Q62. How is state managed?

**Answer:**

> “Server state is handled through tRPC and TanStack Query, which provides caching, invalidation, retries, and request batching. URL state such as search, status, agent, and page is stored in URL parameters. Local UI state, such as form fields or call state, stays in React or the Stream SDK.”

### Q63. Why not use one large global state store?

**Answer:**

> “The server already owns the durable application state, and TanStack Query handles synchronization with that state. Adding a second global store for the same data would create duplicate sources of truth. Local React state is sufficient for purely visual interactions.”

### Q64. What is a webhook idempotency problem?

**Answer:**

> “Providers may retry a webhook if they do not receive a fast success response. If the handler processes the same event twice, it could send duplicate emails, start duplicate workflows, or apply inconsistent status updates. The handler should identify the event, make the update conditional, and safely ignore already-processed events.”

### Q65. How would you scale this to 10,000 users?

**Answer:**

> “The modular monolith can scale horizontally at the web tier, while the database and background workers scale independently. I would move vector search into PostgreSQL HNSW, add indexes, use cursor pagination for very large lists, bound transcript context, add rate limits, use signed CDN URLs, and add observability around latency, failures, cost, and queue depth.”

### Q66. Why is it not a microservices architecture?

**Answer:**

> “It is a modular monolith: one deployable Next.js application with clear module boundaries and separate external services for specialized capabilities. The modules could be split later if load or team ownership required it, but splitting immediately would add operational complexity without a demonstrated need.”

### Q67. Why not LangChain or LlamaIndex?

**Answer:**

> “The RAG surface was small and specific: one document-ingestion path, one embedding model, one retrieval path, and one context-injection path. Hand-rolling the small pipeline kept dependencies and behavior understandable. I would consider a framework if the system needed multiple retrievers, agent memory patterns, provider swapping, or more complex workflows.”

### Q68. Did you train or fine-tune an LLM?

**Answer:**

> “No. I leveraged OpenAI's hosted models through APIs. I built the application pipeline, retrieval logic, prompts, state management, webhook orchestration, and user experience. I did not train model weights.”

### Q69. How do you estimate cost?

**Answer:**

> “The README gives an approximate meeting cost of around 0.40 US dollars per hour for the relevant GPT-4o usage. I would treat that as an estimate, not a guarantee, because cost depends on meeting duration, audio volume, model choice, token count, retries, and whether multiple services are used.”

### Q70. How would you reduce cost?

**Answer:**

> “I would use a smaller model for non-realtime summarization, reduce unnecessary context, retrieve only relevant chunks per turn, cache embeddings, avoid duplicate processing, and add usage limits. I would keep the realtime model for the interaction that needs low latency and use a cheaper model for offline tasks.”

### Q71. How would you explain SMTG to a non-technical person?

**Answer:**

> “It is a meeting assistant. You create an assistant for a subject, give it your documents, and it joins the call. It listens and responds using the information you provided. After the meeting, it turns the conversation into a summary and action-oriented notes that you can save or share.”

### Q72. What is the most difficult part?

**Answer:**

> “The hardest part was grounding the realtime voice agent in the user's documents. Without retrieval, the agent gave generic or fabricated answers. I changed the session setup so the relevant knowledge context and explicit abstention rules were available before the first response. The failure mode improved from inventing information to saying when the documents did not contain an answer.”

### Q73. What would you improve first?

**Answer:**

> “I would move retrieval into pgvector with an HNSW index, replace prompt stuffing with per-turn retrieval, and add a stronger evaluation suite. I would also tighten guest authorization and file-upload validation. These changes improve scalability, cost, correctness, and security.”

### Q74. What did you personally contribute?

**Answer:**

> “I contributed to the full-stack meeting lifecycle: the meeting state transitions, RAG ingestion and retrieval, Stream webhook orchestration, and Inngest post-meeting workflow. I also worked on the TypeScript API and UI integration. I can explain the parts I owned in detail, while the repository is a team project.”

Replace the final sentence with your actual contribution. Do not claim sole ownership if that is not true.

## 7.11 SMTG red flags and safe answers

### Red Flag 1: “Full-stack” may imply you built everything

**Safe answer:**

> “I contributed across the stack, especially the meeting lifecycle, RAG pipeline, webhook orchestration, and background processing. I integrated external services rather than building their underlying infrastructure.”

### Red Flag 2: “Real-time AI” can sound like you built a realtime model

**Safe answer:**

> “I integrated OpenAI's Realtime API through Stream. I configured the session and connected the agent to the call; I did not train the model or build Stream's WebRTC infrastructure.”

### Red Flag 3: “Knowledge-grounded” does not mean zero hallucination

**Safe answer:**

> “RAG grounds the model in retrieved documents and improves traceability, but it does not eliminate hallucinations. The system also needs evaluation, abstention behavior, citations, and monitoring.”

### Red Flag 4: The public documentation may use inconsistent model names or token expiry values

**Safe answer:**

> “The exact embedding model and token lifetime are implementation configuration details. I would verify the current code before quoting them. The important architectural answer is that documents are chunked, embedded into 1,536-dimensional vectors, stored through pgvector, and retrieved by similarity.”

### Red Flag 5: Some API documentation lists endpoints as unauthenticated

**Safe answer:**

> “The current version has a prototype-style surface with some internal or content-processing endpoints that need stronger authentication and validation. In production, I would centralize auth, validate every input, restrict origins, rate-limit expensive operations, and audit access.”

### Red Flag 6: Do not claim thousands of users or an uptime SLA

**Safe answer:**

> “This is an open-source/demo-style project with documented functionality, not a claim of large-scale production operation. I would need real usage and monitoring data before making claims about thousands of users or availability.”

### Red Flag 7: Do not claim you built the LLM, video platform, or database engine

**Safe answer:**

> “I integrated hosted APIs and open-source infrastructure. My contribution was the application architecture and orchestration around those services.”

## 7.12 SMTG two-minute mock answer

> “SMTG is an AI meeting assistant built as a full-stack TypeScript application. A user creates a specialized agent, supplies instructions and documents, and schedules a meeting. PDFs are processed through a RAG pipeline: text is extracted, split into chunks, embedded, and stored in PostgreSQL through pgvector. When the call starts, a Stream webhook updates the meeting state and connects an OpenAI Realtime agent to the video room. Stream handles the real-time communication, recording, and transcription. After the call, an Inngest event runs durable background steps to fetch and parse the transcript, map speakers, and generate a structured summary. The user can then view, email, or export the result to Notion. The biggest engineering challenge was making the agent useful and grounded during a live call, while keeping the post-meeting work asynchronous and retryable. The main improvements are database-side vector search, per-turn retrieval, stronger evaluation, and tighter guest/upload authorization.”

---

# 8. Technical Questions Directly Connected to Your Resume

## Python

### Q: List versus tuple?

**Answer:**

> “Lists are mutable and commonly used for collections that change. Tuples are immutable and can be used as dictionary keys when their contents are hashable. I choose based on whether the collection needs to change and whether it represents a fixed record.”

### Q: `is` versus `==`?

**Answer:**

> “`==` checks value equality, while `is` checks object identity. Two different objects can be equal without being the same object.”

### Q: `map`, `filter`, and `reduce`?

**Answer:**

> “`map` transforms each element, `filter` keeps elements satisfying a predicate, and `reduce` aggregates a collection into one result.”

### Q: How do you handle exceptions?

**Answer:**

> “I catch the most specific exception first, use `finally` or a context manager for cleanup, and avoid using a broad exception handler when it would hide the real error. For file or network resources, a `with` block is usually safer.”

## OOP

### Q: Four pillars of OOP?

**Answer:**

> “Encapsulation bundles data and methods while hiding implementation details. Abstraction exposes what an object does while hiding how. Inheritance reuses and extends parent behavior. Polymorphism allows one interface to work with different implementations.”

### Q: Overloading versus overriding?

**Answer:**

> “Overloading uses the same method name with different parameter lists and is resolved at compile time. Overriding changes a parent method in a child class and is resolved at runtime through dynamic dispatch.”

### Q: Composition versus inheritance?

**Answer:**

> “Inheritance creates an is-a relationship and can create tight coupling. Composition means an object is built from other objects and is often more flexible. I prefer composition when the relationship is has-a or when behavior needs to vary independently.”

## SQL and DBMS

### Q: Second-highest salary

```sql
SELECT MAX(salary) AS second_highest_salary
FROM employee
WHERE salary < (
    SELECT MAX(salary)
    FROM employee
);
```

Explain that this asks for the second-highest **distinct** value. If the problem requires employee names and ties, use `DENSE_RANK()`.

### Q: `WHERE` versus `HAVING`?

**Answer:**

> “`WHERE` filters rows before grouping. `HAVING` filters groups after aggregation. A `WHERE` clause normally cannot use aggregate functions, while `HAVING` can.”

### Q: ACID?

**Answer:**

> “Atomicity means all operations succeed or fail together. Consistency means constraints and valid state are preserved. Isolation means concurrent transactions behave as if appropriately separated. Durability means committed changes survive failures.”

### Q: Index?

**Answer:**

> “An index is a data structure that speeds up selected reads, commonly using a B-tree, but it consumes storage and adds write cost. It is useful for frequently filtered, joined, or ordered columns with good selectivity.”

### Q: SQL versus NoSQL?

**Answer:**

> “SQL databases are relational and provide strong constraints, joins, and ACID transactions. NoSQL stores provide flexible schemas and horizontal scaling for particular workloads. A banking ledger is a strong SQL use case, while flexible document or key-value workloads may benefit from NoSQL.”

## Operating systems

### Q: Process versus thread?

**Answer:**

> “A process has its own address space. Threads within a process share memory but have their own stack and execution state. Processes provide stronger isolation; threads are cheaper to create and communicate but require careful synchronization.”

### Q: Deadlock?

**Answer:**

> “A deadlock occurs when processes or threads wait for resources held by each other. The four necessary conditions are mutual exclusion, hold-and-wait, no preemption, and circular wait. Preventing or avoiding one of these conditions reduces the risk.”

### Q: Virtual memory?

**Answer:**

> “Virtual memory gives each process a large logical address space while the operating system maps pages to physical frames. It supports isolation and efficient memory use, but excessive paging can cause thrashing.”

## Networking

### Q: What happens when you type a URL?

**Answer:**

> “The browser checks caches, the operating system checks name resolution, and DNS maps the domain to an IP address. The client establishes a TCP connection for HTTPS, performs a TLS handshake, sends an HTTP request, receives a response, and the browser renders the HTML, CSS, and JavaScript.”

### Q: TCP versus UDP?

**Answer:**

> “TCP is connection-oriented, ordered, and reliable, which suits HTTP, email, and file transfer. UDP is connectionless and has lower overhead without delivery guarantees, which suits DNS, live video, and some gaming traffic.”

### Q: IP versus MAC?

**Answer:**

> “An IP address is a logical network-layer address used for routing. A MAC address is a data-link-layer hardware address used for communication within a local network. ARP helps resolve an IPv4 address to a MAC address on the local segment.”

### Q: OSI versus TCP/IP?

**Answer:**

> “OSI has seven layers: Physical, Data Link, Network, Transport, Session, Presentation, and Application. TCP/IP is a more practical four-layer model: Link, Internet, Transport, and Application.”

## Cloud and APIs

### Q: What is an API?

**Answer:**

> “An API is a defined contract that allows one software component to use another without knowing its internal implementation. A REST API might expose resources such as `/accounts/123` through HTTP methods and return structured data.”

### Q: IaaS, PaaS, and SaaS?

**Answer:**

> “IaaS provides virtual compute, storage, and networking. PaaS provides a managed runtime and application platform. SaaS provides a finished application. Banks often use private or hybrid cloud models because of data-control, security, and regulatory requirements.”

---

# 9. Red Flags and How to Handle Them

## Red Flag 1: “180 unique 3D urban environments”

**Risk:** The project notes describe 11 archetypes and approximately 180 simulation cases, not necessarily 180 unique geometries.

**Safe answer:**

> “The resume uses a compact description. More precisely, the 180 cases were generated across 11 urban morphology archetypes and multiple wind conditions. I can explain how the cases were parameterized and traced.”

## Red Flag 2: “Stokes residuals”

**Risk:** The project notes refer to continuity and simplified momentum/Navier–Stokes residuals. The exact equation must match the code.

**Safe answer:**

> “The physics term in the implementation is based on the continuity equation and the relevant simplified momentum equation for the steady incompressible assumptions. I would state the exact residual form from the implementation rather than use a broad label.”

## Red Flag 3: FastAPI and React

**Risk:** The project notes describe them as planned rather than completed.

**Safe answer:**

> “The current project produces the research pipeline and model artifacts. FastAPI and React are the planned service and visualization layer.”

## Red Flag 4: “Secure RBAC” and three roles

**Risk:** Current authorization is mainly UI-level, and the Faculty Head tier may not be fully implemented.

**Safe answer:**

> “The prototype implements Firebase Authentication and role-aware navigation for the implemented user flows. Server-side authorization through Security Rules or Cloud Functions is the next hardening step.”

## Red Flag 5: “Accurately classify 8 terrain types”

**Risk:** The system uses unsupervised clustering, not labeled supervised classification.

**Safe answer:**

> “The system identifies eight unsupervised terrain groups. Their semantic names are post-hoc interpretations, and a production version would validate them with expert labels and stronger cluster-alignment logic.”

## Red Flag 6: Independent KMeans before/after comparison

**Risk:** Cluster IDs may not have the same semantic meaning across independently trained models.

**Safe answer:**

> “The current prototype detects changes in learned cluster assignments. A production system would align clusters across dates, use a shared representation, or use a supervised classifier when labels are available.”

## Red Flag 7: “Deployed” or “architected”

**Risk:** The projects may be prototypes, team projects, or locally built applications rather than production services.

**Safe answer:**

> “The project was built and tested as a working prototype. I contributed to the modules I owned. It is not a production deployment.”

## Red Flag 8: Fabricated or synthetic CFD data

**Risk:** The project history contains an invalid synthetic expansion that was rejected.

**Safe answer if asked:**

> “During validation, some non-CFD-derived synthetic expansion was identified and rejected because it was not traceable to real simulations. The dataset was rebuilt with simulation IDs, case paths, and VTK paths. I value data provenance over making the dataset appear larger.”

## Red Flag 9: Unsupported RAG, vector database, or LLM project experience

**Risk:** These topics appear in the preparation notes, but they are not part of the submitted resume.

**Rule:** Do not describe them as personal projects unless you actually built and can explain them. You may discuss basic LLM concepts academically, but do not claim hands-on experience that is not on your resume.

## Red Flag 10: “No experience” answer

**Risk:** Saying “I don't know” without showing an approach can look weak.

**Safe answer:**

> “I have not implemented that exact component, but the closest experience I have is X. I would clarify the requirement, study the relevant interface, build a small prototype, and validate it with tests and edge cases.”

---

# 10. Tough Mock Interview Questions

## Q1. Your resume says the Microclimate project predicts wind flow. Is it actually a production system?

**Answer:**

> “No. It is a research prototype. The strongest completed part is the data and modeling pipeline, including OpenFOAM data generation, physics-informed training, and leave-one-archetype-out evaluation. The serving API and dashboard are the next layer.”

## Q2. You say the model is 180x faster. Is that fair?

**Answer:**

> “It is a rough comparison under the measured workload: approximately 3,600 seconds for a simulation versus approximately 20 seconds for model inference. It is not a universal production guarantee. I would report the hardware, preprocessing time, input size, and whether the measurement includes batching.”

## Q3. Why not use deep learning only?

**Answer:**

> “A data-only model can fit the observed points but may violate the governing equations and generalize poorly. The physics term provides a constraint that is especially useful when the available CFD dataset is small or when the model sees a new urban archetype.”

## Q4. If there are only 11 archetypes, how can you claim the model works for all New York City buildings?

**Answer:**

> “The claim is a modeling approximation, not exact equivalence for every building. Each building is assigned to a representative morphology archetype, and the model predicts behavior for that archetype. The limitation is that a single archetype cannot capture every geometric detail, so broader validation is needed.”

## Q5. Your terrain detector uses unsupervised clustering. How can you call the clusters terrain types?

**Answer:**

> “The system detects terrain-like groups, and I interpret representative clusters using their spectral and visual characteristics. It should not be confused with a supervised classifier trained on expert-labeled terrain classes.”

## Q6. Why did you choose independent KMeans?

**Answer:**

> “Independent KMeans lets each image form its own local groups and avoids forcing all locations into one global clustering. The trade-off is that cluster IDs are not semantically aligned, so I would add cluster matching or a shared representation for a stronger production version.”

## Q7. Is ClubVerse secure?

**Answer:**

> “It has Firebase Authentication and role-aware application behavior, but the current prototype is not equivalent to a fully server-enforced authorization system. I would not claim production-grade security until permissions are enforced through Security Rules or trusted backend functions.”

## Q8. Why did you not implement the Faculty Head role completely?

**Answer:**

> “The role was part of the design, but the current implementation focused on the Member and Club Head workflows. I would describe it as a planned role rather than claim that it is fully operational.”

## Q9. Which project was the most collaborative?

**Answer:**

> “All three were team projects. Microclimate required collaboration between data processing, simulation, and modeling; Terrain required agreeing on data formats and evaluation; ClubVerse required coordinating Flutter screens, Firebase data, and user roles. I focused on my assigned modules and documented interfaces so the team could integrate them.”

## Q10. What would you do if you discovered a fabricated result in a project?

**Answer:**

> “I would not include it. I would preserve the evidence, mark the result invalid, rebuild the dataset from traceable sources, document the correction, and communicate the issue clearly. In a banking environment, data integrity is more important than producing an impressive-looking result.”

This answer is especially suitable for HSBC because integrity and responsibility are important values.

---

# 11. One-Minute Project Answer Template

Use this for any project:

> “The problem was **[problem]**. I contributed to **[specific contribution]**. The architecture was **[main components and data flow]**. The main technical challenge was **[challenge]**, which I solved by **[action]**. The result was **[verified result]**. The current limitation is **[honest limitation]**, and the next improvement would be **[improvement]**.”

## Example: SMTG

> “The problem was that meeting knowledge was lost after the call. I contributed to the full-stack meeting lifecycle, including custom agent creation, RAG document ingestion, Stream webhook orchestration, and Inngest post-meeting processing. The architecture used Next.js, tRPC, PostgreSQL with pgvector, Stream Video/Chat, and OpenAI APIs. The main challenge was grounding the realtime agent in user documents while keeping summaries asynchronous and retryable. The current limitations are in-app retrieval instead of indexed vector search, prompt stuffing instead of per-turn retrieval, and security hardening around guest access and uploads. The next improvements are HNSW-backed retrieval, stronger evaluation, and centralized authorization.”

## Example: Microclimate

> “The problem was that full urban CFD simulations are expensive. I contributed to the data and modeling pipeline for a fast surrogate model. The architecture combined NYC geospatial data, morphology clustering, OpenFOAM simulation outputs, and a PINN. The major challenge was generalizing to unseen urban geometries, which we addressed with a physics-informed loss and archetype-level validation. The model showed improved leave-one-archetype-out performance when physics constraints were enabled, and inference was much faster than the full simulation. The current limitation is that the project uses simplified archetypes and steady-state RANS, so more geographic and physical validation is required.”

## Example: Terrain

> “The problem was detecting terrain changes without a large labeled dataset. I contributed to the geospatial preprocessing and unsupervised representation pipeline. Rasterio extracted aligned patches from GeoTIFF imagery, a four-channel ResNet-50 processed RGB plus NIR, and SimCLR learned representations without terrain labels. KMeans then produced terrain-like groups for before-and-after comparison. The main limitation is that independent cluster IDs are not automatically semantically aligned, so a production version would add cluster matching and stronger evaluation.”

## Example: ClubVerse

> “The problem was managing college-club information and workflows across multiple platforms. I contributed to the Flutter application and Firebase-based user flows. The app used Firebase Authentication, Firestore user documents, role-aware navigation, and screens for events, memberships, announcements, and collaboration. The main limitation is that some authorization is still application-level and some prototype data is local or hardcoded. Production improvements would include Security Rules, Cloud Functions, persistent collaboration requests, dynamic club data, and automated tests.”

---

# 12. Final Cheat Sheet

## Your strongest selling points

- 330-plus LeetCode problems and 1670 maximum rating.
- GPA of 8.02.
- Four technically different projects.
- Experience with Next.js, React, TypeScript, tRPC, PostgreSQL, pgvector, Inngest, Stream, OpenAI APIs, Python, PyTorch, OpenFOAM, PINNs, SimCLR, KMeans, Rasterio, Flutter, and Firebase.
- CCNA foundation for networking questions.
- Ability to discuss data validation, model limitations, architecture, and trade-offs.

## Your biggest interview threats

- Overstating “unique” CFD environments.
- Incorrectly describing the PINN physics residual.
- Claiming FastAPI/React are complete when they are planned.
- Claiming secure server-side RBAC when it is mostly UI-level.
- Claiming unsupervised clusters are verified terrain classes.
- Ignoring cluster-alignment limitations.
- Claiming sole ownership of team projects.
- Naming technologies you cannot explain.
- Claiming you built the LLM, WebRTC, or video infrastructure rather than integrating hosted services.
- Quoting SMTG metrics such as accuracy, cost, model names, or token expiry without verifying the current code.
- Claiming SMTG has production-scale users or an uptime SLA.

## Interview rule

When in doubt, use:

> “The resume summarizes the overall project. More precisely, **[accurate detail]**. The current prototype has **[limitation]**, and the production improvement would be **[next step]**.”

That is more convincing than inventing a perfect answer because it shows engineering judgment, precision, and ownership.
