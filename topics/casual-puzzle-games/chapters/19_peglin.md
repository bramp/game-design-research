[← Topic Index](../README.md) | [← Previous](./18_suika_game.md) | [Next →](./20_juice_game_feel_and_audiovisual_reward_architecture.md)

# Case Study 16: Peglin (2022 Early Access / 2024 1.0)

> **Thesis Statement:** *Peglin* proved that grafting *Slay the Spire*'s branching-node deckbuilding, relic synergies, and 20-tier ascension ladder onto *Peggle*'s tactile pegboard could sell **400,000+ Early Access copies** for a four-person Canadian indie studio—while exposing the sharpest design tension of Era 4 hybrid puzzles: **when stochastic ball physics override calculated deck strategy, players debate whether agency or chaos owns the run.**

---

## 1. Metadata & Critical Dossier

| Attribute | Verified Record |
| :--- | :--- |
| **Title** | *Peglin* (subtitle: *A Pachinko Roguelike*; early 48-hour prototype titled *Goblin Drop*) |
| **Developer / Publishers** | **Red Nexus Games Inc.** (Canada, founded 2015 by Dylan Gedig; 4-person core EA team: 2 devs, 1 artist, 1 composer) · Co-published with **IndieArk** & **BlitWorks Games** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin); [Peglin Wiki, 2026](https://peglin.fandom.com/wiki/Peglin_(Game))) |
| **Release Timeline** | Demo: May 20, 2020 · **Steam Early Access:** April 25, 2022 · **iOS & Android EA:** April 11, 2023 (triggered in part by an unauthorized mobile clone takedown) · **1.0 & Timed Switch Console Launch:** August 27, 2024 (Nintendo Indie World Showcase) · **PS4/PS5/Xbox One/Xbox Series X\|S:** May 1, 2025 · **Version 2.0 (Act 4 update):** March 16, 2026 ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin); [Deku Deals, 2026](https://www.dekudeals.com/items/peglin); [PC Gamer, 2026](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/)) |
| **Platforms & Input** | Windows/PC, Nintendo Switch, PS4/PS5, Xbox One/X\|S, iOS & Android · Aim/angle via mouse, analog stick, or touch drag + click/release; `F` fast-forward (`×1.5`) speed control ([Steam, 2026](https://store.steampowered.com/app/1296610/Peglin/)) |
| **Business Model** | **PC / Console:** Premium **\$19.99 USD** MSRP · **Mobile (iOS/Android):** Free-to-try demo + single **\$9.99 USD Full Game Unlock** IAP (zero ads, zero stamina/gacha) ([Deku Deals, 2026](https://www.dekudeals.com/items/peglin); [Apple App Store, 2026](https://apps.apple.com/us/app/peglin/id6446336622)) |
| **Critical & Player Reception** | **Metacritic:** 76/100 critic, 6.7 user (Switch listing via [Deku Deals, 2026](https://www.dekudeals.com/items/peglin)) · *TouchArcade* EA: **4.5/5** · **2022 Taipei Game Show:** Best Design winner ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin)) · **Steam:** **Very Positive (88% of 10,291 English reviews; 77% recent)** as of Dec 2026 ([Steam, 2026](https://store.steampowered.com/app/1296610/Peglin/)) · **App Store (CA listing):** 4.2/5 ([App Store, 2026](https://apps.apple.com/ca/app/peglin/id6446336622)) |
| **Commercial Performance** | **400,000 copies sold** during its first year in Steam Early Access (*Reported / Disclosed*, [Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin)) · **Illustrative Gross Estimate:** 400K EA copies × ~\$15–\$20 blended pre-cut MSRP ≈ **\$6M–\$8M gross** before discounts, regional PPP, mobile unlocks, and 1.0/console tail (*Illustrative Model*) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

All class mechanics, Cruciball levels, orb texts, and post-launch RNG critiques were grounded in oEmbed-verified YouTube Cruciball 20 runs and primary community/press documentation:

| Source Type | Title / Creator | Verified URL / Reference | Primary Analytical Use |
| :--- | :--- | :--- | :--- |
| **High-Ascension Run (oEmbed OK)** | *An absolutely incredible run to contest Cruciball 20 \| Peglin* — FrozenSpark94 | [Watch on YouTube](https://www.youtube.com/watch?v=KrikXgTqSPs) | Optimal orb/relic synergy drafting, late-act Cruciball 20 pacing |
| **Act 4 Win (oEmbed OK)** | *Peglin: Balladin Cruciball 20 Act 4 WIN - Big Fish? No, Bombos* — Munglore | [Watch on YouTube](https://www.youtube.com/watch?v=vjFAQEm3Cv8) | Post-2.0 Act 4 endgame boss survival, Balladin defensive scaling & bombs |
| **Base-Class Failure Study (oEmbed OK)** | *Peglin: Cruciball 20 - Peglin is the Hardest of them all* — Munglore | [Watch on YouTube](https://www.youtube.com/watch?v=P1Zn3ADDlic) | Why vanilla Peglin lags unlockable specialist classes at C20 |
| **Variance Study (oEmbed OK)** | *Peglin: Cruciball 20 - Rough Sledding* — Munglore | [Watch on YouTube](https://www.youtube.com/watch?v=-y1xBYdz-FQ) | Missed crit shots, board-refresh starvation, high-difficulty variance |
| **2.0 Update Coverage** | *Nearly 2 years after hitting 1.0, goblin pachinko roguelike Peglin adds a fourth act* (Rick Lane) | [PC Gamer, 2026](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/) | March 2026 Act 4 addition, secondary non-achievement class unlock tracks |
| **Class & Orb Reference** | *Balladin*, *Roundrel*, *Spinventor* & *All Classes and their Orbs* | [Balladin Wiki](https://peglin.fandom.com/wiki/Balladin) · [Roundrel Wiki](https://peglin.fandom.com/wiki/Roundrel) · [Spinventor Wiki](https://peglin.fandom.com/wiki/Spinventor) · [Steam Orb Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3469658012) | Starting relics, unlock feats, *Ballwark* / *Muscircle* / *Spinfection* / *Assemball* |
| **Cruciball Ledger** | *Peglin All Achievements Guide!* (full C1–C20 table) | [Steam Community Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654) | Exact modifier stack from C1 (*+1 Pebball*) through C20 (*Unique Boss buffs*) |
| **Peg & Player Criticism Audit** | *NamuWiki Peglin* & *Steam Top-Rated Reviews / Discussions* | [NamuWiki](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0) · [Steam Reviews](https://steamcommunity.com/app/1296610/reviews/?browsefilter=toprated) · [2026 Reddit Retrospective](https://www.reddit.com/r/Peglin/comments/1scc9jm/what_did_this_game_do_right_and_what_did_it_do/) | Red Bomb self-damage, Shield peg hits, orb/relic bloat, path-drop RNG debates |

---

## 3. Macro-Structure / Run & Branching Map Topology

*Peglin* transplants *Slay the Spire*'s **3-Act (expanded to 4-Act in March 2026 v2.0)** run blueprint directly onto a pachinko loop ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin); [PC Gamer, 2026](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/)). Runs traverse **Forest (Act 1) → Castle (Act 2) → Mines (Act 3) → Act 4** (*v2.0*, entered via optional single-act challenge items), culminating in **Cruciball 1–20**, a cumulative ascension ladder where each cleared tier stacks a new permanent penalty.

What makes *Peglin*'s macro-map uniquely controversial—and uniquely thematic—is **Post-Battle Navigation**: instead of simply clicking the next node, players **physically drop a navigation orb down a miniature pegboard** toward split-bottom slots marked with Battles, Elites, `?` Narrative Scenarios, Treasure Chests, or **Haglin's Shop** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin)). Mis-bouncing into an unwanted Elite (or incurring *misnavigation damage*, raised to **5 HP** at Cruciball 4) turns even route-planning into a miniature risk-reward toss ([Steam Achievements Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654)).

```mermaid
flowchart TD
    A["Select Goblin Class (Peglin / Balladin / Roundrel / Spinventor) & Cruciball Tier (0-20)"] --> B["Act Map: Forest -> Castle -> Mines -> Act 4 (v2.0)"]
    B --> C["Post-Battle Mini-Pegboard: Drop Orb to Select Next Node"]
    C --> D["Combat Arena (Enemies Above / Pegboard Below)"]
    C --> E["? Narrative Event / Treasure Relic / Haglin's Shop"]
    D --> F["Aim & Fire Active Orb from Satchel (or Discard)"]
    F --> G["Physics Bounce: Hit Normal / Gold / R Refresh / ! Crit / Bomb Pegs"]
    G --> H["Resolve Damage (Normal vs. Crit Multiplier, Piercing, Statuses) & Enemy Advance"]
    H --> I{"All Enemies Dead?"}
    I -->|"No (Deck Empty = Reload Turn!)"| F
    I -->|"Yes"| J["Reward Screen: Buy/Upgrade Orb (Coins), Heal, or Collect Relic"]
    E --> J
    J --> K{"Act Boss Cleared?"}
    K -->|"No"| C
    K -->|"Yes (Heal 50%-100% + Boss Relic)"| B
```

---

## 4. Spatial Pegboard Atlas & Readability Analysis

*Peglin* splits its 16:9 viewport cleanly into **two synchronized narrative halves** (see [Figures 16.1–16.3](#9-visual--ui-evidence)):

- **Top Band (~35% height) — Side-Scrolling Pixel-Art Combat:** The tiny green goblin stands left; incoming monsters march rightward along a flat ground plane (with occasional flying enemies overhead), bearing **crisp integer HP bars**, sword/shield **attack-intent icons**, and white corner-bracket **target reticles** so players immediately know whether a shot targets the frontmost foe or a custom back-row threat (enabled by specific orbs such as *Ball Lightning*).
- **Bottom Band (~65% height) — Physics Pegboard & Exit Chutes:** Framed by thick pixel-brick retaining walls, boards evolve drastically by act:
  - **Forest** leans toward structured rectangular/triangular peg matrices that teach clean bank angles and refresh resets (Figure 16.1).
  - **Castle** introduces defensive **Shield Pegs** (requiring 3 hits to crack into normal pegs) and tighter corridors.
  - **Mines** deploys **curved segmented metallic rail bumpers**, deep domes, and central U-funnels (Figure 16.3) that trap orbs in high-bounce pockets or starve critical chutes if badly aimed.
- **Periphery Telemetry:** Relics stack vertically down the far-left margin (compact icons that scale to 12+ active passives without covering play); active **Orb Scroll** displays level, **Normal / Crit damage icons**, and effect text; directly beside it sits the **queued upcoming-orb column** plus HP, coin count, discard (`0/1` trash), and **`F ×1.5` fast-forward toggle**.

---

## 5. Class, Peg & Orb Roster & Rule Behavior Ledger

Red Nexus Games diversified replayability through **four distinct goblin classes**, originally gated purely behind niche in-run feats (until March 2026's **v2.0** update added an incremental fallback unlock track to curb frustration) ([PC Gamer, 2026](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/)).

| Entity | Unlock / Starting Relic | Core Mechanical Identity | Notable Strategic Synergies |
| :--- | :--- | :--- | :--- |
| **Peglin** *(Base)* | Default class | Balanced generalist drawing across core damage, bomb, and crit pools; starts with 100 HP. | Flexible baseline, though high-C20 vets often find it weakest without synergy specialization ([Munglore, 2026](https://www.youtube.com/watch?v=P1Zn3ADDlic)). |
| **Balladin** *(v0.9.03)* | Legacy feat: end battle with **100+ Ballwark** · Relic: *Balladroit* | Defensive powerhouse stacking **Ballwark** (block/armor) and **Muscircle** (persistent attack buff) ([Balladin Wiki](https://peglin.fandom.com/wiki/Balladin)). | Pairs *Shield Pegs* + *Ballpeen Hammer* / *Fiery Furnace* or *Irresponsiball* / *Best Orbfence* scaling. |
| **Roundrel** *(v0.9.03)* | Legacy feat: inflict **50 Spinfection** · Relic: *Roundreloquence* | High-crit status rogue applying random negative debuffs (*Spinfection*, *Blind*, *Bramble*) on hit ([Roundrel Wiki](https://peglin.fandom.com/wiki/Roundrel)). | *Mask of Sorrow* + piercing status orbs (*Sphear*, *Cauldron Bubball*, *Spinfectious Sting*). |
| **Spinventor** *(v0.9.22)* | Legacy feat: hit **6 slimed pegs** (single shot / bounce chain) · Relic: *Spinventoriginality* | Experimental alchemist rewarding **singleton decks** (+1/+2 dmg on unique orbs), **Slime** peg coatings, and unique **Assemball** crafting ([Spinventor Wiki](https://peglin.fandom.com/wiki/Spinventor)). | *Splatorb* / *Twooze Company* + *A Good Slime* + *Strange Mirror* (*Orboros*). |
| **Normal / Coin Pegs** | Core board fill | Normal pegs add **+base/crit dmg per bounce** and extinguish until refreshed; **Coin pegs** mint gold for orb upgrades, healing, and Haglin's shop. | Gold economy competes directly between **deck upgrades** and **HP sustain**. |
| **Refresh (`R`) & Crit (`!`) Pegs** | Rotating green `R` & yellow `!` pegs | **Refresh (`R`)** respawns *all* popped regular pegs (and bomb-orb bombs, *not* spent static bombs); **Crit (`!`)** turns every remaining board peg **red** and switches shot scaling to the **Crit multiplier** ([NamuWiki](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0)). | **Reload + Refresh** forms the core survivability triangle—without `R` pegs, late boards go barren and damage collapses! |
| **Bomb & Red Bomb Pegs** | Board obstacles / Orb spawns | Standard black bombs explode (hitting **all enemies** cleanly, ignoring ground-line blockers). **Red Bombs** (from Mines onward) deal **150 AoE dmg** at a cost of **2 self-damage** (**5 self-dmg** at C9; **-50 dmg** at C12!) ([NamuWiki](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0); [Steam Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654)). | High-variance equalizer—can erase swarm floors in one bounce *or* accidentally kill low-HP players in Mines. |
| **Shield Pegs** | Castle / Enemy effect | Absorb **3 collisions** before cracking into normal pegs; contribute 0 base damage ([NamuWiki](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0)). | Blocker obstacle turned offensive engine with Balladin relics. |
| **Signature Orbs (Sample)** | Battle rewards & Shops | **Pebball** (vanilla `2/5` at Lvl 1 → `4/13` at Lvl 3) · **Ball Lightning** (`1/7`, zaps 1/2/3 nearby pegs/bounce, column AoE on Crit, ignores shields) · **Bramball** (roots enemy, 2 self-dmg) · **Orbelisk** (scales off *Pebballs/Bouldorbs/Orbelisks* in deck) · **Terriball / Horriball** (0/0 curse bloat at C11/C16) ([Peglin Wiki](https://peglin.fandom.com/wiki/Orbelisk); [Steam Orb Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3469658012)). | Deck bloat is *deadly*: holding junk orbs delays drawing key AoE/targeting shots during reload windows. |

---

## 6. Mechanical, Scoring & Cruciball Taxonomy & Quantitative Breakdown

Unlike pure *Peggle* (where score chases fever multipliers and clearing every orange peg wins), *Peglin* evaluates **damage-per-turn vs. enemy HP + incoming DPS** across a **deck-cycle clock**. When your orb satchel runs dry, you burn a **Reload Turn** (and at **Cruciball 15**, enemies act an *additional* bonus turn during every reload—radically punishing bloated decks!).

```
Turn Damage = (Normal_Base_or_Crit_Base × Peg_Hits_Weighted) + Flat_Buffs(Muscircle/Precision) + AoE_Bomb_Damage
```

Selected **Cruciball Ascension Pressure Points** (exact modifiers from [Steam Achievements Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654)):

| Cruciball Tier | Cumulative Penalty Added | Systemic Impact on Deckbuilding |
| :---: | :--- | :--- |
| **C1** | Start with **+1 Pebball**; all Pebballs lose `-0/-1` crit | Immediate starter dilution and softer early crits. |
| **C3 & C5** | Boards spawn **1 fewer Crit (`!`)** (C3) and **1 fewer Refresh (`R`)** (C5) | Starves *both* spike damage and board resets—forcing `R`/Crit relics & orbs higher in draft priority. |
| **C4** | Navigation mis-bounce deals **5 self-damage** | Turns post-battle map tosses into genuine HP attrition. |
| **C7 & C13** | Post-battle healing cut to **15%** (C7); Boss heal capped at **50%** (C13) | Shifts defense from reactive healing to **Ballwark** / fast kills. |
| **C8 & C18** | Zero starting gold & lower battle gold (C8); higher **Haglin's Shop** prices (C18) | Squeezes the **Upgrade vs. Heal vs. Remove-Junk** trilemma severely. |
| **C9 & C12** | **Red Bombs** deal **5 self-damage** (C9) & **-50 dmg** (standard bombs `-10`, C12) | Curbs blind bomb-spam runs in Mines; demands sustain or precision targeting. |
| **C11 & C16** | Inject unremovable-style **Terriball** (C11) & **`0/0` Horriball** (C16) curses | Directly mirrors *Slay the Spire*'s *Ascender's Bane*—taxes draw reliability. |
| **C15** | **Enemies take an extra turn during every Reload** | Forces tight lean decks and *Round Guard* / reload-mitigating relics. |
| **C20** | **Each boss receives bespoke mechanical buffs** | Final mastery test requiring both synergy construction and clean aiming. |

---

## 7. Walkthrough-Grounded Encounter & Evolution Analysis

Analyzing high-tier runs ([FrozenSpark94](https://www.youtube.com/watch?v=KrikXgTqSPs); [Munglore Act 4 WIN](https://www.youtube.com/watch?v=vjFAQEm3Cv8)) alongside launch-to-2.0 milestones exposes three pivotal dynamics:

1. **The Forest-to-Mines Difficulty Inversion:** In **Forest (Act 1)**, wooden stumps (`200 HP`) and red slimes (`110 HP`, Figure 16.1) march slowly enough that hitting two clustered bombs or a single `!` Crit clears waves cleanly. By **Mines (Act 3)** (Figure 16.3), **curved metallic arcs** funnel careless drops into side troughs while `550 HP` purple crowned slimes and `400 HP` mushrooms stack multi-attack intents (`2`, `4`). Paradoxically, community Cruciball veterans note that **Acts 1–2 are the real filter**: surviving C15–C20 early stages with bad starting relics feels grueling, whereas an assembled Act 3/4 engine often obliterates bosses in 1–2 shots ([NamuWiki, 2026](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0)).
2. **Economic Friction — Paying Coins *to Take* Orbs:** Unlike *Slay the Spire* (where post-combat card rewards are free and gold buys upgrades/relics/removals at shops), *Peglin*'s post-battle reward screen charges **Coins** to **upgrade**, **buy new orbs**, or **heal**—creating a tense micro-economy visible in Figure 16.2 (`61` coins held, `25` coins to upgrade `Ball Lightning`). While clever on paper, critics repeatedly note that paying to draft weak orbs leaves players arriving at Haglin's Shop broke ([Steam Reviews, 2026](https://steamcommunity.com/app/1296610/reviews/?browsefilter=toprated); [Steam Discussions, 2024](https://steamcommunity.com/app/1296610/discussions/0/4335355681661375295/)).
3. **2026 Act 4 & Cross-Platform Maturation:** After an unauthorized mobile copy appeared during Early Access, Red Nexus expedited official **iOS/Android ports (Apr 2023)** using a **"free-to-try + \$9.99 Full Game Unlock"** hybrid rather than F2P ads—preserving goodwill among Steam fans while curbing mobile price-shock piracy ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Peglin); [App Store, 2026](https://apps.apple.com/us/app/peglin/id6446336622)). Two years after 1.0, **v2.0 (Mar 2026)** added **Act 4** and secondary class-unlock paths, signaling durable post-launch commitment without microtransactions ([PC Gamer, 2026](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/)).

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

**Peak Brilliance — Irresistible Tactile Fusion & Fast Restart Clarity:** *Peglin* taps the same primal lizard-brain thrill that made *Peggle* timeless—**predicting a sweeping angled bank, clicking once, and watching lightning arc between 30 golden pegs while numbers explode upward**—yet wraps it inside *Slay the Spire*'s endlessly replayable relic algebra. With charming pixel goblins, *Donkey Kong Country*-inspired bouncy chiptunes, and effortless Steam Deck / mobile touch parity, it turned a 48-hour jam sketch into a **400K+ Early Access breakout** and spawned an entire micro-wave of physics roguelites (*Ballionaire*, *Dungeon Clawler*).

**Worst Friction Point — Double-Layered RNG vs. Strategic Agency:** The most enduring complaint across Steam's 10,291 reviews (88% overall, dipping to **77% recent** as high-difficulty expectations hardened) centers on **agency erosion** ([Steam, 2026](https://store.steampowered.com/app/1296610/Peglin/); [Steam Reviews](https://steamcommunity.com/app/1296610/reviews/?browsefilter=toprated)):
- *Layer 1 (Deck/Map RNG):* Bloated orb/relic pools, **mandatory random relic drops** (few choose-1-of-3 offers), punishing `?` events lacking safe skip options, and *ball-drop path selection* undermine deterministic planning.
- *Layer 2 (Physics Chaos):* Even a disciplined deck can brick when a **Refresh (`R`)** peg spawns behind an unreachable bumper pocket or a stray bounce sets off two Red Bombs simultaneously—leading critics to compare *Peglin* unfavorably against *Slay the Spire*'s tight deterministic math. Later genre peers like *Ballionaire* explicitly countered this critique by letting players **place and curate the pegboard slots themselves**.

---

## 9. Visual & UI Evidence

![Peglin Forest Floor 11 gameplay showing wooden stumps, red slimes, Pebball Lvl. 1 card, black bomb cluster, green R Refresh pegs, and yellow ! Crit pegs](../screenshots/peglin_01.jpg)

*Figure 16.1 — **Forest – Floor 11** live combat (top band: two wooden stumps at `65/200` targeted with white brackets and `100/200`, plus two red sword-bearing slimes at `10/110` and `110/110`; HUD shows `94/100` HP, `23` coins, `0/1` discard, 8 stacked left-edge relics). Active orb scroll reads **`Pebball (Lvl. 1)`** (`2` normal / `5` crit, *"No special effects"*). On the 3-column pegboard below, a white orb arcs past diagonal cutouts packed with **gold-lit Coin pegs**, **eight black fuse-lit Bomb pegs**, **two green `R` Refresh pegs**, and **two yellow `!` Crit pegs**, above four stone exit pillars and the `×1.5` fast-forward toggle.*

![Peglin Castle Floor 4 REWARDS upgrade overlay comparing Ball Lightning Lvl. 1, Lvl. 2, and Lvl. 3 with 25 coin upgrade bar](../screenshots/peglin_02.jpg)

*Figure 16.2 — **Castle – Floor 4** **`REWARDS`** screen comparing **`Ball Lightning (Lvl. 1)`** (`Zaps an additional nearby [peg] every bounce`, `1/7` dmg), **`Lvl. 2`** (*up to 2 additional pegs*, `1/7`), and **`Lvl. 3`** (*up to 3 additional pegs*, `1/7`). Note the purple brick dungeon arches dimmed behind the modal, `61` owned coins top-right vs. **`Upgrade [25 coins]`** CTA button bottom-right, and **`TAB [X] Show All Orb Levels`** inspection hint—demonstrating crisp, readable tooltip economy.*

![Peglin Mines Floor 4 cavern pegboard with curved metallic rail dome, purple crowned slimes, tall mushroom enemies, and Pebball Lvl. 3](../screenshots/peglin_03.jpg)

*Figure 16.3 — **Mines – Floor 4** deep cavern encounter. Dark purple crystal backdrop frames **two purple crowned slimes** (`500/550`, `540/550`) and **two tall purple-capped mushroom enemies** (`230/400` targeted, `350/400`, with attack/status intent badges overhead). Left HUD tracks `97/100` HP, `108` coins, **12+ relics**, **`Pebball (Lvl. 3)`** (`4/13` dmg), and **two upcoming purple lightning orbs** queued vertically. Below, curved **segmented metallic bumper arcs** form a giant central dome and U-funnels peppered with black Bomb pegs and two green `R` Refresh pegs—visually demonstrating how Mines boards compress trajectories relative to Forest grids.*

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Category | Adopt Today | Retire / Modernize |
| :--- | :--- | :--- |
| **Genre-Mashup Clarity** | Pair **one universally beloved physical toy** (*Peggle*, claw machine, pinball) with **one deep meta-skeleton** (*Slay the Spire* map + relics)—instant elevator pitch + thumbnail readability. | Combining two opaque spreadsheet mechanics with no instant kinetic hook. |
| **Cross-Platform Pricing** | Use **\$19.99 PC/Console + Free-to-Try / \$9.99 Mobile Unlock** when porting premium roguelites—fights free-clone piracy while monetizing commuters without ads. | Delayed mobile response that leaves unauthorized clones harvesting top App Store charts. |
| **Physics-vs-Agency Guardrails** | Give players **high-agency mitigation** (curated relics, choose-1-of-3 offers, deterministic `R` Refresh floor accessibility, or **board-building** agency like *Ballionaire*). | Stacking *physics bounce randomness* **on top of** *random relics, random path drops, and un-skippable punishing `?` events*. |
| **Progression UX & Accessibility** | Always ship a **cumulative pity/playtime unlock track** alongside skill-challenge feats (as *Peglin v2.0* smartly retrofitted) plus a **`×1.5` / `×2` fast-forward** toggle. | Gating core playable classes strictly behind low-odds achievement feats (e.g., *100 Ballwark* or *7 slime bounces*). |
| **Economy Balance** | Keep battle orb rewards **free** (or grant dedicated removal tokens) so shops feel rewarding rather than starved by mandatory upgrade/heal taxes. | Forcing every post-battle reward to compete over one scarce coin pool that starves build curation. |

---

## 11. References & Primary Sources

1. Apple App Store (2026). *Peglin — Full Game Unlock (\$9.99 USD) & Ratings*. [US App Store](https://apps.apple.com/us/app/peglin/id6446336622) · [CA App Store](https://apps.apple.com/ca/app/peglin/id6446336622)
2. Deku Deals (2026). *Peglin* (MSRP \$19.99, Switch/PS/Xbox release dates, Metacritic 76/6.7). [dekudeals.com/items/peglin](https://www.dekudeals.com/items/peglin)
3. Lane, R. (2026). *Nearly 2 years after hitting 1.0, goblin pachinko roguelike Peglin adds a fourth act and a final boss*. PC Gamer. [pcgamer.com](https://www.pcgamer.com/games/roguelike/nearly-2-years-after-hitting-1-0-goblin-pachinko-roguelike-peglin-adds-a-fourth-act-and-a-final-boss-its-been-a-long-time-coming/)
4. NamuWiki (2026). *Peglin — Peg Types, Red Bombs, Refresh & Cruciball Notes*. [en.namu.wiki/w/페글린](https://en.namu.wiki/w/%ED%8E%98%EA%B8%80%EB%A6%B0)
5. Peglin Wiki / Fandom. *Peglin (Game)* · *Balladin* · *Roundrel* · *Spinventor* · *Orbelisk*. [Game](https://peglin.fandom.com/wiki/Peglin_(Game)) · [Balladin](https://peglin.fandom.com/wiki/Balladin) · [Roundrel](https://peglin.fandom.com/wiki/Roundrel) · [Spinventor](https://peglin.fandom.com/wiki/Spinventor) · [Orbelisk](https://peglin.fandom.com/wiki/Orbelisk)
6. Reddit r/Peglin (2026). *What did this game do right—and what did it do wrong?* [reddit.com](https://www.reddit.com/r/Peglin/comments/1scc9jm/what_did_this_game_do_right_and_what_did_it_do/)
7. Steam Store & Community (2022–2026). *Peglin* (Reviews: 88% / 10,291) · *All Achievements Guide (Cruciball 1–20)* · *All Classes and their Orbs* · *Player Feedback Thread*. [Store](https://store.steampowered.com/app/1296610/Peglin/) · [Top Reviews](https://steamcommunity.com/app/1296610/reviews/?browsefilter=toprated) · [Cruciball Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2803046654) · [Orb Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3469658012) · [Feedback](https://steamcommunity.com/app/1296610/discussions/0/4335355681661375295/)
8. Wikipedia (2026). *Peglin* (400K EA sales, unofficial mobile clone, Switch Indie World 1.0, v2.0 Act 4). [en.wikipedia.org/wiki/Peglin](https://en.wikipedia.org/wiki/Peglin)
9. Verified YouTube Cruciball Runs: [FrozenSpark94 (`KrikXgTqSPs`)](https://www.youtube.com/watch?v=KrikXgTqSPs) · [Munglore Balladin Act 4 (`vjFAQEm3Cv8`)](https://www.youtube.com/watch?v=vjFAQEm3Cv8) · [Munglore Peglin C20 (`P1Zn3ADDlic`)](https://www.youtube.com/watch?v=P1Zn3ADDlic) · [Munglore Rough Sledding (`-y1xBYdz-FQ`)](https://www.youtube.com/watch?v=-y1xBYdz-FQ)

[← Topic Index](../README.md) | [← Previous](./18_suika_game.md) | [Next →](./20_juice_game_feel_and_audiovisual_reward_architecture.md)
