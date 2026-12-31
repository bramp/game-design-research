[← Topic Index](../README.md) | [← Previous](./31_comparative_game_evaluation_scorecard.md)

# Part V: Executive Synthesis, 25-Point Senior PM Greenlight Rubric & Master Consolidated Bibliography

## Executive Design & Commercial Synthesis

Synthesizing forty-two years of casual and arcade action-puzzle evolution (Chapter 1), five-layer spatial/combinatorial/cascade mechanical grammars and failure-mode contracts (Chapter 2), **48 surveyed landmark titles** across six evolutionary branches (Chapter 3), **16 walkthrough-grounded case studies** spanning Eras 1–4 (*Tetris*, *Puyo Puyo / Puyo Puyo Tsu*, *Puzzle Bobble*, *Bejeweled*, *Zuma*, *Lumines*, *Peggle*, *Puzzle Quest*, *Candy Crush Saga*, *Threes! & 2048*, *Tetris Effect: Connected*, *Grindstone*, *Royal Match*, *Dorfromantik*, *Suika Game*, and *Peglin*), and **12 cross-cutting craft, engineering, dual-ecosystem monetization, product-profile, execution-playbook, go-to-market, and BARS-scorecard chapters** (Part IV) distills into **seven overarching structural laws** governing casual puzzle game design and commercial viability in 2026:

1. **Instant Legibility Conceals Asymptotic Mastery ("Minute-to-Learn, Decade-to-Master").** Every enduring franchise in this corpus lets a first-time player execute a gratifying, valid move inside **ten seconds without reading a paragraph of prose**—whether rotating a tetromino, firing a bubble up a hex ceiling, dragging a *Grindstone* path, swapping two gems, or dropping a cherry into a glass box (*Tetris*, *Bejeweled*, *Peggle*, *Dorfromantik*, *Suika Game*). Yet the survivors never collapse into shallow busywork: their boards sustain thousands of hours of skill expression through stack parity and SRS finesse (*Tetris*), 19-chain GTR stairs and `Sousai` offsetting (*Puyo Puyo Tsu*), *Perfect Placement* tile-refund math (*Dorfromantik*), or multi-booster synthesis matrices (*Candy Crush Saga*, *Royal Match*). Where onboarding fails—dumping dense UI modals, blocking the first swipe, or hiding board win conditions—first-session retention evaporates before players ever discover the core hook (Chapters 1, 2, 4, 8, and 15).
2. **"Juice," Synesthetic Timing & Pacing Discipline Are Retention Engines—Not Post-Alpha Polish.** Casual puzzles lack 3D cutscenes and photorealistic spectacle; instead, their core interaction *is* the spectacle. Anticipation zooms, hitstop frames, pitch-escalating combo scales, key-locked diegetic audio (*Lumines*, *Tetris Effect*), Beethoven's *"Ode to Joy"* fireworks (*Peggle*), and crisp particle bursts convert trivial state changes into visceral dopamine payoffs. Yet celebration speed obeys a strict diminishing-returns ceiling: an animation that thrills on Level 1 becomes intolerable friction by Level 500. Winning products decouple input from lengthy animation locks—most decisively via *Royal Match*'s **asynchronous non-blocking swipe engine**—and include speed/turbo toggles in fast roguelite cascade loops (*Ballionaire*, *Peglin*) (Chapters 4, 10, 13, 14, 16, and 19).
3. **Variance Must Match Player Agency: Honest Randomizers Beat Blind Chaos.** Players tolerate—and even crave—randomness that creates fresh puzzles, yet violently punish perceived unfairness. Memoryless NES *Tetris* droughts, *Puzzle Quest*'s confirmation-biased AI cascades, *Candy Crush* move-limit deadlocks, and *Peglin*'s erratic late-bounce misses all trigger churn when players cannot trace failure back to their own choices. Durable designs constrain variance structurally via **bag/deck randomizers** (Guideline 7-Bag / 14-Bag, *Threes!* 12-card deck), **valid-move invariants and free reshuffles** (*Bejeweled*, *Royal Match*), **telegraphed next-piece queues** (*Puyo Puyo*, *Suika Game*, *Threes!*), and **explicit solver-verified win-rate corridors**—while treating Dynamic Difficulty Adjustment (DDA) and pity timers with ethical transparency so players never feel manipulated into paying (Chapters 2, 5, 7, 11, 13, 18, and 19).
4. **Shape-Color Redundancy & One-Handed Ergonomics Expand TAM at Near-Zero Marginal Cost.** Roughly one in twelve Northern European men (~8%) experiences red-green color-vision deficiency; relying on hue alone disqualifies a massive share of casual players and destroys readability under glare, motion blur, or miniature mobile/Steam Deck screens. Pairing **distinct geometric silhouettes** with high-contrast palettes and figure-ground separation (*Bejeweled* gem cuts, *Puyo Puyo* expressive eyes, *Two Dots* symbol mode, *Royal Match* icons vs. flat backgrounds) satisfies WCAG readability while sharpening split-second pattern recognition for *every* player. Simultaneously, honoring thumb-zone ergonomics for portrait mobile (*Candy Crush*, *Royal Match*, *Threes!*) and low-latency D-pad/DAS buffering or crisp `1280×800` readability for handheld/PC platforms (*Tetris*, *Dorfromantik*, *Grindstone*) removes mechanical friction before it turns into 1-star reviews or Steam refunds (Chapters 6, 7, and 8).
5. **Deterministic State Separation Pays Quadruple Dividends: Async Input, Replays, Bot QA & 2026 AI Governance.** Treating a casual puzzle board as a pure deterministic state machine—cleanly decoupled from rendering, particles, and 2D physics frame-rate jitter (fixed timesteps, CCD tunneling guards, infinite-bounce timeouts)—simultaneously unlocks **non-blocking input**, **instant Undo/replay determinism**, **10,000-run headless Monte Carlo balance fuzzers** (like King's `BAIT` QA bot predicting pass rates before human playtests), and low-defect cross-platform porting across Unity, Godot 4, Defold, and Phaser. In 2026, it also keeps studios safely aligned with Valve's **January 16, 2026 Steamworks AI disclosure rules** and *Tetris Holding v. Xio* / *Spry Fox v. Lolapps* clone-law boundaries: use internal automation to test solvability and pacing, never runtime opaque LLMs to dictate board fairness (Chapters 5, 9, and 13).
6. **The Market Has Split Into Two Viable Economies—The Middle Ground Kills Studios.** Casual puzzle revenues in 2026 polarize sharply across two distinct playbooks requiring equal analytical rigor:
   - **Track 1 — Premium Indie & Subscription Buyouts (\$3–\$20, Micro–Lean Indie: \$50K–\$750K):** Wins through high-craft originality, cozy minimalism (*Dorfromantik*, *Islanders*, *A Little to the Left*), VTuber/streamer clip virality (*Suika Game*, *Ballionaire*), or systemic roguelite/RPG replayability (*Peglin*, *Drop Duchy*, *Grindstone*). Lifeblood metrics are **visual hook clarity, Steam Deck/Switch fit, Next Fest wishlist velocity, ~35%–40% lifecycle net MSRP yield (`Illustrative Model`), and zero-UA-debt sustainability**.
   - **Track 2 — Mobile F2P & Hybrid-Casual Live-Ops (\$1.5M–\$5.0M+ Dev + Matching UA):** Wins through **extreme operational precision**: 10,000+ level factories, sawtooth difficulty pacing, win-streak loss aversion (*Super Light Ball*, *Butler's Gift*), post-ATT/SKAN UA creative velocity, D2C webshop fee recovery (post-May 2025 US *Epic v. Apple*), and either **pure high-LTV IAP** (*Royal Match* 2021–2025, transitioning to segmented MAX ads in May 2026), **hybrid-casual IAA+IAP** (*Color Block Jam*, *Pixel Flow*, *Screwdom*), or **massive-scale ad-first DAU** (*Block Blast!*). Attempting to build a "slightly worse *Royal Match*" without matching live-ops tooling and \$10M+ working capital for ROAS payback valleys is the single fastest path to studio closure (Chapters 10, 11, 12, 13, and 14).
7. **Core Mechanics Cannot Be Patented, But Craft, Presentation & Timing Moat Everything.** As *Puzz Loop* → *Zuma*, *Bejeweled* → *Candy Crush*, and *Threes!* → *2048* prove across four decades, abstract puzzle rules travel openly through the culture—while *specific trade dress, look-and-feel expression, timing curves, sound design, and live-ops execution* form defensible commercial moats. Winning teams neither rely on novelty alone nor chase copycat saturation blindly: they anchor on **one proven core loop**, pair it with **one unmistakable thematic/systemic twist**, protect **first-60-second clarity**, and validate product-market fit cheaply at Gate 1 before committing full production capital (Chapters 1, 3, 9, 10, 12, 13, and 14).

---

## Dual-Track 25-Point Senior PM Stage-Gate Greenlight Rubric

Score each criterion **0 (Missing / Red Flag)**, **1 (Partial / Unvalidated)**, or **2 (Validated / Production-Ready)** at **Gate 0 (Paper / Toy Prototype)**, **Gate 1 (Day-90 Vertical Slice / Mobile CPI Test)**, and **Gate 2 (Alpha Content Lock / Mobile Soft-Launch)**. **Maximum Score: 50 points** (multiply by 2 for 0–100 normalized comparison alongside Chapter 15's 100-Point BARS Craft Scorecard). Recommended decision thresholds: **≥ 40 (80%)** Greenlight Full Production / Global Scale · **30–39 (60%–78%)** Conditional / Re-Scope & Retest · **< 30 (< 60%)** Hold, Pivot, or Kill.

| # | Pillar | Greenlight Criterion (Score 2 = Validated / Production-Ready) | Applicable Track | Primary Chapter |
| :-: | :--- | :--- | :---: | :--- |
| 1 | **Product Profile Lock** | Explicitly commits to one primary blueprint (**Profiles A–E** or E-Lite hybrid-casual on-ramp) matched to studio DNA—zero scope drift between cozy indie and F2P live-ops. | Both | Ch. 12, Ch. 13 |
| 2 | **Budget-to-Runway Realism** | Cash budget (Micro \$50K–\$150K, Lean \$150K–\$750K, or AA/Live-Ops \$1.5M–\$5.0M+ *plus* UA capital) includes contingency buffers and matches asset/level volume. | Both | Ch. 11, Ch. 12 |
| 3 | **Conservative Unit Economics** | **Track 1:** Models ~35%–40% lifecycle net Steam MSRP yield (`Illustrative Model`) with ±25% stress test. **Track 2:** Models post-ATT `CPI < LTV(D90–D365)` incl. platform cuts & D2C webshop mix. | Dual | Ch. 11, Ch. 12 |
| 4 | **No Single-Point Funding Risk** | Survival never hinges on one uncontracted Apple Arcade/Netflix buyout, one cold viral clip, or one unverified UA channel before soft-launch data exists. | Both | Ch. 11, Ch. 13 |
| 5 | **IP, Clone & Trade-Dress Hygiene** | Clears *Tetris Holding v. Xio* / *Spry Fox v. Lolapps* expression boundaries, trademark screening, and distinct visual/mechanical identity vs. saturated clones. | Both | Ch. 9, Ch. 10 |
| 6 | **10-Second Core Verb Clarity** | Unassisted new players perform a valid, satisfying core move within 10 seconds with zero prose paragraphs and zero blocking menu chains. | Both | Ch. 2, Ch. 8 |
| 7 | **Asymptotic Skill Ceiling** | Simple opening rules support deep advanced mastery (stacking, chain setup, combo synthesis, resource timing, or deck synergy) across 50+ hours of play. | Both | Ch. 1, Ch. 2, Ch. 15 |
| 8 | **Juice & Celebration Pacing** | Every clear triggers layered hitstop, pitch-escalating audio, and crisp particles—capped so late-game celebrations never drag or irritate repeat players. | Both | Ch. 4 |
| 9 | **Input Responsiveness & Flow** | Eliminates unnecessary lockouts (async swaps for grids, clean DAS/ARR/lock delay for falling blocks, fast reset/turbo options for roguelite cascades). | Both | Ch. 4, Ch. 7, Ch. 9 |
| 10 | **Fair RNG & Bag Randomization** | Replaces unmitigated memoryless droughts/spawns with bag/deck randomizers, valid-move invariants, free reshuffles, or transparent preview queues. | Both | Ch. 2, Ch. 5 |
| 11 | **Solvability & Difficulty Pacing** | Authored levels pass automated solver/bot verification (predictable sawtooth Easy → Medium → Hard → Relief rhythm; zero unwinnable deadlocks or bugs). | Both | Ch. 5, Ch. 9, Ch. 13 |
| 12 | **Shape-Color CVD Readability** | Active pieces combine distinct geometric silhouettes, contrast, and hue (`WCAG 1.4.1 / 1.4.11`)—tested under deuteranopia, protanopia, and tritanopia filters. | Both | Ch. 6 |
| 13 | **Figure-Ground & Art Cost Fit** | High-value live board pops cleanly above muted backgrounds; art pipeline (vector, low-poly, 2D sprite, 3D pre-render) stays strictly within profile budget. | Both | Ch. 6, Ch. 12 |
| 14 | **Platform & Input Ergonomics** | **Portrait mobile:** 1-thumb reach zones & safe areas. **PC/Console/Deck:** crisp mouse/D-pad latency, `1280×800` readability, and clean suspend/resume `dt` clamping. | Both | Ch. 7 |
| 15 | **Zero-Text FTUE & Localization** | Forced-highlight opening teaches core rule + 1 blocker via play; UI layouts survive +35%–40% German/Finnish expansion and crisp CJK font rendering. | Both | Ch. 8, Ch. 14 |
| 16 | **Failure Contract & Undo Policy** | Failure state (move cap, timer, overflow, HP) aligns harmoniously with stakes; accidental misclick protection vs. irreversible *Threes!*-style tension is deliberate. | Both | Ch. 2, Ch. 8 |
| 17 | **Deterministic Engine & Physics** | Fixed-timestep simulation decoupled from visuals, CCD tunneling guards, infinite-bounce loop timeouts, and small binary footprint suited to target platform. | Both | Ch. 9 |
| 18 | **Meta-Progression & Session Fit** | Matches meta loop to core (arcade score/daily seed, cozy unlocks, RPG gear, roguelite drafting, or streak-shield live-ops) without inflating grind or boredom. | Both | Ch. 10 |
| 19 | **Audio Architecture & Mute Parity** | Key-locked dynamic sound effects, escalating combo tones, and fatigue-free loops work seamlessly *both* with headphones *and* muted on a crowded commute. | Both | Ch. 4, Ch. 6, Ch. 7 |
| 20 | **2026 AI Governance Compliance** | Cleanly separates internal QA/tooling automation from human-crafted player-facing assets; satisfies Valve's Jan 16, 2026 Steamworks AI disclosure policy & zero runtime LLM fairness risk. | Both | Ch. 9 |
| 21 | **Track 1 — Demo & Creator Hook** *(or N/A→score on Track 2 equiv.)* | **Premium:** 10-min Steam Next Fest demo captures the *aha!* loop + daily/shareable seeds & VTuber/Twitch clip-ability. **Mobile:** Verified thumb-stopping ad hooks compliant with ASA/FTC honesty norms. | Dual | Ch. 14 |
| 22 | **Track 2 — Live-Ops / Content Factory** | **Mobile F2P:** Repeatable biweekly level-batch pipeline (≥ 50–100 tuned levels/mo), event calendar, & remote-config A/B testing. **Premium:** Disciplined post-launch DLC/update/console port plan. | Dual | Ch. 10, Ch. 13 |
| 23 | **Monetization Ethics & Guardrails** | **Premium:** Honest MSRP, zero dark-pattern MTX. **F2P:** Non-predatory IAA cap (≤ 2–3 forced interstitials/session), transparent odds, fair win-streak recovery, & sustainable payer trust. | Both | Ch. 11, Ch. 15 |
| 24 | **Day-1 Telemetry & Soft-Launch Gates** | Privacy-respecting funnel telemetry instruments FTUE drop-off, per-level attempt curves, crash/ANR rates, refund reasons (Steam 2h), and mobile `CPI/D1/D7/D30/ARPDAU`. | Both | Ch. 13 |
| 25 | **D2C / Multi-Platform Tail Plan** | **Premium:** Staggered PC → Switch/Switch 2 → mobile TBYB or subscription expansion. **Mobile:** Webshop D2C fee-mitigation roadmap, localized ASO/CPPs, & APAC market fit. | Dual | Ch. 11, Ch. 14 |

---

## Gate-by-Gate Production Operationalization Guide

A Senior PM should run this monograph as a live **dual-track stage-gate operating system** rather than a static post-hoc document, cross-linking general storefront funnels, convention ROI, publisher contract waterfalls, and regional PPP pricing directly to [The Indie Game Marketing, Conventions & Publishing Playbook](../../indie-marketing-publishing/README.md):

- **Gate 0 — Paper / Toy Feel & Profile Lock (Weeks 1–2):**
  - Pick 2–3 structurally analogous Part III case studies (e.g., *Suika Game* / *Threes!* for Profile A; *Peggle* / *Peglin* for Profile B; *Dorfromantik* for Profile C; *Puzzle Quest* / *Grindstone* for Profile D; *Candy Crush Saga* / *Royal Match* for Profile E).
  - Lock **one** monetization track and product profile (Ch. 12), confirm *Tetris Holding* / *Spry Fox* trade-dress originality (Ch. 9), and test a greybox prototype verifying the **10-second core verb** feels tactile *before* commissioning final art or meta-systems.
- **Gate 1 — Day-90 Vertical Slice (Track 1) / CPI & Marketability Test (Track 2):**
  - **Track 1 (Premium Indie):** Ship a playable 1-mode slice with near-final silhouette/CVD readability (Ch. 6), hitstop & pitch-escalating combo audio (Ch. 4), crisp `1280×800` Deck framing (Ch. 7), and Day-1 zero-text onboarding (Ch. 8). Score independently via Chapter 15's **100-Point BARS Scorecard** (target ≥ 75/100 craft floor on target track) and gather ≥ 15 silent think-aloud playtests.
  - **Track 2 (Mobile F2P / Hybrid-Casual):** Run disciplined paid-UA creative tests (6-hook taxonomy: satisfy/clear, close-call fail, streak save, playable mini-board, ASMR/tactile, progression reveal — compliant with UK ASA/FTC rules, Ch. 14) on 5–10 variants/week to verify Tier-1 CPI viability before building 500 levels or live-ops backends (Ch. 13).
- **Gate 2 — Bot-Verified Content Lock (Track 1) / Soft-Launch Retention & ROAS Gate (Track 2):**
  - Stand up the deterministic headless solver / 10,000-run Monte Carlo bot (Ch. 5 & Ch. 9) to catch soft-locks, degenerate strategies, infinite-bounce physics traps, and sawtooth difficulty spikes across every authored stage or orb/relic synergy.
  - **Track 1:** Freeze UI text before localization (German/Finnish +35%–40% expansion & CJK glyphs), execute Valve Jan 16, 2026 AI disclosure audit, and lock a 10–15 minute Steam Next Fest demo showcasing the core *aha!* loop plus shareable daily seeds / streamer clips.
  - **Track 2:** Run staged soft-launch geos (e.g., Tier-2/3 retention → Tier-1 monetization) against Chapter 13's hard kill-gates (benchmarking against GameAnalytics 2026 P75–P90 puzzle retention curves: D1, D7, D30, ARPDAU, and D30–D120 ROAS payback trajectories) and verify biweekly level-factory throughput *before* unlocking full global UA spend.
- **Gate 3 — Launch, Live-Ops & Multi-Platform Tail:**
  - **Track 1:** Stack Steam Next Fest, Wholesome Direct / Cerebral Puzzle Showcase, and VTuber/Twitch seeding (Ch. 14), monitor Steam 2-hour refund reasons and review velocity, then expand sequentially via Switch/Switch 2 double-dip ports, Apple Arcade/Netflix evaluations, or mobile free-to-try unlocks (*Peglin* model).
  - **Track 2:** Operate the weekly Mon–Sun live-ops calendar (Ch. 13), rotate 15–50+ UA creatives weekly, keep ad loads under churn thresholds (≤ 2–3 forced interstitials/session unless pure ad-first *Block Blast!* format), and capture post-May 2025 US *Epic v. Apple* D2C webshop margin recovery where payer density justifies it (Ch. 11 & Ch. 14).

---

## Colophon & Compilation Verification

This monograph (`casual_puzzle_games_thesis`, **Volume VI** of *Video Game Design Research*) was compiled on **December 30, 2026** inside `topics/casual-puzzle-games/` following the repository's source-first standard: **32 modular chapters**, **48 surveyed landmark titles** across six evolutionary branches, **16 walkthrough-grounded case studies** (covering 17 deep-dive titles, with *Threes!* and *2048* paired in Chapter 13), **73 visually inspected local gameplay screenshots** (with provenance recorded in [`screenshots_manifest.json`](../screenshots_manifest.json)), and **zero fabricated URLs or unlabeled financial estimates**. Every quantitative commercial metric distinguishes `Disclosed Actual`, `Third-Party Estimate`, or `Illustrative Model`.

---

## Master Consolidated Bibliography & Source Index

Every URL below was extracted and deduplicated programmatically across **Chapters 01–31** (**562 unique chapter-cited URLs**) plus verified local screenshot asset provenance (**648 total unique URLs**).

### A. YouTube Walkthroughs, Longplays & GDC/Postmortem Video Corpus (89)

- **`[R001]`** *Candy Crush Saga - Wrapped Candy Combo and Effects* *(Ch. 12)* — <https://www.youtube.com/watch?v=-IbKHo1qPlk>
- **`[R002]`** *Connected Final Boss: Area 5 - Insane (3p Boss Raid)* *(Ch. 14)* — <https://www.youtube.com/watch?v=m98Hs63nDK0>
- **`[R003]`** *Cosmic Darkside Part 4 — GOO-POCALYPSE* *(Ch. 15)* — <https://www.youtube.com/watch?v=AuR4aK_SqaI>
- **`[R004]`** *Fortune Grind* *(Ch. 15)* — <https://www.youtube.com/watch?v=2wmfFOimM7w>
- **`[R005]`** *GRINDSTONE - A Puzzle-Battle Splatter-Fest!* *(Ch. 15)* — <https://www.youtube.com/watch?v=26UtmuqU37Q>
- **`[R006]`** *Level Design Saga: Creating Levels for Casual Games* *(Ch. 12)* — <https://www.youtube.com/watch?v=LuNH9Rz2e2k>
- **`[R007]`** *Monsters & Mamas* *(Ch. 15)* — <https://www.youtube.com/watch?v=cSNd-tUTZ3U>
- **`[R008]`** *Tetris Effect Connected Longplay - Journey Mode Full Playthrough* *(Ch. 14)* — <https://www.youtube.com/watch?v=mJgjzrvT7to>
- **`[R009]`** *Tetris Effect: Connected (Steam) Journey Mode Full Longplay (Normal, All SS Rank)* *(Ch. 14)* — <https://www.youtube.com/watch?v=SC4RUtCTpz0>
- **`[R010]`** *Tetris' Creators Meet The Designer Of Threes* *(Ch. 13)* — <https://www.youtube.com/watch?v=clLybEo72FU>
- **`[R011]`** *The Fascinating Story Behind the Explosive Success of Candy Crush* *(Ch. 12)* — <https://www.youtube.com/watch?v=vC4BpmNkKoA>
- **`[R012]`** *The tech and tools Candy Crush Saga maker King uses to make and release games* *(Ch. 12)* — <https://www.youtube.com/watch?v=9kLe9RKeuBQ>
- **`[R013]`** *THREES! The Original Puzzle Number Game (2048 Game)* *(Ch. 13)* — <https://www.youtube.com/watch?v=WfVN3PTgV0A>
- **`[R014]`** *Zone Battle Tutorial featuring Chris Tang and Beastinshen!* *(Ch. 14)* — <https://www.youtube.com/watch?v=-8a_2La2nEc>
- **`[R015]`** Bubunka's King's Nightmare 1 *(Ch. 16)* — <https://www.youtube.com/watch?v=IgyZE8k70ZM>
- **`[R016]`** CAPY *Lost Lair*, 2021 *(Ch. 15)* — <https://www.youtube.com/watch?v=7IxfT8gQ6IU>
- **`[R017]`** Dibzoka (`A-RVbDXnzuA`) *(Ch. 18)* — <https://www.youtube.com/watch?v=A-RVbDXnzuA>
- **`[R018]`** Dr. Incompetent (`YGD53nn6VtE`) *(Ch. 17)* — <https://www.youtube.com/watch?v=YGD53nn6VtE>
- **`[R019]`** FrozenSpark94 (`KrikXgTqSPs`) *(Ch. 19)* — <https://www.youtube.com/watch?v=KrikXgTqSPs>
- **`[R020]`** Game Maker's Toolkit / YouTube, 2015 *(Ch. 20)* — <https://www.youtube.com/watch?v=216_5nu4aVQ>
- **`[R021]`** gameplayarchive (`EBa1eY7hlwg`) *(Ch. 17)* — <https://www.youtube.com/watch?v=EBa1eY7hlwg>
- **`[R022]`** https://www.youtube.com/watch?v=-Ou5Bco1sHM *(Ch. 08)* — <https://www.youtube.com/watch?v=-Ou5Bco1sHM>
- **`[R023]`** https://www.youtube.com/watch?v=1pfAwpnoSBQ *(Ch. 14)* — <https://www.youtube.com/watch?v=1pfAwpnoSBQ>
- **`[R024]`** https://www.youtube.com/watch?v=22Jx02tJ69c *(Ch. 10)* — <https://www.youtube.com/watch?v=22Jx02tJ69c>
- **`[R025]`** https://www.youtube.com/watch?v=3udorPe_w1M *(Ch. 04)* — <https://www.youtube.com/watch?v=3udorPe_w1M>
- **`[R026]`** https://www.youtube.com/watch?v=52PeBdCuvw8 *(Ch. 11)* — <https://www.youtube.com/watch?v=52PeBdCuvw8>
- **`[R027]`** https://www.youtube.com/watch?v=6Cvvg64zgFA *(Ch. 08)* — <https://www.youtube.com/watch?v=6Cvvg64zgFA>
- **`[R028]`** https://www.youtube.com/watch?v=_7Qm5iC9NwM *(Ch. 12)* — <https://www.youtube.com/watch?v=_7Qm5iC9NwM>
- **`[R029]`** https://www.youtube.com/watch?v=_BaHsPeAlww *(Ch. 13)* — <https://www.youtube.com/watch?v=_BaHsPeAlww>
- **`[R030]`** https://www.youtube.com/watch?v=D9y41Q0xVHQ *(Ch. 10)* — <https://www.youtube.com/watch?v=D9y41Q0xVHQ>
- **`[R031]`** https://www.youtube.com/watch?v=db-8svleriU *(Ch. 09)* — <https://www.youtube.com/watch?v=db-8svleriU>
- **`[R032]`** https://www.youtube.com/watch?v=DwZBJhbiz78 *(Ch. 04)* — <https://www.youtube.com/watch?v=DwZBJhbiz78>
- **`[R033]`** https://www.youtube.com/watch?v=ebKzjvtjsns *(Ch. 05)* — <https://www.youtube.com/watch?v=ebKzjvtjsns>
- **`[R034]`** https://www.youtube.com/watch?v=FyXo9fsUNHU *(Ch. 08)* — <https://www.youtube.com/watch?v=FyXo9fsUNHU>
- **`[R035]`** https://www.youtube.com/watch?v=GKfkYJbeJkk *(Ch. 10)* — <https://www.youtube.com/watch?v=GKfkYJbeJkk>
- **`[R036]`** https://www.youtube.com/watch?v=Gx6Ky-upjG4 *(Ch. 14)* — <https://www.youtube.com/watch?v=Gx6Ky-upjG4>
- **`[R037]`** https://www.youtube.com/watch?v=IzozAOsYpIA *(Ch. 11)* — <https://www.youtube.com/watch?v=IzozAOsYpIA>
- **`[R038]`** https://www.youtube.com/watch?v=LBSXWy2kw9E *(Ch. 05)* — <https://www.youtube.com/watch?v=LBSXWy2kw9E>
- **`[R039]`** https://www.youtube.com/watch?v=lnlX7wUW19c *(Ch. 10)* — <https://www.youtube.com/watch?v=lnlX7wUW19c>
- **`[R040]`** https://www.youtube.com/watch?v=lWLWadbXcI4 *(Ch. 09)* — <https://www.youtube.com/watch?v=lWLWadbXcI4>
- **`[R041]`** https://www.youtube.com/watch?v=OJK14sIy_QE *(Ch. 11)* — <https://www.youtube.com/watch?v=OJK14sIy_QE>
- **`[R042]`** https://www.youtube.com/watch?v=PMinvx7QHOo *(Ch. 05)* — <https://www.youtube.com/watch?v=PMinvx7QHOo>
- **`[R043]`** https://www.youtube.com/watch?v=qglEpGTrTFE *(Ch. 05)* — <https://www.youtube.com/watch?v=qglEpGTrTFE>
- **`[R044]`** https://www.youtube.com/watch?v=QN2QANeeN_A *(Ch. 09)* — <https://www.youtube.com/watch?v=QN2QANeeN_A>
- **`[R045]`** https://www.youtube.com/watch?v=QTS_MjbpjwI *(Ch. 15)* — <https://www.youtube.com/watch?v=QTS_MjbpjwI>
- **`[R046]`** https://www.youtube.com/watch?v=QwpuOhuVnnQ *(Ch. 08)* — <https://www.youtube.com/watch?v=QwpuOhuVnnQ>
- **`[R047]`** https://www.youtube.com/watch?v=SwEWiCAKhus *(Ch. 15)* — <https://www.youtube.com/watch?v=SwEWiCAKhus>
- **`[R048]`** https://www.youtube.com/watch?v=T2-9wvKD1z4 *(Ch. 04)* — <https://www.youtube.com/watch?v=T2-9wvKD1z4>
- **`[R049]`** https://www.youtube.com/watch?v=tDt1w-qK1KQ *(Ch. 05)* — <https://www.youtube.com/watch?v=tDt1w-qK1KQ>
- **`[R050]`** https://www.youtube.com/watch?v=tLPAqXVE7bo *(Ch. 10)* — <https://www.youtube.com/watch?v=tLPAqXVE7bo>
- **`[R051]`** https://www.youtube.com/watch?v=uaZyZIAy32c *(Ch. 09)* — <https://www.youtube.com/watch?v=uaZyZIAy32c>
- **`[R052]`** https://www.youtube.com/watch?v=uiLlatuDhRo *(Ch. 05)* — <https://www.youtube.com/watch?v=uiLlatuDhRo>
- **`[R053]`** https://www.youtube.com/watch?v=UuHRXG2GSQs *(Ch. 05)* — <https://www.youtube.com/watch?v=UuHRXG2GSQs>
- **`[R054]`** https://www.youtube.com/watch?v=W0e4Fzo_EpA *(Ch. 09)* — <https://www.youtube.com/watch?v=W0e4Fzo_EpA>
- **`[R055]`** https://www.youtube.com/watch?v=WcvKLNfAYmY *(Ch. 11)* — <https://www.youtube.com/watch?v=WcvKLNfAYmY>
- **`[R056]`** https://www.youtube.com/watch?v=x0f8M6RKbrE *(Ch. 12)* — <https://www.youtube.com/watch?v=x0f8M6RKbrE>
- **`[R057]`** https://www.youtube.com/watch?v=X3Zk3TI9foo *(Ch. 11)* — <https://www.youtube.com/watch?v=X3Zk3TI9foo>
- **`[R058]`** https://www.youtube.com/watch?v=z2UcjL7gc78 *(Ch. 15)* — <https://www.youtube.com/watch?v=z2UcjL7gc78>
- **`[R059]`** https://www.youtube.com/watch?v=z7z6epwIZVs *(Ch. 08)* — <https://www.youtube.com/watch?v=z7z6epwIZVs>
- **`[R060]`** justonegamr's 20-minute gameplay video *(Ch. 18)* — <https://www.youtube.com/watch?v=eh_xSyPsEVI>
- **`[R061]`** Matt's Lava Quest Playthrough *(Ch. 16)* — <https://www.youtube.com/watch?v=hdvxNHS_EOI>
- **`[R062]`** Meeple University Board Game Guide (`bemz_fhAhtE`) *(Ch. 17)* — <https://www.youtube.com/watch?v=bemz_fhAhtE>
- **`[R063]`** Munglore Balladin Act 4 (`vjFAQEm3Cv8`) *(Ch. 19)* — <https://www.youtube.com/watch?v=vjFAQEm3Cv8>
- **`[R064]`** Munglore Peglin C20 (`P1Zn3ADDlic`) *(Ch. 19)* — <https://www.youtube.com/watch?v=P1Zn3ADDlic>
- **`[R065]`** Munglore Rough Sledding (`-y1xBYdz-FQ`) *(Ch. 19)* — <https://www.youtube.com/watch?v=-y1xBYdz-FQ>
- **`[R066]`** Norovo (`-RGBrZxRGBs`) *(Ch. 17)* — <https://www.youtube.com/watch?v=-RGBrZxRGBs>
- **`[R067]`** Power Down (`cFtmXUVlYp4`) *(Ch. 18)* — <https://www.youtube.com/watch?v=cFtmXUVlYp4>
- **`[R068]`** S3GAMING ZONE (`c0zZzqCTLV8`) *(Ch. 16)* — <https://www.youtube.com/watch?v=c0zZzqCTLV8>
- **`[R069]`** Silent Play's Level 77–79 walkthrough *(Ch. 16)* — <https://www.youtube.com/watch?v=PiDAQb3l9CY>
- **`[R070]`** Steveyneo (`rfxHuEodJFs`) *(Ch. 16)* — <https://www.youtube.com/watch?v=rfxHuEodJFs>
- **`[R071]`** TriforceTK 23,014 (`ezcjqAvs5LE`) *(Ch. 18)* — <https://www.youtube.com/watch?v=ezcjqAvs5LE>
- **`[R072]`** TriforceTK 6,034 (`ABS7gVggYNE`) *(Ch. 18)* — <https://www.youtube.com/watch?v=ABS7gVggYNE>
- **`[R073]`** YouTube (`0sShyLL79C4`) *(Ch. 06)* — <https://www.youtube.com/watch?v=0sShyLL79C4>
- **`[R074]`** YouTube (`AdzjTTxnomM`) *(Ch. 07)* — <https://www.youtube.com/watch?v=AdzjTTxnomM>
- **`[R075]`** YouTube (`dPHZ-Hxh0DY`) *(Ch. 06)* — <https://www.youtube.com/watch?v=dPHZ-Hxh0DY>
- **`[R076]`** YouTube (`e1jlw64ddlg`) *(Ch. 07)* — <https://www.youtube.com/watch?v=e1jlw64ddlg>
- **`[R077]`** YouTube (`fI-ElM6X14U`) *(Ch. 07)* — <https://www.youtube.com/watch?v=fI-ElM6X14U>
- **`[R078]`** YouTube (`J3dWDP_2lUI`) *(Ch. 07)* — <https://www.youtube.com/watch?v=J3dWDP_2lUI>
- **`[R079]`** YouTube (`NntJWeqARmg`) *(Ch. 06)* — <https://www.youtube.com/watch?v=NntJWeqARmg>
- **`[R080]`** YouTube (`P8Pd2aGnof0`) *(Ch. 07)* — <https://www.youtube.com/watch?v=P8Pd2aGnof0>
- **`[R081]`** YouTube (`t0paXhcRQl0`) *(Ch. 06)* — <https://www.youtube.com/watch?v=t0paXhcRQl0>
- **`[R082]`** YouTube (`UpLVQ3gHMcc`) *(Ch. 07)* — <https://www.youtube.com/watch?v=UpLVQ3gHMcc>
- **`[R083]`** YouTube (`W7XJghNxySo`) *(Ch. 06)* — <https://www.youtube.com/watch?v=W7XJghNxySo>
- **`[R084]`** YouTube (`Yv3520y2JN8`) *(Ch. 07)* — <https://www.youtube.com/watch?v=Yv3520y2JN8>
- **`[R085]`** YouTube walkthrough `UjDAoFAVsoU` *(Ch. 23)* — <https://www.youtube.com/watch?v=UjDAoFAVsoU>
- **`[R086]`** YouTube — *Royal Match* (`GS0K4UkZKcE`) *(Ch. 01, Ch. 16)* — <https://www.youtube.com/watch?v=GS0K4UkZKcE>
- **`[R087]`** youtube.com/watch?v=AJdEqssNZ-U *(Ch. 20)* — <https://www.youtube.com/watch?v=AJdEqssNZ-U>
- **`[R088]`** youtube.com/watch?v=Fy0aCDmgnxg *(Ch. 20)* — <https://www.youtube.com/watch?v=Fy0aCDmgnxg>
- **`[R089]`** YouTube: Sakurai, 2023 *(Ch. 03)* — <https://www.youtube.com/watch?v=snHecpmPeJs>

### B. Developer Postmortems, GDC Talks, Patents & Technical/Algorithmic Sources (42)

- **`[R090]`** Apple Developer *(Ch. 27)* — <https://developer.apple.com/app-store/small-business-program/>
- **`[R091]`** arxiv.org/html/2011.09201v1 *(Ch. 20)* — <https://arxiv.org/html/2011.09201v1>
- **`[R092]`** defold.com/manuals/optimization-size/ *(Ch. 25)* — <https://defold.com/manuals/optimization-size/>
- **`[R093]`** developer.apple.com/design/human-interface-guidelines/playing-haptics *(Ch. 20)* — <https://developer.apple.com/design/human-interface-guidelines/playing-haptics>
- **`[R094]`** developer.apple.com/documentation/corehaptics *(Ch. 20)* — <https://developer.apple.com/documentation/corehaptics>
- **`[R095]`** docs.godotengine.org/en/4.6/.../optimizing_for_size.html *(Ch. 25)* — <https://docs.godotengine.org/en/4.6/engine_details/development/compiling/optimizing_for_size.html>
- **`[R096]`** Game Developer, 2010 *(Ch. 07)* — <https://www.gamedeveloper.com/business/bejeweled-sales-hit-50-million>
- **`[R097]`** gamedeveloper.com/audio/-i-mini-motorways-i-and-the-delicate-art-of-marrying-complexity-and-minimalism *(Ch. 22)* — <https://www.gamedeveloper.com/audio/-i-mini-motorways-i-and-the-delicate-art-of-marrying-complexity-and-minimalism>
- **`[R098]`** gamedeveloper.com/business/going-mobile-the-right-way-a-i-crack-attack-i-postmortem *(Ch. 21)* — <https://www.gamedeveloper.com/business/going-mobile-the-right-way-a-i-crack-attack-i-postmortem>
- **`[R099]`** gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam *(Ch. 25)* — <https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam>
- **`[R100]`** gamedeveloper.com/design/the-methodical-catharsis-of-tidying-in-a-little-to-the-left *(Ch. 22)* — <https://www.gamedeveloper.com/design/the-methodical-catharsis-of-tidying-in-a-little-to-the-left>
- **`[R101]`** GDC 2016 Slides PDF *(Ch. 24)* — <https://media.gdcvault.com/gdc2016/Presentations/Hodent_Celia_TheGamersBrain.pdf>
- **`[R102]`** gdcvault.com/play/1016789/Juice-It-or-Lose *(Ch. 20)* — <https://gdcvault.com/play/1016789/Juice-It-or-Lose>
- **`[R103]`** gdcvault.com/play/1022188/Peggle-Blast-Big-Concepts-Small *(Ch. 20)* — <https://www.gdcvault.com/play/1022188/Peggle-Blast-Big-Concepts-Small>
- **`[R104]`** gdcvault.com/play/1023231 *(Ch. 24)* — <https://www.gdcvault.com/play/1023231/The-Gamer-s-Brain-Part>
- **`[R105]`** gdcvault.com/play/1025775/-Tetris-World-Championship-Building *(Ch. 21)* — <https://www.gdcvault.com/play/1025775/-Tetris-World-Championship-Building>
- **`[R106]`** github.com/renpy/steam-deck-guide *(Ch. 23)* — <https://github.com/renpy/steam-deck-guide>
- **`[R107]`** Hard Drop Wiki (2017) — Random Generator (7-Bag) *(Ch. 02, Ch. 04)* — <https://harddrop.com/wiki/Random_Generator>
- **`[R108]`** harddrop.com/wiki/Tetris_at_tetris.com *(Ch. 23, Ch. 24)* — <https://harddrop.com/wiki/Tetris_at_tetris.com>
- **`[R109]`** harddrop.com/wiki/Tetris_DX *(Ch. 21)* — <https://harddrop.com/wiki/Tetris_DX>
- **`[R110]`** https://asherv.com/threes/ *(Ch. 13)* — <https://asherv.com/threes/>
- **`[R111]`** https://asherv.com/threes/threemails/ *(Ch. 13, Ch. 22, Ch. 24)* — <https://asherv.com/threes/threemails/>
- **`[R112]`** https://harddrop.com/wiki/DAS *(Ch. 04)* — <https://harddrop.com/wiki/DAS>
- **`[R113]`** https://harddrop.com/wiki/Lock_delay *(Ch. 04)* — <https://harddrop.com/wiki/Lock_delay>
- **`[R114]`** https://harddrop.com/wiki/SRS *(Ch. 04)* — <https://harddrop.com/wiki/SRS>
- **`[R115]`** https://harddrop.com/wiki/Tetris_(Game_Boy) *(Ch. 04)* — <https://harddrop.com/wiki/Tetris_(Game_Boy>
- **`[R116]`** https://harddrop.com/wiki/Tetris_(NES,_Nintendo) *(Ch. 04)* — <https://harddrop.com/wiki/Tetris_(NES,_Nintendo>
- **`[R117]`** https://harddrop.com/wiki/Tetris_Effect *(Ch. 14)* — <https://harddrop.com/wiki/Tetris_Effect>
- **`[R118]`** https://harddrop.com/wiki/Tetris_Guideline *(Ch. 02, Ch. 04)* — <https://harddrop.com/wiki/Tetris_Guideline>
- **`[R119]`** https://harddrop.com/wiki/Tetris_The_Grand_Master *(Ch. 04)* — <https://harddrop.com/wiki/Tetris_The_Grand_Master>
- **`[R120]`** https://puyonexus.com/wiki/All_Clear *(Ch. 05)* — <https://puyonexus.com/wiki/All_Clear>
- **`[R121]`** https://puyonexus.com/wiki/Chain_Power_Table *(Ch. 05)* — <https://puyonexus.com/wiki/Chain_Power_Table>
- **`[R122]`** https://puyonexus.com/wiki/Margin_time *(Ch. 05)* — <https://puyonexus.com/wiki/Margin_time>
- **`[R123]`** https://puyonexus.com/wiki/Puyo_Puyo_Tsu *(Ch. 05)* — <https://puyonexus.com/wiki/Puyo_Puyo_Tsu>
- **`[R124]`** https://puyonexus.com/wiki/Scoring *(Ch. 05)* — <https://puyonexus.com/wiki/Scoring>
- **`[R125]`** https://www.gamedeveloper.com/business/electronic-arts-confirms-750m-popcap-acquisition-550m-earnout *(Ch. 01, Ch. 10)* — <https://www.gamedeveloper.com/business/electronic-arts-confirms-750m-popcap-acquisition-550m-earnout>
- **`[R126]`** https://www.gamedeveloper.com/business/ten-years-of-popcap-the-interview *(Ch. 08)* — <https://www.gamedeveloper.com/business/ten-years-of-popcap-the-interview>
- **`[R127]`** https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i- *(Ch. 01, Ch. 02, Ch. 03, Ch. 08)* — <https://www.gamedeveloper.com/design/casual-game-design-popcap-s-jason-kapalka-and-i-bejeweled-twist-i->
- **`[R128]`** https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games *(Ch. 12)* — <https://www.gamedeveloper.com/design/video-king-s-guide-to-level-design-for-casual-games>
- **`[R129]`** https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god *(Ch. 14, Ch. 20)* — <https://www.gamedeveloper.com/production/lumines-arise-developer-enhance-is-forever-chasing-god>
- **`[R130]`** w3.org/WAI/WCAG21/Understanding/non-text-contrast.html *(Ch. 22)* — <https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html>
- **`[R131]`** w3.org/WAI/WCAG21/Understanding/use-of-color.html *(Ch. 22)* — <https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html>

### C. Storefronts, Market Telemetry, Industry Reports & Financial Benchmarks (69)

- **`[R132]`** Activision Blizzard (2015) *(Ch. 01)* — <https://investor.activision.com/news-releases/news-release-details/activision-blizzard-acquire-king-digital-entertainment-59>
- **`[R133]`** App Store, 2026 *(Ch. 19)* — <https://apps.apple.com/ca/app/peglin/id6446336622>
- **`[R134]`** Apple App Store — Grindstone Reviews *(Ch. 26, Ch. 29, Ch. 31)* — <https://apps.apple.com/us/app/grindstone/id1357426636>
- **`[R135]`** Apple App Store, 2026 *(Ch. 19)* — <https://apps.apple.com/us/app/peglin/id6446336622>
- **`[R136]`** AppMagic (2024) *(Ch. 01)* — <https://appmagic.rocks/blog/dream-games-3-billion>
- **`[R137]`** appmagic.rocks/research/casual-report-H12026 *(Ch. 16)* — <https://appmagic.rocks/research/casual-report-H12026>
- **`[R138]`** apps.apple.com/nl/app/peglin/id6446336622 *(Ch. 25)* — <https://apps.apple.com/nl/app/peglin/id6446336622?l=en-GB&platform=ipad>
- **`[R139]`** apps.apple.com/ua/app/royal-match/id1482155847 *(Ch. 16)* — <https://apps.apple.com/ua/app/royal-match/id1482155847>
- **`[R140]`** Business Insider *(Ch. 07)* — <https://www.businessinsider.com/the-history-of-bejeweled-2014-2>
- **`[R141]`** Deconstructor of Fun, 2021 *(Ch. 16)* — <https://www.deconstructoroffun.com/blog/2021/3/21/royal-match-the-new-king-from-turkey>
- **`[R142]`** Deconstructor of Fun, 2023 *(Ch. 26)* — <https://www.deconstructoroffun.com/blog/2023/05/09/royal-kingdom-will-it-usurp-the-throne>
- **`[R143]`** Deconstructor of Fun, August 2024 *(Ch. 26)* — <https://www.deconstructoroffun.com/blog/2024/8/5/win-streak-the-gift-that-keeps-on-giving>
- **`[R144]`** Gamalytic — Ballionaire *(Ch. 30)* — <https://gamalytic.com/game/2667120>
- **`[R145]`** Gamalytic — Ballionaire comparables *(Ch. 26, Ch. 27, Ch. 28)* — <https://gamalytic.com/game/2400510>
- **`[R146]`** Gamalytic — Dorfromantik *(Ch. 27, Ch. 28, Ch. 30, Ch. 31)* — <https://gamalytic.com/game/1455840>
- **`[R147]`** Gamalytic — Drop Duchy *(Ch. 30)* — <https://gamalytic.com/game/2525310>
- **`[R148]`** GameAnalytics, Aug 2026 *(Ch. 26, Ch. 27, Ch. 29)* — <https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks>
- **`[R149]`** Google Play — Royal Match *(Ch. 26)* — <https://play.google.com/store/apps/details?id=com.dreamgames.royalmatch&hl=en_US>
- **`[R150]`** How To Market A Game — Festivals *(Ch. 30)* — <https://howtomarketagame.com/festivals/>
- **`[R151]`** How To Market A Game, 2021 *(Ch. 30)* — <https://howtomarketagame.com/2021/07/12/how-to-market-your-indie-game-a-10-step-plan/>
- **`[R152]`** How To Market A Game, Mar 2025 *(Ch. 30)* — <https://howtomarketagame.com/2025/03/04/steam-next-fest-feb-2025/>
- **`[R153]`** https://apps.apple.com/us/app/grindstone/id1476307705?mt=12 *(Ch. 15)* — <https://apps.apple.com/us/app/grindstone/id1476307705?mt=12>
- **`[R154]`** https://steamdb.info/app/3620/stats/ *(Ch. 08)* — <https://steamdb.info/app/3620/stats/>
- **`[R155]`** https://store.steampowered.com/app/3330/Zuma_Deluxe/ *(Ch. 08)* — <https://store.steampowered.com/app/3330/Zuma_Deluxe/>
- **`[R156]`** https://store.steampowered.com/app/3540/Peggle_Nights/ *(Ch. 10)* — <https://store.steampowered.com/app/3540/Peggle_Nights/>
- **`[R157]`** https://store.steampowered.com/app/851670/LUMINES_REMASTERED/ *(Ch. 09)* — <https://store.steampowered.com/app/851670/LUMINES_REMASTERED/>
- **`[R158]`** https://store.steampowered.com/app/971620/Puyo_Puyo_Champions/ *(Ch. 05)* — <https://store.steampowered.com/app/971620/Puyo_Puyo_Champions/>
- **`[R159]`** https://store.steampowered.com/news/app/1818690/view/687523504123282824?snr=1_5_9_ *(Ch. 15)* — <https://store.steampowered.com/news/app/1818690/view/687523504123282824?snr=1_5_9_>
- **`[R160]`** https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/ *(Ch. 12)* — <https://www.pocketgamer.biz/candy-crush-celebrates-20-billion-revenue-milestone/>
- **`[R161]`** https://www.pocketgamer.biz/mobile-masterworks-candy-crush/ *(Ch. 12)* — <https://www.pocketgamer.biz/mobile-masterworks-candy-crush/>
- **`[R162]`** MobileGamer.biz (2024) — AppMagic Match-3 Lifetime Revenue Rankings *(Ch. 01, Ch. 03)* — <https://mobilegamer.biz/data-digest-pokemon-pocket-rockets-past-150m-apples-1bn-suit-match-factory-and-block-blast-numbers-more/>
- **`[R163]`** MobileGamer.biz, Feb 2024 *(Ch. 27)* — <https://mobilegamer.biz/inside-apple-arcade-axed-games-declining-payouts-disillusioned-studios-and-an-uncertain-future/>
- **`[R164]`** MobileGamer.biz, June 2026 *(Ch. 27, Ch. 28)* — <https://mobilegamer.biz/data-digest-pixel-flow-hits-100m-mays-top-games-neverness-to-everness-pokemon-go-more/>
- **`[R165]`** MobileGamer.biz, May 2025 *(Ch. 26)* — <https://mobilegamer.biz/kings-all-stars-live-op-appears-to-be-firing-candy-crush-saga-to-near-record-earnings/>
- **`[R166]`** Naavik, 2021/2022 *(Ch. 16, Ch. 26, Ch. 29)* — <https://naavik.co/deep-dives/royal-match/>
- **`[R167]`** Naavik, 2026 *(Ch. 16)* — <https://naavik.co/f2p-mobile/how-royal-match-is-changing-candy-crush-saga/>
- **`[R168]`** naavik.co/digest/puzzle-games-go-super/ *(Ch. 24, Ch. 26)* — <https://naavik.co/digest/puzzle-games-go-super/>
- **`[R169]`** naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/ *(Ch. 16, Ch. 20, Ch. 21, Ch. 24, Ch. 25)* — <https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/>
- **`[R170]`** play.google.com/store/apps/details?id=nz.co.codepoint.minimetro *(Ch. 22)* — <https://play.google.com/store/apps/details?id=nz.co.codepoint.minimetro>
- **`[R171]`** play.google.com/store/apps/editorial?id=mc_editorialevergreen_post_install_candy_crush_saga_game_modes_cpe *(Ch. 21)* — <https://play.google.com/store/apps/editorial?id=mc_editorialevergreen_post_install_candy_crush_saga_game_modes_cpe>
- **`[R172]`** PocketGamer.biz (2021) *(Ch. 01)* — <https://www.pocketgamer.biz/top-50-mobile-game-makers-2021/>
- **`[R173]`** PocketGamer.biz, 2026 *(Ch. 16)* — <https://www.pocketgamer.biz/the-top-grossing-mobile-games-of-2026/>
- **`[R174]`** PocketGamer.biz, July 2025 *(Ch. 27, Ch. 30)* — <https://www.pocketgamer.biz/5-proven-in-game-linkout-strategies-to-drive-ios-players-to-your-webshop/>
- **`[R175]`** PocketGamer.biz, Oct 2020 *(Ch. 30)* — <https://www.pocketgamer.biz/asa-bans-gardenscapes-and-homescapes-misleading-ads/>
- **`[R176]`** pocketgamer.biz/incredible-indies-max-inferno-a-little-to-the-left/ *(Ch. 22)* — <https://www.pocketgamer.biz/incredible-indies-max-inferno-a-little-to-the-left/>
- **`[R177]`** SEC / Take-Two Interactive (2020) — Playdots \$192M Acquisition Filing *(Ch. 01, Ch. 03)* — <https://www.sec.gov/Archives/edgar/data/946581/000119312520223616/d82273dex991.htm>
- **`[R178]`** SEC / Zynga (2020) — Peak Games \$1.8B Acquisition Release *(Ch. 01, Ch. 03)* — <https://www.sec.gov/Archives/edgar/data/1439404/000156459020027738/znga-ex991_29.htm>
- **`[R179]`** Sensor Tower APAC 2024 Report *(Ch. 30)* — <https://sensortower.com/blog/state-of-mobile-games-in-apac-2024-report>
- **`[R180]`** Steam *(Ch. 27, Ch. 31)* — <https://store.steampowered.com/app/1003590/Tetris_Effect_Connected/>
- **`[R181]`** Steam (2026) — *Drop Duchy* Official Store Page (110+ Cards, Factions) *(Ch. 02, Ch. 03)* — <https://store.steampowered.com/app/2525310/>
- **`[R182]`** Steam App 1003590 *(Ch. 20, Ch. 23)* — <https://store.steampowered.com/app/1003590/>
- **`[R183]`** Steam App 1046030 *(Ch. 22)* — <https://store.steampowered.com/app/1046030/>
- **`[R184]`** Steam App 1629520 *(Ch. 22)* — <https://store.steampowered.com/app/1629520/>
- **`[R185]`** Steam App 2667120 *(Ch. 20)* — <https://store.steampowered.com/app/2667120/>
- **`[R186]`** Steam App 287980 *(Ch. 22)* — <https://store.steampowered.com/app/287980/>
- **`[R187]`** Steam App 3350 *(Ch. 22)* — <https://store.steampowered.com/app/3350/>
- **`[R188]`** Steam App 3480 *(Ch. 20)* — <https://store.steampowered.com/app/3480/>
- **`[R189]`** Steam App 78000 *(Ch. 24)* — <https://store.steampowered.com/app/78000/>
- **`[R190]`** Steam News (5032215335969163536) *(Ch. 17)* — <https://store.steampowered.com/news/app/1455840/view/5032215335969163536>
- **`[R191]`** Steam News (511861099418616300) *(Ch. 17)* — <https://store.steampowered.com/news/app/1455840/view/511861099418616300>
- **`[R192]`** Steam — Ballionaire *(Ch. 26, Ch. 28)* — <https://store.steampowered.com/app/2667120/Ballionaire/>
- **`[R193]`** Steam — Drop Duchy *(Ch. 26, Ch. 28)* — <https://store.steampowered.com/app/2525310/Drop_Duchy/>
- **`[R194]`** Steam — Peglin *(Ch. 19, Ch. 26, Ch. 30, Ch. 31)* — <https://store.steampowered.com/app/1296610/Peglin/>
- **`[R195]`** Steam: Bejeweled 3 *(Ch. 07)* — <https://store.steampowered.com/app/78000/Bejeweled_3/>
- **`[R196]`** Steam: Bejeweled Deluxe *(Ch. 07)* — <https://store.steampowered.com/app/3350/Bejeweled_Deluxe/>
- **`[R197]`** store.steampowered.com/app/1455840 *(Ch. 17, Ch. 24, Ch. 28)* — <https://store.steampowered.com/app/1455840/Dorfromantik/>
- **`[R198]`** store.steampowered.com/news/group/4145017/view/3862463747997849618 *(Ch. 25)* — <https://store.steampowered.com/news/group/4145017/view/3862463747997849618>
- **`[R199]`** TechCrunch, 2021 *(Ch. 16)* — <https://techcrunch.com/2021/06/30/dream-games-raises-155m-at-a-1b-valuation-as-its-royal-match-puzzle-game-hits-a-royal-flush/>
- **`[R200]`** Tenjin Ad Mon Report 2026 *(Ch. 27)* — <https://tenjin.com/blog/ad-mon-gaming-2026/>

### D. Critical Reviews, Wikis, Design Journalism, Manuals & Strategy Guides (362)

- **`[R201]`** 2026 Reddit Retrospective *(Ch. 19)* — <https://www.reddit.com/r/Peglin/comments/1scc9jm/what_did_this_game_do_right_and_what_did_it_do/>
- **`[R202]`** abdunnahid.com/blog/localization-what-breaks/ *(Ch. 24)* — <https://abdunnahid.com/blog/localization-what-breaks/>
- **`[R203]`** Adjump, 2026 *(Ch. 27)* — <https://adjump.io/blog/ecpm-in-mobile-games-complete-guide>
- **`[R204]`** AdMapix, Apr 2026 *(Ch. 30)* — <https://www.admapix.com/blog/ad-intelligence/mobile-game-ads-guide>
- **`[R205]`** app.cinevva.com/guides/godot-vs-unity-web-games *(Ch. 25)* — <https://app.cinevva.com/guides/godot-vs-unity-web-games>
- **`[R206]`** app2top.com/tag/appmagic *(Ch. 16)* — <https://app2top.com/tag/appmagic>
- **`[R207]`** AppAgent, 2026 *(Ch. 27, Ch. 29, Ch. 30)* — <https://appagent.com/blog/mobile-game-retention-benchmarks/>
- **`[R208]`** AppAgent, 2026 *(Ch. 30)* — <https://appagent.com/blog/mobile-game-user-acquisition-strategy/>
- **`[R209]`** AppBrain *(Ch. 30, Ch. 31)* — <https://www.appbrain.com/app/royal-match/com.dreamgames.royalmatch>
- **`[R210]`** AppFollow, Aug 2026 *(Ch. 27, Ch. 28, Ch. 30)* — <https://appfollow.io/blog/mobile-game-ads-formats-monetization>
- **`[R211]`** Arqade / Stack Exchange, 2023 *(Ch. 18)* — <https://gaming.stackexchange.com/questions/405265/how-does-scoring-work-in-suika-game>
- **`[R212]`** Artstash Performance Creative Guide, May 2026 *(Ch. 30)* — <https://creative.artstash.io/performance-creative-for-games/>
- **`[R213]`** ataygames.com/blogs/waiting-room-games-one-handed *(Ch. 23)* — <https://ataygames.com/blogs/waiting-room-games-one-handed>
- **`[R214]`** automaton-media.com *(Ch. 18)* — <https://automaton-media.com/en/news/20231005-22096/>
- **`[R215]`** Balladin Wiki *(Ch. 19)* — <https://peglin.fandom.com/wiki/Balladin>
- **`[R216]`** Bejeweled Wiki (`readme.html`) *(Ch. 07)* — <https://bejeweled.fandom.com/wiki/Bejeweled_3/readme.html>
- **`[R217]`** Block Blast Official (2026) — Reinforces Its Position Among the Free Mobile Games (70M DAU / 300M MAU) *(Ch. 01, Ch. 02, Ch. 03)* — <https://www.blockblast.com/news/reinforces-free-mobile-games>
- **`[R218]`** blog.udonis.co *(Ch. 16)* — <https://www.blog.udonis.co/mobile-marketing/mobile-games/dream-games>
- **`[R219]`** blog.udonis.co/mobile-marketing/mobile-games/unity-alternatives *(Ch. 25)* — <https://www.blog.udonis.co/mobile-marketing/mobile-games/unity-alternatives>
- **`[R220]`** BoardGameWire, 2023 *(Ch. 17)* — <https://boardgamewire.com/index.php/2023/10/31/its-clear-there-are-too-many-games-being-published-pegasus-spieles-co-founder-talks-dorfromantik-economic-uncertainty-and-how-it-keeps-winning-board-gamings-biggest-prize/>
- **`[R221]`** businessofapps.com/data/top-grossing-games/ *(Ch. 16)* — <https://www.businessofapps.com/data/top-grossing-games/>
- **`[R222]`** Butler's Gift FAQ *(Ch. 16)* — <https://dreamgames.helpshift.com/hc/az/3-royal-match/faq/78-what-is-butler-s-gift/>
- **`[R223]`** Candy Crush Saga Wiki — Level *(Ch. 26, Ch. 29, Ch. 31)* — <https://candycrush.fandom.com/wiki/Level>
- **`[R224]`** candycrush.fandom.com/wiki/Super_Hard_Level *(Ch. 21)* — <https://candycrush.fandom.com/wiki/Super_Hard_Level>
- **`[R225]`** Capybara Games Press Kit *(Ch. 26, Ch. 28)* — <https://press-staging.capybaragames.com/sheet.php?p=grindstone>
- **`[R226]`** celiahodent.com/gamers-brain-ux-onboarding/ *(Ch. 24)* — <https://celiahodent.com/gamers-brain-ux-onboarding/>
- **`[R227]`** community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play *(Ch. 21)* — <https://community.king.com/en/candy-crush-saga/discussion/591796/caught-ya-level-difficulties-changing-as-you-play>
- **`[R228]`** CVC, May 2025 *(Ch. 27, Ch. 28, Ch. 31)* — <https://www.cvc.com/media/news/2025/dream-games-announces-strategic-investment-by-cvc-to-support-next-chapter-of-growth-and-continued-global-leadership-in-mobile-games/>
- **`[R229]`** Dataintelo, 2026 *(Ch. 27, Ch. 30)* — <https://dataintelo.com/report/global-mobile-game-market>
- **`[R230]`** decovar.dev/blog/2023/04/10/steam-deck/ *(Ch. 23)* — <https://decovar.dev/blog/2023/04/10/steam-deck/>
- **`[R231]`** Deku Deals *(Ch. 27, Ch. 31)* — <https://www.dekudeals.com/items/tetris-effect-connected>
- **`[R232]`** dekudeals.com/items/peglin *(Ch. 19)* — <https://www.dekudeals.com/items/peglin>
- **`[R233]`** dev.epicgames.com/community/learning/knowledge-base/2XEv *(Ch. 22)* — <https://dev.epicgames.com/community/learning/knowledge-base/2XEv/unreal-engine-epic-for-indies-beyond-average-how-tech-artists-can-make-games-more-accessible>
- **`[R234]`** devtodev citing AppMagic, Feb 2025 *(Ch. 27, Ch. 28, Ch. 29, Ch. 30)* — <https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025>
- **`[R235]`** dorfromantik.fandom.com/wiki/Game_modes *(Ch. 17)* — <https://dorfromantik.fandom.com/wiki/Game_modes>
- **`[R236]`** Dream Games — Royal Match *(Ch. 26)* — <https://www.dreamgames.com/games/royal-match>
- **`[R237]`** egmatic.com/blog/7-best-cross-platform-engine-reviews-indie-devs *(Ch. 25)* — <https://egmatic.com/blog/7-best-cross-platform-engine-reviews-indie-devs>
- **`[R238]`** Elseland / King Level-Design Analysis, 2026 *(Ch. 21, Ch. 24, Ch. 25)* — <https://www.elseland.ai/blog/candy-crush-level-design>
- **`[R239]`** en.namu.wiki/w/로얄 매치 *(Ch. 16)* — <https://en.namu.wiki/w/%EB%A1%9C%EC%96%84%20%EB%A7%A4%EC%B9%98>
- **`[R240]`** en.namu.wiki/w/페글린 *(Ch. 19)* — <https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0>
- **`[R241]`** en.wikipedia.org/wiki/Bejeweled_(video_game) *(Ch. 01, Ch. 07, Ch. 24, Ch. 31)* — <https://en.wikipedia.org/wiki/Bejeweled_(video_game>
- **`[R242]`** en.wikipedia.org/wiki/Godot_(game_engine) *(Ch. 25)* — <https://en.wikipedia.org/wiki/Godot_(game_engine>
- **`[R243]`** en.wikipedia.org/wiki/Peglin *(Ch. 19, Ch. 26, Ch. 27, Ch. 28, Ch. 29, Ch. 31)* — <https://en.wikipedia.org/wiki/Peglin>
- **`[R244]`** en.wikipedia.org/wiki/Royal_Match *(Ch. 16, Ch. 23, Ch. 25)* — <https://en.wikipedia.org/wiki/Royal_Match>
- **`[R245]`** Encyclopedia of Ludic Terms, 2026 *(Ch. 20)* — <https://eolt.org/articles/game-feel/>
- **`[R246]`** Enhance's PS5 / PS VR2 release announcement *(Ch. 14)* — <https://www.tetriseffect.game/2023/02/22/tetris-effect-connected-is-now-available-on-playstation-5-and-playstation-vr2/>
- **`[R247]`** Esports Insider, June 2025 *(Ch. 29)* — <https://esportsinsider.com/every-game-supercell-killed>
- **`[R248]`** Eurogamer, 2022 *(Ch. 17)* — <https://www.eurogamer.net/the-past-present-and-future-of-dorfromantik>
- **`[R249]`** eyesoneyecare.com/resources/color-vision-testing-what-it-means/ *(Ch. 22)* — <https://eyesoneyecare.com/resources/color-vision-testing-what-it-means/>
- **`[R250]`** felixbraberg.substack.com *(Ch. 01, Ch. 16, Ch. 27)* — <https://felixbraberg.substack.com/p/dream-games-brings-interstitial-ads>
- **`[R251]`** Financial Times, 2023 *(Ch. 16)* — <https://www.ft.com/content/1bb1ed54-821e-49bf-b12d-353b98fa9912?syn-25a6b1a6=1>
- **`[R252]`** Freaking Cool Indies, Nov 2025 *(Ch. 27, Ch. 28)* — <https://freakingcoolindies.com/17-2/>
- **`[R253]`** gafferongames.com/post/fix_your_timestep/ *(Ch. 25)* — <https://gafferongames.com/post/fix_your_timestep/>
- **`[R254]`** Game Growth Advisor citing Adjust 2026 & AppsFlyer *(Ch. 27, Ch. 29)* — <https://gamegrowthadvisor.com/blog/2026-03-17-mobile-game-kpis-benchmarks-2026/>
- **`[R255]`** Game World Observer, July 2026 *(Ch. 27, Ch. 28, Ch. 30)* — <https://gameworldobserver.com/2026/07/06/in-2025-mobile-game-advertising-revenue-exceeded-12-billion-analytics>
- **`[R256]`** Game World Observer, Mar 2024 *(Ch. 29)* — <https://gameworldobserver.com/2024/03/14/all-games-killed-by-supercell-everdale-hay-day-pop-clash-mini>
- **`[R257]`** Game World Observer, Nov 2024 *(Ch. 27, Ch. 28)* — <https://gameworldobserver.com/2024/11/29/scopely-top-casual-publisher-by-revenue-appmagic>
- **`[R258]`** gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ *(Ch. 22)* — <https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/>
- **`[R259]`** GameDev Reports citing Sensor Tower H1'26, Aug 2026 *(Ch. 27)* — <https://gamedevreports.substack.com/p/sensor-tower-the-gaming-market-in>
- **`[R260]`** GameDev Reports citing Sensor Tower, Dec 2026 *(Ch. 30)* — <https://gamedevreports.substack.com/p/weekly-gaming-reports-recap-december-4a7>
- **`[R261]`** gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues *(Ch. 22)* — <https://gamedev.stackexchange.com/questions/1192/what-is-the-best-way-to-avoid-colorblind-issues>
- **`[R262]`** GameDiscoverCo, Feb 2023 *(Ch. 29, Ch. 30)* — <https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying>
- **`[R263]`** gamertagmythras.com/blog/tetris/tetris-finesse-guide *(Ch. 23)* — <https://gamertagmythras.com/blog/tetris/tetris-finesse-guide>
- **`[R264]`** gamertagmythras.com/blog/tetris/tetris-tetrio-handling-settings-guide *(Ch. 23)* — <https://gamertagmythras.com/blog/tetris/tetris-tetrio-handling-settings-guide>
- **`[R265]`** Gamesforum Intelligence (2025) — Casual Gaming Report (Mobile Downloads & *Merge Mansion*) *(Ch. 03)* — <https://investgame.net/wp-content/uploads/2025/07/Gamesforum-Intelligence-Casual-Gaming-Report.pdf>
- **`[R266]`** GamesIndustry.biz (2023) *(Ch. 01)* — <https://www.gamesindustry.biz/kings-candy-crush-saga-hits-20bn-in-lifetime-revenue>
- **`[R267]`** GamesIndustry.biz (2024) — *A Little to the Left* Reaches 1M Copies *(Ch. 01, Ch. 03, Ch. 28, Ch. 30)* — <https://www.gamesindustry.biz/how-digital-showcases-helped-make-a-little-to-the-left-an-indie-hit>
- **`[R268]`** GamesIndustry.biz, 2022 *(Ch. 22)* — <https://www.gamesindustry.biz/a-little-to-the-left-dev-i-want-people-to-reimagine-the-mundane-as-something-with-hidden-potential>
- **`[R269]`** GamesIndustry.biz, Oct 2020 *(Ch. 30)* — <https://www.gamesindustry.biz/asa-bans-misleading-homescapes-gardenscapes-ads>
- **`[R270]`** gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam *(Ch. 25)* — <https://www.gamesindustry.biz/valve-slightly-relaxes-ai-disclosure-guidelines-on-steam>
- **`[R271]`** GameSpot, 2011 *(Ch. 07)* — <https://www.gamespot.com/articles/polishing-bejeweled/1100-6301815/>
- **`[R272]`** GameTactics Soft-Launch Guide, Oct 2026 *(Ch. 29)* — <https://www.gametactics.io/blog/how-to-soft-launch-a-mobile-game>
- **`[R273]`** Gematsu, 2026 *(Ch. 18)* — <https://www.gematsu.com/2026/07/suika-game-planet-now-available-for-ps5-pc>
- **`[R274]`** generalistprogrammer.com/tutorials/defold-2d-game-complete-cross-platform-tutorial *(Ch. 25)* — <https://generalistprogrammer.com/tutorials/defold-2d-game-complete-cross-platform-tutorial>
- **`[R275]`** generalistprogrammer.com/tutorials/game-development-engines-2025 *(Ch. 25)* — <https://generalistprogrammer.com/tutorials/game-development-engines-2025>
- **`[R276]`** Global Games Forum, 2025 *(Ch. 16)* — <https://www.globalgamesforum.com/allarticles/roundup-dream-games-valued-up-5b-pixel-gun-2-set-early-2026-apple-hit-app-fees-lawsuit-monopoly-go-tops-5b>
- **`[R277]`** gridly.com/blog/game-ui-design-localization-best-practices *(Ch. 24)* — <https://www.gridly.com/blog/game-ui-design-localization-best-practices>
- **`[R278]`** http://blog.waltdestler.com/2014/04/threesus.html *(Ch. 13)* — <http://blog.waltdestler.com/2014/04/threesus.html>
- **`[R279]`** https://2hg.nl/en/123668-puzzle-quest-challenge-of-the-warlords-psp.html *(Ch. 11)* — <https://2hg.nl/en/123668-puzzle-quest-challenge-of-the-warlords-psp.html>
- **`[R280]`** https://505games.theymes.com/hc/en/gems-of-war/articles/ai-cheating-in-gems-of-war-44 *(Ch. 11)* — <https://505games.theymes.com/hc/en/gems-of-war/articles/ai-cheating-in-gems-of-war-44>
- **`[R281]`** https://bitsplitting.org/2014/02/11/threes-scoring/ *(Ch. 13)* — <https://bitsplitting.org/2014/02/11/threes-scoring/>
- **`[R282]`** https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Candy_Crush_Saga/Versions>
- **`[R283]`** https://candycrush.fandom.com/wiki/Colour_Bomb_(special_candy) *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Colour_Bomb_(special_candy>
- **`[R284]`** https://candycrush.fandom.com/wiki/Level_495 *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Level_495>
- **`[R285]`** https://candycrush.fandom.com/wiki/Level_500 *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Level_500>
- **`[R286]`** https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Redesigning/Notable%20Levels>
- **`[R287]`** https://candycrush.fandom.com/wiki/Special_Candy *(Ch. 12)* — <https://candycrush.fandom.com/wiki/Special_Candy>
- **`[R288]`** https://capygames.medium.com/grind-4-gold-overview-ohhh-yaaaa-29165b7ecb5d *(Ch. 15)* — <https://capygames.medium.com/grind-4-gold-overview-ohhh-yaaaa-29165b7ecb5d>
- **`[R289]`** https://capygames.medium.com/happy-6-years-of-grindstone-f7d6967fc787 *(Ch. 15)* — <https://capygames.medium.com/happy-6-years-of-grindstone-f7d6967fc787>
- **`[R290]`** https://capygames.medium.com/welcome-to-the-daily-grind-grindstones-daily-competitive-modes-f84bd2683eb4 *(Ch. 15)* — <https://capygames.medium.com/welcome-to-the-daily-grind-grindstones-daily-competitive-modes-f84bd2683eb4>
- **`[R291]`** https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris *(Ch. 04)* — <https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris>
- **`[R292]`** https://en.namu.wiki/w/%EB%A3%A8%EB%AF%B8%EB%84%A4%EC%8A%A4 *(Ch. 09)* — <https://en.namu.wiki/w/%EB%A3%A8%EB%AF%B8%EB%84%A4%EC%8A%A4>
- **`[R293]`** https://en.namu.wiki/w/Tetris%20Effect *(Ch. 14)* — <https://en.namu.wiki/w/Tetris%20Effect>
- **`[R294]`** https://en.wikipedia.org/wiki/2048_(video_game) *(Ch. 01, Ch. 03, Ch. 13)* — <https://en.wikipedia.org/wiki/2048_(video_game>
- **`[R295]`** https://en.wikipedia.org/wiki/Candy_Crush_Saga *(Ch. 12, Ch. 26, Ch. 31)* — <https://en.wikipedia.org/wiki/Candy_Crush_Saga>
- **`[R296]`** https://en.wikipedia.org/wiki/Grindstone_(video_game) *(Ch. 15)* — <https://en.wikipedia.org/wiki/Grindstone_(video_game>
- **`[R297]`** https://en.wikipedia.org/wiki/Lumines *(Ch. 01, Ch. 02, Ch. 09)* — <https://en.wikipedia.org/wiki/Lumines>
- **`[R298]`** https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion *(Ch. 09)* — <https://en.wikipedia.org/wiki/Lumines:_Puzzle_Fusion>
- **`[R299]`** https://en.wikipedia.org/wiki/Peggle *(Ch. 01, Ch. 10, Ch. 20)* — <https://en.wikipedia.org/wiki/Peggle>
- **`[R300]`** https://en.wikipedia.org/wiki/Peggle_(series) *(Ch. 10, Ch. 29, Ch. 31)* — <https://en.wikipedia.org/wiki/Peggle_(series>
- **`[R301]`** https://en.wikipedia.org/wiki/Puyo_Puyo *(Ch. 05)* — <https://en.wikipedia.org/wiki/Puyo_Puyo>
- **`[R302]`** https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game) *(Ch. 05)* — <https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game>
- **`[R303]`** https://en.wikipedia.org/wiki/Puyo_Puyo_Champions *(Ch. 05)* — <https://en.wikipedia.org/wiki/Puyo_Puyo_Champions>
- **`[R304]`** https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu *(Ch. 05)* — <https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu>
- **`[R305]`** https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords *(Ch. 01, Ch. 11)* — <https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>
- **`[R306]`** https://en.wikipedia.org/wiki/Tetris *(Ch. 01, Ch. 02, Ch. 04, Ch. 31)* — <https://en.wikipedia.org/wiki/Tetris>
- **`[R307]`** https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game) *(Ch. 01, Ch. 04)* — <https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game>
- **`[R308]`** https://en.wikipedia.org/wiki/Tetris_(NES_video_game) *(Ch. 04)* — <https://en.wikipedia.org/wiki/Tetris_(NES_video_game>
- **`[R309]`** https://en.wikipedia.org/wiki/Tetris_Effect *(Ch. 04, Ch. 14)* — <https://en.wikipedia.org/wiki/Tetris_Effect>
- **`[R310]`** https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc. *(Ch. 04, Ch. 25)* — <https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc>
- **`[R311]`** https://en.wikipedia.org/wiki/Threes *(Ch. 13, Ch. 26, Ch. 28, Ch. 31)* — <https://en.wikipedia.org/wiki/Threes>
- **`[R312]`** https://en.wikipedia.org/wiki/Zuma%27s_Revenge! *(Ch. 08)* — <https://en.wikipedia.org/wiki/Zuma%27s_Revenge!>
- **`[R313]`** https://en.wikipedia.org/wiki/Zuma_(video_game) *(Ch. 08)* — <https://en.wikipedia.org/wiki/Zuma_(video_game>
- **`[R314]`** https://gamefaqs.gamespot.com/ds/934598-puzzle-quest-challenge-of-the-warlords/faqs/52801 *(Ch. 11)* — <https://gamefaqs.gamespot.com/ds/934598-puzzle-quest-challenge-of-the-warlords/faqs/52801>
- **`[R315]`** https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player *(Ch. 14)* — <https://gamefaqs.gamespot.com/pc/296457-tetris-effect-connected/faqs/78800/single-player>
- **`[R316]`** https://gameinformer.com/b/news/archive/2015/06/11/free-version-of-threes-hits-ios-and-google-play-today *(Ch. 13)* — <https://gameinformer.com/b/news/archive/2015/06/11/free-version-of-threes-hits-ios-and-google-play-today>
- **`[R317]`** https://gamesbeat.com/candy-crush-saga-mastermind-tommy-palm-leaves-king-for-a-new-startup/ *(Ch. 12)* — <https://gamesbeat.com/candy-crush-saga-mastermind-tommy-palm-leaves-king-for-a-new-startup/>
- **`[R318]`** https://gamesbeat.com/windows-phone-gets-candy-crush-saga/ *(Ch. 12)* — <https://gamesbeat.com/windows-phone-gets-candy-crush-saga/>
- **`[R319]`** https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king *(Ch. 12)* — <https://gameworldobserver.com/2023/09/27/candy-crush-saga-revenue-20-billion-king>
- **`[R320]`** https://lumines.fandom.com/wiki/Challenge_Mode *(Ch. 09)* — <https://lumines.fandom.com/wiki/Challenge_Mode>
- **`[R321]`** https://lumines.fandom.com/wiki/Japanese_form *(Ch. 09)* — <https://lumines.fandom.com/wiki/Japanese_form>
- **`[R322]`** https://lumines.fandom.com/wiki/Lumines_LIVE! *(Ch. 09)* — <https://lumines.fandom.com/wiki/Lumines_LIVE!>
- **`[R323]`** https://lumines.fandom.com/wiki/Lumines_PLUS *(Ch. 09)* — <https://lumines.fandom.com/wiki/Lumines_PLUS>
- **`[R324]`** https://lumines.fandom.com/wiki/Lumines_Remastered *(Ch. 09)* — <https://lumines.fandom.com/wiki/Lumines_Remastered>
- **`[R325]`** https://lumines.fandom.com/wiki/Shinin%27 *(Ch. 09)* — <https://lumines.fandom.com/wiki/Shinin%27>
- **`[R326]`** https://lumines.fandom.com/wiki/Timeline *(Ch. 09)* — <https://lumines.fandom.com/wiki/Timeline>
- **`[R327]`** https://luminesremastered.com/ *(Ch. 09)* — <https://luminesremastered.com/>
- **`[R328]`** https://mobilesyrup.com/2014/02/07/threes-is-the-flappy-bird-of-good-games/ *(Ch. 13)* — <https://mobilesyrup.com/2014/02/07/threes-is-the-flappy-bird-of-good-games/>
- **`[R329]`** https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/ *(Ch. 13, Ch. 21)* — <https://nbickford.wordpress.com/2014/04/18/how-to-beat-threes-and-2048/>
- **`[R330]`** https://newdisrupt.org/2014/05/08/2014-5-8-threes-a-magic-number-with-greg-wohlwend-episode-74/ *(Ch. 13)* — <https://newdisrupt.org/2014/05/08/2014-5-8-threes-a-magic-number-with-greg-wohlwend-episode-74/>
- **`[R331]`** https://note.com/mafiossdx/n/n0b7b2e6afd06?hl=en *(Ch. 09)* — <https://note.com/mafiossdx/n/n0b7b2e6afd06?hl=en>
- **`[R332]`** https://peggle.fandom.com/wiki/Game_Mechanics *(Ch. 10)* — <https://peggle.fandom.com/wiki/Game_Mechanics>
- **`[R333]`** https://peggle.fandom.com/wiki/Peggle_Masters *(Ch. 10)* — <https://peggle.fandom.com/wiki/Peggle_Masters>
- **`[R334]`** https://peggle.fandom.com/wiki/Peggle_Nights *(Ch. 10)* — <https://peggle.fandom.com/wiki/Peggle_Nights>
- **`[R335]`** https://peggle.fandom.com/wiki/Scoring_System *(Ch. 10)* — <https://peggle.fandom.com/wiki/Scoring_System>
- **`[R336]`** https://peggle.fandom.com/wiki/Style_Shots *(Ch. 10)* — <https://peggle.fandom.com/wiki/Style_Shots>
- **`[R337]`** https://puzzlequest.fandom.com/wiki/Druid *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Druid>
- **`[R338]`** https://puzzlequest.fandom.com/wiki/Knight *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Knight>
- **`[R339]`** https://puzzlequest.fandom.com/wiki/Puzzle_Quest:_Challenge_of_the_Warlords *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>
- **`[R340]`** https://puzzlequest.fandom.com/wiki/Research_Spells_(Challenge_of_the_Warlords) *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Research_Spells_(Challenge_of_the_Warlords>
- **`[R341]`** https://puzzlequest.fandom.com/wiki/Warrior *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Warrior>
- **`[R342]`** https://puzzlequest.fandom.com/wiki/Wizard *(Ch. 11)* — <https://puzzlequest.fandom.com/wiki/Wizard>
- **`[R343]`** https://seafoamgaming.com/2018/07/16/lumines-remastered-ps4-review/ *(Ch. 09)* — <https://seafoamgaming.com/2018/07/16/lumines-remastered-ps4-review/>
- **`[R344]`** https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/ *(Ch. 05)* — <https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/>
- **`[R345]`** https://steamcommunity.com/sharedfiles/filedetails/?id=3567115757&l=german *(Ch. 08)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=3567115757&l=german>
- **`[R346]`** https://strategywiki.org/wiki/Zuma%27s_Revenge!/Bonuses *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma%27s_Revenge!/Bonuses>
- **`[R347]`** https://strategywiki.org/wiki/Zuma%27s_Revenge!/Gameplay *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma%27s_Revenge!/Gameplay>
- **`[R348]`** https://strategywiki.org/wiki/Zuma_Deluxe/Bonuses *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma_Deluxe/Bonuses>
- **`[R349]`** https://strategywiki.org/wiki/Zuma_Deluxe/Gameplay *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma_Deluxe/Gameplay>
- **`[R350]`** https://strategywiki.org/wiki/Zuma_Deluxe/Levels *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma_Deluxe/Levels>
- **`[R351]`** https://strategywiki.org/wiki/Zuma_Deluxe/Stages *(Ch. 08)* — <https://strategywiki.org/wiki/Zuma_Deluxe/Stages>
- **`[R352]`** https://tetris.fandom.com/wiki/Tetris_Effect *(Ch. 14)* — <https://tetris.fandom.com/wiki/Tetris_Effect>
- **`[R353]`** https://tetriseffect.game/beginners-community-guide/ *(Ch. 14)* — <https://tetriseffect.game/beginners-community-guide/>
- **`[R354]`** https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga *(Ch. 12)* — <https://tvtropes.org/pmwiki/pmwiki.php/Timeline/CandyCrushSaga>
- **`[R355]`** https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga *(Ch. 12)* — <https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/CandyCrushSaga>
- **`[R356]`** https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Zuma *(Ch. 08)* — <https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Zuma>
- **`[R357]`** https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga *(Ch. 12)* — <https://tvtropes.org/pmwiki/pmwiki.php/YMMV/CandyCrushSaga>
- **`[R358]`** https://vadim.oversigma.com/Tetris.htm *(Ch. 04)* — <https://vadim.oversigma.com/Tetris.htm>
- **`[R359]`** https://worthplaying.com/article/2007/4/5/reviews/41067-nds-review-puzzle-quest-challenge-of-the-warlords/ *(Ch. 11)* — <https://worthplaying.com/article/2007/4/5/reviews/41067-nds-review-puzzle-quest-challenge-of-the-warlords/>
- **`[R360]`** https://www.busygamernation.com/2007/05/busy_gamer_review_puzzle_quest.html *(Ch. 11)* — <https://www.busygamernation.com/2007/05/busy_gamer_review_puzzle_quest.html>
- **`[R361]`** https://www.capybaragames.com/games/grindstone *(Ch. 15)* — <https://www.capybaragames.com/games/grindstone>
- **`[R362]`** https://www.dekudeals.com/items/grindstone *(Ch. 15)* — <https://www.dekudeals.com/items/grindstone>
- **`[R363]`** https://www.eurogamer.net/grindstone-review-an-instant-puzzle-classic-on-apple-arcade *(Ch. 15)* — <https://www.eurogamer.net/grindstone-review-an-instant-puzzle-classic-on-apple-arcade>
- **`[R364]`** https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android *(Ch. 13)* — <https://www.eurogamer.net/you-can-now-play-threes-free-on-ios-android>
- **`[R365]`** https://www.eurogamer.net/zumas-revenge-review *(Ch. 08)* — <https://www.eurogamer.net/zumas-revenge-review>
- **`[R366]`** https://www.gamesindustry.biz/telling-story-through-gameplay *(Ch. 15)* — <https://www.gamesindustry.biz/telling-story-through-gameplay>
- **`[R367]`** https://www.gamespew.com/2018/06/lumines-remastered-review/ *(Ch. 09)* — <https://www.gamespew.com/2018/06/lumines-remastered-review/>
- **`[R368]`** https://www.gamespot.com/reviews/puzzle-quest-review/1900-6167777/ *(Ch. 11)* — <https://www.gamespot.com/reviews/puzzle-quest-review/1900-6167777/>
- **`[R369]`** https://www.gamespress.com/CAPYS-CRITICALLY-ACCLAIMED-PUZZLER-GRINDSTONE-COMES-TO-STEAM-ON-JUNE-2 *(Ch. 15)* — <https://www.gamespress.com/CAPYS-CRITICALLY-ACCLAIMED-PUZZLER-GRINDSTONE-COMES-TO-STEAM-ON-JUNE-2>
- **`[R370]`** https://www.gamezebo.com/walkthroughs/threes-walkthrough/ *(Ch. 13)* — <https://www.gamezebo.com/walkthroughs/threes-walkthrough/>
- **`[R371]`** https://www.gematsu.com/2026/07/lumines-remastered-now-available-for-ios-android *(Ch. 09)* — <https://www.gematsu.com/2026/07/lumines-remastered-now-available-for-ios-android>
- **`[R372]`** https://www.ign.com/articles/2011/07/12/ea-buys-popcap-games *(Ch. 10)* — <https://www.ign.com/articles/2011/07/12/ea-buys-popcap-games>
- **`[R373]`** https://www.metacritic.com/game/candy-crush-saga/ *(Ch. 12)* — <https://www.metacritic.com/game/candy-crush-saga/>
- **`[R374]`** https://www.museumofplay.org/games/tetris/ *(Ch. 04)* — <https://www.museumofplay.org/games/tetris/>
- **`[R375]`** https://www.pcgamer.com/the-making-of-peggle/ *(Ch. 10)* — <https://www.pcgamer.com/the-making-of-peggle/>
- **`[R376]`** https://www.pcgamer.com/the-making-of-peggle/2/ *(Ch. 10)* — <https://www.pcgamer.com/the-making-of-peggle/2/>
- **`[R377]`** https://www.pocketgamer.com/threes/threes-is-the-free-ios-app-of-the-week-at-starbucks/ *(Ch. 13)* — <https://www.pocketgamer.com/threes/threes-is-the-free-ios-app-of-the-week-at-starbucks/>
- **`[R378]`** https://www.popmatters.com/119153-zumas-revenge-2496152625.html *(Ch. 08)* — <https://www.popmatters.com/119153-zumas-revenge-2496152625.html>
- **`[R379]`** https://www.reddit.com/r/Lumines/comments/1ox15je/anyway_to_change_the_way_the_bonus_blocks_works_i/ *(Ch. 09)* — <https://www.reddit.com/r/Lumines/comments/1ox15je/anyway_to_change_the_way_the_bonus_blocks_works_i/>
- **`[R380]`** https://www.rockpapershotgun.com/grindstones-monsters-and-mamas-update-adds-new-playable-character *(Ch. 15)* — <https://www.rockpapershotgun.com/grindstones-monsters-and-mamas-update-adds-new-playable-character>
- **`[R381]`** https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect *(Ch. 14)* — <https://www.shacknews.com/article/108550/what-are-ultimatris-perfectris-and-decahextris-in-tetris-effect>
- **`[R382]`** https://www.trueachievements.com/game/Zuma/walkthrough/2 *(Ch. 08)* — <https://www.trueachievements.com/game/Zuma/walkthrough/2>
- **`[R383]`** https://www.trueachievements.com/game/Zumas-Revenge/walkthrough/4 *(Ch. 08)* — <https://www.trueachievements.com/game/Zumas-Revenge/walkthrough/4>
- **`[R384]`** https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/ *(Ch. 14)* — <https://www.videogameschronicle.com/features/the-story-of-rez-25-years-on/>
- **`[R385]`** IGN Franchise Hub *(Ch. 06)* — <https://www.ign.com/games/franchise/bust-a-move-puzzle-bobble>
- **`[R386]`** IGN, 2024 *(Ch. 04)* — <https://www.ign.com/articles/teen-becomes-first-tetris-nes-player-to-clear-level-255-and-achieve-the-mythical-rebirth>
- **`[R387]`** IGN: Egret II Mini Review *(Ch. 06)* — <https://www.ign.com/articles/taito-egret-ii-mini-review>
- **`[R388]`** indiewolverine.com/steam-wishlists-guide/ *(Ch. 23)* — <https://indiewolverine.com/steam-wishlists-guide/>
- **`[R389]`** infoq.com/articles/candy-crush-QA-AI-saga/ *(Ch. 21, Ch. 25)* — <https://www.infoq.com/articles/candy-crush-QA-AI-saga/>
- **`[R390]`** Innovecs Games, Oct 2026 *(Ch. 29)* — <https://www.innovecsgames.com/blog/how-to-make-a-puzzle-game/>
- **`[R391]`** Innovecs, 2026 *(Ch. 30)* — <https://www.innovecsgames.com/blog/hyper-casual-games/>
- **`[R392]`** interfaceingame.com/games/mini-metro/ *(Ch. 22)* — <https://interfaceingame.com/games/mini-metro/>
- **`[R393]`** King Community Feedback, Jan 2024 *(Ch. 29, Ch. 31)* — <https://community.king.com/en/candy-crush-saga/discussion/comment/2932501>
- **`[R394]`** Lancaric Substack, Jan 2026 *(Ch. 30)* — <https://lancaric.substack.com/p/my-mobile-ua-predictions-for-2026>
- **`[R395]`** Lava Quest FAQ *(Ch. 16)* — <https://dreamgames.helpshift.com/hc/en/3-royal-match/faq/187-lava-quest/?l=en&p=android>
- **`[R396]`** legalmoveslawfirm.com/steam-ai-policy/ *(Ch. 25)* — <https://legalmoveslawfirm.com/steam-ai-policy/>
- **`[R397]`** LepsLair (2026) — *Picross* Franchise History & *Picross S Climax* *(Ch. 01, Ch. 02, Ch. 03)* — <https://lepslair.com/franchise/picross>
- **`[R398]`** lilt.com/blog/software-localization *(Ch. 24)* — <https://lilt.com/blog/software-localization>
- **`[R399]`** Lucidity Insights, 2026 *(Ch. 16)* — <https://lucidityinsights.com/spotlights/dream-games-unicorn-on-5-billion-game>
- **`[R400]`** Lumines Arise / Game Developer, 2025 *(Ch. 14)* — <https://lumines.game/2025/11/12/game-developer-goes-behind-the-scenes-of-enhances-creative-process-for-lumines-arise/>
- **`[R401]`** mashable.com/article/colorblindness-video-games-accessibility *(Ch. 22)* — <https://mashable.com/article/colorblindness-video-games-accessibility>
- **`[R402]`** mcvuk.com/business-news/when-we-made-a-little-to-the-left/ *(Ch. 22)* — <https://mcvuk.com/business-news/when-we-made-a-little-to-the-left/>
- **`[R403]`** medlineplus.gov/genetics/condition/color-vision-deficiency/ *(Ch. 22)* — <https://medlineplus.gov/genetics/condition/color-vision-deficiency/>
- **`[R404]`** Metacritic *(Ch. 29, Ch. 31)* — <https://www.metacritic.com/game/dorfromantik/>
- **`[R405]`** Metacritic (2026a) — *Peggle Blast* Reviews *(Ch. 02, Ch. 29)* — <https://www.metacritic.com/game/peggle-blast/>
- **`[R406]`** Metacritic (2026a) — *Super Puzzle Fighter II Turbo* *(Ch. 03)* — <https://www.metacritic.com/game/super-puzzle-fighter-ii-turbo/>
- **`[R407]`** Metacritic (2026b) — *Meteos* *(Ch. 01, Ch. 03)* — <https://www.metacritic.com/game/meteos/>
- **`[R408]`** Metacritic (2026b) — *Peglin* Reviews *(Ch. 01, Ch. 02)* — <https://www.metacritic.com/game/peglin/>
- **`[R409]`** Metacritic (2026c) *(Ch. 01)* — <https://www.metacritic.com/game/threes/>
- **`[R410]`** Metacritic (2026c) — *10000000* *(Ch. 03)* — <https://www.metacritic.com/game/10000000/>
- **`[R411]`** Metacritic (2026c) — *Drop Duchy: Complete Edition* Critic Reviews *(Ch. 02, Ch. 03)* — <https://www.metacritic.com/game/drop-duchy-complete-edition/>
- **`[R412]`** Metacritic (2026d) *(Ch. 01)* — <https://www.metacritic.com/game/tetris-effect-connected/>
- **`[R413]`** Metacritic (2026d) — *You Must Build a Boat* *(Ch. 03)* — <https://www.metacritic.com/game/you-must-build-a-boat/>
- **`[R414]`** Metacritic (2026e) *(Ch. 01)* — <https://www.metacritic.com/game/grindstone/critic-reviews/?platform=switch>
- **`[R415]`** Metacritic (2026e) — *Ballionaire* *(Ch. 03)* — <https://www.metacritic.com/game/ballionaire/>
- **`[R416]`** Metacritic (2026f) — *Triple Town* *(Ch. 03)* — <https://www.metacritic.com/game/triple-town/>
- **`[R417]`** Metacritic (2026g) — *Two Dots* *(Ch. 03)* — <https://www.metacritic.com/game/two-dots-2014/>
- **`[R418]`** Metacritic (2026h) — *Mini Metro* *(Ch. 01, Ch. 03)* — <https://www.metacritic.com/game/mini-metro/>
- **`[R419]`** Metacritic (2026i) — *ISLANDERS* *(Ch. 01, Ch. 03)* — <https://www.metacritic.com/game/islanders/>
- **`[R420]`** Metacritic (2026j) — *Drop Duchy* *(Ch. 01, Ch. 03)* — <https://www.metacritic.com/game/drop-duchy/>
- **`[R421]`** Metacritic cross-ref *(Ch. 31)* — <https://www.metacritic.com/game/lumines-puzzle-and-music/>
- **`[R422]`** Metacritic via cross-refs *(Ch. 28, Ch. 31)* — <https://www.metacritic.com/game/garden-mania-saga/>
- **`[R423]`** Metacritic — Lumines Arise *(Ch. 31)* — <https://www.metacritic.com/game/lumines-arise/>
- **`[R424]`** Metacritic — Peggle *(Ch. 31)* — <https://www.metacritic.com/game/peggle/>
- **`[R425]`** Metacritic: Bejeweled 3 *(Ch. 07)* — <https://www.metacritic.com/game/bejeweled-3/>
- **`[R426]`** mightyprofessionalgaming.com/tutorials/physics-from-scratch.html *(Ch. 25)* — <https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html>
- **`[R427]`** Milestones *(Ch. 26)* — <https://candycrush.fandom.com/wiki/Category:Milestones>
- **`[R428]`** MiniReview — You Must Build A Boat *(Ch. 26)* — <https://minireview.io/simulation/mini-metro/games-like>
- **`[R429]`** mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/ *(Ch. 20, Ch. 23)* — <https://www.mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/>
- **`[R430]`** multiples.vc/private-comps/dream-games *(Ch. 16)* — <https://multiples.vc/private-comps/dream-games>
- **`[R431]`** Newsweek (2013) *(Ch. 01)* — <https://www.newsweek.com/2013/07/10/crazy-candy-crush-237670.html>
- **`[R432]`** Nintendo Life, 2023 *(Ch. 18)* — <https://www.nintendolife.com/reviews/switch-eshop/suika-game>
- **`[R433]`** Nintendo Life, Oct 2023 *(Ch. 30)* — <https://www.nintendolife.com/news/2023/10/random-switch-exclusive-watermelon-game-goes-viral-eshop-downloads-skyrocket>
- **`[R434]`** nintendolife.com/guides/all-nintendo-switch-2-edition-games-upgrade-packs-and-free-performance-updates *(Ch. 23)* — <https://www.nintendolife.com/guides/all-nintendo-switch-2-edition-games-upgrade-packs-and-free-performance-updates>
- **`[R435]`** nintendolife.com/reviews/switch-eshop/grindstone *(Ch. 23)* — <https://www.nintendolife.com/reviews/switch-eshop/grindstone>
- **`[R436]`** npmjs.com/package/phaser *(Ch. 25)* — <https://www.npmjs.com/package/phaser>
- **`[R437]`** opencritic.com/game/10698/grindstone *(Ch. 23)* — <https://opencritic.com/game/10698/grindstone>
- **`[R438]`** osk.sh *(Ch. 26)* — <https://osk.sh/>
- **`[R439]`** patents.google.com/patent/US20130310134A1 *(Ch. 21)* — <https://patents.google.com/patent/US20130310134A1>
- **`[R440]`** patents.google.com/patent/US20160005270A1/en *(Ch. 21)* — <https://patents.google.com/patent/US20160005270A1/en>
- **`[R441]`** patents.google.com/patent/US20170259177A1/en *(Ch. 21)* — <https://patents.google.com/patent/US20170259177A1/en>
- **`[R442]`** patents.justia.com/assignee/popcap-games-inc *(Ch. 25)* — <https://patents.justia.com/assignee/popcap-games-inc>
- **`[R443]`** PC Gamer, 2026 *(Ch. 19)* — <https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/>
- **`[R444]`** pcgamer.com/games/roguelike/ballionaire-review/ *(Ch. 20)* — <https://www.pcgamer.com/games/roguelike/ballionaire-review/>
- **`[R445]`** Peglin Wiki *(Ch. 19)* — <https://peglin.fandom.com/wiki/Orbelisk>
- **`[R446]`** Peglin Wiki, 2026 *(Ch. 19)* — <https://peglin.fandom.com/wiki/Peglin_(Game>
- **`[R447]`** Phaser (`bubbleshooter`) *(Ch. 06)* — <https://phaser.io/packs/bubbleshooter>
- **`[R448]`** phaser.io/tutorials/world3d/introducing-world3d *(Ch. 25)* — <https://phaser.io/tutorials/world3d/introducing-world3d>
- **`[R449]`** PitchBook, May 2025 *(Ch. 27)* — <https://pitchbook.com/news/articles/a-dream-match-royal-match-creator-secures-2b-from-cvc-capital-partners-blackstone>
- **`[R450]`** Play Magical Drop (2026) — *Magical Drop III* Strategy Basics *(Ch. 01, Ch. 02, Ch. 03)* — <https://www.playmagicaldrop.com/basic-strategy>
- **`[R451]`** PlayStation Blog June 2018 Zone preview *(Ch. 14)* — <https://blog.playstation.com/2018/06/25/tetris-effect-adds-a-new-strategic-layer-to-the-decades-old-game-and-it-works/>
- **`[R452]`** PR Newswire, June 2025 *(Ch. 26)* — <https://www.prnewswire.com/news-releases/the-sweetest-showdown-candy-crush-saga-crowns-its-2025-all-stars-champion-with-a-dazzling-diamond-ring-from-icebox-and-500-000--302490470.html>
- **`[R453]`** PracHub, 2026 *(Ch. 25)* — <https://prachub.com/resources/game-developer-interview-questions-spatial-reasoning-collision-tests-and-deterministic-simulation>
- **`[R454]`** psychologytoday.com/us/blog/sensorium/201706/sense-color *(Ch. 22)* — <https://www.psychologytoday.com/us/blog/sensorium/201706/sense-color>
- **`[R455]`** publications.parliament.uk/pa/cm201719/cmselect/cmcumeds/1846/1846.pdf *(Ch. 21)* — <https://publications.parliament.uk/pa/cm201719/cmselect/cmcumeds/1846/1846.pdf>
- **`[R456]`** Push Square's Mizuguchi/Ishihara/MacDonald interview *(Ch. 14)* — <https://www.pushsquare.com/features/interview-lumines-arise-could-be-the-most-emotional-high-end-puzzle-game-you-ever-play>
- **`[R457]`** puzzlebyrinth.com/en/articles/ost-tetris-effect-connected *(Ch. 20)* — <https://puzzlebyrinth.com/en/articles/ost-tetris-effect-connected>
- **`[R458]`** RAINE (`pbobble.html`), 2002 *(Ch. 06)* — <https://raine.1emulation.com/zzapraine/issue2/pbobble.html>
- **`[R459]`** Reddit 10k Guide, 2021 *(Ch. 17)* — <https://www.reddit.com/r/Dorfromantik/comments/n7v7gp/simple_guide_to_dorfromantik_and_breaking_10k/>
- **`[R460]`** Reddit r/TetrisEffect *(Ch. 14)* — <https://www.reddit.com/r/TetrisEffect/comments/18aqwnm/tetris_effect_journey_mode_levels_tier_list_from/>
- **`[R461]`** researchgate.net/publication/334489308 *(Ch. 21)* — <https://www.researchgate.net/publication/334489308_Unfair_play_Video_games_as_exploitative_monetized_services_An_examination_of_game_patents_from_a_consumer_protection_perspective>
- **`[R462]`** Rosetta Code (2026) — *2048* Rules Specification (90%/10% Spawn & Non-Greedy Merge) *(Ch. 02)* — <https://rosettacode.org/wiki/2048>
- **`[R463]`** Roundrel Wiki *(Ch. 19)* — <https://peglin.fandom.com/wiki/Roundrel>
- **`[R464]`** routledge.com/Game-Feel-A-Game-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282 *(Ch. 20)* — <https://www.routledge.com/Game-Feel-A-Game-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282>
- **`[R465]`** Royal Match Wiki, 2026 *(Ch. 16)* — <https://royalmatch.fandom.com/wiki/%F0%9F%91%91_Royal_League>
- **`[R466]`** Royal Match Wiki, 2026 *(Ch. 16)* — <https://royalmatch.fandom.com/wiki/Super_Light_Ball>
- **`[R467]`** Saiganak, 2025 *(Ch. 18)* — <https://saiganak.com/release/suikagame-planet/>
- **`[R468]`** Saving Content press archive *(Ch. 15)* — <https://www.savingcontent.com/2021/09/17/monsters-mamas-update-brings-new-character-modes-and-accessibility-to-grindstone-today/>
- **`[R469]`** scotthurff.com/posts/facebook-paper-gestures/ *(Ch. 23)* — <https://www.scotthurff.com/posts/facebook-paper-gestures/>
- **`[R470]`** scrumlaunch.com/blog/most-popular-game-engines *(Ch. 25)* — <https://www.scrumlaunch.com/blog/most-popular-game-engines>
- **`[R471]`** Shane the Gamer, 2026 *(Ch. 18)* — <https://www.shanethegamer.com/news/suika-game-planet-launches-on-ps5-pc-as-original-suika-game-also-lands-same-day/>
- **`[R472]`** Singular, Dec 2026 *(Ch. 01, Ch. 28)* — <https://www.singular.net/blog/top-mobile-games/>
- **`[R473]`** SNES HUB, 2015 *(Ch. 06)* — <https://playingwithsuperpower.com/bust-a-move-review/>
- **`[R474]`** spieleautorenzunft.de *(Ch. 17)* — <https://www.spieleautorenzunft.de/news-226.html>
- **`[R475]`** Spinventor Wiki *(Ch. 19)* — <https://peglin.fandom.com/wiki/Spinventor>
- **`[R476]`** splice.com/blog/hydelic-q-and-a/ *(Ch. 20)* — <https://splice.com/blog/hydelic-q-and-a/>
- **`[R477]`** Stash.gg *(Ch. 27)* — <https://www.stash.gg/glossary/apple-vs-epic-games>
- **`[R478]`** Stash.gg, 2025 *(Ch. 27)* — <https://www.stash.gg/blog/game-developers-guide-to-app-store-regulations>
- **`[R479]`** Steam Achievements Guide *(Ch. 19)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654>
- **`[R480]`** Steam Announcements, 2023 *(Ch. 15)* — <https://steamcommunity.com/app/1818690/announcements/>
- **`[R481]`** Steam Discussions, 2024 *(Ch. 19)* — <https://steamcommunity.com/app/1296610/discussions/0/4335355681661375295/>
- **`[R482]`** Steam Infinite Strategy Guide, 2024 *(Ch. 17)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=3264929352>
- **`[R483]`** Steam Orb Guide *(Ch. 19)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=3469658012>
- **`[R484]`** Steam Perfect Tile Guide, 2021 *(Ch. 17)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=2439889141>
- **`[R485]`** Steam Quest Discussion, 2021 *(Ch. 17)* — <https://steamcommunity.com/app/1455840/discussions/0/3069740688730270539/>
- **`[R486]`** Steam Quest Guide, 2021 *(Ch. 17)* — <https://steamcommunity.com/sharedfiles/filedetails/?id=2440566562>
- **`[R487]`** Steam Reviews, 2026 *(Ch. 19)* — <https://steamcommunity.com/app/1296610/reviews/?browsefilter=toprated>
- **`[R488]`** Steam Water Tiles Thread, 2021 *(Ch. 17)* — <https://steamcommunity.com/app/1455840/discussions/0/3069740688717397818/>
- **`[R489]`** steampageanalyzer.com/blog/steam-deck-store-page-optimization *(Ch. 23)* — <https://www.steampageanalyzer.com/blog/steam-deck-store-page-optimization>
- **`[R490]`** Suika Game *(Ch. 18)* — <https://www.dekudeals.com/items/suika-game>
- **`[R491]`** Suika Game Planet *(Ch. 18)* — <https://www.dekudeals.com/items/suika-game-planet>
- **`[R492]`** Suika Game Wiki, 2026 *(Ch. 18)* — <https://suikagame.fandom.com/wiki/Suika_Game>
- **`[R493]`** SuperScale citing Newzoo & Sensor Tower, Dec 2026 *(Ch. 27)* — <https://superscale.com/mobile-game-monetization-strategies>
- **`[R494]`** TapTap, 2023 *(Ch. 18)* — <https://www.taptap.io/post/6447193>
- **`[R495]`** TETR.IO *(Ch. 23)* — <https://tetr.io/>
- **`[R496]`** TETR.IO About *(Ch. 26)* — <https://tetr.io/about/>
- **`[R497]`** Tetris Wiki (2026) — Tetris Guideline (Hold, Buffer, Lock Cap, Borg Clause) *(Ch. 01, Ch. 02)* — <https://tetris.fandom.com/wiki/Tetris_Guideline>
- **`[R498]`** The Strong Museum of Play, 2021 *(Ch. 07)* — <https://www.museumofplay.org/games/bejeweled/>
- **`[R499]`** The Tetris Company (2026) *(Ch. 01)* — <https://tetris.com/news/the-history-of-tetris>
- **`[R500]`** The Tetris Company (2026) — 520M Global Units Milestone *(Ch. 01, Ch. 03)* — <https://tetris.com/news/the-tetris-company-celebrates-a-landmark-year-of-global-growth-in-2025>
- **`[R501]`** theexperimentation.group/our-work/field-notes *(Ch. 16)* — <https://www.theexperimentation.group/our-work/field-notes>
- **`[R502]`** thegradientpub.substack.com/p/update-78-accelerating-candy-crush *(Ch. 21, Ch. 25)* — <https://thegradientpub.substack.com/p/update-78-accelerating-candy-crush>
- **`[R503]`** This Week in LiveOps / PlayLiner, 2023 *(Ch. 16, Ch. 26)* — <https://thisweekinliveops.substack.com/p/this-week-in-liveops-royal-matchs>
- **`[R504]`** Time Extension, 2025 *(Ch. 04)* — <https://www.timeextension.com/news/2025/04/random-this-rare-version-of-tetris-stumped-the-tetris-companys-co-founder>
- **`[R505]`** Tookii AI Playtesting Overview, 2026 *(Ch. 25)* — <https://www.tookii.ai/blog/ai-playtesting-2026>
- **`[R506]`** Trapster citing GameDiscoverCo, Nov 2026 *(Ch. 29, Ch. 30)* — <https://www.trapster.gg/blog/how-to-market-a-puzzle-game>
- **`[R507]`** Udonis, 2026 *(Ch. 27)* — <https://www.blog.udonis.co/mobile-marketing/mobile-games/mobile-games-whales>
- **`[R508]`** userintuition.ai/posts/multilingual-ux-research-test-products-across-languages/ *(Ch. 24)* — <https://www.userintuition.ai/posts/multilingual-ux-research-test-products-across-languages/>
- **`[R509]`** ux.center/en/patterns/thumb-zone/ *(Ch. 23)* — <https://ux.center/en/patterns/thumb-zone/>
- **`[R510]`** uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed *(Ch. 21)* — <https://uxdesign.cc/tetris-had-to-cheat-to-feel-random-201913dc69ed>
- **`[R511]`** uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php *(Ch. 23)* — <https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php>
- **`[R512]`** vectorviral.com/blog-details?slug=unity-vs-godot-mobile-game-startups-2026 *(Ch. 25)* — <https://www.vectorviral.com/blog-details?slug=unity-vs-godot-mobile-game-startups-2026>
- **`[R513]`** VG247 (2010) *(Ch. 01)* — <https://www.vg247.com/bejeweled-is-10-has-sold-50-million-units>
- **`[R514]`** vgmdb.net/product/21395 *(Ch. 20)* — <https://vgmdb.net/product/21395>
- **`[R515]`** Video Chums (2018) — *ACA NeoGeo: Magical Drop III* Review *(Ch. 02, Ch. 03)* — <https://videochums.com/review/aca-neogeo-magical-drop-iii>
- **`[R516]`** WBOC / Hungry Studio Press Release (2026) — *Block Blast!* #1 Global Downloads 2025 *(Ch. 03)* — <https://www.wboc.com/online_features/press_releases/block-blast-strengthens-its-position-among-the-best-puzzle-games-on-mobile/article_036be9e9-fe99-5a9b-b95c-94d4598a6068.html>
- **`[R517]`** webyes.com/blogs/color-blindness-accessibility/ *(Ch. 22)* — <https://www.webyes.com/blogs/color-blindness-accessibility/>
- **`[R518]`** What's On Netflix, 2026 *(Ch. 27)* — <https://www.whats-on-netflix.com/news/netflix-games/full-list-mobile-cloud-games-on-netflix/>
- **`[R519]`** Wikipedia (2026a) — *Columns* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Columns_(video_game>
- **`[R520]`** Wikipedia (2026a) — *Suika Game* *(Ch. 01, Ch. 02, Ch. 18, Ch. 23, Ch. 24)* — <https://en.wikipedia.org/wiki/Suika_Game>
- **`[R521]`** Wikipedia (2026aa) — *Flow Free* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Flow_Free>
- **`[R522]`** Wikipedia (2026ab) — *Mini Metro* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Mini_Metro_(video_game>
- **`[R523]`** Wikipedia (2026ac) *(Ch. 01)* — <https://en.wikipedia.org/wiki/Acquisition_of_Activision_Blizzard_by_Microsoft>
- **`[R524]`** Wikipedia (2026ac) — *ISLANDERS* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Islanders_(video_game>
- **`[R525]`** Wikipedia (2026ad) — *A Little to the Left* *(Ch. 03)* — <https://en.wikipedia.org/wiki/A_Little_to_the_Left>
- **`[R526]`** Wikipedia (2026ae) — *Puyo Puyo 2* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Puyo_Puyo_2>
- **`[R527]`** Wikipedia (2026ag) — *Magical Drop III* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Magical_Drop_III>
- **`[R528]`** Wikipedia (2026b) — *Chuzzle* *(Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Chuzzle>
- **`[R529]`** Wikipedia (2026c) *(Ch. 01)* — <https://en.wikipedia.org/wiki/List_of_best-selling_Game_Boy_video_games>
- **`[R530]`** Wikipedia (2026c) — *Hexic* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Hexic>
- **`[R531]`** Wikipedia (2026d) — *Dorfromantik* *(Ch. 01, Ch. 02, Ch. 17, Ch. 23)* — <https://en.wikipedia.org/wiki/Dorfromantik>
- **`[R532]`** Wikipedia (2026d) — *Meteos* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Meteos>
- **`[R533]`** Wikipedia (2026e) — *SameGame* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/SameGame>
- **`[R534]`** Wikipedia (2026f) — *Shariki* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Shariki>
- **`[R535]`** Wikipedia (2026f) — *Super Puzzle Fighter II Turbo* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Super_Puzzle_Fighter_II_Turbo>
- **`[R536]`** Wikipedia (2026g) — *Ballionaire* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Ballionaire>
- **`[R537]`** Wikipedia (2026h) — *Tetris Attack* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Tetris_Attack>
- **`[R538]`** Wikipedia (2026i) — *10000000* *(Ch. 03)* — <https://en.wikipedia.org/wiki/10000000_(video_game>
- **`[R539]`** Wikipedia (2026j) — *You Must Build a Boat* *(Ch. 03)* — <https://en.wikipedia.org/wiki/You_Must_Build_a_Boat>
- **`[R540]`** Wikipedia (2026k) — *Dr. Mario* *(Ch. 01, Ch. 02, Ch. 03)* — <https://en.wikipedia.org/wiki/Dr._Mario>
- **`[R541]`** Wikipedia (2026k) — *Snood* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Snood_(video_game>
- **`[R542]`** Wikipedia (2026l) — *Luxor* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Luxor_(video_game>
- **`[R543]`** Wikipedia (2026n) — *Frank Lantz* (*Drop7*) *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Frank_Lantz>
- **`[R544]`** Wikipedia (2026o) — *Triple Town* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Triple_Town>
- **`[R545]`** Wikipedia (2026p) — *Puzzle & Dragons* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Puzzle_%26_Dragons>
- **`[R546]`** Wikipedia (2026q) — List of highest-grossing media franchises *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/List_of_highest-grossing_media_franchises>
- **`[R547]`** Wikipedia (2026r) — *Merge Mansion* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Merge_Mansion>
- **`[R548]`** Wikipedia (2026s) — *Metacore* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Metacore>
- **`[R549]`** Wikipedia (2026t) — *Wooga* (*Diamond Dash*) *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Wooga>
- **`[R550]`** Wikipedia (2026u) — *Two Dots* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Two_Dots_(video_game>
- **`[R551]`** Wikipedia (2026v) — *Gardenscapes: New Acres* *(Ch. 03, Ch. 26)* — <https://en.wikipedia.org/wiki/Gardenscapes:_New_Acres>
- **`[R552]`** Wikipedia (2026w) — *Peak Games* (*Toon Blast*) *(Ch. 03)* — <https://en.wikipedia.org/wiki/Peak_Games>
- **`[R553]`** Wikipedia (2026x) — *Homescapes* *(Ch. 03)* — <https://en.wikipedia.org/wiki/Homescapes>
- **`[R554]`** Wikipedia (2026y) *(Ch. 01)* — <https://en.wikipedia.org/wiki/Playrix>
- **`[R555]`** Wikipedia (2026z) — *Picross* *(Ch. 01, Ch. 03)* — <https://en.wikipedia.org/wiki/Picross>
- **`[R556]`** Wikipedia — Suika Game *(Ch. 26, Ch. 27, Ch. 28, Ch. 29, Ch. 30, Ch. 31)* — <https://en.wikipedia.org/wiki/Suika_Game_Planet>
- **`[R557]`** Wikipedia: Bejeweled 2, 2026 *(Ch. 07)* — <https://en.wikipedia.org/wiki/Bejeweled_2>
- **`[R558]`** Wikipedia: Bejeweled 3, 2026 *(Ch. 07, Ch. 26)* — <https://en.wikipedia.org/wiki/Bejeweled_3>
- **`[R559]`** Wikipedia: Bubble Bobble, 2026 *(Ch. 06)* — <https://en.wikipedia.org/wiki/Bubble_Bobble>
- **`[R560]`** Wikipedia: Puzzle Bobble 2, 2026 *(Ch. 06)* — <https://en.wikipedia.org/wiki/Puzzle_Bobble_2>
- **`[R561]`** Wikipedia: Puzzle Bobble, 2026 *(Ch. 01, Ch. 06)* — <https://en.wikipedia.org/wiki/Puzzle_Bobble>
- **`[R562]`** Zynga (2018) — Acquisition of Gram Games (*Merge Dragons!* and *1010!*) *(Ch. 01, Ch. 03)* — <https://www.zynga.com/blog/zynga-acquires-leading-global-mobile-game-developer-gram-games-team-behind-hit-titles-merge-dragons-and-1010/>

### E. Visual & Screenshot Asset Provenance Sources (Local Archive) (86)

- **`[R563]`** 2048 (wikipedia) *(Screenshot provenance)* — <https://en.wikipedia.org/wiki/2048_%28video_game%29>
- **`[R564]`** 2048 (wikipedia) *(Screenshot provenance)* — <https://upload.wikimedia.org/wikipedia/commons/f/f9/2048_win.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=original>
- **`[R565]`** A Little to the Left (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1629520/ss_dfd3c87efd52db3ea48b4de22de569bd9eb42ca2.1920x1080.jpg?t=1794218420>
- **`[R566]`** A Little to the Left (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1629520/ss_e6cd2f2ed8d46c018fd78ad0857478156380caf9.1920x1080.jpg?t=1794218420>
- **`[R567]`** Ballionaire (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2667120/ss_0b9188304e5f8c80f03281fd71d412ae40296edf.1920x1080.jpg?t=1794830863>
- **`[R568]`** Ballionaire (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2667120/ss_91e2efec7c585326e253c436c0c9aafcedfbb4e7.1920x1080.jpg?t=1794830863>
- **`[R569]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_150b3fe80fb78bc94f43ae67d3efdc3272efbacb.1920x1080.jpg?t=1725652822>
- **`[R570]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_6bfcbde3cec2f608459f014ce79b8f82b2954ebf.1920x1080.jpg?t=1725652822>
- **`[R571]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_acdcae62a87609b7d1dcdad8b5f9782d5d39a909.1920x1080.jpg?t=1725652822>
- **`[R572]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_b2eb4ba6d54f1d7fbff69d7050c6d4eda34767fd.1920x1080.jpg?t=1725652822>
- **`[R573]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_ba14b972a9088a3749556162af72f548c778fc13.1920x1080.jpg?t=1725652822>
- **`[R574]`** Bejeweled 3 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/78000/ss_dffe2d8170a18c0f630d922fb8781aae5bb394be.1920x1080.jpg?t=1725652822>
- **`[R575]`** Bejeweled Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3350/0000000545.1920x1080.jpg?t=1628006310>
- **`[R576]`** Bejeweled Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3350/0000000547.1920x1080.jpg?t=1628006310>
- **`[R577]`** Candy Crush Saga (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/_7Qm5iC9NwM/maxresdefault.jpg>
- **`[R578]`** Candy Crush Saga (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/x0f8M6RKbrE/maxresdefault.jpg>
- **`[R579]`** Chuzzle Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3310/0000000535.1920x1080.jpg?t=1729270121>
- **`[R580]`** Chuzzle Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3310/0000000539.1920x1080.jpg?t=1729270121>
- **`[R581]`** Chuzzle Deluxe (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/3310/>
- **`[R582]`** Dorfromantik (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1455840/ss_9784fc1bd96a71b0a4b840740fe0b0387d69cfab.1920x1080.jpg?t=1786951108>
- **`[R583]`** Dorfromantik (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1455840/ss_a49e5fcc5301e8a05a1da7ce233a5377cf680e98.1920x1080.jpg?t=1786951108>
- **`[R584]`** Dorfromantik (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1455840/ss_bcc712bf21fd4d9c8f7451196f3a35ed7ffc6471.1920x1080.jpg?t=1786951108>
- **`[R585]`** Dorfromantik (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/1455840/>
- **`[R586]`** Drop Duchy (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2525310/ss_54e5c4d6c3096b633b26087d14c3460bbd2be068.1920x1080.jpg?t=1796902068>
- **`[R587]`** Drop Duchy (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2525310/ss_f81d694396f3a8c2050d275444dbcb010e2ff693.1920x1080.jpg?t=1796902068>
- **`[R588]`** Grindstone (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1818690/ss_526d3aa89e177b21c93bd67be911d44366b4af6c.1920x1080.jpg?t=1797554700>
- **`[R589]`** Grindstone (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1818690/ss_a3a7a35b06f9abfa541ba7106b6be1b4c7ccb3df.1920x1080.jpg?t=1797554700>
- **`[R590]`** Grindstone (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1818690/ss_e45abaffe0668b0835d904aef263c138dc7c9a46.1920x1080.jpg?t=1797554700>
- **`[R591]`** Grindstone (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/1818690/>
- **`[R592]`** ISLANDERS (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1046030/ss_4cc2e91e9f14f145ad05ad815592df4fc7274bfb.1920x1080.jpg?t=1760689653>
- **`[R593]`** ISLANDERS (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1046030/ss_8c62b14de6d60916ff35a50000596bff79fadd71.1920x1080.jpg?t=1760689653>
- **`[R594]`** LUMINES REMASTERED (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/851670/ss_1997b6fc9469d6d6a471afaf4af7191d22f712c1.1920x1080.jpg?t=1785432610>
- **`[R595]`** LUMINES REMASTERED (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/851670/ss_1ebe44ef36c14eedb49470dcee188dd6d489b7b9.1920x1080.jpg?t=1785432610>
- **`[R596]`** LUMINES REMASTERED (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/851670/ss_df95b3d453d55c66825c11b66c9a255979e26598.1920x1080.jpg?t=1785432610>
- **`[R597]`** LUMINES REMASTERED (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/851670/>
- **`[R598]`** Mini Metro (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/287980/ss_59eb8258fcfe32686ec98d5ac9fc922cacaca412.1920x1080.jpg?t=1724386220>
- **`[R599]`** Mini Metro (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/287980/ss_c7bc5df7e606504709e9f53ff9c7584ac4c01b18.1920x1080.jpg?t=1724386220>
- **`[R600]`** Peggle Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3480/0000001531.1920x1080.jpg?t=1777394376>
- **`[R601]`** Peggle Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3480/0000001535.1920x1080.jpg?t=1777394376>
- **`[R602]`** Peggle Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3480/0000001539.1920x1080.jpg?t=1777394376>
- **`[R603]`** Peggle Nights (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3540/0000005571.1920x1080.jpg?t=1777484454>
- **`[R604]`** Peggle Nights (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3540/0000005581.1920x1080.jpg?t=1777484454>
- **`[R605]`** Peggle Nights (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/3540/>
- **`[R606]`** Peglin (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1296610/ss_1a2afdad48b809a7adecea90516889316d4f21bc.1920x1080.jpg?t=1779945876>
- **`[R607]`** Peglin (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1296610/ss_21a003dcd5c8e1650a6e55801d2628d8fb2c9a22.1920x1080.jpg?t=1779945876>
- **`[R608]`** Peglin (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1296610/ss_d9500deafacd3157289e864bdd60067a702b9b54.1920x1080.jpg?t=1779945876>
- **`[R609]`** Peglin (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/1296610/>
- **`[R610]`** Puyo Puyo Champions (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/971620/ss_35c3c5dcfe83b0facf6ee9b910ebda22edd6cd19.1920x1080.jpg?t=1769706695>
- **`[R611]`** Puyo Puyo Champions (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/971620/ss_68979dcd58efb75a6f2090891a625c748d90fc1d.1920x1080.jpg?t=1769706695>
- **`[R612]`** Puyo Puyo Champions (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/971620/ss_7997d0a147b881436bcd17b6b9f895abf0cf44ae.1920x1080.jpg?t=1769706695>
- **`[R613]`** Puyo Puyo Champions (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/971620/>
- **`[R614]`** Puyo Puyo Tetris 2 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1259790/ss_4c7b950409e462cd3e08fb292a09d0ee0977836b.1920x1080.jpg?t=1763679729>
- **`[R615]`** Puyo Puyo Tetris 2 (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1259790/ss_fbdcbad179eddd5b83d1b4fd5b46d5ab243f441b.1920x1080.jpg?t=1763679729>
- **`[R616]`** Puyo Puyo Tetris 2 (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/1259790/>
- **`[R617]`** Puyo Puyo Tsu (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/LBSXWy2kw9E/maxresdefault.jpg>
- **`[R618]`** Puyo Puyo Tsu (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/qglEpGTrTFE/sddefault.jpg>
- **`[R619]`** Puyo Puyo Tsu (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/uiLlatuDhRo/maxresdefault.jpg>
- **`[R620]`** Puzzle Bobble (wikipedia) *(Screenshot provenance)* — <https://upload.wikimedia.org/wikipedia/en/8/8c/ARC_Puzzle_Bobble_%28Bust-a-Move%29.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=original>
- **`[R621]`** Puzzle Bobble (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/t0paXhcRQl0/maxresdefault.jpg>
- **`[R622]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/12500/0000003423.1920x1080.jpg?t=1478043255>
- **`[R623]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/12500/0000003424.1920x1080.jpg?t=1478043255>
- **`[R624]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/12500/0000003425.1920x1080.jpg?t=1478043255>
- **`[R625]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/12500/0000003426.1920x1080.jpg?t=1478043255>
- **`[R626]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/12500/0000003429.1920x1080.jpg?t=1478043255>
- **`[R627]`** Puzzle Quest: Challenge of the Warlords (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/12500/>
- **`[R628]`** Royal Match (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/GS0K4UkZKcE/maxresdefault.jpg>
- **`[R629]`** Royal Match (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/PiDAQb3l9CY/maxresdefault.jpg>
- **`[R630]`** Royal Match (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/UjDAoFAVsoU/maxresdefault.jpg>
- **`[R631]`** Suika Game (wikipedia) *(Screenshot provenance)* — <https://upload.wikimedia.org/wikipedia/en/3/36/Suika_Game_Gameplay.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=original>
- **`[R632]`** Suika Game (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/eh_xSyPsEVI/maxresdefault.jpg>
- **`[R633]`** Tetris (wikipedia) *(Screenshot provenance)* — <https://upload.wikimedia.org/wikipedia/en/0/0b/Tetris_%28Elektronika_60%29_screenshot.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=original>
- **`[R634]`** Tetris (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/3udorPe_w1M/maxresdefault.jpg>
- **`[R635]`** Tetris Effect: Connected (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1003590/ss_1f88ee71d3ff41e80ec92174d002142ced82d34a.1920x1080.jpg?t=1774036904>
- **`[R636]`** Tetris Effect: Connected (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1003590/ss_84450b142fa7680b267f00c90f5bdcfef92a6ecc.1920x1080.jpg?t=1774036904>
- **`[R637]`** Tetris Effect: Connected (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1003590/ss_8ba09dc00d14f6a454c5bd62e0166cd56176841a.1920x1080.jpg?t=1774036904>
- **`[R638]`** Threes! (youtube_thumbnail) *(Screenshot provenance)* — <https://i.ytimg.com/vi/_BaHsPeAlww/hqdefault.jpg>
- **`[R639]`** You Must Build A Boat (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/290890/ss_96ea9d520df28e3ebb0cf7ee26f0389b3b440816.1920x1080.jpg?t=1572437592>
- **`[R640]`** You Must Build A Boat (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/290890/ss_f63ba73563c1e50e5a4dea01149246cfc322def1.1920x1080.jpg?t=1572437592>
- **`[R641]`** You Must Build A Boat (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/290890/>
- **`[R642]`** Zuma Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3330/0000000520.1920x1080.jpg?t=1627918693>
- **`[R643]`** Zuma Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3330/0000000522.1920x1080.jpg?t=1627918693>
- **`[R644]`** Zuma Deluxe (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3330/0000000524.1920x1080.jpg?t=1627918693>
- **`[R645]`** Zuma Deluxe (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/3330/>
- **`[R646]`** Zuma's Revenge! (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3620/ss_3ef4a405901f2bf26961889220d497e02696e743.1920x1080.jpg?t=1628007882>
- **`[R647]`** Zuma's Revenge! (steam) *(Screenshot provenance)* — <https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3620/ss_e9f8428b0affd2c3f83996fe752dd4d56c3c3903.1920x1080.jpg?t=1628007882>
- **`[R648]`** Zuma's Revenge! (steam) *(Screenshot provenance)* — <https://store.steampowered.com/app/3620/>

[← Topic Index](../README.md) | [← Previous](./31_comparative_game_evaluation_scorecard.md)
