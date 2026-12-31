[← Topic Index](../README.md) | [← Previous](./28_contrasting_candidate_product_profiles.md) | [Next →](./30_gtm_discovery_streamers_and_ua_strategy.md)

# Chapter 13: Execution Playbooks by Product Profile — 90-Day Vertical Slices, Soft-Launch KPI Kill-Gates, Level Factories & Scope Cuts

## 13.1 Execution Discipline Beats Concept Brilliance

Every casual puzzle graveyard is stocked with clever prototypes that failed *in production*: indie teams spending 18 months polishing an online PvP mode nobody queued for, or mobile studios pouring \$4 million into art assets *before* running a \$5,000 CPI test. Great execution differs radically between **Track 1 (Premium Indie Vertical-Slice Gating)** and **Track 2 (Mobile F2P / Hybrid-Casual Soft-Launch KPI Gating)**—yet both share one principle: **test the highest-risk assumption with the cheapest possible build, and cut ruthlessly when signals miss.**

```mermaid
flowchart TD
    subgraph Indie ["Track 1: 90-Day Premium Indie Vertical-Slice Gate (Profiles A to D)"]
        D1["Days 1 to 30: Greybox Core Loop + 'Juice' Toy (5-min Playable)"] --> G1{"Gate 1: Do 10 blind testers click 'Retry' unprompted?"}
        G1 -->|"No"| PIV1["Pivot Rule / Input / Feedback (Max 2 weeks)"]
        G1 -->|"Yes"| D2["Days 31 to 60: Vertical Slice + 10s Muted Clip + Steam Page"]
        D2 --> G2{"Gate 2: 3-sec Hook Clarity & Early Wishlist / CTR Check"}
        G2 -->|"Weak"| FIX2["Re-cut Hook, Palette & Shape Readability"]
        G2 -->|"Strong"| D3["Days 61 to 90: Closed Playtest + Next Fest Demo Spec + Scope Lock"]
        D3 --> G3{"Gate 3: Median Playtest >= 30 min (Roguelite) or >= 20 min (Cozy)?"}
        G3 -->|"Pass"| PROD["Enter Full Production + Port/Publisher Pitch"]
        G3 -->|"Fail"| KILL1["Kill or Rescope to Profile A Micro Release"]
    end
```

```mermaid
flowchart TD
    subgraph Mobile ["Track 2: Mobile Soft-Launch KPI Funnel & Kill-Gates (Profiles A-Hybrid & E)"]
        M1["Phase 1: CPI / Marketability Test (USD 2K to 10K, Tier-1 Meta/TikTok)"] --> MG1{"CPI Gate: Hybrid <= USD 1.20 / IAP <= USD 3.50?"}
        MG1 -->|"Fail"| MK1["Iterate Creative Hooks x2 or KILL Prototype"]
        MG1 -->|"Pass"| M2["Phase 2: Retention Soft Launch (Philippines / CA / UK / AU, 300 to 500 levels)"]
        M2 --> MG2{"D1 >= 38% to 42% & D7 >= 12% to 16%?"}
        MG2 -->|"Fail"| MK2["Fix FTUE, Difficulty Curve & First-5-Min Pacing"]
        MG2 -->|"Pass"| M3["Phase 3: Monetization & LiveOps Soft Launch (CA / UK / Nordics, 60 to 120d)"]
        M3 --> MG3{"D30 >= 5%+ & Projected D90 to D365 ROAS >= 100%?"}
        MG3 -->|"Fail"| MK3["Tune Economy / Win-Streak Buffs or KILL (Supercell Rule)"]
        MG3 -->|"Pass"| SCALE["Phase 4: Global Launch + Paid UA Scale + Webshop"]
    end
```

---

## 13.2 Profile A Playbook: Falling-Block / Physics-Merge Score-Chaser (1–3 Devs, \$50K–\$150K)

### Team Roster & Allocation
- **1× Gameplay Programmer / Technical Designer** (physics determinism, fixed timestep, juice/tweening, platform exports — 100%).
- **1× 2D Artist / UI & Sound Designer** (or contractor splitting vector mascot art, colorblind-safe silhouettes, and escalating marimba/pop SFX — 50%–100%).
- **Optional 1× Growth / UA Generalist** (exclusively if choosing the Hybrid-Casual mobile track; handles AppLovin MAX mediation, Tenjin/Adjust MMP, and weekly video creatives).

### 90-Day Vertical-Slice Schedule
| Window | Deliverable | Exit Criterion / Kill Signal |
| :--- | :--- | :--- |
| **Days 1–30** | Single-scene greybox board with tuned drop gravity, friction/restitution, input buffer, and **one-line fail condition**. Integrate pitch-escalating merge audio by Day 20. | 10 blind testers play ≥3 runs voluntarily inside 15 minutes. If they stop after 1 run, the core physical satisfaction is broken—pivot immediately. |
| **Days 31–60** | Final tactile art style (high figure-ground contrast, distinct silhouettes/faces per tier), daily/monthly/all-time leaderboards, and **3 muted 8-second TikTok/Shorts clips** capturing "disaster overflow" and "chain merge" moments. Launch Steam / pre-reg page. | Clips spark organic "wait, how did that bounce?" comments; zero confusion over next-piece preview or overflow timer. |
| **Days 61–90** | *Premium track:* Switch/Steam controller polish, local 2P split-screen prototype (or DLC hook), demo build. *Hybrid track:* Tier-1 Meta/TikTok **\$2,000–\$5,000 CPI test** (using 5–8 video hooks) + Android soft-launch telemetry (GameAnalytics / Firebase). | *Hybrid kill-gate:* Kill or pivot theme if Tier-1 Android CPI exceeds **\$0.80–\$1.00** or D1 falls below **35%** (`Illustrative Target`). |

### Scope Cuts That Save Micro Studios
1. **Cut Real-Time Online Multiplayer for v1.0:** Ship **asynchronous leaderboards + daily seeded boards** first; follow *Suika Game*'s disciplined playbook, which only added paid local-MP DLC in February 2024 and online multiplayer in May 2024—*after* confirming millions of buyers ([Wikipedia — Suika Game](https://en.wikipedia.org/wiki/Suika_Game_Planet)).
2. **Cut Story Mode & Progression Currencies:** No cutscenes, no star shop, no energy hearts. Spend 100% of polish on **drop responsiveness and merge celebration**.

---

## 13.3 Profile B Playbook: Physics / Pachinko "Juice" Arcade-Roguelite (2–5 Devs, \$200K–\$450K)

### Team Roster
- **1× Lead Engineer / Physics & Systems Architect** (deterministic 2D bounce solver, headless run-balance simulator, Steam/Deck/Switch prep).
- **1× Systems / Content Designer** (orbs/balls, relics, synergy tagging, boss math, Cruciball-style ascensions).
- **1× Artist / Animator** (distinct silhouettes for pegs/relics, readable board vs. UI framing, particle VFX).
- **0.5× Composer / Sound Designer** (contract: reactive combo audio, win fanfares, boss stings) + **0.5× Producer / Community** (Discord playtests, streamer outreach).

### 90-Day Vertical-Slice Schedule
| Window | Deliverable | Exit Criterion |
| :--- | :--- | :--- |
| **Days 1–30** | **1 playable board biome, 12 orbs/triggers, 15 relics, 3 enemies + 1 boss**, aim-arc trajectory preview, and core "hitstop + pitch-climb + screen shake" feedback stack. Build **debug synergy spawner** on Day 15 so designers can test extreme combinations in seconds. | Internal team spontaneously breaks run scoring (≥10× intended baseline) and laughs—proving *Peglin*/*Ballionaire* synergy fantasy works! |
| **Days 31–60** | Complete **Act 1 vertical slice (15–25 min run)** with branching map, shop/upgrade node, and readable hover tooltips. Record clean GIFs of cascading "multiball/crit" combos; open Steam Coming Soon page + closed **Steam Playtest** (`50–150` roguelite fans via Discord/Reddit). | **≥70% of playtesters finish Act 1** and report wanting to immediately start Run #2 to try another orb synergy. Watch closely for **"stuck ball" soft-locks** (physics bug #1 killer!). |
| **Days 61–90** | Ship **public Steam Demo** with deterministic daily seed + end-of-demo wishlist card; send early keys to 25–40 *Slay the Spire*/*Peglin* mid-tier YouTubers & Twitch streamers. Build **automated physics edge-case fuzzer** (10,000 simulated shots testing corner traps). | **Median demo playtime ≥35–45 minutes** (matching top-quartile roguelite retention vs. GameAnalytics' PC median of ~18 min/session, [GameAnalytics, 2026](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks)) and **>5% demo-to-wishlist conversion**. |

### Scope Cuts That Save Lean Roguelites
1. **Cut Cutscenes & Voice Acting:** Express character charm through bouncy idle sprites and punchy 5-word relic flavor text.
2. **Reuse 6–8 Well-Tested Board Geometries Per Act** rather than 60 bespoke hand-painted maps—remember *Peglin*'s early four-person team relied on systemic relic/orb multiplication to hit **400,000 Year-1 EA copies** ([Wikipedia — Peglin](https://en.wikipedia.org/wiki/Peglin)).
3. **Cut Simultaneous Mobile Launch** (unless a clone threat emerges): follow *Peglin*'s sequence—validate PC EA/1.0 first, port to mobile/Switch second using proven balance and funded runway. *(Exception: monitor app stores monthly for unauthorized clones!)*

---

## 13.4 Profile C Playbook: Cozy Tactile Placement / Flow Relaxer (2–5 Devs, \$150K–\$450K)

### Team Roster
- **1× Programmer / Shader & Procedural Tooling Dev** (tile-snapping splines, camera pan/zoom ergonomics, Steam Deck/Switch controller cursor, procedural ambient audio triggers).
- **1× Art Director / Technical Artist** (painterly/low-poly diorama aesthetic, lighting harmony, postcard-ready photo mode).
- **1× Game Designer / Audio-Narrative Lead** (placement adjacency rules, gentle quest pacing, tactile foley—wood clicks, brush sweeps, paper rustles).
- **0.5× QA / Localization Manager** (crucial: cozy Switch audiences skew heavily non-English across DE, JP, FR, ZH-Hans).

### 90-Day Vertical-Slice Schedule
| Window | Deliverable | Exit Criterion |
| :--- | :--- | :--- |
| **Days 1–30** | Tactile placement sandbox with **1 core adjacency rule** + **instant undo/rotate feel** + foley audio wired to mouse/touch velocity. Zero menus, zero scores yet—pure toy satisfaction test. | Testers spend **10+ minutes arranging tiles "just to make it look nice"** even without an objective prompt. |
| **Days 31–60** | Add **scoring/quest tension** (*Dorfromantik*'s edge-matching quests or *A Little to the Left*'s multiple valid solutions) + **Camera Pullback / Postcard Reveal**. Capture vertical 9:16 TikTok clips (*"Wait—how would you sort this drawer?"*) + apply to **Wholesome Direct & Cerebral Puzzle Showcase** ([GameDiscoverCo, Feb 2023](https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying)). | TikTok/Shorts hook triggers comment-section debate (*"That pencil isn't aligned!"*)—exact emotional trigger behind Jacob Forster's **65M+ views** for *A Little to the Left*! |
| **Days 61–90** | Lock full **1.0 content scope (e.g., 5–7 biomes or 75–100 tight micro-puzzles)**, build **colorblind/contrast & motion-sickness toggles**, and verify **Steam Deck + Switch touch/controller parity** early (avoiding *Dorfromantik*'s initial Switch control criticism on [Metacritic](https://www.metacritic.com/game/dorfromantik/)). | Playtesters comfortably pass **2+ hours** across 2–3 sessions with low frustration—critical to protect against Steam's 2-hour refund window! |

### Scope Cuts That Save Cozy Teams
1. **Cut Open-World Exploration & Free-Roam Avatars:** Stay anchored on the diorama/desk board—every extra camera angle multiplies art production 3×.
2. **Cut Complex Tech Trees / Economy Resources:** Cozy players want gentle mastery, *not* Factorio spreadsheets. Put optional depth in **daily/creative modes** and **post-launch biome DLC**.

---

## 13.5 Profile D Playbook: Tactical / RPG Match-Grid Hybrid (4–8 Devs, \$350K–\$750K)

### Team Roster
- **2× Engineers** (1× Core board state-machine + AI opponent/bot solver; 1× Meta/RPG UI, save system, porting abstraction).
- **1× Lead Systems / Economy Designer** (enemy intent tables, mana/gear curve, blueprint drops, spreadsheet simulation of TTK & progression).
- **2× Artists + 1× Animator/VFX** (board iconography with shape-color redundancy, expressive enemy/hero sprites, compact hub screen).
- **1× Composer/SFX (contract) + 1× Producer/QA Lead** (critical past 5 headcount to prevent RPG scope sprawl).

### 90-Day Vertical-Slice Schedule
| Window | Deliverable | Exit Criterion |
| :--- | :--- | :--- |
| **Days 1–30** | Headless **board combat prototype** pitting 1 hero archetype vs. 3 distinct enemy behaviors (aggro, shield, board-corruptor). Validate **"one-turn tactical dilemma"** (attack now vs. bank mana vs. break blocker). | Testers verbalize strategic choices aloud (*"I'm saving the red match to starve the boss"*), not random swiping. |
| **Days 31–60** | Wire **persistent hub loop** (single-screen ship/camp/inn à la *Grindstone* or *You Must Build A Boat*—*not* a sprawling 40-node world map yet!), 3 upgradeable gear items, 10 handcrafted/curated encounters, and **combat fast-forward/animation skip**. | **Zero deadlocks/soft-locks**; players complete a 3-encounter mini-arc and immediately click into the hub to craft/equip upgrades. |
| **Days 61–90** | Build **heuristic bot solver** verifying encounter win-rate bands across beginner vs. optimal play; finalize **vertical-slice pitch package** targeting **Apple Arcade, Netflix Games, or boutique indie publishers** (Dotemu / The Arcade Crew / Secret Mode tier) if external co-funding is desired. | Clear 3-act scope sheet locked at **≤40% art reuse / modular enemy affixes**, verifying total production stays ≤\$750K! |

### Scope Cuts That Save Tactical RPG-Hybrids
1. **Cut Branching Dialogue Trees & Animated Overworld Walking:** Replace *Puzzle Quest*'s large kingdom map with a crisp **hub menu + biome icon scroll** (*Grindstone*, Figure 10.2).
2. **Cut F2P-Style Energy / Inn-Heal Friction in Paid Builds:** As noted in Ch. 10, Apple Arcade and Steam players resent artificial refill waits ([Apple App Store — Grindstone Reviews](https://apps.apple.com/us/app/grindstone/id1357426636)). Reset hearts/HP freely between retries!
3. **Cut Real-Time PvP Duel Mode** (historically an expensive balance sink that starves solo campaign polish).

---

## 13.6 Profile E Playbook: Mobile Blast / Saga Live-Ops Contender (\$1.5M–\$5.0M+ Dev + Matching UA)

Profile E operates on **industrial software and data-science rules**, not auteur indie intuition. For teams entering via **Profile E-Lite (Novel Hybrid-Casual Puzzle)**, compress team size to 6–10 and target D60–D120 payback—*but keep the exact KPI kill-gate discipline below.*

### Full-Scale Team Roster (15–30+ Staff at Soft Launch)
- **Engineering (5–8):** Client engine team (Unity/custom C++ 60fps tactile board), live-ops backend (cloud saves, AB testing, remote config, anti-cheat), tooling/level-editor dev, automated solver/ML engineer.
- **Level Design & Content Factory (4–6):** Dedicated level designers operating inside an in-house editor, shipping **25–50 new levels every two weeks** (*Royal Match* biweekly cadence; *Candy Crush* 45–60/wk at mature scale! [Naavik, 2021](https://naavik.co/deep-dives/royal-match/); [Candy Crush Wiki](https://candycrush.fandom.com/wiki/Level)).
- **Art, Animation & VFX (4–8):** Character rigger, 2D/3D room/meta illustrators, juice/VFX specialist, UI/UX designer optimizing thumb reach and `+5 Moves` popup clarity.
- **Product, BI, Live-Ops & UA (3–8+):** Senior PM (economy/event calendar), Data Scientist (cohort LTV/pROAS modeling), **Performance Creative Producer + Motion Artists** (15–50+ ad variants/week!), ASO specialist.

### The Industrial Level Factory & Automated Solver Pipeline

As puzzle-design practitioners emphasize, **"a puzzle game is a level factory, and the editor is the factory floor"**—so build the level editor *before* Level 10, featuring instant play, difficulty/mechanic tagging, and **automated bot solvers** ([Innovecs Games, Oct 2026](https://www.innovecsgames.com/blog/how-to-make-a-puzzle-game/)). At mature match-3 scale:
1. **Constraint Authoring:** Designers tag each level (`Easy` / `Normal` / `Hard` / `Super Hard`) inside a **sawtooth pacing rhythm** (e.g., 3–4 breezy dopamine wins → 1 tight blocker spike → 1 coin-pinch Hard boss level → relief breathers).
2. **Automated Heuristic Bot Runs (10,000+ Simulations/Level):** Rather than slow, superhuman MCTS lookaheads (which overestimate player skill!), production studios deploy **calibrated heuristic/probabilistic bots** mimicking average human move selection—measuring **Pass Rate @ Attempt #1 (`PR1`), Pass Rate w/ Super Light Ball, Average Moves Left on Loss (`Near-Miss %`)**, and **Deadlock / Reshuffle Frequency**.
3. **Target Calibration Bands (`Illustrative Model`):** `Normal` levels target **45%–70% PR1**; `Hard` pinch points target **12%–25% PR1** with **≥40% of losses landing ≤2 objectives short** (maximizing fair-feeling `+5 Moves` conversions without feeling mathematically rigged!).
4. **Live A/B Telemetry & Dynamic Tuning:** Post-launch, remote config patches move counts **±1 to ±2 moves** within 24 hours whenever cohort drop-off spikes (`churn cliff`) or coin-spend dips below forecast—replacing months of manual patching. *(Keep transparent guardrails: player forums aggressively accuse games of "rigged unpassable paywalls" whenever PR1 drops too low, e.g., [King Community Feedback, Jan 2024](https://community.king.com/en/candy-crush-saga/discussion/comment/2932501).)*

### Explicit Mobile Soft-Launch KPI Kill-Gates

| Soft-Launch Phase | Budget & Test Geo | Duration / Sample | **Hybrid-Casual Pass Gate** | **Zero-Ad IAP Match-3 Pass Gate** | **Action if Missed** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. CPI / Hook Test** | \$2K–\$10K (US Meta/TikTok/AppLovin) | 5–7 days; ≥500 imps/creative | **CPI ≤ \$0.80–\$1.40** (iOS/Android blended); **CTR ≥1.5%** | **CPI ≤ \$2.50–\$4.00** (pre-scale hook) | Pivot art/theme/mechanic hook ×2; if still red → **KILL** |
| **2. Retention Gate** | \$15K–\$40K (PH / BR / CA / UK / AU) | 3–6 weeks; ≥2,000–5,000 installs | **D1 ≥ 38%**, **D7 ≥ 10%–14%**, **Playtime ≥ 20 min/day** | **D1 ≥ 42%–48%**, **D7 ≥ 16%–20%**, **Playtime ≥ 30 min/day** | Rebuild FTUE (Levels 1–20), board juice & sawtooth pacing |
| **3. Monetization Gate** | \$50K–\$250K (CA / UK / Nordics / AU) | 60–120 days; D30/D60 cohorts | **D30 ≥ 3.5%–5%**, **ARPDAU ≥ \$0.15–\$0.35**, **D30 ROAS ≥ 45%–70%** | **D30 ≥ 6%–9%**, **ARPDAU ≥ \$0.40–\$0.90+**, **D30 ROAS ≥ 18%–25%** | Add win-streak buff (`Super Ball`), Battle Pass, events; if flat → **KILL** |
| **4. Scale / Payback** | \$500K–\$5M+ (Global Tier-1 West + JP/KR) | 6–12 months continuous | **D90–D120 ROAS ≥ 100%–115%** | **D180–D365 pROAS ≥ 100%–130%** + Webshop D2C | Freeze spend immediately if paid cohorts slip >15% below organic D30 |

*Sources: Synthesized `Illustrative Targets` grounded in [GameAnalytics 2026](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks), [Game Growth Advisor 2026](https://gamegrowthadvisor.com/blog/2026-03-17-mobile-game-kpis-benchmarks-2026/), [AppAgent 2026](https://appagent.com/blog/mobile-game-retention-benchmarks/), and [GameTactics Soft-Launch Guide, Oct 2026](https://www.gametactics.io/blog/how-to-soft-launch-a-mobile-game).*

---

## 13.7 Cautionary Failure-Mode Postmortems: Why Smart Teams Still Die

| Failure Case | Ecosystem | What Went Wrong | Senior PM Lesson |
| :--- | :--- | :--- | :--- |
| ***Hay Day Pop* (Supercell, killed Nov 2020) & *Everdale* (killed Oct 2022 + Sep 2024 by Metacore)** | Mobile F2P / Soft Launch | Even elite IP + world-class Finland polish + **two separate studio attempts** on *Everdale* couldn't clear long-term sustainable retention/monetization hurdles (`Disclosed Actual`, [Esports Insider, June 2025](https://esportsinsider.com/every-game-supercell-killed); [Game World Observer, Mar 2024](https://gameworldobserver.com/2024/03/14/all-games-killed-by-supercell-everdale-hay-day-pop-clash-mini)). | **Soft-launch killing is a competitive moat, not shame.** Sunk-cost attachment to "good enough" Match-3s bankrupts studios trying to force negative ROAS to scale. |
| ***Roomscapes* & 55/60 "Complex Meta Match-3" Launches (2024)** | Mobile F2P AA | AppMagic tracked **60 Match-3 + Meta launches in 2024**; **only 5 (8.3%) topped \$50K/month**—and Playrix itself appeared to suspend *Roomscapes* (`Third-Party Estimate`, [devtodev, Feb 2025](https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025)). | **"Almost *Royal Match*" without \$50M+ UA dies.** Entering an entrenched winner-take-most subgenre demands either a *radical* mechanic shift (*Color Block Jam*) or asymmetric distribution. |
| ***Peggle Blast* (EA/PopCap, Dec 2014)** | Beloved IP → Aggressive F2P | Slapped Candy Crush-style energy hearts, move pinches, and RNG difficulty spikes onto *Peggle*'s joyful arcade heritage → crashed to **52 Metacritic** (lowest in franchise, vs. 85–91 for *Peggle* 1!) (`Disclosed Actual` aggregate, [Metacritic — Peggle Blast](https://www.metacritic.com/game/peggle-blast/); [Wikipedia](https://en.wikipedia.org/wiki/Peggle_(series))). | **Never inject F2P pinch friction into a beloved pure-joy physics loop.** Critics famously called out: *"EA has us pegged for suckers."* |
| ***Islands of Insight* (Lunarch / Behaviour, Feb 2024)** | Steam Premium Puzzle | Built an always-online shared-world puzzle game despite core puzzle players preferring solo offline thinking. Removed the `"Online Co-op"` tag **3 days post-launch** and shipped a requested **offline mode 5 months later** (July 2024) ([Trapster, Nov 2026](https://www.trapster.gg/blog/how-to-market-a-puzzle-game)). | **Don't bolt mandatory online architecture onto a solitary genre.** Validate early whether social tags attract buyers or *scare off* your core puzzle cohort! |

---

## 13.8 Profile E Weekly Live-Ops Calendar & Level-Factory Sprint Workflow

GameAnalytics' 2026 calendar-year dataset revealed a critical scheduling insight: **mobile playtime is remarkably flat across the entire week—13%–14% per weekday and ~15.9% on Saturday and Sunday** ([GameAnalytics, Aug 2026](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks)). Therefore, Profile E live-ops calendars should *never* dump all rewards into weekends alone; they interlock **short weekday micro-events** with **weekend team climaxes** so daily habit loops fire seven days a week (`Illustrative Blueprint` modeled on *Royal Match* / *Candy Crush* cadences):

| Day(s) | Active Live-Ops Slot | Design Purpose | Monetization Touchpoint |
| :--- | :--- | :--- | :--- |
| **Mon – Wed** | **Solo Sprint (`Sky Race` / 5-player dash)** + **New Level Pack Drop** (biweekly Wed!) | Re-activate elder cohorts & burn accumulated coins; launch fresh mechanics mid-week. | Booster starter bundle + `+5 Moves` near-miss pinches during race finish. |
| **Tue – Thu** | **Collection Milestone (`Book of Treasure` / `Propeller Madness`)** | Deterministic low-stress progress track offsetting win-streak anxiety. | Mid-tier dolphin conversion (energy/bundle refresh to finish final step). |
| **Thu – Fri** | **Co-op / Guild Push (`Team Treasure` / `Team Chest`)** | Drive guild check-ins, heart-gifting reciprocity, and social accountability. | Peer pressure reduces churn before weekend peak. |
| **Fri – Sun** | **Flagship Leaderboard (`King's Cup` 50-player shard)** + **Team Battle** | Peak-weekend competitive showcase awarding prestige badges & coin pools. | High-stakes sprint spend on Sunday night final 2 hours. |
| **Rolling 24h / 30m** | **High-Loss-Aversion Pot (`Lava Quest`: 7 wins / 10K coins)** | Captures spike sessions whenever `Super Light Ball` is active! | Acute loss-aversion conversion to protect both streak buff *and* coin share. |
| **Monthly (30d)** | **Season / Battle Pass (\$4.99–\$9.99)** + **Seasonal Theme Album** | Smooths dolphin LTV predictably outside volatile pinch spikes. | Highest-satisfaction IAP SKU (zero negative-review penalty). |

### Biweekly Level-Factory Sprint Cadence (Profile E)
1. **Monday (Spec & Mechanic Tag):** Assign 50 levels across a sawtooth curve (35 `Normal`, 10 `Hard`, 5 `Super Hard`); enforce **zero new blocker introductions on `Hard` nodes**.
2. **Tuesday–Thursday (Authoring & Heuristic Bot Pass):** Designers author boards in the custom editor; CI nightly runs **10,000 simulated heuristic plays per level**, outputting `PR1`, `Near-Miss %`, `Deadlock Count`, and average turns remaining.
3. **Friday (Human Playtest Sanity + Visual QA):** Human QA checks *fun feel, visual readability, and combo chains*—bots catch probability bugs, *never* boredom!
4. **Week 2 (Canary Cohort Rollout → Remote Config Tune):** Release to 5% canary cohort; monitor D0–D3 drop-off cliffs per node. Patch `±1–2` moves server-side within 24 hours before full 100% rollout—preventing accidental level-wall churn spikes.

---

## 13.9 Dual-Track Telemetry Instrumentation Checklist (Day-1 Minimum)

| Track | Required Event Schema / Metrics | Primary Diagnostic Question Answered |
| :--- | :--- | :--- |
| **Track 1: Steam / Switch Demo & Playtest** *(Profiles A–D)* | `session_start`, `run_start` (seed/class), `tutorial_step_complete`, `first_aha_trigger`, `run_end` (cause, score, duration), `demo_end_reached`, `wishlist_cta_click`, `undo_count`, `physics_stuck_timeout` | *Where inside the first 10 minutes do testers drop? Which relic/tile dominates win rate? Does the demo naturally funnel to wishlist clicks?* |
| **Track 2: Mobile F2P / Hybrid-Casual** *(Profiles A-Hybrid & E)* | `ftue_step_01..20`, `level_start` / `level_complete` / `level_fail` (moves_left, objectives_left, streak_active), `out_of_moves_popup` (`bought` / `declined` / `rv_watched`), `ad_impression` (format, network, eCPM, placement), `iap_purchase` (SKU, store vs. webshop), `cohort_source` (MMP / SKAN postback) | *Which exact level creates a churn cliff? What share of `+5 Moves` buys protect `Super Light Ball`? Does paid cohort D30 stay within 15% of organic baseline?* |

*(Privacy & Compliance Note: Collect only anonymized product events under GDPR/CCPA/ATT consent gates; on iOS, never attempt device fingerprinting to bypass Apple's ATT opt-out decision.)*

---

## References

1. Wikipedia (2026). *Suika Game* (DLC & online update timeline). https://en.wikipedia.org/wiki/Suika_Game_Planet
2. GameAnalytics (August 24, 2026). *2026 Mobile & PC Gaming Benchmarks*. https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks
3. Wikipedia (2026). *Peglin* (EA/1.0/mobile clone sequence). https://en.wikipedia.org/wiki/Peglin
4. GameDiscoverCo (February 15, 2023). *A Little To The Left: how tidying (and TikTok!) made a hit*. https://newsletter.gamediscover.co/p/a-little-to-the-left-how-tidying
5. Metacritic (2022–2026). *Dorfromantik Reviews* (Switch control notes). https://www.metacritic.com/game/dorfromantik/
6. Apple App Store (2019–2024). *Grindstone User Reviews*. https://apps.apple.com/us/app/grindstone/id1357426636
7. Naavik (2021). *Royal Match: Dream Games' Regal Performance*. https://naavik.co/deep-dives/royal-match/
8. Candy Crush Saga Wiki (2026). *Level* (weekly cadence & 24,000+ levels). https://candycrush.fandom.com/wiki/Level
9. Innovecs Games (October 26, 2026). *How to Make a Puzzle Game: Mechanics, Levels & Difficulty* (level editors & solvers). https://www.innovecsgames.com/blog/how-to-make-a-puzzle-game/
10. King Community (January 2024). *Level Feedback — "pay-walled" difficulty perception*. https://community.king.com/en/candy-crush-saga/discussion/comment/2932501
11. Game Growth Advisor (March 17, 2026). *Mobile Game KPIs 2026*. https://gamegrowthadvisor.com/blog/2026-03-17-mobile-game-kpis-benchmarks-2026/
12. AppAgent (2026). *Mobile Game Retention Benchmarks: Know Your Numbers*. https://appagent.com/blog/mobile-game-retention-benchmarks/
13. GameTactics (October 18, 2026). *How to Soft Launch a Mobile Game (2026 Guide)*. https://www.gametactics.io/blog/how-to-soft-launch-a-mobile-game
14. Esports Insider (June 24, 2025). *Every game Supercell has killed and why*. https://esportsinsider.com/every-game-supercell-killed
15. Game World Observer (March 14, 2024). *All games killed by Supercell*. https://gameworldobserver.com/2024/03/14/all-games-killed-by-supercell-everdale-hay-day-pop-clash-mini
16. devtodev (February 2025). *Game Market Overview — Match-3 with Complex Meta (8.3% success rate)*. https://www.devtodev.com/resources/articles/game-market-overview-the-most-important-reports-published-in-february-2025
17. Metacritic (2014). *Peggle Blast Reviews (52 Metascore)*. https://www.metacritic.com/game/peggle-blast/
18. Wikipedia (2026). *Peggle (series)*. https://en.wikipedia.org/wiki/Peggle_(series)
19. Trapster (November 18, 2026). *How to Market a Puzzle Game on Steam (Islands of Insight postmortem)*. https://www.trapster.gg/blog/how-to-market-a-puzzle-game

[← Topic Index](../README.md) | [← Previous](./28_contrasting_candidate_product_profiles.md) | [Next →](./30_gtm_discovery_streamers_and_ua_strategy.md)
