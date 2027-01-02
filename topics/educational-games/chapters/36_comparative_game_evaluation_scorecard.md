[← Topic Index](../README.md) | [← Previous](./35_execution_playbooks_vertical_slices_and_gtm_discovery.md) | [Next →](./37_synthesis_rubric_and_master_bibliography.md)

# Chapter 16: The Comparative Educational Game Evaluation Scorecard — 100-Point Behaviorally Anchored Rubric & 20 Calibrated Benchmarks

> **Core Premise:** Traditional game-review aggregators fail educational, constructivist, and skill-acquisition games in opposite directions: *Metacritic* penalizes quiet toddler toyboxes for lacking combat tension, while classroom buyers praise flashy multiple-choice quiz wrappers that teach nothing new and manipulate children into begging for paid upgrades. This chapter replaces intuition with a **100-Point Behaviorally Anchored Rating Scale (BARS)** calibrated across all **20 Part III case studies (`04_`–`23_`)**, four subgenre weighting profiles, and **non-negotiable floor thresholds** that stop high "fun" scores from masking COPPA, privacy, or deceptive-efficacy failures.

---

## 16.1 Methodology, Purpose & Subgenre Weighting Variants

Single-axis "edutainment scores" routinely conflate fundamentally incompatible products. Asking whether *Pok Pok Playroom* (a calm, zero-text Montessori digital toybox for ages 2–6), *Turing Complete* (a ruthless NAND-to-CPU assembly puzzle game for adult PC tinkerers), *Duolingo* (a \$1.04B/year mobile habit subscription), and *Kahoot!* (a synchronous classroom TV game show) succeed on an identical curve obscures *why* each one works—and *how* studios fail when they borrow the wrong neighbor's mechanics.

To solve this, our evaluation framework uses **three structural layers**:

1. **Equal-Weight 100-Point Baseline (`Base`):** Ten orthogonal dimensions scored as integers `0–10` and summed directly (`10 pts` each, maximum `100`). This provides a transparent, un-gamed yardstick for cross-monograph comparison across all 20 case studies (`./04_`–`./23_`).
2. **Four Subgenre Weighting Variants (`V1–V4`):** Real B2C greenlights happen *inside* a product lane, not across the entire history of computing. Table 16.1 multiplies each raw `0–10` score by lane-specific weights totaling `100`, using the formula:
   $$\text{Weighted Score} = \sum_{i=1}^{10} \left(\frac{\text{Raw}_i}{10}\right) \times W_i$$
3. **Hard Floor Overrides (Gate 0–2 Safety Veto):** No weighted average can compensate for a toxic legal, ethical, or pedagogical defect. Scoring **`≤ 4` on D9 (Safety, Child Privacy & Monetization Ethics)** triggers an **automatic shipping freeze**, regardless of `D4` (Fun) or `D10` (Commercial Growth); scoring **`≤ 4` on D2 (Pedagogical Fidelity)** restricts marketing claims strictly to *entertainment / playful practice*, blocking clinical or academic efficacy promises.

```mermaid
flowchart LR
    A["Primary Sources & Playtest Capture"] --> B["Score D1-D10 Raw Integers (0-10)"]
    B --> C["Equal-Weight Baseline (Sum / 100)"]
    B --> D["Apply Lane Weights (V1-V4)"]
    C --> E{"Floor Check: D9 <= 4 or D1/D2 <= 4?"}
    D --> E
    E -- "D9 <= 4 (Safety/FTC Fail)" --> F["HOLD: Fix Privacy / Billing First"]
    E -- "D2 <= 4 (Transfer Fail)" --> G["RESTRICT: Entertainment Claims Only"]
    E -- "All Floors Cleared" --> H["Assign Tier S / A / B / C & Gate 0-2 Action"]
```
*Figure 16.1 — End-to-end BARS scoring and Gate 0–2 decision pipeline. Raw scores are grounded strictly in verified product evidence before applying lane weights or floor overrides.*

### Epistemic Tagging: Actuals vs. Rubric Models

Every numerical score in this chapter is an **analytical rubric judgment (`Illustrative Model`)** authored from primary design documentation, peer-reviewed empirical studies, walkthrough-grounded play audits, and verified commercial/regulatory records compiled across Parts I–IV. Where factual metrics are cited (e.g., unit sales, SEC revenue, Metacritic scores, FTC settlements, NSF grants), each entry distinguishes **Disclosed Actuals** from **Third-Party Estimates**.

### The Four Subgenre Weighting Variants

Table 16.1 defines the exact point allocation for the Equal-Weight Baseline and the four commercial B2C product lanes analyzed across Chapters 13–15.

| Dimension | Short Label | **Base (Equal)** | **V1: Early-Childhood Toybox** | **V2: Steam "Stealth" Indie** | **V3: Adult Daily-Habit Sub** | **V4: Social Quiz-RPG** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **D1** | Intrinsic Mechanical Integration | `10` | `8` | `16` | `4` | `6` |
| **D2** | Pedagogical Fidelity & Transfer | `10` | `6` | `10` | `12` | `10` |
| **D3** | Scaffolding Fade & Productive Failure | `10` | `10` | `12` | `6` | `6` |
| **D4** | Core "Fun" & Intrinsic Game Loop | `10` | `10` | `16` | `10` | `16` |
| **D5** | Adaptive Mastery & Retention Engine | `10` | `6` | `8` | `18` | `10` |
| **D6** | Cognitive Load, Aesthetics & Age-Band Fit | `10` | `14` | `8` | `6` | `8` |
| **D7** | Input Ergonomics & Platform Accessibility | `10` | `12` | `8` | `8` | `8` |
| **D8** | Audio, Phonetic & Feedback Clarity | `10` | `12` | `6` | `10` | `4` |
| **D9** | Safety, Privacy & Monetization Ethics | `10` | `16` | `6` | `10` | `16` |
| **D10** | B2C Commercial Durability & Organic Growth | `10` | `6` | `10` | `16` | `16` |
| | **TOTAL WEIGHT** | **`100`** | **`100`** | **`100`** | **`100`** | **`100`** |

*Design Rationale for Lane Shifts:*
- **V1 — Early-Childhood Toybox (Ages 2–6):** Heavily weights **safety/COPPA/zero-ad calm (`D9=16`)**, **low-stimulation visual fit (`D6=14`)**, **toddler motor ergonomics (`D7=12`)**, and **phonetic/audio clarity (`D8=12`)**, while easing formal adaptive mastery (`D5=6`) and viral scaling (`D10=6`) because preschool play favors open-ended curiosity over streak pressure.
- **V2 — Steam "Stealth Learning" Indie (Ages 12–Adult):** Concentrates **`32%` of total weight on `D1 + D4`** (intrinsic learning mechanics + voluntary fun) and **`12%` on `D3`** (preventing mid-game scaffolding cliffs), while discounting classroom-grade COPPA overhead (`D9=6`) and muted commute audio (`D8=6`).
- **V3 — Adult Daily-Habit Subscription:** Allocates **`34%` to `D5 + D10`** (SRS/IRT retention engines + multi-year renewal economics), **`12%` to `D2`** (verifiable skill gains driving retention), and **`10%` to `D9`** (FTC billing transparency / cancel-flow hygiene).
- **V4 — Social Quiz-RPG & School-to-Home:** Elevates **`D4 + D9 + D10` to `48%`**, reflecting that social anticipation (`D4=16`) and zero-CAC classroom seeding (`D10=16`) collapse rapidly if peer-envy monetization or COPPA violations (`D9=16`) trigger educator bans or regulatory intervention.

---

## 16.2 Complete 10-Dimension Behaviorally Anchored Rubric (BARS)

Each dimension uses an **integer `0–10` scale** anchored around observable behaviors at **`2`, `5`, `8`, and `10`** (with `0` reserved for complete absence or active harm; `4`, `6`, `7`, and `9` interpolated cleanly when a title exhibits *split* behaviors across adjacent anchors—for example, `9` denotes meeting every `8` criterion while demonstrating one aspect of `10`, and `6` denotes slightly clearing the `5` threshold without full consistency).

### Table 16.2A — Dimensions D1–D5 (Pedagogy, Core Loop & Mastery Engineering)

| Dim | **Anchor `2` (Deficient / Harmful)** | **Anchor `5` (Functional / Split)** | **Anchor `8` (Strong / Best-in-Class Craft)** | **Anchor `10` (Genre-Defining Benchmark)** |
| :--- | :--- | :--- | :--- | :--- |
| **D1: Intrinsic Mechanical Integration** *(vs. Chocolate-Covered Broccoli)* | Learning is strictly an external tollgate blocking unrelated arcade action; players optimize to *skip* or guess past the lesson (*Math Blaster!* shooting gap; *Habgood & Ainsworth, 2011* extrinsic condition). | Skill and fantasy touch intermittently: some mechanics embody the concept, while others fall back on multiple-choice pop-ups, flashcard prompts, or static text panels (*Carmen* lookup menu; *Duolingo* sentence taps). | Core gameplay verbs directly manipulate the target domain's rules, constraints, or causal model. Removing the learning removes the game (*DragonBox* isolation; *HRM* opcode deck; *Oregon Trail* logistics). | Seamless total isomorphism: playing *is* authentically doing the discipline at real abstraction depth, with zero external worksheet framing (*Zoombinis*, *SimCity*, *TIM*, *KSP*, *Turing Complete*, *Rocky's Boots*). |
| **D2: Pedagogical Fidelity & Transfer Evidence** *(RCTs / Near vs. Far Transfer)* | Unsubstantiated or refuted far-transfer claims (*"raises IQ"*), or teaches actively incorrect mental models; zero external validation and high risk of rote illusion (*Lumosity*-style hype; *Owen et al., 2010*). | Solid domain-accurate content for *near-transfer* drill/fluency, yet thin evidence on conceptual understanding or real-world transfer; limited or purely internal pre/post metrics (*Math Blaster!*, *Kahoot!*). | Grounded in peer-reviewed learning science, authentic domain constraints, or credible quasi-experimental/academic studies; players build verifiable, transferable mental models (*KSP*, *Rocksmith 2014*, *Discovery Tour*, *Minecraft Edu*). | Gold-standard empirical or real-world transfer: NSF-backed psychometric/RCT validation OR direct production-grade tool mastery transferable 1:1 to real engineering/logic (*Zoombinis* NSF \$1.9M grant; *Turing Complete* NAND→CPU). |
| **D3: Scaffolding Fade & Productive Failure** *(ZPD, Hints & Zero-Shame Retry)* | Brutal unassisted difficulty cliff or punishing RNG fail states that force restarts from zero with shame cues, causing >60% novice abandonment (*Robot Odyssey*'s raw-chip wall). | Basic tutorial text or linear hints exist, but fading is uneven—either hand-holding forever (giving away answers) or dropping novices abruptly into steep mid-game spikes (*Oregon Trail*, *Turing Complete* ALU→ISA jump). | Thoughtful gradual release across the Zone of Proximal Development: instant zero-shame retry, worked visual examples, layered optional hints, and comedic/benign failure feedback (*Freddi Fish*, *Duolingo*, *Zoombinis*, *Minecraft*). | Masterclass concreteness fading & safe sandbox experimentation: novices discover invariants wordlessly via immediate deterministic consequences, and supports dissolve cleanly without text walls (*TIM*, *DragonBox*, *Rocksmith 2014*, *Pok Pok*). |
| **D4: Core "Fun" & Intrinsic Game Loop** *(Voluntary Play Without a Grade)* | Players stop the instant external rewards, homework assignments, or parent bribes disappear; feels indistinguishable from a timed digital worksheet. | Tolerably engaging for short bursts or driven mainly by external badges/extrinsic loot rather than intrinsic agency; notable loop repetitiveness after the opening hour (*Math Blaster!*, *Discovery Tour* museum fatigue). | Genuinely absorbing session flow: clear short/medium-term curiosity, juicy feedback, satisfying problem-solving relief, or strong social excitement that sustains voluntary replays (*Carmen*, *Duolingo*, *DragonBox*, *HRM*, *Endl/Pok*). | Unquestionable "real game" parity: commercial players with zero educational intent buy, stream, mod, and sink dozens to thousands of hours voluntarily (*SimCity*, *Minecraft*, *KSP*, *Zoombinis*, *TIM*, *Turing Complete*, *Freddi Fish*). |
| **D5: Adaptive Mastery & Retention Engine** *(BKT / IRT / SRS / Replayability)* | Static linear sequence with identical difficulty for every learner and zero replay value after one clear; no spaced review or mastery diagnostics (*static CD-ROM tour*). | Fixed difficulty tiers, basic randomized item banks, or simple procedural variety without longitudinal forgetting-curve modeling or competency tracing (*Oregon Trail*, *TIM*, *SimCity*). | Dynamic difficulty adjustment (DDA), automated anti-overfitting test suites, rich multi-year replayability/UGC, or daily micro-habit cadence sustaining long-term practice (*Brain Age*, *Rocksmith 2014*, *KSP*, *Zoombinis*, *Turing Complete*). | Production-grade adaptive modeling directly steering practice: trainable SRS/HLR/BKT/IRT pipelines targeting optimal difficulty (~85% zone) at massive scale, OR boundless systemic UGC retention (*Duolingo* HLR/Birdbrain; *Minecraft* ecosystem). |

### Table 16.2B — Dimensions D6–D10 (Craft, Ergonomics, Safety & Commercial Durability)

| Dim | **Anchor `2` (Deficient / Harmful)** | **Anchor `5` (Functional / Split)** | **Anchor `8` (Strong / Best-in-Class Craft)** | **Anchor `10` (Genre-Defining Benchmark)** |
| :--- | :--- | :--- | :--- | :--- |
| **D6: Cognitive Load, Aesthetics & Age-Band Fit** *(CLT, CVD & Babyishness Cliff)* | Visual clutter, flashing sensory overload, illegible text/low contrast, red-green-only encoding, or patronizing "babyish" cartoon tropes that alienate the target age band. | Readable primary UI but dated/busy panels, sporadic wall-of-text modals, weak colorblind redundancy, or minor aesthetic mismatch across ages (*Mavis/TotD*, *Math Blaster!*, *Prodigy/Kahoot*). | Clean figure-ground hierarchy honoring Cognitive Load Theory (Sweller/Mayer), strong colorblind-safe dual encoding (shape+label+hue), and tasteful art matching exact age expectations (*SimCity*, *TIM*, *Brain Age*, *Duolingo*, *HRM/7BH*, *Turing Complete*). | Iconic, timeless visual craft completely free of extraneous load and hyper-calibrated to developmental perception—simultaneously calming, memorable, and dignified (*Pok Pok Playroom*, *Endless Alphabet*, *Freddi Fish*, *DragonBox*, *Zoombinis*, *Minecraft*). |
| **D7: Input Ergonomics & Platform Accessibility** *(Developmental Motor UX)* | Frequent accidental mis-taps, cramped hit targets (<44 pt for kids), severe hardware/latency friction, broken controller/touch parity, or reading-level barriers blocking core verbs (*Robot Odyssey* joystick-wire friction). | Workable primary-platform input with noticeable friction on secondary devices, rigid single-modality controls, or minor calibration/OCR misreads (*Rockys/RO*, *Brain Age* OCR, *Rocksmith* TV HDMI latency, *Turing Complete* Deck glyphs). | Forgiving hitboxes, responsive drag/drop or keyboard-first precision, reliable cross-platform parity, and sensible accessibility options such as captions, pause, or left-handed flips (*Zoombinis*, *TIM*, *SimCity*, *HRM*, *Kahoot/Blooket*). | Effortless, developmentally native input across target hardware: toddler whole-hand forgiving touch with zero fail penalty, or razor-sharp multi-platform ergonomics serving novices through pros (*Pok Pok*, *Endless Alphabet*, *Duolingo*, *DragonBox*, *Freddi Fish*, *Minecraft*). |
| **D8: Audio, Phonetic & Feedback Clarity** *(Mute Parity, Foley & Timely Correction)* | Grating looping jingles, shrill punitive buzzer sounds, mispronounced phonics/audio cues, severe latency desync, or audio-only instructions with zero visual fallback. | Functional retro chimes or serviceable voiceover; limited acoustic differentiation between near-miss errors and mastery, or awkward mute-mode usability (*Math Blaster!*, *Prodigy/Blooket* silent loops). | Warm, crisp feedback audio synced tightly to action; clear corrective cues without shame; clean mute parity via captions/visuals (*TIM*, *Minecraft*, *KSP*, *HRM/7BH*, *Duolingo*, *Rocksmith 2014* pitch detection). | Extraordinary acoustic pedagogy: handcrafted analog foley, theatrical narration, or phonetic precision that genuinely calms, guides, and reinforces memory—working seamlessly with or without sound (*Pok Pok*, *Endless Alphabet*, *Zoombinis*, *Freddi Fish*, *Discovery Tour*). |
| **D9: Safety, Child Privacy & Monetization Ethics** *(COPPA / GDPR-K / FTC Hygiene)* | **HARD RED FLAG (`≤ 4`):** Dark-pattern peer-envy upsells targeting kids, hidden behavioral ad-tracking/SDKs, deceptive billing or broken cancel flows, unmoderated minor chat, or FTC/COPPA complaints (*Prodigy* 2021 FTC complaint). | Mixed ethics: no egregious illegal tracking, yet noticeable friction loops, aggressive in-app upsell nudges, subscription fatigue, or minor unresolved billing/licensing trust gaps (*Duolingo* Energy/Max push; *Rocksmith* delisting; *DragonBox* Kahoot! sub migration). | Clean, transparent commercial contract with clear pricing, Parental Gates/VPC awareness, minimal friction, and honest marketing claims (*Oregon Trail*, *Carmen*, *Brain Age*, *Minecraft* core, *KSP*, *Freddi Fish*, *Math Blaster!* retail box). | Unimpeachable trust sanctuary: zero ads, zero loot boxes, zero third-party behavioral trackers, zero predatory urgency, clear buy-once or family-first flat pricing, and transparent ethical positioning (*Pok Pok*, *Endless Alphabet*, *Zoombinis*, *SimCity*, *TIM*, *HRM/7BH*, *Turing Complete*, *Rocky's Boots*). |
| **D10: B2C Commercial Durability & Organic Growth** *(LTV / MSRP Tail / Viral Loop)* | Ephemeral launch spike, dead catalog tail, high CAC with weak retention, unrecoverable licensing cliff, or buy-once studio shutdown despite acclaim (*Endless Alphabet* post-2022 abandonment; *Discovery Tour* standalone ceiling). | Respectable niche catalog or solid historical sales, yet constrained total addressable market, sunset distribution, or hardware/licensing fragility (*Rocksmith 2014* 10-yr license expiry; *Rocky's Boots*; *TIM* / *Zoombinis* niche ceiling). | Strong multi-year Steam/App Store tail, profitable indie margin, healthy organic word-of-mouth/streamer reach, or successful subscription unit economics (*HRM/7BH*, *DragonBox* \$18M exit, *Freddi Fish* 15M+ line, *Turing Complete* EA tail). | Multi-decade cultural flywheel or billion-dollar B2C compounding engine: massive organic/school-to-home virality, enduring IP expansion, or durable category leadership (*Minecraft* 300M+ copies, *Duolingo* \$1.04B FY25 rev, *Oregon Trail*, *SimCity*, *Carmen*, *Brain Age*, *KSP*, *Kahoot!/Blooket*). |

---

## 16.3 Master 20-Case-Study Calibrated Benchmark Matrix

Table 16.3 scores **all 20 Part III Case Studies (`./04_`–`./23_`)** using the exact integer `0–10` rubric above. Every row's `Base` score equals the **exact arithmetic sum** of `D1` through `D10` (`max = 100`). Weighted scores under **V1 (Early-Childhood Toybox)**, **V2 (Steam "Stealth" Indie)**, **V3 (Adult Daily-Habit Sub)**, and **V4 (Social Quiz-RPG)** are Python-verified against Table 16.1. **Paired and multi-title chapters** (`CS02`, `CS03`, `CS09`, `CS13`, `CS15`, `CS18`, `CS20`) are disaggregated individually in Table 16.4 immediately below.

| Rank | Tier | Case Study (Part III) | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | **Base** | **V1 Toy** | **V2 Steam** | **V3 Habit** | **V4 Quiz** |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **S** | **CS11: [*Minecraft* & *Minecraft Edu*](./14_minecraft_and_minecraft_education.md)** | 9 | 8 | 8 | 10 | 9 | 9 | 9 | 8 | 8 | 10 | **88** | 87.2 | **89.2** | **88.8** | **89.6** |
| **2** | **S** | **CS08: [*Zoombinis* (1996 / 2015)](./11_zoombinis.md)** | 10 | 10 | 8 | 9 | 8 | 9 | 8 | 9 | 10 | 7 | **88** | **89.0** | 88.4 | 86.2 | 87.6 |
| **3** | **A** | **CS12: [*Kerbal Space Program* (2011/15)](./15_kerbal_space_program.md)** | 10 | 9 | 7 | 10 | 8 | 7 | 7 | 8 | 9 | 9 | **84** | 82.8 | **86.2** | 84.6 | 86.4 |
| **4** | **A** | **CS06: [*The Incredible Machine* (1993)](./09_the_incredible_machine.md)** | 10 | 8 | 9 | 9 | 7 | 8 | 8 | 8 | 10 | 7 | **84** | **85.6** | **85.4** | 81.0 | 84.0 |
| **5** | **A** | **CS05: [*SimCity* (1989)](./08_simcity_classic.md)** | 10 | 8 | 6 | 10 | 7 | 8 | 8 | 7 | 10 | 9 | **83** | 83.6 | 84.8 | 82.4 | 86.6 |
| **6** | **A** | **CS19: [*Turing Complete* (2021/26)](./22_turing_complete.md)** | 10 | 10 | 6 | 9 | 8 | 8 | 7 | 7 | 10 | 7 | **82** | 82.0 | 83.2 | 81.6 | 84.0 |
| **7** | **A** | **CS20: [*Endless Alphabet* & *Pok Pok*](./23_endless_alphabet_and_pok_pok_playroom.md)** \* | 8 | 6 | 9 | 8 | 5 | 10 | 10 | 10 | 10 | 6 | **82** | **87.6** | 80.4 | 76.4 | 79.6 |
| **8** | **A** | **CS15: [*HRM* & *7 Billion Humans*](./18_human_resource_machine_and_7_billion_humans.md)** \* | 9 | 8 | 7 | 8 | 7 | 8 | 8 | 8 | 10 | 8 | **81** | 82.4 | 80.8 | 80.0 | 82.2 |
| **9** | **A** | **CS17: [*Duolingo* (2012–26)](./20_duolingo.md)** | 6 | 7 | 8 | 8 | 10 | 8 | 9 | 8 | 7 | 10 | **81** | 79.8 | 79.6 | **84.6** | 82.2 |
| **10** | **A** | **CS13: [*DragonBox Algebra & Numbers*](./16_dragonbox_algebra_and_numbers.md)** \* | 9 | 7 | 9 | 8 | 7 | 9 | 9 | 7 | 7 | 8 | **80** | 80.4 | 81.4 | 77.4 | 78.8 |
| **11** | **A** | **CS07: [*Freddi Fish* & Humongous](./10_freddi_fish_and_humongous_junior_adventures.md)** | 7 | 6 | 8 | 9 | 6 | 9 | 9 | 9 | 9 | 8 | **80** | 83.2 | 79.2 | 78.0 | 80.6 |
| **12** | **A** | **CS14: [*Rocksmith 2014* (2013/16)](./17_rocksmith_2014.md)** | 9 | 8 | 9 | 9 | 8 | 7 | 7 | 8 | 7 | 6 | **78** | 77.4 | 80.2 | 76.4 | 76.4 |
| **13** | **B** | **CS02: [*Rocky's Boots* & *Robot Odyssey*](./05_rockys_boots.md)** \* | 10 | 9 | 6 | 8 | 6 | 7 | 6 | 6 | 10 | 6 | **74** | 74.8 | 75.8 | 71.8 | 75.8 |
| **14** | **B** | **CS01: [*The Oregon Trail* (1971/85/21)](./04_the_oregon_trail.md)** | 8 | 7 | 6 | 8 | 6 | 7 | 7 | 6 | 9 | 9 | **73** | 73.4 | 73.8 | 73.2 | 76.6 |
| **15** | **B** | **CS04: [*Carmen Sandiego* (1985)](./07_carmen_sandiego.md)** | 7 | 6 | 7 | 8 | 6 | 7 | 7 | 7 | 9 | 9 | **73** | 74.2 | 73.0 | 73.2 | 76.0 |
| **16** | **B** | **CS10: [*Brain Age* (2005)](./13_brain_age_kawashima.md)** † | 6 | **4** | 7 | 8 | 8 | 8 | 7 | 7 | 8 | 9 | **72** | 73.2 | 71.2 | 73.6 | 74.6 |
| **17** | **B** | **CS09: [*Mavis Beacon* vs. *TotD*](./12_mavis_beacon_and_typing_of_the_dead.md)** \* | 7 | 7 | 7 | 7 | 7 | 6 | 7 | 7 | 7 | 8 | **70** | 69.2 | 70.2 | 71.0 | 70.8 |
| **18** | **B** | **CS16: [*AC Discovery Tour* (2018–21)](./19_assassins_creed_discovery_tour.md)** † | 5 | 8 | 7 | 6 | **4** | 9 | 7 | 9 | 9 | 5 | **69** | 73.4 | 65.8 | 66.0 | 67.6 |
| **19** | **C** | **CS18: [*Prodigy*, *Kahoot!* & *Blooket*](./21_prodigy_math_kahoot_and_blooket.md)** \* ‡ | **4** | 5 | 5 | 8 | 7 | 6 | 8 | 6 | **4** | 9 | **62** | 60.4 | 62.0 | 65.6 | 64.6 |
| **20** | **C** | **CS03: [*Math Blaster!* & *Number Munchers*](./06_math_blaster_and_number_munchers.md)** \* | 5 | 5 | 6 | 5 | 6 | 6 | 7 | 5 | 8 | 7 | **60** | 61.4 | 58.2 | 60.8 | 62.0 |
| | | **20-Case-Study Corpus Mean** | **7.95** | **7.30** | **7.25** | **8.25** | **7.00** | **7.80** | **7.75** | **7.50** | **8.55** | **7.85** | **77.20** | **77.8** | **77.4** | **76.6** | **78.6** |

*\*Composite portfolio row for a paired or multi-title chapter; see Table 16.4 for individual sub-title scores.*
*†Triggers a single-dimension diagnostic warning (`≤ 4`): **Brain Age** (`D2=4`, far-transfer limits) and **AC Discovery Tour** (`D5=4`, low replay/adaptive engine).*
*‡Triggers **Hard Safety Floor Red-Flag Hold (`D9 ≤ 4`)** driven primarily by *Prodigy Math*'s `D9=2` peer-envy upselling & 2021 FTC complaint (see Section 16.6).*

```mermaid
xychart-beta
    title "20 Case Studies: Equal-Weight Base (Bar) vs. Steam Indie V2 (Line)"
    x-axis ["Minecrft", "Zoombini", "KSP", "TIM", "SimCity", "TuringC", "Endl/Pok", "HRM/7BH", "Duolingo", "DragonBx", "Freddi", "Rocksmit", "Rockys", "Oregon", "Carmen", "BrainAge", "Mavis/ToD", "DiscTour", "Prd/Kah", "MBlast"]
    y-axis "100-Point BARS Score" 55 --> 92
    bar [88, 88, 84, 84, 83, 82, 82, 81, 81, 80, 80, 78, 74, 73, 73, 72, 70, 69, 62, 60]
    line [89.2, 88.4, 86.2, 85.4, 84.8, 83.2, 80.4, 80.8, 79.6, 81.4, 79.2, 80.2, 75.8, 73.8, 73.0, 71.2, 70.2, 65.8, 62.0, 58.2]
```
*Figure 16.2 — Bars show Equal-Weight Base Scores (`sum/100`, descending across all 20 case studies). Line traces V2 (Steam "Stealth Learning" Indie weights). Notice how **KSP (`86.2`)**, **The Incredible Machine (`85.4`)**, and **Minecraft (`89.2`)** pull upward into Tier S under V2, whereas **AC Discovery Tour (`−3.2`)** and **Math Blaster!/Number Munchers (`−1.8`)** drop sharpest when intrinsic mechanical depth dominates.*

### Table 16.4 — Disaggregated Sub-Title Scores for Paired & Multi-Title Chapters

Composite rows hide dramatic *within-chapter* design divergences—most strikingly **+11 points** separating *Pok Pok Playroom* (`87`) from *Endless Alphabet* (`76`), **+12 points** separating *Rocky's Boots* (`80`) from *Robot Odyssey* (`68`), and **+11 points** separating *Number Munchers* (`66`) from *Math Blaster!* (`55`). Table 16.4 scores every individual title separately so teams never mistake a composite average for uniform quality.

| Parent Chapter | Individual Title | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | **Base** | **V1 Toy** | **V2 Steam** | **V3 Habit** | **V4 Quiz** | Key Divergence Driver |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **CS02** | ***Rocky's Boots* (1982)** | 10 | 9 | 8 | 8 | 6 | 8 | 7 | 7 | 10 | 7 | **80** | 81.2 | 81.4 | 77.0 | 80.6 | Gentle room-by-room logic ramp |
| **CS02** | ***Robot Odyssey* (1984)** | 10 | 10 | **3** | 8 | 6 | 6 | 5 | 5 | 10 | 5 | **68** | 68.0 | 70.0 | 67.2 | 71.4 | Brutal scaffolding cliff (`D3=3`) |
| **CS03** | ***Math Blaster!* (1983/87)** | **2** | **4** | 5 | **4** | 6 | 6 | 7 | 5 | 8 | 8 | **55** | 57.0 | 50.6 | 58.4 | 58.6 | Pure extrinsic broccoli wrapper (`D1=2`) |
| **CS03** | ***Number Munchers* (1986)** | 7 | 6 | 6 | 7 | 6 | 7 | 7 | 5 | 9 | 6 | **66** | 68.0 | 66.0 | 64.8 | 68.2 | Integrated grid scanning + chase tension |
| **CS09** | ***Mavis Beacon* (1987–97)** | 5 | 8 | 8 | 5 | 8 | 6 | 8 | 6 | 6 | 9 | **69** | 66.8 | 67.4 | 72.2 | 69.4 | Strong SRS diagnostics, weak fun (`D4=5`) |
| **CS09** | ***Typing of the Dead* (1999/13)** | 10 | 7 | 6 | 9 | 5 | 6 | 6 | 8 | 8 | 6 | **71** | 71.8 | 73.8 | 68.0 | 71.2 | Peak intrinsic verb (`D1=10`), no SRS (`D5=5`) |
| **CS13** | ***DragonBox Algebra 5+/12+*** | 9 | 7 | 9 | 8 | 7 | 9 | 9 | 7 | 7 | 8 | **80** | 80.4 | 81.4 | 77.4 | 78.8 | Paper-transfer gap (`Long & Aleven`) |
| **CS13** | ***DragonBox Numbers* (2015)** | 9 | 8 | 9 | 8 | 7 | 9 | 9 | 7 | 7 | 7 | **80** | 80.4 | 81.4 | 77.0 | 78.2 | Stronger Cuisenaire concrete grounding |
| **CS15** | ***Human Resource Machine* (2015)** | 9 | 8 | 7 | 8 | 7 | 9 | 9 | 8 | 10 | 8 | **83** | 85.0 | 82.4 | 81.4 | 83.8 | Tighter onboarding & touch parity |
| **CS15** | ***7 Billion Humans* (2018)** | 9 | 8 | 7 | 8 | 7 | 8 | 7 | 8 | 10 | 7 | **79** | 80.6 | 79.0 | 77.6 | 79.8 | Parallel-sim clutter & random-walk hacks |
| **CS18** | ***Prodigy Math* (2013–26)** ‡ | **3** | 6 | 6 | 7 | 8 | 6 | 8 | 6 | **2** | 8 | **60** | 57.0 | 59.6 | 64.2 | 60.2 | **FTC/peer-envy veto (`D9=2`)** |
| **CS18** | ***Kahoot!* (2013–26)** | 5 | 5 | 5 | 8 | 6 | 7 | 9 | 7 | 6 | 9 | **67** | 67.6 | 66.2 | 68.6 | 69.4 | Live social TV show, speed-guess bias |
| **CS18** | ***Blooket* (2020–26)** | **3** | **4** | **4** | 9 | 6 | 6 | 8 | 6 | 6 | 9 | **61** | 61.6 | 60.2 | 64.6 | 66.2 | Huge fun (`D4=9`), RNG steals (`D2=4`) |
| **CS20** | ***Endless Alphabet* (2013)** | 7 | 6 | 9 | 8 | **4** | 9 | 9 | 9 | 10 | 5 | **76** | 81.8 | 74.8 | 70.2 | 74.4 | Buy-once saturation & shape-match ceiling |
| **CS20** | ***Pok Pok Playroom* (2021–26)** | 9 | 6 | 9 | 9 | 6 | 10 | 10 | 10 | 10 | 8 | **87** | **91.2** | 86.4 | 82.8 | 86.0 | **Individual Tier S (`91.2` Toybox!)** |

*Notice the corpus-wide structural insight revealed by the dimension means in Table 16.3:* Historically successful educational games average **`8.55` on D9 (Safety/Ethics)** and **`8.25` on D4 (Fun)**, whereas their weakest aggregate scores sit on **`D5` (Adaptive Mastery & Retention = `7.00`)**, **`D3` (Scaffolding Fade = `7.25`)**, and **`D2` (Transfer Evidence = `7.30`)**. Even iconic classics mostly solved *engagement* first and *longitudinal mastery engineering* last.

---

## 16.4 Analytical Tier Commentary: Every Strength, Deduction & Trade-Off

### Tier S (`85–100` Base) — Genre-Defining Benchmarks

Two headline monograph entries clear **Tier S** on the Equal-Weight Baseline—and **one disaggregated sub-title (*Pok Pok Playroom*, `87`)** joins them in Table 16.4, topping the Early-Childhood Toybox lane at **`91.2`**.

1. ***Minecraft* & *Minecraft Education* (`88` Base | `89.2` V2 | `89.6` V4):** The single largest constructivist learning platform ever built—crossing **300 million copies sold** and paying Bedrock Marketplace creators **~\$350 million** by 2021 ([PC Gamer / Microsoft, 2023](https://www.pcgamer.com/minecraft-is-the-first-videogame-ever-to-sell-more-than-300-million-copies/); [Wikipedia — Minecraft Modding](https://en.wikipedia.org/wiki/Minecraft_modding)). Earns `10` on both `D4` (voluntary joy) and `D10` (unmatched cultural longevity) alongside `9`s across Redstone/command-block integration (`D1`), limitless replayability (`D5`), readable voxel craft (`D6`), and cross-device ergonomics (`D7`). Deductions sit strictly at `8` on `D2` (mixed classroom effect sizes without teacher scaffolding, [Minecraft Education Whitepaper](https://education.minecraft.net/content/dam/education-edition/learning-experiences/research_folder/Minecraft%20Educational%20Benefits%20Whitepaper.pdf)), `D3` (Survival mode expects external wiki lookup), and `D9` (Bedrock *Minecoin* store nudges introduce mild youth-spending friction compared to pure buy-once indies).
2. ***Logical Journey of the Zoombinis* (`88` Base | `89.0` V1 | `88.4` V2):** The monograph's highest-scoring *purpose-built* educational game. Scores perfect `10`s on **intrinsic integration (`D1`)**, **empirical transfer (`D2`)**—backed by TERC's **\$1.9M NSF-funded** *Implicit Computational Thinking* psychometric study ([TERC Blog](https://blog.terc.edu/computational-thinking-and-game-based-learning); [Mental Floss, 2021](https://www.mentalfloss.com/fun/video-games/zoombinis-game-facts))—and **ethics (`D9`)**. Its **94% Very Positive** Steam HD remake rating across 1,148 reviews ([Steam — Zoombinis](https://store.steampowered.com/app/397430/Zoombinis/)) confirms enduring adult/family fun (`D4=9`). Only modest commercial scale relative to mass-market live services (`D10=7`) and occasional trial-and-error fatigue in later *Bubblewonder Abyss* tiers (`D3=8`, `D5=8`) keep it shy of 90+.
3. *Sub-Title Callout — **Pok Pok Playroom* (`87` Base | `91.2` V1 Toybox!):** Although paired with *Endless Alphabet* (`76`) for a composite `82`, *Pok Pok* stands alone as the **highest-scoring Early-Childhood product in the entire canon**—winning a **2021 Apple Design Award** and **2023 App Store Award** while turning low-stimulation Montessori craft (`D6=10`, `D7=10`, `D8=10`, `D9=10`) into a sustainable family subscription ([Apple Newsroom, 2021](https://www.apple.com/newsroom/2021/06/apple-announces-winners-of-the-2021-apple-design-awards/); [Apple Newsroom, 2023](https://www.apple.com/newsroom/2023/11/apple-unveils-app-store-award-winners-the-best-apps-and-games-of-2023/)). Only limited formal phonics/math curriculum transfer (`D2=6`) and absence of adaptive progression (`D5=6`) hold it below 90 on the equal baseline.

### Tier A (`75–84` Base) — Exceptional Craft With One Structural Ceiling

Ten entries land in **Tier A**—representing the blueprint zone where lean indie studios and sustainable subscription businesses thrive. Note that ***KSP* (`86.2` V2)**, ***TIM* (`85.6` V1 / `85.4` V2)**, and ***Endless/Pok* (`87.6` V1)** cross into **Tier S** inside their native subgenres.

- ***Kerbal Space Program* (`84` Base | `86.2` V2):** Taught **5 million+ players** authentic patched-conic orbital mechanics and delta-v budgeting while earning **88 Metacritic** (and *PC Gamer*'s 96/100 in 2015; [Wikipedia — KSP](https://en.wikipedia.org/wiki/Kerbal_Space_Program); [Steam — KSP](https://store.steampowered.com/app/220200/)). Deductions on `D3=7`, `D6=7`, and `D7=7` reflect dense navball telemetry, console-port UI clutter, and steep docking curves—plus the cautionary *KSP 2* sequel collapse ([Wikipedia — KSP 2](https://en.wikipedia.org/wiki/Kerbal_Space_Program_2)).
- ***The Incredible Machine* (`84` Base | `85.6` V1 | `85.4` V2):** Deterministic Rube Goldberg perfection on <1 MB ([The Digital Antiquarian, 2018](https://www.filfre.net/2018/06/the-incredible-machine/)). Earns `D1=10`, `D3=9`, `D9=10`—using Mort the mouse and boxing-glove humor to cushion failure. Docked solely on `D5=7` (fixed puzzle list without adaptive sequencing) and `D10=7` (fragmented rights before spiritual successor *Contraption Maker*, [Steam — Contraption Maker](https://store.steampowered.com/app/241240/Contraption_Maker/)).
- ***SimCity* (`83` Base | `84.8` V2 | `86.6` V4):** Will Wright's "software toy" taught urban systems dynamics to millions (`D1=10`, `D4=10`, `D9=10`, `D10=9`; [Game Developer](https://www.gamedeveloper.com/business/the-replay-interviews-will-wright); [Wikipedia — SimCity 1989](https://en.wikipedia.org/wiki/SimCity_(1989_video_game))). Loses points on `D3=6` (blank canvas, opaque LIFO `DoPowerScan` outages) and baked-in Euclidean zoning dogma (`D2=8`).
- ***Turing Complete* (`82` Base | `83.2` V2):** Arguably the **purest CS transfer engine ever sold on Steam** (`D1=10`, `D2=10`, `D9=10`), commanding **94–95% Positive** across ~5,921 reviews at \$19.99 ([Steam — Turing Complete](https://store.steampowered.com/app/1444480/Turing_Complete/); [SteamDB](https://steamdb.info/app/1444480/charts/)). Deductions hit `D3=6` (sharp ALU-to-assembly scaffolding cliff), `D7=7` (wire-reflow friction & Steam Deck text caveats), and `D10=7` (five+ years of save-breaking Early Access rewrites).
- ***Endless Alphabet* & *Pok Pok Playroom* (`82` Base composite | `87.6` V1):** Composite hides an **11-point gap**: *Endless Alphabet* (`76` Base) charms ages 2–5 (`D8=9`, `D9=10`) yet stalls on buy-once saturation—no iOS updates after August 2022 following Spin Master's \$29M acquisition—and shape-outline matching that lacks adaptive phonics progression (`D5=4`, [App Store — Endless Alphabet](https://apps.apple.com/ca/app/endless-alphabet/id591626572)).
- ***Human Resource Machine* & *7 Billion Humans* (`81` Base | `83` *HRM* / `79` *7BH*):** Tomorrow Corporation's 9-month micro-budget assembly gem (`D9=10`, `D1=9`; [Wikipedia — HRM](https://en.wikipedia.org/wiki/Human_Resource_Machine); [Steam — HRM](https://store.steampowered.com/app/375820/Human_Resource_Machine/)) proves tiny teams can ship critically acclaimed coding games (**86 iOS / 78 PC Metacritic**). *HRM* (`83`) edges *7BH* (`79`) because *7BH*'s parallel worker collisions and random-walk speed hacks increase visual clutter (`D6=8`) and input tedium (`D7=7`; [Wikipedia — 7BH](https://en.wikipedia.org/wiki/7_Billion_Humans)).
- ***Duolingo* (`81` Base | `84.6` V3 Habit!):** Commercial titan (**FY2025 revenue \$1,037.6M**, **52.7M DAUs**, **133.1M MAUs**, **12.2M paid subscribers**; `Disclosed Actual`, [Duolingo Q4 FY25 SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012513/q4fy25duolingo12-31x25shar.htm)). Sets the industry ceiling on **adaptive SRS (`D5=10`, Half-Life Regression & Birdbrain; [Settles & Meeder, ACL 2016](https://research.duolingo.com/papers/settles.acl16.pdf))** and **commercial compounding (`D10=10`)**. Docked on `D1=6` (extrinsic XP/streak wrapper around micro-drills), `D2=7` (strong A1/A2 reading & listening progress, weaker spontaneous speaking transfer), and `D9=7` (July 2025 Hearts→Energy Battery friction, aggressive *Max* upselling, and AI-first brand backlash).
- ***DragonBox Algebra 5+/12+* & *Numbers* (`80` Base | `81.4` V2):** Textbook concreteness fading (`D1=9`, `D3=9`, `D6=9`, `D7=9`) earning a reported **\$18M Kahoot! acquisition** in May 2019 ([EdSurge, 2019](https://www.edsurge.com/news/2019-05-08-game-on-kahoot-snaps-up-dragonbox-for-18-million-for-its-first-acquisition)). Crucially capped on **`D2=7`**: despite **92.9% in-game mastery** in the 2013 UW Algebra Challenge (`n = 4,192`, [UW News, 2013](https://news.cs.washington.edu/2013/06/12/washington-state-algebra-challenge-early-summary/)), **Long & Aleven's (2014, 2017) RCT** demonstrated students still stumble on paper-and-pencil symbolic algebra without explicit teacher bridging ([PMC10125888 cross-ref](https://pmc.ncbi.nlm.nih.gov/articles/PMC10125888/)). Subscription migration under Kahoot! nudges `D9` down to `7`.
- ***Freddi Fish* & Humongous Junior Adventures (`80` Base | `83.2` V1):** Ron Gilbert & Shelley Day adapted SCUMM into the gold standard of zero-fail preschool mystery play, driving **15M+ series copies** ([Wikipedia — Freddi Fish](https://en.wikipedia.org/wiki/Freddi_Fish_and_the_Case_of_the_Missing_Kelp_Seeds); [Steam — Freddi Fish](https://store.steampowered.com/app/283940/Freddi_Fish_and_the_Case_of_the_Missing_Kelp_Seeds/)). Superb charm (`D4=9`), art (`D6=9`), ergonomics (`D7=9`), and voiceover (`D8=9`), modestly capped on explicit academic transfer (`D2=6`) and light replay adaptation (`D5=6`, limited branching randomization).
- ***Rocksmith 2014* (`78` Base | `80.2` V2):** Astonishing real-instrument DSP mastery (`D1=9`, `D3=9`, `D4=9`, 383 consecutive weeks of DLC, 1,000+ cumulative tracks; [Wikipedia — Rocksmith 2014](https://en.wikipedia.org/wiki/Rocksmith_2014); [Steam — Rocksmith Learn & Play](https://store.steampowered.com/app/221680/Rocksmith_2014_Edition_REMASTERED_LEARN_PLAY/)). Penalized on TV HDMI latency setup (`D7=7`), missing rhythm-strum notation (`D6=7`), and **catastrophic 10-year music-licensing fragility** that triggered the October 2023 delisting before the 2024 *Learn & Play* relaunch (`D9=7`, `D10=6`).

### Tier B (`65–74` Base) — Historically Pivotal, Structurally Dated or Narrow

Six entries anchor **Tier B**—proving that *massive historical sales or cultural fame do not automatically translate to modern rubric excellence*.

- ***Rocky's Boots* & *Robot Odyssey* (`74` Base | `80` *RB* vs. `68` *RO*):** Both remain miraculous `D1=10` logic-gate masterpieces ([Wikipedia — Rocky's Boots](https://en.wikipedia.org/wiki/Rocky%27s_Boots); [Wikipedia — Robot Odyssey](https://en.wikipedia.org/wiki/Robot_Odyssey)). Yet their **12-point split** captures the single sharpest lesson in scaffolding history: *Rocky's Boots* won SPA Gold (`≥100K` copies) with a graceful learning curve (`D3=8`), while *Robot Odyssey* terrified even gifted teenagers inside unguided nested IC rooms (`D3=3`).
- ***The Oregon Trail* (`73` Base | `76.6` V4):** **65M+ franchise copies** ([Wikipedia — Oregon Trail 1971](https://en.wikipedia.org/wiki/The_Oregon_Trail_(1971_video_game)); [Wikipedia — Oregon Trail 1985](https://en.wikipedia.org/wiki/The_Oregon_Trail_(1985_video_game))) validate extraordinary cultural durability (`D10=9`) and clean resource-risk simulation (`D1=8`, `D4=8`). Held back by clustered cholera/fire RNG unfairness (`D3=6`), static question-free replay (`D5=6`), and repetitive pacing in the 2021 Gameloft revival ([Steam — Oregon Trail 2021](https://store.steampowered.com/app/2013360/The_Oregon_Trail/)).
- ***Carmen Sandiego* (1985) (`73` Base | `76.0` V4):** Brilliant 1985 *World Almanac* dual-purpose research loop driving 25–30% of Brøderbund's annual revenue ([The Digital Antiquarian, 2014](https://www.filfre.net/2014/08/apple-carmen-sandiego-and-the-rise-of-edutainment/); [Wikipedia — Carmen Sandiego 1985](https://en.wikipedia.org/wiki/Where_in_the_World_Is_Carmen_Sandiego%3F_(1985_video_game))). Docked on thin 30-city clue depth (`D5=6`), dated geopolitical snapshots, and **search-engine collapse**—instant web search destroys the original research friction (`D2=6`).
- ***Brain Age* (2005) (`72` Base | `74.6` V4 | ⚠️ `D2=4`):** Sold **19.01 million units** ([Wikipedia — Brain Age](https://en.wikipedia.org/wiki/Brain_Age:_Train_Your_Brain_in_Minutes_a_Day!)) by inventing the 5-minute adult daily habit (`D5=8`, `D10=9`) *without* crossing into **Lumosity's \$2M FTC deceptive-advertising penalty** ([FTC, Jan 2016](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program)). Still docked strictly to **`D2=4`** because **Owen et al.'s (2010) *Nature* mega-trial (`n = 11,430`)** and **Simons et al. (2016)** refute broad far-transfer IQ claims ([PMC2884087](https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/); [Simons et al., 2016](https://cogsci.northwestern.edu/events/2016-2017-events/simonsEtAl_2016-BrainTraining.pdf))—plus 2005 stylus OCR misreads (`D7=7`).
- ***Mavis Beacon* vs. *The Typing of the Dead* (`70` Base | `69` *Mavis* vs. `71` *TotD*):** The cleanest textbook A/B split in typing pedagogy. *Mavis Beacon* (`10M+` lifetime copies, [Wikipedia — Mavis Beacon](https://en.wikipedia.org/wiki/Mavis_Beacon_Teaches_Typing)) nails adaptive drill diagnostics (`D2=8`, `D5=8`, `D10=9`) yet fails fun (`D4=5`) and carries likeness-ethics baggage (`\$500` flat fee, `D9=6`). *Typing of the Dead* (**83 Dreamcast Metacritic**, [Metacritic — TotD](https://www.metacritic.com/game/the-typing-of-the-dead/)) achieves peak intrinsic integration (`D1=10`, `D4=9`), yet offers weak finger-placement ergonomics (`D7=6`) and zero SRS (`D5=5`).
- ***Assassin's Creed Discovery Tour* (`69` Base | `73.4` V1 | ⚠️ `D5=4`):** Unrivaled AAA visual/audio curation (`D6=9`, `D8=9`, `D2=8` via McGill University partnership; [Ubisoft — Discovery Tour](https://www.ubisoft.com/en-us/game/assassins-creed/discovery-tour/curriculum-guide/viking-age)). Held back sharply by **passive "museum fatigue"** (`D1=5`, `D4=6`), **near-zero adaptive loop/replayability (`D5=4`)**, M-rated parent-brand contamination, and a standalone gaming-PC hardware floor limiting K–12/family reach (`D10=5`).

### Tier C (`<65` Base) — High-Risk Extrinsic Wrappers & Regulatory Cautionary Tales

Only **two entries** fall below `65`—and both represent commercial juggernauts that prove *distribution and extrinsic addiction can drive enormous scale while failing core pedagogical or ethical standards*.

- ***Prodigy Math*, *Kahoot!* & *Blooket* (`62` Base | `60` / `67` / `61` split | 🛑 `D9=4` HARD HOLD):** Collectively dominate classroom-to-home viral loops (`D10=9`, `D4=8–9`), culminating in **Goldman Sachs's take-private acquisition of *Kahoot!*** ([Goldman Sachs, 2024](https://am.gs.com/en-int/advisors/news/press-release/2024/kahoot-delisted-from-oslo-bors-following-successful-acquisition-led-by-goldman-sachs-asset-management)) and *Prodigy*'s **100M registered users / CAD \$159M PE raise** ([Wikipedia — Prodigy Math Game](https://en.wikipedia.org/wiki/Prodigy_Math_Game)). Yet ***Prodigy Math*'s `D9=2`**—sparked by the **February 2021 FTC complaint** from Fairplay/CCFC and 21 groups alleging manipulative peer-envy upselling to children ([Fairplay, Feb 2021](https://fairplayforkids.org/feb-19-2021-advocates-to-ftc-prodigy-math-game-preys-on-kids-and-families/); [Sen. Markey Press Release](https://www.markey.senate.gov/news/press-releases/with-more-children-online-during-the-pandemic-senator-markey-rep-castor-call-for-investigation-of-prodigy-educations-online-math-game-for-kids))—plus *Blooket*'s speed/RNG distortion (`D1=3`, `D2=4`; [Blooket Wiki — Gold Quest](https://blooket.fandom.com/wiki/Gold_Quest)) drag the cohort into Tier C with a **mandatory safety veto**.
- ***Math Blaster!* & *Number Munchers* (`60` Base | `55` vs. `66` split):** *Math Blaster!* sold **5M series copies** by June 1997 ([Wikipedia — Math Blaster!](https://en.wikipedia.org/wiki/Math_Blaster!)), proving that *extrinsic drill sells to anxious parents on Day 1*—yet it earns **`D1=2`** and **`D4=4`** as the canonical definition of **"chocolate-covered broccoli."** *Number Munchers* (`66` Base; [Wikipedia — Number Munchers](https://en.wikipedia.org/wiki/Number_Munchers)) jumps **+11 points** simply by fusing parallel pattern-scanning directly into *Pac-Man*-style spatial evasion (`D1=7`, `D4=7`).

---

## 16.5 Archetype Mean Scores & Strategic Diagnostic Patterns

Grouping all 20 benchmarked case studies into **seven design archetypes** (Table 16.5) reveals exactly *where historical mastery clusters—and where white-space opportunities exist for 2027 studios*.

| Archetype (Case Studies Included) | `n` | **Avg Base** | **V1 Toy** | **V2 Steam** | **V3 Habit** | **V4 Quiz** | Signature Strength | Primary Structural Risk |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Stealth Puzzle Indie** *(CS06, CS12, CS15, CS19)* | 4 | **82.8** | 83.2 | **83.9** | 81.8 | **84.2** | `D1` Intrinsic (`9.8`) + `D9` Ethics (`9.8`) | `D3` Scaffolding cliffs & `D10` niche caps |
| **Constructivist Sandbox** *(CS02, CS05, CS11)* | 3 | **81.7** | 81.9 | 83.3 | 81.0 | 84.0 | `D1` (`9.7`) + `D4` Voluntary Fun (`9.3`) | `D3` Blank-canvas onboarding friction |
| **Early-Childhood Craft** *(CS07, CS13, CS20)* | 3 | **80.7** | **83.7** | 80.3 | 77.3 | 79.7 | `D6` Age Fit (`9.3`) + `D7` Motor UX (`9.3`) | `D5` Light SRS / `D10` buy-once decay |
| **Classic Edutainment** *(CS01, CS04, CS08, CS16)* | 4 | **75.8** | 77.5 | 75.2 | 74.7 | 76.9 | `D9` Trust (`9.3`) + Cultural IP | `D5` Low replay/adaptive depth (`6.0`) |
| **Skill / Habit Tool** *(CS09, CS10, CS14, CS17)* | 4 | **75.2** | 74.9 | 75.3 | **76.4** | 76.0 | `D5` Adaptive/SRS (`8.3`) + `D10` LTV | `D1` Extrinsic split + `D9` sub/license friction |
| **Social Quiz-RPG** *(CS18)* | 1 | **62.0** | 60.4 | 62.0 | 65.6 | 64.6 | `D10` Viral school-to-home scale (`9.0`) | `D9` FTC/dark-pattern risk (`4.0`) + `D1` (`4.0`) |
| **Extrinsic Drill** *(CS03)* | 1 | **60.0** | 61.4 | 58.2 | 60.8 | 62.0 | `D9` Safe retail box (`8.0`) | `D1` Broccoli split (`5.0`; `2` for *MB* alone) |

*Key Diagnostic Takeaway:* **No historical title achieves ≥9 across BOTH `D1` (total intrinsic integration) AND `D5` (production-grade adaptive SRS/BKT modeling) outside *Minecraft* (`9/9`, via UGC) and *Zoombinis* (`10/8`).** That upper-right quadrant—combining *DragonBox*/*TIM*/*Turing Complete* intrinsic verbs with *Duolingo*-grade FSRS/BKT adaptive spacing and *Pok Pok*-grade ethical calm—remains the single richest uncontested B2C product opportunity in the 2027 market.

---

## 16.6 How Senior PMs Use the Scorecard at Gates 0–2 (With Hard Floor Thresholds)

Never score a pitch once in a slide deck and archive it. Senior PMs deploy this rubric iteratively at **three formal greenlight gates**, pairing composite lane thresholds with **non-negotiable floor vetoes** aligned to the **January 2025 FTC COPPA Final Rule (16 CFR Part 312)** ([FTC Press Release, Jan 2025](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-changes-childrens-privacy-rule-limiting-companies-ability-monetize-kids-data)), **Apple App Store Guideline 1.3 (Kids Category)** ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)), and landmark FTC dark-pattern enforcement against *ABCmouse* (\$10M, 2020) and *Epic Games* (\$520M, 2022–2023) ([FTC — ABCmouse, 2020](https://www.ftc.gov/news-events/news/press-releases/2020/09/childrens-online-learning-program-abcmouse-pay-10-million-settle-ftc-charges-illegal-marketing); [FTC — Epic Games, 2022](https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations)).

```mermaid
flowchart TD
    G0["Gate 0: Concept Brief (Paper & 1-Min Hook)"] --> G0C{"Lane Score >= 72 & No D9 Red Flag?"}
    G0C -- "No" --> K0["KILL / Pivot Verb or Monetization"]
    G0C -- "Yes" --> G1["Gate 1: 90-Day Vertical Slice (Blind Playtest)"]
    G1 --> G1C{"Lane Score >= 78 & D1>=6, D3>=6, D4>=7, D9>=7?"}
    G1C -- "Fail D9 <= 4" --> H1["HARD VETO: Legal / Privacy Remediation"]
    G1C -- "Fail D1/D3/D4" --> I1["ITERATE: Re-scope Core Loop / Scaffolding"]
    G1C -- "Pass" --> G2["Gate 2: Soft Launch / Pre-GA (Cohort Data)"]
    G2 --> G2C{"Lane Score >= 82 & D2>=6 (if ed-claim), D9>=8?"}
    G2C -- "Pass" --> SC["SCALE: Full UA, Storefront & Platform Rollout"]
    G2C -- "Miss" --> I2["CAP SPEND: Fix Lowest 2 Dimensions First"]
```
*Figure 16.3 — Staged Gate 0–2 governance model showing how floor rules supersede weighted totals at every funding milestone.*

### Table 16.6 — Mandatory Hard Floor Thresholds & Non-Negotiable Vetoes

| Trigger Condition | Applies To | Automatic Gate Action | Regulatory / Empirical Rationale |
| :--- | :--- | :--- | :--- |
| **`D9 ≤ 4`** (Privacy, Kids SDKs, Dark Patterns, Billing) | **ALL Gates (0–2)** | **Immediate Ship Freeze / Kill** — cannot be averaged out by `D4=10` or `D10=10`. | 2025 COPPA Final Rule requires separate opt-in for third-party ads/tracking; *Prodigy* FTC complaint (2021), *ABCmouse* (\$10M), *Epic* (\$520M). |
| **`D2 ≤ 4`** (Unvalidated / Refuted Transfer) | **Gate 1–2** | **Marketing Claim Restriction** — zero IQ/grade-lift claims permitted; rebrand as playful practice. | *Lumosity* \$2M FTC settlement (2016); *Owen et al. (2010)* & *Simons et al. (2016)* far-transfer refutations. |
| **`D1 ≤ 4`** (Extrinsic Drill Wrapper) | **Gate 1** *(V1–V3)* | **Mandatory Core-Verb Pivot** (except intentional live party-quiz V4 prototypes). | *Habgood & Ainsworth (2011)*: intrinsic players persist dramatically longer & learn significantly more with identical art. |
| **`D3 ≤ 4`** (Uncushioned Difficulty Cliff) | **Gate 1** | **Onboarding Re-Test** before adding Level 11+ content. | Prevents *Robot Odyssey* abandonment where brilliant systems lose >70% of novices in Hour 1. |
| **`D7 ≤ 4`** (Motor / Platform Friction) | **Gate 1** *(V1 Kids)* | **Touch/Input Overhaul** — audit hitboxes & audio fallback before beta. | Preschool motor imprecision causes false-negative mastery readings and instant child tantrums. |

### Table 16.7 — Worked Pre-Greenlight Diagnostic: Three Illustrative 2027 Candidate Pitches

To show the scorecard catching real portfolio traps *before* full production spend (`Illustrative Model`, Python-verified totals):

| Candidate Pitch & Target Lane | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | **Base** | **Target Lane Score** | **Gate 1 Decision** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Pitch A: Toybox Phonics & Rhythm Lab** *(Ages 3–6, \$5.99/mo family sub, **V1**)* | 8 | 7 | 9 | 8 | 6 | 9 | 10 | 10 | 10 | 7 | **84** | **`88.0` (V1 Toy)** | **PROCEED (Tier S V1):** Zero-ad sanctuary + phonetic audio; add light spaced-review rotation (`D5`) before Year-2 renewal. |
| **Pitch B: Stealth Thermodynamics Factory** *(PC/Deck, \$19.99 premium, **V2**)* | 10 | 9 | 8 | 9 | 7 | 8 | 8 | 7 | 10 | 8 | **84** | **`85.6` (V2 Steam)** | **PROCEED (Tier S V2):** Build free *Steam Next Fest* demo validating `D3` scaffolding cliff across non-engineers before full art spend. |
| **Pitch C: Flashy F2P Math-Gated Pet Battler** *(Ages 6–10, social loot-box skins, **V4**)* | 3 | 5 | 5 | 8 | 7 | 6 | 8 | 6 | **3** | 7 | **58** | **`59.2` (V4 Quiz)** | **HARD KILL (`D9=3`, `D1=3`):** High kid engagement (`D4=8`) masks severe *Prodigy*-grade FTC/Apple Kids Category rejection risk. |

Notice **Pitch A** and **Pitch B** tie at **`84` Base** yet diverge by **+2.4 to +3.2 points** inside their native weight profiles—proving that Senior PMs should *never* pit a toddler toybox against a Steam systems puzzle on a single undifferentiated studio backlog. Meanwhile, **Pitch C** triggers an instant **Gate 1 Kill** regardless of optimistic D1 retention charts, saving the studio years of regulatory exposure and parent-brand destruction.

---

## 16.7 Quick Operational Checklist for Studio Review Boards

Before signing off on any Gate 1 or Gate 2 BARS memo, confirm five hygiene invariants:

1. **Pixel-Grounded Evidence Attached:** Every `D6` (Visual/CLT), `D7` (Input), and `D8` (Audio/Mute) score links to real unedited playtest footage or screenshots—never concept art.
2. **Independent Rater Calibration:** Have at least *two* raters (e.g., Game Designer + Learning Scientist/PM) score `D1–D10` independently first; any dimension diverging by `≥ 3 points` triggers a mandatory tie-break playtest.
3. **Subgenre Lane Declared Up Front:** Lock `V1`, `V2`, `V3`, or `V4` in the Gate 0 doc so teams cannot retroactively shop for a friendlier weighting column after a weak playtest.
4. **No Blended Pair Scores in Decisions:** If benchmarking against a paired franchise (*Mavis vs. TotD*, *Pok Pok vs. Endless Alphabet*, *Prodigy vs. Kahoot!*), cite the **individual sub-title row** from Table 16.4.
5. **Annual Re-Scoring:** Re-run `D9` (Privacy/Billing/Platform rules) and `D10` (Licensing/Tail) every 12 months—because as *Rocksmith 2014*'s 2023 delisting and *Duolingo*'s 2025 Energy overhaul demonstrate, commercial and ethical scores decay even when core mechanics never change.

---

## References & Primary Sources

1. Habgood, M. P. J., & Ainsworth, S. E. (2011). *Motivating Children to Learn Effectively: Exploring the Value of Intrinsic Integration in Educational Games*. *Journal of the Learning Sciences*, 20(2). [SHURA PDF](https://shura.shu.ac.uk/3556/1/Habgood_Ainsworth_final.pdf)
2. Clark, D. B., Tanner-Smith, E. E., & Killingsworth, S. S. (2016). *Digital Games, Design, and Learning: A Systematic Review and Meta-Analysis*. *Review of Educational Research*. [PMC4748544](https://pmc.ncbi.nlm.nih.gov/articles/PMC4748544/)
3. Owen, A. M., et al. (2010). *Putting brain training to the test*. *Nature*, 465, 775–778 (`n = 11,430`). [PMC2884087](https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/)
4. Simons, D. J., et al. (2016). *Do "Brain-Training" Programs Work?* *Psychological Science in the Public Interest*. [Northwestern PDF](https://cogsci.northwestern.edu/events/2016-2017-events/simonsEtAl_2016-BrainTraining.pdf)
5. Shute, V. J., & Ventura, M. (2013). *Stealth Assessment: Measuring and Supporting Learning in Video Games*. MIT Press. [OAPEN PDF](https://library.oapen.org/bitstream/handle/20.500.12657/26058/1004027.pdf?sequence=1)
6. Settles, B., & Meeder, B. (2016). *A Trainable Spaced Repetition Model for Language Learning*. ACL 2016. [Duolingo Research PDF](https://research.duolingo.com/papers/settles.acl16.pdf)
7. Federal Trade Commission (January 2025). *FTC Finalizes Changes to Children's Privacy Rule Limiting Companies' Ability to Monetize Kids' Data*. [FTC Press Release](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-changes-childrens-privacy-rule-limiting-companies-ability-monetize-kids-data)
8. Federal Trade Commission (January 2016). *Lumosity to Pay \$2 Million to Settle FTC Deceptive Advertising Charges*. [FTC Press Release](https://www.ftc.gov/news-events/news/press-releases/2016/01/lumosity-pay-2-million-settle-ftc-deceptive-advertising-charges-its-brain-training-program)
9. Federal Trade Commission (September 2020). *ABCmouse to Pay \$10 Million to Settle FTC Charges of Illegal Marketing and Billing Practices*. [FTC Press Release](https://www.ftc.gov/news-events/news/press-releases/2020/09/childrens-online-learning-program-abcmouse-pay-10-million-settle-ftc-charges-illegal-marketing)
10. Federal Trade Commission (December 2022). *Epic Games to Pay More Than Half a Billion Dollars over FTC Allegations*. [FTC Press Release](https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations)
11. Apple Developer (2026). *App Store Review Guidelines (Guideline 1.3 Kids Category)*. [developer.apple.com](https://developer.apple.com/app-store/review/guidelines/)
12. Fairplay / Campaign for a Commercial-Free Childhood (February 19, 2021). *Advocates to FTC: Prodigy Math Game Preys On Kids and Families*. [fairplayforkids.org](https://fairplayforkids.org/feb-19-2021-advocates-to-ftc-prodigy-math-game-preys-on-kids-and-families/)
13. Office of Sen. Edward Markey (February 26, 2021). *Call for Investigation of Prodigy Education's Online Math Game*. [markey.senate.gov](https://www.markey.senate.gov/news/press-releases/with-more-children-online-during-the-pandemic-senator-markey-rep-castor-call-for-investigation-of-prodigy-educations-online-math-game-for-kids)
14. Wikipedia (2026). *The Oregon Trail* ([1971](https://en.wikipedia.org/wiki/The_Oregon_Trail_(1971_video_game)) & [1985](https://en.wikipedia.org/wiki/The_Oregon_Trail_(1985_video_game))); Steam (2022). [*The Oregon Trail* (2021)](https://store.steampowered.com/app/2013360/The_Oregon_Trail/).
15. Wikipedia (2026). [*Rocky's Boots*](https://en.wikipedia.org/wiki/Rocky%27s_Boots) & [*Robot Odyssey*](https://en.wikipedia.org/wiki/Robot_Odyssey).
16. Wikipedia (2026). [*Math Blaster!*](https://en.wikipedia.org/wiki/Math_Blaster!) & [*Number Munchers*](https://en.wikipedia.org/wiki/Number_Munchers).
17. The Digital Antiquarian (August 2014). *Apple, Carmen Sandiego, and the Rise of Edutainment*. [filfre.net](https://www.filfre.net/2014/08/apple-carmen-sandiego-and-the-rise-of-edutainment/); Wikipedia (2026). [*Where in the World Is Carmen Sandiego? (1985)*](https://en.wikipedia.org/wiki/Where_in_the_World_Is_Carmen_Sandiego%3F_(1985_video_game)).
18. Game Developer (2011). *The Replay Interviews: Will Wright*. [gamedeveloper.com](https://www.gamedeveloper.com/business/the-replay-interviews-will-wright); Wikipedia (2026). [*SimCity (1989)*](https://en.wikipedia.org/wiki/SimCity_(1989_video_game)).
19. The Digital Antiquarian (June 2018). *The Incredible Machine*. [filfre.net](https://www.filfre.net/2018/06/the-incredible-machine/); Steam (2026). [*Contraption Maker*](https://store.steampowered.com/app/241240/Contraption_Maker/).
20. Wikipedia (2026). [*Freddi Fish and the Case of the Missing Kelp Seeds*](https://en.wikipedia.org/wiki/Freddi_Fish_and_the_Case_of_the_Missing_Kelp_Seeds); Steam (2026). [App 283940](https://store.steampowered.com/app/283940/Freddi_Fish_and_the_Case_of_the_Missing_Kelp_Seeds/).
21. TERC (2021). *Computational Thinking and Game-Based Learning*. [blog.terc.edu](https://blog.terc.edu/computational-thinking-and-game-based-learning); Mental Floss (November 2021). *11 Fun Facts About Zoombinis*. [mentalfloss.com](https://www.mentalfloss.com/fun/video-games/zoombinis-game-facts); Steam (2026). [*Zoombinis*](https://store.steampowered.com/app/397430/Zoombinis/).
22. Wikipedia (2026). [*Mavis Beacon Teaches Typing*](https://en.wikipedia.org/wiki/Mavis_Beacon_Teaches_Typing); Metacritic (2026). [*The Typing of the Dead*](https://www.metacritic.com/game/the-typing-of-the-dead/).
23. Wikipedia (2026). [*Brain Age: Train Your Brain in Minutes a Day!*](https://en.wikipedia.org/wiki/Brain_Age:_Train_Your_Brain_in_Minutes_a_Day!).
24. PC Gamer (October 2023). *Minecraft 300 Million Copies Sold*. [pcgamer.com](https://www.pcgamer.com/minecraft-is-the-first-videogame-ever-to-sell-more-than-300-million-copies/); Wikipedia (2026). [*Minecraft Modding*](https://en.wikipedia.org/wiki/Minecraft_modding); Microsoft (2021). [*Minecraft Educational Benefits Whitepaper*](https://education.minecraft.net/content/dam/education-edition/learning-experiences/research_folder/Minecraft%20Educational%20Benefits%20Whitepaper.pdf).
25. Wikipedia (2026). [*Kerbal Space Program*](https://en.wikipedia.org/wiki/Kerbal_Space_Program) & [*Kerbal Space Program 2*](https://en.wikipedia.org/wiki/Kerbal_Space_Program_2); Steam (2026). [App 220200](https://store.steampowered.com/app/220200/).
26. EdSurge (May 8, 2019). *Kahoot Snaps Up DragonBox for \$18 Million*. [edsurge.com](https://www.edsurge.com/news/2019-05-08-game-on-kahoot-snaps-up-dragonbox-for-18-million-for-its-first-acquisition); University of Washington (June 2013). *Washington State Algebra Challenge Early Summary*. [news.cs.washington.edu](https://news.cs.washington.edu/2013/06/12/washington-state-algebra-challenge-early-summary/).
27. PMC10125888 (2023). *Cross-reference citing Long & Aleven (2014, 2017) DragonBox transfer evaluations*. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10125888/).
28. Wikipedia (2026). [*Rocksmith 2014*](https://en.wikipedia.org/wiki/Rocksmith_2014); Steam (2026). [*Rocksmith 2014 Remastered: Learn & Play*](https://store.steampowered.com/app/221680/Rocksmith_2014_Edition_REMASTERED_LEARN_PLAY/).
29. Wikipedia (2026). [*Human Resource Machine*](https://en.wikipedia.org/wiki/Human_Resource_Machine) & [*7 Billion Humans*](https://en.wikipedia.org/wiki/7_Billion_Humans); Steam (2026). [App 375820](https://store.steampowered.com/app/375820/Human_Resource_Machine/).
30. Ubisoft (2021). *Assassin's Creed Discovery Tour: Viking Age Curriculum Guide*. [ubisoft.com](https://www.ubisoft.com/en-us/game/assassins-creed/discovery-tour/curriculum-guide/viking-age).
31. Duolingo, Inc. (February 2026). *Q4 / FY 2025 Shareholder Letter (SEC Form 8-K)*. [sec.gov](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012513/q4fy25duolingo12-31x25shar.htm).
32. Wikipedia (2026). [*Prodigy Math Game*](https://en.wikipedia.org/wiki/Prodigy_Math_Game); Goldman Sachs Asset Management (2024). *Kahoot! Delisted Following Acquisition*. [am.gs.com](https://am.gs.com/en-int/advisors/news/press-release/2024/kahoot-delisted-from-oslo-bors-following-successful-acquisition-led-by-goldman-sachs-asset-management); Blooket Wiki (2026). [*Gold Quest*](https://blooket.fandom.com/wiki/Gold_Quest).
33. Steam (2026). [*Turing Complete* (App 1444480)](https://store.steampowered.com/app/1444480/Turing_Complete/); SteamDB (2026). [*Turing Complete* Charts](https://steamdb.info/app/1444480/charts/).
34. Apple Newsroom (June 2021 & November 2023). [*2021 Apple Design Awards*](https://www.apple.com/newsroom/2021/06/apple-announces-winners-of-the-2021-apple-design-awards/) & [*2023 App Store Awards*](https://www.apple.com/newsroom/2023/11/apple-unveils-app-store-award-winners-the-best-apps-and-games-of-2023/); Apple App Store (2026). [*Endless Alphabet*](https://apps.apple.com/ca/app/endless-alphabet/id591626572).

[← Topic Index](../README.md) | [← Previous](./35_execution_playbooks_vertical_slices_and_gtm_discovery.md) | [Next →](./37_synthesis_rubric_and_master_bibliography.md)
