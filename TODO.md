# Editorial Roadmap & Future Research (`TODO.md`)

Backlog of proposed chapters, standalone business/product monographs, interactive GitHub Pages tools, and future genre deep dives for `game-design-research` (catalog overview in [README.md](README.md)).

Current published baseline:

- **General Strategy & Publishing Playbook (1):** [Indie Game Marketing, Conventions & Publishing Playbook](topics/indie-marketing-publishing/README.md) (28 chapters · 2016–2026)
- **Genre Design & Review Monographs (6):** [Point-and-Click Adventure Games](topics/point-and-click/README.md) (43 chapters · 1976–2026) · [Top-Down, Isometric & Arcade Racing Games](topics/top-down-racing/README.md) (34 chapters · 1974–2026) · [Top-Down Action-Tactics & Squad Shoot 'Em Ups](topics/squad-tactics-shmup/README.md) (32 chapters · 1985–2026) · [Detective, Deduction & Information-Gated Mystery Games ("Metroidbrainias")](topics/deduction-and-metroidbrainias/README.md) (37 chapters · 1981–2026) · [Turn-Based Squad Tactics & Strategy-RPGs](topics/turn-based-tactics/README.md) (37 chapters · 1988–2026) · [Casual & Arcade Action-Puzzle Games](topics/casual-puzzle-games/README.md) (32 chapters · 1984–2026)

---

## Part I — New Chapters for `indie-marketing-publishing`

All six planned additions have been published in **Part V: Lifecycle Economics, Crowdfunding, Global Markets, Multi-Platform Porting & IP Expansion**, expanding the [Indie Game Marketing, Conventions & Publishing Playbook](topics/indie-marketing-publishing/README.md) from 22 to 28 chapters (with downstream Case Studies and Playbook/Bibliography shifted to Parts VI–VII via `git mv`):

- [x] **[Crowdfunding, Pledge Managers & Community Funding (Kickstarter, BackerKit, Patreon)](topics/indie-marketing-publishing/chapters/16_crowdfunding_pledge_managers_and_community_funding.md)** *(Published as Chapter 16 — 10,127 words, 61 verified URLs)*
  - *Target placement:* Part V (Chapter 16, between Part IV Integrity and Early Access).
  - *Core thesis:* Why "cold" video game Kickstarters routinely stall in 2026, and how funded studios treat crowdfunding as a pre-warmed validation/marketing beat rather than pure discovery.
  - *Sub-topics & metrics to research:*
    - Pre-launch list sizing and the 60%+ Day-1 momentum rule (email/Discord conversion benchmarks to Day-1 backers).
    - Seed/development funding vs. "finishing fund" and marketing-beat campaigns (goal calibration and fee waterfalls).
    - Physical reward tiers, fulfillment, customs, and shipping margin traps that sink otherwise successfully funded games.
    - Pledge manager upsells (BackerKit, Gamefound), late-pledge tails, and Patreon/recurring community funding models.
    - Equity crowdfunding and fan-investment pitfalls (governance overhead, disclosure duties, secondary liquidity realities).

- [x] **[Early Access vs. Straight-to-1.0 Lifecycle Economics](topics/indie-marketing-publishing/chapters/17_early_access_vs_straight_to_1_0_economics.md)** *(Published as Chapter 17 — 10,256 words, 50 verified URLs)*
  - *Target placement:* Part V (Chapter 17, expanding the existing overview in [Chapter 2](topics/indie-marketing-publishing/chapters/02_storefront_algorithms_and_steam_funnel.md)).
  - *Core thesis:* Choosing between Early Access and a 1.0 launch is a genre- and cashflow-level decision; using EA merely to patch an unfinished narrative game destroys peak algorithmic momentum.
  - *Sub-topics & metrics to research:*
    - Genre fit matrix: systemic games that compound in EA (sims, roguelikes, tactics, colony builders) vs. genres that die in EA (linear narrative, mystery, pure puzzle).
    - Update cadence math, roadmap communication discipline, and managing Valve's Visibility Rounds across multi-year EA runs.
    - EA-to-1.0 pricing ramps (honest grandfathering, regional adjustments, discount cooldown choreography).
    - Empirical reality of the "1.0 launch multiplier" — review-velocity thresholds, wishlist conversion deltas, and recovery stories vs. stalled EA graveyards.

- [x] **[Regional Market Playbooks — China, Japan, Korea & PPP Markets](topics/indie-marketing-publishing/chapters/18_regional_market_playbooks_china_apac_and_ppp.md)** *(Published as Chapter 18 — 10,142 words, 59 verified URLs)*
  - *Target placement:* Part V (Chapter 18, expanding the localization section in [Chapter 13](topics/indie-marketing-publishing/chapters/13_pricing_discounting_localization_and_platforms.md)).
  - *Core thesis:* Simplified Chinese frequently represents 25%–50%+ of breakout Steam indie unit volume, yet Western studios routinely under-index on Chinese/APAC creators, compliance realities, and cultural/pricing norms.
  - *Sub-topics & metrics to research:*
    - Steam Global vs. Steam China (*版号* / ISBN licensing realities, publisher requirements, grey-area operational risks).
    - China creator & community ecosystems: Bilibili, Heybox (*Xiaoheihe*), Douyin, and RedNote (*Xiaohongshu*) — how indie discovery differs from YouTube/Twitch.
    - Triggers behind regional review-bombs (missing/broken Simplified Chinese, font rendering bugs, machine-translation backlash, perceived unfair regional pricing).
    - Japan & Korea boutique publishing and PR partners (e.g., PLAYISM, Kakehashi Games, Shueisha Games) and physical/event tie-ins.
    - Purchasing Power Parity (PPP) regional pricing curves, Valve suggested pricing updates, and VPN/key-arbitrage mitigation.

- [x] **[Console Porting, Certification, Handhelds (Steam Deck / Switch 2) & Physical Collector Runs](topics/indie-marketing-publishing/chapters/19_console_porting_certification_handhelds_and_physical.md)** *(Published as Chapter 19 — 11,020 words, 60 verified URLs)*
  - *Target placement:* Part V (Chapter 19, expanding console and storefront economics from [Chapter 13](topics/indie-marketing-publishing/chapters/13_pricing_discounting_localization_and_platforms.md)).
  - *Core thesis:* Multi-platform expansion can double lifetime net revenue or wipe out a small studio's profits through poorly timed port contracts, cert delays, and unsold physical inventory.
  - *Sub-topics & metrics to research:*
    - Work-for-hire porting budgets (\$15K–\$80K per platform depending on engine, middleware, and multiplayer) vs. rev-share/MG porting houses.
    - First-party certification traps: Nintendo Lotcheck, PlayStation TRC, and Xbox XR failure costs, patch turnaround times, and save/input/suspend compliance.
    - Simultaneous launch (`sim-ship`) vs. staggered PC-first → console-later launch economics and double-dip buyer behavior.
    - Steam Deck Verified / Playable badge conversion lift, UI text-scale ergonomics, and Switch 2 handheld-hybrid launch dynamics.
    - Physical collector editions (Limited Run Games, Fangamer, iam8bit): minimum order quantities (MOQs), royalty splits, retail vs. D2C margins, and ESRB/PEGI/CERO rating fees.

- [x] **[Post-Launch Tail Operations, Live-Ops for Premium Games, UGC/Modding & Review Recovery](topics/indie-marketing-publishing/chapters/20_post_launch_tail_live_ops_ugc_and_review_recovery.md)** *(Published as Chapter 20 — 11,138 words, 58 verified URLs)*
  - *Target placement:* Part V (Chapter 20, alongside Part VII Small-Team Playbook [Chapter 22](topics/indie-marketing-publishing/chapters/27_small_indie_team_commercial_playbook.md)).
  - *Core thesis:* Most profitable indie catalogs earn the majority of their cumulative units after Month 3; disciplined tail operations turn a modest launch into a durable studio annuity.
  - *Sub-topics & metrics to research:*
    - Multi-year Steam tail management: using Update Visibility Rounds effectively without burning them on minor hotfixes.
    - Beat stacking: pairing free Major Content Updates with 20%–35% discounts, peer bundles, streamer re-outreach, and paid DLC/Supporter Packs.
    - UGC and modding flywheels: Steam Workshop and `mod.io` integration costs vs. long-tail retention and creator-content multipliers.
    - Review recovery playbooks: diagnosing and rescuing a `"Mixed"` launch score back to `"Very Positive"` (triage, patch notes communication, dev transparency, expectations reset).

- [x] **[IP Licensing, Indie-to-Indie Crossovers, Merch & Transmedia](topics/indie-marketing-publishing/chapters/21_ip_licensing_crossovers_merch_and_transmedia.md)** *(Published as Chapter 21 — 5,729 words, 64 verified URLs)*
  - *Target placement:* Part V (Chapter 21, expanding secondary revenue streams introduced in [Chapter 14](topics/indie-marketing-publishing/chapters/14_revenue_models_iap_ads_dlc_and_webshops.md)).
  - *Core thesis:* External IP borrows instant awareness at the cost of margin and creative speed, whereas zero-dollar indie-to-indie crossovers trade audiences symmetrically with minimal legal friction.
  - *Sub-topics & metrics to research:*
    - External IP licensing (e.g., Games Workshop, tabletop/literary licenses): minimum guarantees (MGs), royalty stacks on top of platform cuts, approval bottlenecks, and rights-expiration delisting risks.
    - Zero-dollar indie crossover updates (*Balatro: Friends of Jimbo*, *Dead Cells*, *Vampire Survivors* collaborations): mutual audience lift, scope discipline, and cosmetic vs. mechanical tie-ins.
    - Merchandising & soundtrack economics: Steam Soundtracks, Bandcamp, vinyl pressings, plushie campaigns (Makeship), and apparel licensing splits (`Disclosed Actual` vs. `Illustrative Model`).

---

## Part II — Standalone Business & Product Monographs (`category: "general"`)

Companion cross-genre books extending the repository's general strategy shelf beyond marketing and publishing into pre-production validation, production economics, finance/legal, analytics, and non-Steam platform ecosystems.

- [ ] **Book 1: Game Product Management, Market Sizing & Stage-Gate Greenlighting — *"Building the Right Game"***
  - *Proposed slug:* `topics/game-pm-and-validation/` (`category: "general"`)
  - *Premise:* Most commercial failures are sealed at Month 0—long before a Steam page launches.
  - *Draft chapter outline:*
    - Ch. 1: Empirical Genre & Steam Tag Market Sizing — supply-vs.-demand ratios, median earnings, and overcrowded tag graveyards (e.g., generic 2D puzzle-platformers).
    - Ch. 2: Hook, Anchor & Audience Fit — quantifying visual/mechanical hooks, elevator-pitch clarity, and Jobs-to-be-Done for games.
    - Ch. 3: Player Motivation Taxonomies — Quantic Foundry, Bartle, and genre-adjacent audience overlap analysis.
    - Ch. 4: Pre-Code & Concept Validation — fake-capsule CTR tests, store-page positioning mockups, and landing-page smoke tests.
    - Ch. 5: Prototype & Game-Jam Validation Pipelines — itch.io jam proofs (*Buckshot Roulette*, *Balatro* lineage) and 2-week greybox "fun gates."
    - Ch. 6: Competitive Benchmarking & Feature-Differentiation Matrices — identifying underserved sub-niches vs. me-too clones.
    - Ch. 7: Stage-Gate Greenlighting & Kill Criteria — Concept → Prototype → Vertical Slice → Content Lock gates designed to defeat the sunk-cost fallacy.
    - Ch. 8: Portfolio Strategy & Capstone PM Greenlight Case Studies.

- [ ] **Book 2: Production Economics, Scope Engineering & Outsourcing — *"Shipping Without Going Broke"***
  - *Proposed slug:* `topics/production-economics-and-scoping/` (`category: "general"`)
  - *Premise:* Turning creative ambition into realistic budgets, content multipliers, and repeatable multi-game studio execution.
  - *Draft chapter outline:*
    - Ch. 1: Cost-per-Minute Content Economics — authored content (cutscenes, bespoke narrative, hand-drawn animation) vs. systemic replayability multipliers (roguelikes, sandboxes, tactics).
    - Ch. 2: Bottom-Up Budgeting, Runway Burn Modeling & Contingency Buffers — salary/opportunity cost, contractor spikes, marketing reserves, and breakeven unit math.
    - Ch. 3: Ruthless Scope Architecture — feature-pillar matrices, cutting multiplayer/VO/cinematic traps, and modular asset-reuse pipelines that still read as bespoke.
    - Ch. 4: Milestone Scheduling, Vertical Slice Scoping & Preventing Late-Stage Crunch.
    - Ch. 5: Outsourcing & Co-Development Playbook — writing briefs, vetted rates, milestone contracts, and QA for capsule artists, composers, VO directors, localization vendors, and porting studios.
    - Ch. 6: QA Architecture, Localization Pipelines & Technical Debt Triage for Small Teams.
    - Ch. 7: Multi-Game Studio Survival — bridging cashflow from Game #1 to Game #2 without scaling headcount into a Mimimi-style budget ceiling.

- [ ] **Book 3: Studio Finance, Legal, Non-Dilutive Grants & Global Tax Credits — *"The Unsexy Money & Law Playbook"***
  - *Proposed slug:* `topics/studio-finance-legal-and-grants/` (`category: "general"`)
  - *Premise:* Practical legal, tax, and non-dilutive funding mechanics that prevent deal-killing errors and extend studio runway.
  - *Draft chapter outline:*
    - Ch. 1: Entity Formation & Co-Founder Equity — LLC vs. C-Corp / Ltd equivalents, vesting schedules, IP contribution, and deadlock clauses.
    - Ch. 2: Chain-of-Title & Contractor IP Assignments — why informal "Discord rev-share" teams collapse legally and kill publisher/investor due diligence.
    - Ch. 3: Non-Dilutive Grants & Global Game Tax Credits — step-by-step eligibility, stackability, and cashflow timing for UK VGEC, Canada CMF & provincial credits, Germany BMWK, France CNC, Australia DGTO / Screen Australia, and EU Creative Europe.
    - Ch. 4: Cross-Border Tax Withholding, VAT/GST & Payout Plumbing — avoiding the 30% US IRS W-8BEN withholding trap on Steam, treaty claims, sales tax/VAT remittance, and FX payout fees.
    - Ch. 5: Engine Royalties & Middleware Licensing — Unity, Unreal Engine, and Godot commercial terms, FMOD/Wwise tiers, GPL/copyleft contamination risks on consoles, and asset-store license audits.
    - Ch. 6: Music, Streamer DMCA Hygiene & Talent Contracts — clearing audio rights, Content ID claims, and SAG-AFTRA / non-union VO agreements.
    - Ch. 7: Privacy, Consumer Protection & Generative AI Liability — GDPR, COPPA, refund/loot-box laws, trademark clearance, and copyright/indemnity risks around AI-assisted assets.

- [ ] **Book 4: Player Telemetry, Zero-Budget UX Playtesting & Economy Balancing — *"Product Analytics for Game Devs"***
  - *Proposed slug:* `topics/telemetry-ux-and-economy-design/` (`category: "general"`)
  - *Premise:* Using lightweight empirical observation and numerical modeling to fix retention cliffs, onboarding confusion, and economy breakage before launch.
  - *Draft chapter outline:*
    - Ch. 1: Zero-Budget UX Research & Playtest Protocols — think-aloud observation, silent facilitator discipline, avoiding friends-and-family praise bias, and recruiting representative target players.
    - Ch. 2: Separating Symptoms from Design Root Causes — translating qualitative player frustration into testable mechanical hypotheses.
    - Ch. 3: Telemetry & Funnel Diagnostics — privacy-respecting opt-in instrumentation, tutorial drop-offs, session-length histograms, difficulty spike heatmaps, and crash/perf telemetry.
    - Ch. 4: Beating Steam's 2-Hour Refund Cliff — designing the first 15, 60, and 120 minutes, analyzing refund reasons, and using public achievement completion rates as competitor funnel proxies.
    - Ch. 5: Game Economy & Progression Math — sources, sinks, converters, pinch points, currency inflation control, and risk/reward tuning.
    - Ch. 6: Simulation & Balancing Workflows — spreadsheet models, Monte Carlo run simulations, Machinations-style feedback loops, and post-launch telemetry patch loops.
    - Ch. 7: Accessibility as a TAM Expander — ROI of remapping, colorblind palettes, readable scaling, assist modes, and subtitle standards.

- [ ] **Book 5: Alternative Platform & Ecosystem Economies — *Beyond Steam Premium***
  - *Proposed slug:* `topics/alternative-platform-economies/` (`category: "general"`)
  - *Premise:* Business models, discovery mechanics, and unit economics across the major non-Steam ecosystems where indie studios compete or cross-monetize.
  - *Draft chapter outline:*
    - Ch. 1: UGC Platform Economies — Roblox, Fortnite (UEFN), and Minecraft Marketplace payout formulas, CCU/retention discovery cliffs, moderation burdens, and studio unit economics.
    - Ch. 2: Mobile Post-ATT Economics — IDFA/SKAN constraints, D1/D7/D30 retention and ROAS vs. LTV math, hybrid-casual benchmarks, and ad-mediation realities.
    - Ch. 3: PC-to-Mobile Premium Ports — lessons from *Balatro*, *Slay the Spire*, *Stardew Valley*, and *Vampire Survivors* (touch UX adaptation, pricing ceilings, Try-Before-You-Buy conversion).
    - Ch. 4: Subscription & Buyout Deal Math — Apple Arcade, Netflix Games, Xbox Game Pass, and PS Plus deal structures, cannibalization tradeoffs, and milestone risk.
    - Ch. 5: Web, HTML5 & Instant-Play Portals — Poki, CrazyGames, Discord Activities, and itch.io-to-Steam commercial validation funnels.

---

## Part III — Interactive Web Calculators & Scorecards (GitHub Pages Companions)

Client-side HTML/JS tools hosted alongside the monographs (following the pattern of the interactive 100-point scorecard in [Point-and-Click Adventure Games](topics/point-and-click/README.md)).

- [ ] **Steam Gross-to-Net Revenue & Breakeven Simulator**
  - Inputs: sticker price, regional mix, average discount depth, refund rate, VAT/sales tax, Steam 30% / tiered cut, publisher/rev-share split, dev budget, and marketing spend.
  - Outputs: effective net per unit, gross units needed to break even, sensitivity table across price × discount depth, and printable Markdown summary export.
- [ ] **Publisher Recoup Waterfall & Deal-Comparison Simulator**
  - Inputs: advance/MG amount, QA/loc/port/marketing recoupables, recoup percentage (100% vs. 70/30 vs. tiered), ongoing revenue split, and projected gross revenue scenarios.
  - Outputs: side-by-side developer take-home vs. self-publishing baseline across low/base/breakout outcomes, highlighting recoup crossover points.
- [ ] **Physical Convention & Digital Showcase ROI Calculator**
  - Inputs: booth fee, drayage/power/AV, travel/hotel/per-diem, dev opportunity cost (person-days), expected plays/QR scans/wishlist conversion, and digital showcase fee alternative.
  - Outputs: effective cost per wishlist (`CPW`), implied breakeven wishlist value, and pass/fail comparison vs. Steam demo/creator alternatives.
- [ ] **Cross-Genre Senior PM Pre-Production Greenlight Scorecard**
  - Interactive weighted rubric combining hook clarity, tag supply/demand attractiveness, systemic replayability, budget-to-content realism, dual-input/Deck readiness, and vertical-slice gate status with exportable Markdown/JSON snapshots.

---

## Part IV — Candidate Genre Design & Review Monographs (`category: "genre"`)

Future deep-dive monographs matching the repository's signature DNA: **40–50 year historical lineage** (PC / Amiga / 16-bit roots → 2015–2026 indie renaissance), **mechanically rich and diagrammable systems** (dependency graphs, state machines, economy/combat loops), and **realistic production feasibility for 1–10 person indie studios**.

### Cluster A — Classic PC / Amiga / 16-Bit Heritage → Modern Indie Titans

- [ ] **1. Management, Tycoon & Colony / God Sims (1989–2026)**
  - *Proposed slug:* `topics/management-colony-sims/` · *Coverage:* 1989–2026
  - *Landmark case-study candidates:* *Populous*, *SimCity 2000*, *Theme Hospital*, *RollerCoaster Tycoon*, *Dungeon Keeper*, *Dwarf Fortress* → *RimWorld*, *Factorio*, *Two Point Hospital*, *Timberborn*, *Against the Storm*.
  - *Core craft & mechanical questions:* Simulation tick architecture and legibility, agent AI vs. aggregate flow models, catastrophe/drama directors ("story generators"), spatial layout bottlenecks, and UI density without spreadsheet fatigue.
  - *Senior PM commercial angle:* Among the highest median revenue and playtime-tail genres on Steam; ideal Early Access compounding, Workshop modding multipliers, and DLC expansion runways.

- [x] **2. Turn-Based Squad Tactics & Strategy-RPGs (1988–2026)** — *Published in* [topics/turn-based-tactics/](topics/turn-based-tactics/README.md) *(37 chapters · 194,071 words · 56 surveyed games · 20 case studies · 1,020 sources)*.
  - *Slug:* `topics/turn-based-tactics/` · *Coverage:* 1988–2026
  - *Landmark case-study candidates:* *Laser Squad*, *UFO: Enemy Unknown*, *Jagged Alliance 2*, *Final Fantasy Tactics*, *Advance Wars*, *Fire Emblem* → *XCOM: Enemy Unknown*, *Into the Breach*, *Battle Brothers*, *Wildermyth*, *Tactical Breach Wizards*.
  - *Core craft & mechanical questions:* Deterministic vs. RNG hit-chance design ("95% miss" psychology), action-point economies (two-action vs. AP pools), telegraphed enemy intent, map verticality/line-of-sight, and tactical-vs.-strategic layer pacing.
  - *Senior PM commercial angle:* Natural companion monograph to [Top-Down Action-Tactics & Squad Shoot 'Em Ups](topics/squad-tactics-shmup/README.md); strong Steam Deck fit, high enthusiast retention, and clear scope boundaries via tight diorama arenas.

- [ ] **3. 2D Metroidvanias & Non-Linear Action-Exploration (1986–2026)**
  - *Proposed slug:* `topics/metroidvanias/` · *Coverage:* 1986–2026
  - *Landmark case-study candidates:* *Metroid*, *Super Metroid*, *Castlevania: Symphony of the Night*, *Cave Story* → *Ori and the Blind Forest*, *Hollow Knight*, *Dead Cells* (hybrid), *Blasphemous*, *Animal Well*, *Nine Sols*.
  - *Core craft & mechanical questions:* Ability-gated world topology graphs (key-and-lock loops, sequence breaks), backtracking friction and fast-travel placement, map readability/signposting, combat game-feel (coyote time, hitstop, parry windows), and boss pacing.
  - *Senior PM commercial angle:* High player demand paired with severe Steam crowding — distinguishing "breakout craft" (art, feel, secrets) from middling 2D indie graveyards, plus scope risk of sprawling interconnected maps.

- [ ] **4. Artillery, Destructible-Terrain Physics & Slapstick Turn-Based Tactics (1976–2026)**
  - *Proposed slug:* `topics/artillery-physics-tactics/` · *Coverage:* 1976–2026
  - *Landmark case-study candidates:* *Artillery* / *Tank*, *Scorched Earth*, *Lemmings*, *Worms Armageddon*, *Hogs of War* → *Peggle* (adjacent physics-arc feel), *Forts*, *ShellShock Live*, *Noita* (falling-sand destructibility lineage).
  - *Core craft & mechanical questions:* Pixel/voxel destructible terrain engines, ballistic trajectory readability, wind/gravity tuning, turn timers and spectator pacing, emergent slapstick physics, and anti-turtling mechanics.
  - *Senior PM commercial angle:* Under-served modern Steam nostalgia lane with strong streamer/clip potential and couch/online party appeal — balancing solo campaign value against multiplayer cold-start risks.

### Cluster B — High-Hit-Rate Systemic Indie Genres (1–5 Dev Commercial Sweet Spots)

- [ ] **5. Roguelike Deckbuilders, Dicebuilders & Synergy Engines (1997–2026)**
  - *Proposed slug:* `topics/roguelike-deckbuilders/` · *Coverage:* 1997–2026
  - *Landmark case-study candidates:* *Magic: The Gathering — Shandalar*, *Dream Quest*, *Dominion* (tabletop lineage) → *Slay the Spire*, *Monster Train*, *Inscryption*, *Slice & Dice*, *Cobalt Core*, *Balatro*.
  - *Core craft & mechanical questions:* Synergy graph architecture, multiplicative vs. additive scaling, draft dilution and deck thinning, visible enemy intent, UI/tooltip clarity under combinatorial load, and run-length pacing.
  - *Senior PM commercial angle:* Arguably the highest revenue-per-developer-month modern indie format — 1–3 person scope, extreme streamer replayability, effortless Steam Deck/mobile porting, and high saturation requiring a crisp thematic twist.

- [ ] **6. Tower Defense, Horde-Survival ("Bullet Heaven") & Base-Defense Hybrids (1990–2026)**
  - *Proposed slug:* `topics/tower-and-horde-defense/` · *Coverage:* 1990–2026
  - *Landmark case-study candidates:* *Rampart*, *Desktop Tower Defense*, *Plants vs. Zombies*, *Kingdom Rush*, *Bloons TD 6* → *They Are Billions*, *Dome Keeper*, *Thronefall*, *Vampire Survivors*, *Brotato*.
  - *Core craft & mechanical questions:* Maze vs. fixed-lane topology, wave pacing and economy snowballing, tower/weapon role differentiation, auto-battler/horde-survival escalation curves, and performance engineering at 1,000+ active entities.
  - *Senior PM commercial angle:* Clear split between micro-budget \$3–\$7 impulse hits (*Vampire Survivors* / *Brotato* lane) and high-tail evergreen strategy/TD franchises (*Bloons TD 6*, *Thronefall*) with low localization costs.

- [x] **7. Detective, Deduction & Information-Gated Mystery Games / "Metroidbrainias" (1981–2026)** — *Published in* [topics/deduction-and-metroidbrainias/](topics/deduction-and-metroidbrainias/README.md) *(37 chapters · 185,842 words · 56 surveyed games · 20 case studies · 971 sources)*.
  - *Slug:* `topics/deduction-and-metroidbrainias/` · *Coverage:* 1981–2026
  - *Landmark case-study candidates:* *Sherlock Holmes Consulting Detective*, *Phoenix Wright: Ace Attorney*, *Ghost Trick* → *Papers, Please*, *Return of the Obra Dinn*, *Outer Wilds*, *The Case of the Golden Idol*, *Shadows of Doubt*, *Blue Prince*.
  - *Core craft & mechanical questions:* Clue dependency graphs, knowledge-gating vs. item-gating, preventing brute-force guessing (verification locks like *Obra Dinn*'s "Rule of Three"), fair vs. obtuse deduction, and procedural mystery generation limits.
  - *Senior PM commercial angle:* Direct spiritual successor to [Point-and-Click Adventure Games](topics/point-and-click/README.md) — critical acclaim halo, spoiler-resistant "watch my favorite streamer solve it" word-of-mouth, zero-replayability pricing discipline, and demo design challenges.

- [ ] **8. Cozy Life Sims, Farming & Dual-Loop Shopkeeper / Crafting Games (1996–2026)**
  - *Proposed slug:* `topics/cozy-life-and-shopkeeper-sims/` · *Coverage:* 1996–2026
  - *Landmark case-study candidates:* *Harvest Moon*, *Animal Crossing*, *Recettear: An Item Shop's Tale* → *Stardew Valley*, *Moonlighter*, *Unpacking*, *Potion Craft*, *Dave the Diver*, *Fields of Mistria*.
  - *Core craft & mechanical questions:* Day/night energy and stamina loops, calendar pacing, relationship/NPC gift economies, dual-loop coupling (adventure/gather → sell/manage), tactile crafting interactions, and low-stress failure design.
  - *Senior PM commercial angle:* Massive underserved demographic breadth (including Switch/Steam Deck/female-majority segments), strong Wholesome Direct / cozy-showcase leverage, and high scope trap risk from NPC dialogue, seasons, and asset counts.

### Cluster C — Classic Dungeon, Stealth, Arcade & Engineering Traditions

- [ ] **9. Dungeon Crawlers — Grid Blobbers, Traditional Roguelikes & ARPG Looters (1980–2026)**
  - *Proposed slug:* `topics/dungeon-crawlers-and-roguelikes/` · *Coverage:* 1980–2026
  - *Landmark case-study candidates:* *Rogue*, *Wizardry*, *Dungeon Master*, *Ultima Underworld*, *Diablo II* → *Legend of Grimrock*, *Darkest Dungeon*, *Caves of Qud*, *Hades*, *Slormancer*.
  - *Core craft & mechanical questions:* Grid-step vs. real-time combat pacing, procedural dungeon grammars (BSP, room-graph, WFC), permadeath vs. meta-progression ("roguelite" hooks), loot rarity/affix itemization math, and diegetic HUD/mapping design.
  - *Senior PM commercial angle:* Clear segmentation between niche ultra-deep enthusiast tails (*Caves of Qud*, *Grimrock*) and broad-appeal action-roguelite blockbusters (*Hades* lane), plus high balance/QA cost for itemization matrices.

- [ ] **10. 2D / Top-Down Stealth, Heist & Micro-Immersive Sims (1981–2026)**
  - *Proposed slug:* `topics/stealth-heist-and-micro-imsims/` · *Coverage:* 1981–2026
  - *Landmark case-study candidates:* *Castle Wolfenstein*, *Metal Gear*, *Thief: The Dark Project* → *Monaco*, *Mark of the Ninja*, *Gunpoint*, *Heat Signature*, *Streets of Rogue*, *Teardown*, *Intravenous 2*.
  - *Core craft & mechanical questions:* Vision-cone/sound-propagation geometry, alert-state finite state machines (`Unaware → Suspicious → Hunted → Search`), readable light/shadow polarity, systemic tool interactions ("lock/key" emergence), and fast restart ergonomics.
  - *Senior PM commercial angle:* High streamer clip-ability from hilarious heist failures and creative exploits; bridges cleanly from the stealth-RTT lineages in [Top-Down Action-Tactics & Squad Shoot 'Em Ups](topics/squad-tactics-shmup/README.md).

- [ ] **11. Arcade Beat 'Em Ups, Run-and-Guns & Co-op Arena Brawlers (1984–2026)**
  - *Proposed slug:* `topics/beat-em-ups-and-run-and-guns/` · *Coverage:* 1984–2026
  - *Landmark case-study candidates:* *Double Dragon*, *Final Fight*, *Streets of Rage 2*, *Metal Slug*, *Guardian Heroes*, *Smash TV* → *Castle Crashers*, *Cuphead*, *Streets of Rage 4*, *TMNT: Shredder's Revenge*, *Absolum* / modern brawler-roguelites.
  - *Core craft & mechanical questions:* 2.5D belt-scroller Z-depth hitbox fairness, frame data (startup/active/recovery/hitstun/i-frames), crowd-control AI slot tokens ("one attacks while others flank"), co-op visual clutter readability, and replayability beyond a 90-minute arcade credit run.
  - *Senior PM commercial angle:* Short playtime exposes studios to Steam 2-hour refund risk unless anchored by roguelite loops, scoring/rank chases, or co-op replayability; hand-drawn/pixel animation is the dominant cost driver.

- [ ] **12. Sokoban, Rule-Mutation & Open-Ended Engineering Puzzles (1982–2026)**
  - *Proposed slug:* `topics/sokoban-and-engineering-puzzles/` · *Coverage:* 1982–2026
  - *Landmark case-study candidates:* *Sokoban*, *Chip's Challenge*, *The Incredible Machine*, *Bridge Builder* → *SpaceChem*, *Stephen's Sausage Roll*, *Opus Magnum*, *Baba Is You*, *Patrick's Parabox*, *Shenzhen I/O*.
  - *Core craft & mechanical questions:* Constraint elegance and single-aha curriculum sequencing, zero-text visual tutorials, undo/reset ergonomics, multi-solution Pareto histograms (cost/cycles/area in Zachtronics designs), and algorithmic level-space verification.
  - *Senior PM commercial angle:* Extremely lean art/audio/localization budgets (often solo devs), fierce critical respect and academic overlap, yet narrow commercial TAM ceilings — requiring careful price/scope alignment and community/workshop puzzle sharing.

### Suggested Next Genre Priority Order

- ~~Deduction & "Metroidbrainias" (#7)~~ — *Published* ([topics/deduction-and-metroidbrainias/](topics/deduction-and-metroidbrainias/README.md)).
- ~~Turn-Based Squad Tactics & Strategy-RPGs (#2)~~ — *Published* ([topics/turn-based-tactics/](topics/turn-based-tactics/README.md)).
1. **Roguelike Deckbuilders & Synergy Engines (#5)** — highest-leverage modern solo/small-team commercial blueprint in the catalog.
2. **Management, Tycoon & Colony / God Sims (#1)** — captures the classic Bullfrog/MicroProse/Amiga-era heritage alongside Steam's strongest long-tail revenue lane.

---

## Publishing Checklist for Any New Chapter or Monograph

Follow [AGENTS.md](AGENTS.md) before committing additions:

- [ ] Re-read primary sources, postmortems, walkthroughs, and market data; cite inline as `([Source, Year](https://...))`.
- [ ] Distinguish `Disclosed Actual`, `Third-Party Estimate`, and `Illustrative Model` on every commercial figure.
- [ ] Visually inspect every screenshot prior to captioning; record provenance in `screenshots_manifest.json`.
- [ ] Use LF line endings, escape prose currency `$` as `\$`, keep Mermaid headers supported without raw HTML, and avoid local absolute paths.
- [ ] Run `make validate` and `make audit` (and `make site` or `make -j site-full` when adding or editing monographs).
