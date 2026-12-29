[← Topic Index](../README.md) | [← Previous](./19_triangle_strategy.md) | [Next →](./21_jagged_alliance_3.md)

# Case Study 17: Marvel's Midnight Suns (2022)

## 1. Metadata & Critical Dossier Table

| Field | Detail |
| :--- | :--- |
| **Title** | *Marvel's Midnight Suns* |
| **Developer** | Firaxis Games (Creative Director: Jake Solomon; Producer: Garth DeAngelis; Lead Designer: Joe Weinhoffer; Lead Programmer: Michael Springer; Art Directors: Dennis Moellers, Greg Foertsch) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)) |
| **Publisher** | 2K (Take-Two Interactive subsidiary) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)) |
| **Release History** | Announced Gamescom Aug 25, 2021 (original target Mar 2022; delayed to Oct 7, 2022, then Dec 2, 2022). **PC / PS5 / Xbox Series X\|S:** Dec 2, 2022 (Steam release date listed Dec 1, 2022 local time). **DLC Season Pass:** *The Good, the Bad, and the Undead* (Deadpool, Jan 26, 2023), *Redemption* (Venom, Feb 16, 2023), *The Hunger* (Morbius, Mar 21, 2023), *Blood Storm* (Storm, May 11, 2023). **PS4 / Xbox One:** May 11, 2023. **Nintendo Switch:** Canceled May 2023 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns); [Game Developer, 2023](https://www.gamedeveloper.com/business/-i-midnight-suns-i-nintendo-switch-version-killed-ahead-of-last-gen-release)) |
| **Engine & Tech** | Unreal Engine 4; fully voiced (~65,000 lines of dialogue, 2+ hours of cinematics); Photo Mode comic-cover maker ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns); [Epic Games Store, 2024](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign)) |
| **Grid, Camera & Turn Model** | **Gridless** 3D tactical arena (continuous radial knockback & AoE geometry, zero cover tiles); dynamic third-person cinematic camera with automatic target run-ups; **Player-Phase / Enemy-Phase** alternating turns driven by a shared **24-card deck** (3 heroes × 8 cards), **3 Card Plays**, **2 Redraws**, **1 Move**, and shared **Heroism** economy; 100% deterministic hit resolution (no `%` miss rolls) ([PlayStation Blog, 2022](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)) |
| **Critical Reception** | Metacritic: **83/100 (PC)**, **81/100 (PS5)**, **81/100 (Xbox Series X\|S)**; PC Gamer 88/100, Game Informer 8.5/10, IGN 8/10, GameSpot 8/10, The Guardian 4/5, GamesRadar+ 4/5, VG247 4/5, Destructoid 7.5/10; nominated for Strategy/Simulation Game of the Year at the 26th Annual D.I.C.E. Awards ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)) |
| **Live Steam Metrics (Dec 2026)** | MSRP **\$59.99** (Legendary Edition **\$99.99**; Season Pass **\$49.99**); Dec 2026 Winter Sale **-90% (\$5.99 base / \$9.99 Legendary)**. English reviews: **Very Positive (83% of 12,075)**; recent 30-day reviews: **Mostly Positive (71% of 218)**; all-language SteamDB totals: **20,402 positive / 4,633 negative (81.5%)**. All-time CCU peak: **15,500**; live Dec 2026: **1,598 concurrent (1,843 24h peak)** ([Steam Store, 2026](https://store.steampowered.com/app/368260/Marvels_Midnight_Suns/); [SteamDB, 2026](https://steamdb.info/app/368260/charts/)) |
| **Commercial Performance** | **Disclosed Actual (qualitative):** Take-Two CEO Strauss Zelnick told Bloomberg's Jason Schreier in Feb 2023 that the title was a *"critical success"* that *"did not meet"* commercial expectations (widely reported as a commercial flop), blaming release timing while hoping for a long Firaxis sales tail ([Push Square, 2023](https://www.pushsquare.com/news/2023/02/social-strategy-marvels-midnight-suns-was-a-critical-darling-but-commercial-flop); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)). Placed #26 UK physical launch week and #14 US/CA PS5 downloads in Dec 2022 (**Disclosed Actual** chart placements). **Third-Party Estimate (Steam lifetime, Dec 2026):** Video Game Insights estimates **~749,000 paid units** and **\$25.7M premium Steam revenue** (`34.1h` avg / `12.1h` median playtime) ([Video Game Insights, 2026](https://app.sensortower.com/vgi/game/marvel-s-midnight-suns)); Gamalytic snippets show **~843K–869K copies** and **~\$18.3M–\$18.4M** base-game gross revenue ([Gamalytic, 2026](https://gamalytic.com/game/1496790)). **Illustrative Model Context:** Even a multi-platform ~1.0–1.5M cumulative tail heavily weighted to -75%/-90% discounts cannot quickly recoup a 5-year AAA licensed Marvel budget, 65,000 voiced lines, and royalties. |
| **Studio Aftermath** | Creative Director Jake Solomon and Studio Head Steve Martin departed Firaxis in Feb 2023; Switch port canceled May 2023; **~30 staff laid off** in May/June 2023; subsequent restructurings hit Firaxis in Sep 2025 and Nov 2026 (~60 reported cuts as Heather Hazen exited) ([PC Gamer, 2023](https://www.pcgamer.com/cyberpunk-and-witcher-developer-announces-its-cutting-roughly-9-of-its-staff-over-the-next-7-months/); [Turn Based Lovers, 2026](https://turnbasedlovers.com/news/xcom-3-is-in-the-works-but-firaxis-reportedly-cuts-a-third-of-its-staff/)) |
| **Campaign Playtime** | **~50–70 hours** main story + Abbey side activities (longer with NG+ and 4 DLC arcs); **8 difficulty tiers** from *Story* to *Ultimate III* ([PlayStation Blog, 2022](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)) |
| **Direct Lineage** | Built directly off Firaxis's *XCOM 2: War of the Chosen* (2017) team; synthesizes *Slay the Spire* (2019) deck-drawing variance, *Into the Breach* (2018) knockback/environmental deterministic puzzle clarity, and *Persona 5* / *Fire Emblem: Three Houses* (2019) social-hub pacing ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This case study cross-references developer design explanations, commercial postmortems, live December 2026 Steam telemetry, and six oEmbed HTTP-200 verified YouTube walkthroughs capturing the opening Sanctum Sanctorum assault, the Hunter's resurrection, Venom encounters, Abbey daily loops, and the complete main story arc:

| Source / Video | Creator / Outlet | Format & Verified Focus |
| :--- | :--- | :--- |
| [Walkthrough Gameplay Part 1 — INTRO (FULL GAME)](https://www.youtube.com/watch?v=GSp7syw_gFg) | theRadBrad | Opening cutscene, Sanctum Sanctorum tutorial with Doctor Strange, Iron Man, Captain Marvel & Scarlet Witch, resurrection of The Hunter |
| [Gameplay Walkthrough 1 — NEW MARVEL HERO](https://www.youtube.com/watch?v=NdOkarEE12c) | GameRiot | Early-campaign card economy onboarding, Heroism loops, environmental props, initial Abbey tour |
| [Gameplay Walkthrough 3 — SOMEONE IS WATCHING](https://www.youtube.com/watch?v=99z_yThGFWc) | GameRiot | Early-mid Act I progression, Spider-Man/Venom buildup, Forge/Gamma Coil upgrades, Hangouts |
| [PS5 Full Game Walkthrough — Part 1 The Awakening (4K 60FPS)](https://www.youtube.com/watch?v=7_uVFA0bn8w) | CJR Gaming | Console dual-stick/gamepad ergonomics, full *The Awakening* sequence, UI legibility on 4K TV |
| [Full Game Walkthrough PC (2024) No Commentary \[Complete Story\]](https://www.youtube.com/watch?v=CjQpIw06KhY) | LetThereBeGames | Uncut PC end-to-end story campaign through Act III / Darkhold finale and Doctor Doom stinger |
| [Gameplay Walkthrough PART 1 \[No Commentary\] 4K 60FPS](https://www.youtube.com/watch?v=wQqmqEMz_nc) | AristoCraft | Clean HUD read of opening combat animations, card previews, and knockback trajectory arcs |
| [Super-heroic turn-based combat and card tactics explained](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/) | Joe Weinhoffer (PlayStation Blog, 2022) | Primary design rationale for ditching `%` hit chances, cover, and grids in favor of card-draw RNG |
| [4 ways Deadpool brings his fourth-wall breaking antics](https://blog.playstation.com/2023/01/25/4-ways-deadpool-brings-his-fourth-wall-breaking-antics-to-marvels-midnight-suns/) | PlayStation Blog (2023) | DLC structure, Forge research additions (*Effort Maximizer*), Friendship progression |
| [Marvel's Midnight Suns guide: Top 12 coolest things](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign) | Jason Rodriguez (Epic Games Store, 2024) | Card upgrading/modding, Light/Dark alignment rewards, Abbey mysteries (Standing Stones, Tarot, Bell Tower) |
| [Midnight Suns Gameplay — New Turn-Based RPG/TCG](https://fextralife.com/midnight-suns-gameplay-new-turn-based-rpg-tcg/) | Fextralife (2022) | 4-hour Firaxis HQ preview detailing Jake Solomon's explicit *"definitely not XCOM"* framing |
| [Marvel's Midnight Suns — Switch canceled ahead of last-gen release](https://www.gamedeveloper.com/business/-i-midnight-suns-i-nintendo-switch-version-killed-ahead-of-last-gen-release) | Game Developer (2023) | Commercial context around May 2023 Switch cancellation and Zelnick's long-tail thesis |
| [Midnight Suns Steam Stats — Video Game Insights](https://app.sensortower.com/vgi/game/marvel-s-midnight-suns) | Sensor Tower / VGI (2026) | Lifetime Steam unit, revenue, playtime, and audience-overlap telemetry |

Additional retrospective context was pulled from Firaxis's *Wikipedia* entry (synthesizing interviews with Jake Solomon in *PC Gamer* 2024 and *Game Developer* 2024 on why deck-building complicated positioning), live Steam Store pricing and reviews as of December 29, 2026, and *Turn Based Lovers*' November 2026 coverage of Firaxis's subsequent restructuring history.

---

## 3. Macro-Structure, Campaign / Strategic-Tactical Topology & Mermaid Diagram

*Marvel's Midnight Suns* bifurcates every single in-game day into two sharply contrasting genres stitched together around a central 3D sanctuary (**The Abbey**):

1. **Morning Prep Phase (Third-Person RPG / Base Builder):** Wake up in the Hunter's quarters; listen for the **Chapel Bell** (signaling a legendary chest); pet Ebony the cat and Charlie the hellhound; open **Gamma Coils** at **The Forge** (analyzing mission rewards into randomized card choices, upgrading research level via artifacts); craft consumables at the workbench; run a **Sparring** session or upgrade/mod cards in **The Yard**; dispatch benched heroes on offscreen **Hero Ops** via the **C.E.N.T.R.A.L.** workstation; optionally practice heroes in the **T.H.R.E.A.T. Room**; then select **one** mission from the **Mirror Table** (either a story-advancing mission or a repeatable *General Mission* that farms Gloss, Essence, Blueprints, or Artifacts).
2. **Tactical Mission Phase (Gridless Card-Tactics Arena):** Deploy a **3-hero squad** (most story missions lock The Hunter plus 1–2 scripted heroes; general missions lock 1 random hero and leave 2 slots open—though friendship XP incentives heavily pressure players into always bringing The Hunter). Clear wave-based or boss-anchored arenas.
3. **Evening Social & Exploration Phase (Life Sim / Mystery Grounds):** Return at dusk. Optionally hold one **Hangout** (activity + gift + dialogue choice aligned to Light/Dark/hero preference) or attend a rotating **Club Meeting** (*Emo Kids*, *Blade's Book Club*, *Shop Class*), then roam the surrounding **Abbey Grounds** using unlocked **Words of Power** (*Open*, *Reveal*, *Purify*, *Break*) to solve elemental-rod, Moon Seal, and Standing Stones puzzles, gather moon-phase reagents, and claim Tarot cards and Havens ([Epic Games Store, 2024](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).

Critically, unlike *XCOM 2*'s Avatar Project doom clock, *Midnight Suns* applies **zero strategic fail-state timer**. Players can grind *General Missions* indefinitely between story beats, completely neutralizing macro urgency in favor of leisurely character-deck optimization and relationship completionism—a deliberate tonal shift that pleased comic fans while flattening the strategic tension core *XCOM* veterans expected.

```mermaid
flowchart TD
    A["Morning at The Abbey (Third-Person Hub)"] --> B["Forge: Open Gamma Coils & Research Artifacts"]
    A --> C["Yard: Combine Card Upgrades, Reroll Mods & Spar"]
    A --> D["CENTRAL: Dispatch Benched Heroes to Hero Ops"]
    B --> E["Mirror Table: Choose 1 Mission"]
    C --> E
    D --> E
    E --> F{"Mission Type"}
    F -- "Main Story / DLC Arc" --> G["3-Hero Tactical Combat (Fixed Arena & Boss)"]
    F -- "General Mission" --> H["3-Hero Tactical Combat (Repeatable Loot Loop)"]
    G --> I["Victory Rewards: Coils, Essence, Intel & Artifacts"]
    H --> I
    I --> J["Evening at The Abbey: 1 Hangout or Club Meeting"]
    J --> K["Optional Grounds Exploration (Words of Power & Tarot)"]
    K --> L["Sleep: Advance Day & Moon Phase"]
    L --> A
```

Beneath the day/night loop runs a classic three-part narrative structure (**Act I: Assembly & Venom/Sanctum Crisis**, **Act II: Recruiting Avengers & Destroying the Parchment**, **Act III: Tomb of Lilith, Fallen Hulk & the Darkhold Finale**), flanked by four optional 3-mission DLC side arcs (*Deadpool*, *Venom*, *Morbius*, *Storm*) that unlock a bonus team-up showdown against Dracula once all four are completed ([Epic Games Store, 2024](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).

---

## 4. Spatial Battlefield Atlas, Grid/Cover Grammar & Readability Analysis

Firaxis's most radical spatial departure from its own 2012–2017 lineage was **abolishing the tactical grid, flank angles, elevation modifiers, and cover shields entirely**. After early prototyping with HeroClix figures on paper hex/square maps, Jake Solomon and lead designer Joe Weinhoffer concluded that Iron Man ducking behind a wooden crate to shoot at `65%` odds fundamentally violated the superhero fantasy ([PlayStation Blog, 2022](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)).

In its place sits a **continuous, circular-to-rectangular 3D arena** governed by three spatial grammars:

1. **Vector Knockback & Collision Physics:** Because units occupy continuous coordinates with circular footprints (clearly visible as dashed rings in `midnight_suns_02.jpg`), positional play revolves around **lining up knockback vectors**. Selecting a knockback card lets the player scrub the angle around an enemy until the dashed collision trajectory intersects:
   - Another enemy (dealing collision damage to both—and triggering bonus effects);
   - A friendly hero (triggering a free ally assist hit if within range);
   - A solid boundary wall, rock pillar, crate, or parked car (high bonus damage);
   - An explosive barrel, electrical box, or **Magik's Limbo drop portal** (bonus AoE detonation or instant KO fall chance!).
2. **Interactive Environmental Props (Heroism Sinks):** Every arena seeds yellow-outlined destructible objects—wooden pallets, light poles, newspaper stacks, fuel drums, subway pillars, tombstones, electrical generators, and boulders. Spending `1–3` Heroism lets any hero throw, kick, or detonate a prop **without consuming a Card Play** ([PlayStation Blog, 2022](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)). Because prop damage scales smoothly and triggers chain explosions, the arena itself functions as an extra deck of free spatial actions.
3. **Zero-Cost Automatic Approach vs. 1 Free Reposition (`MOVE`):** Playing any Attack or Skill card causes the hero to sprint, leap, or fly automatically into attack range—eliminating tedious path-blocking bugs and making gamepad play effortless. Each turn grants **1 free manual `MOVE`** (shown bottom-right next to `CARD PLAYS` and `REDRAWS`) specifically used to adjust a hero's angle for a knockback bank shot, escape a telegraphed Hydra AoE circle, or push an object with a *shove* upgrade (unlocked via Abbey Yard research!).

**Readability Audit:** Spatial clarity inside combat is **exceptional**. Threat silhouettes, yellow interactable outlines, orange knockback paths, glowing target reticles, and floating red **enemy-intent target icons** (showing which hero each enemy plans to attack, and marking Hydra *Reinforcement* or *Objective* carriers) communicate state instantaneously. The primary readability friction surfaces in **card-hand overlap** and **small card-body typography on living-room TVs**, as well as occasional clutter when 10–14 wave enemies pack tight urban corners. Meanwhile, the **Abbey Grounds** suffer from the opposite problem: invisible waist-height collision walls where a superhero who leaps 50 feet in combat cannot step over a six-inch mossy curb.

---

## 5. Squad Roster, Classes/Loadouts & Enemy AI Behavior Ledger

The base game delivers **13 playable heroes** plus **4 DLC Season Pass heroes** (17 total), each carrying a fixed signature passive (unlocked/upgraded via Friendship tiers) and a customizable **8-card deck** chosen from ~10–12 hero-specific abilities (except The Hunter, who draws from **40+ abilities** across Light, Dark, and Power trees plus passive Collar bonuses) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).

| Hero | Source | Archetype / Role | Signature Spatial / Action-Economy Mechanic |
| :--- | :--- | :--- | :--- |
| **The Hunter** | Base | Modular Hybrid / Flex Carry | Light (support/Heroism gen), Dark (high burst/self-cost), Power (balanced); 200-pt alignment unlocks outfits & legendaries |
| **Iron Man** | Base | Redraw Scaler / AoE Nuker | Cards empower when expending **Redraws** (*Precision* / *Air Superiority* sweeps whole arenas) |
| **Doctor Strange** | Base | Hand/Buff Engine / Heroism Bank | *Blessing of the Vishanti* (+offense to whole hand), *Agamotto's Gaze* (draws last 2 Attack cards), *Enhanced* Heroism sinks |
| **Captain Marvel** | Base | Bruiser Tank / Binary Burst | Builds **Binary** meter via plays (`3` cards) to double offense; *Taunt* + *Block* generation (*Knee Strike*) |
| **Captain America** | Base | Pure Shield Tank | Stacks **Block** and team-wide Taunts; directional shield waves absorb boss focus fire |
| **Magik** | Base | Spatial Manipulation Queen | **Limbo Portals** redirect knockback vectors anywhere on map; *Banish* & floor *Drops* create instant-KO traps |
| **Blade** | Base | Single-Target Bleed Finisher | Chains **Bleed** stacks and lifesteal; thrives on multi-hit Quick cards and *Make 'em Bleed* buffs |
| **Nico Minoru** | Base | Roulette Support / Curse | **Roulette** random modifiers on cards; zero-cost *Double Up* and *Empower* Heroism-waiver spikes |
| **Ghost Rider** | Base | High-Risk Hellfire DPS | Sacrifices own HP for massive damage; creates Hell **Drop** portals to swallow knocked-back foes |
| **Spider-Man** | Base | Environmental Opportunist | Free/discounted **Environment Attacks** and chain Quick strikes; thrives in dense street arenas |
| **Wolverine** | Base | Taunt / Regenerating Berserker | Redrawing his cards triggers **Healing Factor**; multi-target *Chain* attacks with Taunt |
| **Scarlet Witch** | Base | AoE Chaos Debuffer | *Marked* / *Hex* radius explosions; *No More* suicidal ultimate for scripted/desperate wipes |
| **Hulk** | Base (Late Act III) | Rage Colossus | Scales *Rage* from incoming hits; *Worldbreaker* shatters the entire arena with knockback |
| **Deadpool** | DLC 1 (Jan 2023) | Momentum Stacker | *En Fuego* scales damage on un-damaged kills; introduces *Effort Maximizer* combat item |
| **Venom** | DLC 2 (Feb 2023) | Ravenous Finisher | Starts every battle with **Ravenous** stacks empowering high-burst devour chains |
| **Morbius** | DLC 3 (Mar 2023) | Bloodlust Bleed Striker | Pairs *Bleed* application with *Bloodlust* armor/damage ramp and Charm control |
| **Storm** | DLC 4 (May 2023) | Delayed-Turn Weather Nuker | *Next Turn* charged cards gain massive power/AoE bonuses simply by staying in hand |

**Enemy AI & Archetype Design:** Enemies fall into four broad families—**Hydra Soldiers**, **Lilith's Fallen/Nest Demons (Lilin)**, **Vampyres** (DLC), and **Named Supervillains** (Venom, Sabretooth, Crossbones, Fallen Scarlet Witch, Fallen Hulk, Dracula, Lilith). Rather than clever flanking AI, Firaxis uses **telegraphed pressure roles**:
- **Minions (1-HP fodder):** Exist specifically to feed **Quick** card refunds and knockback bowling chains. Ignoring them compounds chip damage; harvesting them funds Heroism.
- **Protectors / Shieldbearers:** Guard mission objectives or cast protective shields/taunts; breaking their block requires hard knockback or single-target burst.
- **Hydra Marksmen / Snipers:** Channel a lethal two-turn aimed shot while cloaked—a textbook priority-interrupt check ([TV Tropes / Wiki Mechanics, 2022–2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarvelsMidnightSuns)).
- **Nest Mothers / Splitting Lilin:** Spawn escalating reinforcements every turn if unkilled, punishing overly defensive play.
- **Bosses (multi-bar HP + *Frenzy*):** Named villains carry a reaction bar that triggers mid-player-turn counter-actions after a set number of card plays, forcing players to sequence burst chains around boss interruptions rather than effortlessly locking them down.

Critics rightly flagged **enemy-variety fatigue** across the 50–70 hour campaign: despite flashy Marvel bosses, players spend dozens of hours clearing functionally similar Hydra troopers, officers, and hounds inside boxy arenas ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).

---

## 6. Tactical Combat, Action-Economy & Encounter Taxonomy (Quantitative Breakdown)

*Midnight Suns* replaced *XCOM*'s "2 actions per soldier + `%` hit chance" loop with an extraordinarily tight, deterministic **card-play puzzle economy**. Firaxis inverted the location of randomness: instead of **predictable options with random outcomes** (*XCOM*'s 85% miss), *Midnight Suns* serves **random options with 100% deterministic outcomes** ([PlayStation Blog, 2022](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)).

| Economy Lever | Per-Turn Baseline | Refund / Bypass Mechanics | Strategic Tension |
| :--- | :---: | :--- | :--- |
| **Deck Size** | **24 cards** (3 heroes × 8) | Exhaust cards thin deck mid-fight; card-draw Skills replenish hand (`6` cards start/turn) | Tight 8-card hero caps prevent deck bloat and reward *Quick*/*Free* compression |
| **Card Plays** | **3** (shared team-wide) | **Quick** refunds +1 play on KO; **Free** costs 0 plays; *Marked* enemy refund | Turns a 3-play baseline into explosive **6–10 action combo turns** via smart sequencing |
| **Redraws** | **2** (shared team-wide) | Upgraded *Redraw* Abbey perks & hero skills grant extras; Iron Man scales damage per redraw | Safety valve guaranteeing drawn hands always offer playable Heroism-cost options |
| **Heroism** | Starts 0–1 (generated by Attack/Skill cards; max 10) | **Light Hunter** / **Strange** / **Iron Man** cards burst-generate Heroism | Shared pool forces choice between **Heroic ultimates** (`2–4+`) vs **Environment Props** (`1–3`) |
| **Manual Move** | **1** (plus automatic card run-ups) | Research upgrade unlocks **Shove** on Move (free knockback collision/KO!) | Positioning stays meaningful without bogging turns down in tile-by-tile walks |
| **Combat Items** | Up to **4 slots/mission** (single-use) | Forge crafting (*Effort Maximizer*, *Utility Belt*, *Overdrive Serum*) | Emergency burst multipliers for *Ultimate III* boss melts or 3-star clears |
| **Revives** | **2** base (Normal) | Difficulty lowers revives; downed hero cards clog hand until revived or KO ends | Replaces permadeath (incompatible with Marvel IP) with hand-pollution penalty! |

**Action-Compression Math:** The defining skill ceiling of *Midnight Suns* is maximizing **effective damage per Card Play (`eDPP`)**. A naive player spends 3 plays on 3 generic Attacks (`3` actions/turn). An expert player chains:

$$\text{Effective Actions} = 3_{\text{base}} + N_{\text{Quick KOs}} + N_{\text{Marked KOs}} + N_{\text{Free cards}} + N_{\text{Env. Props}}$$

Rolling the **`Free`** or **`Quick`** random mod on upgraded cards inside The Yard (e.g., `Free` *Blessing of the Vishanti* + `Quick` knockback sweeping a minion into an explosive barrel) effectively doubles or triples turn output ([Epic Games Store, 2024](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign)). This makes the game's late-game **card-modding economy** feel wildly gratifying—even as its randomized reroll slot machine introduces Abbey grind.

**Encounter Taxonomy:** Missions rotate across six core templates: *Defeat All Enemies* (wave clear), *Destroy Hydra Helicopter/Supply Truck* (HP-check extraction race), *Protect/Interrogate Target* (escort/capture VIP), *Close Portal / Destroy Nest* (objective focus under infinite spawns), *Capture Relic / Recover Agent* (card-play carrier tax), and *Boss Showdown* (multi-phase villain + reinforcements). Nearly all missions scale across **8 difficulty levels** (*Story*, *Normal*, *Heroic I–III*, *Ultimate I–III*), tweaking enemy HP/offense, turn-rating cutoffs, revives, and gloss multipliers rather than adding new enemy AI routines.

---

## 7. Walkthrough-Grounded Mission-by-Mission / Signature-Encounter Forensics

Drawing from verified walkthrough coverage (`GSp7syw_gFg`, `7_uVFA0bn8w`, `CjQpIw06KhY`, `99z_yThGFWc`) and campaign documentation:

1. **Prologue — *The Sanctum Sanctorum Defense*:** Opens mid-crisis as Hydra scientist Doctor Faustus resurrects Lilith and Earth's magic destabilizes beneath the approaching Midnight Sun. Players command **Doctor Strange, Iron Man, Captain Marvel, and Scarlet Witch** through a crisp 1-room tutorial introducing `Attack`, `Skill`, `Heroic`, and **automatic approach animations**—while subtly staging Wanda as a doomed anchor maintaining the mystic shield. The game then pivots immediately to The Abbey to resurrect **The Hunter** (whose cursed neck collar erupts in dark energy until Nico Minoru stabilizes the ritual), instantly establishing the tone: *Saturday-morning cartoon earnestness fused with occult stakes* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).
2. **Early Act I — *Venom at the Sanctum*:** The Hunter, Strange, and Blade return to retrieve Wanda only to find a **demonic, Lilith-enthralled Venom** shattering Strange's wards. Mechanically, this encounter serves as the first harsh wake-up call against *pure DPS tunnel vision*: Venom resists casual chip damage, triggers fierce counter-strikes, and eventually overpowers the trio until **Spider-Man** intervenes—turning a museum speaker system into an acoustic feedback trap (webbing a mic to speakers) to drive the symbiote back ([TV Tropes / Wiki, 2022–2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarvelsMidnightSuns); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)). That sequence is pure licensed-IP choreography translated into environmental interaction.
3. **Mid-Campaign — *Abbey Mysteries & Hangout Economy*:** Between Act I's capture of Faustus (fatally shot by Crossbones mid-interrogation) and Act II's Sabretooth/Wolverine/Hydra tower arcs, players spend roughly **40–50% of total wall-clock time** inside the Abbey. While **The Standing Stones** puzzle (runic combinations randomized per campaign!) and **Tarot Card hunt** reward exploration with legendary chests and outfits, mandatory post-mission loops (*Forge → Yard → CENTRAL → Hangout → Bed*) create severe pacing whiplash for players itching to chain tactical fights ([Epic Games Store, 2024](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).
4. **Late Act II / Early Act III — *The Witch of Wundagore Mountain*:** Once Bruce Banner transforms into a demonic **Fallen Hulk** using the gamma accelerator, Wanda's storyline peaks in an unforgettable scripted tactical twist: defeating the otherwise-invincible Fallen Hulk requires unleashing Scarlet Witch's suicidal **`No More`** ultimate card—notably infamous after the Venom DLC briefly inverted card-resolution ordering, causing Wanda to KO *before* Hulk and auto-failing the mission until Firaxis patched it ([TV Tropes / Wiki, 2022–2026](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarvelsMidnightSuns)).
5. **Finale — *Tomb of Lilith & the Darkhold*:** The climactic multi-stage finale forces players to bring **multiple heroes across staggered seals**, blending Crossbones mop-up, Chthon-empowered dagger retrieval, and a final confrontation where Lilith reveals she sought to shield her child from Chthon. Destroying The Hunter's protective collar inadvertently lets Chthon possess them; players expel the Elder God while Lilith shatters the Darkhold, consuming them both—before a post-credits stinger reveals **Doctor Doom** sweeping up the cursed tome and sneering *"Amateurs"* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

- **Peak Brilliance — Reinventing Turn-Based Tactics Around Heroic Certainty:** *Midnight Suns* proved that removing grids, cover, and `%` miss chances does **not** have to dumb down tactics—it can **elevate** them. By shifting variance exclusively to the *draw step* while keeping damage, knockback angles, environmental collisions, and enemy intent 100% honest, every turn plays like an exhilarating comic-book choreography puzzle. The *Quick / Free / Shove / Knockback* engine remains one of the single most tactile, replayable turn-based combat systems ever built at AAA scale.
- **Worst Friction Point — Audience Mismatch, Mandatory Abbey Pacing & Misleading Positioning:** Commercially and structurally, *Midnight Suns* committed three compounding sins. First, **mandatory Abbey chores** diluted combat cadence: critics like Kevin Nguyen (*The Verge*) and Dan Stapleton (*IGN*) lambasted its non-combat dialogue and repetitive gift/hangout checklists as *"a slog"* and *"self-insertion fan fiction"* ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)). Second, **card-game optics alienated both halves of the Venn diagram**: mainstream Marvel action fans bounced off turn-based cards, while core *XCOM* fans recoiled at *"no cover, no grid, no permadeath, friendship sim"* at **\$59.99** (plus a **\$49.99** Season Pass / **\$99.99** Legendary Edition) right in a crowded December 2022 holiday window. Third, **stiff mid-gen facial capture** clashed painfully with 65,000 voiced lines of close-up dialogue, magnifying the uncanny valley against Sony's *Spider-Man* benchmark.

---

## 9. Visual & Tactical UI Evidence

All three local captures were visually inspected pixel-by-pixel prior to captioning; note that `midnight_suns_01.jpg` and `midnight_suns_03.jpg` are official promotional stills (`© 2022 MARVEL` and `© 2021 MARVEL`), while `midnight_suns_02.jpg` captures live tactical combat HUD.

![Magik performing a cinematic Soulsword knockback blast on a Hydra armored soldier](../screenshots/midnight_suns_01.jpg)
*Figure 17.1: Official 2022 tactical-action still showcasing Magik's anime-inspired cinematic framing (`© 2022 MARVEL` watermark, bottom-right). Magik lunges left-to-right holding her blue Soulsword drawn back, detonating a blazing cyan circular shockwave against an armored Hydra trooper's visor and red-lit pauldron inside a dim scaffolding-lined alley. The camera abandons isometric detachment during attack execution—echoing Dragon Ball FighterZ and comic splash panels—at the cost of longer per-card animation runtimes.*

![Daylight New York Bleeker Street intersection combat with Captain Marvel Knee Strike selected](../screenshots/midnight_suns_02.jpg)
*Figure 17.2: Live daylight intersection battle on Bleeker Street (`BLEEKER ST` sign upper-right, ambulance `580`, police car, wooden pallet destructible prop left). Iron Man, Captain Marvel (`87/87` HP, `BINARY` bar), and Magik face six-plus Hydra enemies encircled by crisp ground threat rings and overhead intent markers. Selecting Captain Marvel's `Knee Strike` Attack card (`8` dmg, `Taunt`, `Block` equal to damage, `+1` Heroism) displays an orange target reticle and continuous knockback trajectory with zero grid tiles or `%` hit odds; flanking cards `Surgical Str...` and `Photon Beam` gray out with `NOT ENOUGH HEROISM`. Bottom-right summarizes the entire shared economy at a glance: `3 CARD PLAYS`, `2 REDRAWS`, `1 MOVES`, `0 HEROISM`, `END TURN`.*

![Close-up promotional reveal portrait of The Hunter with glowing eyes](../screenshots/midnight_suns_03.jpg)
*Figure 17.3: Early 2021 reveal-era promotional portrait of The Hunter (female variant, `© 2021 MARVEL` watermark bottom-right) framed by dark braided hair, glowing white eyes, purple shoulder rim-light, and golden-green mystic smoke. While the custom protagonist gave players a blank-slate avatar for Abbey dialogues and Light/Dark alignment builds, critics were divided on centering a marquee Marvel ensemble around an original character whose stiff facial animation struggled under 65,000 lines of close-up dialogue.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Practice | Verdict | Concrete Rationale for Modern Tactics PMs |
| :--- | :---: | :--- |
| **Card-Draw Variance + 100% Deterministic Resolution** | **Adopt Today** | Eliminates the `#1` frustration point (*"missed a 95% shot"*) while preserving fresh turn-to-turn improvising. Combine with *Quick*/*Free* refunds for explosive combo agency. |
| **Gridless Continuous Knockback + Cheap Environmental Props** | **Adopt Today** | Delivers *Into the Breach*-style bowling satisfaction in 3D AAA/AA arenas while simplifying gamepad targeting and deleting cover-line bugs. |
| **Explicit Enemy-Intent Icons + Small 8-Card Character Decks** | **Adopt Today** | Compact per-unit decks keep buildcrafting legible and dramatically speed up balance QA compared to 40-skill RPG trees. |
| **Mandatory 30–40 Minute Social Hub Chores Between Missions** | **Retire / Modernize** | Make life-sim hangouts **optional or menu-fast** (one-click fast-travel tabs, skip-animation toggle, zero forced walking across curbs to fetch chests). Players churn when blocked from the core combat loop. |
| **\$60 Base + \$50 Season Pass + Cosmetic Cash Shop on an Unproven Hybrid Pitch** | **Retire / Modernize** | Hybrid tactics-deckbuilders face massive discovery friction against mainstream IP expectations. Price modestly or ship **free playable demos** (see *Tactical Breach Wizards* in Case Study 19) to prove the card loop hands-on before purchase! |
| **AAA Licensed Royalties + 65K Voiced Lines for Turn-Based Tactics** | **Retire / Modernize** | Steam's core tactics market rewards tight \$20–\$40 replayability with lean teams, not 5-year Hollywood voice budgets. Unless your license matches *Baldur's Gate 3* mass-RPG crossover, reserve dialogue costs for compact, crisp banter. |

---

## 11. References & Primary Sources

1. Firaxis Games / 2K. (2022–2026). *Marvel's Midnight Suns* — Steam Store Page (pricing, reviews, editions). [https://store.steampowered.com/app/368260/Marvels_Midnight_Suns/](https://store.steampowered.com/app/368260/Marvels_Midnight_Suns/)
2. SteamDB. (2026). *Marvel's Midnight Suns Steam Charts & Review Breakdown (App 368260)*. [https://steamdb.info/app/368260/charts/](https://steamdb.info/app/368260/charts/)
3. Wikipedia. (2026). *Marvel's Midnight Suns* (development, release dates, DLC, reception, sales synthesis). [https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns](https://en.wikipedia.org/wiki/Marvel%27s_Midnight_Suns)
4. Weinhoffer, J. (2022, October 26). *Marvel's Midnight Suns: Super-heroic turn-based combat and card tactics explained*. PlayStation Blog. [https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/](https://blog.playstation.com/2022/10/26/marvels-midnight-suns-super-heroic-turn-based-combat-and-card-tactics-explained/)
5. PlayStation Blog. (2023, January 25). *4 ways Deadpool brings his fourth-wall breaking antics to Marvel's Midnight Suns*. [https://blog.playstation.com/2023/01/25/4-ways-deadpool-brings-his-fourth-wall-breaking-antics-to-marvels-midnight-suns/](https://blog.playstation.com/2023/01/25/4-ways-deadpool-brings-his-fourth-wall-breaking-antics-to-marvels-midnight-suns/)
6. Rodriguez, J. (2024, June 6). *Marvel's Midnight Suns guide: The top 12 coolest things to do in the campaign*. Epic Games Store. [https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign](https://store.epicgames.com/news/marvel-s-midnight-suns-guide-the-top-12-coolest-things-to-do-in-the-campaign)
7. Game Developer. (2023, May). *Midnight Suns' Nintendo Switch version killed ahead of last-gen release*. [https://www.gamedeveloper.com/business/-i-midnight-suns-i-nintendo-switch-version-killed-ahead-of-last-gen-release](https://www.gamedeveloper.com/business/-i-midnight-suns-i-nintendo-switch-version-killed-ahead-of-last-gen-release)
8. Push Square / Barker, S. (2023, February 6). *Social Strategy Marvel's Midnight Suns Was a Critical Darling But Commercial Flop* (citing Strauss Zelnick / Bloomberg). [https://www.pushsquare.com/news/2023/02/social-strategy-marvels-midnight-suns-was-a-critical-darling-but-commercial-flop](https://www.pushsquare.com/news/2023/02/social-strategy-marvels-midnight-suns-was-a-critical-darling-but-commercial-flop)
9. Video Game Insights / Sensor Tower. (2026). *Marvel's Midnight Suns — Steam Stats*. [https://app.sensortower.com/vgi/game/marvel-s-midnight-suns](https://app.sensortower.com/vgi/game/marvel-s-midnight-suns)
10. Gamalytic. (2026). *Comparable AAA Superhero Steam Stats Reference Table* (Gotham Knights / Midnight Suns comparative snapshot). [https://gamalytic.com/game/1496790](https://gamalytic.com/game/1496790)
11. Fextralife. (2022, June 9). *Marvel's Midnight Suns Gameplay — New Turn-Based RPG/TCG (4-Hour Firaxis HQ Preview)*. [https://fextralife.com/midnight-suns-gameplay-new-turn-based-rpg-tcg/](https://fextralife.com/midnight-suns-gameplay-new-turn-based-rpg-tcg/)
12. Rock Paper Shotgun. (2023, May 3). *X-Men leader Storm zaps into Marvel's Midnight Suns next week*. [https://www.rockpapershotgun.com/x-men-leader-storm-zaps-into-marvels-midnight-suns-next-week](https://www.rockpapershotgun.com/x-men-leader-storm-zaps-into-marvels-midnight-suns-next-week)
13. PC Gamer. (2023, July 26). *Industry Layoffs Roundup (noting ~30 Firaxis redundancies following Midnight Suns)*. [https://www.pcgamer.com/cyberpunk-and-witcher-developer-announces-its-cutting-roughly-9-of-its-staff-over-the-next-7-months/](https://www.pcgamer.com/cyberpunk-and-witcher-developer-announces-its-cutting-roughly-9-of-its-staff-over-the-next-7-months/)
14. Turn Based Lovers. (2026, November 22). *XCOM 3 Is in the Works, but Firaxis Reportedly Cuts a Third of Its Staff*. [https://turnbasedlovers.com/news/xcom-3-is-in-the-works-but-firaxis-reportedly-cuts-a-third-of-its-staff/](https://turnbasedlovers.com/news/xcom-3-is-in-the-works-but-firaxis-reportedly-cuts-a-third-of-its-staff/)
15. TV Tropes. (2022–2026). *Video Game / Marvel's Midnight Suns* (mission mechanics, Venom speaker tactic, *No More* bug note). [https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarvelsMidnightSuns](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarvelsMidnightSuns)
16. theRadBrad. (2022). *MARVEL'S MIDNIGHT SUNS Walkthrough Gameplay Part 1 — INTRO (FULL GAME)*. YouTube. [https://www.youtube.com/watch?v=GSp7syw_gFg](https://www.youtube.com/watch?v=GSp7syw_gFg)
17. GameRiot. (2022). *Marvel's Midnight Suns Gameplay Walkthrough 1 — NEW MARVEL HERO*. YouTube. [https://www.youtube.com/watch?v=NdOkarEE12c](https://www.youtube.com/watch?v=NdOkarEE12c)
18. GameRiot. (2022). *Marvel's Midnight Suns Gameplay Walkthrough 3 — SOMEONE IS WATCHING*. YouTube. [https://www.youtube.com/watch?v=99z_yThGFWc](https://www.youtube.com/watch?v=99z_yThGFWc)
19. CJR Gaming. (2022). *Marvel's Midnight Suns PS5 Full Game Walkthrough — Part 1 The Awakening (4K 60FPS)*. YouTube. [https://www.youtube.com/watch?v=7_uVFA0bn8w](https://www.youtube.com/watch?v=7_uVFA0bn8w)
20. LetThereBeGames. (2024). *MARVEL'S MIDNIGHT SUNS — FULL GAME WALKTHROUGH PC (2024) No Commentary \[Complete Story\]*. YouTube. [https://www.youtube.com/watch?v=CjQpIw06KhY](https://www.youtube.com/watch?v=CjQpIw06KhY)
21. AristoCraft. (2022). *Marvel's Midnight Suns — Gameplay Walkthrough PART 1 \[No Commentary\] 4K 60FPS*. YouTube. [https://www.youtube.com/watch?v=wQqmqEMz_nc](https://www.youtube.com/watch?v=wQqmqEMz_nc)

[← Topic Index](../README.md) | [← Previous](./19_triangle_strategy.md) | [Next →](./21_jagged_alliance_3.md)
