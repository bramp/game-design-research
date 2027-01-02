# Chapter 7: Efficacy Measurement, Randomized Controlled Trials (RCTs), Stealth Assessment & Honest B2C Conversion Claims

[← Topic Index](../README.md) | [← Previous](./26_synchronous_social_loops_party_quizzes_and_rpg_wrappers.md) | [Next →](./28_buyer_vs_user_ux_coppa_privacy_and_parent_telemetry.md)

---

## Executive Summary

Educational games occupy an unusual commercial and ethical position inside the B2C software market: unlike pure entertainment releases, which need only justify their purchase price through enjoyment and replayability, learning games sell an **implied outcome**. Parents paying \$7.99 to \$14.99 a month for a literacy or math subscription—and adults spending hours daily on language apps or cognitive puzzles—expect measurable skill acquisition outside the app. Yet the history of commercial "brain training" and edutainment is littered with products whose marketing outran their psychometrics, culminating in multi-million-dollar Federal Trade Commission (FTC) enforcement actions against Lumos Labs (*Lumosity*, January 2016), Focus Education (*Jungle Rangers*, January 2015), and LearningRx (May 2016).

This chapter equips a Senior Product Manager to separate **defensible learning-science efficacy** from **unsubstantiated transfer hype**. It synthesizes five core domains:

1. **The Near-Transfer vs. Far-Transfer Divide:** Why cognitive-training meta-analyses by Giovanni Sala and Fernand Gobet, the landmark *Nature* study by Owen et al. (2010), and the comprehensive APS review by Simons et al. (2016) decisively undercut claims that drill-style mini-games boost general intelligence, grades, or clinical outcomes.
2. **Valerie Shute's Stealth Assessment & Evidence-Centered Design (ECD):** How to instrument rich gameplay telemetry into psychometrically valid, invisible competency models without breaking flow with worksheet pop-ups.
3. **ESSA Evidence Tiers (1–4) Translated for B2C:** How institutional evidence standards—designed for U.S. K–12 federal funding—map onto consumer trust signals, PR credibility, and cost-effective study designs.
4. **Empirical Case Benchmarks:** A candid comparison of how *Duolingo*, *ST Math*, *Slice Fractions*, *GraphoGame*, and *DragonBox Algebra* structure, fund, disclose, and over- or under-claim their research findings.
5. **FTC Deceptive-Claim Enforcement & Marketing Guardrails:** Exact legal thresholds governing health, academic, cognitive, and testimonial claims in B2C copy, App Store metadata, and paid user acquisition (UA).

> **Senior PM Bottom Line:** Never market a game as "making your child smarter" or "boosting IQ." Market **specific, auditable skill transfer** tied to transparent tasks, domain-aligned assessments, and honest study disclosures. Honest specificity outperforms vague neuro-hype on both regulatory risk and long-term parent retention.

---

## 1. The Scientific Fault Line: Near Transfer vs. Far Transfer

### 1.1 Defining the Transfer Continuum

In cognitive psychology, **transfer of learning** describes the degree to which practice on Task A improves performance on an untrained Task B. Product managers must distinguish three bands along this continuum before writing a single word of positioning copy:

| Transfer Tier | Operational Definition | Typical Educational Game Example | Empirical Base Rate | B2C Marketing Safety |
| :--- | :--- | :--- | :--- | :--- |
| **Practice Effect (Task-Specific)** | Getting faster or more accurate on the *exact* game mechanic practiced. | Rising score on *Lumosity*'s tile-matching speed game or *Brain Age*'s Stroop test. | **High & reliable** (virtually guaranteed with repetition). | Safe *only* if described literally as in-game progress. |
| **Near Transfer** | Improvement on a *different* task sharing the same core schema, domain representation, or rule structure. | Completing *DragonBox Algebra 12+* and solving equivalent paper-and-pencil linear equations; finishing *GraphoGame* Finnish phonemes and decoding novel Finnish pseudowords. | **Moderate to strong** when curriculum is intrinsically integrated and domain-specific. | Safe when supported by pre/post assessment of the matched domain. |
| **Far Transfer** | Broad gains in unrelated domains, general fluid intelligence (`g_f`), executive function, classroom grades, or disease prevention. | Playing a 10-minute working-memory mini-game and claiming higher SAT scores, cured ADHD, or delayed Alzheimer's onset. | **Near zero** once active control groups and publication bias are controlled. | **High FTC enforcement risk** without rigorous human clinical trials. |

### 1.2 Landmark Empirical Evidence: *Owen et al. (2010)*, *Simons et al. (2016)*, and *Sala & Gobet*

The commercial "brain-training" boom of the late 2000s—catalyzed commercially by Nintendo's *Brain Age: Train Your Brain in Minutes a Day!* (2005) and online subscription platforms such as *Lumosity*—rested on the intuition that exercising working memory, processing speed, or attention acts like lifting weights for a "mental muscle." Three bodies of peer-reviewed evidence dismantled that intuition:

1. **The BBC / *Nature* Mega-Trial (`n = 11,430`):** In 2010, Adrian Owen and colleagues at the MRC Cognition and Brain Sciences Unit published *"Putting brain training to the test"* in *Nature* ([Owen et al., 2010, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/)). Working with the BBC's *Bang Goes the Theory*, they enrolled 11,430 adults who met inclusion criteria across a six-week randomized trial comparing two computerized cognitive-training regimens against an active general-knowledge control group. Participants improved markedly on every task they directly trained—confirming robust practice effects—yet the researchers found **no statistically significant transfer** to untrained cognitive tasks, even closely related ones sharing overlapping neural substrates.
2. **The *Psychological Science in the Public Interest* Consensus Review:** In 2016, Daniel Simons, Walter Boot, Neil Charness, Susan Gathercole, Christopher Chabris, David Hambrick, and Elizabeth Stine-Morrow published *"Do 'Brain-Training' Programs Work?"* ([Simons et al., 2016, APS](https://www.psychologicalscience.org/journals/pspi/1529100616661983/); [PubMed](https://pubmed.ncbi.nlm.nih.gov/27697851/)). Auditing the full evidentiary record cited by major commercial vendors, the panel concluded there is extensive evidence that brain-training games improve performance on trained tasks, limited evidence for closely related tasks, and **little compelling evidence** for generalized everyday cognitive improvement. Critically, they codified methodological standards—such as active (expectancy-matched) control groups, preregistered outcomes, and objective rather than self-reported endpoints—that expose why weak vendor-run trials routinely produce false positives.
3. **Sala & Gobet's First- and Second-Order Meta-Analyses:** Giovanni Sala and Fernand Gobet tested far transfer across chess, music, video games, and working-memory training ([Sala & Gobet, 2017, PubMed](https://pubmed.ncbi.nlm.nih.gov/29276344/); [Sala & Gobet, 2019, *Trends in Cognitive Sciences* summary via Scholar](https://scholar.google.com/citations?user=Efzur8UAAAAJ&hl=en)). In their landmark second-order meta-analysis published in *Collabra: Psychology* ([Sala, Aksayli, Tatlidil, Tatsumi, Gondo, & Gobet, 2019](https://online.ucpress.edu/collabra/article/5/1/18/113004/Near-and-Far-Transfer-in-Cognitive-Training-A)), synthesizing multiple prior meta-analyses spanning working-memory training in children, adults, and older adults, they reported that apparent far-transfer gains collapse toward zero whenever **active controls** replace passive waitlists and publication bias is modeled. Subsequent multilevel meta-analysis in typically developing children ([Sala & Gobet, 2020, PubMed](https://pubmed.ncbi.nlm.nih.gov/31939109/)) reached the same stark verdict: domain-general working-memory training yields measurable near transfer to memory tasks, but negligible transfer to fluid intelligence or academic achievement.

### 1.3 Why Active Controls Destroy Naive Game-Efficacy Claims

A subtle methodological trap explains why well-meaning indie developers accidentally fool themselves during early pilot tests. Suppose a studio tests a new math puzzle app by giving 40 students the app for four weeks (Treatment) and comparing them to 40 students doing regular worksheets (Business-as-Usual) or nothing extra (Passive Control). If the Treatment group improves more, three confounds contaminate the claim:

- **Dose Confound:** Did the app beat the control because of its *mechanic*, or simply because students spent 90 extra minutes practicing math?
- **Novelty & Expectancy (Placebo) Effect:** Children and adults put more effort into a shiny tablet game with explicit progress promises than into a control group that knows it is the "boring" arm ([Simons et al., 2016, PDF](https://cogsci.northwestern.edu/events/2016-2017-events/simonsEtAl_2016-BrainTraining.pdf)).
- **Construct Alignment / Teaching-to-the-Test:** If the post-test uses the exact visual metaphors or problem templates shown inside the game, the study measures **near-identical practice**, not conceptual mastery transferable to school exams.

Even peer-reviewed evaluations of widely marketed working-memory products underscore how quickly optimistic early findings fail to generalize under tighter controls. Consider *Jungle Memory* (Memosyne Ltd., 2008)—a web-based working-memory suite for ages 7–16 developed by Ross Alloway, distinct from Focus Education's *Jungle Rangers* discussed in Section 5. Early small-scale studies reported promising gains on academic outcomes, yet a later randomized controlled evaluation testing 8 weeks of *Jungle Memory* followed by 8 weeks of adaptive arithmetic (*Math Garden*) in primary schoolers ([Kroesbergen et al. / Frontiers in Psychology, 2016, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5030270/)) found **no correlation between gains inside *Jungle Memory* and generalization to non-trained working-memory tasks**, concluding that generalization of the training "seemed negligible." For B2C game teams, the strategic takeaway is liberating: **stop trying to upgrade general CPU horsepower (working memory, IQ, processing speed); instead, teach concrete domain schemas (fractions, phonics, syntax, logic gates, orbital mechanics) where near transfer *is* the goal.**

---

## 2. Valerie Shute's Stealth Assessment & Evidence-Centered Design (ECD)

### 2.1 Escaping the "Stop-and-Quiz" Paradox

Traditional assessment breaks the very psychological state—flow—that makes games effective learning environments. Pausing an action or sandbox game every 15 minutes to pop up a multiple-choice quiz introduces test anxiety, destroys immersion, invites random guessing, and signals to kids that the "fun part" just ended.

In her foundational MIT Press monograph *Stealth Assessment: Measuring and Supporting Learning in Video Games* ([Shute & Ventura, 2013, OAPEN Open Access PDF](https://library.oapen.org/bitstream/handle/20.500.12657/26058/1004027.pdf?sequence=1)) and handbook syntheses ([Shute, FSU Handbook PDF](https://myweb.fsu.edu/vshute/pdf/sa_handbook.pdf)), Florida State University researcher **Valerie J. Shute** proposed **stealth assessment**: embedding valid, reliable, continuous performance-based measurement *directly into core gameplay interactions*, invisible to the player.

Rather than inventing an ad hoc telemetry dashboard after launch, stealth assessment adapts **Robert Mislevy's Evidence-Centered Design (ECD)** framework ([Shute & Rahimi, FSU Preprint PDF](https://myweb.fsu.edu/vshute/pdf/saecdpreprint.pdf)). ECD forces designers and learning scientists to answer three linked architectural questions before building a single level:

1. **Competency Model (CM) — *What complex knowledge, skills, or dispositions should we infer?*** Modeled typically as a Directed Acyclic Graph (DAG) inside a **Bayesian Network**, linking high-level latent traits (e.g., *Newtonian Mechanics Intuition* or *Fractional Equivalence*) to finer sub-competencies (e.g., *Impulse Transfer*, *Torque Balance*, *Common-Denominator Partitioning*).
2. **Evidence Model (EM) — *Which player behaviors reveal those competencies, and how strongly?*** Split into two sub-layers:
   - *Evidence Rules:* Deterministic log parsers that extract observable indicators (*observables*) from raw input streams (e.g., number of lever placements before launch, trajectory correction variance, time between failure and hypothesis shift).
   - *Statistical / Measurement Model:* Probabilistic update equations—often Bayesian Network inference, Item Response Theory (IRT), or Elo-like ratings—that update the posterior probability distribution over each Competency Model node:
     $$P(C \mid E) = \frac{P(E \mid C)\, P(C)}{P(E)}$$
     where `C` is the latent competency state (e.g., `{novice, developing, proficient}`) and `E` is the vector of parsed in-game observables.
3. **Task Model (TM) — *Which game situations elicit the strongest, least ambiguous evidence?*** Defines level templates, variable parameters, constraints, and mechanics engineered specifically to *separate* mastery from lucky trial-and-error.

```mermaid
flowchart TD
    subgraph Design["ECD Design Layer (Pre-Production)"]
        CM["Competency Model (DAG of Skills & Sub-Skills)"]
        EM["Evidence Model (Rules + Bayesian Update)"]
        TM["Task Model (Level Templates & Mechanics)"]
    end
    subgraph Runtime["Live Gameplay Telemetry Loop"]
        Game["Game Environment (e.g., Physics / Logic Sandbox)"]
        Logs["Raw Event Stream (Actions, Timestamps, Trajectories)"]
        Parser["Evidence Identification (Feature Extractor)"]
        BN["Bayesian Network / IRT Updater"]
        State["Live Learner Profile (Posterior P of Mastery)"]
    end
    subgraph Output["Adaptive & Reporting Actions"]
        DDA["Dynamic Task Selection & Hint Scaffolding"]
        Parent["Parent / Learner Progress Telemetry"]
    end

    CM -->|"Defines target variables"| EM
    EM -->|"Specifies diagnostic observables"| TM
    TM -->|"Instantiates playable levels"| Game
    Game -->|"Emits player interactions"| Logs
    Logs --> Parser
    Parser -->|"Observable indicators"| BN
    BN --> State
    State -->|"Triggers ZPD adjustment"| DDA
    DDA -->|"Selects next task or hint"| Game
    State -->|"Aggregates plain-language insights"| Parent
```

### 2.2 Operationalizing Stealth Assessment Beyond Academic Labs

In Shute's physics game *Newton's Playground* (later evolved into *Physics Playground*), designers inferred not just qualitative physics understanding (inertia, energy, momentum) but also **persistence** and **creativity** by parsing player-drawn levers, pendulums, springboards, and ramps ([Shute & Ventura, 2013](https://library.oapen.org/bitstream/handle/20.500.12657/26058/1004027.pdf?sequence=1); [Shute et al., IJT PDF](https://myweb.fsu.edu/vshute/pdf/IJT.pdf)). A player who drew a wildly inefficient brute-force pile of ramps and got lucky still passed the level—but earned a lower *conceptual efficiency* observable than a player who drew a single balanced fulcrum.

For a B2C Senior PM, implementing stealth assessment yields **three commercial dividends** that outweigh its upfront telemetry cost:

- **Zero-Friction Diagnostics:** Placement tests that scare away Day-0 mobile trial users disappear. The first five levels double as a stealth calibration battery, dynamically slotting learners into their Zone of Proximal Development (ZPD).
- **Defensible External Validity:** When an external study compares a player's *stealth score* against a standardized paper test (e.g., a pre/post algebra exam), high correlation (`r ≥ 0.60`) proves the game actually *measures* the advertised skill—transforming parent dashboards from "minutes played" vanity counters into credible mastery reports.
- **Anti-Gaming & Lucky-Click Filtering:** Traditional multiple-choice edutainment rewards rapid guessing (25% baseline accuracy on 4 options). ECD observables (solve latency, backtracking patterns, minimum-step optimality) naturally discount lucky guesses and reward deliberate conceptual modeling.

**Pitfall Warning (Data Governance):** Stealth assessment collects granular behavioral logs. For under-13 players, teams must process those logs strictly as COPPA "support for internal operations" or under verifiable parental consent, retaining data only as long as reasonably necessary—never passing raw behavioral traces to third-party ad networks (detailed in [Chapter 8](./28_buyer_vs_user_ux_coppa_privacy_and_parent_telemetry.md)).

---

## 3. ESSA Tiers of Evidence (1–4) & Translating Rigor Into B2C Trust

### 3.1 Understanding the Institutional Gold Standard

Even if a B2C consumer studio *never* bids on a K–12 school district RFP, parents, pediatricians, press reviewers, Common Sense Media editors, and investors increasingly borrow vocabulary from the U.S. **Every Student Succeeds Act (ESSA)** evidence tiers administered through the Institute of Education Sciences (IES) **What Works Clearinghouse (WWC)** ([IES / WWC ESSA Guide](https://ies.ed.gov/ncee/wwc/essa); [IES 2025 Explainer](https://ies.ed.gov/ies/2025/01/essa-tiers-evidence); [U.S. Dept. of Education PDF](https://www.ed.gov/sites/ed/files/2022/03/Finding.Tier_.1-3.Evidence.from_.the_.WWC_.2022.02.22.pdf)).

| ESSA Tier | Label | Required Study Design | Approximate Third-Party Cost & Timeline (Illustrative Budget Ranges) | Strategic Fit for B2C Game Studios |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | **Strong Evidence** | At least one well-designed, well-implemented **experimental study (RCT)** with statistically significant positive effect, large multi-site sample (≥ 350 students / clusters), no strong negative overrides. | **\$150k–\$600k+** · 12–24 months (external evaluator, IRB, district/panel recruitment). | Category leaders & Series B+ subscription platforms (*ST Math*, mature phonics interventions). Overkill for indie launch. |
| **Tier 2** | **Moderate Evidence** | At least one well-designed **quasi-experimental study (QED)** using matched comparison groups (e.g., propensity score matching) controlling for baseline achievement, large multi-site sample. | **\$75k–\$250k** · 9–18 months. | High-value credibility anchor for scaling B2C subscriptions seeking PR, homeschool adoption, or institutional crossover. |
| **Tier 3** | **Promising Evidence** | At least one well-designed **correlational study** with statistical controls for selection bias (e.g., controlling for pretest scores or demographics). | **\$25k–\$80k** · 4–9 months. | Realistic target for **Seed / Series A** apps wanting peer-reviewed pre/post or correlational whitepapers without full RCT cost. |
| **Tier 4** | **Demonstrates a Rationale** | Logic model / **theory of change** grounded in high-quality learning science research, accompanied by an ongoing evaluation plan. | **\$5k–\$20k** (internal + academic advisor review) · 2–6 weeks. | **Mandatory baseline for every indie/launch title.** Honest, transparent, cheap, and legally bulletproof. |

> *Note on Financial Ranges:* Estimated study costs above represent **illustrative industry budgeting ranges** for independent university or contract research evaluations (such as WestEd, SRI, or university labs), not published fixed fee schedules.

```mermaid
flowchart LR
    T4["Tier 4: Rationale (Logic Model + Advisor Review · $5k–$20k)"] -->|"Add pre/post data & controls"| T3["Tier 3: Promising (Correlational w/ Controls · $25k–$80k)"]
    T3 -->|"Add matched comparison group"| T2["Tier 2: Moderate (Quasi-Experimental QED · $75k–$250k)"]
    T2 -->|"Add random assignment + multi-site n >= 350"| T1["Tier 1: Strong (Well-Powered RCT · $150k–$600k+)"]
```

### 3.2 Translating Evidence Into B2C Conversion Without Jargon

Parents scrolling an App Store product page rarely decode terms like "Hedges' `g = 0.24`, cluster-randomized ANCOVA." Conversely, they *are* deeply skeptical of vague claims like "scientifically proven!" after decades of misleading marketing. Effective B2C efficacy translation follows a **three-layer progressive disclosure pattern**:

1. **Layer 1 — Storefront / Landing Page Headline (2 seconds):** Plain-language, task-specific promise grounded in the actual study design. *Bad:* "Boosts your child's math IQ." *Good:* "In an independent study, students who completed 3 hours of fraction puzzles improved significantly on fraction tests—no reading required."
2. **Layer 2 — Trust Card / Evidence Summary (15 seconds):** Names the *partner institution*, *sample size*, *dose/duration*, *comparison condition*, and *exact limitation* (e.g., "measured reading & listening, not speaking"). Radical honesty about limitations paradoxically increases buyer trust.
3. **Layer 3 — Public Technical PDF / Research Hub (Deep Inspection):** Links directly to the full peer-reviewed paper, preprint, or independent evaluation PDF—never a dead PR graphic—so teachers, pediatricians, homeschool parents, and skeptical journalists can audit methods directly.

---

## 4. Empirical Benchmarks: Five Landmark Educational Game Research Programs

Not all published "efficacy studies" carry equal evidentiary weight. The table below compares five major titles profiled across this monograph along six critical audit dimensions—separating *independent vs. internal authorship*, *study design*, *sample/dose*, *measured outcomes*, and *disclosure limitations*.

| Title / Platform | Research Authorship | Study Design & Tier Profile | Key Verified Finding | Key Caveat / Limitation for PMs |
| :--- | :--- | :--- | :--- | :--- |
| ***Duolingo*** (Spanish, French & English CEFR courses) | Primarily **internal Duolingo researchers** + external test instruments (ACTFL, Avant STAMP 4S), plus independent third-party studies ([Duolingo Efficacy Hub](https://www.duolingo.com/efficacy/studies)). | Cross-sectional proficiency benchmarking vs. U.S. university cohorts; some independent quasi-experiments. | Completing Unit 5 of Spanish/French (`n = 225`) yielded reading/listening scores comparable to **4 U.S. university semesters** ([Jiang et al., 2021 via ResearchGate](https://www.researchgate.net/publication/357763104_Evaluating_the_reading_and_listening_outcomes_of_beginning-level_Duolingo_courses)); Unit 7 (`n = 208` Spanish, `n = 132` French) benchmarked against **5 semesters** ([Duolingo 2021 Whitepaper PDF](https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_2021.pdf); [2022 A2–B1 Whitepaper PDF](https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_A2_to_B1_2022.pdf)). English Basic (CEFR A2) learners reached Intermediate High reading/listening on STAMP ([Avant Assessment / CALICO 2024 PDF](https://www.avantassessment.com/wp-content/uploads/Duolingo-English-Courses-in-Developing-Proficiency.pdf)). | **Survivorship bias & lack of pretest control** in internal completion studies: learners who finish 5–7 units are highly self-selected, and prior language exposure relies on self-report. Early whitepapers focused on receptive skills (reading/listening), omitting writing/speaking until later studies. |
| ***ST Math*** (MIND Research Institute / MIND Education) | **Independent third-party evaluators** (WestEd, SRI Education verification) ([WestEd 2019 Report](https://www.wested.org/resource/st-math-evaluation/); [SRI Review PDF](https://www.sri.com/wp-content/uploads/2021/12/qed-spatial-temporal-math-evidence-091819.pdf)). | **ESSA Tier 1 & Tier 2** — includes cluster-randomized trials (e.g., 34 low-performing Southern California elementary schools) and multi-state matched QEDs ([Evidence for ESSA](https://www.evidenceforessa.org/program/st-math-spatial-temporal-math/)). | Multi-state evaluations spanning hundreds of thousands of students report consistent, statistically significant gains on state standardized mathematics assessments compared to matched peers ([WestEd June 2019 PDF](https://wested2024.s3.us-west-1.amazonaws.com/wp-content/uploads/2024/07/11170048/ST-Math-Evaluation-Report-June-2019.pdf); [MIND 2025 Review](https://www.mindeducation.org/resources/why-st-maths-essa-tier-1-rating-means-more-than-a-checkmark/)). | Gold-standard institutional rigor, **but built through school-level deployment** with teacher pacing and multi-year investment—far too costly to replicate for a bootstrapped indie B2C app. |
| ***Slice Fractions*** (Ululab) | **University co-design & classroom evaluation** (Stéphane Cyr, Martin Riopel, Virginie Houle at UQAM) ([Ululab Press Kit](https://ululab.com/press-kit-slice-fractions/); [JCMST 2019 Abstract](https://www.researchgate.net/publication/334046026_Integrating_a_Game_Design_Model_in_a_Serious_Video_Game_for_Learning_Fractions_in_Mathematics_Journal_of_Computers_in_Mathematics_and_Science_Teaching)). | Experimental pretest-posttest classroom protocol (~3 hours of gameplay across 3 conditions cited in NSF literature review) ([NSF PAR PDF](https://par.nsf.gov/servlets/purl/10570092)). | Demonstrated significantly greater fraction-knowledge gains from short-duration gameplay compared to traditional instruction without the game. | **Transparency gap in B2C marketing:** Independent landscape audits note that Ululab's public press kit highlights UQAM's validation without linking complete sample sizes or study design tables ([Axolotl Adventure Research Audit](https://axolotladventure.com/research/05-competitive-landscape))—a cautionary reminder to publish *accessible summaries with methods*. |
| ***GraphoGame*** (Finland / Global Phonics Family) | **University-originated & independently replicated** across multiple languages (University of Jyväskylä, Cambridge, international RCT teams) ([GraphoGame Evidence](https://graphogame.com/evidence/)). | Numerous **RCTs + systematic meta-analysis** ([McTigue et al., 2020, ERIC](https://eric.ed.gov/?id=EJ1238280); [GraphoGame Rime RCT, Frontiers 2020](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2020.00132/full)). | Meta-analysis revealed **extreme heterogeneity** across implementations (`g = -1.07` to `1.55`) ([Testing GraphoGame, Taylor & Francis 2022](https://www.tandfonline.com/doi/full/10.1080/10888438.2022.2052884)). Strongly positive in **transparent orthographies** (Finnish, German) and when paired with adult scaffolding; weaker in opaque English without rime-unit adaptation. | **Proof that context moderates efficacy:** Even an evidence-backed game can yield null or negative relative effects if deployed without adult interaction or in a mismatched linguistic system. |
| ***DragonBox Algebra*** (WeWantToKnow / Kahoot!) | **Large-scale university challenge** with the University of Washington Center for Game Science (CGS) ([DragonBox Algebra Challenge](https://dragonbox.com/about/algebra-challenge); [Lee et al., 2014 UW PDF](https://homes.cs.washington.edu/~zoran/lee2014lib.pdf)). | Massive open telemetry/challenge deployment across K–12 classrooms (Seattle, Norway, Washington state) analyzing adaptive mastery trajectories ([Campus Technology, 2014](https://campustechnology.com/articles/2014/04/24/adaptive-game-based-platform-helps-students-master-concepts-in-algebra-challenge.aspx)). | Demonstrated that young learners could rapidly master **in-game algebraic isolation mechanics** within hours, producing rich behavioral trace data for adaptive scaffolding. | **Caution on transfer vs. completion:** Independent reviews of educational-technology algebra interventions ([PMC 2023 Algebra Impacts Review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10125888/)) note that game-completion challenges prove *in-game rule mastery* far more clearly than long-term symbolic transfer onto standardized exams without teacher bridging. |

### 4.1 Key Strategic Pattern: Why *Duolingo*'s Strategy Dominates B2C Conversion

Among pure B2C companies, *Duolingo* perfected the **"continuous transparent benchmark"** playbook. Instead of spending \$500k once on a static ESSA Tier 1 RCT that becomes obsolete two product iterations later, *Duolingo* built an **in-house Learning Science team** publishing peer-reviewed papers (*Foreign Language Annals*, *CALICO Journal*), pairing internal course-completion cohorts with **independent, externally proctored tests** (ACTFL, Avant STAMP), and explicitly naming limitations (receptive vs. productive skills, self-selection). Even when applied-linguistics critics rightly demand pretest/posttest controls and longer longitudinal tracking (e.g., [Cambridge *Studies in Second Language Acquisition*, 2026](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/68C0E7E296669798089C84CDC7F3BB9E/S0272263126101521a.pdf/comparing_the_effectiveness_of_duolingo_classroom_instruction_and_classroom_duolingo_instruction_conditions_on_beginnerlevel_french_language_development.pdf)), *Duolingo*'s willingness to invite external scrutiny builds far deeper consumer and investor trust than any unverified marketing badge.

---

## 5. FTC Deceptive-Claim Enforcement: Exact Legal Guardrails for B2C Copy

### 5.1 Three Precedent-Setting FTC Actions

Under **Section 5 of the FTC Act**, any objective performance, efficacy, cognitive, or health claim made in marketing—explicitly *or implied* through testimonials, imagery, or search keywords—must be backed **before publication** by **competent and reliable scientific evidence**. Between 2015 and 2016, the Federal Trade Commission drew bright, permanent enforcement lines around educational and cognitive-training games:

#### Case A: *Lumos Labs, Inc. (Lumosity)* — January 5, 2016 (`\$2M` Redress / `\$50M` Suspended Judgment)
In the FTC's most famous game-industry deceptive-advertising action ([FTC Press Release, Jan 5, 2016](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program); [Case Docket 132-3212](https://www.ftc.gov/legal-library/browse/cases-proceedings/132-3212-lumos-labs-inc-lumosity-mobile-online-cognitive-game)), Lumos Labs—selling monthly (`\$14.95`) to lifetime (`\$299.95`) subscriptions to its 40-game suite—was charged with three distinct failures:
1. **Unsubstantiated Transfer & Medical Claims:** Advertising via TV, radio, NPR, Spotify, and Google AdWords (bidding on keywords like *"dementia"* and *"Alzheimer's"*) that playing 10–15 minutes 3–4×/week would improve work, school, and athletic performance; delay age-related cognitive decline and Alzheimer's; and reduce impairments from stroke, TBI, PTSD, ADHD, chemotherapy, and Turner syndrome.
2. **Undisclosed Incentivized Testimonials:** Failing to disclose that featured consumer testimonials had been solicited through contests awarding prizes including a **free iPad, lifetime subscription, and trip to San Francisco**.
3. **Consent Order Consequences:** A **\$50 million judgment** (suspended after **\$2 million** in consumer redress due to financial condition), mandatory notification to auto-renewal subscribers from 2009–2014 with an easy cancellation path, and a strict injunction requiring **competent and reliable scientific evidence** (including human clinical testing for health/decline claims) before making future real-world efficacy assertions ([FTC Stipulated Final Order PDF](https://www.ftc.gov/system/files/documents/cases/160105lumoslabsstip.pdf)).

#### Case B: *Focus Education, LLC (`Jungle Rangers` / iFocus System)* — January 2015 (Final Order April 2015)
Selling the *iFocus System* centered on the kids' computer game *Jungle Rangers* (generating `\$4.5M` in net sales across 2012–May 2013), Focus Education ran infomercials claiming *"scientifically proven memory and attention brain training exercises"* that permanently gave children—including those with **ADHD**—the ability to stay on task and finish homework ([FTC Press Release, Jan 20, 2015](https://www.ftc.gov/news-events/news/press-releases/2015/01/makers-jungle-rangers-computer-game-kids-settle-ftc-charges-they-deceived-consumers-baseless-brain); [Final Order Approval, Apr 9, 2015](https://www.ftc.gov/news-events/news/press-releases/2015/04/ftc-approves-final-order-barring-company-making-unsubstantiated-claims-related-products-brain)). The FTC prohibited any future claim that the game affects brain structure/function, improves behavior or academic performance, or treats ADHD symptoms without proper substantiation—and banned misrepresenting any study or test result. Notably, even though *Jungle Rangers* targeted parents via TV infomercials and included a school psychiatrist testimonial, the absence of randomized clinical evidence invalidated every claim.

#### Case C: *LearningRx Franchise Corp.* — May 18, 2016 (`\$200k` Disgorgement / `\$4M` Suspended Judgment)
LearningRx marketed one-on-one cognitive training across 80+ franchised centers in 25 states, buying Google search ads targeting terms such as *"cure for ADD,"* *"autism cure,"* and *"severe traumatic brain injury cure,"* while claiming training was *"10 times more cost-effective than tutoring"* and permanently improved school grades and standardized test scores ([FTC Press Release, May 18, 2016](https://www.ftc.gov/news-events/news/press-releases/2016/05/marketers-one-one-brain-training-programs-settle-ftc-charges-claims-about-ability-treat-severe); [FTC Docket 142-3206](https://www.ftc.gov/legal-library/browse/cases-proceedings/142-3206-learningrx-franchise-corp)). The stipulated order imposed a `\$4M` judgment (suspended upon `\$200,000` disgorgement) and barred health, academic, income, and comparative-cost claims unsupported by **human clinical testing**—explicitly noting that **search keywords themselves** can express prohibited implied claims.

*(Critical Accuracy Note: Academic literature frequently critiques **Jungle Memory**, a distinct working-memory web app from Memosyne Ltd. evaluated in peer-reviewed RCTs showing limited transfer; do not confuse it legally with Focus Education's **Jungle Rangers**, which was the actual FTC enforcement target.)*

### 5.2 The B2C Marketing Copy Substantiation Matrix

Before shipping an App Store description, Steam capsule subtitle, paid social ad, influencer script, or onboarding paywall screen, pass every claim through this decision tree and compliance table:

```mermaid
flowchart TD
    Claim["Proposed B2C Marketing Claim"] --> Q1{"Does it mention a clinical/health condition (ADHD, dyslexia, dementia, TBI, autism)?"}
    Q1 -->|"Yes"| Clinical["STOP: Requires FDA-grade / Human Clinical RCTs (High FTC Risk)"]
    Q1 -->|"No"| Q2{"Does it claim broad far transfer (IQ, smarter, better grades, job/SAT gains)?"}
    Q2 -->|"Yes"| Far["REWRITE OR SUBSTANTIATE: Requires Independent Active-Control RCT"]
    Q2 -->|"No"| Q3{"Does it quantify a specific learning outcome (e.g., 'equals 4 semesters', '+15% fraction score')?"}
    Q3 -->|"Yes"| Quant["VERIFY: Competent, Reliable Evidence + Clear Caveats/Link to Full Study"]
    Q3 -->|"No"| Safe["SAFE ZONE: Literal Mechanic, Curriculum Alignment, Play Experience & Co-Play Value"]
```

| Claim Category | ❌ High-Risk / Prohibited Without RCT | ✅ Safe, Defensible Alternative Copy |
| :--- | :--- | :--- |
| **General Cognition** | *"Proven to make your child smarter, sharpen focus, and boost working memory."* | *"Practice multi-step logical deduction, pattern isolation, and hypothesis testing through 40 handcrafted puzzles."* |
| **Neurodevelopmental / Health** | *"Scientifically designed for ADHD / dyslexia / preventing memory loss."* | *"Built with large touch targets, reduced visual clutter, phonetic audio support, and untimed play—ask your educator whether it fits your learner."* |
| **School Grades / Test Scores** | *"Raises standardized math grades by a full letter grade in 4 weeks."* | *"Aligned to Grade 3–4 Common Core fraction standards (NF.A.1–3); explore our curriculum map."* *(Only cite grade gains if an independent QED/RCT supports them, linking the PDF.)* |
| **Internal Metrics** | *"92% of kids learned faster with our game!"* *(based on internal level-completion rates)* | *"92% of players who completed World 1 solved equivalent two-step equations on the in-game mastery check."* |
| **Research Endorsements** | *"Backed by Stanford/MIT neuroscience!"* *(when an advisor gave a 2-hour consultation)* | *"Developed with pedagogical advising from [Named Researcher, Department], citing [Specific Framework]. No clinical trial has yet been conducted."* |
| **Testimonials & Reviews** | Featuring prize-contest winners or gifted influencer accounts without disclosure. | Always disclose material connections (`#ad`, free access, giveaway entries) under FTC Endorsement Guides; label parent quotes as individual experiences, never typical outcomes. |
| **Paid Search Keywords** | Bidding on `"cure ADHD"`, `"autism treatment"`, `"prevent Alzheimer's"` (explicitly cited in *Lumosity* & *LearningRx* complaints). | Bid strictly on task/intent queries (`"fractions game for 8 year olds"`, `"learn python puzzle game"`, `"montessori toddler app"`). |

---

## 6. The Practical B2C Efficacy Validation Roadmap (From Day 1 to Scale)

A lean indie studio does not need \$400,000 before launch to act ethically and earn parent trust. Sequence validation investment to match studio stage and revenue risk:

1. **Pre-Production (Month 0–2 · \$0–\$5k · ESSA Tier 4):**
   - Publish a **1-page Learning Blueprint / Logic Model** tying every core gameplay verb to a target skill, prerequisite, and external standard (e.g., Common Core, NGSS, CEFR, CSTA).
   - Design an explicit **anti-cheating / anti-guessing** ECD event schema in analytics (first-party, COPPA-safe) separating *trial-and-error tapping* from *conceptual mastery*.
2. **Soft Launch / Vertical Slice (Month 3–6 · \$5k–\$15k · Internal Validity Check):**
   - Run a small **think-aloud usability + paper transfer check** (`n = 20–40` target-age players). Give a 5-item *out-of-game* paper/whiteboard transfer test immediately after 30 minutes of play. If players beat your puzzles effortlessly yet fail the isomorphic paper item, you have caught a **representational disconnect** (the *DragonBox* fading failure mode) early enough to fix mechanics before launch.
3. **Post-Launch Growth (Year 1 · \$25k–\$80k · ESSA Tier 3 / Independent Pre-Post):**
   - Partner with a university education department (often partially grant-funded in Canada, the EU, or U.S. NSF/IES SBIR programs) for a preregistered **pre/post + active-control pilot** (`n = 60–150`) testing *near transfer* on a standardized, non-proprietary instrument. Publish the PDF—*even if the effect size is modest*—and document boundary conditions honestly.
4. **Scale / Subscription Category Leader (Year 2–4 · \$150k–\$500k+ · ESSA Tier 1–2):**
   - Commission an independent evaluator (e.g., WestEd, SRI, RAND, or peer-reviewed university team) to run a multi-site **cluster-randomized RCT** or propensity-matched **QED**, isolating dosage, demographics, and retention cohorts.
   - Maintain a **Marketing Claim Sign-Off Gate**: every new UA creative, email blast, store screenshot, and landing page passes a 5-minute check against the latest verified study scope (especially after major curriculum pivots or AI-tutor launches).

### Key Takeaways for Senior Product Managers

1. **Practice ≠ Transfer ≠ Intelligence:** Own near transfer in concrete domains; reject far-transfer marketing temptation completely.
2. **Instrument Stealth Assessment Early:** Build Competency, Evidence, and Task Models *during level design*, not as a post-launch BI dashboard.
3. **Disclose Limitations Voluntarily:** Naming what a study *didn't* test (e.g., "self-selected learners," "no speaking score yet") inoculates your brand against press skepticism and regulatory scrutiny.
4. **Treat *Lumosity*, *Jungle Rangers*, and *LearningRx* as Guardrails:** Remember that **search keywords**, **prize-linked testimonials**, and **implied clinical claims** trigger strict FTC liability—even without explicit cure language.
5. **Phase Your Evidence Budget:** Launch honestly on Tier 4 rationale + `n = 30` paper-transfer tests; unlock Tier 3/2/1 capital only after product-market fit validates core retention.

---

## References

1. Federal Trade Commission (2016, January 5). *Lumosity to Pay \$2 Million to Settle FTC Deceptive Advertising Charges for Its "Brain Training" Program*. [https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program)
2. Federal Trade Commission (2016, January 5). *Lumos Labs, Inc. (Lumosity Mobile and Online Cognitive Game) — Case Docket 132-3212*. [https://www.ftc.gov/legal-library/browse/cases-proceedings/132-3212-lumos-labs-inc-lumosity-mobile-online-cognitive-game](https://www.ftc.gov/legal-library/browse/cases-proceedings/132-3212-lumos-labs-inc-lumosity-mobile-online-cognitive-game)
3. Federal Trade Commission (2016, January 4). *Stipulated Final Judgment and Order — Lumos Labs, Inc.* [https://www.ftc.gov/system/files/documents/cases/160105lumoslabsstip.pdf](https://www.ftc.gov/system/files/documents/cases/160105lumoslabsstip.pdf)
4. Federal Trade Commission (2015, January 20). *Makers of Jungle Rangers Computer Game for Kids Settle FTC Charges that They Deceived Consumers with Baseless "Brain Training" Claims*. [https://www.ftc.gov/news-events/news/press-releases/2015/01/makers-jungle-rangers-computer-game-kids-settle-ftc-charges-they-deceived-consumers-baseless-brain](https://www.ftc.gov/news-events/news/press-releases/2015/01/makers-jungle-rangers-computer-game-kids-settle-ftc-charges-they-deceived-consumers-baseless-brain)
5. Federal Trade Commission (2015, April 9). *FTC Approves Final Order Barring Company from Making Unsubstantiated Claims Related to Products' Brain Training Abilities*. [https://www.ftc.gov/news-events/news/press-releases/2015/04/ftc-approves-final-order-barring-company-making-unsubstantiated-claims-related-products-brain](https://www.ftc.gov/news-events/news/press-releases/2015/04/ftc-approves-final-order-barring-company-making-unsubstantiated-claims-related-products-brain)
6. Federal Trade Commission (2016, May 18). *Marketers of One-on-One 'Brain Training' Programs Settle FTC Charges That Claims about Ability to Treat Severe Cognitive Impairments Are Unsupported*. [https://www.ftc.gov/news-events/news/press-releases/2016/05/marketers-one-one-brain-training-programs-settle-ftc-charges-claims-about-ability-treat-severe](https://www.ftc.gov/news-events/news/press-releases/2016/05/marketers-one-one-brain-training-programs-settle-ftc-charges-claims-about-ability-treat-severe)
7. Federal Trade Commission (2016, May 24). *LearningRx Franchise Corp. — Case Docket 142-3206*. [https://www.ftc.gov/legal-library/browse/cases-proceedings/142-3206-learningrx-franchise-corp](https://www.ftc.gov/legal-library/browse/cases-proceedings/142-3206-learningrx-franchise-corp)
8. Owen, A. M., Hampshire, A., Grahn, J. A., Stenton, R., Dajani, S., Burns, A. S., Howard, R. J., & Ballard, C. G. (2010). *Putting brain training to the test*. Nature, 465, 775–778 (PMC). [https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/)
9. Simons, D. J., Boot, W. R., Charness, N., Gathercole, S. E., Chabris, C. F., Hambrick, D. Z., & Stine-Morrow, E. A. L. (2016). *Do "Brain-Training" Programs Work?* Psychological Science in the Public Interest, 17(3), 103–186. [https://www.psychologicalscience.org/journals/pspi/1529100616661983/](https://www.psychologicalscience.org/journals/pspi/1529100616661983/) (also [PubMed](https://pubmed.ncbi.nlm.nih.gov/27697851/))
10. Sala, G., & Gobet, F. (2017). *Does Far Transfer Exist? Negative Evidence From Chess, Music, and Working Memory Training*. Current Directions in Psychological Science (PubMed). [https://pubmed.ncbi.nlm.nih.gov/29276344/](https://pubmed.ncbi.nlm.nih.gov/29276344/)
11. Sala, G., Aksayli, N. D., Tatlidil, K. S., Tatsumi, T., Gondo, Y., & Gobet, F. (2019). *Near and Far Transfer in Cognitive Training: A Second-Order Meta-Analysis*. Collabra: Psychology, 5(1), 18. [https://online.ucpress.edu/collabra/article/5/1/18/113004/Near-and-Far-Transfer-in-Cognitive-Training-A](https://online.ucpress.edu/collabra/article/5/1/18/113004/Near-and-Far-Transfer-in-Cognitive-Training-A)
12. Sala, G., & Gobet, F. (2020). *Working memory training in typically developing children: A multilevel meta-analysis*. Psychonomic Bulletin & Review (PubMed). [https://pubmed.ncbi.nlm.nih.gov/31939109/](https://pubmed.ncbi.nlm.nih.gov/31939109/)
13. Frontiers in Psychology (2016). *Limited Near and Far Transfer Effects of Jungle Memory Working Memory Training on Learning Mathematics in Primary School Children* (PMC). [https://pmc.ncbi.nlm.nih.gov/articles/PMC5030270/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5030270/)
14. Shute, V. J., & Ventura, M. (2013). *Stealth Assessment: Measuring and Supporting Learning in Video Games*. MIT Press (OAPEN Open Access PDF). [https://library.oapen.org/bitstream/handle/20.500.12657/26058/1004027.pdf?sequence=1](https://library.oapen.org/bitstream/handle/20.500.12657/26058/1004027.pdf?sequence=1)
15. Shute, V. J. (Florida State University). *Stealth Assessment Handbook Chapter*. [https://myweb.fsu.edu/vshute/pdf/sa_handbook.pdf](https://myweb.fsu.edu/vshute/pdf/sa_handbook.pdf)
16. Shute, V. J., & Rahimi, S. A. (Florida State University). *Evidence-Centered Foundations of Stealth Assessment*. [https://myweb.fsu.edu/vshute/pdf/saecdpreprint.pdf](https://myweb.fsu.edu/vshute/pdf/saecdpreprint.pdf)
17. Institute of Education Sciences — What Works Clearinghouse. *ESSA Tiers of Evidence*. [https://ies.ed.gov/ncee/wwc/essa](https://ies.ed.gov/ncee/wwc/essa)
18. Institute of Education Sciences (2025, January). *ESSA Tiers of Evidence Overview*. [https://ies.ed.gov/ies/2025/01/essa-tiers-evidence](https://ies.ed.gov/ies/2025/01/essa-tiers-evidence)
19. U.S. Department of Education (2022). *Finding Tier 1, Tier 2, and Tier 3 Evidence from the What Works Clearinghouse*. [https://www.ed.gov/sites/ed/files/2022/03/Finding.Tier_.1-3.Evidence.from_.the_.WWC_.2022.02.22.pdf](https://www.ed.gov/sites/ed/files/2022/03/Finding.Tier_.1-3.Evidence.from_.the_.WWC_.2022.02.22.pdf)
20. Duolingo Research. *Duolingo Efficacy Studies*. [https://www.duolingo.com/efficacy/studies](https://www.duolingo.com/efficacy/studies)
21. Jiang, X., Rollinson, J., Plonsky, L., Gustafson, E., & Pajak, B. (2021). *Evaluating the reading and listening outcomes of beginning-level Duolingo courses* (ResearchGate / Duolingo Whitepapers). [https://www.researchgate.net/publication/357763104_Evaluating_the_reading_and_listening_outcomes_of_beginning-level_Duolingo_courses](https://www.researchgate.net/publication/357763104_Evaluating_the_reading_and_listening_outcomes_of_beginning-level_Duolingo_courses)
22. Duolingo (2021, November). *Finishing Half of B1 on Duolingo Comparable to Five University Semesters in Reading and Listening*. [https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_2021.pdf](https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_2021.pdf)
23. Duolingo (2022). *Developing Reading and Listening Proficiency with Duolingo (A2 to B1)*. [https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_A2_to_B1_2022.pdf](https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_language_read_listen_A2_to_B1_2022.pdf)
24. Avant Assessment / CALICO Journal (2024). *The Effectiveness of Duolingo English Courses in Developing Reading and Listening Proficiency*. [https://www.avantassessment.com/wp-content/uploads/Duolingo-English-Courses-in-Developing-Proficiency.pdf](https://www.avantassessment.com/wp-content/uploads/Duolingo-English-Courses-in-Developing-Proficiency.pdf)
25. WestEd (2019, June). *A Cross-State Evaluation of MIND Research Institute's ST Math Program and Math Performance*. [https://www.wested.org/resource/st-math-evaluation/](https://www.wested.org/resource/st-math-evaluation/) (Full PDF: [WestEd Report](https://wested2024.s3.us-west-1.amazonaws.com/wp-content/uploads/2024/07/11170048/ST-Math-Evaluation-Report-June-2019.pdf))
26. SRI Education (2020, February). *ST Math: Nonregulatory ESSA Standards Evidence Review & What Works Clearinghouse Standards Review*. [https://www.sri.com/publication/education-learning-pubs/stem-and-computer-science-pubs/st-math-nonregulatory-essa-standards-evidence-review-what-works-clearinghouse-standards-review/](https://www.sri.com/publication/education-learning-pubs/stem-and-computer-science-pubs/st-math-nonregulatory-essa-standards-evidence-review-what-works-clearinghouse-standards-review/)
27. Evidence for ESSA (2023). *ST Math (Spatial Temporal Math) Review*. [https://www.evidenceforessa.org/program/st-math-spatial-temporal-math/](https://www.evidenceforessa.org/program/st-math-spatial-temporal-math/)
28. MIND Education (2025, July). *Why ST Math's ESSA Tier 1 Rating Means More Than a Checkmark*. [https://www.mindeducation.org/resources/why-st-maths-essa-tier-1-rating-means-more-than-a-checkmark/](https://www.mindeducation.org/resources/why-st-maths-essa-tier-1-rating-means-more-than-a-checkmark/)
29. Ululab. *Slice Fractions Press Kit (UQAM Pedagogical Advising & Research Summary)*. [https://ululab.com/press-kit-slice-fractions/](https://ululab.com/press-kit-slice-fractions/)
30. Boucher-Genesse, F., Dumont, J.-G., Riopel, M., et al. (2019). *Integrating a Game Design Model in a Serious Video Game for Learning Fractions in Mathematics*. Journal of Computers in Mathematics and Science Teaching, 38(1), 5–29. [https://www.researchgate.net/publication/334046026_Integrating_a_Game_Design_Model_in_a_Serious_Video_Game_for_Learning_Fractions_in_Mathematics_Journal_of_Computers_in_Mathematics_and_Science_Teaching](https://www.researchgate.net/publication/334046026_Integrating_a_Game_Design_Model_in_a_Serious_Video_Game_for_Learning_Fractions_in_Mathematics_Journal_of_Computers_in_Mathematics_and_Science_Teaching)
31. Axolotl Adventure Research Audit (2026). *Math Learning Apps for Ages 8 to 11 — Competitive Landscape & Evidence Verification*. [https://axolotladventure.com/research/05-competitive-landscape](https://axolotladventure.com/research/05-competitive-landscape)
32. McTigue, E. M., Solheim, O. J., Zimmer, W. K., & Uppstad, P. H. (2020). *Critically Reviewing GraphoGame Across the World*. Reading Research Quarterly, 55(1), 45–73 (ERIC). [https://eric.ed.gov/?id=EJ1238280](https://eric.ed.gov/?id=EJ1238280)
33. GraphoGame Research Portal. *Evidence & Publications*. [https://graphogame.com/evidence/](https://graphogame.com/evidence/)
34. Frontiers in Education (2020). *An Evaluation of the Efficacy of GraphoGame Rime for Promoting English Phonics Knowledge in Poor Readers*. [https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2020.00132/full](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2020.00132/full)
35. Scientific Studies of Reading / Taylor & Francis (2022). *Testing the Effects of GraphoGame Against a Computer-Assisted Math Intervention in Primary School*. [https://www.tandfonline.com/doi/full/10.1080/10888438.2022.2052884](https://www.tandfonline.com/doi/full/10.1080/10888438.2022.2052884)
36. University of Washington Center for Game Science / DragonBox. *Algebra Challenge*. [https://dragonbox.com/about/algebra-challenge](https://dragonbox.com/about/algebra-challenge)
37. PMC Review (2023). *The Impacts of Three Educational Technologies on Algebraic Understanding*. [https://pmc.ncbi.nlm.nih.gov/articles/PMC10125888/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10125888/)
38. Cambridge University Press / *Studies in Second Language Acquisition* (2026). *Comparing the Effectiveness of Duolingo, Classroom Instruction, and Blended Conditions*. [https://www.cambridge.org/core/services/aop-cambridge-core/content/view/68C0E7E296669798089C84CDC7F3BB9E/S0272263126101521a.pdf/comparing_the_effectiveness_of_duolingo_classroom_instruction_and_classroom_duolingo_instruction_conditions_on_beginnerlevel_french_language_development.pdf](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/68C0E7E296669798089C84CDC7F3BB9E/S0272263126101521a.pdf/comparing_the_effectiveness_of_duolingo_classroom_instruction_and_classroom_duolingo_instruction_conditions_on_beginnerlevel_french_language_development.pdf)

---

[← Topic Index](../README.md) | [← Previous](./26_synchronous_social_loops_party_quizzes_and_rpg_wrappers.md) | [Next →](./28_buyer_vs_user_ux_coppa_privacy_and_parent_telemetry.md)
