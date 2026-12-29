[← Topic Index](../README.md) | [← Previous](./33_contrasting_candidate_product_profiles.md) | [Next →](./35_commercial_strategy_early_access_streamers_and_demos.md)

# Chapter 14: Small-Indie Execution Playbooks by Product Profile (1–6 Devs, \$50K–\$750K) — Scope Cuts, Content Multipliers & 90-Day Vertical Slices

## 1. Executive Premise: Execution Is Scope Architecture, Not Heroic Crunch

Most small-team turn-based tactics games do not die because their core combat loop lacks cleverness. They die because a three-to-five-person studio accidentally greenlights a content, art, audio, or simulation surface calibrated for a twenty-five-person publisher-backed team—then discovers eighteen months later that the runway expires before the content pipeline stabilizes. Turn-based squad tactics appears deceptively cheap on a napkin (*"no twitch networking, low-poly or 2D sprites, deterministic turns"*), yet in practice combines **four simultaneous engineering multipliers**: spatial grid/line-of-sight geometry, enemy tactical AI, meta-campaign progression coupling, and high-density UI telemetry explaining probabilities, status effects, and turn order to skeptical strategy players.

Chapter 13 established five strategic product profiles spanning Micro through AA budgets. This chapter converts Profiles A, B, C, and D into **executable, cash-constrained production playbooks** designed specifically for **1–6 developer teams operating on \$50K–\$750K total budgets** (`Illustrative Model` planning envelopes, calibrated against public postmortems, studio burn rates, and third-party Steam benchmarks). Every table distinguishes between **verified historical actuals** (`Disclosed Actual`), **analytics-platform estimates** (`Third-Party Estimate`), and **planning heuristics** (`Illustrative Model`).

### Portfolio Budget & Profile Alignment Summary

| Profile | Archetype & Benchmark Anchors | Team Size | Budget Envelope | Timeline | Target MSRP | Primary Engine Posture |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Profile A** | *Deterministic Micro-Grid Roguelite Puzzle-Tactics* (*Into the Breach*, *Hoplite*) | 1–3 Devs | \$50K–\$150K | 12–18 mos | \$14.99 | Godot 4 / Custom C++ + Lua / Unity 2D |
| **Profile B** | *Tactical Deckbuilder / Grid-Arena Hybrid* (*Fights in Tight Spaces*, *Trials of Fire*, indie-distilled *Midnight Suns*) | 2–4 Devs | \$120K–\$300K | 18–24 mos | \$19.99 | Unity / Godot 4 (data-driven card/effect graph) |
| **Profile C** | *Authored Character-Driven Rewind Tactics Campaign* (*Tactical Breach Wizards*, *Invisible, Inc.*, *SteamWorld Heist*) | 3–6 Devs | \$250K–\$650K | 24–30 mos | \$19.99–\$24.99 | Unity / Godot 4 + custom room/cutscene editor |
| **Profile D** | *Systemic Mercenary Company & Open-World Sandbox* (*Battle Brothers*, *Wildermyth*, *Wartales*-lite) | 3–6 Devs | \$300K–\$750K | 24–36 mos (incl. 12–18 mo EA) | \$24.99–\$29.99 | Godot 4 C# / Unity / libGDX + script modding layer |
| **Profile E** *(Reference Ceiling)* | *3D Destructible Combined-Arms Geoscape/Operations Tactics* (*XCOM 2*, *MENACE*, *Jagged Alliance 3*, *Chaos Gate*) | 12–25 Devs | \$1.8M–\$5.0M | 30–42 mos | \$34.99–\$49.99 | Heavily customized Unity/Unreal + proprietary tools |

> [!CAUTION]
> **Why 1–6 Developer Teams MUST NOT Attempt Profile E Without Publisher Capital or Severe Cuts**
>
> A lean indie team attempting Profile E—3D destructible combined-arms maps, rotatable free cameras, articulated humanoid animation rigs, dynamic ballistics/cover raycasting, global Geoscape economies, vehicles/mechs, and AA production polish—hits an **unrecoverable cost wall**. Consider the empirical benchmarks: *MENACE* ([Steam Store, 2026](https://store.steampowered.com/app/2432860/MENACE/)) required a seasoned Hamburg team (*Overhype Studios*) backed by Hooded Horse financing, years of pre-EA iteration, and still entered Early Access in February 2026 needing ongoing onboarding and minimap refinement despite hitting 20,623 Day-1 Steam CCU ([GamesMarkt, 2026](https://www.gamesmarket.global/menace/)). Even seasoned Geoscape revival *Xenonauts 2* spent nearly three years in Early Access before exiting to 1.0 in April 2026 ([Steam Store, 2026](https://store.steampowered.com/app/538030/Xenonauts_2/)). *Phoenix Point* raised over \$765,000 on [Fig](https://en.wikipedia.org/wiki/Fig_(company)) after \$450,000 in self-funding—explicitly leveraging lower Bulgarian developer salaries estimated at roughly one-third of US costs—and *still* required studio expansion to 35 developers, delays, and a controversial one-year Epic Games Store exclusivity guarantee (reportedly ~\$2.25M per a Fig investor account) to finish and ship ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Phoenix_Point); [Wikipedia — Snapshot Games, 2026](https://en.wikipedia.org/wiki/Snapshot_Games)). At Western burn rates, Profile E exceeds \$750K before completing its first biome's destructible asset kit. If a 1–6 dev team insists on combined-arms or Geoscape fantasy, **demote to Profile D** (2D bust tokens on hex grids, abstract world map, no free-orbit camera) or **secure a \$1.8M+ publisher advance first**.

---

## 2. Team-Composition Matrix & Cash-Burn Reality (1–6 Developers)

Headcount math in indie tactics is unforgiving because **UI/UX telemetry, balance testing, and content authoring consume 35–45% of total person-months**—work that first-time founders chronically underestimate while budgeting 80% of time to core combat mechanics. Note that *Tactical Breach Wizards* shipped at an astonishing 97% positive Steam rating with only **~3 full-time core salaries** (Tom Francis on design/code/writing, John Roberts on art, Steve Lee on level design), yet its handcrafted puzzle iteration stretched across **6.8 years** of development ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this)). Small teams survive long cycles only through low fixed burn rates, hybrid multi-discipline founders, or ruthless systemic content reuse.

### Recommended Team Composition & Budget Allocation (`Illustrative Model`)

| Discipline / Cost Line | Profile A (1–3 Devs, \$50K–\$150K) | Profile B (2–4 Devs, \$120K–\$300K) | Profile C (3–6 Devs, \$250K–\$650K) | Profile D (3–6 Devs, \$300K–\$750K) |
| :--- | :--- | :--- | :--- | :--- |
| **Core Programming & Simulation** | 1.0 FTE (Founder; gameplay, UI, AI) | 1.0–1.5 FTE (card engine + grid sim) | 1.5–2.0 FTE (sim + rewind stack + tools) | 1.5–2.0 FTE (world sim + AI + modding) |
| **Systems / Level / Encounter Design** | Shared w/ programmer (0.5 FTE) | 0.5–1.0 FTE (cards, synergies, balance) | 1.0 FTE (handcrafted rooms & pacing) | 0.5–1.0 FTE (contracts, perks, economy) |
| **2D/Isometric Art, VFX & UI Design** | 0.5–1.0 FTE (pixel/clean vector + UI) | 1.0 FTE (stylized arena + card frames) | 1.0–1.5 FTE (character art, rigs, cutaways) | 1.0–1.5 FTE (layered busts, biomes, UI) |
| **Narrative & Writing** | Minimal contractor (flavor barks) | Minimal (card text, event blurbs) | 0.5 FTE (or founder-writer; core pillar!) | 0.25–0.5 FTE (event decks, lore snippets) |
| **Audio / Music (Contracted)** | \$4K–\$12K (SFX + lean synth OST) | \$8K–\$20K (foley hits + adaptive loops) | \$15K–\$35K (tactile SFX + leitmotif OST) | \$15K–\$40K (diegetic foley + folk/war OST) |
| **QA, Playtest Ops & Tooling** | \$2K–\$6K (Discord volunteers + script fuzz) | \$6K–\$15K (balance sim + extern QA) | \$12K–\$30K (room-solvability QA pass) | \$15K–\$35K (regression suite + EA triage) |
| **Localization (Launch Languages)** | \$3K–\$8K (low word count! 5–8 langs) | \$8K–\$18K (keyword glossary + 6–8 langs) | \$18K–\$45K *(defer heavy idioms until post-launch)* | \$20K–\$50K (events + UI; high DE/ZH/RU/PL value) |
| **Legal, Rating, PR & Contingency (15%)** | \$10K–\$22K | \$20K–\$45K | \$40K–\$95K | \$50K–\$115K |
| **Implied Monthly All-In Burn** | \$4.2K–\$8.3K/mo *(sweat-equity heavy)* | \$6.7K–\$12.5K/mo | \$10.4K–\$21.7K/mo | \$12.5K–\$20.8K/mo *(post-EA rev offsets Yr 2–3)* |

*Methodology Note:* Above figures represent **Illustrative Model** cash budgets assuming founder sweat equity or regional cost-of-living arbitrage (e.g., Central/Eastern Europe, Canada, UK outside London, or bootstrapped US founders). If paying **three market-rate Western senior engineers \$120K+ burdened salary each** (\$30K+/mo burn), a 24-month cycle consumes **\$720K before contracting a single sound effect or translator**—forcing teams into either Profile D revenue-bearing Early Access or publisher financing.

### The Core Break-Even Rule (Backward Net-Revenue Math)

Never budget against sticker MSRP. Industry tracking summarized by IndieWolverine and GameDiscoverCo shows that between Valve's 30% platform cut, VAT/sales taxes, regional pricing (~20% blended below USD), launch discounts (10–15%), and median refund rates (**9.5% overall: ~8.0% for 1.0 launches and ~12.4% for Early Access**, per GameDiscoverCo's 2025 survey cited by IndieWolverine), developers typically retain **55%–63% of US list price before any publisher recoup or split** ([IndieWolverine, 2026](https://indiewolverine.com/steam-wishlists-guide/)).

- **Illustrative Model Check:** A Profile B title priced at **\$19.99 MSRP** retaining ~\$11.50 net per unit (self-published) on a **\$250,000 budget** requires **~21,740 blended full-equivalent units** across Year 1–2 just to break even on cash burn—*zero profit, zero sequel seed*. That implies targeting **\$350K–\$500K net (~30K–45K units)** for studio sustainability, which maps cleanly to the ~1,000–1,500+ review tier on Steam (compare *Cyber Knights: Flashpoint*'s ~60K est. units / \$1.3M est. gross on VG Insights for a 93.6%-rated self-published squad RPG ([Video Game Insights, 2026](https://app.sensortower.com/vgi/game/cyber-knights-flashpoint))).

---

## 3. The 100-Point Studio Capability-Fit Scorecard

Before locking a greenlight brief, every founding team must score its **actual shipped capability—not aspirational taste—out of 100 points** across the ten execution bottlenecks that break small-indie tactics games.

| # | Capability Dimension (Max 10 Pts) | 1–3 Pts (Red Flag) | 4–6 Pts (Viable w/ Mitigation) | 7–10 Pts (Strategic Edge) | Profile Weight Emphasis |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Systems & Combinatorial Design** | Prefers linear scripts; weak math modeling | Shipped 1 prototype; grasps synergy curves | Deep mastery of emergent verbs & balance sheets | Critical for **A, B, D** |
| 2 | **Deterministic Sim & Rewind Engineering** | Spaghettified UI-coupled state logic | Clean OOP separation, basic save/load | Pure headless state machine, undo stacks, seeded RNG | Critical for **A, C** |
| 3 | **Tactical AI & Encounter Scripting** | Relies solely on stat bloat for difficulty | Basic state-machine/heuristic scoring | Utility AI, intent telegraphing, threat-evaluation tuning | Critical for **A, D** |
| 4 | **Character Writing, Humor & Narrative** | Generic lore dumps; wooden exposition | Competent event blurbs & faction hooks | Sharp comedic/dramatic voice; tight editor discipline | Critical for **C** *(helpful D)* |
| 5 | **2D/Isometric Art Speed & Readability** | Needs 3D photoreal asset packs to look good | Clean low-poly or licensed stylized kits | Fast cohesive silhouette style w/ high figure-ground pop | All (**A–D**) |
| 6 | **UI/UX Telemetry & Information Design** | Text-heavy tooltips, cluttered nested menus | Standard icons & basic hover previews | Effortless shot/push/combo previews on first sight | All (**A–D**) |
| 7 | **Internal Tooling & Level-Editor Velocity** | Builds levels directly in raw scene files | Spreadsheet/JSON data pipelines | Fast custom editor w/ live play-in-place iteration | Critical for **C, D** |
| 8 | **Community Management & EA Cadence** | Radio-silent for 6 months; fears feedback | Monthly dev diaries & Discord triage | Weekly hotfixes, transparent roadmaps, stream engagement | Critical for **D** *(helpful B)* |
| 9 | **Financial Runway & Burn Tolerance** | <12 months cash; zero savings buffer | 12–24 months runway w/ contractor flex | 24–36 months buffer OR non-dilutive grants/pub deal | Critical for **C, D** |
| 10 | **Cross-Discipline Shipped Track Record** | Zero finished commercial/jam releases | Shipped 2–3 jam or mobile/itch builds | Shipped 1+ commercial Steam game on time | All (**A–D**) |

### Interpretation Thresholds

- **80–100 pts:** High execution confidence. Proceed directly to the profile's 90-Day Vertical Slice.
- **65–79 pts:** Viable with targeted scope trimming or a single specialized contractor (e.g., hiring a freelance UI designer for Dimension #6 or narrative editor for #4).
- **50–64 pts:** **Demote one budget tier** (e.g., C → A, or D → B) before writing production code.
- **Below 50 pts:** Do **not** build a commercial squad tactics game yet; ship a 6-week micro-grid jam prototype first to validate Dimension #2, #5, and #6.

---

## 4. Profile-by-Profile Execution Playbooks

### 4.1 Profile A: Deterministic Micro-Grid Roguelite Puzzle-Tactics (1–3 Devs, \$50K–\$150K, 12–18 mos)

**Anchor Comps:** *Into the Breach* (2018; 2-person core founders at Subset Games plus freelance writer/composer — [Wikipedia, 2026](https://en.wikipedia.org/wiki/Into_the_Breach)), *Hoplite* (hex micro-grid roguelike). **Target Platform:** PC/Steam + Steam Deck primary; Switch / mobile / tablet follow-on via touch-friendly cells. **Core Promise:** Every turn is a transparent, chess-like life-or-death spatial puzzle resolved in under 90 seconds with **zero unfair RNG**.

#### Ruthless Scope-Cut vs. Must-Keep Table (Profile A)

| Must-Keep (Non-Negotiable Core) | Cut Without Mercy (Scope Killers) |
| :--- | :--- |
| **Fixed small grid** (`6×6` to `8×8`, single elevation plane or 1 simple cliff rule) | Multi-floor verticality, free-orbit 3D camera, rotatable occlusion walls |
| **100% deterministic enemy intent telegraphs** (exact target tile + order numbers) | Hit-chance `%` tables, partial cover rolls, overwatch reaction interrupts |
| **Displacement verbs** (push, pull, swap, bounce, spawn block, friendly-fire redirect) | Stealth vision cones, sound propagation, ammunition/reloading logistics |
| **Single-turn Undo / "Reset Turn" button** (non-negotiable puzzle trust) | Multiplayer PvP, co-op lobbies, ranked ladders, anti-cheat servers |
| **Crisp pixel/vector figure-ground polarity** (readable at `1280×800` Steam Deck) | 3D humanoid skeletal rigs, mocap, voice acting, animated cutscenes |
| **20–40 min complete run arc** with instant restart & unlockable squads | Persistent base building, tech trees, crafting materials, inventory grids |

#### Content-Multiplier Architecture (Profile A)

Instead of authoring 100 bespoke missions, multiply **30–60 hours of replayability** from four tightly coupled combinatorial tables:
1. **Archetype-Driven Enemy Roster (8–12 base types × 2–3 Elite mutations):** An Alpha variant adds one visual tint/horn layer plus one rule flag (e.g., *Armored*, *Web-On-Spawn*, *Explodes-On-Death*), tripling tactical permutations with <10% art cost.
2. **Modular Squad Kits (6–10 playable 3-unit teams):** Built from reusable weapon/utility verbs stored as composable data assets (targeting mask + damage + displacement vector + tile state change). Players mix custom squads in run 10+.
3. **Environmental Tile Rules (5–7 interactive states):** Fire, smoke, chasm, ice, acid, mine, conveyor—every displacement ability instantly inherits new solutions on every biome without scripting per-map exceptions.
4. **Parameterized Difficulty / Pact Modifiers:** Hard/Unfair/Challenge ladders unlock via toggles (turn limit, extra spawn, fragile objectives) rather than building separate campaign acts.

#### 90-Day Vertical Slice Roadmap (Profile A)

- **Days 1–30 (Headless Proof):** Pure graybox `8×8` board, 1 player squad (3 units), 3 enemy types, deterministic telegraph arrows, knockback collisions, and automated solver/unit tests verifying zero desyncs on `Undo`. **Day-30 Gate:** If pushing enemies into hazards/each other isn't fun with untextured colored squares, pivot verbs immediately.
- **Days 31–60 (Visual Polarity & Audio Juice):** Lock final art palette/tile resolution, add crisp damage-preview overlays (`skull` icon for lethal push, yellow arrow for bumped target), 1-frame hitstop, screen-shake micro-bursts, and placeholder SFX. Add run-progression draft screen (3-choice reward).
- **Days 61–90 (Demo Slice & Playtest Gate):** Ship 1 full biome (~5 encounters + boss), 2 unlockable squads, and Steam page hook screenshots. Run 15 blind playtests; hit **zero unexplained deaths** and **≥35 min median playtime** before greenlighting Months 4–15 content scaling.

---

### 4.2 Profile B: Tactical Deckbuilder / Grid-Arena Hybrid (2–4 Devs, \$120K–\$300K, 18–24 mos)

**Anchor Comps:** *Fights in Tight Spaces* (Ground Shatter, \$24.99; ~\$2M–\$4.1M Third-Party Estimate spread across VG Insights/Gamalytic — [Steam Store, 2026](https://store.steampowered.com/app/1265820/Fights_in_Tight_Spaces/)), *StarVaders* (breakout grid-deckbuilder hybrid, **\$3.9M est. revenue / 225K est. units / 97% positive** on VG Insights — [Video Game Insights, 2026](https://app.sensortower.com/vgi/game/starvaders)), indie-distilled *Marvel's Midnight Suns* (stripping the expensive 3D Abbey). **Target Platform:** PC/Steam + Steam Deck; Switch/tablet strong secondary lanes. **Core Promise:** Every turn fuses **hand-management deckbuilding variance** with **deterministic spatial knockback** so players improvise John Wick / superhero choreography every encounter.

#### Ruthless Scope-Cut vs. Must-Keep Table (Profile B)

| Must-Keep (Non-Negotiable Core) | Cut Without Mercy (Scope Killers) |
| :--- | :--- |
| **Compact claustrophobic arenas** (`5×5` to `9×11` rooms with walls, rails, pits) | Open-world exploration hubs (e.g., *Midnight Suns*' entire 3D Abbey social sim!) |
| **Tight keyword card grammar** (4–6 core symbols: Move, Push, Block, Momentum, Counter) | Walls of multi-paragraph Yu-Gi-Oh card text requiring glossary lookup |
| **Card-to-tile live ghost preview** (hovering a card highlights trajectory & collisions) | Cutscene cinematics, full voice-over, branching romance/friendship meters |
| **Deck-thinning, upgrade, & relic draft nodes** between 3–5 min encounters | Complex equipment durability, limb-location damage, crafting stations |
| **Snappy 0.3s–0.6s resolution choreography** (combo replay option for finishers) | Real-time physics ragdolls causing stuck-unit bugs or slow turns |
| **Daily Challenge / Seeded Leaderboard** (low-cost retention multiplier) | Asynchronous or real-time PvP multiplayer balance treadmill |

#### Content-Multiplier Architecture (Profile B)

1. **Data-Driven Effect-Node Architecture:** Author cards strictly as composable JSON/Resource graphs (`Cost` + `RangeMask` + `List<EffectPrimitive>`), letting designers build 150–250 cards and upgraded `+` variants in weeks without writing bespoke scripts per card.
2. **Synergy Archetypes × Dual-Class Drafting:** Ship **3 distinct playable decks/agents** (e.g., Brawler, Striker, Tech/Trickster) whose card pools share 20% universal movement/utility cards and unlock cross-deck drafting at higher mastery—multiplying run builds exponentially without doubling animation sets.
3. **Recycled Room-Template Library (20–30 arenas × spawn-wave tables):** Vary hazard props, glass railings, exit doors, and VIP tiles across the same structural geometry (barroom, subway, vault, rooftop) to cut 3D/2D environment cost by ~65%.
4. **Ascension / Threat-Level Ladder (10–20 tiers):** Stack simple ruleset mutators (*+1 armor on elites*, *smaller hand*, *no heal at act boss*) to turn one 45-minute act loop into a 100-hour streamer obsession.

#### 90-Day Vertical Slice Roadmap (Profile B)

- **Days 1–30 (Card-Grid Loop):** 40 cards across 1 archetype, 1 `7×7` room template, 4 enemy archetypes with telegraphed attacks, drag-and-drop card targeting with live push/bump previews, turn draw/discard cycle, and energy/momentum counter.
- **Days 31–60 (Kinesthetics & Clarity):** Card fan animation, snappy lunge/knockback squash-and-stretch (reuse generic rig keyframes!), dynamic hitstop, camera punch on ring-out kills, and 20-card upgrade/shop draft between 3 sequential fights.
- **Days 61–90 (Act-1 Demo Slice):** 60–75 cards, 2 starter relics, 1 mini-boss, 4 arena templates, and telemetry logging **card pick rate, skip rate, and dead-hand turns**. **Day-90 Gate:** Zero cards picked <5% or >80% of runs; demo median playtime **≥45 minutes** (matching breakout deckbuilder stickiness).

---

### 4.3 Profile C: Authored Character-Driven Rewind Tactics Campaign (3–6 Devs, \$250K–\$650K, 24–30 mos)

**Anchor Comps:** *Tactical Breach Wizards* (Suspicious Developments; ~3 core salaries, **284,002 launch wishlists**, **>100K copies in <1 month**, 97% positive Steam — [GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this); [Pitch Archive, 2018](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)), *Invisible, Inc.*, *SteamWorld Heist*. **Target Platform:** PC/Steam + Steam Deck; Switch 2/console follow-on. **Core Promise:** Handcrafted, unforgettable squad banter and crisp set-piece room puzzles where **infinite rewind** transforms failure into joyful optimization instead of save-scumming dread.

> [!WARNING]
> **The Handcrafted-Content Schedule Warning (*Tactical Breach Wizards* Reality Check)**
>
> Tom Francis openly explained why *Tactical Breach Wizards* took **6.8 years** despite its lean team: *"You can't just make all the systems, then make all the content… each new chunk of content you build also needs new enemy types, abilities, and mechanics"* ([GameDiscoverCo, 2024](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this)). Profile C **cannot** use blind waterfall scheduling—if you hold a 6-person payroll open for 6 years, burn exceeds \$1M. Strictly cap campaign scope at **10–14 hours (30–40 tight encounters across 3–4 Acts)**, freeze new character mechanics at Month 14, and ship **a built-in Level Editor + Steam Workshop** so the community supplies post-campaign longevity.

#### Ruthless Scope-Cut vs. Must-Keep Table (Profile C)

| Must-Keep (Non-Negotiable Core) | Cut Without Mercy (Scope Killers) |
| :--- | :--- |
| **Infinite per-step Rewind stack** + full-turn Reset (*command-pattern snapshot*) | Strategic overworld map, base building, global doom clocks, resource grinding |
| **4–6 fiercely distinct handcrafted squadmates** (zero filler clones) | Procedural generic recruits, permadeath replacement loops, gear-loot RNG |
| **High-craft written banter via static/reactive 2D bust portraits** | Full 3D lip-synced cutscenes, branching 50-ending plots, full voice acting *(use expressive text blips!)* |
| **Optional "Confidence" / Bonus Objectives per room** (replay incentive!) | Randomized filler side-missions that dilute pacing & art polish |
| **Built-in Room Editor + Workshop sharing** (multiplies long-tail hours) | Procedural map generator *(causes unsolvable puzzle rooms!)* |
| **Instant-snap deterministic previews** (exact knockback chains & window drops) | True ballistic physics, granular AP decimals, destructible mesh voxels |

#### Content-Multiplier Architecture (Profile C)

1. **Dual-Layer Objectives per Room:** Every handcrafted room takes days to tune—so extract **2×–3× engagement** by layering a generous *Clear* state (accessible to story buyers) alongside 1–2 **character-voiced optional mastery challenges** (*"Throw 2 guards out one window"*, *"Clear in 1 turn"*, *"Take zero hits"*).
2. **Expressive Bust-Token Dialogue Layers:** Rather than rigging 3D actors in cinematics, author **6–8 layered 2D expressions** (smug, panicked, deadpan, injured) per hero. A writer can revise a joke or foreshadowing beat in 90 seconds inside plain-text Yarn/Ink scripts—unlocking *TBW*-grade writing polish on an indie budget.
3. **Perk-Branch Modularity (2–3 choices per hero ability):** Rather than inventing 40 new spells, ship 5 heroes × 3 core abilities × 2 rule-bending perk upgrades (e.g., *push distance +1*, *refund mana on kill*, *swap self with target*) unlocked with bonus-objective points.
4. **Shippable Internal Editor:** The exact room-editing tool designers build in Month 2 becomes the player-facing Steam Workshop editor in Month 22 (zero wasted tooling throwaway; *TBW* ran closed beta fan-level testing as early as 2020!).

#### 90-Day Vertical Slice Roadmap (Profile C)

- **Days 1–30 (Rewind Kernel & Room Editor):** Build command-pattern snapshot undo/redo (supporting infinite rewind *including* triggered chain reactions like knockback-into-pit-into-explosion), 1 isometric cutaway room, 2 distinct heroes with contrasting breach verbs (e.g., *Blast* + *Swap*), and 2 enemy types.
- **Days 31–60 (Voice Proof & Act-1 Sequence):** Add expressive bust-portrait dialogue overlay (text-only with audio blip ticks), 4 consecutive handcrafted rooms introducing 1 new twist per room, and 1 optional bonus objective per room.
- **Days 61–90 (Pitch/Trailer Slice):** Cut 60-second hook gif/trailer capturing the premise in 3 seconds (*defenestration / chain combo / witty retort*), run 20 blind playtests measuring **rewind usage & dialogue skip rate**. **Day-90 Gate:** ≥80% playtesters report laughing or smiling at banter *and* solve Room 4 using rewind without developer hints.

---

### 4.4 Profile D: Systemic Mercenary Company & Open-World Sandbox (3–6 Devs, \$300K–\$750K, 24–36 mos incl. 12–18 mo EA)

**Anchor Comps:** *Battle Brothers* (Overhype Studios; EA Apr 2015 → 1.0 Mar 2017 → **~886.6K–1.3M est. Steam copies**, 89% positive English — [Wikipedia, 2026](https://en.wikipedia.org/wiki/Battle_Brothers)), *Wildermyth* (Worldwalker Games; **6 full-time employees**, EA Nov 2019 → 1.0 Jun 2021, 95% positive — [Wikipedia, 2026](https://en.wikipedia.org/wiki/Wildermyth)), *Cyber Knights: Flashpoint* (Trese Brothers; EA Oct 2023 → 1.0 Jun 2025, 93.6% positive, **\$1.3M est. revenue** — [Steam Store, 2026](https://store.steampowered.com/app/1021210/Cyber_Knights_Flashpoint/); [Video Game Insights, 2026](https://app.sensortower.com/vgi/game/cyber-knights-flashpoint)), and *Wartales*-lite (referencing Shiro Games' sandbox loop — [Steam Store, 2026](https://store.steampowered.com/app/1527950/Wartales/)). **Target Platform:** PC/Steam primary (DACH, EU, NA, China, Eastern Europe core); Steam Deck Playable; console ports *strictly post-1.0*. **Core Promise:** An endlessly replayable, ironman-friendly mercenary war-story generator powered by **scars, payroll panic, emergent events, and modding longevity**.

#### Ruthless Scope-Cut vs. Must-Keep Table (Profile D)

| Must-Keep (Non-Negotiable Core) | Cut Without Mercy (Scope Killers) |
| :--- | :--- |
| **2D/2.5D layered bust tokens or papercraft cutouts** (zero limb-rig bloat) | Full 3D skeletal combat animations, destructible voxel terrain, free-orbit camera |
| **High-stakes strategic ledger** (daily wages, food/ammo, wounds, contracts) | 4X city building, diplomacy grand-strategy tech trees, voiced quests |
| **Permadeath + Permanent Scars/Traits** (turn defeats into stories, not reloads) | Scripted AAA cinematics, full voice-over, handcrafted linear 40-hour plot |
| **Viewer/Player Custom Naming + Seeded World Maps** (Ironman streamer gold!) | Online co-op/multiplayer *(adds 6–12 mos sync bugs; cut unless core studio DNA!)* |
| **Exposed Plain-Text/Script Data Tables (Lua / Squirrel / JSON)** for modding | Encrypted binary asset packs that lock out *Legends*-style overhauls |
| **Dedicated Early Access Architecture** (save-compatibility discipline + beta branches) | Console sim-ship certification during EA *(freezes patch velocity!)* |

#### Content-Multiplier Architecture (Profile D)

1. **Layered Visual Paperdoll System:** *Battle Brothers*' greatest production hack is omitting leg animations entirely—using **torso bust tokens stacked from modular head/hair/beard/scar/helmet/armor/weapon sprites** (giving thousands of unique mercenary silhouettes and visible gear upgrades at ~10% the cost of animated 2D walk cycles!).
2. **Modular Event-Deck Narrative (*Wildermyth* / *Battle Brothers* Model):** Build a tag-conditional event engine (`if company.has_trait("Drunkard") and terrain == "Forest" and gold < 500 → fire Event #142`). Writing 150 crisp 200-word events (30K words total, **cheap to localize!**) produces years of emergent campfire storytelling.
3. **Faction / Biome Contract Matrix (4–5 factions × 5–6 contract templates):** Escort, Clear Camp, Hunt Beast, Hold Line, Raid Caravan—multiplied by biome terrain tags, faction armor/weapons, and late-game **Crisis States** (undead tide, noble war, invasion) that reshape the same overworld map dynamically.
4. **Mod-First Externalization:** Ship balance constants, perk trees, item stats, and events in human-readable scripts from Day 1. Overhype's externalized Squirrel architecture fostered **1,075 mods and 4.3M unique downloads** (including the massive *Legends* overhaul), extending *Battle Brothers*' commercial life past a decade into 2026–2027!

#### 90-Day Vertical Slice Roadmap (Profile D)

- **Days 1–30 (Tactical Grid + Company Ledger):** Hex/square battlefield, 1 faction of 3 enemy units, 6 mercenary bust-token layers, AP/fatigue or 2-action combat, morale/armor-vs-HP duality, permanent injury table, and minimal overworld map node with 2 contract buttons + payroll tick.
- **Days 31–60 (Emergent Loop & Event Engine):** Add 15 tag-conditional camp/road events, shop/repair loop, town reputation, 1 mini-crisis difficulty ramp, custom merc renaming, and deterministic seed display for bug repros.
- **Days 61–90 (EA-Readiness Audit):** Complete 10 full 3-hour internal ironman runs tracking **bankruptcy curves, Day-10 attrition walls, and tactical speed toggles** (`2×`/`3×` enemy speed!). **Day-90 Gate:** Do *not* enter Early Access until a blind strategy player reaches Day 15 autonomously with zero spreadsheet tutorials, and save files survive a mock schema patch cleanly.

---

## 5. Production Stage-Gate & Combinatorial Architecture Diagrams

### 5.1 90-Day Vertical Slice to Ship Stage-Gate Roadmap (Profiles A–D)

```mermaid
flowchart TD
    G0["Gate 0: Concept & 100-Pt Fit Audit - Select Profile A, B, C, or D (Block E if 1-6 devs)"] --> S1["Days 1-30: Headless Core Proof - Graybox grid, core verb, deterministic sim + Undo"]
    S1 --> D1{"Fun w/ Colored Squares? - Zero State Desyncs?"}
    D1 -->|No| P1["Pivot Core Verb / Action Economy - (Max 14-day retry, else kill)"]
    P1 --> S1
    D1 -->|Yes| S2["Days 31-60: Readability & Meta Hook - Art polarity, previews, 1 draft/event loop, SFX"]
    S2 --> S3["Days 61-90: Playtest Vertical Slice - 1 biome/act, telemetry hooks, 15-20 blind testers"]
    S3 --> D2{"Median Playtest Time OK? - A>=35m, B>=45m, C=laugh/solve, D=Day 15"}
    D2 -->|No| P2["Fix Onboarding, UI Telemetry & Pacing - Re-test before hiring contractors"]
    P2 --> S3
    D2 -->|Yes| G1["Gate 1: Full Production & Steam Page - Freeze core mechanics; lock art & scope table"]
    G1 --> PA["Profiles A & C: Straight-to-1.0 - Next Fest Demo + TactiCon + Closed Beta"]
    G1 --> PB["Profiles B & D: Early Access Option - EA w/ 12-18 mo runway & beta branch cadence"]
    PA --> L1["1.0 Launch + Workshop / Fast-Patch Tail"]
    PB --> L2["EA Patch Cadence -> 1.0 Relaunch + Paid DLC"]
```

### 5.2 Small-Indie Content-Multiplier Engine vs. Linear Authored Bloat

```mermaid
flowchart LR
    subgraph CORE["Small-Team Core Investment (Fixed Cost)"]
        E1["6-12 Enemy Archetypes"]
        E2["3-6 Unit Kits / Bust Layers"]
        E3["4-6 Terrain / Hazard Rules"]
        E4["Composable Event / Card Data"]
    end

    subgraph MULT["Combinatorial Multiplier Layer (Low Marginal Cost)"]
        M1["Elite Mutators (Armor / Volatile / Aura)"]
        M2["Synergy Relics & Perk Forks"]
        M3["Recycled Room / Chunk Templates"]
        M4["Ascension / Crisis Modifiers"]
    end

    subgraph OUT["Player-Facing Value & Retention"]
        O1["30-100+ Hrs Replayable Runs"]
        O2["Ironman Streamer Story Hooks"]
        O3["Modding / Workshop Longevity"]
    end

    E1 --> M1
    E2 --> M2
    E3 --> M3
    E4 --> M4
    M1 --> O1
    M2 --> O1
    M3 --> O2
    M4 --> O2
    E4 --> O3
    M2 --> O3
```

---

## 6. Playtest Protocols & Quantitative Telemetry Gates

Chris Zukowski's Steam benchmark studies demonstrate why **silent, telemetry-backed playtesting beats Discord praise**: across indie demos surveyed by How To Market A Game, the **median indie demo playtime sits around 12 minutes—and the median indie game fails**—whereas breakout hits sustain **42–86+ minutes median demo playtime** ([How To Market A Game, 2022](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/); [How To Market A Game, 2026](https://howtomarketagame.com/2026/08/18/the-week-of-the-golden-age/)). In turn-based tactics, long demos reflect *deep cognitive absorption*—provided players aren't stalled by confusing UI.

### The 5-Phase Indie Tactics Playtest Protocol

1. **Silent Screen-Share First (Months 3–6, n = 10–15 naive testers):** Do *not* explain controls, cover icons, or card keywords. Track the exact second a tester hovers confusedly over an icon for >10 seconds. Rule of thumb: **if 3 testers misread the same preview, change the icon—never add a paragraph tutorial popup**.
2. **Event-Funnel Instrumentation (Steam Playtest / Demo Builds):** Log anonymous, opt-in funnel events at: `Launch` → `First Action` → `First Kill` → `Turn 3 Reached` → `Mission 1 Complete` → `Draft/Shop Completed` → `Mission 2 Started` → `Run End`. Drop-offs >25% between `First Action` and `First Kill` usually indicate pacing drag or an unfair surprise hit (*XCOM* miss shock).
3. **Balance & Pick-Rate Telemetry (Profiles B & D):** Record card/perk pick rates, enemy lethality per encounter, average turn count, and Undo/Rewind count per room (Profile C). Any perk picked >75% of the time is a *tax*, not a choice; any enemy wiping >30% of blind parties before Act 1's end needs telegraph sharpening, not mere HP cuts.
4. **Input-Friction Audit (Mouse + Steam Deck):** Require 3 testers to finish Mission 1 **using only a gamepad / Steam Deck at `1280×800`** without touching a mouse. Fix tiny fonts (<12px effective), tooltip clipping, and multi-click confirm loops before Next Fest.
5. **The "Day-After Return" Signal (Profiles A, B, D):** Ask testers zero leading questions; simply observe whether ≥30% organically relaunch the build within 48 hours without being prompted.

### Quantitative Greenlight & Demo Health Targets (`Illustrative Model`)

| Metric | Red Flag (Stop & Fix) | Viable Band | Breakout Signal |
| :--- | :--- | :--- | :--- |
| **Demo Median Playtime** | `< 20 min` | `30–45 min` | `> 60 min` |
| **Mission 1 Completion Rate** | `< 50%` | `65%–78%` | `> 80%` |
| **First-Turn Understanding (No Hints)** | `< 60%` testers | `75%–85%` | `> 90%` |
| **Undo / Rewind Bug/Softlock Rate** | Any crash in 50 runs | `< 1%` minor UI glitch | `0` reproducible desyncs |
| **Average Enemy Phase Duration** | `> 12 sec` unskippable | `4–8 sec` (`2×` toggle) | `2–4 sec` snappy / instant |

---

## 7. Death-Trap Postmortems & Cautionary Case Studies

Studying failures—and brutally expensive successes—saves small teams more capital than idolizing outliers. Each case below isolates a structural **tactics execution trap** backed by documented reporting or developer postmortems.

### 7.1 Leikir Studio (Closed January 16, 2026) — Licensed IP & Multi-Project Publisher Dependency

In **January 2026**, Paris-based parent company PulluP Entertainment (formerly Focus Entertainment) announced the **closure of Leikir Studio**—acquired in 2022 and developer of *Metal Slug Tactics* (with Dotemu/Gamera), *Rogue Lords*, and *Synergy* ([GamesMarkt, 2026](https://www.gamesmarket.global/pullup-entertainment-closes-leikir-studio/); [Worthplaying, 2026](https://worthplaying.com/article/2026/1/16/news/148725-metal-slug-tactics-developer-leikir-studio-shut-down/); [Insider Gaming, 2026](https://insider-gaming.com/video-game-studios-shut-down-2026/)).
- **The Indie Tactics Lesson:** Even shipping a high-profile licensed tactics adaptation (*Metal Slug Tactics*) into Game Pass and multi-platform retail **does not guarantee studio survival** when studio overhead scales up, multiple genres run concurrently (tactics + roguelite + city builder), and parent-publisher portfolio thresholds rise. Small-indie teams must **never assume an IP license or acquisition insulates against unit-economics risk**: licensed royalties, console certification across Switch/PS/Xbox, and expectations calibrated for legacy arcade nostalgia sharply raise the break-even bar compared to a self-owned Profile A/B micro-grid game.

### 7.2 *Phoenix Point* (2017–2019) — Crowdfunding Scope Creep vs. AAA Comp Expectations

Created by *X-COM* legend Julian Gollop, Sofia-based Snapshot Games self-funded \$450,000 into Year 1 of *Phoenix Point*, then launched an April 2017 Fig campaign seeking \$500,000 more—with Gollop candidly warning *"There is no Plan B"* ([Wikipedia — Snapshot Games, 2026](https://en.wikipedia.org/wiki/Snapshot_Games)). Despite raising **>\$765,000 from 10,300+ backers** and operating at Bulgarian costs estimated around one-third of US rates, market comparisons to Firaxis's big-budget *XCOM 2* ballooned scope: dynamic alien mutations, free-aim ballistics, three competing human factions, and 3D destructible maps forced delays into late 2019, team growth to **35 developers**, and a one-year **Epic Games Store exclusivity deal** (reported via a Fig investor at roughly **US\$2.25M** `Third-Party Estimate` / investor report) that triggered major backer backlash and refunds ([Wikipedia — Phoenix Point, 2026](https://en.wikipedia.org/wiki/Phoenix_Point)).
- **The Indie Tactics Lesson:** **Crowdfunding numbers anchor audience expectations to AA/AAA polish while funding only a fraction of the bill.** Never promise dynamic mutation ecosystems *plus* free-aim physics *plus* 3-faction Geoscapes on a \$750K indie envelope—even with regional salary arbitrage.

### 7.3 *The Banner Saga* Trilogy (2012–2016) — Crunch, Distributed Lag & Porting Bandwidth Drain

In his candid *Game Developer* postmortem for *The Banner Saga 2* (June 2016), Stoic Studio co-founder and technical director John Watson documented what followed their famed 2012 Kickstarter breakout: *"two years of brutal crunch to get the first game launched"*, remote contributors scattered across Australia, North America, Europe, and Russia introducing async communication lag, unresolved tooling irritants carrying over from Game 1, and a **disastrous initial console/Vita porting partnership** that consumed Watson's engineering bandwidth before Stoic pulled the plug and brought in Shiny Shoe ([Game Developer — Banner Saga 2 Postmortem, 2016](https://www.gamedeveloper.com/design/postmortem-stoic-studio-s-i-the-banner-saga-2-i-); [Game Developer — Porting Banner Saga, 2016](https://www.gamedeveloper.com/design/the-not-so-simple-process-of-porting-i-the-banner-saga-i-to-game-consoles)). Watson summarized the twin small-team crunch drivers: **release-timing pressure** (*keeping trilogy hype alive*) and **cash-horizon panic** (*finishing before payroll hits zero*).
- **The Indie Tactics Lesson:** **Do NOT attempt simultaneous console porting during core PC development on a 4-person team**, and **kill failing contractor relationships at the first missed milestone** rather than riding sunk-cost optimism. Remember also Stoic's bright side: hand-drawn rotoscoped 2D art was reusable, and their cloud-built private Steam branch served playable builds in under 5 minutes—a best practice every Profile C/D team should copy Day 1.

### 7.4 *Mordheim: City of the Damned* (2015) — Hardcore Friction, UI Load Debt & Premature Multiplayer

Rogue Factor's Focus-published 3D adaptation of Games Workshop's tabletop skirmisher landed at **74/100 Metacritic** (all-time Steam peak **2,715 CCU**; [Wikipedia, 2026](https://en.wikipedia.org/wiki/Mordheim:_City_of_the_Damned); [SteamDB, 2026](https://steamdb.info/app/276810/charts/)). While praised for morbid atmosphere and deep customization, critics and players flagged **weak AI, steep unforgiving onboarding, clunky UI, long loading times, and languid combat pacing**—plus divisive RNG spikes where dodge streaks or early morale routs robbed players of looting opportunities. Crucially, the team shipped **campaign, skirmish, and multiplayer modes**, splitting QA and balancing resources across three distinct pillars.
- **The Indie Tactics Lesson:** In a 1–6 dev tactics budget, **multiplayer PvP + 3D third-person vertical ruins + high-variance tabletop dice** is a lethal cocktail. Nail single-player pacing, deterministic readability, and snappy load times before thinking about PvP lobbies.

### 7.5 Scope-Discipline Contrast: *Frozen Synapse* vs. *Marvel's Midnight Suns*

Compare Mode 7's 3-person *Frozen Synapse* (2011; stripped-down clean vector floorplans, TorqueScript engine, direct paid beta earning ~\$135K+ early cash; [Wikipedia, 2026](https://en.wikipedia.org/wiki/Frozen_Synapse)) against Firaxis's *Marvel's Midnight Suns* (2022; UE4, ~65,000 voiced lines, 2+ hours of cinematics, licensed Marvel royalties—Take-Two called it a *"critical success"* that *"did not meet"* commercial expectations, leading to canceled Switch port and layoffs; [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)). The lesson is invariant across budgets: **presentation bloat never rescues a niche genre's revenue ceiling—keep fixed asset costs proportional to realistic tactics TAM**.

### Top 10 Scope-Death Traps & Automated Red-Flag Triggers

```mermaid
flowchart TD
    R1["Any 1-6 Dev Tactics Pitch"] --> C1{"Promises 3D Destructible Maps - OR Free-Orbit Camera?"}
    C1 -->|Yes| K1["RED FLAG: Profile E Trap - Cut to 2D/Iso fixed angle or seek >USD 1.8M"]
    C1 -->|No| C2{"Promises Online PvP / Co-op - at 1.0 Launch?"}
    C2 -->|Yes| K2["RED FLAG: Netcode + Balance Split - Defer PvP post-1.0 or cut permanently"]
    C2 -->|No| C3{"Full VO + >30 Min Cinematics - OR Console Sim-Ship?"}
    C3 -->|Yes| K3["RED FLAG: Burn Multiplier - Use bust tokens + text blips; PC/Deck first"]
    C3 -->|No| C4{"Linear Story Campaign - Entering Early Access?"}
    C4 -->|Yes| K4["RED FLAG: Spoiler Burn - Switch to Straight-to-1.0 (Ch. 15)"]
    C4 -->|No| OK["Proceed to 90-Day Vertical Slice - Track burn, median playtime & Undo tests"]
```

| Death Trap | Early Warning Symptom (Month 1–6) | Corrective Prescription |
| :--- | :--- | :--- |
| **1. The Invisible Profile E** | *"Just like XCOM 2, but with a small team!"* | Switch to 2D bust tokens, fixed iso camera, zero destructible meshes |
| **2. Simultaneous Console Sim-Ship** | Tech lead spends 40% of sprint on cert/shaders | Ship PC/Steam + Steam Deck Verified first; outsource ports post-1.0 |
| **3. Multiplayer Balance Vortex** | Two designers spend 3 weeks tuning PvP mirrors | Cut multiplayer entirely; add Daily Seeded Leaderboards instead |
| **4. Over-Engineered Narrative Pipeline** | Writing 100K words before Room 5 plays fun | Cap event/dialogue scripts; lock 2D layered busts; write *after* graybox |
| **5. Unreadable Probability Soup** | Playtesters hover confusedly >10s on shot icons | Show exact damage range, hit modifiers, & push outcomes diegetically |
| **6. No Headless Undo / Seeded RNG** | Bugs can't be reproduced; undo breaks animations | Decouple pure simulation state from rendering in Week 1 |
| **7. Zero Content Multipliers** | Every new battle requires bespoke art & AI scripts | Shift to mutators, room templates, relics, & parameterized crisis rules |
| **8. Sunk-Cost Contractor Drift** | Missed Milestone 1 met with "we'll catch up next month" | Contract kill-clauses + milestone acceptance tests on Day 1 |
| **9. Delayed UI/Telemetry ("Polish Later")** | Playing without previews until Month 16 | Build ugly-but-accurate preview overlays inside the first 60 days |
| **10. Running Out of Cash at 80% Done** | Zero 15% contingency + zero marketing lead time | Start Steam Coming Soon 6–12 mos pre-launch; maintain 3-mo cash reserve |

---

## 8. Execution Summary Checklist for Senior PMs

- **Lock Profile BEFORE Code:** Write down whether you are **A, B, C, or D** in your 1-page charter, and refuse any feature request belonging to a higher-tier profile without a corresponding budget/headcount change.
- **Automate Daily Builds & Deterministic Replay:** Every bug report should ship a seed + action log capable of replaying the exact tactical turn in <5 seconds (Stoic's cloud-served 5-minute build loop + deterministic state separation).
- **Treat the 90-Day Gate Seriously:** Never spend localization, audio, or marketing dollars until naive blind playtesters validate readability, joy-of-core-verb, and target demo playtime.
- **Design for the Channel You Have:** Read [Chapter 15](./35_commercial_strategy_early_access_streamers_and_demos.md) next to pair your production profile directly with Steam tag positioning, Early Access vs. 1.0 launch strategy, Next Fest demo framing, and *Ironman* streamer virality.

---

## References

1. [GamesMarkt (Jan 2026) — Pullup Entertainment Closes Leikir Studio](https://www.gamesmarket.global/pullup-entertainment-closes-leikir-studio/)
2. [Worthplaying (Jan 2026) — 'Metal Slug Tactics' Developer Leikir Studio Shut Down](https://worthplaying.com/article/2026/1/16/news/148725-metal-slug-tactics-developer-leikir-studio-shut-down/)
3. [Insider Gaming (Oct 2026) — Every Video Game Studio That Has Shut Down in 2026](https://insider-gaming.com/video-game-studios-shut-down-2026/)
4. [GamesMarkt (Feb 2026) — MENACE Early Access Launch & 20,623 Steam CCU](https://www.gamesmarket.global/menace/)
5. [Wikipedia (2026) — Phoenix Point](https://en.wikipedia.org/wiki/Phoenix_Point)
6. [Wikipedia (2026) — Snapshot Games](https://en.wikipedia.org/wiki/Snapshot_Games)
7. [Wikipedia (2026) — Fig (company)](https://en.wikipedia.org/wiki/Fig_(company))
8. [Game Developer (Jun 2016) — Postmortem: Stoic Studio's The Banner Saga 2](https://www.gamedeveloper.com/design/postmortem-stoic-studio-s-i-the-banner-saga-2-i-)
9. [Game Developer (Jan 2016) — The not-so-simple process of porting The Banner Saga to game consoles](https://www.gamedeveloper.com/design/the-not-so-simple-process-of-porting-i-the-banner-saga-i-to-game-consoles)
10. [Wikipedia (2026) — Mordheim: City of the Damned](https://en.wikipedia.org/wiki/Mordheim:_City_of_the_Damned)
11. [SteamDB (2026) — Mordheim: City of the Damned Charts](https://steamdb.info/app/276810/charts/)
12. [GameDiscoverCo (Sep 2024) — Tactical Breach Wizards: how this tiny team sold >100k in weeks](https://newsletter.gamediscover.co/p/tactical-breach-wizards-how-this)
13. [Pentadact / Tom Francis (Feb 2018) — Pitch: Tactical Breach Wizards](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)
14. [IndieWolverine (2026) — The Definitive Guide to Steam Wishlists (2027 Edition)](https://indiewolverine.com/steam-wishlists-guide/)
15. [How To Market A Game (Oct 2022) — What is a good median play time for a demo?](https://howtomarketagame.com/2022/10/26/what-is-a-good-median-play-time-for-a-demo-benchmark/)
16. [How To Market A Game (Aug 2026) — The week of the golden age (Mumpitz Games case)](https://howtomarketagame.com/2026/08/18/the-week-of-the-golden-age/)
17. [Wikipedia (2026) — Into the Breach](https://en.wikipedia.org/wiki/Into_the_Breach)
18. [Wikipedia (2026) — Battle Brothers](https://en.wikipedia.org/wiki/Battle_Brothers)
19. [Wikipedia (2026) — Wildermyth](https://en.wikipedia.org/wiki/Wildermyth)
20. [Wikipedia (2026) — Frozen Synapse](https://en.wikipedia.org/wiki/Frozen_Synapse)
21. [Wikipedia (2026) — Marvel's Midnight Suns](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)
22. [Steam Store (2026) — Fights in Tight Spaces](https://store.steampowered.com/app/1265820/Fights_in_Tight_Spaces/)
23. [Video Game Insights / Sensor Tower (2026) — StarVaders Steam Stats](https://app.sensortower.com/vgi/game/starvaders)
24. [Steam Store (2026) — Cyber Knights: Flashpoint](https://store.steampowered.com/app/1021210/Cyber_Knights_Flashpoint/)
25. [Video Game Insights / Sensor Tower (2026) — Cyber Knights: Flashpoint Steam Stats](https://app.sensortower.com/vgi/game/cyber-knights-flashpoint)
26. [Steam Store (2026) — Wartales](https://store.steampowered.com/app/1527950/Wartales/)
27. [Steam Store (2026) — MENACE](https://store.steampowered.com/app/2432860/MENACE/)
28. [Steam Store (2026) — Xenonauts 2](https://store.steampowered.com/app/538030/Xenonauts_2/)

---

[← Topic Index](../README.md) | [← Previous](./33_contrasting_candidate_product_profiles.md) | [Next →](./35_commercial_strategy_early_access_streamers_and_demos.md)
