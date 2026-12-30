[← Topic Index](../README.md) | [← Previous](./19_super_woden_gp_2.md) | [Next →](./21_new_star_gp.md)

# Case Study 17: Make Way (2023)

## 1. Metadata & Critical Dossier

*Make Way* is the canonical modern blueprint for **Lane B (Couch-Party & Streamer-Social)** top-down racing: a deliberately compact, modular party racer built in Unity by Dundee solo developer **Tom Goodchild** (**Ice BEAM**) with cross-platform networking co-development support from **Gentlemen of Science** ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); [Gentlemen of Science, n.d.](https://gentsci.com/app/dev-assistance/)). Published by UK indie label **Secret Mode**—winner of the Ukie Best UK Publisher 2024, MCV/Develop Indie Publisher of the Year 2025, and Debug Indie Game Best Influencer Marketing 2025 awards ([Games Press, 2026](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D))—the game synthesizes *Micro Machines* and *Mashed* screen-edge elimination with *Ultimate Chicken Horse*'s live, competitive course construction ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/)).

Crucially, Goodchild's lineage directly bridges Era 2/Era 3 top-down racers and 2020s indie engineering: prior to founding Ice BEAM and shipping *Socketeer* (2018), Goodchild served as **lead designer on Codemasters' *Toybox Turbos*** and contributed to both the ***Micro Machines*** franchise and ***GRID Legends*** ([Nintendo Life, 2023](https://www.nintendolife.com/news/2023/06/make-way-is-a-micro-machines-inspired-racer-where-you-build-your-own-tracks); [GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); [Shacknews, 2024](https://www.shacknews.com/article/138571/make-way-secret-mode-video-interview)). Rather than building a sprawling career simulator like *Super Woden GP 2*, he scoped *Make Way* explicitly around what one lead developer could ship reliably on time in Unity with a tiny partner footprint ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)).

| Attribute | Verified Value & Provenance | Evidence Class |
| :--- | :--- | :--- |
| **Title** | *Make Way* | Disclosed Actual |
| **Developer** | Ice BEAM (Dundee, Scotland; founder & solo lead Tom Goodchild) | Disclosed Actual |
| **Co-Dev (Crossplay)** | Gentlemen of Science (Unity cross-platform networking & code support) | Disclosed Actual |
| **Publisher** | Secret Mode (UK; Emona Capital / management buyout in March 2025) | Disclosed Actual |
| **Initial Launch** | December 4, 2023 (PC Steam, Nintendo Switch, Xbox One, Xbox Series X\|S) | Disclosed Actual |
| **PlayStation Launch** | June 26, 2024 (PS4 & PS5, alongside Patch 1.2 crossplay update) | Disclosed Actual |
| **Physical Editions** | Retail boxed editions on Switch, PS4, and PS5 | Disclosed Actual |
| **Engine & Tech** | Unity; DirectX 11 minimum (2 GB storage; 1.504 GB Switch download) | Disclosed Actual |
| **Target Perf / Lock** | 60 Hz across all platforms (PS5/XSX 4K, XSS 1440p, PS4/XB1 1080p, Switch 1080p/720p dynamic) | Disclosed Actual |
| **Handheld / Console Verification** | Steam Deck Verified (tested Dec 20, 2023); Steam Machine Verified (Oct 8, 2026) | Disclosed Actual |
| **ESRB / Modes** | Everyone 10+; 1–6 players offline/online crossplay (6-player local on PC/Switch/Xbox; 4 local on PS4/PS5) | Disclosed Actual |
| **List Price (MSRP)** | \$14.99 base game (regularly discounted; \$3.74 at −75% Winter Sale 2026) | Disclosed Actual |
| **Paid DLC** | *Make Way: Legends Pack* (\$4.99 / £3.99 / €4.99; released May 14, 2026; 10 vehicles; no paid track packs) | Disclosed Actual |
| **Giveaways / Free Trials** | Epic Games Store Free Giveaway (Aug 28–Sep 4, 2025); Steam Free Weekend (May 14–18, 2026) | Disclosed Actual |
| **Metacritic (PC)** | **83 / 100** ("Generally Favorable", 6 critic reviews: 5 positive, 1 mixed); **6.9 / 10** user score (13 ratings) | Disclosed Actual |
| **OpenCritic** | **78** Top Critic Average; **57%** Critics Recommend (7 reviews) | Disclosed Actual |
| **Steam Reviews (Dec 2026)** | **91% Very Positive** (1,709 Steam purchasers); **90% Very Positive** recent (40); 2,163/2,395 (90.3%) all purchase types | Disclosed Actual |
| **Steam Sales — VGI** | ~71,310 paid units; ~\$621k gross premium revenue; 5.1 h avg / 2.6 h median playtime; 148 24h peak CCU | Third-Party Estimate |
| **Steam Sales — Gamalytic** | ~233.3K–234.2K copies sold; ~\$1.7M base gross revenue (peer-table snapshot; likely reflects deep-discount/key/bundle mix) | Third-Party Estimate |

*Table 1: Comprehensive metadata, technical footprint, critical scores, and commercial telemetry for Make Way (2023–2026). Sources: [Steam Store, 2026](https://store.steampowered.com/app/1445790/Make_Way/), [SteamDB, 2026](https://steamdb.info/app/1445790/), [Deku Deals, 2026](https://www.dekudeals.com/items/make-way), [Metacritic, 2026](https://www.metacritic.com/game/make-way/), [OpenCritic, 2026](https://opencritic.com/game/15926/make-way), [Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update), [Games Press, 2026](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D), [GameSpot, 2026](https://www.gamespot.com/articles/free-games-epic-games-store/1100-6476419/), [VGI/Sensor Tower, 2026](https://app.sensortower.com/vgi/game/make-way), [Gamalytic peer table, 2026](https://gamalytic.com/game/1329500).*

### Post-Launch Live-Ops & Patch Chronology (2023–2026)

Unlike one-and-done indie party racers, *Make Way* sustained a **three-year free-update cadence** designed to remove lobby friction, amplify streamer virality, and defer monetization purely to non-fragmenting cosmetic vehicle DLC:

| Date | Milestone / Patch | Key Content & Systemic Impact |
| :--- | :--- | :--- |
| **Dec 4, 2023** | **v1.0 Launch** | Shipped on Steam, Switch, Xbox One, Xbox Series X\|S (4 players max; 5 biomes; 25 counted vehicles; crossplay). |
| **Mar–Apr 2024** | **Patches 1.1 & 1.2 Beta** | Opt-in beta branches tackling duplicate-player lobby bugs and cross-platform stability ([Steam News, 2024](https://store.steampowered.com/news/app/1445790/view/4240783699881063966)). |
| **Jun 26, 2024** | **Patch 1.2 + PS4/PS5 Launch** | Simultaneous PlayStation launch with full 6-platform crossplay; fixed *Devious* trap-tracking achievement ([TrueAchievements, 2024](https://www.trueachievements.com/a418859/devious-achievement)). |
| **Mar 13, 2025** | **v1.3 Free Six-Player Update** | Max players raised **4 → 6** (online everywhere; local on PC/Switch/Xbox); added **Bulldozer** piece, **weapon/hazard toggle menu**, **Battle Mode** preset, **3 free cars** (*Crumple Zone*, *Thunder*, streamer-inspired ***Milk Truck*** for SMii7Y), Steam trading cards ([Steam News, 2025](https://store.steampowered.com/news/app/1445790/view/517455541724776024)). |
| **Apr 9, 2025** | **v1.3 Hotfix** | Addressed post-1.3 regressions: *Ice Drop* physics, keyboard steering vector, track-selection null-ref desync check, monitor refresh-rate detection, and ghosted-car speed parity ([Steam News Hub, 2025](https://steamcommunity.com/app/1445790/allnews/)). |
| **Aug 28–Sep 4, 2025** | **Epic Games Store Giveaway** | Free-to-keep week alongside *Machinarium*, massively expanding PC/crossplay install base ([GameSpot, 2026](https://www.gamespot.com/articles/free-games-epic-games-store/1100-6476419/); [Notebookcheck, 2025](https://www.notebookcheck.net/Epic-Games-Store-reveals-new-free-game-giveaway-plans-to-end-August-2025-with-time-to-spare.1093365.0.html)). |
| **Aug–Sep 2025** | **Community Design-a-Car Contest** | Discord contest (strictly banning generative AI) selecting four fan designs: *Doug*, *Disghost*, *Es-Car-Go*, *Fred* ([Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/510733750483551172)). |
| **May 14, 2026** | ***World Tour* Free Update + *Legends Pack* Paid DLC** | Free update: **Team Mode**, **3 new biomes** (Tropical Island, Lunar Surface, Toy Room), **8 free vehicles** (4 community winners + *Randy* from *Wobbledogs* + creator cars for PietSmiet, Nogla, Party Crashers), **EOS matchmaking/P2P overhaul**, **server list**, **track-piece odds**. Paid DLC (*Legends Pack*, \$4.99): 10 nostalgic homage vehicles (bringing total fleet to **52**). Paired with Steam Free Weekend (May 14–18) ([Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/697638207931549428); [Steam DLC, 2026](https://store.steampowered.com/app/4060690/Make_Way_Legends_Pack/)). |
| **Oct 8, 2026** | **Steam Machine Verified** | Verified controller layout, glyphs, and default performance alongside *Gang Beasts* and *Parcel Corps* co-op Steam bundles ([Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/716791824502489168?l=english&snr=1_5_9_)). |

*Table 2: Verified post-launch roadmap across 2023–2026. Notably, Ice BEAM never released a paid track-piece pack, preventing lobby fragmentation between DLC owners and non-owners.*

**Data Transparency Note on Sales Estimates:** Neither Ice BEAM nor Secret Mode has publicly disclosed unit sales or revenue figures (*Disclosed Actual* = unavailable). The gap between **VGI/Sensor Tower** (~71.3K paid Steam units, ~\$621K gross) and **Gamalytic's peer-table estimate** (~233.3K–234.2K copies, ~\$1.7M gross) illustrates standard third-party estimator divergence caused by deep promotional discounting (−75% to \$3.74), third-party key redemptions (note 686 non-Steam-purchaser reviews alongside 1,709 direct Steam purchaser reviews), Steam's May 2026 free-to-play weekend, and non-Steam console/Epic volumes excluded from both trackers. Treat both strictly as *Third-Party Estimates* for Steam only.

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This chapter is grounded in a fresh live re-read of primary developer interviews, publisher press releases, patch hubs, critical reviews across seven outlets, community weapon/trap documentation, achievement telemetry, and six oEmbed-verified YouTube videos spanning official trailers, publisher team playthroughs, and the exact creator communities whose enthusiasm fed back into *Make Way*'s post-launch vehicle roster.

### oEmbed-Verified Video Reference Corpus

| Video ID | Channel / Creator | Exact Title (Verified via YouTube oEmbed `200 OK`) | Analytical Role |
| :--- | :--- | :--- | :--- |
| [`FoHdXdMg9QI`](https://www.youtube.com/watch?v=FoHdXdMg9QI) | Secret Mode (Official) | *Make Way BIG Update! \| World Tour Update & Legends DLC* | Official May 2026 showcase of Lunar/Tropical/Toy Room biomes, Team Mode, server browser, and 18 new vehicles. |
| [`Mun0ypf8dTs`](https://www.youtube.com/watch?v=Mun0ypf8dTs) | Secret Mode (Official) | *The Secret Mode team play Make Way to celebrate the 1.3 Update* | Demonstrates six-player simultaneous track drafting, Bulldozer removal, and couch-banter cadence. |
| [`20KZPkLbXxE`](https://www.youtube.com/watch?v=20KZPkLbXxE) | SMii7Y | *This Racing Game Will Make You Hate Your Friends* | Viral 2024 session showing early-level weapon reactions (Tesla orb, self-elimination); directly led to SMii7Y's *Milk Truck* in v1.3. |
| [`5NiV9Q0_9gM`](https://www.youtube.com/watch?v=5NiV9Q0_9gM) | Party Crashers | *We made this game WAY too chaotic* | March 2025 six-player/post-launch chaos showcase by a creator group later commemorated in the *World Tour* update. |
| [`4sqb5o9C4U8`](https://www.youtube.com/watch?v=4sqb5o9C4U8) | Brogla | *Make Your Way brings back classic Nogla DNF moments!* | Sponsored Feb 2024 creator video illustrating Secret Mode's influencer GTM playbook and high-wipeout comedic retention. |
| [`TMP9zBg95Xo`](https://www.youtube.com/watch?v=TMP9zBg95Xo) | Secret Mode (Official) | *Make Way chaos with the Secret Mode team* | June 2026 *World Tour* Team Mode playthrough highlighting color-coded teammate confusion vs. cooperative scoring. |

*Table 3: Six YouTube gameplay, trailer, and creator videos verified live via YouTube oEmbed (`200 OK`, December 2026).*

### Core Written Source Corpus Highlights

- **Primary Developer & Publisher Statements:** Tom Goodchild's September 2023 [GamingBolt interview](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more) supplies exact engineering rationale (Unity scope, 60 Hz crossplay lock, *Fall Guys*-style cosmetic-only avatar parity, Friday playtesting cadence over >1 year, and no online bots at launch due to Switch overhead). Ric Cowley's February 2024 [Shacknews interview](https://www.shacknews.com/article/138571/make-way-secret-mode-video-interview) corroborates the *Toybox Turbos* / *Micro Machines* / *Ultimate Chicken Horse* lineage. Official [Steam News posts](https://store.steampowered.com/news/app/1445790/view/697638207931549428) and [Games Press releases](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D) establish every 2024–2026 feature update.
- **Critical Press & Player Consensus:** [Eurogamer's preview](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go), [TechRadar Gaming (4/5)](https://www.techradar.com/gaming/make-way-review), [GameSpew (8/10)](https://www.gamespew.com/2023/12/make-way-review/), [God is a Geek (8.5/10)](https://www.godisageek.com/reviews/make-way-review/), [GameGrin (10/10)](https://www.gamegrin.com/reviews/make-way-review/), [Xbox Tavern (7.9/10)](https://www.xboxtavern.com/make-way-review/), and [Pure Nintendo (6/10)](https://purenintendo.com/review-make-way-nintendo-switch/) triangulate both the game's comedic highs and its persistent camera, unlocking-grind, and handling disagreements.
- **Community & Achievement Ground Truth:** The [Steam weapon/hazard toggle thread](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/), [TrueAchievements guides](https://www.trueachievements.com/a418859/devious-achievement), [Epic Games Store achievement unlock rates](https://store.epicgames.com/achievements/make-way-bddf5f), and [Steam negative reviews](https://steamcommunity.com/app/1445790/negativereviews/?browsefilter=toprated) ground exact item names, charge counts, unlock milestones, and real-world post-patch failure modes.

---

## 3. Core Loop, Championship Progression & Mermaid System Diagram

*Make Way* solves the single greatest structural flaw of traditional *Micro Machines*–style racers: **track-memorization asymmetry** ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/); [Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/)). In *Mario Kart* or classic *Micro Machines*, one experienced friend who memorizes corner lines dominates every casual couch session. *Make Way* demolishes that moat by fusing two distinct genres into one zero-dead-time loop:

1. **Simultaneous Scramble Draft (First-Come, First-Served):** A match opens on a floating starting grid. The shared screen surfaces a randomized "pick-n-mix" tray of modular track tiles, stunt pieces, hazards, barriers, speed boosts, and weapon-crate pads ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review)). All 2–6 players snatch **one piece simultaneously** on a strict timer—no turn-based waiting, no paralyzed indecisiveness, and instant social shouting when two friends lunge for the same *Loop-de-Loop* or *Swinging Sack*.
2. **Real-Time Snap Placement:** Each player pilots a cursor/badge carrying a translucent cyan wireframe blueprint (*Figure 2*, Section 9). Track segments snap smoothly onto the open end of the existing circuit in real time (validated only for non-intersection), while placeable hazards, walls, boost pads, and power-up crates can be bolted onto *earlier* track sections too—preventing players from ever treating solved early corners as "safe" ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); [Steam Reviews, 2024](https://steamcommunity.com/app/1445790/reviews/?browsefilter=toprated)).
3. **Point-to-Point Elimination Race:** Every player spawns on the original starting line and races the **entire cumulative circuit** from Start to the newly attached Finish Gate. Checkpoints created from **every prior round's finish line** serve two simultaneous roles: awarding interim race points and acting as rolling respawn gates for anyone knocked off the edge or culled by the scrolling lead-car camera ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review); [GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/)). If *every* car wipes out before a checkpoint, the segment resets cleanly for another chaotic attempt rather than stalling the match ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/)).
4. **Expand & Escalate:** Upon crossing the finish gate, that gate converts into next round's checkpoint, points tally toward the target threshold (typically **3,000 points** in 4-player or **4,000 points** in 2-player matches, customizable in Custom Mode), and **the draft re-opens to bolt another batch of pieces onto the same ever-lengthening circuit** ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/); [Xbox Tavern, 2023](https://www.xboxtavern.com/make-way-review/)).
5. **Sudden Death Tie-Breaker:** Whenever multiple racers breach the winning point threshold within the same round—a frequent occurrence engineered by the checkpoint scoring cadence—all walls vanish across the entire track and tied contenders enter a **no-walls Sudden Death elimination run** where the last car surviving wins the trophy ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/)).

```mermaid
flowchart TD
    Lobby["Lobby Setup: 1-6 Players (Local / Crossplay / Bots Offline)"] --> Draft["Scramble Draft: Pick 1 Random Piece on Strict Timer"]
    Draft --> Snap["Real-Time Placement: Snap Track End or Bolt Hazards Anywhere"]
    Snap --> StartRace["Race Cumulative Course: Start Grid to New Finish Gate"]
    StartRace --> Check{"Any Car Reaches Checkpoint?"}
    Check -- "No (Total Wipeout)" --> Retry["Instant Reset to Last Cleared Checkpoint"]
    Retry --> StartRace
    Check -- "Yes (First Car Scores + Eliminated Respawn)" --> Fin{"Finish Gate Reached?"}
    Fin -- "No (Next Sector)" --> StartRace
    Fin -- "Yes (Convert Gate to Checkpoint + Tally Bonus Pts)" --> Score{"Any Racer >= Point Target? (3k-4k+)"}
    Score -- "No (Expand Course)" --> Draft
    Score -- "Yes (Single Leader)" --> Crown["Match Winner + Account XP Level-Up"]
    Score -- "Yes (Multi-Way Tie)" --> SD["Sudden Death: Strip All Barriers, Last Car Standing"]
    SD --> Crown
    Crown --> Reset["Award New Vehicles / Pieces / Modes → Reset Fresh Course"]
    Reset --> Draft
```

*Diagram 1: Hybrid Build-Race-Expand-Sudden-Death state machine derived from live primary walkthroughs, reviews, and developer descriptions. Note that every completed round lengthens the single continuous course rather than cycling isolated stages.*

### Game Modes & Championship Structure

*Make Way* omits a traditional narrative campaign, Grand Prix cup ladder, or time-trial leaderboard—a deliberate Lane B focus. Instead, progression gates **mode escalation and toy-box complexity** via account XP levels (up to Level 50+ for achievements like *Big Baby Bonuses*, with **Custom Mode** unlocking at **Level 10** and the final trap, *Moving Tesla Coil*, unlocking at **Level 37**) ([Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/); [TrueAchievements, 2026](https://www.trueachievements.com/a418859/devious-achievement); [Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)).

| Mode | Walls / Barriers | Hazards & Weapons | Added / Unlock Context | Design Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Race** | Full safety walls on sides (cars can still jump/flip over) | Disabled | Unlocked at Level 1 | Safe onboarding ramp; pure bumper-shunting and spatial control ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/); [GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/)). |
| **Classic** | Partial walls (corners only / limited) | Enabled (balanced defaults + speed boosts) | Unlocked via early XP | Signature balanced party mode ("the way the game is meant to be played") ([Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/)). |
| **Chaos** | **No walls anywhere** | Heavy hazard/weapon density | Unlocked via XP | Maximum clipability & wipeout comedy; extreme risk of multi-car resets ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/)). |
| **Battle Mode** | Preset high-combat ruleset | Weapon-forward carnage | Added v1.3 (Mar 2025) | Instant-jump combat preset without manual Custom setup ([Steam News, 2025](https://store.steampowered.com/news/app/1445790/view/517455541724776024)). |
| **Team Mode** | Color-coded squads (e.g., Red vs. Blue) | Team-friendly/shared scoring rules | Added *World Tour* (May 2026) | 2v2 / 3v3 cooperative sabotage; boosts points when multiple teammates cross checkpoints ([Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/697638207931549428); [Secret Mode Video, 2026](https://www.youtube.com/watch?v=TMP9zBg95Xo)). |
| **Custom** | Full toggle (all / corners / off) | Per-item toggles, spawn rates, score cap, fail-skip threshold, biome lock, track-piece odds | Launch (Lv. 10); massively expanded v1.3 & *World Tour* | Party-host sandbox: "turn off all walls and put shotguns everywhere" ([Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update); [Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/697638207931549428)). |

*Table 4: Mode taxonomy across launch and 2025–2026 updates. Offline solo players can populate empty seats with bots across five AI tiers: Training, Easy, Medium, Hard, and Extreme ([Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/)).*

---

## 4. Track Pieces, Hazards & Spatial Grammar Analysis

Because *Make Way* contains **zero pre-built circuits** ([Nintendo Life, 2023](https://www.nintendolife.com/news/2023/06/make-way-is-a-micro-machines-inspired-racer-where-you-build-your-own-tracks)), its modular tile kit *is* its level design. Every track piece must solve a brutal engineering problem: **arbitrary adjacency**. Unlike bespoke circuits where a designer hand-tunes approach speeds before a jump, *Make Way* lets a malicious friend snap a *360° Loop-de-Loop* straight into a *narrow plank bridge* or an *active Train Crossing*, creating unscripted combinations that must still feel physically fair, readable, and visually cohesive.

Ice BEAM achieves this through a **toy-box modular architecture**: floating plywood-and-timber road tiles dressed with standardized **red-and-white corner curbing**, **black/green/red stacked rubber tires**, **orange traffic cones**, and **high-contrast wooden trestles** suspended above eight selectable non-collidable themed backdrops—five at launch (*Arctic Tundra*, *Rocky Canyon*, *Leafy Forest*, *City Skyline*, *Volcanic Domes*) plus three added free in *World Tour* (*Tropical Island*, *Lunar Surface*, *Toy Room*) ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/); [Games Press, 2026](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D)).

### Modular Track Pieces & Placeable Hazards Taxonomy

Note: *Make Way*'s Steam Community item-toggle menu exposes **16 launch/v1.3 placeable hazards and add-ons** plus the **Bulldozer** remover, alongside structural track segments seen across press previews, reviews, and Steam screenshots. The table below strictly inventories **verified** pieces and hazards without fabricating unverified entries:

| Category | Verified Piece / Hazard | Mechanical Effect & Collision Behavior | Sightline & Comedic Failure Signature |
| :--- | :--- | :--- | :--- |
| **Structural Flow** | **Straights, Curves, Hairpins, Chicanes** | Basic flat plank connectors; toggleable side curbs/walls depending on mode. | Tight chicanes with stripped walls induce late-apex fishtailing off the void edge ([Eurogamer, 2023](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go)). |
| **Structural Flow** | **Holed / Gapped Straight & Narrow Plank Bridge** | Punch-out holes mid-road or constricted single-lane catwalks (visible in *Figure 2*). | Forces single-file shunting duels; eliminates side-by-side overtaking without bumper kills ([Eurogamer, 2023](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go); [Xbox Tavern, 2023](https://www.xboxtavern.com/make-way-review/)). |
| **Vertical Stunts** | **360° Loop-de-Loop** | Full inverted vertical loop with inner green/black tire lining and trestle braces (*Figure 3*). | Dramatic speed check; under-speed vehicles stall and drop; upper rim partially masks exit apex from elevated camera. |
| **Vertical Stunts** | **Corkscrew / Helter Skelter** | Twisting spiral bank rotating car heading rapidly relative to fixed world camera ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/); [GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/)). | Disorients stick-relative steering; frequently chains straight into ramps for blind launches ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/)). |
| **Vertical Stunts** | **Seesaw, Drawbridge & Shifting Bridges** | Dynamic hinged/moving spans pivoting or cycling on timers across gaps (*Figure 3* truss gears) ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/); [Xbox Tavern, 2023](https://www.xboxtavern.com/make-way-review/)). | Punishes pack separation: leader tips the seesaw or crosses before the gap opens, stranding trailers. |
| **Vertical Stunts** | **School-Bus Jump Bridge & Sideways Rotating Barrel** | Gap bridged by 5 yellow school buses + red `mw` trailer flanked by boost ramps (*Figures 1–2*); rotating barrel platform ([Shacknews, 2024](https://www.shacknews.com/article/138571/make-way-secret-mode-video-interview)). | Spectacular airborne multi-car silhouette moments; barrel imparts continuous lateral slip torque. |
| **Set-Piece Crossing** | **Active Railway Crossing** | Full-width locomotive & carriages sweep across road behind crossbucks, red warning lights, and `STOP` booms (*Figure 4*). | Enforces hard tempo brake-checks; awards *Choo Choo* achievement for train collisions ([Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)). |
| **Surface / Kinetics** | **Conveyor Belt, Car-Wash Roller & Rolling-Wheel Pit** | Powered surface belts pushing cars laterally/forward; spinning rainbow wash brush on corners (*Figure 1*); moving wheel pit ([Eurogamer, 2023](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go); [Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). | Compounds player velocity vector into sideways slides; Eurogamer highlights wheel pits launching cars "into the ether." |
| **Placeable Hazard** | **Speed Boost & Launch Pad** | High-energy orange/gold chevron floor pad or catapult spring pad ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). | Placed **before tight bends or walls** as sabotage—causes rivals to overshoot straight into the abyss ([God is a Geek, 2023](https://www.godisageek.com/reviews/make-way-review/)). |
| **Placeable Hazard** | **Static & Rising Barriers** | Pop-up walls and fixed roadblocks slotted onto existing deck lanes (*Devious* trap list) ([TrueAchievements, 2024](https://www.trueachievements.com/a418859/devious-achievement)). | Narrows racing line unpredictably on memorized early sectors; Rising Barrier adds timing gamble. |
| **Placeable Hazard** | **Static & Moving Bumpers** | Pinball-style bouncy tire bumpers (fixed or patrolling laterally) ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). | Crowd-favorite sabotage item; deflects pack members sideways off narrow bridges during door-to-door shunts. |
| **Placeable Hazard** | **Swinging Sacks, Moving Crusher & Swinging Hammer** | Overhead pendulum sack ("The Sack"), vertical stomping crusher, and lateral sweeping hammer ([Eurogamer, 2023](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go); [TrueAchievements, 2024](https://www.trueachievements.com/a418859/devious-achievement)). | Huge comedic telegraphing; timing misses trigger slapstick pinball launches across multiple cars. |
| **Placeable Hazard** | **Floor Fan & Side Fan** | Directional wind generators pushing chassis across grip threshold ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review); [Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). | Pairs brutally with Ice Drop or low-barrier curves to slide unexpecting leaders gently off-edge. |
| **Placeable Hazard** | **Ice Drop** | Low-friction frozen hazard patch (physics fixed in Apr 2025 hotfix) ([Steam News Hub, 2025](https://steamcommunity.com/app/1445790/allnews/)). | Destroys lateral cornering traction; turns modest steering corrections into uncontrollable pirouettes. |
| **Placeable Hazard** | **Static & Moving Tesla Coil** | Electrified pylon zapping passing vehicles (Moving Tesla Coil unlocks last at **Lv. 37**) ([TrueAchievements, 2026](https://www.trueachievements.com/a418859/devious-achievement)). | Instant stun/disruption; note trap zaps are distinct from the roof-mounted Tesla Coil *weapon*. |
| **Placeable Utility** | **Power-Up Crate Pad & Bulldozer (v1.3)** | Spawns glowing green weapon mystery boxes along chosen sector; **Bulldozer** deletes/clears previously placed track obstacles ([Steam News, 2025](https://store.steampowered.com/news/app/1445790/view/517455541724776024)). | *Bulldozer* solves late-game "unplayable trap-stacking" stalemates introduced by 6-player drafting density! |

*Table 5: Verified modular track pieces, set-pieces, and placeable hazards across Make Way (2023–2026). Note the game's core *Devious* achievement specifically tracks 8 core offensive traps: Static Bumper, Moving Bumper, Crusher, Swinging Hammer, Static Tesla Coil, Moving Tesla Coil, Rising Barrier, and Static Barrier ([TrueAchievements, 2024](https://www.trueachievements.com/a418859/devious-achievement)).*

### Spatial Grammar: "Validation Without Intent"

Tom Goodchild summarizes the spatial philosophy sharply: *"It isn't really a game about building a track with any sort of intention. It's all about frantically building something fast, with each player having their own priorities... But because players have 'only themselves to blame' when it comes to how difficult the track is, it remains fun"* ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)). Technically, the placement validator enforces **only non-intersection**—meaning impossible-looking transitions (e.g., *Corkscrew* → *Ramp* → *Hairpin*) are permitted as long as bounding volumes don't collide. Ice BEAM relies on **standardized color-coded visual grammar** to keep improvised geometry readable in under 200 ms: raw plywood tones = safe deck; red/white curb stripes = road edge; solid black/green tire stacks = forgiving bounce/wall; glowing orange chevrons = forced acceleration; neon green crate = weapon pickup; bright red stop signs + dual lamps = absolute track stoppage. Note that player feedback on the demo flagged one subtle grammar gap—narrow boost-pad visuals originally concealed a full-lane hitbox, and "bobsleigh" curved tiles disallowed trap placement ([Steam Demo Feedback, 2023](https://steamcommunity.com/app/1445790/discussions/0/3905242062790664847/?l=koreana&ctp=1)).

### F1 Broadcast-Style Track Layout Atlas

Because *Make Way* generates **zero fixed circuits** and publishes no stage-time leaderboards, all three escalation diagrams below carry **`Modular Spec`** layout provenance and **`Estimated`** timing provenance—modeling representative 5-, 10-, and 15-piece rounds assembled from the verified 16-entry piece-and-hazard taxonomy directly above ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/); [Steam News v1.3, 2025](https://store.steampowered.com/news/app/1445790/view/517455541724776024)).

![Make Way — Modular Track Grammar & Escalation (F1 Broadcast Vector Grid)](../screenshots/f1_grid_20_make_way.svg)
*Figure 4.1 — F1 broadcast-style vector grid (`CASE STUDY 17`) plotting three **`Modular Spec` / `Estimated`** point-to-point wood-plank escalation stages: Round 1 Starter (5 Pieces) (`17.5s` est., `4` corners, `~0.2 km`), Mid-Match Gauntlet (10 Pieces) (`35.0s` est., `8` corners, `~0.4 km`, labeling `HAIRPIN` and `CAR WASH` with a dashed green bypass curve), and Finale Circuit (15 Pieces) (`55.0s` est., `12` corners, `~0.6 km`, labeling `360 LOOP` and `BUS JUMP` with a dashed green skip line). Bottom panels summarize 10 core piece-taxonomy groups across five risk tags (Structural Flow, Vertical Stunt, Set-Piece Crossing, Surface / Kinetics, Placeable Hazard) alongside estimated round duration scaling from `R1 (5 pcs)` (`13.5–17.5s`) through `R5 (15 pcs)` (`42.0–55.0s`), anchored by checkpoints every 5 pieces and `1.0s` respawns.*

| Escalation Configuration | Format / Surface | Corners (Pcs) | Est. Length | Est. Fast | Est. Avg | Range Label | Shortcut / Risk Note | Provenance (Layout / Timing) | Sources |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **Round 1 Starter (5 Pieces)** | P2P / Wood Plank | 4 (5 pcs) | ~180 m | 13.5s | 17.5s | `0:14–0:20 (est.)` | None (`BOOST PAD` → `HAIRPIN` → `PLANK BRIDGE` → `CRATE PAD`) | `Modular Spec` / `Estimated` | [Steam](https://store.steampowered.com/app/1445790/Make_Way/); [GamingBolt](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more) |
| **Mid-Match Gauntlet (10 Pieces)** | P2P / Wood Plank | 8 (10 pcs) | ~380 m | 27.0s | 35.0s | `0:27–0:40 (est.)` | Dashed boost-jump bypass across upper hairpin near `CAR WASH` | `Modular Spec` / `Estimated` | [Steam](https://store.steampowered.com/app/1445790/Make_Way/); [Eurogamer](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go) |
| **Finale Circuit (15 Pieces)** | P2P / Wood Plank | 12 (15 pcs) | ~620 m | 42.0s | 55.0s | `0:42–1:02 (est.)` | High-risk boost-ramp skip across late-match hazard loop | `Modular Spec` / `Estimated` | [Steam](https://store.steampowered.com/app/1445790/Make_Way/); [v1.3 News](https://store.steampowered.com/news/app/1445790/view/517455541724776024); [Games Press](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D) |

*Piece-Taxonomy Summary:* Across the 16 verified piece categories inventoried above (distilled into 10 summary chips in Figure 4.1), escalating risk stems from *layering*—combining **Structural Flow** connectors, **Vertical Stunt** geometry (*360° Loop-de-Loop*, *Corkscrew*, *Seesaw/Drawbridge*, *School-Bus Jump*), **Set-Piece Crossings** (*Active Railway Crossing*), **Surface / Kinetics** (*Conveyor Belt*, *Car-Wash Roller*), and **Placeable Hazards** (*Boost/Launch Pads*, *Barriers*, *Bumpers*, *Tesla Coils*) plus the v1.3 *Bulldozer* safety valve ([Steam News v1.3, 2025](https://store.steampowered.com/news/app/1445790/view/517455541724776024)).

![Finale Circuit (15 Pieces) F1 Broadcast Track Callout](../screenshots/tracks/mw_finale_circuit.svg)
*Figure 4.2 — Featured callout: **Finale Circuit (15 Pieces)** (`Modular Spec` / `Estimated`). Modeling a typical `3,000`-point match climax (with Sudden Death stripping side walls on ties), this `~620 m` gauntlet divides into balanced thirds (`S1 18.2s` / `S2 18.7s` / `S3 18.1s`, `55.0s` est. avg, `4.58s/c`). Six set-piece callouts—360 LOOP, DRAWBRIDGE, TRAIN XING, CORKSCREW, BUS JUMP, and TESLA COIL—show how player-drafted obstacles compound variance until the dashed green boost-ramp shortcut tempts trailing drivers into all-or-nothing comebacks.*

For cross-title comparisons of modular elimination versus fixed circuits—and how checkpoint density caps wipe-to-start fatigue—see [Chapter 16](./34_modern_track_layout_atlas_and_ideal_track_blueprint.md) and the interactive comparator in `tracks.html`.

---

## 5. Vehicle Roster, Handling Physics & Control Feel

### Cosmetic-Only Parity ("Fall Guys on Wheels")

*Make Way* makes a textbook party-game roster decision: **zero stat differentiation**. Goodchild explained directly that the team viewed vehicles as *"simple 'avatars', similar to Fall Guys. That means all vehicles have identical handling, and the variations are purely aesthetic"* ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)). That single constraint prevents "meta-tier shaming" on the couch, guarantees new guests never accidentally pick an uncompetitive joke car, and decouples progression rewards and paid DLC from pay-to-win concerns.

The roster expanded aggressively from launch to **52 total vehicles** by May 2026:

- **Base Launch Cohort (25 counted by GameGrin at Dec 2023; 6 unlocked at start):** Muscle cars, hot hatches, station wagons, dune buggies, monster trucks, European coupes (911- and GT40-inspired silhouettes seen in *Figure 1*), American pickups ("Grandpa Joe's truck" hauling pumpkins, *Figure 4*), a **Tuk-Tuk**, a **JATO rocket car** (featured in the *Arizona Highway* achievement), a wheeled **Viking longship**, and a domed **UFO saucer** (*Figure 3*) ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/); [GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); [Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)).
- **v1.3 Six-Player Free Additions (Mar 2025, +3 cars):** *Crumple Zone*, *Thunder*, and the streamer-tribute ***Milk Truck*** (modeled after SMii7Y) ([Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update)).
- ***World Tour* Free Additions (May 2026, +8 cars):** **4 non-AI Community Design-a-Car winners** (*Doug* the fish by masterairscrach666, *Disghost*, *Es-Car-Go* snail, and *Fred* the duck), **3 creator tributes** (*PietSmiet*, *Nogla*, *Party Crashers*), and Secret Mode label crossover ***Randy the Dog*** from *Wobbledogs* ([Steam News, 2025](https://store.steampowered.com/news/app/1445790/view/538864124750202809); [Steam News, 2026](https://store.steampowered.com/news/app/1445790/view/697638207931549428)).
- ***Legends Pack* Paid DLC (May 2026, \$4.99, +10 cars):** Retro sci-fi, rally, and pop-culture homages: *Spookymobile* ("Spooky Machine"), *KARL*, *Desert Stage* ("long medium right (maybe)" rally joke), *Soul Patrol*, *Increment*, *The Plan Van*, *Road Reaper*, *The Continuum*, *The Phoenix*, and *Bertie* ([Steam DLC, 2026](https://store.steampowered.com/app/4060690/Make_Way_Legends_Pack/); [Games Press, 2026](https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D)). *(Note: Official May 2026 press copy cites 52 total machines after adding 18 vehicles across World Tour + Legends Pack, implying minor pre-World Tour additions or recounting above the 25 noted in GameGrin's 2023 review.)*

### Handling Physics, Polarized Feel & The v1.3 Regression Lesson

Input ergonomics are radical in their simplicity: **left stick / WASD steer**, **trigger / face button accelerate**, **brake / reverse**, **shoulder-button drift/handbrake** (note Pure Nintendo reported no drift while GameGrin explicitly cited shoulder-button drifting—reflecting how subtle or secondary the slide button feels compared to throttle modulation), and **Y / weapon button** to fire pickups ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/); [Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/)). Optional driving assists help novices stay on track ([Steam Reviews, 2026](https://store.steampowered.com/app/1445790/Make_Way/)).

Crucially, *Make Way*'s **floaty, fishtailing toy-car physics** are the game's most polarizing trait:

- **Praise ("Bullitt / Warthog joy"):** Christian Donlan lauded its *"lovely fish-taily stuff, so you feel like you're in Bullitt, or maybe driving a Warthog"* ([Eurogamer, 2023](https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go)), while TechRadar noted that *"braking is especially effective and knowing when to start slowing down when approaching corners is vital"* ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review)).
- **Critique ("Eel-greased ragdoll"):** Pure Nintendo likened turning sharply to *"ragdoll physics"* where jamming the stick spins cars completely around ([Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/)), and one Metacritic PC user famously complained it feels like *"driving on ice, covered in grease, after being lubricated by an eel"* ([Metacritic, 2025](https://www.metacritic.com/game/make-way/)).
- **Real-World Patch Regressions (March 2025):** Physics tuning proved remarkably fragile during live-ops. Immediately after the **March 13, 2025 v1.3 update**, top-rated negative Steam reviews spiked around handling changes—players with 14–16+ hours reported *"this update made the steering and the feel of the car way worse,"* *"at times I feel like I have no speed,"* and *"EVERY collision feels random"* ([Steam Negative Reviews, 2025](https://steamcommunity.com/app/1445790/negativereviews/?browsefilter=toprated)). Ice BEAM's April 9, 2025 hotfix specifically patched *Ice Drop* physics, keyboard steering vectors, and ghosted-car speed loss ([Steam News Hub, 2025](https://steamcommunity.com/app/1445790/allnews/)).

---

## 6. Camera Framing, HUD Telemetry & Screen-Edge UX

Shared-screen top-down racing lives or dies by its **camera contract**. In *Make Way*, one elevated perspective 3D camera dynamically tracks the **pack leader**, smoothly pulling back slightly as speeds rise and pulling forward around slower corners—creating *Micro Machines*' signature rubber-band elimination pressure where falling off the trailing screen edge explodes your car until the next checkpoint ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review); [God is a Geek, 2023](https://www.godisageek.com/reviews/make-way-review/)).

### Engineering Strengths vs. Camera-Occlusion Failure Modes

1. **Crisp Figure-Ground & Daylight Palette:** Unlike moody indie racers that sacrifice legibility for film grain, *Make Way* deploys bright daylight lighting, soft ambient occlusion, shallow depth-of-field background blur (pushing canyon floors, snowy peaks, and forest bokeh cleanly out of visual competition), and vivid saturated plywood hues against desaturated horizons ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); *Figures 1–4*). Even on Steam Deck at full post-processing (MSAA, DoF, AO), Goodchild reported zero dropped frames ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)).
2. **Diegetic HUD Minimalism:** Gameplay screenshots stay astonishingly uncluttered. Weapons announce themselves directly **on vehicle roofs** (sparking Tesla orb in *Figure 1*), player tokens float cleanly over wireframe blueprints during build phases (*Figure 2*), and crossing warnings rely on oversized flashing lights and `STOP` booms rather than floating warning popups (*Figure 4*).
3. **Unresolved Tension #1 — Close Framing & Blind Sightlines:** Because tracks are *improvised rather than memorized*, the camera's close zoom creates real frustration for whoever takes first place. God is a Geek noted *"they can zoom in too much, meaning you'll have to rely on memory sometimes to know what part of the track is next"* ([God is a Geek, 2023](https://www.godisageek.com/reviews/make-way-review/)). Paradoxically, some Steam players *defended* this blind lead-car disadvantage as an organic catch-up mechanic that reins in runaway leaders ([Steam Demo Feedback, 2023](https://steamcommunity.com/app/1445790/discussions/0/3905242062790664847/?l=koreana&ctp=1)).
4. **Unresolved Tension #2 — Snap-Panning, Relative Steering & Vertical Drops:** Xbox Tavern documented sharp camera jerks on sudden 90°/hairpin switches, observing that rapid camera re-orientation feels like it suddenly changes the player's steering angle on full lock and instantly wipes trailing racers' margin for error ([Xbox Tavern, 2023](https://www.xboxtavern.com/make-way-review/)). Similarly, Metacritic users noted rare vertical occlusion bugs where a car falling off an elevated span lands alive on a lower overlapping deck—sending the camera whipping wildly while the racer is seconds away from inevitable off-screen elimination ([Metacritic, 2025](https://www.metacritic.com/game/make-way/)). And December 2026 Steam reviews flagged lingering frustration when the camera locks onto surviving AI bots and kills human friends off-screen ([Steam Store, 2026](https://store.steampowered.com/app/1445790/Make_Way/)).
5. **Accessibility Gaps:** TechRadar's 2023 review explicitly criticized the **absence of dedicated accessibility options** at launch; subsequent Steam store metadata by 2026 reflects **6 tagged accessibility features**: Adjustable Difficulty, Color Alternatives, Camera Comfort, Custom Volume Controls, Playable without Quick Time Events, and Keyboard-Only Option ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review); [Steam Store, 2026](https://store.steampowered.com/app/1445790/Make_Way/)).

---

## 7. Signature Systems: Live Track-Drafting Social Psychology, Cross-Play Party Retention & Weapon Balance

### The Symmetric-Risk Drafting Game Theory

The secret behind *Make Way*'s absurd couch laughter is **symmetric self-sabotage**—the exact psychological engine borrowed from *Ultimate Chicken Horse*. Every hazard you place **must be survived by you too**, on the very next lap, at the exact same speed, with the exact same fishtailing physics.

```mermaid
flowchart LR
    Pick["Draft Temptation: Nasty Hazard vs. Safe Road"] --> Risk{"Can I Clear It?"}
    Risk -- "Too Hard" --> SelfKO["All Players Wipe Out → Shared Comedy + Retry (Zero Grief Lock)"]
    Risk -- "Slightly Evil" --> SkillEdge["Creator Gets Brief Mental Edge → Rivals Learn in 1 Run"]
    SkillEdge --> Retal["Next Round: Victim Bolts Boost/Wall onto Creator's Best Turn"]
    Retal --> Escalate["Course Density Peaks → Match Shifts from Racing to Survival"]
    Escalate --> Relief["v1.3 Bulldozer Option: Clear Choke Point OR Reset Next Match"]
```

*Diagram 2: Symmetric-risk game-theory feedback loop governing live drafting psychology. Unlike asymmetric map-maker griefing, Make Way aligns creator and victim incentives via shared survival.*

Three structural rules make this psychology sing:
1. **No Trap-Kill Bonus Points:** Community feedback specifically praised *omitting* kill points for trap placements—preventing players from ignoring track progression purely to farm passive trap kills ([Steam Demo Feedback, 2023](https://steamcommunity.com/app/1445790/discussions/0/3905242062790664847/?l=koreana&ctp=1)).
2. **Retroactive Track Mutation:** Because hazards can be placed **anywhere on earlier sections**, no round-1 straight ever stays "solved." Revenge is immediate and spatial: if a rival shunts you off a turn, your next pick is a *Speed Boost* angled squarely into their favorite braking zone ([God is a Geek, 2023](https://www.godisageek.com/reviews/make-way-review/)).
3. **Anti-Stalemate Valves:** In *Chaos* mode, six players stacking traps could theoretically lock a course into unwinnable wipeouts. Two mechanics break deadlocks: **checkpoint-skip after repeated failures** (tunable in Custom Mode since v1.3) and the **Bulldozer** piece (v1.3), which physically deletes obstructing pieces or traps ([Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update)).

### Complete Weapon Arsenal & Self-Risk Balance

Collected from glowing green mystery boxes—with **no blue-shell rubber-band exclusives** and equal spawn access (customizable via v1.3 weapon toggles)—the 9 confirmed weapons prioritize close-quarters **lateral displacement** over instant health-bar kills ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/); [TrueAchievements, 2024](https://www.trueachievements.com/viewcomment.aspx?commentid=1874621)):

| Weapon | Delivery / Visual Signifier | Confirmed Mechanics & Balance Constraints |
| :--- | :--- | :--- |
| **Tesla Coil** | Sparking blue/gray/lilac sphere on roof (*Figure 1*) | Contact zap on direct ram/bump; **4 charges**, ~30 s expiration timer ([TrueAchievements, 2024](https://www.trueachievements.com/viewcomment.aspx?commentid=1874621)). |
| **Hammer** | Giant roof/front-mounted mallet | Swings **strictly forward** in front of bumper; **4 charges**, rewards nose-in aggression ([TrueAchievements, 2024](https://www.trueachievements.com/a418858/hammer-time-achievement)). |
| **Shotgun** | Rooftop-mounted sideways/directional scattergun | High knockback blast knocking side-by-side rivals off edge; iconic v1.3 toggle example ("shotguns everywhere") ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/); [Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update)). |
| **Sticky Blob (Goo Cannon)** | Launches bright green viscous blobs (*Figure 1*) | Sticks to chassis/road, weighing down & destabilizing rival cars; 3+ blobs unlock *Sticky Situation* (12% on Epic) ([Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)). |
| **Minelayer** | Rear-dropped proximity mine | Symmetric hazard—*Hoisted By Your Own Petard* (drive over your own mine) is unlocked by **38%** of Epic players! ([Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)). |
| **Mortar** | Lobbed arcing explosive projectile | Area-denial disruption knocking packs off narrow spans ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). |
| **Machine Gun** | Forward-facing rapid projectile mount | Suppresses/nudges leading racers along straightaways ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). |
| **Car Inflator** | Comedy disruption projectile/buff | Expands/inflates victim vehicle, wrecking clearances on bridges & gates ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). |
| **Booster** | Portable speed burst | Risk/reward rocket shove—equally capable of clearing a jump or overshooting a hairpin ([Steam Discussion, 2025](https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/)). |

*Table 6: Complete verified 9-weapon kit from Make Way's weapon-toggle menu, Epic Games Store achievement telemetry, and TrueAchievements guides. Notice that **38%** of players mine themselves—quantified empirical proof of symmetric risk!*

### Cross-Play Engineering, Bot Policy & Retention Funnel

*Make Way* shipped day-one **cross-platform peer-to-peer multiplayer** (no dedicated servers at launch) linking Steam, Switch, Xbox One, and Xbox Series X\|S, later uniting **PS4 and PS5** in June 2024 ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more); [Steam News, 2024](https://store.steampowered.com/news/app/1445790/view/4240783699881063966)). That P2P architecture dictated a smart technical constraint: **60 Hz parity on all SKUs**—even PS5 and Series X—so physics sync remained deterministic across consoles and handhelds ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)). However, two retention trade-offs emerged:
- **No Online Bot Backfill at Launch:** Goodchild cut bots from online lobbies primarily to protect **Nintendo Switch CPU overhead** ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)). TechRadar explicitly penalized the resulting empty lobbies whenever random opponents disconnected ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review)).
- **Epic Online Services (EOS) Transition Pain:** May 2026's *World Tour* update migrated matchmaking and P2P onto **EOS** and added a **Server List** to cure sparse random matchmaking ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/)). Yet recent December 2026 Steam negative reviews (including a 75-hour veteran) report *worse* post-update lobby joins, lag spikes, and desyncs—proving that networking migrations on small teams carry acute live-ops risk ([Steam Store, 2026](https://store.steampowered.com/app/1445790/Make_Way/)).
- **PlayStation Local 4-Player Cap:** While v1.3 unlocked 6-player **online** on every platform, **local 6-player** was restricted to PC, Switch, Xbox One, and Xbox Series X\|S, leaving PS4/PS5 at their platform-typical 4-controller couch limit ([Games Press, 2025](https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update)).

---

## 8. Critical Reception & Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

### Critical Reception Matrix

| Outlet / Aggregator | Score / Verdict | Date | Core Praise | Core Critique |
| :--- | :--- | :--- | :--- | :--- |
| **Metacritic (PC)** | **83 / 100** (6 critics) | Dec 2023 | 5 positive, 1 mixed, 0 negative | User score lower (**6.9 / 10**, 13 ratings) citing controls, camera & solo grind ([Metacritic, 2026](https://www.metacritic.com/game/make-way/)). |
| **OpenCritic** | **78** (57% rec., 7 critics) | Dec 2023–2024 | Strong multiplayer pitch & originality | Split between couch-party reviewers (8–10) and solo-focused reviewers (6–7) ([OpenCritic, 2026](https://opencritic.com/game/15926/make-way)). |
| **Steam User Reviews** | **91% Very Positive** (1,709) | Dec 2026 | Endless laughs, accessibility w/ walls, Proton/Deck perf | Post-v1.3 physics shifts & post-*World Tour* P2P lag spikes ([Steam, 2026](https://store.steampowered.com/app/1445790/Make_Way/)). |
| **GameGrin** | **10 / 10** | Dec 4, 2023 | Best family/party game mix; fair cosmetic roster | *Chaos* mode can force repeated full-pack resets ([GameGrin, 2023](https://www.gamegrin.com/reviews/make-way-review/)). |
| **God is a Geek** | **8.5 / 10** | Dec 4, 2023 | *Micro Machines* joy; revenge loop; tight handling | Camera zooms in too closely at speed ([God is a Geek, 2023](https://www.godisageek.com/reviews/make-way-review/)). |
| **TechRadar Gaming** | **4 / 5** | Dec 7, 2023 | Zero-downtime building; superb party pacing | Patchy matchmaking; no online bots; no launch accessibility tab ([TechRadar Gaming, 2023](https://www.techradar.com/gaming/make-way-review)). |
| **GameSpew** | **8 / 10** | Dec 4, 2023 | Hilariously brutal couch energy; evens skill gaps | XP unlock grind locks best toys; sudden-death ties truncate scoring ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/)). |
| **Xbox Tavern** | **7.9 / 10** | Dec 7, 2023 | Inventive track building; full crossplay | Jerky camera pans on tight turns; sparse online queues; harsh respawns ([Xbox Tavern, 2023](https://www.xboxtavern.com/make-way-review/)). |
| **Pure Nintendo** | **6 / 10** | Apr 22, 2024 | Unique premise; cosmetic car parity | Slippery "ragdoll" controls; tedious solo grind to Lv. 10 Custom Mode ([Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/)). |

*Table 7: Divergent critical reception pattern—notice the **~2.5-to-4-point spread** between reviewers who played in live social lobbies (GameGrin 10, God is a Geek 8.5, GameSpew 8, TechRadar 8) versus primarily solo/Switch reviewers (Pure Nintendo 6, Xbox Tavern 7.9).*

### Peak Brilliance vs. Worst Friction Point

**Peak Brilliance — Zero-Dead-Time Emergent Comedy:** *Make Way* achieves an almost unmatched **fun-per-minute-per-MB** ratio. A fresh four- or six-person lobby reaches maximum shouting volume within ninety seconds of launch—before anyone has even learned the button list. Every round produces a unique, self-authored disaster (a *Loop-de-Loop* feeding a *Bus Bridge* rigged with a *Side Fan* and *Swinging Sack*) that is inherently clip-shaped for TikTok, YouTube Shorts, and creator collabs. By eliminating track memorization, *Make Way* converts skill disparity into slapstick parity, keeping non-racing friends engaged alongside veterans.

**Worst Friction Point — Gated Party Toys & Fragile Shared-Screen Edge Cases:** Ironically, *Make Way*'s **single biggest unforced design error** at launch was locking its best modes, Custom rules, and funniest traps behind **multi-hour XP grinding** (Custom Mode at Level 10; Moving Tesla Coil at Level 37) ([GameSpew, 2023](https://www.gamespew.com/2023/12/make-way-review/); [Pure Nintendo, 2024](https://purenintendo.com/review-make-way-nintendo-switch/); [TrueAchievements, 2026](https://www.trueachievements.com/a418859/devious-achievement)). While Goodchild intended gradual onboarding so new players weren't overwhelmed ([GamingBolt, 2023](https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more)), *party-game buyers* host friends on **Night One**—meaning a first-time host buys the game for Friday-night chaos only to discover only tame walled *Race* mode is unlocked! Compounded by jerky dynamic camera snaps on blind improvised hairpins, thin solo motivation (Epic telemetry shows only **8%** hit Level 50 and **0.2%** play 100 Battles) ([Epic Games Store, 2026](https://store.epicgames.com/achievements/make-way-bddf5f)), and post-update networking/physics regressions, these rough edges keep a 10/10 party premise tethered to an 83/78 aggregate.

---

## 9. Visual & UI Evidence

All four figures below are verified **1920×1080 Steam PC edition** captures (`AppID 1445790`), visually inspected pixel-by-pixel prior to captioning. Note provenance clearly: *Figure 1* reflects the **post-March 2025 v1.3+ six-player build** (six simultaneous vehicles visible), while *Figures 3–4* show four-vehicle framing typical of the original launch build.

![Make Way Steam PC edition gameplay: six toy vehicles launching off a fiery boost ramp over a yellow school-bus bridge in Rocky Canyon](../screenshots/make_way_01.jpg)

*Figure 1 (`make_way_01.jpg` — Steam PC Edition, AppID `1445790`, 1920×1080, post-v1.3 six-player capture): Mid-air six-car chaos in the **Rocky Canyon** biome. From the left, vehicles exit a plywood ramp bearing a glowing orange-and-gold chevron **speed boost pad** (sparks and flame streaks trailing) bordered by red-and-white curbs and alternating black/red tires, with a checkered line, green mystery pickup box, and rainbow **car-wash spinner brush** visible further back. Directly ahead spans a gap bridge formed by **five yellow school buses** (`MAKE WAY` bumper decals) beside a red `mw`-logo trailer. All six racers demonstrate cosmetic-only silhouette clarity: an olive-green vintage jalopy blasting off the boost edge past a red-and-white segmented hazard pylon, a green-and-yellow **tuk-tuk** soaring high with white/blue boost trails, a light-blue **GT40-inspired coupe** with orange central stripe leading upper-right, a red/blue hatchback (`MAKE WAY` roof decal), a wooden **Viking longship on wheels** with billowing cream sail and horned driver, and a pale cream **rear-wing coupe** carrying a glowing lilac/gray **Tesla Coil** weapon orb on its roof directly above a bright green **Sticky Blob** stuck on the fourth bus roof. Zero HUD clutter; crisp contact shadows anchor height above the bus roofs.*

![Make Way Steam PC edition track-building phase: translucent cyan wireframe bus-bridge blueprint floating beside a placed Arctic Tundra plank deck](../screenshots/make_way_02.jpg)

*Figure 2 (`make_way_02.jpg` — Steam PC Edition, AppID `1445790`, 1920×1080): Live **track-drafting and blueprint placement phase** in the **Arctic Tundra** biome. The left half shows already-locked track geometry resting on red-striped timber pilings wrapped in tires: mismatched orange, tan, and olive-yellow plywood tiles, orange mini traffic cones on red-and-white corner curbing, and a constricted **narrow checkered orange-and-blue plank bridge** descending to the next corner. On the right floats a **translucent cyan wireframe blueprint** of the five-bus-plus-red-trailer jump bridge flanked by cyan entry/exit ramps, each displaying an embedded orange-and-black honeycomb boost chevron. Hovering above is a circular **player selection token** showing a dark vintage jalopy inside a white pointer ring with a red corner tick and vertical cyan anchor line dropping to the snap preview. Long diagonal shadows cast onto the pale lavender snowfield far below communicate track elevation instantaneously without a single numeric HUD altitude marker.*

![Make Way Steam PC edition gameplay: towering 360-degree wooden loop-de-loop, geared steel truss bridge, and Make Way finish arch in Arctic Tundra](../screenshots/make_way_03.jpg)

*Figure 3 (`make_way_03.jpg` — Steam PC Edition, AppID `1445790`, 1920×1080, four-vehicle launch-era framing): Extreme vertical elevation in **Arctic Tundra**, surrounded by desaturated icy blue peaks emitting soft snow mist. A dark **muscle car with white twin racing stripes** enters from the lower-left approach deck (dark asphalt patches, mini traffic cones, alternating black/grey tires) toward a massive **360-degree vertical Loop-de-Loop** assembled from alternating orange wood-grain and forest-green panels lined internally with green/black tires and supported underneath by brown timber trestles. Exiting the loop, a green-and-purple **domed UFO saucer** climbs the striped ramp while an olive-purple **vintage roadster** catches huge air off the checkered crest above visible **pale-blue steel gantry gears** (mechanized drawbridge/seesaw hardware). Further right, a **tuk-tuk** crosses the checkered finish line beneath a black-tire archway glowing with white-and-blue `MAKE WAY` signage (integrating opposing vertical arrows into the `M` and `Y`). Notice both the exemplary luminance contrast separating warm wood from cold snow AND the subtle camera risk where the loop's lower lip partially obscures vehicles transitioning through the trough.*

![Make Way Steam PC edition gameplay: four cars waiting behind closed red-and-cream crossing gates as a toy steam train passes in Leafy Forest](../screenshots/make_way_04.jpg)

*Figure 4 (`make_way_04.jpg` — Steam PC Edition, AppID `1445790`, 1920×1080, four-vehicle framing): The signature **Active Railway Crossing** set-piece in the **Leafy Forest** biome, softly blurred by depth-of-field bokeh beyond the tracks. A dark-red, cream-roofed **vintage toy steam locomotive** (right) hauls three `mw`-emblemed passenger carriages across the entire width of the road. Telegraphing is hyper-legible: oversized yellow-and-red **crossbuck signs**, twin-red-light flashing crossing signals (active red lamps above unlit green), and lowered red-and-cream boom barriers stamped with octagonal red `STOP` plates. On the colorful multi-strip plank approach (blue, teal, amber, orange panels behind a red-and-white stop threshold), four distinct toy chassis bunch bumper-to-bumper: a bright blue **compact hatchback**, a blue-and-orange **winged street coupe**, a yellow **black-striped muscle car**, and a red-and-cream **pickup truck hauling orange pumpkins** ("Grandpa Joe's truck" with `MAKE WAY` tailgate plate). Warm low-angle shadows across glossy planks exemplify Unity's crisp daytime toy-box polish.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

For a Senior PM evaluating a 2026 greenlight in **Lane B (Couch-Party / Streamer-Social Top-Down Racing)**, *Make Way* is the single highest-signal case study of the post-2020 indie era. Six concrete Adopt-vs-Retire pairs translate its commercial mechanics directly into product specs:

| # | Adopt Today (Proven ROI & Design Strength) | Retire / Modernize (Fix Before Shipping) |
| :--- | :--- | :--- |
| **1** | **Modular Asset ROI + Zero-Memorization Replayability:** One solo dev + crossplay partner generated near-infinite courses using ~25–30 modular pieces over 8 lightweight skybox biomes—a massive content-cost advantage over authoring 20 bespoke 3D circuits. | **Gated Party Toys Behind Solo XP Grind:** Never lock your best modes (*Chaos*, *Custom*) or wildest traps behind Level 10–37 grinding. Modernize with a **"Party Unlock Override" toggle** so Friday-night hosts access 100% of toys on Session 1, keeping XP purely for *cosmetic* unlocks. |
| **2** | **Symmetric Self-Sabotage + Zero-Dead-Time Scramble Draft:** Simultaneous timer-boxed drafting eliminates waiting, builds hilarious blame dynamics, and scales seamlessly to short-form TikTok/YouTube Shorts clipability without scripted cutscenes. | **Hard Binary First-Place XP & Sudden-Death Truncation:** Ensure *every* participant earns progression XP (even losers!) and replace mid-round point-capping with clean round-end tallies so late-race comebacks feel earned rather than abruptly cut off. |
| **3** | **Cosmetic-Only Avatar Parity + Non-Fragmenting Monetization:** Free track pieces/modes/biomes (*World Tour*, v1.3) keep 100% of players in a unified matchmaking pool while paid vehicle DLC (*Legends Pack*, \$4.99) + creator/community cars monetize superfans ethically. | **Rigid Camera Zoom & Blind Corner Jumps:** Modernize with **velocity- and spline-lookahead dynamic zoom** plus **semi-transparent diegetic track previews / corner chevrons** floating ahead of the lead car, and prevent vertical camera flips when falling onto lower overlapping decks. |
| **4** | **Creator-Flywheel GTM & Strategic Free-Week Acquisition:** Secret Mode's Debug-award-winning influencer playbook turned organic plays (SMii7Y, Nogla, Party Crashers) into free in-game tribute cars—paired with an Epic free week (Aug 2025) and Steam free weekend (May 2026) to refresh crossplay liquidity. | **Online Lobby Without Bot Backfill:** Launching online crossplay without bots turned sparse queues into dead rooms. On 2026 hardware, **allow optional host-toggled AI backfill** (with an option to exclude bots from camera-kill logic!) and validate P2P/EOS migrations on long-tail staging branches before rollout. |
| **5** | **Strict 60 Hz Crossplay Parity + Anti-Stalemate *Bulldozer*:** Locking tick rate across Steam, Switch, PS, and Xbox guarantees deterministic physics; adding the *Bulldozer* & failure-skip sliders in v1.3 prevents 6-player trap congestion from soft-locking fun. | **Unannounced Physics Regressions in Major Content Patches:** The March 2025 v1.3 review dip proves *party racers still rely on muscle-memory feel*. Freeze handling physics behind automated replay/regression tests whenever shipping player-count or map updates. |
| **6** | **Daylight Toy-Box Legibility & Steam Deck/Machine Readiness:** Low GPU spec (GTX 630 min, 2 GB disk), crisp daytime contrast, and full controller UX unlocked both Steam Deck (2023) and Steam Machine (2026) Verification with negligible engineering overhead—ideal for couch hardware. | **Thin Solo-Player Hook (0.2% Reach 100 Battles):** Even party games need solo onboarding insurance when friends are offline. Add a **lightweight daily seeded challenge track + async ghost leaderboard** (15–20 hours of dev time on existing modular pieces) to lift D7/D30 solo retention at minimal cost. |

*Table 8: Six Senior PM Adopt-vs-Retire takeaways for greenlighting a Lane B party track-building racer in 2026–2028.*

**Bottom-Line Greenlight Thesis:** *Make Way* demonstrates that a tightly scoped Unity party racer (\$14.99 MSRP, \$4.99 cosmetic DLC, sub-2 GB footprint, cross-platform day-one play, and viral streamer loops) can punch wildly above a solo-lead budget—earning an **83 Metacritic**, **91% Steam purchaser approval** three years post-launch, and sustained cultural relevance across **PC, consoles, Epic giveaways, Steam Deck, and Steam Machine**. Ship its modular drafting DNA on Day 1—just unlock the whole toy box immediately, fix the blind lead-car camera, and bulletproof the P2P netcode.

---

## 11. References & Primary Sources

1. Steam Store — *Make Way* (AppID `1445790`, pricing, reviews, tags, accessibility, *World Tour* summary): https://store.steampowered.com/app/1445790/Make_Way/
2. Steam Store — *Make Way: Legends Pack* DLC (AppID `4060690`, May 14, 2026): https://store.steampowered.com/app/4060690/Make_Way_Legends_Pack/
3. GamingBolt — Shubhankar Parijat, *Make Way Interview – Vehicles, Track Building, Progression, and More* (Tom Goodchild, Sept 4, 2023): https://gamingbolt.com/make-way-interview-vehicles-track-building-progression-and-more
4. Shacknews — TJ Denzer, *Make Way devs on creating a build-as-you-go party racing game* (Ric Cowley, Feb 1, 2024): https://www.shacknews.com/article/138571/make-way-secret-mode-video-interview
5. Gentlemen of Science — *Co-development Portfolio* (Unity & 6-platform crossplay engineering): https://gentsci.com/app/dev-assistance/
6. Eurogamer — Christian Donlan, *Make Way offers fishtailing horror across a race track that you build as you go* (Aug 1, 2023): https://www.eurogamer.net/make-way-offers-fishtailing-horror-across-a-race-track-that-you-build-as-you-go
7. Nintendo Life — Liam Doolan / News, *'Make Way' Is A Micro Machines-Inspired Racer Where You Build Your Own Tracks* (June 28, 2023): https://www.nintendolife.com/news/2023/06/make-way-is-a-micro-machines-inspired-racer-where-you-build-your-own-tracks
8. Metacritic — *Make Way Reviews* (PC 83 Metascore, 6 critics; 6.9 user score, 13 ratings): https://www.metacritic.com/game/make-way/
9. OpenCritic — *Make Way Reviews* (78 Top Critic Average, 57% recommend, 7 reviews): https://opencritic.com/game/15926/make-way
10. TechRadar Gaming — Dashiell Wood, *Make Way review - the perfect party racer* (Dec 7, 2023; 4/5): https://www.techradar.com/gaming/make-way-review
11. GameSpew — Kim Snaith, *Make Way Review: A Hilariously Brutal Party Game* (Dec 4, 2023; 8/10): https://www.gamespew.com/2023/12/make-way-review/
12. God is a Geek — Chris White, *Make Way review* (Dec 4, 2023; 8.5/10): https://www.godisageek.com/reviews/make-way-review/
13. GameGrin — Alana Dunitz, *Make Way Review* (Dec 4, 2023; 10/10): https://www.gamegrin.com/reviews/make-way-review/
14. Xbox Tavern — Jamie Collyer, *Make Way Review* (Dec 7, 2023; 7.9/10): https://www.xboxtavern.com/make-way-review/
15. Pure Nintendo — Rachel Poli, *Review: Make Way (Nintendo Switch)* (Apr 22, 2024; 6/10): https://purenintendo.com/review-make-way-nintendo-switch/
16. Steam News — *1.2 Patch Update makes its way to all platforms* (PS4/PS5 Launch, June 26, 2024): https://store.steampowered.com/news/app/1445790/view/4240783699881063966
17. Steam News — *Make Way free update to cause even more chaos!* (v1.3 Six-Player Update, March 13, 2025): https://store.steampowered.com/news/app/1445790/view/517455541724776024
18. Games Press — *Make Way offers up the joy of six in major free update* (March 13, 2025): https://www.gamespress.com/Make-Way-offers-up-the-joy-of-six-in-major-free-update
19. Steam Community News Hub — v1.3 Hotfix notes, Community Car Contest rules, & bundles (2025–2026): https://steamcommunity.com/app/1445790/allnews/
20. GameSpot — *Epic Is Giving Away A Free Game Per Day Right Now* (Free Games List: *Make Way* Aug 28–Sep 4, 2025): https://www.gamespot.com/articles/free-games-epic-games-store/1100-6476419/
21. Notebookcheck — *Epic Games Store reveals new free game giveaway plans to end August 2025* (Aug 21, 2025): https://www.notebookcheck.net/Epic-Games-Store-reveals-new-free-game-giveaway-plans-to-end-August-2025-with-time-to-spare.1093365.0.html
22. Steam News — *Community Designed Car Winners!* (Sept 9, 2025): https://store.steampowered.com/news/app/1445790/view/538864124750202809
23. Steam News — *Community Cars Reveal!* (March 20, 2026): https://store.steampowered.com/news/app/1445790/view/510733750483551172
24. Steam News — *Massive 'World Tour' free update and 'Legends' paid DLC available now!* (May 14, 2026): https://store.steampowered.com/news/app/1445790/view/697638207931549428
25. Games Press — *Make Way adds more chaos with massive free update and nostalgic paid DLC* (May 14, 2026): https://www.gamespress.com/Make-Way-adds-more-chaos-with-massive-free-update-and-nostalgic-paid-D
26. Steam News — *Make Way is Steam Machine Verified!* (Oct 8, 2026): https://store.steampowered.com/news/app/1445790/view/716791824502489168?l=english&snr=1_5_9_
27. SteamDB — *Make Way (AppID `1445790`)* price history, Steam Deck & Steam Machine metadata: https://steamdb.info/app/1445790/
28. Deku Deals — *Make Way* Switch/multiplatform metadata (download size, MSRP, ESRB): https://www.dekudeals.com/items/make-way
29. Sensor Tower / Video Game Insights (VGI) — *Make Way Steam Stats* (Third-Party Estimate): https://app.sensortower.com/vgi/game/make-way
30. Gamalytic — Peer comparison table listing *Make Way* (`233.3K` copies, `\$1.7M`, Third-Party Estimate): https://gamalytic.com/game/1329500
31. Steam Community Discussions — *Weapon List?* (9 weapons & 17 hazard/utility toggles): https://steamcommunity.com/app/1445790/discussions/0/601892508614557558/
32. Steam Community Discussions — *Make Way Demo Feedback* (camera, boost hitbox, scoring): https://steamcommunity.com/app/1445790/discussions/0/3905242062790664847/?l=koreana&ctp=1
33. Steam Community — *Make Way Negative Reviews (Most Helpful)* (post-v1.3 physics feedback): https://steamcommunity.com/app/1445790/negativereviews/?browsefilter=toprated
34. Epic Games Store — *Make Way Achievements* (27 achievements & global unlock %): https://store.epicgames.com/achievements/make-way-bddf5f
35. TrueAchievements — *Devious* achievement guide (8 traps & Lv. 37 Moving Tesla Coil): https://www.trueachievements.com/a418859/devious-achievement
36. TrueAchievements — *It's Electrifying* Tesla Coil weapon mechanics guide: https://www.trueachievements.com/viewcomment.aspx?commentid=1874621
37. TrueAchievements — *Hammer Time* Hammer weapon mechanics guide: https://www.trueachievements.com/a418858/hammer-time-achievement
38. YouTube (Secret Mode) — *Make Way BIG Update! | World Tour Update & Legends DLC* (oEmbed `200 OK`): https://www.youtube.com/watch?v=FoHdXdMg9QI
39. YouTube (Secret Mode) — *The Secret Mode team play Make Way to celebrate the 1.3 Update* (oEmbed `200 OK`): https://www.youtube.com/watch?v=Mun0ypf8dTs
40. YouTube (SMii7Y) — *This Racing Game Will Make You Hate Your Friends* (oEmbed `200 OK`): https://www.youtube.com/watch?v=20KZPkLbXxE
41. YouTube (Party Crashers) — *We made this game WAY too chaotic* (oEmbed `200 OK`): https://www.youtube.com/watch?v=5NiV9Q0_9gM
42. YouTube (Brogla) — *Make Your Way brings back classic Nogla DNF moments!* (oEmbed `200 OK`): https://www.youtube.com/watch?v=4sqb5o9C4U8
43. YouTube (Secret Mode) — *Make Way chaos with the Secret Mode team* (oEmbed `200 OK`): https://www.youtube.com/watch?v=TMP9zBg95Xo
44. Steam Community — *Make Way User Reviews (Top Rated)* (track placement & retroactive hazard feedback, 2024): https://steamcommunity.com/app/1445790/reviews/?browsefilter=toprated

---

[← Topic Index](../README.md) | [← Previous](./19_super_woden_gp_2.md) | [Next →](./21_new_star_gp.md)
