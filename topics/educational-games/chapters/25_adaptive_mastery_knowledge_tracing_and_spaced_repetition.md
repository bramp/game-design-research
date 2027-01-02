[← Topic Index](../README.md) | [← Previous](./24_intrinsic_integration_vs_chocolate_covered_broccoli.md) | [Next →](./26_synchronous_social_loops_party_quizzes_and_rpg_wrappers.md)

# Chapter 5: Adaptive Mastery, Knowledge Tracing (BKT / IRT / Elo) & Spaced Repetition (SRS) Architectures

> **Executive Thesis:** Intrinsic mechanical integration answers *how* a learner interacts with a concept; **adaptive mastery and spaced-repetition engines answer *which* problem to serve, *at what difficulty*, and *when to bring it back before forgetting erases it***. Production learning systems cleanly decouple **three distinct mathematical problems**: (1) **Knowledge Tracing & Ability Estimation** (*What latent skills does the learner hold right now?*), (2) **Forgetting & Memory Scheduling** (*When will recall probability drop to our target threshold?*), and (3) **Session Generation & Pacing** (*How do we keep the learner near the ~85% optimal error band without boring speedrunners or crushing novices?*). Over-engineering a black-box neural tracer before collecting clean skill-tagged telemetry—or misaligning adaptive difficulty with retention KPIs—systematically produces "gaming the system," false competence, and hidden churn.

---

## 1. The Optimal-Challenge Target: Why Adaptivity Exists

Every adaptive learning architecture attempts to operationalize a mathematical sweet spot. In a widely cited *Nature Communications* paper, **Robert C. Wilson, Amitai Shenhav, Mark Straccia, and Jonathan D. Cohen** (2019) proved the **Eighty-Five Percent Rule for Optimal Learning**: across a broad class of stochastic-gradient-descent and biologically plausible perceptual/associative learners, training speed maximizes when the learner succeeds approximately **85% of the time** (an error rate near **15%**) ([PubMed, 2019](https://pubmed.ncbi.nlm.nih.gov/31690723/); [PMC6831579](https://pmc.ncbi.nlm.nih.gov/articles/PMC6831579/)). Too easy (`> 95%` accuracy), and prediction error carries negligible information; too hard (`< 60%` accuracy), and error signals become noisy while learner frustration spikes.

Note that practical production systems tune this target upward or downward depending on *affective stakes* and *session context*:
- ***Maths Garden*** (Dutch adaptive arithmetic platform) deliberately samples problems around a **`0.75` mean success probability** to preserve brisk momentum and balance speed-bonus scoring ([Klinkenberg, Straatemeier & van der Maas, 2011 / GameComponents](https://www.gamecomponents.eu/content/71/computer-adaptive-practice-of-maths-ability-using-a-new-item-response-model-for-on-the-fly-ability-and-difficulty-estimation)).
- **Spaced repetition schedulers** (*Anki* / *FSRS*) default to **`0.90` desired retention** (`R = 0.90`), because pushing desired retention above `0.95` causes daily review workloads to explode super-linearly ([Memly FSRS-6 Guide, 2026](https://memly.ai/en/blog/memly-fsrs6-algorithm)).

```mermaid
flowchart LR
    OBS["Learner Event Stream\n(Correctness, Latency, Hints)"] --> KT["1. Skill / Ability Model\n(BKT / IRT / Elo / Birdbrain)"]
    OBS --> SRS["2. Memory Decay Model\n(SM-2 / HLR / FSRS-DSR)"]
    KT --> SG["3. Session Generator\n(Target ~75%-85% Band)"]
    SRS --> SG
    SG --> UI["Next Game Level / Exercise"]
    UI --> OBS
```

*Figure 5.1 — Reference closed-loop architecture separating **ability estimation** (what is mastered), **memory scheduling** (what is decaying), and **policy selection** (what to serve next).*

---

## 2. Bayesian Knowledge Tracing (BKT): The Two-State Hidden Markov Model

Introduced by **Albert T. Corbett and John R. Anderson** (1994) in *User Modeling and User-Adapted Interaction* to power CMU's ACT Programming / LISP Tutor, **Bayesian Knowledge Tracing (BKT)** remains the most interpretable, sample-efficient, and audit-friendly mastery model in educational software ([The Research Ninja, 2018](https://www.theresearch.ninja/2018/05/knowledge-tracing-modeling-acquisition.html); [EDM 2025 Concept Drift Paper](https://educationaldatamining.org/EDM2025/proceedings/2025.EDM.doctoral-consortium-papers.255/index.html)).

### 2.1 Exact Mathematical Specification

BKT treats each independent **Knowledge Component (KC)**—a discrete production rule such as *"subtract constant from both sides"* or *"apply distributive law"*—as a binary **Hidden Markov Model (HMM)** with two latent states at discrete opportunity step `t`: `Unlearned` (`0`) and `Learned` (`1`).

The classical four-parameter model is defined per KC by:

- `P(L_0)`: Prior probability that the learner already mastered the KC before the first attempt.
- `P(T)`: Transition probability of moving from `Unlearned` to `Learned` after a single practice opportunity (classic BKT assumes no forgetting: `P(L_t = 0 | L_{t-1} = 1) = 0`).
- `P(G)`: **Guess** probability—emitting a correct response (`C_t = 1`) despite being in the `Unlearned` state.
- `P(S)`: **Slip** probability—emitting an incorrect response (`C_t = 0`) despite being in the `Learned` state.

```mermaid
stateDiagram-v2
    [*] --> Unlearned: "P(L_0) complement"
    [*] --> Learned: "P(L_0)"
    Unlearned --> Learned: "P(T) (Learn)"
    Unlearned --> Unlearned: "1 - P(T)"
    Learned --> Learned: "1.0 (No forgetting in classic BKT)"
```

**Observation (Emission) Posterior Update.** Given the prior mastery belief before opportunity `t`, $P(L_{t-1})$, and the observed binary response $C_t \in \{0, 1\}$, BKT applies Bayes' rule to compute the posterior mastery estimate $P(L_{t-1} \mid C_t)$:

$$P(L_{t-1} \mid C_t = 1) = \frac{P(L_{t-1})(1 - P(S))}{P(L_{t-1})(1 - P(S)) + (1 - P(L_{t-1}))P(G)}$$

$$P(L_{t-1} \mid C_t = 0) = \frac{P(L_{t-1})P(S)}{P(L_{t-1})P(S) + (1 - P(L_{t-1}))(1 - P(G))}$$

**Latent State Transition Update.** After observing the response and delivering instructional feedback, the learner may transition from `Unlearned` to `Learned` with probability `P(T)`:

$$P(L_t) = P(L_{t-1} \mid C_t) + \bigl(1 - P(L_{t-1} \mid C_t)\bigr) P(T)$$

**Next-Opportunity Prediction.** Before the learner sees item `t + 1` on the same KC, the probability of a correct response is:

$$P(C_{t+1} = 1) = P(L_t)(1 - P(S)) + \bigl(1 - P(L_t)\bigr)P(G)$$

A classic mastery-learning stopping rule advances the learner to the next curriculum node once `P(L_t) ≥ 0.95`.

### 2.2 Strengths, Parameter Degeneracy & Individualized BKT

Why do production K–8 tutors still rely on BKT thirty years later?
1. **Transparency for Parents & Designers:** Every state probability `P(L_t)` maps directly to a human-readable progress bar (*"Adding Fractions: 91% mastered"*).
2. **Low Data Requirements:** With only four scalar parameters per KC, BKT generalizes immediately on small indie games without requiring millions of logged sessions.
3. **Closed-Form Real-Time Inference:** Each update executes in constant `O(1)` time on-device—ideal for offline tablets or browser games.

However, standard BKT exhibits **three serious engineering flaws**:
- **The Identifiability Problem:** **Beck and Chang** (2007) famously demonstrated that wildly different parameter tuples `(P(L_0), P(T), P(G), P(S))` can fit identical response logs equally well—including absurd "degenerate" solutions where `P(S) > 0.5` (meaning mastered students get items wrong *more often* than novices) ([Beck & Chang, 2007 / cited in ERIC ED560760](http://files.eric.ed.gov/fulltext/ED560760.pdf)). Production engineers must constrain `P(G) < 0.5` and `P(S) < 0.3` (typically tighter for open-ended inputs vs. 4-choice MCQs).
- **No Item Difficulty & No Cross-Skill Transfer:** Classic BKT assumes `3 + 4` and `487 + 965` measure the same KC identically, and treats every KC as mathematically independent.
- **No Learner-Specific Priors:** **Yudelson, Koedinger, and Gordon** (2013) addressed this via **Individualized BKT (IBKT)**, introducing student-specific `P(L_0)` and `P(T)` offsets that dramatically improved fit over single-global-parameter BKT ([Yudelson, Koedinger & Gordon, 2013 / EDM Survey](https://arxiv.org/html/2201.06953); [ERIC ED560760](http://files.eric.ed.gov/fulltext/ED560760.pdf)).

---

## 3. Neural Knowledge Tracing: DKT, SAKT & The Interpretability Trade-Off

In 2015, Stanford researchers **Chris Piech et al.** launched the deep-learning wave in educational data mining with **Deep Knowledge Tracing (DKT)** at NeurIPS ([arXiv:1506.05908](https://arxiv.org/abs/1506.05908); [NeurIPS 2015 PDF](https://proceedings.neurips.cc/paper_files/paper/2015/file/bac9162b47c56fc8a4d2a519803d51b3-Paper.pdf)). DKT replaced discrete two-state HMMs with an **LSTM / RNN** that ingests the full chronological sequence of `(exercise_id, correctness)` interactions and outputs a probability vector predicting future success across *every* exercise simultaneously.

Four years later, **Shalini Pandey and George Karypis** (2019) introduced **Self-Attentive Knowledge Tracing (SAKT)**, replacing sequential recurrence with Transformer-style causal self-attention ([arXiv:1907.06837](https://arxiv.org/html/1907.06837v1); [ERIC ED599186](https://files.eric.ed.gov/fulltext/ED599186.pdf)). Rather than compressing all history into one bottleneck hidden vector, SAKT queries past interactions directly using attention weights—reporting an average **4.43% AUC improvement** across benchmark datasets while parallelizing training an order of magnitude faster than RNNs.

### 3.1 The Sobering Reality Check: Khajah, Lindsey & Mozer (2016)

Before any startup CTO allocates six figures to Transformer-based KT, they must read **Mohammad Khajah, Robert V. Lindsey, and Michael C. Mozer** (2016), *"How Deep is Knowledge Tracing?"* ([arXiv:1604.02416](https://arxiv.org/abs/1604.02416); [EDM 2016 PDF](https://www.educationaldatamining.org/EDM2016/proceedings/paper_144.pdf)). Re-evaluating DKT against *properly extended* BKT variants incorporating **recency/forgetting, skill-discovery, and per-item/student effects**, Khajah et al. found that **nearly all of DKT's headline advantage stemmed from modeling cross-skill recency and item heterogeneity rather than mystical deep representations**.

Additional production limits plague pure neural KT:
1. **Wavering / Non-Monotonic Predictions:** Standard DKT can emit *lower* predicted mastery for a KC immediately after a student answers it *correctly*, breaking UX trust on mastery bars.
2. **Poor Concept Interpretability:** Because knowledge sits in a dense continuous hidden vector (unless augmented with key-value concept slots like DKVMN), curriculum authors cannot easily inspect *why* a student was routed backward.
3. **Concept Drift Sensitivity:** Recent ASSISTments longitudinal analysis (2019–2024) established that **more complex KT models suffer more severe performance degradation under concept drift**—such as post-pandemic curriculum shifts or new UI layouts ([EDM 2025](https://educationaldatamining.org/EDM2025/proceedings/2025.EDM.doctoral-consortium-papers.255/index.html)).

**Rule of Thumb:** Unless your product generates `> 10 million` labeled interaction events across a densely interconnected skill graph, **parameterized BKT, IRT, or Elo** outperforms black-box neural KT in stability, cold-start behavior, and auditability.

---

## 4. Psychometrics & Online Rating: IRT (1PL/2PL/3PL), *Maths Garden* Elo & Duolingo *Birdbrain*

While BKT originated in cognitive tutoring for *procedural acquisition*, **Item Response Theory (IRT)** originated in psychometrics (Rasch, 1960; Birnbaum, 1968; Lord & Novick, 1968) to measure *latent continuous ability* ($\theta$) on the exact same numerical logit scale as *item difficulty* (`b`) ([MerQur IRT Reference](https://sekizgenacademy.com/merqurplus/en/kitap/temel/091.html); [LotusArise IRT Overview](https://lotusarise.com/item-response-theory-psychology-optional/); [PMC5978598](https://pmc.ncbi.nlm.nih.gov/articles/PMC5978598/)).

### 4.1 The 1PL (Rasch), 2PL & 3PL Logistic Equations

For learner `i` with latent ability $\theta_i$ attempting item `j` (binary outcome $X_{ij} \in \{0, 1\}$):

**1-Parameter Logistic (1PL / Rasch Model):** Assumes all items share identical discrimination slope (`a = 1`). When $\theta_i = b_j$, probability of success is exactly `0.50`:

$$P(X_{ij} = 1 \mid \theta_i, b_j) = \frac{1}{1 + \exp\bigl(-(\theta_i - b_j)\bigr)}$$

**2-Parameter Logistic (2PL Model):** Adds item **discrimination** $a_j$ (slope steepness at $\theta_i = b_j$ equals $a_j / 4$), capturing how sharply an item separates novices from experts:

$$P(X_{ij} = 1 \mid \theta_i, a_j, b_j) = \frac{1}{1 + \exp\bigl(-a_j(\theta_i - b_j)\bigr)}$$

**3-Parameter Logistic (3PL Model):** Adds lower-asymptote **pseudo-guessing** $c_j$ (essential for 4-option multiple-choice quizzes, where random guessing yields $c_j \approx 0.25$):

$$P(X_{ij} = 1 \mid \theta_i, a_j, b_j, c_j) = c_j + \frac{1 - c_j}{1 + \exp\bigl(-a_j(\theta_i - b_j)\bigr)}$$

Classical IRT requires expensive offline batch calibration (marginal maximum likelihood / EM). **Consumer games need real-time, on-the-fly updates as content ships daily.**

### 4.2 *Maths Garden* (2011): Real-Time Elo-IRT With Response-Time Scoring

**Sharon Klinkenberg, Marthe Straatemeier, and Han L. J. van der Maas** (2011) cracked online game calibration in *Computers & Education* by adapting **Arpad Elo's chess rating system** directly into the Rasch model for the Dutch *Maths Garden* platform ([GameComponents Abstract](https://www.gamecomponents.eu/content/71/computer-adaptive-practice-of-maths-ability-using-a-new-item-response-model-for-on-the-fly-ability-and-difficulty-estimation); [CRAN `meow` Package Documentation](https://cran.r-project.org/web/packages/meow/refman/meow.html)).

Whenever a child solves an arithmetic item, *both* the child's ability $\theta_i$ and the item's difficulty $b_j$ update symmetrically in real time:

$$\theta_i^{\text{new}} = \theta_i + K_\theta \bigl(S_{ij} - E(S_{ij})\bigr)$$

$$b_j^{\text{new}} = b_j - K_b \bigl(S_{ij} - E(S_{ij})\bigr)$$

Crucially, *Maths Garden* replaced binary `{0, 1}` scoring with a **High Speed High Stakes (HSHS) continuous score** $S_{ij}$ combining **accuracy and response time** (with a countdown coin bar penalizing slow guesses and rewarding confident mastery). Over ten months, **3,648 children completed more than 3.5 million arithmetic problems**—and strikingly, completed **33% of them voluntarily outside school hours** ([Klinkenberg et al., 2011](https://www.gamecomponents.eu/content/71/computer-adaptive-practice-of-maths-ability-using-a-new-item-response-model-for-on-the-fly-ability-and-difficulty-estimation)).

### 4.3 Production Scale: Duolingo *Birdbrain* vs. *Brilliant*'s Interactive Diagnostics

Two contemporary consumer leaders illustrate how IRT/Elo principles diverge across **high-volume micro-drill platforms** vs. **conceptual interactive tutoring**:

![iOS App Store promotional screenshot of Duolingo showing the Courses selector modal listing Spanish, French, German, Italian, Japanese alongside Chess, Math, and Music, with orange banner "learn 40+ languages"](../screenshots/duolingo_ios_01.jpg)

*Figure 5.2 — Contemporary iOS/iPadOS App Store promotional screenshot for **Duolingo** (post-expansion catalog listing; promotional modal, not the adaptive lesson UI). Notice the heterogeneous domains sitting under one shell: 40+ languages plus **Chess**, **Math**, and **Music**—each demanding structurally distinct skill graphs and item-difficulty calibrations inside the shared **Birdbrain** / Session Generator infrastructure.*

Introduced publicly in October 2020 by **Klinton Bicknell, Ph.D.** and **Claire Brust, Ph.D.**, **Duolingo *Birdbrain*** estimates both learner ability and exercise difficulty to feed Duolingo's real-time *Session Generator* ([Duolingo Blog, 2020](https://blog.duolingo.com/learning-how-to-help-you-learn-introducing-birdbrain/); [Duolingo Efficacy Overview, 2024](https://blog.duolingo.com/how-well-does-duolingo-work/)). Its documented evolution provides a textbook blueprint for scaling adaptivity safely ([IndiaAI Interview with Bicknell, 2022](https://indiaai.gov.in/article/duolingo-s-klinton-bicknell-on-ai-creating-high-quality-learning-experiences); [Indus AI Case Study, 2026](https://indusai.academy/blog/duolingo-ai-case-study); [Dr. Philippa Hardman Substack, 2025](https://drphilippahardman.substack.com/p/duolingos-ai-revolution)):

- **Birdbrain V1 (2020):** Logistic regression inspired by IRT/Rasch modeling—summing component exercise features (vocabulary items, exercise type) and updating scalar learner ability online after every attempt like a generalized Elo rating.
- **Birdbrain V2 (2022+):** Replaced the scalar ability estimate with a **recurrent neural network (LSTM)** compressing each learner's history into a **40-dimensional latent vector**, allowing the engine to distinguish, for instance, *strong vocabulary vs. weak past-tense morphology*.
- **Engineering Latency & Scale:** Duolingo rewrote its Session Generator in Scala, cutting lesson assembly latency from **`750 ms` down to `14 ms`** to support **over 1 billion daily exercises** (cited at `~1.25B` daily exercises by 2025 analyses; **58.7M DAUs** and **12.7M paid subscribers** in Q2 2026 per [AI Engineer](https://ai.engineer/orgs/duolingo)). Crucially, every Birdbrain revision ships in **shadow mode** first (logging predictions offline without affecting users) before graduating to live A/B tests measuring *both* learning accuracy and next-day retention.
- **Multi-Domain Reality (Figure 5.2):** Adding *Chess*, *Math*, and *Music* alongside 40+ languages forces *Birdbrain*-class pipelines away from language-only n-grams toward *domain-agnostic exercise graphs* where Elo/IRT handles cold-start tasks cleanly while LLMs draft rule-constrained exercises filtered automatically by predicted difficulty ([Duolingo Blog, 2023](https://blog.duolingo.com/large-language-model-duolingo-lessons/)).

Now contrast Duolingo's binary-scored exercise feed with ***Brilliant***:

![Vertical iOS App Store promotional screenshot of Brilliant showing headline "Your personal tutor for math and coding", algebraic expression (x + 4)(y + 2), glowing mint-green interactive area model partitioned into yx, 4y, 2x, and 8 tiles, and a green single-eyed mascot saying "Let's visualize this equation."](../screenshots/brilliant_ios_01.jpg)

*Figure 5.3 — Contemporary iOS App Store promotional screenshot for **Brilliant: Learn Math & Coding** illustrating an interactive **binomial area-model visualization** for `(x + 4)(y + 2)` partitioned into color-coded sub-regions (`yx`, `4y`, `2x`, `8`) with a draggable resize handle.*

Look at what Figure 5.3 exposes for adaptive engineers: when a learner drags the corner handle of an area model to expand `(x + 4)(y + 2)`, **binary `{0, 1}` tracing throws away 90% of the diagnostic signal**. A student who omits `4y` or mis-multiplies `2x` isn't simply "wrong"—they exhibit a *specific structural misconception* (incomplete distribution). Interactive STEM apps therefore pair **IRT/BKT macro-sequencing** between lessons with **rule-based misconception detectors** inside each interactive widget.

---

## 5. The Science & Mathematics of Spaced Repetition (SRS): 1885–2026

Knowledge tracing models *acquisition*; **Spaced Repetition Systems (SRS)** exploit the **spacing effect** (distributed practice outperforms massed cramming) and the **testing effect** (active retrieval outperforms passive re-reading; Karpicke & Roediger, 2008) to combat memory decay ([Taalhammer, 2026](https://www.taalhammer.com/spaced-repetition-the-power-of-repetition/)).

### 5.1 From Ebbinghaus (1885) to Leitner (1972)

- **Hermann Ebbinghaus (1885):** Quantified the exponential-like **forgetting curve** on nonsense syllables—demonstrating rapid initial decay followed by a long tail.
- **Cecil Alec Mace (1932):** Turned description into prescription in *The Psychology of Study*, recommending expanding revision intervals (`1, 2, 4, 8 days`) ([Taalhammer, 2026](https://www.taalhammer.com/spaced-repetition-the-power-of-repetition/)).
- **Sebastian Leitner (1972):** Popularized the physical **Leitner Box** in *So lernt man lernen*—discrete cardboard compartments where correct cards advance to slower-frequency boxes and missed cards drop back to Box 1. Paper brought per-item spacing to classrooms, but lacked continuous decay estimation.

### 5.2 SuperMemo SM-2 (1987 / 1990): The Industry Workhorse

In December 1987, Polish researcher **Piotr Woźniak** wrote the first SuperMemo computer program (Turbo Pascal 3.0) and openly published **Algorithm SM-2** in his 1990 master's thesis ([SuperMemo Primary Article, 1990](https://www.supermemo.com/en/blog/application-of-a-computer-to-improve-the-results-obtained-in-working-with-the-supermemo-method); [Wikipedia: SuperMemo](https://en.wikipedia.org/wiki/SuperMemo)). SM-2 assigns every card an **Easiness Factor (`EF`)** initialized to `2.5` (floored at `1.3`) and schedules inter-repetition intervals (in days) as:

$$I(1) = 1, \qquad I(2) = 6, \qquad I(n) = \lceil I(n - 1) \cdot EF \rceil \quad (n > 2)$$

After each recall, the learner self-grades quality `q ∈ {0, 1, 2, 3, 4, 5}`, updating `EF` via Woźniak's quadratic heuristic:

$$EF' = \max\!\Bigl(1.3,\; EF + \bigl(0.1 - (5 - q)\bigl(0.08 + (5 - q)\cdot 0.02\bigr)\bigr)\Bigr)$$

Note two classic **SM-2 failure modes** well documented by modern benchmarks ([Taskade SRS Overview, 2026](https://www.taskade.com/blog/spaced-repetition-explained); [Mikey Does SM-2 Glossary](https://mikeydoes.com/glossary/sm-2/)):
1. **"Ease Hell":** Scoring `q = 3` (correct with hesitation) subtracts `0.14` every single time; a few early stumbles clamp a card permanently at `EF = 1.3`, trapping the learner in exhausting micro-reviews even after mastery stabilizes.
2. **Catastrophic Lapse Reset:** Any grade `q < 3` resets the interval all the way back to `I(1) = 1 day`, discarding residual memory trace—treating a card forgotten once after 15 successful reviews identically to a brand-new word.

### 5.3 Half-Life Regression (HLR): Settles & Meeder (ACL 2016)

In a landmark **ACL 2016** paper, Duolingo researchers **Burr Settles and Brendan Meeder** replaced fixed heuristics with **Half-Life Regression (HLR)**, trained on millions of real Duolingo learner logs ([Duolingo Research PDF](https://research.duolingo.com/papers/settles.acl16.pdf); [ACL Anthology P16-1174](https://aclanthology.org/P16-1174/)). HLR defines the recall probability `p` after lag time $\Delta$ (days since last review) as an exponential decay governed by item-specific **half-life** `h` (the interval at which recall drops to `50%`):

$$p = 2^{-\Delta / h}, \qquad \hat{h}_{\Theta}(\mathbf{x}) = 2^{\Theta \cdot \mathbf{x}}$$

Here $\mathbf{x}$ encodes learner-history features (count of prior correct/incorrect exposures, lexeme linguistic features), and weights $\Theta$ are trained via regularized regression combining recall-probability error, half-life error (clamped empirically from observed lag and outcome), and L2 regularization. Deploying HLR drove measurable improvements in Duolingo retention and open-sourced a benchmark dataset that catalyzed the next generation of memory models ([Duolingo Blog, 2016](https://blog.duolingo.com/how-we-learn-how-you-learn/)).

Yet HLR had a major structural blind spot later diagnosed by MaiMemo researchers: **it ignored the *time-series interval sequence***—treating ten correct reviews crammed in one afternoon similarly to ten spaced across a year ([Ye, Su & Cao, KDD 2022 / ResearchGate](https://www.researchgate.net/publication/369233423_A_Stochastic_Shortest_Path_Algorithm_for_Optimizing_Spaced_Repetition_Scheduling)).

### 5.4 MaiMemo SSP-MMC & FSRS (DSR Model, 2022–2026)

To incorporate true spacing dynamics, **Junyao Ye ("Jarrett Ye"), Jingyong Su, and Yilong Cao** published **SSP-MMC** at **ACM SIGKDD 2022** and extended it with **DHP-HLR / GRU-HLR** in ***IEEE Transactions on Knowledge and Data Engineering* (2023)**, releasing a **220-million-row time-series dataset** from MaiMemo ([IEEE CSDL, 2023](https://www.computer.org/csdl/journal/tk/2023/10/10059206/1LiKKhcXw52); [MaiMemo GitHub](https://github.com/maimemo/SSP-MMC-Plus)). Their framework **reduced recall-prediction error by 64% and scheduling cost by 17%** against baselines.

From that research grew the open-source **Free Spaced Repetition Scheduler (FSRS)**—adopted optionally into *Anki* starting in v23.10 (October 2023) and shipping **FSRS-6** natively by Anki 25.07 (2025) ([Hugging Face OSR](https://huggingface.co/open-spaced-repetition); [Expertium Benchmark](https://expertium.github.io/Benchmark.html); [Memly FSRS-6, 2026](https://memly.ai/en/blog/memly-fsrs6-algorithm)). FSRS operationalizes the **DSR Memory Model**:

- **Difficulty (`D ∈ [1, 10]`):** Intrinsic and learner-perceived item hardness controlling how fast stability grows.
- **Stability (`S`, in days):** Exact interval required for recall probability to decay from `100%` to `90%`.
- **Retrievability (`R ∈ [0, 1]`):** Instantaneous probability of successful recall at elapsed time `t` days since last review.

Unlike Ebbinghaus/HLR's pure exponential curve, **FSRS-6** models forgetting via a **trainable power-law curve** using 21 fitted parameters ($w_0 \dots w_{20}$), where the decay exponent $w_{20}$ adapts per user (default `0.1542`) ([Memly, 2026](https://memly.ai/en/blog/memly-fsrs6-algorithm); [Taalhammer FSRS, 2026](https://www.taalhammer.com/how-fsrs-works/); [Verbamor](https://verbamor.com/blog/fsrs-parameters)):

$$R(t, S) = \left(1 + \text{FACTOR} \cdot \frac{t}{S}\right)^{-w_{20}}, \qquad \text{FACTOR} = 0.9^{-1/w_{20}} - 1$$

By construction, when $t = S$, $R(S, S) = 0.90$. To schedule the next review for any chosen **desired retention** $R_d$, the engine simply inverts the curve:

$$I(S, R_d) = \frac{S}{\text{FACTOR}}\left(R_d^{-1/w_{20}} - 1\right)$$

Two decisive advantages make FSRS the **2026 open-source gold standard** for consumer educational apps:
1. **Built-in Spacing Effect & Graceful Lapse Decay:** Successful recall at *low* retrievability `R` boosts post-review stability `S` *far more* than recalling at `R = 0.99`; forgetting reduces `S` proportionally instead of wiping the slate to `1 day`.
2. **Permissive Multi-Language Libraries:** Ready-to-embed `ts-fsrs`, `rs-fsrs`, `go-fsrs`, `swift-fsrs`, and Python implementations allow lean indie teams to deploy state-of-the-art memory scheduling in a single sprint—while the research frontier advances toward **FSRS-7** (dual short-/long-term Lomax mixture, 34 weights) and ultra-compact interpretable models like **SBD** ([arXiv:2610.10548, 2026](https://arxiv.org/html/2610.10548v1)).

### 5.5 Comparative SRS Architecture Table

| Algorithm | Year / Origin | State Representation | Forgetting Curve | Personalizes Weights? | Lapse Behavior | Best Production Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Leitner Box** | 1972 (paper) | Discrete box index | None (step ladder) | No | Drop to Box 1 | Early-childhood kids' apps, visual progress boxes |
| **SM-2** | 1987 (SuperMemo) | Interval, reps, `EF` | Implicit heuristic | Per-card `EF` only | Reset to 1 day (harsh) | Simple legacy flashcard MVPs |
| **HLR** | 2016 (Duolingo ACL) | Half-life `h` + features | Exponential ($2^{-\Delta/h}$) | Global feature weights $\Theta$ | Shrinks `h` via feature count | Massive-scale apps with rich linguistic features |
| **FSRS-6** | 2022–2025 (OSR / Anki) | Continuous `(D, S, R)` | Power-law ($w_{20}$ decay) | Yes (21 params per user) | Proportional `S` drop | Default recommendation for new B2C skill apps |

---

## 6. Adaptive Pacing Pitfalls: When Algorithms Hurt Learning & Retention

Even mathematically elegant models fail in the wild when **human incentives collide with optimization objectives**. Five recurring failure modes kill adaptive games:

### 6.1 "Gaming the System" (Baker, Corbett & Koedinger, 2004–2008)

Educational data-mining pioneer **Ryan S. Baker** and colleagues coined **"gaming the system"** to describe students exploiting tutor mechanics to advance without learning—chiefly **rapid-fire hint abuse** (clicking through multi-level hints straight to the bottom-out answer) and **systematic guessing** ([Baker Retrospective PDF](https://learninganalytics.upenn.edu/ryanbaker/PSCS-gaming-v6.pdf); [Baker et al., AIED 2005 / ResearchGate](https://www.researchgate.net/publication/221413987_Adapting_to_When_Students_Game_an_Intelligent_Tutoring_System)). Critically, Baker separated **harmful gaming** (occurring on unmastered steps, strongly predicting poor post-tests) from **non-harmful gaming** (rushing through trivial steps already known). Purely preventative fixes (like adding a 2-second hint delay) irritate fast learners; better remedies pair **behavioral detectors** with **zero-shame remediation** or supplementary micro-exercises triggered specifically after repeated rapid errors.

### 6.2 Goodhart's Law: When DDA Hides Mastery to Juice Retention

Consumer subscription PMs face a subtle conflict of interest: **short-term A/B tests reward *easy* sessions.** If an adaptive difficulty engine optimizes blindly for *Day-1 retention* or *lesson completion rate*, it discovers a perverse shortcut—serving `95%`-accuracy softball reviews so the user feels smart and never hits friction. The user collects a glowing 200-day streak while **plateauing far below genuine proficiency**. Guardrail metrics must pair engagement KPIs with **out-of-distribution transfer checks** (cold unit checkpoints, timed production drills without word banks, delayed review accuracy).

### 6.3 Speedrunner & Prior-Knowledge Frustration

Nothing triggers Day-0 uninstalls among adult self-learners faster than an adaptive engine that refuses to let an intermediate learner skip beginner content (*"The cat drinks milk"*). Always pair ongoing BKT/Elo tracing with an **optional 2-minute Computerized Adaptive Placement Test** (using IRT Maximum Fisher Information item selection to converge on $\theta_0$ in ~8–12 questions) plus manual **"Test Out"** gates at every unit boundary.

### 6.4 Review Avalanche ("The Anki Debt Spiral")

Unbounded SRS queues punish real human life. If a player misses five days during travel or school exams, a naive FSRS/SM-2 scheduler dumps 350 overdue cards onto Monday morning—driving massive rage-churn. Production consumer apps *must* enforce:
- **Daily Review Caps** prioritized by *expected utility* (items near `R = 0.50–0.85` rather than `R = 0.05` already forgotten or `R = 0.99`).
- **Backlog Smoothing / Vacation Freeze** spreading overdue cards gracefully over 7–14 days without shaming red badges.

### 6.5 Cold-Start Bias & Misattributed Errors

On item #1, BKT/IRT/FSRS has zero signal about an individual learner. Misclassifying a **typo, touch-screen fat-finger, or reading-comprehension slip** as a domain failure plunges young learners down a punitive spiral of easy drills. Mitigate this with **graceful slip floors** (`P(S) ≥ 0.08` for touch devices), **one-tap "typo / oops" forgiveness** on motor errors, and **separate latent tracks** for *concept mastery* vs. *typing/fluency speed*.

---

## 7. Senior PM Buy-vs.-Build Decision Matrix

| Studio Stage / Product Profile | Recommended KT / Ability Layer | Recommended SRS Layer | Placement & Pacing Guardrail | Est. Engineering Effort |
| :--- | :--- | :--- | :--- | :--- |
| **Lean Indie / Premium Steam (\$15–\$25)** | Hand-authored mastery gates or lightweight **BKT** (4 params/KC) | None needed (intrinsic sandbox/puzzle loop) | Optional chapter skip + hint fade | `1–2` eng weeks |
| **K–8 Tablet Math/Literacy App (\$6–\$10/mo)** | **1PL Rasch / Elo** (`K`-factor online) + misconception tags | **FSRS-6 default weights** (review cap `10–15` min/day) | Parent-adjustable grade band; zero-shame slip buffer | `4–8` eng weeks |
| **Adult Language / Exam Subscription (\$10–\$20/mo)** | **Elo-IRT → Multi-skill BKT** (migrate to LSTM/SAKT only at `>10M` logs) | **Personalized FSRS-6** (per-user 21-param fitting) | Adaptive 10-item placement test + backlog smoothing | `2–4` eng months + ML ops |

### Final Architectural Checklist
- **Separate acquisition (`KT`) from decay (`SRS`)**—never force one scalar score to mean both "difficulty" and "memory strength."
- **Log raw atomic events** (`user_id`, `item_id`, `kc_ids`, `correct`, `response_ms`, `hint_count`, `timestamp`, `app_version`) from Day 1 so models can be retrained offline later without losing historical cohorts.
- **Run new adaptive policies in shadow mode** before A/B testing live, checking *both* delayed recall calibration (AUC / log loss / Brier score) *and* Day-30 retention.
- **Expose gentle, honest progress transparency:** never display black-box percentages that jump downward inexplicably when a student answers correctly.

---

## References

- AI Engineer. (2026). *Duolingo: AI-Powered Learning and Education* (Q2 2026 DAU & paid subscriber figures). <https://ai.engineer/orgs/duolingo>
- arXiv:2610.10548. (2026, September 14). *Interpretable Memory Models for Spaced Repetition* (FSRS-7 & SBD frontier). <https://arxiv.org/html/2610.10548v1>
- Baker, R. S. *Gaming the System: A Retrospective Look* (PDF). University of Pennsylvania Learning Analytics. <https://learninganalytics.upenn.edu/ryanbaker/PSCS-gaming-v6.pdf>
- Baker, R. S., Corbett, A., Koedinger, K., & Roll, I. (2005). *Adapting to When Students Game an Intelligent Tutoring System* (AIED 2005 / ResearchGate). <https://www.researchgate.net/publication/221413987_Adapting_to_When_Students_Game_an_Intelligent_Tutoring_System>
- Bicknell, K., & Brust, C. (2020, October 7). *Learning How to Help You Learn: Introducing Birdbrain!* Duolingo Blog. <https://blog.duolingo.com/learning-how-to-help-you-learn-introducing-birdbrain/>
- CRAN `meow` Package. (2026). *Unified Framework for Computer Adaptive Testing Simulations* (Klinkenberg et al., 2011 Elo update reference). <https://cran.r-project.org/web/packages/meow/refman/meow.html>
- Duolingo Blog. (2016, December 14). *How We Learn How You Learn*. <https://blog.duolingo.com/how-we-learn-how-you-learn/>
- Duolingo Blog. (2023, June 22). *How Duolingo Uses AI to Create Lessons Faster*. <https://blog.duolingo.com/large-language-model-duolingo-lessons/>
- Duolingo Blog. (2024, November 14). *Does Duolingo Work for Learning a Language?* <https://blog.duolingo.com/how-well-does-duolingo-work/>
- Educational Data Mining (EDM 2025). *Concept Drift Detection for Knowledge Tracing*. <https://educationaldatamining.org/EDM2025/proceedings/2025.EDM.doctoral-consortium-papers.255/index.html>
- ERIC ED560760. *Spectral Bayesian Knowledge Tracing* (citing Beck & Chang 2007 and Yudelson et al. 2013). <http://files.eric.ed.gov/fulltext/ED560760.pdf>
- Expertium & Ye, J. *Benchmark of Spaced Repetition Algorithms*. <https://expertium.github.io/Benchmark.html>
- Hardman, P. (2025, May 8). *Duolingo's AI Revolution* (Substack — Scala rewrite latency & daily exercises). <https://drphilippahardman.substack.com/p/duolingos-ai-revolution>
- Hugging Face. *Open Spaced Repetition Organization Overview*. <https://huggingface.co/open-spaced-repetition>
- IndiaAI. (2022, September 20). *Duolingo's Klinton Bicknell on AI Creating High-Quality Learning Experiences*. <https://indiaai.gov.in/article/duolingo-s-klinton-bicknell-on-ai-creating-high-quality-learning-experiences>
- Indus AI Academy. (2026, November 18). *How Duolingo Uses AI: A Real AI Case Study* (Birdbrain V1 vs V2). <https://indusai.academy/blog/duolingo-ai-case-study>
- Khajah, M., Lindsey, R. V., & Mozer, M. C. (2016). *How Deep Is Knowledge Tracing?* arXiv:1604.02416. <https://arxiv.org/abs/1604.02416>
- Khajah, M., Lindsey, R. V., & Mozer, M. C. (2016). EDM 2016 Proceedings PDF. <https://www.educationaldatamining.org/EDM2016/proceedings/paper_144.pdf>
- Klinkenberg, S., Straatemeier, M., & van der Maas, H. L. J. (2011). *Computer Adaptive Practice of Maths Ability Using a New Item Response Model for On the Fly Ability and Difficulty Estimation*. *Computers & Education*, 57(2), 1813–1824. <https://www.gamecomponents.eu/content/71/computer-adaptive-practice-of-maths-ability-using-a-new-item-response-model-for-on-the-fly-ability-and-difficulty-estimation>
- LotusArise. (2026, November 15). *Item Response Theory: Precursors, Models and the Rasch Debate*. <https://lotusarise.com/item-response-theory-psychology-optional/>
- MaiMemo. *SSP-MMC-Plus: Optimizing Spaced Repetition Schedule by Capturing the Dynamics of Memory* (GitHub). <https://github.com/maimemo/SSP-MMC-Plus>
- Memly. (2026, January 14). *What Is FSRS? How Anki's Spaced Repetition Algorithm Works*. <https://memly.ai/en/blog/memly-fsrs6-algorithm>
- MerQur Reference Book. *Item Response Theory (IRT / Rasch)*. <https://sekizgenacademy.com/merqurplus/en/kitap/temel/091.html>
- Mikey Does. *SM-2 (SuperMemo 2 Algorithm) Glossary*. <https://mikeydoes.com/glossary/sm-2/>
- Pandey, S., & Karypis, G. (2019). *A Self-Attentive Model for Knowledge Tracing (SAKT)*. arXiv:1907.06837. <https://arxiv.org/html/1907.06837v1>
- Pandey, S., & Karypis, G. (2019). ERIC ED599186 PDF. <https://files.eric.ed.gov/fulltext/ED599186.pdf>
- Piech, C., et al. (2015). *Deep Knowledge Tracing*. NeurIPS 2015 / arXiv:1506.05908. <https://arxiv.org/abs/1506.05908>
- Piech, C., et al. (2015). NeurIPS Official Proceedings PDF. <https://proceedings.neurips.cc/paper_files/paper/2015/file/bac9162b47c56fc8a4d2a519803d51b3-Paper.pdf>
- PMC5978598. (2014). *Comparing the Two- and Three-Parameter Logistic Models*. <https://pmc.ncbi.nlm.nih.gov/articles/PMC5978598/>
- Settles, B., & Meeder, B. (2016). *A Trainable Spaced Repetition Model for Language Learning*. ACL 2016, pp. 1848–1858. <https://research.duolingo.com/papers/settles.acl16.pdf>
- Settles, B., & Meeder, B. (2016). ACL Anthology Record. <https://aclanthology.org/P16-1174/>
- Su, J., Ye, J., Nie, L., Cao, Y., & Chen, Y. (2023). *Optimizing Spaced Repetition Schedule by Capturing the Dynamics of Memory*. *IEEE Transactions on Knowledge and Data Engineering*, 35(10), 10085–10097. <https://www.computer.org/csdl/journal/tk/2023/10/10059206/1LiKKhcXw52>
- Taalhammer. (2026). *How FSRS Works: The Spaced Repetition Algorithm Explained*. <https://www.taalhammer.com/how-fsrs-works/>
- Taalhammer. (2026). *Spaced Repetition: The Power of Repetition (1932–2026)*. <https://www.taalhammer.com/spaced-repetition-the-power-of-repetition/>
- Taskade. (2026, November 28). *Spaced Repetition & Active Recall Explained: 1885 to 2026*. <https://www.taskade.com/blog/spaced-repetition-explained>
- The Research Ninja. (2018, May). *Knowledge Tracing: Modeling the Acquisition of Procedural Knowledge (Summary)*. <https://www.theresearch.ninja/2018/05/knowledge-tracing-modeling-acquisition.html>
- Verbamor. (2026, October 12). *Every FSRS Parameter, w0 to w20, in Plain English*. <https://verbamor.com/blog/fsrs-parameters>
- Wikipedia. *SuperMemo*. <https://en.wikipedia.org/wiki/SuperMemo>
- Wilson, R. C., Shenhav, A., Straccia, M., & Cohen, J. D. (2019). *The Eighty Five Percent Rule for Optimal Learning*. *Nature Communications*, 10, 4646. <https://pubmed.ncbi.nlm.nih.gov/31690723/>
- Wilson, R. C., et al. (2019). Full-text PMC6831579. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6831579/>
- Woźniak, P. A. (1990). *Application of a Computer to Improve the Results Obtained in Working with the SuperMemo Method*. SuperMemo Blog. <https://www.supermemo.com/en/blog/application-of-a-computer-to-improve-the-results-obtained-in-working-with-the-supermemo-method>
- Ye, J., Su, J., & Cao, Y. (2022). *A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling*. ACM SIGKDD 2022 (ResearchGate PDF). <https://www.researchgate.net/publication/369233423_A_Stochastic_Shortest_Path_Algorithm_for_Optimizing_Spaced_Repetition_Scheduling>

---

[← Topic Index](../README.md) | [← Previous](./24_intrinsic_integration_vs_chocolate_covered_broccoli.md) | [Next →](./26_synchronous_social_loops_party_quizzes_and_rpg_wrappers.md)
