[← Topic Index](../README.md) | [← Previous](./41_ai_tools_landscape_and_consumer_expectations.md) | [Next →](./43_synthesis_rubric_and_master_bibliography.md)

# Chapter 16: The Comparative Point-and-Click Evaluation Scorecard — Behaviorally Anchored Criteria, Subgenre Weights & Calibrated Benchmarks

A fifty-year history of point-and-click adventures produces an unmistakable analytical trap: critics and product managers frequently compare apples against iron wrenches. A classic LucasArts inventory comedy (*Day of the Tentacle*), a 1-bit deductive ledger (*Return of the Obra Dinn*), a combatless literary CRPG (*Disco Elysium*), a procedural mansion-drafting roguelike (*Blue Prince*), and a modern HD *Broken Sword*-lineage mystery (*Foolish Mortals*) all inherit the same broad storefront tag—yet excel at radically different craft problems. Relying on a single undifferentiated 1–10 "fun" impression flattens precisely the structural trade-offs that explain *why* *Grim Fandango* (1998) remains a 94-Metacritic triumph despite punishing tank controls ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Grim_Fandango)), or why *Runaway: A Road Adventure* (2001) could earn acclaim for crisp cel-shaded art while simultaneously lending its name to the genre's most hated pixel-hunting anti-pattern ([UHS Review, 2003](https://www.uhs-hints.com/articles/reviews/runaway.php); [Metacritic, 2026](https://www.metacritic.com/game/runaway-a-road-adventure/)).

This chapter codifies a repeatable, **100-Point Behaviorally Anchored Rating Scale (BARS)** evaluation scorecard designed to score **any** adventure title—retro classic, newly shipped indie release, vertical-slice prototype, or competing benchmark—using one transparent methodology. It pairs directly with the interactive calculator on this monograph's web edition ([`scorecard.html`](https://bramp.net/game-design-research/point-and-click/scorecard.html)).

---

## 16.1 Purpose & Distinction: Post-Playable Comparative Scorecard vs. Pre-Production Greenlight Rubric

Readers encountering Part V alongside this chapter should note a deliberate separation of concerns between two complementary instruments:

| Instrument | Timing / Stage | Primary Question Answered | Output Format |
| :--- | :--- | :--- | :--- |
| **100-Point Comparative Game Evaluation Scorecard** *(This Chapter)* | Post-launch games, playable demos, competitive teardowns, vertical-slice reviews | *"How well does this actual playable game execute across art, audio, puzzles, pacing, UX, writing, and craft—and how does it compare to canonical benchmarks?"* | `0–100` calibrated score (`Tier S–D`), 10-pillar radar profile, active Red-Flag audit, qualitative *What Works / What Fails* log |
| **25-Point Senior PM Greenlight Rubric** *(Part V)* | Gate 0 (Paper Concept), Gate 1 (Vertical Slice), Gate 3 (Alpha Lock) | *"Is this studio's production plan, budget, funding mix, QA pipeline, and discovery calendar safe to greenlight?"* | `0–50` readiness score (`Greenlight` / `Re-Scope` / `Hold/Kill`) covering unit breakeven, engine choice, script lock, and marketing |

Keeping the two instruments distinct prevents a common review error: punishing a brilliant solo indie title for lacking a publisher guarantee, or inflating a playable game's craft score merely because its marketing plan looks disciplined. Budget, funding, and breakeven discipline govern *studio survival*; this scorecard measures *player-experienced craft*.

---

## 16.2 Mathematical Structure & Subgenre Weight Profiles

The scorecard evaluates a title across **10 weighted pillars** (`P1`–`P10`), each decomposed into **3 observable sub-criteria** (30 total) scored from **0.0 to 5.0** in `0.5`-point increments:

- Let \(s_{p,1}, s_{p,2}, s_{p,3} \in [0, 5]\) be the evaluator's sub-criterion ratings for pillar \(p\).
- The pillar mean is \(S_p = (s_{p,1} + s_{p,2} + s_{p,3}) / 3\).
- Under subgenre weight profile \(W = (W_1, \dots, W_{10})\) where \(\sum_{p=1}^{10} W_p = 100\), the pillar's weighted contribution is:

\[
\text{PillarPoints}_p = W_p \times \frac{S_p}{5}
\]

- After summing all 10 pillars to yield the **Raw Weighted Score** (`0–100`), evaluators subtract **Critical Red-Flag Deductions** (`RF1`–`RF5`), capped at **`−25` total points**, to prevent high audiovisual polish from masking game-breaking design defects:

\[
\text{FinalScore} = \max\left(0,\; \sum_{p=1}^{10} W_p \cdot \frac{S_p}{5} - \min\left(25,\; \sum_{r \in \text{ActiveRF}} D_r\right)\right)
\]

### Subgenre Weight Profiles (All Columns Sum to 100)

Choosing a **Subgenre Profile** lets you evaluate a game *on the terms it actually promises*—while toggling back to **Balanced** reveals cross-genre parity immediately:

| Pillar | Balanced | Classic Inventory | Deduction Mystery | Narrative Drama | Procedural / Time-Loop |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`P1`** Puzzle Craft & Deductive Fairness | **18** | **20** | **24** | 8 | **18** |
| **`P2`** Spatial Pacing & Dependency Topology | **12** | **14** | 12 | 8 | **14** |
| **`P3`** Writing, Humor/Tone & Character Voice | **12** | 13 | 9 | **20** | 9 |
| **`P4`** Visual Art Direction & Hotspot Readability | **12** | 12 | 12 | 13 | 10 |
| **`P5`** Interface, Input Parity & Hint Ergonomics | **10** | 10 | 10 | 9 | 10 |
| **`P6`** Audio Architecture, Voice & Dual-Coding | **10** | 10 | 8 | **12** | 7 |
| **`P7`** Narrative Architecture, Failure & Ending Payoff | **10** | 9 | 10 | **16** | 9 |
| **`P8`** Technical Polish, Save Hygiene & Accessibility | **6** | 5 | 5 | 5 | 6 |
| **`P9`** Scope Discipline, Density & Replay Value | **5** | 3 | 5 | 5 | **11** |
| **`P10`** Concept Hook & Genre Advancement | **5** | 4 | 5 | 4 | 6 |
| **Total Weight** | **100** | **100** | **100** | **100** | **100** |

### Score Tiers

| Final Score | Tier | Analytical Meaning |
| :---: | :---: | :--- |
| **90.0–100.0** | **Tier S** | Genre-defining masterwork; virtually zero structural friction; active reference standard. |
| **80.0–89.9** | **Tier A** | Benchmark craft; essential recommendation for genre players despite minor localized flaws. |
| **70.0–79.9** | **Tier B** | Strong entry with noticeable friction (often brilliant peaks offset by dated UX or uneven pacing). |
| **60.0–69.9** | **Tier C** | Flawed cult classic or historical curio; instructive case study with material player-retention leaks. |
| **< 60.0** | **Tier D** | Systemic friction or severe Red-Flag penalties; cautionary postmortem. |

```mermaid
flowchart TD
    A["30 Observable Sub-Criteria (0.0 to 5.0 each)"] --> B["10 Pillar Means (S1 through S10)"]
    W["Subgenre Weight Profile (Sum = 100)"] --> C["Weighted Sum (0 to 100 Raw Score)"]
    B --> C
    RF["5 Critical Red-Flag Deductions (RF1 to RF5, cap -25)"] --> D["Final Calibrated Score (0 to 100)"]
    C --> D
    D --> E["Tier Assignment (S / A / B / C / D)"]
    B --> F["10-Axis Radar Overlay vs. 17 Historical Benchmarks"]
```

---

## 16.3 Behaviorally Anchored Rating Scales (BARS) for All 10 Pillars & 30 Sub-Criteria

Behavioral anchors eliminate vague "feels like a 4" drift by tying **5/5 (What Works)**, **3/5 (Mixed / Competent)**, and **1/5 (What Fails)** directly to observable player behaviors and verified historical precedents across this monograph. *(Interpolate `2.0`, `4.0`, and `0.5` increments cleanly between anchors; reserve `0.0` for completely broken or absent execution.)*

### P1 — Puzzle Craft & Deductive Fairness *(Balanced: 18 | Classic: 20 | Deduction: 24 | Narrative: 8 | Hybrid: 18)*
- **Sub-Criteria:**
  - `1a` Problem-Before-Solution Signposting & Goal Clarity
  - `1b` Causal / Deductive Synthesis vs. Moon Logic or Brute Force
  - `1c` Multi-Clue Redundancy (Three-Clue Rule) & *"Aha!"* Payoff
- **5/5 — What Works:** Problems are legible before players touch a single solution piece, adhering to fair-play mystery redundancy ([The Alexandrian, 2008](https://thealexandrian.net/wordpress/1118/roleplaying-games/three-clue-rule); [Gilbert, 1989/2004](https://grumpygamer.com/why_adventure_games_suck/)). Every step produces an earned *"Of course!"* epiphany—exemplified by *Return of the Obra Dinn*'s interlocking manifest/uniform/accent deductions ([Game Developer, 2019](https://www.gamedeveloper.com/business/road-to-the-igf-lucas-pope-s-i-return-of-the-obra-dinn-i-)) and *Day of the Tentacle*'s causal three-era mansion logic ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Day_of_the_Tentacle)).
- **3/5 — Mixed:** Most puzzles make sense retroactively, but 2–4 notable friction spikes require guesswork, trial-and-error combination spraying, or esoteric cultural leaps (e.g., *Broken Sword*'s infamous Ireland goat timing puzzle inside an otherwise strong thriller: [PCGamesN, 2017](https://www.pcgamesn.com/broken-sword-directors-cut/the-making-of-broken-sword)).
- **1/5 — What Fails:** Systemic moon logic, retroactive clue spawning, or arbitrary noun-on-noun chains reminiscent of *Old Man Murray*'s cat-hair-and-maple-syrup critique ([Old Man Murray, 2000](https://www.oldmanmurray.com/features/77.html); [The Digital Antiquarian, 2026](https://www.filfre.net/2026/02/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned/)), pushing players to external walkthroughs repeatedly.

### P2 — Spatial Pacing & Dependency Topology *(Balanced: 12 | Classic: 14 | Deduction: 12 | Narrative: 8 | Hybrid: 14)*
- **Sub-Criteria:**
  - `2a` Parallel Thread Width (3–5 Open Leads vs. Linear "Cage Syndrome")
  - `2b` Act-Boundary Inventory & State Culling (Combating \(N_i \times N_h\) Combinatorial Bloat)
  - `2c` Traversal Economy, Map Structure & Minimal Empty Backtracking
- **5/5 — What Works:** Hub acts open 3–5 concurrent solvable threads mapped cleanly via backwards-constructed Puzzle Dependency Charts ([Gilbert, 2015](https://grumpygamer.com/puzzle_dependency_charts/); [Gilbert, 2022](https://www.grumpygamer.com/rtmi_pdc/)). Spent items cull cleanly at Act breaks, and fast-travel maps eliminate commute fatigue—*Day of the Tentacle* and *Foolish Mortals* exemplify this pacing discipline ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Day_of_the_Tentacle); [Adventure Game Hotspot, 2025](https://adventuregamehotspot.com/review/5467/foolish-mortals)).
- **3/5 — Mixed:** Mostly pleasant momentum interrupted by occasional 1-puzzle chokepoints, mild hoarding bloat, or 3–5 screen corridors traversed repeatedly without a skip map.
- **1/5 — What Fails:** Chronic single-lock "cage syndrome," 20+ carried useless items multiplying trial-and-error pairs, or sprawling empty screen-to-screen jogging that destroys pacing.

### P3 — Writing, Humor/Tone & Character Voice *(Balanced: 12 | Classic: 13 | Deduction: 9 | Narrative: 20 | Hybrid: 9)*
- **Sub-Criteria:**
  - `3a` Distinct Character Voices & Comedic / Dramatic Precision
  - `3b` Contextual Failure / Inspection Depth Without Monologue Bloat
  - `3c` Non-Telegraphing Prose & Cultural / Translation Durability
- **5/5 — What Works:** Every NPC speaks with unmistakable cadence; wrong-item jokes feel earned rather than nagging; prose respects player inference without translating clues into hints. *Disco Elysium*'s 24-skill internal chorus ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Disco_Elysium)), *The Secret of Monkey Island*'s insult sword-fighting ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)), and *Grim Fandango*'s noir dialogue set the ceiling ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Grim_Fandango)).
- **3/5 — Mixed:** Likable premise and sporadic sharp lines, balanced against flat filler barks, occasional tonal whiplash, or verbose dialogue trees that overstay their welcome.
- **1/5 — What Fails:** Interchangeable NPC voices, abrasive/unlikeable protagonist alienation (*Deponia*'s polarizing Rufus: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Deponia_(video_game))), untranslatable pun walls, or heavy-handed clue telegraphing.

### P4 — Visual Art Direction & Hotspot Readability *(Balanced: 12 | Classic: 12 | Deduction: 12 | Narrative: 13 | Hybrid: 10)*
- **Sub-Criteria:**
  - `4a` Aesthetic Cohesion & Unmistakable Human-Craft Identity
  - `4b` Figure-Ground Hotspot Separation (Zero Camouflaged Pixel Hunts)
  - `4c` Staging, Silhouette Clarity & Expressive Character Animation
- **5/5 — What Works:** Instantly recognizable art style built with cohesive human craft—whether *Machinarium*'s hand-drawn mechanical ink ([Game Developer, 2009](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-amanita-design-s-i-machinarium-i-)), *Broken Sword*'s feature-film cel framing ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Broken_Sword:_The_Shadow_of_the_Templars)), *Foolish Mortals*'s HD illustrations ([Steam, 2026](https://store.steampowered.com/app/1848440/Foolish_Mortals/)), or *Obra Dinn*'s stark 1-bit readability—where every interactive prop pops naturally from its background.
- **3/5 — Mixed:** Attractive mood and composition overall, yet several scenes blend interactive items into noisy painterly clutter or rely on stiff looped idle animation.
- **1/5 — What Fails:** Clashing asset styles, murky value compression hiding critical props, jarring AI-upscaled smeared textures (*Broken Sword: Reforged*'s early upscaling misstep: [GamesIndustry.biz, 2026](https://www.gamesindustry.biz/ai-was-an-expensive-mistake-charles-cecil-on-innovation-insolvency-and-broken-sword)), or mandatory blind pixel sweeps.

### P5 — Interface, Input Parity & Hint Ergonomics *(Balanced: 10 | Classic: 10 | Deduction: 10 | Narrative: 9 | Hybrid: 10)*
- **Sub-Criteria:**
  - `5a` Verb / Cursor Economy & Low Click Friction
  - `5b` Progressive, Spoiler-Safe Diegetic Hint System
  - `5c` Cross-Platform Input Ergonomics (Mouse, Gamepad, Touch / Steam Deck)
- **5/5 — What Works:** Frictionless 1-click/2-verb smart cursor or intuitive diegetic UI, dedicated hotspot-reveal toggle, smooth gamepad/touch parity, and escalating low-spoiler hints—pioneered by *Machinarium*'s comic hint book and refined in *Return to Monkey Island*'s progressive Hint Book ([Grumpy Gamer, 2022](https://www.grumpygamer.com/rtmi_pdc/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)) and *Foolish Mortals*'s *Murphy's Diary*.
- **3/5 — Mixed:** Functional mouse-first UI with minor awkwardness (missing hover/hotspot reveal, clunky inventory scrolling, or external-only hints).
- **1/5 — What Fails:** Fighting the controls actively ruins play—exemplified by *Grim Fandango*'s 1998 tank controls ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Grim_Fandango)), clumsy pixel-exact click boxes, zero controller support on console/handheld ports, or cryptic 15-verb guesswork.

### P6 — Audio Architecture, Voice & Dual-Coding *(Balanced: 10 | Classic: 10 | Deduction: 8 | Narrative: 12 | Hybrid: 7)*
- **Sub-Criteria:**
  - `6a` Musical Identity, Leitmotifs & Dynamic State Transitions
  - `6b` Voice Acting Direction (or Intentional Non-Verbal Sound Expressiveness)
  - `6c` Tactile Interaction Foley & Visual Dual-Coding of Audio Clues
- **5/5 — What Works:** Iconic score reacting smoothly to scene mood, uniformly directed human voice acting (or brilliantly expressive wordless soundscapes like *Machinarium*), crisp tactile foley, and **zero** audio-only puzzle gates ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/)). *Grim Fandango* and *Obra Dinn*'s *Memento Mortem* audio dioramas set the gold standard ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)).
- **3/5 — Mixed:** Serviceable mood music and decent lead VO undermined by repetitive short loops, uneven supporting cast mixing, or sparse ambient foley.
- **1/5 — What Fails:** Ear-fatiguing loops, flat/unintelligible VO, harsh audio glitches, synthetic GenAI voice replacements in narrative roles, or un-captioned pitch/rhythm puzzles locking out deaf/hard-of-hearing players.

### P7 — Narrative Architecture, Failure & Ending Payoff *(Balanced: 10 | Classic: 9 | Deduction: 10 | Narrative: 16 | Hybrid: 9)*
- **Sub-Criteria:**
  - `7a` First-30-Minute Inciting Hook & Sub-Goal Momentum
  - `7b` Respectful Failure Philosophy & Zero Silent Soft-Locks
  - `7c` Act III Pacing & Earned Emotional / Mystery Resolution
- **5/5 — What Works:** Compelling hook lands well before Steam's 2-hour refund window; death/failure is either absent, comedy-reversible, or instant-rewind; Act III escalates satisfyingly and resolves its central dramatic promise (*Unavowed*, *The Secret of Monkey Island*, *Lucy Dreaming*'s shift from dream comedy to dark family mystery: [AGH Review, 2022](https://adventuregamehotspot.com/review/62/lucy-dreaming)).
- **3/5 — Mixed:** Strong opening and enjoyable mid-game marred by a rushed Act III, predictable twist, minor plot threads left dangling, or occasional tedious checkpoint resets.
- **1/5 — What Fails:** Unannounced soft-locks, arbitrary trial-and-error death chambers (*Shadowgate*'s harsh MacVenture lethality: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Shadowgate)), meandering first hour lacking urgency, or an anticlimactic/broken finale.

### P8 — Technical Polish, Save Hygiene & Accessibility *(Balanced: 6 | Classic: 5 | Deduction: 5 | Narrative: 5 | Hybrid: 6)*
- **Sub-Criteria:**
  - `8a` Bug-Free Stability, Instant Dialogue / Cutscene Skip, Fast-Walk & Save Slots
  - `8b` Multi-Distance Typography (Mobile/Desktop/TV) & Color / Hearing Accessibility
  - `8c` Localization Quality & Multi-Platform Port Fidelity
- **5/5 — What Works:** Zero soft-lock/crash bugs, generous named/auto saves, double-click exits, instant dialogue skip, scalable high-contrast subtitles readable from 10 feet away, colorblind-safe puzzle affordances ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-fixed-colour-alone/)), and faithful translations. (*Blue Prince*'s April 2026 Patch 1.7 Color Assist update exemplifies responsive post-launch remediation: [Steam News, 2026](https://store.steampowered.com/news/app/1569580/view/686378575516926242).)
- **3/5 — Mixed:** Stable desktop build with missing QoL (tiny fixed subtitles, limited save slots, slow room-exit walks, or minor untranslated UI strings).
- **1/5 — What Fails:** Frequent crashes or corrupted saves, unskippable repeat cutscenes, illegible mobile/TV fonts, or English-pun/color-dependent puzzles blocking international or colorblind players.

### P9 — Scope Discipline, Density & Replay Value *(Balanced: 5 | Classic: 3 | Deduction: 5 | Narrative: 5 | Hybrid: 11)*
- **Sub-Criteria:**
  - `9a` Content-to-Runtime Density (Zero Padding or Recycled Filler)
  - `9b` Meaningful Branching, Companion/Path Permutations, or Run Replayability
  - `9c` Price-to-Satisfaction Value Proposition
- **5/5 — What Works:** Every room earns its budget without filler; strong price-to-runtime alignment; meaningful replay drivers via companion permutations (*Unavowed*: [Game Developer, 2018](https://www.gamedeveloper.com/design/dave-gilbert-explains-how-bioware-rpgs-inspired-adventure-game-i-unavowed-i-)), branching endings (*Elsinore*: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Elsinore_(video_game)); *Overboard!*: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Overboard!_(2021_video_game))), or multi-layered roguelike discovery (*Blue Prince*: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Blue_Prince)).
- **3/5 — Mixed:** Honest one-and-done runtime and fair pricing with minimal replay incentive or modest late-game room/task recycling.
- **1/5 — What Fails:** Stretched filler puzzles inflating a 3-hour concept into 10 hours, overpriced micro-episodes, or barren replay value in a game marketed as systemic/branching.

### P10 — Concept Hook & Genre Advancement *(Balanced: 5 | Classic: 4 | Deduction: 5 | Narrative: 4 | Hybrid: 6)*
- **Sub-Criteria:**
  - `10a` High-Concept Pitch, Capsule Clarity & Streamer / Word-of-Mouth Hook
  - `10b` Mechanical, Structural, or Thematic Advancement of the Genre
  - `10c` Crossover Appeal Beyond Core Nostalgia
- **5/5 — What Works:** Explainable in one vivid sentence, visually arresting in a 30-second clip, and structurally expands what adventure games can do—*The Secret of Monkey Island*, *Obra Dinn*, *Disco Elysium*, *The Case of the Golden Idol* ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)), and *Blue Prince* all pushed the genre boundary outward to mainstream audiences.
- **3/5 — Mixed:** Well-executed traditional pitch with charm and craft, appealing chiefly to established genre fans rather than expanding the audience.
- **1/5 — What Fails:** Derivative nostalgia clone indistinguishable from dozens of indie launches, flat store-page hook, and zero mechanical or thematic freshness.

---

## 16.4 Critical Red-Flag Deductions & Why Weighted Averages Alone Mislead

Pure weighted averages create a dangerous **"cosmetic masking" flaw**: a gorgeous game with full orchestration and sharp dialogue can still score in the 70s even if a silent soft-lock erases six hours of player progress. To align scores with real retention and refund risk, apply the following **binary post-sum deductions** (capped at **`−25` total**):

| Code | Penalty | Failure Mode | Verification Rule & Historical Precedent |
| :---: | :---: | :--- | :--- |
| **`RF1`** | **−10** | **Undocumented Silent Soft-Lock / Unwinnable State** | Player can miss a critical item, burn a consumable, or trigger a fatal unwarned state requiring full restart (*Shadowgate*'s fatal traps, *Zak McKracken* cash locks). |
| **`RF2`** | **−5** | **Trigger-Gated "Runaway Syndrome" or Severe Pixel Hunting** | Critical interactive items remain invisible until an unrelated dialogue trigger fires, or occupy sub-visible camouflaged pixels with no highlight toggle (*Runaway*, 2001). |
| **`RF3`** | **−4** | **Unskippable Repeat Cutscenes / Slow Traversal / Loop Chore** | Repeated dialogue, forced slow walks, or un-scrubbable time-loop re-clicking significantly inflates playtime friction (*Grim Fandango* 1998 tank-walk pacing; *The Longest Journey* 1999 unskippable monologues). |
| **`RF4`** | **−4** | **Single-Sense Accessibility Hard-Lock** | A critical puzzle requires un-captioned pitch/audio discrimination or color-only reading at launch with zero alternative affordance (pre-patch color puzzles, audio-only legacy doors). |
| **`RF5`** | **−5** | **Jarring Shipped GenAI Slop, Hallucinated Logic, or Severe Progression Bugs** | Visible low-craft generative asset seams, broken live-LLM mystery testimony (*Vaudeville*: [Steam, 2026](https://store.steampowered.com/app/2240920/Vaudeville/)), or ship-blocking crash/save corruption. |

*Note on Remasters & Patches:* Score **specific builds/editions**. For example, *Grim Fandango* (1998 Original) incurs `RF3` and low `P5`/`P8` ratings due to tank controls and PC hardware era friction, whereas *Grim Fandango Remastered* (2015) fixes input parity and would score substantially higher on `P5`/`P8`. Likewise, *Blue Prince* (2025 launch) had colorblind friction flagged by critics before its April 2026 Patch 1.7 remediation resolved `RF4` ([Steam News, 2026](https://store.steampowered.com/news/app/1569580/view/686378575516926242)).

---

## 16.5 Calibrated Benchmark Matrix: 17 Landmark Titles Scored Across All 10 Pillars

> **Methodological Transparency:** The scores below are **illustrative internal calibrations** anchored qualitatively to verified critical reviews, technical histories, walkthrough evidence, and design teardowns compiled across Chapters 1–15—not third-party review-aggregator numbers. They establish stable cross-era anchors so new titles can be judged against consistent reference points.

| Benchmark Title (Year) | Primary Profile | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | RF | **Balanced** | **Subgenre** | Tier (B/S) |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| *Day of the Tentacle* (1993) | Classic | 4.8 | 5.0 | 4.9 | 4.7 | 4.2 | 4.6 | 4.6 | 4.2 | 4.2 | 4.9 | 0 | **93.3** | **93.7** | **S / S** |
| *Foolish Mortals* (2025) | Classic | 4.4 | 4.6 | 4.6 | 4.9 | 4.6 | 4.7 | 4.6 | 4.5 | 4.4 | 4.3 | 0 | **91.6** | **91.7** | **S / S** |
| *Return of the Obra Dinn* (2018) | Deduction | 5.0 | 4.4 | 4.2 | 4.8 | 4.0 | 4.8 | 4.6 | 4.1 | 4.5 | 5.0 | 0 | **91.4** | **92.1** | **S / S** |
| *Disco Elysium: The Final Cut* (2019) | Narrative | 3.8 | 4.4 | 5.0 | 4.8 | 4.1 | 4.9 | 4.8 | 4.0 | 4.7 | 5.0 | 0 | **89.9** | **92.8** | **A / S** |
| *The Secret of Monkey Island* (1990) | Classic | 4.5 | 4.6 | 4.9 | 4.3 | 4.1 | 4.5 | 4.7 | 3.8 | 4.0 | 5.0 | 0 | **89.5** | **89.8** | **A / A** |
| *Blue Prince* (2025) | Hybrid | 4.6 | 4.3 | 4.2 | 4.7 | 4.1 | 4.2 | 4.3 | 3.9 | 4.8 | 5.0 | 0 | **87.9** | **88.6** | **A / A** |
| *Return to Monkey Island* (2022) | Classic | 4.2 | 4.3 | 4.6 | 4.1 | 4.9 | 4.6 | 4.0 | 4.7 | 4.2 | 4.0 | 0 | **87.2** | **87.3** | **A / A** |
| *Lucy Dreaming* (2022) | Classic | 4.3 | 4.2 | 4.6 | 4.3 | 4.3 | 4.3 | 4.5 | 4.4 | 4.3 | 3.8 | 0 | **86.5** | **86.6** | **A / A** |
| *Machinarium* (2009) | Classic | 4.1 | 4.0 | 4.0 | 4.9 | 4.3 | 4.7 | 4.2 | 4.0 | 4.1 | 4.7 | 0 | **85.7** | **85.5** | **A / A** |
| *Unavowed* (2018) | Narrative | 3.9 | 4.2 | 4.7 | 4.1 | 4.2 | 4.3 | 4.7 | 4.4 | 4.6 | 4.1 | 0 | **85.6** | **87.6** | **A / A** |
| *Broken Sword 1* (1996) | Classic | 3.9 | 4.0 | 4.5 | 4.8 | 4.2 | 4.6 | 4.4 | 3.9 | 4.0 | 4.4 | 0 | **85.4** | **85.4** | **A / A** |
| *The Case of the Golden Idol* (2022) | Deduction | 4.8 | 4.3 | 4.1 | 3.9 | 4.1 | 3.6 | 4.1 | 4.0 | 4.4 | 4.8 | 0 | **84.4** | **85.5** | **A / A** |
| *Grim Fandango* (1998 Orig.) | Classic | 3.2 | 3.8 | 5.0 | 4.9 | 2.0 | 5.0 | 4.8 | 2.6 | 4.0 | 4.8 | −4 (`RF3`) | **75.9** | **75.7** | **B / B** |
| *The Longest Journey* (1999) | Narrative | 3.3 | 3.5 | 4.6 | 4.0 | 3.6 | 4.4 | 4.6 | 3.0 | 3.7 | 4.3 | −4 (`RF3`) | **73.7** | **77.6** | **B / B** |
| *Deponia* (2012) | Classic | 3.3 | 3.5 | 3.4 | 4.3 | 3.7 | 3.8 | 3.4 | 3.8 | 3.6 | 3.2 | 0 | **71.9** | **71.8** | **B / B** |
| *Runaway: A Road Adventure* (2001) | Classic | 2.5 | 2.8 | 3.0 | 4.2 | 3.2 | 3.4 | 3.1 | 3.2 | 3.2 | 2.9 | −5 (`RF2`) | **57.3** | **56.9** | **D / D** |
| *Shadowgate* (1987) | Classic | 3.2 | 3.0 | 3.2 | 3.6 | 2.8 | 3.0 | 2.6 | 2.5 | 3.2 | 4.2 | −10 (`RF1`) | **52.2** | **52.2** | **D / D** |

### Key Diagnostic Patterns Revealed by the Matrix

1. **All-Rounders vs. "Spiky" Icons:** *Grim Fandango* (1998) hits literal `5.0` peaks in Writing (`P3`) and Audio (`P6`) and `4.9` in Art (`P4`)—matching or beating every S-tier title on *expression*—yet collapses to `2.0` on Interface (`P5`) and `2.6` on Technical Polish (`P8`), plus `RF3`. Its **radar polygon** immediately tells a PM *what to emulate* (noir staging, leitmotif scoring, character voice) and *what to quarantine* (tank controls, obtuse Rubacava signposting).
2. **Why Subgenre Profiles Matter:** *Disco Elysium* shifts from `89.9` (`Tier A`) under **Balanced** to **`92.8` (`Tier S`)** under **Narrative Drama**, correctly capturing its landmark writing/consequence craft without distorting puzzle-first expectations. Similarly, *Unavowed* climbs `+2.0` points (`85.6 → 87.6`) when weighted as a character-driven narrative hybrid rather than a pure inventory gauntlet.
3. **Why Modern Indie Craft Punches Above Its Budget:** *Lucy Dreaming* (`86.5`, two-person team, £25.6K Kickstarter: [Metacritic, 2026](https://www.metacritic.com/game/lucy-dreaming/critic-reviews/)) and *Foolish Mortals* (`91.6`, £48.7K Kickstarter, 90 Metacritic: [Wikipedia, 2026](https://en.wikipedia.org/wiki/Foolish_Mortals); [Metacritic, 2026](https://www.metacritic.com/game/foolish-mortals/)) outperform far costlier legacy titles on `P5` (hints/UI), `P7` (zero soft-locks), and `P8` (save/QoL polish) precisely because they eliminated decades of historical friction.

---

## 16.6 Standardized Blind-Play Evaluation Protocol

To keep future scores directly comparable across different evaluators and years, enforce a **four-phase blind-play protocol** that controls nostalgia, walkthrough contamination, and recency bias:

```mermaid
flowchart LR
    P1["Phase 1: First 30 Min (Cold Start)"] --> P2["Phase 2: Unassisted Mid-Game Log"]
    P2 --> P3["Phase 3: Post-Credits Scoring"]
    P3 --> P4["Phase 4: Benchmark Calibration"]
```

1. **Phase 1 — Cold Start (First 30 Minutes, Blind):** Play without reading store-page guides or reviews. Record: *(a)* exact minute the inciting hook lands (`7a`), *(b)* any UI/verb confusion before pressing Help (`5a`), *(c)* legibility on target display distance (`8b`), and *(d)* initial hotspot contrast impressions (`4b`).
2. **Phase 2 — Unassisted Mid-Game Friction Log:** Play through the core act(s) logging every instance of **stuck > 15 minutes** with cause tag: `signposting`, `moon-logic`, `pixel-hunt`, `missing-trigger`, `bug`, or `fair-hard`. Count every hint-system peek (`5b`) and every external walkthrough lookup (automatic `P1` evidence). Record any soft-lock, crash, or unskippable repeat sequence (`RF1`–`RF5`).
3. **Phase 3 — Post-Credits Sub-Criterion Scoring (Same Day):** Score all **30 sub-criteria** (`0.0–5.0`) *before* checking Metacritic, Steam percentages, or another reviewer's score. Write one concrete sentence per pillar under **What Works** and **What Doesn't**. Wait until *after* scoring to toggle `RF1`–`RF5`.
4. **Phase 4 — Benchmark Calibration Cross-Check:** Overlay your radar chart against **2 nearest-neighbor canonical benchmarks** from Section 16.5 (one S/A exemplar and one B/C/D foil in the same subgenre). Verify whether your ranking order matches your lived experience—if a game you struggled through outscores *Broken Sword*, inspect whether you over-graded `P4`/`P3` or omitted an active `RF` flag. Log the exact **build/version date** (e.g., `v1.0 Launch` vs. `v2.0 Patched`).

---

## 16.7 Reusable Blank Evaluation Worksheet (Markdown & JSON Templates)

Use the interactive web scorecard on **[GitHub Pages (`scorecard.html`)](https://bramp.net/game-design-research/point-and-click/scorecard.html)** for automatic radar overlays, live weighting, and one-click exports—or copy either blank template below directly into your own review archive or repository.

### Blank Markdown Evaluation Sheet

```markdown
# Game Evaluation Scorecard: [Game Title] ([Year])

- **Developer / Publisher:** [Studio / Publisher]
- **Build / Platform Tested:** [e.g., Steam PC v1.0 / Switch / Steam Deck]
- **Evaluator / Date:** [Name] · [YYYY-MM-DD]
- **Subgenre Weight Profile:** [Balanced | Classic Inventory | Deduction Mystery | Narrative Drama | Procedural / Time-Loop]
- **Runtime / Price at Review:** [e.g., 9.5 hrs / $19.99]
- **Walkthrough Lookups:** [Count] · **Built-In Hint Peeks:** [Count]
- **Nearest Benchmarks Compared Against:** [Benchmark A], [Benchmark B]

## Pillar Scores (0.0–5.0 per Sub-Criterion)

| Pillar | Sub-1 (0–5) | Sub-2 (0–5) | Sub-3 (0–5) | Mean (0–5) | Weight | Weighted Pts | What Works / What Doesn't |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| P1 Puzzle Craft & Fairness | 0.0 | 0.0 | 0.0 | 0.00 | 18 | 0.0 | |
| P2 Spatial Pacing & Topology | 0.0 | 0.0 | 0.0 | 0.00 | 12 | 0.0 | |
| P3 Writing, Tone & Voice | 0.0 | 0.0 | 0.0 | 0.00 | 12 | 0.0 | |
| P4 Art Direction & Readability | 0.0 | 0.0 | 0.0 | 0.00 | 12 | 0.0 | |
| P5 Interface, Input & Hints | 0.0 | 0.0 | 0.0 | 0.00 | 10 | 0.0 | |
| P6 Audio, Voice & Dual-Coding | 0.0 | 0.0 | 0.0 | 0.00 | 10 | 0.0 | |
| P7 Narrative, Failure & Ending | 0.0 | 0.0 | 0.0 | 0.00 | 10 | 0.0 | |
| P8 Tech Polish & Accessibility | 0.0 | 0.0 | 0.0 | 0.00 | 6 | 0.0 | |
| P9 Scope, Density & Replay | 0.0 | 0.0 | 0.0 | 0.00 | 5 | 0.0 | |
| P10 Hook & Genre Advancement | 0.0 | 0.0 | 0.0 | 0.00 | 5 | 0.0 | |

## Red-Flag Deductions (Cap: -25)

- [ ] `RF1` (-10): Undocumented silent soft-lock / unwinnable save state
- [ ] `RF2` (-5): Trigger-gated "Runaway Syndrome" or severe pixel hunting
- [ ] `RF3` (-4): Unskippable repeat cutscenes, slow traversal, or loop chore
- [ ] `RF4` (-4): Single-sense accessibility hard-lock (audio- or color-only puzzle)
- [ ] `RF5` (-5): Jarring shipped GenAI slop, hallucinated logic, or severe bugs

**Raw Weighted Score:** __ / 100 · **Red-Flag Penalty:** -__ · **Final Score:** __ / 100 · **Tier:** [S/A/B/C/D]

## Synthesis Verdict
- **Top 3 Things That Worked:** 1. ... 2. ... 3. ...
- **Top 3 Friction Points:** 1. ... 2. ... 3. ...
- **One Lesson Worth Stealing (PM Takeaway):** ...
```

### Portable JSON Schema Record

```json
{
  "schema_version": 1,
  "title": "Example Title",
  "year": 2026,
  "developer": "Studio Name",
  "platform_build": "PC Steam v1.0",
  "evaluator": "Name",
  "evaluated_at": "2026-12-27",
  "profile": "balanced",
  "sub_scores": {
    "P1": [0.0, 0.0, 0.0],
    "P2": [0.0, 0.0, 0.0],
    "P3": [0.0, 0.0, 0.0],
    "P4": [0.0, 0.0, 0.0],
    "P5": [0.0, 0.0, 0.0],
    "P6": [0.0, 0.0, 0.0],
    "P7": [0.0, 0.0, 0.0],
    "P8": [0.0, 0.0, 0.0],
    "P9": [0.0, 0.0, 0.0],
    "P10": [0.0, 0.0, 0.0]
  },
  "red_flags": [],
  "notes": {
    "P1": "", "P2": "", "P3": "", "P4": "", "P5": "",
    "P6": "", "P7": "", "P8": "", "P9": "", "P10": ""
  },
  "raw_score": 0.0,
  "penalty": 0,
  "final_score": 0.0,
  "tier": "D"
}
```

---

### References & Primary Sources

1. [The Alexandrian — Three Clue Rule (2008)](https://thealexandrian.net/wordpress/1118/roleplaying-games/three-clue-rule)
2. [Grumpy Gamer — *Why Adventure Games Suck* (1989/2004)](https://grumpygamer.com/why_adventure_games_suck/)
3. [Grumpy Gamer — *Puzzle Dependency Charts* (2015)](https://grumpygamer.com/puzzle_dependency_charts/)
4. [Grumpy Gamer — *Return to Monkey Island* PDC (2022)](https://www.grumpygamer.com/rtmi_pdc/)
5. [Old Man Murray — *Who Killed Adventure Games?* (2000)](https://www.oldmanmurray.com/features/77.html)
6. [The Digital Antiquarian — *Gabriel Knight 3* (2026)](https://www.filfre.net/2026/02/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned/)
7. [Game Accessibility Guidelines — Avoid Color-Alone Cues](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-fixed-colour-alone/)
8. [Game Accessibility Guidelines — Avoid Sound-Alone Cues](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/)
9. [Game Developer — Road to the IGF: Amanita Design's *Machinarium* (2009)](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-amanita-design-s-i-machinarium-i-)
10. [Game Developer — Dave Gilbert on BioWare RPGs & *Unavowed* (2018)](https://www.gamedeveloper.com/design/dave-gilbert-explains-how-bioware-rpgs-inspired-adventure-game-i-unavowed-i-)
11. [Game Developer — Road to the IGF: Lucas Pope's *Return of the Obra Dinn* (2019)](https://www.gamedeveloper.com/business/road-to-the-igf-lucas-pope-s-i-return-of-the-obra-dinn-i-)
12. [Game Developer — *The Case of the Golden Idol* Frequent Testing (2023)](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)
13. [GamesIndustry.biz — Charles Cecil on *Broken Sword* & AI Upscaling (2026)](https://www.gamesindustry.biz/ai-was-an-expensive-mistake-charles-cecil-on-innovation-insolvency-and-broken-sword)
14. [PCGamesN — *The Making of Broken Sword* (2017)](https://www.pcgamesn.com/broken-sword-directors-cut/the-making-of-broken-sword)
15. [Universal Hint System — *Runaway: A Road Adventure* Review (2003)](https://www.uhs-hints.com/articles/reviews/runaway.php)
16. [Adventure Game Hotspot — *Lucy Dreaming* Review (2022)](https://adventuregamehotspot.com/review/62/lucy-dreaming)
17. [Adventure Game Hotspot — *Foolish Mortals* Review (2025)](https://adventuregamehotspot.com/review/5467/foolish-mortals)
18. [Metacritic — *Runaway: A Road Adventure*](https://www.metacritic.com/game/runaway-a-road-adventure/)
19. [Metacritic — *Lucy Dreaming* Critic Reviews](https://www.metacritic.com/game/lucy-dreaming/critic-reviews/)
20. [Metacritic — *Foolish Mortals*](https://www.metacritic.com/game/foolish-mortals/)
21. [Steam — *Foolish Mortals* Store Page](https://store.steampowered.com/app/1848440/Foolish_Mortals/)
22. [Steam — *Vaudeville* Store Page](https://store.steampowered.com/app/2240920/Vaudeville/)
23. [Steam News — *Blue Prince* Patch 1.7 Accessibility Update (Apr 2026)](https://store.steampowered.com/news/app/1569580/view/686378575516926242)
24. [Wikipedia — *Blue Prince*](https://en.wikipedia.org/wiki/Blue_Prince)
25. [Wikipedia — *Broken Sword: The Shadow of the Templars*](https://en.wikipedia.org/wiki/Broken_Sword:_The_Shadow_of_the_Templars)
26. [Wikipedia — *Day of the Tentacle*](https://en.wikipedia.org/wiki/Day_of_the_Tentacle)
27. [Wikipedia — *Deponia* (video game)](https://en.wikipedia.org/wiki/Deponia_(video_game))
28. [Wikipedia — *Disco Elysium*](https://en.wikipedia.org/wiki/Disco_Elysium)
29. [Wikipedia — *Elsinore* (video game)](https://en.wikipedia.org/wiki/Elsinore_(video_game))
30. [Wikipedia — *Foolish Mortals*](https://en.wikipedia.org/wiki/Foolish_Mortals)
31. [Wikipedia — *Grim Fandango*](https://en.wikipedia.org/wiki/Grim_Fandango)
32. [Wikipedia — *Overboard!* (2021 video game)](https://en.wikipedia.org/wiki/Overboard!_(2021_video_game))
33. [Wikipedia — *Return of the Obra Dinn*](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)
34. [Wikipedia — *Return to Monkey Island*](https://en.wikipedia.org/wiki/Return_to_Monkey_Island)
35. [Wikipedia — *Shadowgate*](https://en.wikipedia.org/wiki/Shadowgate)
36. [Wikipedia — *The Secret of Monkey Island*](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island)

---

[← Topic Index](../README.md) | [← Previous](./41_ai_tools_landscape_and_consumer_expectations.md) | [Next →](./43_synthesis_rubric_and_master_bibliography.md)
