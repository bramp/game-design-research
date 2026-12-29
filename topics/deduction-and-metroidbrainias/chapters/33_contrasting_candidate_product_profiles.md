[← Topic Index](../README.md) | [← Previous](./32_engines_graph_tooling_automated_solvers_and_ai_governance.md) | [Next →](./34_small_indie_profile_execution_playbooks.md)

# Chapter 13: Contrasting Candidate Product Profiles — Five Strategic Blueprints Across Micro, Lean Boutique & AA Budgets

> **Disclaimer & Epistemic Hygiene:** Financial benchmarks in this chapter separate three evidence classes: **`Disclosed Actual`** (figures explicitly stated by developers, publishers, or public earnings transcripts), **`Third-Party Estimate`** (modeled unit/revenue figures from SteamDB, Gamalytic, Sensor Tower/VG Insights, or Boxleiter calculators), and **`Illustrative Model`** (standardized planning formulas used to compare risk-adjusted breakevens). No single product profile is universally optimal; this chapter treats greenlighting a deduction or metroidbrainia title as an **unresolved portfolio decision** contingent on budget, headcount, epistemic QA capacity, and risk tolerance.

## 1. Executive Framing: Why "Deduction Game" Is Not a Product Spec

Greenlighting a "deduction game" or a "metroidbrainia" without locking a **product profile** is one of the costliest pre-production errors in independent and mid-tier publishing. On storefronts, *Duck Detective: The Secret Salami* (\$9.99, built in six months, ~2-hour runtime), *The Roottrees are Dead* (\$19.99, archival browser search and family-tree deduction), *Chants of Sennaar* (\$19.99, two-developer linguistic stealth-puzzle tower), *Blue Prince* (\$29.99, eight-plus years of solo systems engineering blending mansion-drafting roguelite loops with layered meta-mysteries), and *Shadows of Doubt* (\$24.99, procedural voxel noir sandbox) share overlapping tags. Internally, they represent five radically different software architectures, playtest workloads, localization liabilities, streamer behaviors, and breakeven curves.

Consider the gap in **content-to-QA leverage** across those archetypes. In a traditional action roguelite, balancing a broken weapon takes an afternoon and affects run win-rate by a few percentage points. In a knowledge-gated mystery, a single ambiguous clue, an untranslatable pun, a color-only lock, or a corrupted procedural evidence chain halts **100% of player progression** and triggers refund requests or scathing Steam reviews. Equally decisive is the **zero-replayability paradox**: once a player solves *Return of the Obra Dinn* or *Outer Wilds*, they cannot un-know the twist—which compresses perceived hours-per-dollar on storefronts even while creating intense spectator demand to watch others solve it blind.

This chapter evaluates **five distinct candidate product profiles (A–E)** across **three budget tiers**:

- **Micro Tier (\$50K–\$150K | 1–3 developers):** Self-funded, micro-grant, or ultra-lean first-time studios targeting 9–18 month ship windows (representative midpoint: **\$100,000**).
- **Lean Boutique Tier (\$200K–\$650K | 3–6 developers):** Experienced indie teams or publisher-backed boutiques targeting 18–30 month cycles with dedicated UX/playtest QA and localization budgets (representative midpoint: **\$425,000**).
- **AA Tier (\$1.5M–\$4.0M | 8–20+ developers):** Mid-tier studios or venture/publisher-funded productions aiming for 3D visual fidelity, simultaneous multi-platform console launch, full voice acting, and multi-million-dollar reach (representative midpoint: **\$2,500,000**).

Across all 15 tier-by-profile combinations, the objective is to identify where unit economics, production complexity, discoverability, and epistemic risk align—and where well-intentioned teams routinely walk into mathematically fatal scope traps.

---

## 2. The Five Candidate Product Profiles (A–E)

Each profile is defined by its **primary epistemic loop** (what the player physically manipulates to convert observation into validated knowledge), its **state-verification contract**, and its **representative benchmark anchors**.

### Profile A: Compact Cloze-Slot / Tableau Forensic Mystery
- **Anchor Titles:** *The Case of the Golden Idol* (2022, Color Gray Games), *The Rise of the Golden Idol* (2024), *Duck Detective: The Secret Salami* (2024) & *The Ghost of Glamping* (2025, Happy Broccoli Games), and—at the upper multi-year craft ceiling—*Return of the Obra Dinn* (2018, Lucas Pope).
- **Core Loop & Epistemic Contract:** The player inspects discrete frozen tableaux or tightly bounded dioramas, harvests noun/verb/identity tokens (or faces/causes/fates), and populates structured fill-in-the-blank ("cloze") sentences or logbook matrices. Verification is batched (e.g., *Obra Dinn*'s rule-of-three confirmation lock or *Golden Idol*'s complete-scroll check) to prevent random slot-guessing while giving crisp mastery feedback ([Game Developer, 2023](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)).
- **Why It Works Commercially:** Extreme clarity on Steam capsules and 30-second trailers, natural episodic DLC expandability (*Golden Idol*'s two 2023 DLCs and *Rise*'s four-chapter 2025 *Detective Pass*), and clean modular production—each case can be built, blind-tested, and localized independently.
- **Hidden Vulnerability:** Writing airtight multi-clue logic chains without a single unfair "leap" takes far longer than artists expect. *Obra Dinn* required roughly **4.5 years** of solo development (`Disclosed Actual`, [Game Developer, 2019](https://www.gamedeveloper.com/design/watch-lucas-pope-discuss-the-making-of-i-return-of-the-obra-dinn-i-)), whereas Happy Broccoli shipped *Duck Detective* in **6 months** (`Disclosed Actual`, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Duck_Detective:_The_Secret_Salami)) specifically by compressing runtime to ~2 hours and accepting a \$9.99 MSRP.

### Profile B: OS Desktop / Archival Search & Genealogy Mystery
- **Anchor Titles:** *Her Story* (2015, Sam Barlow), *Hypnospace Outlaw* (2019, Tendershoot / No More Robots), *The Operator* (2024, Bureau 81), and *The Roottrees are Dead* (free itch.io 2023; commercial Steam Jan 2025, Evil Trout Inc.).
- **Core Loop & Epistemic Contract:** The game *is* a diegetic workstation, database, search engine, fax/photo archive, or simulated 1990s web browser. Players formulate their own query strings, cross-reference dates, documents, emails, and audio/video records, and record conclusions in a family tree, terminal ticket, or mental model. There is minimal character locomotion, physics, or 3D camera overhead.
- **Why It Works Commercially:** Highest engineering-to-narrative efficiency in the entire genre. *The Roottrees are Dead* transitioned from a free browser jam hit (\$2K–\$3K tips, `Disclosed Actual`) to a Godot commercial rebuild crossing **>\$1M revenue and >100,000 copies sold** (`Disclosed Actual`, [How To Market A Game, 2025](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)), while *The Operator* (built by two French developers) achieved **44,000 copies and \$506,200 gross in Month 1** (`Disclosed Actual`, [WNHub / GameDiscoverCo, 2024](https://wnhub.io/news/investment/item-45140)).
- **Hidden Vulnerability:** High **text-localization cost** (thousands of archival words, search synonyms, punctuation rules, and cross-referenced clues must work cleanly in CJK, French, German, and Spanish), weak visual pop in muted auto-playing storefront GIFs, and limited controller/Steam Deck ergonomics without bespoke virtual-cursor UX.

### Profile C: Spatial / Linguistic / Rule-Discovery Metroidbrainia
- **Anchor Titles:** *Outer Wilds* (2019, Mobius Digital / Annapurna), *Tunic* (2022, Isometricorp / Finji), *Chants of Sennaar* (2023, Rundisc / Focus Entertainment), *Lorelei and the Laser Eyes* (2024, Simogo / Annapurna), and *Riven* (1997 original / 2024 Cyan remake).
- **Core Loop & Epistemic Contract:** Progression locks are *cognitive rather than mechanical*. The player already possesses every verb needed to finish the game on minute one (walking, translating, observing time loops, reading a manual, entering keypad codes), yet can only traverse deeper layers after decoding the world's physical rules, grammar, or symbol systems ([Game Developer, 2023](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar); [Simogo, 2024](https://simogo.com/work/loreleiandthelasereyes/)).
- **Why It Works Commercially:** Highest cultural prestige, video-essay longevity, and BAFTA/GOTY ceiling. *Outer Wilds* holds **107,693 Steam reviews at 95.6% positive** (`Disclosed Actual` storefront metric, [SteamDB, 2026](https://steamdb.info/app/753640/charts/)) and *Chants of Sennaar* holds **~32,558 total reviews** (~98% English positive, [Steam, 2026](https://store.steampowered.com/app/1931770/Chants_of_Sennaar/); [IsThereAnyDeal, 2026](https://isthereanydeal.com/game/chants-of-sennaar/info/)). Visual worldbuilding photographs brilliantly in trailer thumbnails and rewards \$19.99–\$29.99 prestige pricing.
- **Hidden Vulnerability:** Brutal **interconnected dependency risk**. One confusing landmark, camera sightline failure, or puzzle bottleneck stalls players across an entire open region—unlike Profile A/B where a stuck player can switch cases or search terms. Development timelines frequently blow past three years (*Tunic* took **7 years**, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Tunic_(video_game))).

### Profile D: Roguelike-Hybrid Knowledge-Gated Mystery
- **Anchor Titles:** *Blue Prince* (2025, Dogubomb / Raw Fury) and compact narrative-loop cousins such as *Overboard!* (2021, inkle).
- **Core Loop & Epistemic Contract:** Wraps an overarching hand-authored knowledge mystery inside a **repeatable run structure** (card/room drafting, resource management, timed daily resets, or branching social alibi loops). Each run fails gracefully yet permanently expands the player's notebook, persistent meta-unlocks, and cross-run hypotheses.
- **Why It Works Commercially:** Directly solves the genre's two biggest commercial drags: **low perceived runtime** and **anti-streamer friction**. *Blue Prince* reached **>2,000,000 players worldwide** by September 2025 across Steam, Day-1 Xbox Game Pass, and PlayStation Plus Extra/Premium (`Disclosed Actual`, [Trapster, 2025](https://www.trapster.gg/blog/how-to-market-a-puzzle-game); [GamingTrend, 2025](https://gamingtrend.com/news/blue-prince-to-launch-on-ps5-and-xbox/)), with **18.5h main / 36.5h extra / 104.5h completionist** runtimes ([Deku Deals, 2026](https://www.dekudeals.com/items/blue-prince)). Crucially, roguelike framing draws massive non-puzzle creator audiences (e.g., Northernlion, [GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)).
- **Hidden Vulnerability:** **Dual-genre failure modes.** Teams must balance *both* a rewarding systemic roguelite economy *and* a fair, non-RNG-starved mystery graph. If RNG withholds the two specific rooms a player needs to test a hypothesis for 10 consecutive runs, mystery fans rebel; *Blue Prince* required **8+ years** of solo iteration to tune that intersection ([GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)).

### Profile E: Systemic / Procedural Noir Detective Sandbox
- **Anchor Titles:** *Shadows of Doubt* (Early Access 2023; 1.0 Sept 2024, ColePowered Games / Fireshine Games).
- **Core Loop & Epistemic Contract:** Every citizen has a simulated job, schedule, apartment, fingerprint, passcode, receipt trail, and social graph inside a procedurally generated city. Crimes occur dynamically, and players break into flats, dust prints, inspect CCTV, and file arrests against an open-ended city simulation.
- **Why It Works Commercially:** Virtually **infinite replayability**, emergent clip-worthy anecdotes for TikTok/YouTube/Twitch, and evergreen back-catalog durability. *Shadows of Doubt* commands **28.9 hours average playtime** (`Third-Party Estimate`, [Gamalytic, 2026](https://gamalytic.com/game/986130)), ~18,100 Steam reviews at ~82% positive, and was explicitly highlighted on EG7's Q2 2026 earnings call as a core Fireshine back-catalog revenue driver (`Disclosed Actual` qualitative disclosure, [EG7 Q2 2026 Transcript, 2026](https://stockanalysis.com/quote/sto/EG7/transcripts/541495-q2-2026/)).
- **Hidden Vulnerability:** **Combinatorial state-corruption risk.** Unlike hand-crafted mysteries tested end-to-end by humans, procedural murder generators can drop unlinked evidence, inaccessible NPC apartments, or broken arrest forms—driving *Shadows of Doubt*'s Metacritic score down to **69** and generating harsh console-launch bug criticism ([DLCompare, 2026](https://www.dlcompare.com/games/100014538/buy-shadows-of-doubt-steam-key); [CGMagOnline, 2024](https://www.cgmagonline.com/review/game/shadows-of-doubt-console-review/)).

---

## 3. Budget Envelopes & Unit-Economics Baseline

Before scoring profiles, every studio must convert gross headline price into **actual developer bank-account cash**. Following the repository's standardized baseline from our [Indie Marketing & Publishing Playbook](../../indie-marketing-publishing/README.md) (`Illustrative Model`), a self-published Steam SKU retains roughly **\$0.365 in net developer cash per \$1.00 of US MSRP** across its first 24 months once regional pricing (~15–20% blended drag), VAT/sales tax (~8–10%), refunds (~8–12%), Valve's 30% platform fee, and launch/seasonal discounting (20–40% average blended discount) are deducted.

For transparent sensitivity comparison, remember how that compares against two commonly misread industry benchmarks:
- **Zero-Discount Full-Price Gross-to-Dev (`Third-Party Estimate`):** GameDiscoverCo's classic August 2020 breakdown puts US/global full-price returns at ~9%, VAT at ~8.5%, and Steam's 30% cut, yielding **57.75% of headline gross** (`0.91 × 0.906 × 0.70 ≈ 0.5775`, [GameDiscoverCo, 2020](https://newsletter.gamediscover.co/p/game-refunds-and-the-hidden-costs)). Teams who budget off `$0.58` per MSRP dollar routinely under-estimate unit breakeven by **37%** because Steam revenue occurs heavily during regional-priced seasonal sales.
- **Publisher-Funded Reality (`Illustrative Model`):** A typical indie publisher recoup deal takes 100% of net platform receipts until development advances and QA/marketing costs are recouped, then splits 50/50 (or 70/30 pre-recoup to publisher) thereafter. Thus, **a publisher lowers your cash loss risk but roughly doubles unit requirements before your studio earns post-launch royalties**—with rare outlier deals like Finji's reported ~20% return structure on *Tunic* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Adam_Saltsman)).
- **Third-Party Developer Net Range:** Trapster and GameDiscoverCo benchmark modern indie developer net at **30%–50% of headline gross**, pre-publisher split ([Trapster, 2026](https://www.trapster.gg/blog/how-much-do-indie-games-make)).

### Standardized Breakeven Units Table (`Illustrative Model` — Self-Published Steam, \$0.365 Cash Yield / \$1 MSRP)

*(Per-unit cash yield shown in parentheses: Low = −25% stress case at \$0.2738/\$1 from heavy bundles/deep discounts; Base = \$0.365/\$1; High = +25% case at \$0.4563/\$1 from shallow discounting and US/EU full-price mix.)*

| Budget Envelope | \$9.99 (\$3.65) | \$14.99 (\$5.47) | \$17.99 (\$6.57) | \$19.99 (\$7.30) | \$24.99 (\$9.12) | \$29.99 (\$10.95) | \$39.99 (\$14.60) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Micro Low (\$50K)** | 13,713 | 9,139 | 7,615 | 6,853 | 5,482 | 4,568 | 3,426 |
| **Micro Mid (\$100K)** | 27,425 | 18,278 | 15,230 | 13,706 | 10,964 | 9,136 | 6,852 |
| **Micro High (\$150K)** | 41,138 | 27,416 | 22,844 | 20,559 | 16,445 | 13,704 | 10,277 |
| **Lean Low (\$200K)** | 54,850 | 36,555 | 30,459 | 27,411 | 21,927 | 18,271 | 13,703 |
| **Lean Mid (\$425K)** | 116,555 | 77,678 | 64,724 | 58,249 | 46,594 | 38,826 | 29,117 |
| **Lean High (\$650K)** | 178,261 | 118,801 | 98,990 | 89,086 | 71,262 | 59,381 | 44,532 |
| **AA Low (\$1.5M)** | 411,371 | 274,156 | 228,438 | 205,583 | 164,450 | 137,032 | 102,766 |
| **AA Mid (\$2.5M)** | 685,618 | 456,926 | 380,730 | 342,638 | 274,083 | 228,387 | 171,276 |
| **AA High (\$4.0M)** | 1,096,988 | 731,081 | 609,167 | 548,220 | 438,532 | 365,419 | 274,042 |

> **Macro Survivorship Reality Check (`Third-Party Estimate`):** According to Chris Zukowski and VG Insights' 2025 Steam analysis, **20,282 games released on Steam in 2025** and only **608 (2.99%) reached 1,000 reviews**; **Puzzle titles succeeded at 0.34% (14 of 4,022)** and **Point & Click at 0.18% (3 of 1,658)** ([How To Market A Game, 2026](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)). Using a conservative 30–60× review-to-sales multiplier ([Trapster, 2026](https://www.trapster.gg/blog/how-much-do-indie-games-make)), **1,000 reviews implies roughly 30,000–60,000 paid copies**. Notice immediately how forgiving **Micro Mid (\$100K) at \$14.99–\$17.99** is (15K–18K units, ~350–600 reviews) versus **AA Mid (\$2.5M) at \$24.99** (274K units, ~5,500–9,000 reviews)—a threshold achieved by fewer than **0.5%** of Steam launches.

Meanwhile, the top-50 new Steam games' units-weighted median price compressed **20% from \$19.50 (Feb 2023) to \$15.64 (Oct 2025)** (`Third-Party Estimate`, [Trapster, 2025](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)). Deduction titles only defy that compression when they earn **prestige craft signals** (*Obra Dinn*, *Chants of Sennaar*, *Lorelei*) or **high-hour replay loops** (*Blue Prince*, *Shadows of Doubt*).

---

## 4. 16-Dimension Side-by-Side Comparison Matrix

The table below contrasts Profiles A–E directly across 16 product, engineering, QA, commercial, and post-launch dimensions at each profile's **native sweet-spot scope**.

| # | Dimension | Profile A: Cloze-Slot / Tableau | Profile B: OS / Archival Search | Profile C: Spatial / Linguistic MB | Profile D: Roguelike-Hybrid | Profile E: Procedural Noir Sandbox |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Primary Player Fantasy** | Forensic reconstruction of a frozen crime scene | Armchair archivist cracking a real-feeling database | Explorer unlocking an alien world, rule, or language | Mastermind decoding a shifting estate or loop | Living noir detective in an unscripted city |
| 2 | **Core Epistemic Verb** | Match & verify structured tokens / fates | Query, filter, cross-reference & tag records | Observe rules, translate glyphs, test hypotheses | Draft/loop, gather clues across failed runs | Investigate, track schedules, match physical forensics |
| 3 | **State Verification Model** | Batched cloze/triad lock (exact match) | Freeform tree / terminal check or implicit end | Diegetic world lock, keypad, or translation check | Hybrid: room triggers + exact meta-vault checks | Dynamic NPC culprit/motive matching |
| 4 | **Target MSRP Band** | \$9.99–\$19.99 | \$13.99–\$19.99 | \$19.99–\$29.99 | \$19.99–\$29.99 | \$19.99–\$34.99 |
| 5 | **Typical Main Runtime** | 2–12 hours | 3–15 hours | 8–20 hours | 15–40+ hours (100h+ meta) | 20–50+ hours (open-ended) |
| 6 | **Core Art & Asset Burden** | High illustration/diorama density; low rigging | Low 3D; high UI, typography, photo/FMV prep | High 3D/2D environment & environmental storytelling | High modular room/prop kit + UI clarity | Moderate voxel/low-poly + massive city sim assets |
| 7 | **Engineering Complexity** | Low–Moderate (UI state, save/logbook, locks) | Low–Moderate (search index, OS shell, video/text) | High (custom physics, shaders, camera, rules) | Very High (RNG drafting + persistent meta state) | Extreme (NPC AI schedules, murder gen, pathing) |
| 8 | **Narrative Dependency** | Very High (tight case plots, red herrings) | Extreme (document prose *is* the whole game) | Low–Moderate (environmental, mythic, concise) | High (layered lore spread over dozens of runs) | Low (emergent anecdotes; weak handcrafted plot) |
| 9 | **Primary Failure Mode** | Moon-logic clue leaps or brute-forceable slots | Dead-end search keywords or wall-of-text fatigue | Sightline confusion; unrecoverable player stall | RNG starves mystery clue for hours; player burnout | Soft-locked murders, broken clues, console bugs |
| 10 | **QA & Automated Solver Fit** | Excellent (unit-testable DAGs & cloze constraints) | Good (keyword coverage matrix + link validator) | Difficult (requires heavy human spatial playtesting) | Very Difficult (combinatorial seed + meta tests) | Brutal (infinite emergent edge cases & repro hell) |
| 11 | **Localization Liability** | Moderate–High (idioms, names, slot grammar) | Very High (full-text search stems, cultural nuances) | Low–Moderate (if symbolic/conlang, *Sennaar* style) | High (wordplay/puns in lore puzzles risk breaking) | Moderate (template strings; lighter handcrafted text) |
| 12 | **Color / Audio Accessibility Risk** | Low–Moderate (icon + text backups easy) | Low (text/transcript friendly; high contrast) | High (*The Witness* color/audio hard locks) | Moderate–High (*Blue Prince* v1.0 colorblind friction) | Moderate (visual clutter; sound cues need subtitles) |
| 13 | **Steam Deck / Console Porting** | Excellent (pointer + d-pad snap UI; Switch gold) | Challenging (tiny text & typing hurt Deck/console) | Good–Excellent (native controller world navigation) | Excellent (controller-friendly drafting & camera) | Poor–Risky (CPU/RAM spikes, complex UI, bugs) |
| 14 | **Spoiler Sensitivity** | High (twist/culprit revealed by ending frames) | Very High (single query can unlock final video) | High (knowledge gates collapse if spoiled) | Moderate (early runs vary; deep vault secrets spoil) | Very Low (unique seeds make every murder fresh) |
| 15 | **Streamer & Creator Synergy** | Very High ("watch them deduce this case!") | Moderate (chat reading speed vs. streamer lag) | Very High (co-solving, video essays, emotional arcs) | Peak (roguelite creators + mystery theorists merge) | High (chaotic emergent clips & roleplay series) |
| 16 | **Post-Launch Monetization Ceiling** | Excellent (episodic DLC *Detective Pass*, Netflix) | Good (sequel engine reuse, standalone DLC case) | Moderate (1 major expansion max, e.g. *Echoes*) | High (expansions, Switch 2/console, merch, sub) | Very High (workshop mods, city packs, back catalog) |

---

## 5. Complete 15-Cell Tier × Profile Feasibility & Portfolio Score Matrix

To evaluate all 15 tier-by-profile combinations objectively, each cell is scored on a **100-point Portfolio Fit Composite** across six weighted criteria (weights sum strictly to **100**, raw sub-scores `1.0–5.0`):

1. **Unit-Economics & Breakeven Safety (20 pts):** How realistic is midpoint breakeven at `$0.365` cash yield vs. historical genre review/unit ceilings?
2. **Schedule & Scope Risk (20 pts):** Probability of shipping feature-complete inside the tier's target timeline without running out of cash.
3. **Production Complexity & QA Burden (15 pts):** Manageability of puzzle-graph testing, bug density, localization, and console port risk inside tier headcount.
4. **Market Differentiation & Discoverability (15 pts):** Storefront hook strength, Steam tag clarity, capsule readability, and press/fest appeal.
5. **Streamer / Demo Compatibility (15 pts):** Ability to cut a spoiler-safe demo and sustain Twitch/YouTube viewing momentum.
6. **Ceiling & Post-Launch Expansion (15 pts):** Long-tail upside via DLC, ports, subscription buyouts (Game Pass / PS Plus / Netflix), and franchise equity.

### Exact Weighted Scores & Portfolio Verdicts (All 15 Combinations)

*(All midpoint breakevens use `Illustrative Model` at `$0.365` cash yield per `$1.00` US MSRP; stress range spans +25% high-yield to −25% low-yield. Raw tuple order: `[Econ, Sched, QA, Diff, Stream, Ceil]`.)*

| Profile | Budget Tier | Midpoint Budget | Target MSRP | Base Breakeven Units (Low–High Stress) | Raw Scores (1–5) | Composite (/100) | Verdict & Primary Risk Driver |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | :--- |
| **A: Cloze-Slot / Tableau** | **Micro** | \$100K | \$14.99 | **18,278** (14,622–24,370) | `[4.8, 4.6, 4.5, 3.6, 4.1, 3.3]` | **84.1** | **Strong Go** — Fast validation; crowded cozy-mystery capsules demand sharp art hook |
| **A: Cloze-Slot / Tableau** | **Lean Boutique** | \$425K | \$17.99 | **64,724** (51,780–86,299) | `[4.4, 4.5, 4.3, 4.2, 4.4, 4.2]` | **86.9** | **Benchmark Pick** — Best risk-adjusted ROI; funds 12–20 cases, hints, L10n & DLC pipe |
| **A: Cloze-Slot / Tableau** | **AA** | \$2.5M | \$24.99 | **274,083** (219,266–365,443) | `[2.4, 3.4, 3.3, 4.1, 4.2, 4.3]` | **70.9** | **Caution / Overbuilt** — Hard to justify \$2.5M budget for static tableaux |
| **B: OS / Archival Search** | **Micro** | \$100K | \$14.99 | **18,278** (14,622–24,370) | `[4.7, 4.5, 4.4, 3.8, 3.5, 3.4]` | **82.1** | **Strong Go** — Lowest engine overhead; watch CJK/L10n & Deck UX |
| **B: OS / Archival Search** | **Lean Boutique** | \$425K | \$19.99 | **58,249** (46,599–77,665) | `[4.2, 4.3, 4.1, 4.2, 3.8, 4.0]` | **82.3** | **Strong Go** — Great for voice/art upgrade & *Roottrees*-scale archive depth |
| **B: OS / Archival Search** | **AA** | \$2.5M | \$24.99 | **274,083** (219,266–365,443) | `[2.0, 2.9, 3.0, 3.9, 3.7, 3.8]` | **62.8** | **Avoid (Unless FMV Prestige)** — Only works with A-list cinema/sub buyout |
| **C: Spatial / Linguistic MB** | **Micro** | \$100K | \$17.99 | **15,230** (12,184–20,306) | `[3.7, 2.5, 2.6, 4.3, 4.3, 3.9]` | **70.1** | **High Variance** — Feasible *only* as tiny single-tower/room micro-diorama |
| **C: Spatial / Linguistic MB** | **Lean Boutique** | \$425K | \$24.99 | **46,594** (37,276–62,126) | `[4.1, 3.6, 3.4, 4.8, 4.7, 4.7]` | **83.6** | **Flagship Upside** — Sweet spot for *Sennaar*-tier art, sound & QA polish |
| **C: Spatial / Linguistic MB** | **AA** | \$2.5M | \$29.99 | **228,387** (182,710–304,516) | `[2.8, 3.0, 2.9, 4.9, 4.8, 4.9]` | **75.7** | **Prestige Bet** — Requires *Outer Wilds*/*Witness* craft & sub-deal anchor |
| **D: Roguelike-Hybrid** | **Micro** | \$100K | \$17.99 | **15,230** (12,184–20,306) | `[3.2, 2.2, 2.0, 4.1, 4.4, 4.1]` | **65.4** | **Trap Unless 2D Narrative** — *Overboard!*-scale OK; *Blue Prince*-scale fatal |
| **D: Roguelike-Hybrid** | **Lean Boutique** | \$425K | \$24.99 | **46,594** (37,276–62,126) | `[3.9, 3.3, 3.0, 4.7, 4.9, 4.8]` | **81.0** | **High-Upside Challenger** — Top streamer ceiling; strict 2-genre playtest gates |
| **D: Roguelike-Hybrid** | **AA** | \$2.5M | \$29.99 | **228,387** (182,710–304,516) | `[2.6, 3.1, 2.8, 4.8, 4.9, 5.0]` | **75.3** | **Hit-Driven Bet** — Highest breakout ceiling if Game Pass / PS Plus offsets risk |
| **E: Procedural Noir Sandbox** | **Micro** | \$100K | \$19.99 | **13,706** (10,965–18,274) | `[2.1, 1.1, 1.0, 4.2, 4.2, 3.7]` | **52.1** | **Do Not Fund** — Mathematically catastrophic sim + bug QA burden |
| **E: Procedural Noir Sandbox** | **Lean Boutique** | \$425K | \$24.99 | **46,594** (37,276–62,126) | `[3.0, 2.0, 1.7, 4.6, 4.5, 4.6]` | **66.2** | **Extreme Risk** — Needs Early Access patience & multi-year bug triage |
| **E: Procedural Noir Sandbox** | **AA** | \$2.5M | \$34.99 | **195,751** (156,601–261,001) | `[2.7, 2.8, 2.4, 4.7, 4.6, 4.9]` | **71.8** | **Specialist Only** — Viable *only* with dedicated systems QA + EA runway |

*(Formula verification: `Composite = Σ (Raw_i / 5.0) × Weight_i` with weights `[20, 20, 15, 15, 15, 15]`, sum = 100. For example, Profile A Lean Boutique = `(4.4/5×20) + (4.5/5×20) + (4.3/5×15) + (4.2/5×15) + (4.4/5×15) + (4.2/5×15) = 17.6 + 18.0 + 12.9 + 12.6 + 13.2 + 12.6 = 86.9`.)*

---

## 6. Deep-Dive Portfolio Tradeoffs by Budget Tier

### 6.1 Micro Tier (\$50K–\$150K | 1–3 Developers): Ruthless Certainty Over Spectacle
At \$100K, your absolute superpower is **low breakeven gravity**: selling **13,706 to 18,278 copies** at \$14.99–\$19.99 recovers direct budget (`Illustrative Model`). Both **Profile A (84.1)** and **Profile B (82.1)** thrive here because their asset pipelines are flat, modular, and easy to pivot during testing. Happy Broccoli's pivot to *Duck Detective* in six months (`Disclosed Actual`) and Bureau 81's two-person *The Operator* (`44K copies Month 1`, `Disclosed Actual`, [WNHub, 2024](https://wnhub.io/news/investment/item-45140)) prove micro teams can reach profitability rapidly—*provided* they ruthlessly avoid 3D open worlds or procedural simulations.

Conversely, **Profile E Micro (52.1)** is a textbook graveyard. Even if a brilliant solo coder builds a procedural crime city prototype in Unity over a weekend, making NPC schedules, fingerprints, locked-door states, dialogue flags, and arrest validation bulletproof across ten thousand seeds routinely consumes three years of full-time QA—burning \$100K before Early Access even begins. Notice the hidden trap inside **Profile C Micro (70.1)** and **Profile D Micro (65.4)** too: anecdotal solo miracles like *Obra Dinn* (4.5 yrs), *Tunic* (7 yrs), and *Blue Prince* (8+ yrs) succeeded **because their creators absorbed vast unbudgeted sweat equity** (often cross-subsidized by prior hits or savings) rather than living inside a \$100K cash envelope ([Game Developer, 2019](https://www.gamedeveloper.com/design/watch-lucas-pope-discuss-the-making-of-i-return-of-the-obra-dinn-i-); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Tunic_(video_game)); [GamesIndustry.biz, 2025](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)). Never budget a funded team assuming a solo auteur's timeline equals a salaried team's cost.

### 6.2 Lean Boutique Tier (\$200K–\$650K | 3–6 Developers): The Genre's Golden Zone
This is the **highest risk-adjusted tier in deduction and metroidbrainia design**. At \$425K midpoint, breakeven sits between **46,594 units (\$24.99)** and **64,724 units (\$17.99)** (`Illustrative Model`)—an ambitious but demonstrably reachable bar for top-decile releases: *The Case of the Golden Idol* (`Third-Party Estimate`: 191K–491K Steam units, [Gamalytic, 2026](https://gamalytic.com/game/1677770); [Sensor Tower/VGI, 2026](https://app.sensortower.com/vgi/game/the-case-of-the-golden-idol)), *The Roottrees are Dead* (`Disclosed Actual`: >100K units / >\$1M, [HTMAG, 2025](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)), and *Chants of Sennaar* (`Third-Party Estimate`: ~1.59M units at 32.5K reviews, [Steam Revenue Calculator, 2026](https://steam-revenue-calculator.com/app/1931770/chants-of-sennaar)) all operated at tiny-to-lean core headcounts.

Why does Lean Boutique beat Micro on **Profile A (86.9 vs. 84.1)** and jump **+13.5 points on Profile C (83.6 vs. 70.1)** and **+15.6 points on Profile D (81.0 vs. 65.4)**? Because the extra **\$325K** buys the exact four capabilities that separate cult curiosities from breakout hits:
1. **Dedicated blind-playtest operations & external QA** (eliminating single-clue moon logic before launch).
2. **Cohesive art direction & UI ergonomics** (moving from programmer art to museum-grade readability like *Chants of Sennaar* or *Lorelei*).
3. **Full multi-language localization + colorblind/accessibility engineering** (avoiding post-launch backlash like *Blue Prince*'s missing color-assist mode prior to Patch 1.7, [Steam News, 2026](https://store.steampowered.com/news/app/1569580/view/686378575516926242)).
4. **DLC / Steam Deck / Console readiness** (*Golden Idol*'s *Redux* Unity port unlocked Netflix Games & Switch physical carts, [Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)).

### 6.3 AA Tier (\$1.5M–\$4.0M | 8–20+ Developers): Prestige Ceiling, Brutal Math
At **\$2.5M midpoint**, a self-published Steam launch requires **228,387 units at \$29.99** or **274,083 units at \$24.99** just to break even (`Illustrative Model`)—*before* accounting for publisher recoup or marketing spends above baseline. Only one category of pure puzzle/metroidbrainia historically clears that bar comfortably: **iconic generational leaps** like *The Witness* (**~\$6M budget**, **>100,000 copies / >\$5M gross Week 1**, `Disclosed Actual`, [Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Witness_(2016_video_game)); [IndieMakerList, 2026](https://indiemakerlist.com/p/jonathan-blow/)), *Outer Wilds* (**>2M copies pre-DLC**, `Disclosed Actual`/Wikipedia, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Outer_Wilds)), or **subscription-de-risked hybrids** like *Blue Prince* (Day-1 Game Pass + PS Plus Extra/Premium, [GamingTrend, 2025](https://gamingtrend.com/news/blue-prince-to-launch-on-ps5-and-xbox/)).

Notice the stark penalty AA imposes on **Profile B (62.8)** and **Profile A (70.9)**: spending \$2.5M on a desktop database or 2D cloze mystery destroys operating leverage unless celebrity FMV casting, bespoke music, or a major streaming-platform buyout subsidizes the bill (comparable to Sam Barlow's *Immortality* landing Netflix Games mobile distribution in Nov 2022, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Immortality_(video_game))). Conversely, **Profile E AA (71.8)** is the *only* tier where a procedural noir detective sandbox acquires enough dedicated systems QA engineers, automation fuzzers, and console optimization specialists to reliably avoid a 69-Metacritic launch defect spiral.

---

## 7. Three De-Risked Hybrid Wedges

Senior PMs rarely have to accept a pure profile's worst weakness. By grafting two complementary strengths while discarding expensive fat, teams unlock superior risk-adjusted **hybrid wedges**:

### Wedge 1: A + B — "The Forensic Archivist" (\$120K–\$350K)
- **Design Synthesis:** Combines **Profile B's** ultra-cheap document/database browsing & search index with **Profile A's** crisp cloze-sentence/portrait verification lock. Instead of freeform text endings (which risk *Her Story*-style ambiguity), every discovered memo feeds a tight *Obra Dinn*/*Roottrees* verification board.
- **Why It De-Risks Production:** Zero 3D navigation, instant automated solver verification on the evidence graph, and easy episodic DLC packs (each pack adds a new folder of files + 1 tableau).
- **Primary Trap to Watch:** Text bloat—enforce a strict word-count ceiling per document so players scan rather than skim novels, and build a unified glossary for search synonyms to keep localization affordable.

### Wedge 2: A + C — "The Compact Linguistic Diorama" (\$250K–\$550K)
- **Design Synthesis:** Shrinks **Profile C's** sprawling open world into 5–7 self-contained isometric or fixed-camera diorama stages, where players translate symbolic rules/glyphs (*Chants of Sennaar*) and lock meanings via **Profile A's** visual notebook slots.
- **Why It De-Risks Production:** You earn *Sennaar*'s iconic trailer screenshots, Steam capsule magnetism, and low text-localization liability (symbolic conlangs bypass most idiom translation!) while bounding QA strictly to one diorama at a time—completely eliminating open-world soft-lock spaghetti.
- **Primary Trap to Watch:** Over-engineering stealth or combat filler; cut non-deductive action verbs early so puzzle flow never stalls on twitch frustration.

### Wedge 3: B + D — "The Run-Structured Archival Loop" (\$200K–\$450K)
- **Design Synthesis:** Wraps **Profile B's** low-cost archival terminal or suspect-interview OS inside **Profile D's** finite timed shift or shift-reset roguelite loop (e.g., 20-minute shift windows where you can only inspect 6 dossiers before the tape wipes, retaining sticky notes across runs).
- **Why It De-Risks Production:** Delivers *Blue Prince*/*Overboard!* replay hooks, streamer "one more shift!" pacing, and clear 2-hour-refund-proof curiosity without building 46 3D modular mansion rooms or complex physics.
- **Primary Trap to Watch:** Punishing repeat tedium—always automate previously unlocked lookups and provide a fast-forward/bookmark index so subsequent shifts feel triumphant, never chore-like.

---

## 8. Portfolio Selection Decision Tree

```mermaid
flowchart TD
    Start["Greenlight Gate: Available Budget & Headcount"] --> B1{"Total Cash Envelope"}
    B1 -->|"Micro ($50K-$150K, 1-3 devs)"| M1{"Core Team Superpower?"}
    B1 -->|"Lean Boutique ($200K-$650K, 3-6 devs)"| L1{"Want High Streamer Replay Ceiling?"}
    B1 -->|"AA ($1.5M-$4.0M, 8-20+ devs)"| A1{"Platform / Sub Anchor Secured?"}

    M1 -->|"Illustration / Visual Logic"| MA["Pick Profile A: Compact Cloze-Slot ($14.99)"]
    M1 -->|"Narrative / Systems UI"| MB["Pick Profile B: OS / Archival Search ($14.99)"]
    M1 -->|"Procedural City Pitch"| ME["STOP: Reject Profile E Micro (52.1/100)"]

    L1 -->|"Yes + Strong Systems Eng"| LD["Pick Profile D or Wedge B+D ($24.99)"]
    L1 -->|"Visual Art + Audio Showcase"| LC["Pick Profile C or Wedge A+C ($24.99)"]
    L1 -->|"Predictable ROI & DLC Pipe"| LA["Pick Profile A Lean Boutique (86.9/100)"]

    A1 -->|"No (Pure Self-Pub Steam)"| AStop["Downscope to Lean Boutique Tier"]
    A1 -->|"Yes (Game Pass / PS Plus / Publisher)"| A2{"Core Differentiation Bet"}
    A2 -->|"Authored World Prestige"| AC["Profile C or D ($29.99)"]
    A2 -->|"Emergent Noir Sandbox + Heavy QA"| AE["Profile E AA ($34.99, EA First)"]
```

---

## 9. Breakeven Unit Scaling Across Budget Tiers (`Illustrative Model`)

The chart below visualizes the steep unit-sales cliff separating Micro (\$100K), Lean Boutique (\$425K), and AA (\$2.5M) midpoint breakeven targets at each profile's native MSRP (`$0.365` cash yield per `$1.00` MSRP, base case, pre-publisher recoup). Crossing into AA multiplies required Steam unit volume by **4.9× to 15.0×** relative to Micro—an exponential jump in marketing, press, and storefront-conversion demand.

```mermaid
xychart-beta
    title "Midpoint Base Breakeven Units (Thousands, Steam $0.365 Yield)"
    x-axis ["A Micro", "B Micro", "C Micro", "A Lean", "B Lean", "C Lean", "D Lean", "E Lean", "E AA", "C AA", "D AA", "A AA", "B AA"]
    y-axis "Units (K)" 0 --> 290
    bar [18.3, 18.3, 15.2, 64.7, 58.2, 46.6, 46.6, 46.6, 195.8, 228.4, 228.4, 274.1, 274.1]
```

*(Note: AA Profile A and Profile B both sit at 274.1K units at \$24.99 MSRP; AA Profile E uses a \$34.99 MSRP ceiling for 195.8K units—still roughly four times Lean Boutique's volume while carrying dramatically higher engineering QA cost. Exact integers are listed in Section 5.)*

---

## 10. Portfolio Summary & Next-Step Hand-off

For teams still undecided between profiles, three strategic rules close the pre-production debate cleanly:

1. **Default to Lean Boutique Profile A (86.9) or Micro Profile A/B (84.1 / 82.1)** whenever runway is tight, mystery-design experience is unproven, or you lack a dedicated QA automation engineer. Both profiles convert finite budgets into modular, shippable, localized, DLC-ready products with clear Steam breakevens.
2. **Only escalate to Profile C (83.6 Lean / 75.7 AA) or Profile D (81.0 Lean / 75.3 AA)** if your pitch contains a screenshot-stopping visual hook *and* you have reserved at least 20% of the schedule specifically for blind playtesting, color/audio accessibility fallbacks, and structural rebalancing.
3. **Never fund Profile E at Micro (\$50K–\$150K)**, and treat Profile E at Lean Boutique (\$200K–\$650K) strictly as an Early Access bet with transparent bug-triage budgets.

Chapter 14 translates these portfolio bets directly into **concrete small-indie execution playbooks**—covering headcount, burn envelopes, a 100-point capability-fit scorecard, explicit Ship vs. Cut ledgers, and 90-day quantitative kill gates for Profiles A–E.

---

## References & Primary Sources

- **Indie Marketing & Publishing Playbook (Repo Baseline)** — [indie-marketing-publishing/README.md](../../indie-marketing-publishing/README.md)
- **GameDiscoverCo (2020)** — *Game Refunds and the Hidden Costs (57.75% full-price net baseline)*: [newsletter.gamediscover.co](https://newsletter.gamediscover.co/p/game-refunds-and-the-hidden-costs)
- **How To Market A Game / Chris Zukowski (2025)** — *How an itch.io Game Became a Million Dollar Hit: The Roottrees are Dead*: [howtomarketagame.com](https://howtomarketagame.com/2025/04/28/how-an-itch-io-game-became-a-million-dollar-hit-the-roottrees-are-dead/)
- **How To Market A Game / Chris Zukowski (2026)** — *What the Hell Happened in 2025? (Steam genre survivorship)*: [howtomarketagame.com](https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/)
- **Trapster (2025)** — *How to Market a Puzzle Game (price compression & Blue Prince player count)*: [trapster.gg](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)
- **Trapster (2026)** — *How Much Do Indie Games Make? (30–60× review multiplier & 30–50% net)*: [trapster.gg](https://www.trapster.gg/blog/how-much-do-indie-games-make)
- **Game Developer (2019)** — *Watch Lucas Pope Discuss the Making of Return of the Obra Dinn*: [gamedeveloper.com](https://www.gamedeveloper.com/design/watch-lucas-pope-discuss-the-making-of-i-return-of-the-obra-dinn-i-)
- **Game Developer (2023)** — *The Case of the Golden Idol: Frequent Testing & Mystery Solving*: [gamedeveloper.com](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)
- **Game Developer (2023)** — *Immersing Players in Language Puzzler Chants of Sennaar*: [gamedeveloper.com](https://www.gamedeveloper.com/design/immersing-players-in-the-culture-of-a-people-with-language-puzzler-chants-of-sennaar)
- **GamesIndustry.biz (2025)** — *Blue Prince Developer on Defining Genres & Steam Next Fest*: [gamesindustry.biz](https://www.gamesindustry.biz/blue-prince-developer-on-defining-genres-steam-next-fests-impact-and-the-influence-of-vagrant-story)
- **GamingTrend (2025)** — *Blue Prince to Launch on PS5 (PS Plus) and Xbox (Game Pass)*: [gamingtrend.com](https://gamingtrend.com/news/blue-prince-to-launch-on-ps5-and-xbox/)
- **Steam News — Blue Prince (2026)** — *Patch 1.7 Color Assist Update*: [store.steampowered.com](https://store.steampowered.com/news/app/1569580/view/686378575516926242)
- **WNHub / GameDiscoverCo (2024)** — *The Operator Month-1 Revenue & Copies Disclosure*: [wnhub.io](https://wnhub.io/news/investment/item-45140)
- **Simogo (2024)** — *Lorelei and the Laser Eyes Official Product Page*: [simogo.com](https://simogo.com/work/loreleiandthelasereyes/)
- **SteamDB (2026)** — *Outer Wilds Charts & Review Data*: [steamdb.info](https://steamdb.info/app/753640/charts/)
- **Steam Store (2026)** — *Chants of Sennaar Storefront Metrics*: [store.steampowered.com](https://store.steampowered.com/app/1931770/Chants_of_Sennaar/)
- **IsThereAnyDeal (2026)** — *Chants of Sennaar Aggregate Reviews*: [isthereanydeal.com](https://isthereanydeal.com/game/chants-of-sennaar/info/)
- **Gamalytic (2026)** — *The Case of the Golden Idol Estimate*: [gamalytic.com](https://gamalytic.com/game/1677770)
- **Gamalytic (2026)** — *Shadows of Doubt Estimate & Playtime*: [gamalytic.com](https://gamalytic.com/game/986130)
- **Sensor Tower / VG Insights (2026)** — *The Case of the Golden Idol Estimate*: [app.sensortower.com](https://app.sensortower.com/vgi/game/the-case-of-the-golden-idol)
- **Steam Revenue Calculator (2026)** — *Chants of Sennaar Boxleiter Estimate*: [steam-revenue-calculator.com](https://steam-revenue-calculator.com/app/1931770/chants-of-sennaar)
- **EG7 Q2 2026 Earnings Transcript (2026)** — *Shadows of Doubt Back-Catalog Contribution*: [stockanalysis.com](https://stockanalysis.com/quote/sto/EG7/transcripts/541495-q2-2026/)
- **DLCompare (2026)** — *Shadows of Doubt Metacritic Reference*: [dlcompare.com](https://www.dlcompare.com/games/100014538/buy-shadows-of-doubt-steam-key)
- **CGMagOnline (2024)** — *Shadows of Doubt Console Review*: [cgmagonline.com](https://www.cgmagonline.com/review/game/shadows-of-doubt-console-review/)
- **Deku Deals (2026)** — *Blue Prince Runtime & Pricing Reference*: [dekudeals.com](https://www.dekudeals.com/items/blue-prince)
- **IndieMakerList (2026)** — *Jonathan Blow & The Witness Sales/Budget Notes*: [indiemakerlist.com](https://indiemakerlist.com/p/jonathan-blow/)
- **Wikipedia (2026)** — *Return of the Obra Dinn*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)
- **Wikipedia (2026)** — *The Case of the Golden Idol*: [en.wikipedia.org](https://en.wikipedia.org/wiki/The_Case_of_the_Golden_Idol)
- **Wikipedia (2026)** — *Duck Detective: The Secret Salami*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Duck_Detective:_The_Secret_Salami)
- **Wikipedia (2026)** — *Outer Wilds*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Outer_Wilds)
- **Wikipedia (2026)** — *Tunic (video game)*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Tunic_(video_game))
- **Wikipedia (2026)** — *Adam Saltsman / Finji Publishing Terms*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Adam_Saltsman)
- **Wikipedia (2026)** — *The Witness (2016 video game)*: [en.wikipedia.org](https://en.wikipedia.org/wiki/The_Witness_(2016_video_game))
- **Wikipedia (2026)** — *Immortality (video game)*: [en.wikipedia.org](https://en.wikipedia.org/wiki/Immortality_(video_game))

[← Topic Index](../README.md) | [← Previous](./32_engines_graph_tooling_automated_solvers_and_ai_governance.md) | [Next →](./34_small_indie_profile_execution_playbooks.md)
