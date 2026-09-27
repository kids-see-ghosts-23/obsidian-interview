---
share_link: https://share.note.sx/hg4iv9z1#puc29VOldJIryb8chk0zQJRFjsQNUJ5hjN54AQG33Jc
share_updated: 2026-09-04T00:25:04+05:30
---
# Machine Learning & AI — First-Person Answers

> The JD explicitly asks for AI/LLM awareness — the AI section at the bottom is your differentiator. Most candidates can't answer these.

---

## ML Fundamentals

## Q: What's the difference between supervised and unsupervised learning?

"Supervised learning trains on labeled examples — inputs with known answers — to predict future outputs: price prediction, churn classification. Unsupervised learning finds structure in unlabeled data: clustering, like my terrain project where KMeans found terrain types with no labels. In practice, semi-supervised — a little labeling plus a lot of unlabeled data — is often the best of both."

## Q: What is overfitting? How do you detect and fix it?

"Overfitting is when the model memorizes the training data — noise included — so it performs great on training but poorly on new data. I detect it by comparing train and validation performance: big gap = overfitting. Fixes: more data, regularization, dropout, early stopping, cross-validation, or a simpler model. It's the most common ML failure, so I always watch the train–validation gap."

## Q: What is the bias-variance trade-off?

"Bias is error from wrong assumptions — underfitting, like using a line for a curved relationship. Variance is error from sensitivity to the training sample — overfitting. They trade off: more complex models lower bias but raise variance. The goal is the sweet spot — simple enough to generalize, complex enough to capture the real pattern. Cross-validation is how I find that spot."

## Q: Why do we split data into train, validation, and test?

"Train to fit the model, validation to tune hyperparameters, test — touched only once, at the very end — to measure true generalization. If I tune on the test set, I'm overfitting to it without knowing. For imbalanced data, I use a stratified split so each set keeps the class proportions."

## Q: What is cross-validation?

"It's resampling the data into multiple train/validation folds — train on k−1 folds, validate on the remaining one, rotate, and average the results. It uses the data more efficiently and gives a more reliable performance estimate than one fixed split. I'd use it when data is limited."

## Q: Explain precision, recall, and F1. When does accuracy lie?

"Precision: of the items I predicted positive, how many were actually positive — guards against false positives. Recall: of the actually positive items, how many I caught — guards against false negatives. F1 is their harmonic mean. Accuracy lies when classes are imbalanced — if 99% of transactions are legit, a model that flags nothing is 99% accurate but useless. For fraud detection, recall matters more; for spam filtering, precision matters more."

## Q: Walk me through KMeans. How do you choose k?

"Steps: pick k, initialize k centroids, assign every point to its nearest centroid, recompute each centroid as the mean of its points, and repeat until assignments stop changing. I choose k with the elbow method — where adding clusters stops meaningfully reducing within-cluster distance — or the silhouette score, which measures how well-separated clusters are. Its weaknesses: assumes spherical, similar-sized clusters; sensitive to initialization and outliers; and requires scaled features, since it's distance-based."

## Q: What is gradient boosting? How does XGBoost differ from LightGBM?

"Gradient boosting trains many weak decision trees *sequentially*, each one correcting the errors of the previous trees — the model learns from its own mistakes. XGBoost and LightGBM are the two big implementations. XGBoost grows trees level-wise and is a great default on small-to-medium datasets. LightGBM grows leaf-wise and uses histogram-based binning, so it's significantly faster on large datasets. In my microclimate project I used them as [FILL: baselines / comparison models] against the PINN."

## Q: What is a random forest?

"It's an ensemble of many decision trees, each trained on a random bootstrap sample and a random subset of features, then averaged. Each tree overfits a bit, but averaging cancels the noise — the classic variance-reduction trick. It's robust and needs little tuning, which makes it a strong baseline."

## Q: Do tree models need feature scaling? What about KMeans?

"Trees don't — they split on thresholds, so scale doesn't matter. Distance-based models like KMeans and k-NN absolutely do, because one feature with large values would dominate the distance calculation. In my terrain project, I standardized the extracted features before clustering."

## Q: How would you handle imbalanced data?

"First, decide whether accuracy is even the right metric — usually precision/recall or F1 matters more. Then options: oversample the minority class, undersample the majority, use class weights in the loss, or use algorithms robust to imbalance. I'd also check the business cost — what a false positive vs false negative actually costs the client."

## Q: What is the confusion matrix?

"It's a 2×2 table of predicted vs actual: true positives, true negatives, false positives, and false negatives. Everything — accuracy, precision, recall — derives from it. I always look at it rather than a single number, because it shows *where* the model errs, not just how much."

---

## AI / LLM Questions *(the differentiator — JD asks for these)*

## Q: How does ChatGPT work? Explain it simply.

"At its core, it's a large neural network trained to predict the next token — roughly the next word — given the text before it, on an enormous amount of internet text. The architecture is a transformer, whose key idea is *attention*: when generating each word, the model weighs which earlier words matter most. It's then fine-tuned with human feedback — RLHF — so its answers are helpful and safe. Importantly, it doesn't 'know' facts or have intent — it produces the most plausible continuation, which is why it can be confidently wrong."

## Q: What is a large language model? How does tokenization work?

"An LLM is a model trained on massive text to predict text. Text is broken into tokens — subword units, not whole words — so rare words can be represented as combinations of common pieces. The model processes tokens through many transformer layers, each refining a representation of meaning using attention."

## Q: What is prompt engineering? Give me an example of a good prompt.

"A prompt is the instruction and context you give the model, and prompt engineering is designing it to get reliable output. A good prompt is specific: give the model a role, the context, the desired format, and an example. For instance, instead of 'summarize this', I'd say: 'You are a data analyst. Summarize this sales report in 3 bullet points, each under 20 words, and flag any anomaly you see.' Adding an example of the output format dramatically improves consistency."

## Q: What is hallucination, and how do you mitigate it?

"Hallucination is when the model confidently generates false information — it's plausible-sounding but wrong, because the model optimizes for plausible text, not truth. Mitigations: ground the model in retrieved documents — RAG — so it answers from sources; ask it to cite where it got each claim; verify outputs against data; and keep a human in the loop for high-stakes decisions. For client work, I'd never let an LLM output go to a client unverified."

## Q: What is RAG?

"Retrieval-augmented generation: instead of the model relying only on its training memory, you first retrieve relevant documents from a knowledge base — client data, internal docs — and feed them to the model as context, so its answer is grounded in those documents. It reduces hallucination and lets the system answer from private, up-to-date data without retraining."

## Q: What is bias in AI, and how do you address it?

"AI models learn patterns from training data, and if that data contains human biases — stereotypes, historical discrimination — the model amplifies them. A hiring model trained on past hires might learn to penalize certain groups. Mitigations: audit training data for representativeness, measure fairness metrics across groups, test for disparate outcomes, and have clear responsible-AI guidelines — plus human accountability for decisions the model informs."

## Q: What does responsible AI mean to you?

"Three things: privacy — protecting the data the model sees, especially client data; reliability — verifying outputs instead of trusting them, since models can be confidently wrong; and accountability — the model supports a decision, a human owns it. At ZS, that means using AI to accelerate analysis while keeping the client's data safe and the recommendations transparent."

## Q: How would you use AI tools in this role?

"I already use AI assistants to speed up coding, ETL, and documentation. In the role, I'd use them for the same — drafting queries, building prototype models faster, summarizing findings — but I'd validate every output against real data before it reaches a client. The JD mentions prompt design and responsible AI, and that's exactly how I think about it: AI as an accelerator with verification built in."

## Q: What is the difference between AI and ML?

"AI is the broad field of machines doing tasks that need intelligence — reasoning, vision, language. ML is a subset: systems that *learn patterns from data* rather than being explicitly programmed. Deep learning is a further subset — neural networks with many layers. An LLM is deep learning applied to language; it's one technique within AI."

## Q: Have you used any AI tools in your projects?

"Yes — [FILL: honest examples — e.g., I used AI assistants to debug Rasterio ETL code and to scaffold the FastAPI backend, and I use prompt design to draft documentation]. I also understand the underlying models well enough to know where they help and where they need verification."