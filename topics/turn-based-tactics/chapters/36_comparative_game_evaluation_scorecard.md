[← Topic Index](../README.md) | [← Previous](./35_commercial_strategy_early_access_streamers_and_demos.md) | [Next →](./37_synthesis_rubric_and_master_bibliography.md)

# Chapter 16: The Comparative Turn-Based Tactics Evaluation Scorecard — Behaviorally Anchored Criteria, Subgenre Weights & Calibrated Benchmarks

## 1. Purpose, Analytical Disclaimers & Calibration Rules

Review-aggregator scores compress radically incompatible design philosophies into a single number. Comparing *Into the Breach* (a deterministic 8×8 roguelite puzzle box with minimal dialogue) against *Jagged Alliance 2* (a 100-hour ballistics mercenary RPG with dense NPC banter) or *Triangle Strategy* (an HD-2D political console SRPG) on an undifferentiated 100-point scale yields category errors. Even worse, judging 1988 ZX Spectrum software (*Laser Squad*) on modern controller accessibility without explaining historical baselines obscures *why* those designs remained foundational.

This chapter constructs a **10-criterion Behaviorally Anchored Rating Scale (BARS, 1–10 per criterion, 100 points unweighted)** paired with **four subgenre-specific weight vectors** (`W1`–`W4`, each summing to **100%**). It then calibrates **all 20 Part III case studies** transparently against walkthrough-grounded evidence, critical reception, and live 2026 player consensus.

> [!IMPORTANT]
> **Explicit Attribution Tag: `Illustrative Model` Analytical Calibration**
>
> Every numeric score in Sections 4–5 is an **analytical `Illustrative Model` rating** authored by this monograph to stress-test our evaluation rubric—*not* a universal objective verdict, nor a substitute for Metacritic/OpenCritic/Steam review aggregates. Every anchor and deduction cites empirical evidence documented in Part III (`04_`–`23_`). Notice two explicit calibration conventions:
> 1. **Timeless Craft (No "Nostalgia Handicap"):** Older titles (*Laser Squad*, *Fire Emblem SD/MotE*, *UFO: EU*, *JA2*) earn full credit where mechanics remain peerless (e.g., *JA2*'s **10/10** action-economy and emergent depth), while taking honest deductions on raw UI telemetry (`C6`) and modern dual-input ergonomics (`C8`) so teams building games in **2026+** never mistake archival UX friction for virtue.
> 2. **Live-Snapshot Integrity (*MENACE* `v0.8` EA & *FFT* 2025):** *MENACE* is scored strictly as its **December 2026 Early Access (`v0.8`)** build—retaining honest deductions for onboarding, minimap absence, and pending Steam Workshop tools—while *Final Fantasy Tactics* credits the combined legacy reflected in *The Ivalice Chronicles* (2025) quality-of-life restoration where applicable.

---

## 2. Evaluation & Subgenre Calibration Workflow

```mermaid
flowchart TD
    S1["1. Select Target Game / Prototype - Assign Era & Release State (1.0 vs. EA)"] --> S2["2. Score 10 BARS Criteria (1-10 Each) - Anchor strictly to observable play behaviors"]
    S2 --> S3["3. Compute Unweighted Baseline (/100) - Sum C1 through C10; flag any score <= 4"]
    S3 --> S4["4. Assign Primary Subgenre Lens - W1 Puzzle | W2 Sandbox | W3 Campaign | W4 SRPG"]
    S4 --> S5["5. Apply Subgenre Weight Vector (Sum = 100%) - Weighted = Sum(Score_i * Weight_i) / 10"]
    S5 --> S6{"Senior PM Greenlight Gate - Home-Weighted >= 82.0 AND - Top-3 Weighted Criteria >= 6?"}
    S6 -->|Yes| OK["Reference-Grade Competitive Posture - Proceed to Vertical Slice / Launch"]
    S6 -->|No| FIX["Diagnose Weakest Weighted Gap - Scope-fix before content scaling"]
```

---

## 3. The 10-Criterion Behaviorally Anchored Rating Scale (BARS)

Each criterion is anchored by **observable player/design behaviors** across five bands so two independent PMs evaluating the same tactical build arrive within `±1` point on each axis.

| Code & Criterion | 1–2 (Broken / Archival Debt) | 3–4 (Sub-Par / High Friction) | 5–6 (Competent / Genre Standard) | 7–8 (Strong / Reference-Grade) | 9–10 (Genre-Defining Benchmark) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C1: Action-Economy & Turn-Structure Cohesion** | Softlocks, wasted turns, or trivial single-verb dominance | Bloated bookkeeping or tedious alternating pauses | Clean IGOUGO, AP, or 2-action loop w/ workable options | Crisp trade-offs; initiative/stamina/cards cure Overwatch boredom | Every action point/tile forces electric risk-reward tension (*JA2*, *ItB*, *TBW*, *Frozen Synapse*) |
| **C2: Resolution Fairness, Intent Clarity & Variance Hygiene** | Hidden opaque RNG wipes squads arbitrarily | Frequent "95% miss" rage without mitigation tools | Disclosed hit `%` and predictable damage bounds | Fair RNG mitigations (guaranteed damage, armor shred, grazing) | 100% deterministic intent OR cleanly tamed variance (*ItB*, *TBW*, *Invisible, Inc.*) |
| **C3: Spatial Grammar, Cover/LoS Readability & Verticality** | Confusing tiles, broken LoS rays, dead corridors | Flat featureless maps or deceptive cover silhouettes | Clear cover icons + flanking rewards on readable grids | Meaningful height, hazards, knockback, or destructible cover | Masterclass geometry transforming every square into a weapon (*ItB*, *Silent Storm*, *FFT*, *JA2*) |
| **C4: Enemy AI Competence & Encounter Diversity** | Brain-dead rushers or broken stuck pathfinding | Repetitive stat-sponge packs across identical objectives | Functional flanking/retreat AI w/ varied troop archetypes | Cohesive enemy squads exploiting terrain, suppression & objectives | Adaptive, readable, unforgettable AI & faction synergies (*Battle Brothers*, *JA2*, *ItB* telegraphing) |
| **C5: Tactical-to-Strategic Coupling & Anti-Snowballing** | Uncoupled skirmish list w/ broken economy spiral | Punishment-only losses creating dead-end campaigns | Functional upgrade/gear progression linking battles | Meaningful resource scarcity, wounds/fatigue, catch-up valves | Iconic Geoscape/mercenary ledger where every battle shapes the war (*UFO*, *JA2*, *XCOM 2*, *BB*) |
| **C6: UI/HUD Telemetry, Previews & Forgiveness/Rewind UX** | Blind execution; no undo; hidden math | Cluttered nested menus, misclick-kills, slow logs | Accurate hover previews + standard save/load | Previews show LoS/cover/chain effects; turn-reset or quick UX | Instant zero-friction preview math + step-by-step Rewind (*ItB*, *TBW*, *Invisible, Inc.*) |
| **C7: Visual Polarity, Animation Pacing & Audio Feedback** | Muddy silhouettes; sluggish unskippable animations | Visually noisy boards; flat impact foley | Clean palette differentiation + acceptable turn pacing | Crisp figure-ground pop, snappy hits, memorable OST/audio cues | Instant split-second readability + electric tactile feel (*Advance Wars*, *FFT*, *XCOM 2*, *ItB*, *TBW*) |
| **C8: Dual-Input, Steam Deck & Accessibility Ergonomics** | Hard-locked cryptic keyboard/mouse shortcuts | Painful gamepad cursor drift; tiny unreadably clipped text | Functional M+KB plus serviceable controller or Deck layout | Verified Deck readability, remap support, colorblind/speed toggles | Seamless mouse, gamepad, Deck, & touch parity (*ItB*, *Advance Wars*, *Triangle Strategy*, *TBW*) |
| **C9: Emergent Narrative / Writing & Squad Attachment** | Zero identity; interchangeable faceless pawns | Generic lore dumps or wooden, unskippable filler | Solid unit classes, naming, or serviceable plot | Memorable banter, scars, custom pools, or strong political drama | Legendary emergent war stories or razor-sharp writing (*JA2*, *FFT*, *Wildermyth*, *TBW*) |
| **C10: Replayability, Modding Tail & Value-per-Dollar** | One-and-done 3-hour loop; zero replay modes | Linear single run w/ poor difficulty variety | Multiple difficulty tiers / NG+ justifying MSRP | Deep roguelite/sandbox variance OR Workshop/editor longevity | Multi-decade community/modding ecosystems & 500h+ tails (*XCOM 2*, *JA2*, *Battle Brothers*, *ItB*) |

---

## 4. Four Subgenre Weight Vectors (Sum = Exactly 100%)

Different player fantasies prize different virtues. Subtracting points from *Into the Breach* for lacking a 60-hour Geoscape or penalizing *Battle Brothers* for lacking full step-by-step Rewind destroys diagnostic utility. Below are **four mutually distinct, mathematically normalized weight vectors**:

| Criterion | **W1: Deterministic Puzzle-Tactics** | **W2: Classic AP / Mercenary Sandbox** | **W3: Streamlined Cover / Campaign Tactics** | **W4: Japanese Console SRPG** |
| :--- | :-: | :-: | :-: | :-: |
| **C1: Action Economy & Turns** | **13%** | **12%** | 11% | 11% |
| **C2: Fairness / Intent / Variance** | **16%** | 7% | 8% | 7% |
| **C3: Spatial / Cover / Verticality** | **13%** | 11% | 11% | 10% |
| **C4: Enemy AI & Encounter Variety** | 10% | 11% | 9% | 8% |
| **C5: Strategic Coupling / Anti-Snowball** | 5% | **16%** | **14%** | **14%** |
| **C6: UI Telemetry & Rewind UX** | **15%** | 7% | 10% | 8% |
| **C7: Visuals, Pacing & Audio** | 10% | 6% | 9% | 11% |
| **C8: Dual-Input / Deck / A11y** | 7% | 4% | 7% | 8% |
| **C9: Writing / Emergent Attachment** | 3% | 11% | 10% | **15%** |
| **C10: Replayability / Modding / Value** | 8% | **15%** | 11% | 8% |
| **Total Weight Check** | **100%** | **100%** | **100%** | **100%** |

*Rationale Highlights:*
- **W1 (Puzzle-Tactics)** places **44%** combined weight on **Fairness/Intent (`C2`), Rewind/Telemetry (`C6`), and Action Economy (`C1`)**—and only 8% on Strategic Layer (`C5`) + Narrative (`C9`).
- **W2 (AP / Mercenary Sandbox)** places **42%** on **Strategic Coupling (`C5`), Replayability/Modding (`C10`), and Action Economy (`C1`)**, while forgiving older UI/input ergonomics (`C8=4%`).
- **W3 (Cover / Campaign Tactics)** balances every pillar evenly around **Strategic Coupling (`C5=14%`), Replayability (`C10=11%`), Spatial Cover (`C3=11%`), and Action Economy (`C1=11%`)**.
- **W4 (Japanese Console SRPG)** elevates **Writing/Character Attachment (`C9=15%`), Strategic/Job Progression (`C5=14%`), Visual/Audio Craft (`C7=11%`), and Gamepad/Portable Ergonomics (`C8=8%`)**.

---

## 5. Complete 20-Game Calibrated Benchmark Matrix (`Illustrative Model`)

Weighted score formula: $\text{Score}_W = \frac{1}{10}\sum_{i=1}^{10} (C_i \cdot W_i)$, yielding a `0.0–100.0` index. Every cell below has been programmatically verified against the raw criterion scores and Section 4 weights.

| # | Case Study Title *(Part III Ref)* | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | **Unw. (/100)** | Primary Lens | **Home Weighted** |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :-: |
| 1 | [*Laser Squad* (1988)](https://en.wikipedia.org/wiki/Laser_Squad) | 8 | 6 | 6 | 6 | 4 | 3 | 6 | 3 | 5 | 6 | **53** | W2 Sandbox | **54.8** |
| 2 | [*Fire Emblem: SD & MotE* (1990/1994)](https://en.wikipedia.org/wiki/Fire_Emblem:_Mystery_of_the_Emblem) | 7 | 6 | 6 | 5 | 6 | 4 | 7 | 6 | 8 | 6 | **61** | W4 SRPG | **62.8** |
| 3 | [*UFO: Enemy Unknown* (1994)](https://en.wikipedia.org/wiki/UFO:_Enemy_Unknown) | 9 | 6 | 8 | 8 | 10 | 5 | 8 | 3 | 9 | 9 | **75** | W2 Sandbox | **81.5** |
| 4 | [*Final Fantasy Tactics* (1997 / *IC* 2025)](https://en.wikipedia.org/wiki/Final_Fantasy_Tactics) | 9 | 7 | 9 | 7 | 9 | 8 | 9 | 8 | 10 | 9 | **85** | W4 SRPG | **86.9** |
| 5 | [*Jagged Alliance 2* (1999 / `1.13`)](https://en.wikipedia.org/wiki/Jagged_Alliance_2) | 10 | 7 | 9 | 9 | 10 | 6 | 7 | 3 | 10 | 10 | **81** | W2 Sandbox | **88.3** |
| 6 | [*Advance Wars* (2001)](https://en.wikipedia.org/wiki/Advance_Wars) | 9 | 9 | 8 | 7 | 6 | 8 | 9 | 9 | 6 | 8 | **79** | W1 Puzzle | **82.0** |
| 7 | [*Silent Storm* (2003)](https://en.wikipedia.org/wiki/Silent_Storm) | 9 | 6 | 10 | 7 | 6 | 5 | 7 | 3 | 6 | 7 | **66** | W2 Sandbox | **69.3** |
| 8 | [*Valkyria Chronicles* (2008)](https://en.wikipedia.org/wiki/Valkyria_Chronicles_(video_game)) | 8 | 7 | 8 | 5 | 7 | 7 | 9 | 8 | 9 | 7 | **75** | W4 SRPG | **76.5** |
| 9 | [*Frozen Synapse* (2011)](https://en.wikipedia.org/wiki/Frozen_Synapse) | 10 | 8 | 8 | 8 | 5 | 8 | 8 | 5 | 3 | 8 | **71** | W1 Puzzle | **77.5** |
| 10 | [*XCOM: EU / EW* (2012/2013)](https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown) | 9 | 6 | 8 | 7 | 9 | 8 | 9 | 8 | 8 | 8 | **80** | W3 Campaign | **80.9** |
| 11 | [*Invisible, Inc.* (2015)](https://en.wikipedia.org/wiki/Invisible,_Inc.) | 9 | 10 | 8 | 8 | 8 | 9 | 9 | 7 | 6 | 8 | **82** | W1 Puzzle | **85.7** |
| 12 | [*XCOM 2: War of the Chosen* (2016/2017)](https://en.wikipedia.org/wiki/XCOM_2:_War_of_the_Chosen) | 9 | 7 | 9 | 8 | 10 | 8 | 9 | 7 | 9 | 10 | **86** | W3 Campaign | **87.6** |
| 13 | [*Battle Brothers* (2017)](https://en.wikipedia.org/wiki/Battle_Brothers) | 9 | 8 | 8 | 9 | 10 | 7 | 8 | 6 | 9 | 10 | **84** | W2 Sandbox | **88.1** |
| 14 | [*Into the Breach* (2018 / *AE* 2022)](https://en.wikipedia.org/wiki/Into_the_Breach) | 10 | 10 | 10 | 8 | 6 | 10 | 9 | 10 | 5 | 9 | **87** | W1 Puzzle | **92.7** |
| 15 | [*Wildermyth* (2021)](https://en.wikipedia.org/wiki/Wildermyth) | 8 | 8 | 7 | 7 | 8 | 8 | 9 | 8 | 10 | 9 | **82** | W3 Campaign | **82.0** |
| 16 | [*Triangle Strategy* (2022)](https://en.wikipedia.org/wiki/Triangle_Strategy) | 9 | 8 | 9 | 8 | 8 | 8 | 9 | 9 | 9 | 8 | **85** | W4 SRPG | **85.5** |
| 17 | [*Marvel's Midnight Suns* (2022)](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns) | 9 | 9 | 7 | 8 | 6 | 8 | 8 | 7 | 7 | 7 | **76** | W3 Campaign | **75.2** |
| 18 | [*Jagged Alliance 3* (2023)](https://en.wikipedia.org/wiki/Jagged_Alliance_3) | 9 | 7 | 9 | 8 | 9 | 7 | 8 | 6 | 9 | 8 | **80** | W2 Sandbox | **82.8** |
| 19 | [*Tactical Breach Wizards* (2024)](https://en.wikipedia.org/wiki/Tactical_Breach_Wizards) | 10 | 10 | 9 | 8 | 4 | 10 | 9 | 9 | 10 | 8 | **87** | W1 Puzzle | **90.4** |
| 20 | [*MENACE* (`v0.8` EA, 2026)](https://store.steampowered.com/app/2432860/MENACE/) | 9 | 8 | 8 | 8 | 8 | 6 | 8 | 5 | 7 | 8 | **75** | W2 Sandbox | **77.5** |

### Visual Comparison: Home-Subgenre Calibrated Scores (Key Landmarks)

```mermaid
xychart-beta
    title "Home-Subgenre Weighted BARS Scores (0-100, Illustrative Model)"
    x-axis ["Laser Sq", "FE 90/94", "S.Storm", "M.Suns", "Valkyria", "F.Synapse", "MENACE*", "XCOM EU", "UFO 94", "AdvWars", "Wilderm.", "JA3", "Tri.Str", "Inv.Inc", "FFT 97/25", "XCOM2", "B.Bros", "JA2", "TBW", "ItB"]
    y-axis "Weighted Score" 50 --> 96
    bar [54.8, 62.8, 69.3, 75.2, 76.5, 77.5, 77.5, 80.9, 81.5, 82.0, 82.0, 82.8, 85.5, 85.7, 86.9, 87.6, 88.1, 88.3, 90.4, 92.7]
```

*(Legend: `MENACE*` reflects live December 2026 Early Access `v0.8` prior to 1.0 onboarding, minimap, and Steam Workshop releases; `FFT 97/25` reflects legacy + *The Ivalice Chronicles* QoL updates.)*

---

## 6. Cross-Weight Sensitivity Table (Why the Lens Matters)

Evaluating **all 20 games across all 4 weight vectors simultaneously** exposes how dramatic—and healthy—subgenre trade-offs are:

| Game | Unweighted | **W1: Puzzle** | **W2: Sandbox** | **W3: Campaign** | **W4: SRPG** | Highest-Scoring Lens |
| :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| *Laser Squad* (1988) | 53 | 54.7 | **54.8** | 53.3 | 53.1 | W2 Sandbox |
| *Fire Emblem: SD & MotE* | 61 | 58.9 | 61.5 | 61.1 | **62.8** | W4 SRPG |
| *UFO: Enemy Unknown* (1994) | 75 | 72.2 | **81.5** | 77.9 | 78.4 | W2 Sandbox *(+9.3 pts vs W1!)* |
| *Final Fantasy Tactics* | 85 | 82.9 | 86.4 | 85.9 | **86.9** | W4 SRPG |
| *Jagged Alliance 2* (`1.13`) | 81 | 79.0 | **88.3** | 84.0 | 84.0 | W2 Sandbox *(+9.3 pts vs W1!)* |
| *Advance Wars* (2001) | 79 | **82.0** | 76.4 | 77.8 | 77.1 | W1 Puzzle |
| *Silent Storm* (2003) | 66 | 68.3 | **69.3** | 67.5 | 66.8 | W2 Sandbox |
| *Valkyria Chronicles* (2008) | 75 | 73.9 | 73.9 | 74.9 | **76.5** | W4 SRPG |
| *Frozen Synapse* (2011) | 71 | **77.5** | 70.9 | 70.9 | 68.1 | W1 Puzzle *(+9.4 pts vs W4!)* |
| *XCOM: EU/EW* | 80 | 78.6 | 80.9 | 80.9 | **81.4** | W4 / W3 / W2 tie band |
| *Invisible, Inc.* (2015) | 82 | **85.7** | 81.3 | 81.9 | 80.6 | W1 Puzzle |
| *XCOM 2: WotC* | 86 | 84.2 | **89.1** | 87.6 | 87.6 | W2 Sandbox / W3 Campaign |
| *Battle Brothers* (2017) | 84 | 82.3 | **88.1** | 85.6 | 85.4 | W2 Sandbox |
| *Into the Breach* (`AE`) | 87 | **92.7** | 83.8 | 85.6 | 83.4 | W1 Puzzle *(+9.3 pts vs W4!)* |
| *Wildermyth* (2021) | 82 | 80.1 | 82.1 | 82.0 | **83.1** | W4 SRPG *(legacy warmth!)* |
| *Triangle Strategy* (2022) | 85 | 84.6 | 84.4 | 84.8 | **85.5** | W4 SRPG |
| *Midnight Suns* (2022) | 76 | **78.8** | 74.6 | 75.2 | 74.9 | W1 Puzzle *(tactical card math!)* |
| *Jagged Alliance 3* (2023) | 80 | 78.9 | **82.8** | 81.4 | 81.9 | W2 Sandbox |
| *Tactical Breach Wizards* | 87 | **90.4** | 83.1 | 84.9 | 85.5 | W1 Puzzle *(+7.3 pts vs W2!)* |
| *MENACE* (`v0.8` EA) | 75 | 75.9 | **77.5** | 76.0 | 75.6 | W2 Sandbox |

**Two Striking Analytical Insights:**
1. **Why *XCOM 2: WotC* Dominates Cross-Lens Totals (89.1 W2, 87.6 W3, 87.6 W4):** Few games fuse AAA presentation, gripping Geoscape crisis pressure (`C5=10`), rich environmental destruction (`C3=9`), emergent squad bonds (`C9=9`), and the genre's largest Workshop overhaul ecosystem (`C10=10`, led by *Long War of the Chosen*'s 217K+ subscribers — [Steam Workshop, 2026](https://steamcommunity.com/sharedfiles/filedetails/?id=2683996590)). Yet it *loses* head-to-head inside **W1 Puzzle-Tactics** to *Into the Breach* (92.7), *Tactical Breach Wizards* (90.4), and *Invisible, Inc.* (85.7) because RNG hit-chance friction (`C2=7`) and lack of undo (`C6=8`) matter far more to puzzle purists.
2. **Notice the `+9.3–9.4` Point Lens Swings:** *Into the Breach*, *UFO: EU*, *JA2*, and *Frozen Synapse* each swing **more than 9 full points** depending on which lens grades them—proving mathematically why **indie studios must pick ONE target lens before balancing**, rather than chasing an average across incompatible audiences.

---

## 7. Case-by-Case Diagnostic Rationales (All 20 Part III Case Studies)

### 7.1 Era 1: Foundations (1988–1999)

1. ***Laser Squad* (1988 — Unw. `53` / W2 `54.8`):** Invented the Action-Point + Opportunity-Fire blueprint (`C1=8`) that birthed *X-COM*, yet carries severe 8-bit/16-bit constraints: zero campaign coupling (`C5=4`), obtuse firing-line UX (`C6=3`), and archival keyboard/joystick friction (`C8=3`).
2. ***Fire Emblem: Shadow Dragon and the Blade of Light* & *Mystery of the Emblem* (1990/1994 — Unw. `61` / W4 `62.8`; [Wikipedia](https://en.wikipedia.org/wiki/Fire_Emblem:_Shadow_Dragon_and_the_Blade_of_Light)):** Established iconic named-character permadeath attachment (`C9=8`) and clean Famicom/SFC presentation (`C7=7`), but suffered un-telegraphed enemy reinforcements (`C4=5`), no battle-forecast previews in the 1990 original (`C6=4`), and early hit/growth variance (`C2=6`).
3. ***UFO: Enemy Unknown* (1994 — Unw. `75` / W2 `81.5`):** Unmatched 1994 Geoscape-to-tactical synthesis (`C5=10`), terrifying atmospheric dread (`C7=8`), and emergent squad survival legends (`C9=9`) — held back strictly by cryptic DOS Time-Unit UI (`C6=5`), punishing surprise plasma crits (`C2=6`), and mouse-only tiny controls (`C8=3`).
4. ***Final Fantasy Tactics* (1997 / *The Ivalice Chronicles* 2025 — Unw. `85` / W4 `86.9`):** **Native W4 SRPG Leader.** The Job/JP matrix + CT queue (`C1=9`, `C5=9`), tiered isometric elevation (`C3=9`), timeless political tragedy (`C9=10`), Sakimoto/Iwata craft (`C7=9`), and 2025 *Ivalice Chronicles* QoL/UI restoration ([Steam Store, 2026](https://store.steampowered.com/app/1004640/FINAL_FANTASY_TACTICS_The_Ivalice_Chronicles/)) keep it untouchable—deducting mainly for opaque Zodiac/Brave/Faith math (`C2=7`) and occasional mid-game AI/balance exploits (`C4=7`, e.g., Thunder God Cid!).
5. ***Jagged Alliance 2* (1999 / `1.13` — Unw. `81` / W2 `88.3`):** **Native W2 Sandbox Leader.** Still the richest AP + posture + aiming simulation ever engineered (`C1=10`), sector-wide militia/mine strategic loop (`C5=10`), razor-sharp voiced merc personalities (`C9=10`), and an immortal 27-year modding ecosystem (`C10=10`). Honest deductions: aging 16-bit UX & cryptic UI tabs (`C6=6`) and zero native gamepad/Deck ergonomics (`C8=3`).

### 7.2 Era 2: Portable Chessboards, Physics & WEGO (2001–2011)

6. ***Advance Wars* (2001 — Unw. `79` / W1 `82.0`):** Pure portable clarity (`C2=9`, `C7=9`, `C8=9`)—every damage % previewed cleanly before firing! Deductions reflect shallow single-map campaign persistence (`C5=6`), predictable bait-able AI (`C4=7`), and cartoonish flat commander depth (`C9=6`).
7. ***Silent Storm* (2003 — Unw. `66` / W2 `69.3`):** **Unrivaled `C3=10` structural voxel destruction** (shoot floors out beneath enemies!). Held back by mid-game Panzerklein sci-fi balance collapse (`C2=6`, `C5=6`), sluggish UI camera/inventory (`C6=5`), and minimal modern ergonomics (`C8=3`).
8. ***Valkyria Chronicles* (2008 — Unw. `75` / W4 `76.5`):** Stunning CANVAS watercolor aesthetics (`C7=9`), heartfelt Squad 7 cast (`C9=9`), and brave BLiTZ real-time hybrid (`C1=8`)—offset sharply by Scout-rush `A`-rank scoring exploits (`C4=5`, `C5=7`) and awkward ambush camera targeting (`C2=7`).
9. ***Frozen Synapse* (2011 — Unw. `71` / W1 `77.5`):** Peak simultaneous **WEGO** planning tension (`C1=10`) with live outcome-simulation testing (`C6=8`), minimal presentation costs, and sharp vector clarity (`C7=8`). Deductions: almost zero narrative/character soul (`C9=3`), thin campaign wrapper (`C5=5`), and tiny-target mouse precision (`C8=5`).

### 7.3 Era 3: Modern Revival & Micro-Grid Renaissance (2012–2018)

10. ***XCOM: Enemy Unknown / Enemy Within* (2012/2013 — Unw. `80` / W3 `80.9`):** Saved Western AA turn-based tactics via the two-action Move+Shoot grammar (`C1=9`), slick cinematic framing (`C7=9`), and console gamepad parity (`C8=8`). Deductions: "Overwatch creep" + pod-activation RNG spikes (`C2=6`, `C4=7`), and tighter modding ceiling than *XCOM 2* (`C10=8`).
11. ***Invisible, Inc.* (2015 — Unw. `82` / W1 `85.7`):** Clockwork turn-based espionage where **every guard's patrol, vision cone, and next move is telegraphed cleanly** (`C2=10`, `C6=9`), escalating Alarm clock controls stalling (`C5=8`), and crisp noir art (`C7=9`). Slight deductions for terse character writing (`C9=6`) and tighter campaign map pool (`C3=8`).
12. ***XCOM 2: War of the Chosen* (2016/2017 — Unw. `86` / W3 `87.6`; [Base *XCOM 2*](https://en.wikipedia.org/wiki/XCOM_2)):** **Native W3 Campaign Leader.** Turned *EU*'s defensive pacing into aggressive timed guerilla strikes, added Parcel/Plot procedural maps (`C3=9`), Chosen nemeses + Fatigue + Bonds (`C5=10`, `C9=9`), and **the deepest Workshop modding tail in modern tactics (`C10=10`)**. Minor deductions: alpha-strike / pod-pop variance (`C2=7`) and heavy UE3.5 hardware/Deck quirks (`C8=7`).
13. ***Battle Brothers* (2017 — Unw. `84` / W2 `88.1`):** **Co-Leader W2 Sandbox (88.1 vs *JA2* 88.3).** Razor-sharp fatigue/AP/armor-vs-HP combat (`C1=9`, `C2=8`), unmatched mercenary payroll economy & late-game crises (`C5=10`), genuinely lethal distinct enemy factions (`C4=9`), and a 13-year DLC + Nexus modding tail (`C10=10`, PC Metacritic 80 vs **89% positive** across 15,854 English Steam reviews; [Metacritic, 2017](https://www.metacritic.com/game/battle-brothers/)). Honest deductions: niche bust-token learning curve (`C6=7`) and Switch/PS4 controller friction (`C8=6`).
14. ***Into the Breach* (2018 / *AE* 2022 — Unw. `87` / W1 `92.7`):** **#1 Overall W1 Puzzle-Tactics Benchmark.** Flawless 100% deterministic intent (`C2=10`), kinetic `8×8` knockback algebra (`C1=10`, `C3=10`), effortless preview/reset UX (`C6=10`), and ubiquitous M+KB/Deck/Switch/touch mastery (`C8=10`). Honest non-puzzle deductions: light island-campaign meta (`C5=6`) and intentionally skeletal pilot personality (`C9=5`).

### 7.4 Era 4: Mythmaking, Breach Puzzles & Live AA Frontiers (2021–2026)

15. ***Wildermyth* (2021 — Unw. `82` / W3 `82.0`):** Unmatched **procedural myth-engine & multi-generational legacy storytelling** (`C9=10`) paired with charming papercraft polarity (`C7=9`) and Workshop plot editors (`C10=9`). Tactical grid maps and encounter AI are approachable rather than razor-sharp (`C3=7`, `C4=7`).
16. ***Triangle Strategy* (2022 — Unw. `85` / W4 `85.5`):** Modern HD-2D pinnacle (`C7=9`, `C8=9`), razor-balanced fixed-class roster (`C1=9`, `C3=9`, `C4=8`), and gripping Scales-of-Conviction political choices (`C9=9`). Loses narrow points to *FFT* on job-customization breadth (`C5=8`, `C10=8`) and front-loaded cutscene pacing.
17. ***Marvel's Midnight Suns* (2022 — Unw. `76` / W3 `75.2`):** Brilliant deterministic card-knockback combat (`C1=9`, `C2=9`, `C4=8`) dragged sharply down by **its polarizing Abbey social-sim hub (`C5=6`)**, **gridless arena flatness (`C3=7`)**, and inconsistent comedic Marvel writing (`C9=7`). Proof that tactical brilliance can be buried under bloated meta-systems!
18. ***Jagged Alliance 3* (2023 — Unw. `80` / W2 `82.8`):** Triumphant modern revival restoring Gran Chien sector liberation (`C5=9`), destructible voxel cover (`C3=9`), classic *JA2* humor (`C9=9`), and Lua modding—slightly trailed by *JA2*'s deeper ballistic simulation granularity (`C2=7`, `C10=8`) and `Playable`-tier Deck UI density (`C8=6`).
19. ***Tactical Breach Wizards* (2024 — Unw. `87` / W1 `90.4`):** **Modern Indie Masterpiece (#2 W1 behind *ItB*).** Infinite step-rewind UX (`C6=10`), deterministic defenestration chains (`C1=10`, `C2=10`), genuinely hilarious character writing (`C9=10`), and crisp Deck/controller polish (`C8=9`). Honest deductions: deliberately **zero strategic overworld layer (`C5=4`)** and narrower replay ceiling than 1,000-hour sandboxes despite Workshop rooms (`C10=8`).
20. ***MENACE* (`v0.8` EA, Dec 2026 — Unw. `75` / W2 `77.5`):** Already an exhilarating combined-arms squad-and-vehicle combat machine (`C1=9`, `C2=8`, `C3=8`, `C4=8`) with surging *Major Story Update* momentum (91–92% Steam positive). Scored honestly **in Early Access `v0.8`**: penalized on **onboarding/minimap/UI telemetry (`C6=6`)**—echoing *Turn Based Lovers*' verdict *"A Brilliant War Machine with No Owner's Manual"* ([Turn Based Lovers, 2026](https://turnbasedlovers.com/review/menace-early-access-review/))—untested Steam Deck/controller maturity (`C8=5`), and pending Steam Workshop tools (`C10=8`). A clean 1.0 UI/modding polish wave could plausibly lift *MENACE* into the **84–88 W2 tier**.

---

## 8. Senior PM Application Guide: Scoring Your Own Prototype

Use this scorecard **twice** during production—at **Day-90 Vertical Slice** and **T-90 Pre-Launch**:
1. **Pick One Primary Lens (`W1`–`W4`).** Never score a Profile A puzzle box under W2 Sandbox expectations.
2. **Require `≥ 82.0` Projected Home-Weighted Score** to greenlight AA/full-price positioning (`$24.99+`). If your slice projects `70–81`, tighten price expectations or fix core design flaws *before* scaling content.
3. **Zero Tolerance Below `6` on Top-3 Weighted Criteria:** A single `4` or `5` inside your lens's top three pillars (e.g., `C6=4` opaque UI previews in a W1 Puzzle game, or `C5=4` flat economy in a W2 Sandbox) triggers **Mixed (`<70%`) Steam reviews** regardless of art budget.
4. **Carry Forward to Part V:** Proceed to **[Part V: Executive Synthesis, 25-Point Senior PM Greenlight Rubric & Master Bibliography](./37_synthesis_rubric_and_master_bibliography.md)** to unify Chapters 1–16 into a single pre-production decision checklist.

---

## References

1. [Wikipedia (2026) — Laser Squad](https://en.wikipedia.org/wiki/Laser_Squad)
2. [Wikipedia (2026) — Fire Emblem: Shadow Dragon and the Blade of Light](https://en.wikipedia.org/wiki/Fire_Emblem:_Shadow_Dragon_and_the_Blade_of_Light)
3. [Wikipedia (2026) — Fire Emblem: Mystery of the Emblem](https://en.wikipedia.org/wiki/Fire_Emblem:_Mystery_of_the_Emblem)
4. [Wikipedia (2026) — UFO: Enemy Unknown](https://en.wikipedia.org/wiki/UFO:_Enemy_Unknown)
5. [Wikipedia (2026) — Final Fantasy Tactics](https://en.wikipedia.org/wiki/Final_Fantasy_Tactics)
6. [Steam Store (2026) — FINAL FANTASY TACTICS: The Ivalice Chronicles](https://store.steampowered.com/app/1004640/FINAL_FANTASY_TACTICS_The_Ivalice_Chronicles/)
7. [Wikipedia (2026) — Jagged Alliance 2](https://en.wikipedia.org/wiki/Jagged_Alliance_2)
8. [Wikipedia (2026) — Advance Wars](https://en.wikipedia.org/wiki/Advance_Wars)
9. [Wikipedia (2026) — Silent Storm](https://en.wikipedia.org/wiki/Silent_Storm)
10. [Wikipedia (2026) — Valkyria Chronicles (video game)](https://en.wikipedia.org/wiki/Valkyria_Chronicles_(video_game))
11. [Wikipedia (2026) — Frozen Synapse](https://en.wikipedia.org/wiki/Frozen_Synapse)
12. [Wikipedia (2026) — XCOM: Enemy Unknown](https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown)
13. [Wikipedia (2026) — Invisible, Inc.](https://en.wikipedia.org/wiki/Invisible,_Inc.)
14. [Wikipedia (2026) — XCOM 2](https://en.wikipedia.org/wiki/XCOM_2)
15. [Wikipedia (2026) — XCOM 2: War of the Chosen](https://en.wikipedia.org/wiki/XCOM_2:_War_of_the_Chosen)
16. [Steam Workshop (2026) — Long War of the Chosen](https://steamcommunity.com/sharedfiles/filedetails/?id=2683996590)
17. [Wikipedia (2026) — Battle Brothers](https://en.wikipedia.org/wiki/Battle_Brothers)
18. [Metacritic (2017) — Battle Brothers (PC)](https://www.metacritic.com/game/battle-brothers/)
19. [Wikipedia (2026) — Into the Breach](https://en.wikipedia.org/wiki/Into_the_Breach)
20. [Wikipedia (2026) — Wildermyth](https://en.wikipedia.org/wiki/Wildermyth)
21. [Wikipedia (2026) — Triangle Strategy](https://en.wikipedia.org/wiki/Triangle_Strategy)
22. [Wikipedia (2026) — Marvel's Midnight Suns](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)
23. [Wikipedia (2026) — Jagged Alliance 3](https://en.wikipedia.org/wiki/Jagged_Alliance_3)
24. [Wikipedia (2026) — Tactical Breach Wizards](https://en.wikipedia.org/wiki/Tactical_Breach_Wizards)
25. [Steam Store (2026) — MENACE](https://store.steampowered.com/app/2432860/MENACE/)
26. [Turn Based Lovers (Feb 2026) — MENACE Early Access Review](https://turnbasedlovers.com/review/menace-early-access-review/)

---

[← Topic Index](../README.md) | [← Previous](./35_commercial_strategy_early_access_streamers_and_demos.md) | [Next →](./37_synthesis_rubric_and_master_bibliography.md)
