[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)

# Chapter 2: Taxonomy of Turn-Based Tactical Mechanics — Action Economies, Hit-Chance Models, Spatial Grammars & Failure Modes

> **Executive Thesis:** Every turn-based squad tactics game is an interlocking system of six architectural choices: **(1) turn scheduling, (2) action economy, (3) outcome resolution, (4) spatial grammar, (5) attrition/morale coupling, and (6) strategic-layer feedback.** Designing any single axis in isolation reliably induces pathologies elsewhere—granular Time Units without reaction-shot automation invite slow turn drag, two-action pools paired with hidden enemy pods trigger Overwatch creep, and explicit 95% hit displays paired with permadeath generate perceived unfairness even when the random number generator is strictly unbiased. This chapter decomposes all six axes mathematically and structurally, grounding each trade-off in shipped games from 1988 to 2026.

---

## 1. The Six-Axis Tactical Design Space

Before choosing a setting, art style, or engine, a Senior Product Manager designing a turn-based tactics game must lock down how the simulation partitions **time, agency, uncertainty, space, consequence, and progression**. Those six axes form a tightly coupled design graph:

```mermaid
flowchart TD
    Root["Turn-Based Tactical Architecture"] --> A1["1. Turn Scheduling"]
    Root --> A2["2. Action Economy"]
    Root --> A3["3. Resolution & RNG Model"]
    Root --> A4["4. Spatial Grammar"]
    Root --> A5["5. Morale, Injury & Permadeath"]
    Root --> A6["6. Strategic-to-Tactical Coupling"]

    A1 --> T1["IGOUGO Army Phase (XCOM, Fire Emblem)"]
    A1 --> T2["Interleaved CTB / Queue (FFT, Chimera Squad)"]
    A1 --> T3["WEGO Simultaneous (Frozen Synapse, LSN)"]
    A1 --> T4["Hybrid Real-Time / Interrupt (Valkyria, JA2)"]

    A2 --> E1["Granular TU / AP Pool (UFO, JA2, MENACE)"]
    A2 --> E2["Two-Action Binary (XCOM EU/2, Gears 3-AP)"]
    A2 --> E3["Card + Move / Redraw (Midnight Suns, Fights)"]
    A2 --> E4["Shared CP / Stamina (Valkyria, Battle Bros.)"]

    A3 --> R1["1RN Explicit % RNG (UFO, XCOM)"]
    A3 --> R2["2RN / Hybrid True Hit (Fire Emblem GBA+)"]
    A3 --> R3["Zero-RNG Telegraphed (Into the Breach, TBW)"]
    A3 --> R4["Manual Aim / Ricochet (Phoenix Pt., SteamWorld)"]

    A4 --> S1["Square vs. Hex vs. Continuous 3D"]
    A4 --> S2["Binary Half/Full Cover vs. Raycast Voxels"]
    A4 --> S3["Elevation, Knockback & Structural Destruction"]

    A5 --> M1["Panic, Morale & Suppression Pinning"]
    A5 --> M2["Scars, Fatigue & Permadeath vs. Rewind"]

    A6 --> C1["Geoscape / Sector Economy / Roguelite Draft"]
    A6 --> C2["Anti-Snowball, Turn Timers & Pod Control"]
```

---

## 2. Axis 1: Turn Scheduling Architectures

Turn scheduling defines *who acts when* and governs the genre's most visceral emotional rhythm: whether battles feel like coordinated military operations, tense back-and-forth dueling, or simultaneous blind chess.

### 2.1 IGOUGO ("I Go, You Go") Army Phase

In classic **IGOUGO**, the entire player squad completes all moves and actions before handing control to the entire AI faction. *UFO: Enemy Unknown* (1994), *Fire Emblem* (1990–2026), *Advance Wars* (2001), *XCOM: Enemy Unknown* (2012), *XCOM 2* (2016), *Into the Breach* (2018), and *Tactical Breach Wizards* (2024) all rely on army-phase scheduling ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Tactical_role-playing_game); [Canossa et al., 2014](https://gup.ub.gu.se/file/128206)).

- **Core Strength:** Enables dramatic multi-unit **combo sequencing** within a single turn—a Grenadier shreds cover, a Ranger flanks for a crit, and a Specialist executes a cleanup shot without enemy interruption. It also minimizes cognitive thrashing across distant map fronts.
- **Core Pathology:** Concentrates offensive burst into overwhelming **alpha-strikes**, allowing skilled players to wipe entire enemy pods before the AI takes a single action. On large maps with high enemy counts (notably Amiga *UFO* terror missions), army-phase AI turns can devolve into multi-minute spectator downtime ([The Digital Antiquarian, 2020](https://www.filfre.net/2020/09/x-com/)).

### 2.2 Interleaved Unit Queues (CTB / Initiative Timeline)

**Interleaved** systems assign individual turn priority via speed, weight, action-recovery cost, or randomized initiative, alternating player and enemy units on a visible timeline. Pioneers include *Tactics Ogre* (1995) and *Final Fantasy Tactics* (1997)—where Charge Time (`CT`) ticks toward 100 and expended action costs determine recovery delay—alongside *Battle Brothers* (2017), *The Banner Saga* (2014, alternating one unit per side regardless of squad depletion), *XCOM: Chimera Squad* (2020), *Othercide* (2020), and *Cyber Knights: Flashpoint* (2025) ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Final_Fantasy_Tactics); [Wikipedia, 2026](https://en.wikipedia.org/wiki/XCOM); [Steam, 2026](https://store.steampowered.com/app/1021210/Cyber_Knights_Flashpoint/)).

- **Core Strength:** Neutralizes pure alpha-striking because high-priority enemies act between your operatives. It also creates sharp **initiative manipulation** verbs—delaying an enemy turn (*Othercide*), pushing a target down the queue, or spending a team ability to move an ally forward (*Chimera Squad*'s Interleave manipulation).
- **The *Banner Saga* Edge Case:** *The Banner Saga* forces strict 1-for-1 team alternation even after one side loses units, paradoxically rewarding players for *wounding* multiple strong enemies down to 1 Strength rather than finishing them off—because killing weak units accelerates how often the enemy's giant bosses act ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Banner_Saga)).

![XCOM: Chimera Squad Breach Mode interface showing two breach entrances (Security Door vs. Main Door with Scanners warning), four alien and human squad agents queued in entry order, right-hand interleaved unit TIMELINE column, and Breach button](../screenshots/chimera_squad_01.jpg)
*Figure 2.1: **XCOM: Chimera Squad** (2020) illustrates Axis 1's shift from army-phase IGOUGO to **interleaved unit timelines** paired with scripted **Breach Mode** openers (`Encounter 3 of 3`). Top-left badges compare `1 Security Door` (`4`, `Secure Entrance` + `Overseer` automatic Overwatch) against `2 Main Door` (`5 Agent damage LIKELY` + `Scanners`), while the right-hand `TIMELINE` explicitly exposes turn-by-turn interleaving order before the first bullet fires.*

### 2.3 WEGO Simultaneous Execution

Introduced commercially to modern squad tactics by Julian Gollop's *Laser Squad Nemesis* (2002) and refined into razor-sharp indie form by Mode 7's *Frozen Synapse* (2011), **WEGO** splits every round into a **private planning phase** (both sides issue timed movement/facing/aim paths) followed by a **simultaneous execution playback** ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Laser_Squad_Nemesis); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Frozen_Synapse)).

- **Core Strength:** Eliminates turn-order luck, models realistic close-quarters firefights where crossing a doorway while an opponent swings a corner feels genuinely simultaneous, and supports **asynchronous multiplayer** cleanly without waiting in live lobbies.
- **Core Weakness:** Single-player AI rarely matches the psychological mind-games of a human rival, and steep mental projection overhead limits mass-market reach unless the game ships a **ghost-simulation preview** like *Frozen Synapse*'s test button.

### 2.4 Hybrid Real-Time / Interrupt Scheduling

Titles such as *Valkyria Chronicles* (2008) and *Jagged Alliance 2* (1999) / *Jagged Alliance 3* (2023) / *Mutant Year Zero* (2018) blur discrete turns with real-time segments: pre-combat exploration runs continuously for stealth positioning until detection snaps into turns, or—in *Valkyria Chronicles*' BLiTZ—the selected soldier moves continuously through real-time enemy interception fire before aiming manually ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Valkyria_Chronicles_(video_game)); [PCGamesN, 2018](https://www.pcgamesn.com/mutant-year-zero-road-to-eden/Mutant-year-zero-score-round-up)).

```mermaid
stateDiagram-v2
    [*] --> Planning
    state "Turn-Scheduling Architectures" as Sched {
        Planning --> ArmyIGOUGO: "All Player Units Act"
        ArmyIGOUGO --> ReactionCheck: "Enemy Trigger (Overwatch / LoS)"
        ReactionCheck --> EnemyArmyPhase: "All AI Units Act"
        EnemyArmyPhase --> Planning

        Planning --> InterleavedCTB: "Fastest Unit Acts (CT/Init)"
        InterleavedCTB --> DelayOrPush: "Interrupt / Timeline Shift"
        DelayOrPush --> InterleavedCTB

        Planning --> WEGOSim: "Both Sides Commit Paths"
        WEGOSim --> PlaybackWindow: "5–12s Simultaneous Resolution"
        PlaybackWindow --> Planning
    }
```

---

## 3. Axis 2: Action Economies

A unit's action economy determines *decision granularity per activation* and directly shapes cognitive load, controller ergonomics, and optimal risk management.

| Action Economy Model | Canonical Examples | Typical Unit Budget | Key Mechanical Lever | Dominant Friction / Failure Mode |
| :--- | :--- | :--- | :--- | :--- |
| **Granular TU / AP Pool** | *Laser Squad*, *UFO* (1994), *JA2*, *Silent Storm*, *Xenonauts*, *MENACE* | 50–100+ (percentage or raw TU) | Micro-stepping, kneel/prone, snap vs. aimed shots, exact Overwatch reserve | Calculation paralysis; tedious tile-by-tile movement & facing clicks |
| **Compressed AP (3–4 AP)** | *Space Hulk* (4 AP), *Phoenix Point* (4 AP), *Gears Tactics* (3 AP), *Battle Brothers* (9 AP) | 3–9 discrete pips | Clean mental math (`1` move + `2` burst + `1` shield) with tactical flexibility | Edge cases where `1` leftover AP creates repetitive micro-actions |
| **Two-Action ("Firaxis")** | *XCOM EU/EW*, *XCOM 2*, *Shadowrun*, *Mario + Rabbids*, *Zero Company* | 2 actions (Blue/Yellow) | Fast readability; irreversible move-then-shoot or dash; gamepad friendly | Binary rigidity (cannot step 1 tile, fire, and step back into cover) |
| **Shared Command Points (CP)** | *Valkyria Chronicles*, *Warhammer 40,000: Mechanicus* (Cognition), *Chaos Gate* | Squad-wide pool per round | Enables "hero carry" turns—spending 3–4 CP on one star scout or tank | Dominant-strategy tunneling ("Scout-rushing" breaks map pacing) |
| **Card Draw + Move / Redraw** | *Fights in Tight Spaces*, *Trials of Fire*, *Marvel's Midnight Suns* | 3 card plays + 1 move + redraws | Eliminates cooldown sameness; creates hand-puzzle combos & knockbacks | Hand-draw variance frustration; "cards" stigma among *XCOM* purists |
| **AP-to-Fatigue Coupling** | *Battle Brothers* | 9 AP *plus* persistent Fatigue bar | Heavy armor & big swings drain Fatigue; Recovery turns create stamina waves | Slow grind against armored bosses if stamina builds under-deliver |

### 3.1 Formalizing Action-Economy Flexibility

Let `B` denote a unit's per-turn action budget and $c_{\min}$ the smallest atomic action cost (e.g., 1 tile step). Define the **granularity ratio** $G = B / c_{\min}$:

- In *UFO: Enemy Unknown* (1994), typical soldiers hold 50–80 TUs with tile movement costing 4 TUs ($G \approx 12\text{--}20$). This allows *peek-shoot-retreat* micro-tactics—stepping around a corner, spending ~25% TU on a Snap Shot, and stepping back into full concealment ([Canossa et al., 2014](https://gup.ub.gu.se/file/128206)).
- In *XCOM: Enemy Unknown* (2012), $G = 2$ (unless modified by perks like *Run & Gun* or *Serial*). Removing partial retreat forced players to commit units physically into exposed positions, transforming *movement itself* into an irreversible gamble ([Canossa et al., 2014](https://gup.ub.gu.se/file/128206)).
- In *Phoenix Point* (2019), Snapshot Games landed on a compelling middle ground: **4 AP plus a separate Willpower (WP) resource** (`AP 4/4`, `WP 8/8`) spent on special abilities, dash bursts, and squad rallies—allowing players to move smoothly in fractional steps (shown in Figure 2.2) without 1994's 70-TU spreadsheet arithmetic ([GameSpot, 2019](https://www.gamespot.com/reviews/phoenix-point-review-the-life-aquatic/1900-6417382/)).

![Phoenix Point tactical desert battle showing a squad surrounding a large carapace alien beside fossilized terrain, unit card for BIFF KOWALSKI with HP 230/230, AP 4/4, and WP 8/8, and ARES AR-1 weapon card displaying DAMAGE 30x6, SHRED 1x6, and AMMO 36/36](../screenshots/phoenix_point_01.jpg)
*Figure 2.2: **Phoenix Point** (2019) exemplifies the **4-AP + Willpower (WP)** hybrid economy alongside true-ballistics combat. The lower-left card displays `BIFF KOWALSKI` with `HP 230/230`, `AP 4/4`, and `WP 8/8`, separating baseline action budgeting from morale/ability fuel. The lower-right `ARES AR-1` panel shows per-bullet simulation data (`DAMAGE 30x6`, `SHRED 1x6`, `AMMO 36/36`), while the enemy health bar (`140` blue HP plus `20` orange armor pips on an allied soldier) foregrounds armor stripping over flat damage.*

*Gears Tactics* (2020) pushed compressed AP toward aggression: **3 AP per unit**, combined with downing enemies into an executable state where a melee Chainsaw/Bayonet finisher **restores +1 AP to every other squadmate**, inverting XCOM's cautious turtle posture into frantic forward chaining ([Metacritic, 2026](https://www.metacritic.com/game/gears-tactics/critic-reviews/)). Meanwhile, *MENACE* (2026 EA) returned to a **100-AP** numeric scale (`AP 43/100`), allowing combined-arms squads to mix suppression bursts (`40 AP`), repositioning, and vehicle actions cleanly because modern UIs highlight exact remaining AP *before* confirmation ([Steam, 2026](https://store.steampowered.com/app/2432860/MENACE/)).

---

## 4. Axis 3: Outcome Resolution & Hit-Chance Psychology

Nothing defines a tactics game's reputation faster—or inspires more forum rage—than how it decides whether a shot connects. The infamous **"XCOM 95% miss"** meme reflects genuine cognitive psychology: humans exhibit **loss aversion** and **probability distortion** near certainty boundaries, treating 85–95% as "guaranteed" and remembering devastating 5% misses far more vividly than the nineteen routine hits preceding them ([Reddit / r/Xcom, 2024](https://www.reddit.com/r/Xcom/comments/1durnns/why_is_xcom_the_only_game_with_a_bs_rng_reputation/)). Designers have built six distinct resolution models to cope with that psychology.

### 4.1 Pure 1RN Uniform Probability

Under **1RN** ("one random number"), software rolls a single uniform integer $r \in [0, 99]$ and hits if $r < H_{\text{disp}}$. *UFO: Enemy Unknown*, early *Fire Emblem* entries (through *Thracia 776*), and *XCOM* on Legend/Impossible difficulty use honest 1RN rolls ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit)).
*(Note: On lower difficulties, Firaxis's XCOM quietly grants players streak-breaking/hidden aim bonuses after consecutive misses, whereas Legend uses raw 1RN; similarly, *BATTLETECH* (2018) applied a hidden roll-correction curve discovered by modders dissecting `Assembly-CSharp.dll`, sparking community debate over displayed honesty ([Reddit / r/Battletechgame, 2018](https://www.reddit.com/r/Battletechgame/comments/8gav8n/tohit_chances_as_displayed_are_not_legitimate/)).)*

### 4.2 2RN "True Hit" & Hybrid Sine Curves (*Fire Emblem*)

Starting with *Fire Emblem: The Binding Blade* (GBA), Intelligent Systems masked harsh low-end variance via **2RN ("True Hit")**: rolling *two* uniform numbers $r_1, r_2 \in [0, 99]$, averaging them, and comparing the mean against displayed Hit ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit)). Because the mean of two uniform variables follows a triangular (Bates $n = 2$) distribution, extreme tails collapse inward—making displayed high odds hit *more* reliably and low odds miss *more* reliably, matching human intuition!

For a continuous approximation of displayed probability $p = H_{\text{disp}} / 100$:

$$P_{\text{2RN}}(p) = \begin{cases} 2p^2, & 0 \le p \le 0.5 \\ 1 - 2(1 - p)^2, & 0.5 < p \le 1 \end{cases}$$

From *Fire Emblem Fates* onward (*Shadows of Valentia*, *Engage*, and *Fortune's Weave*), Intelligent Systems switched to a **Hybrid RN** curve: 1RN below 50% (keeping desperate enemy hits dangerous) and a sine-skewed single roll at $\ge 50\%$ ([Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit)):

| Displayed Hit (%) | 1RN Actual Hit (%) | 2RN True Hit (%) | *Fates*/*Engage* Hybrid (%) | UX / Psychological Effect |
| :---: | :---: | :---: | :---: | :--- |
| 10% | 10.00% | 2.10% | 10.00% | 2RN strongly rewards high-Avoid dodgers |
| 20% | 20.00% | 8.20% | 20.00% | Hybrid keeps low-chance enemy threats real |
| 30% | 30.00% | 18.30% | 30.00% | 2RN cuts unlucky enemy "chip crits" |
| 40% | 40.00% | 32.40% | 40.00% | Transition zone below parity |
| 50% | 50.00% | 50.50% | 50.00% | Symmetric anchor (slight +0.5% discrete shift in 2RN) |
| 60% | 60.00% | 68.40% | 64.70% | Moderate favorability begins |
| 70% | 70.00% | 82.30% | 78.87% | Feels "dependable" rather than a coin-flip |
| 80% | 80.00% | 92.20% | 90.14% | Matches player intuition of "4-in-5 should rarely miss" |
| 90% | 90.00% | 98.10% | 97.05% | Miss probability drops from 1-in-10 to <1-in-50 (2RN) |
| 95% | 95.00% | 99.55% | 98.91% | Practically eliminates infamous "95% point-blank miss" |

*(Source: Discrete exact lookup values from [Fire Emblem Wiki, 2026](https://fireemblemwiki.org/wiki/True_hit); note rounding on discrete integer bins $0\text{--}99$.)*

```mermaid
xychart-beta
    title "Displayed Hit vs. Actual Hit Probability (Fire Emblem 1RN, 2RN & Hybrid)"
    x-axis "Displayed Hit (%)" ["10", "20", "30", "40", "50", "60", "70", "80", "90", "95"]
    y-axis "Actual Hit (%)" 0 --> 100
    line [10, 20, 30, 40, 50, 60, 70, 80, 90, 95]
    line [2.1, 8.2, 18.3, 32.4, 50.5, 68.4, 82.3, 92.2, 98.1, 99.55]
    line [10, 20, 30, 40, 50, 64.7, 78.87, 90.14, 97.05, 98.91]
```

*Series order: Line 1 = 1RN (Raw), Line 2 = 2RN ("True Hit"), Line 3 = Hybrid (*Fates*/*Engage*).*

**Design Ethics Trade-off:** While 2RN reduces rage-quits, hiding altered odds breaks trust with minmaxers who discover the mismatch—which is why transparent alternatives (*guaranteed damage + dodge/graze* or *zero-RNG intent*) surged across Era 3–4.

### 4.3 Deterministic Telegraphed Intent & Rewind Puzzles

Subset Games' ***Into the Breach*** (2018) inverted *XCOM*'s uncertainty contract entirely: **100% hit certainty, zero damage-range variance, and full preview of every enemy attack for the upcoming turn** ([Shacknews, 2017](https://www.shacknews.com/article/99108/into-the-breach-preview-ftls-creators-pit-mechs-against-aliens-in-post-apocalyptic-warfare)). Difficulty shifts from *risk hedging* ("What's my backup plan if this 78% misses?") to **combinatorial spatial optimization** ("How do I push Scorpion A into Beetle B so neither hits the Power Grid?"). *Tactical Breach Wizards* (2024) pushed this model further by allowing **unlimited within-turn rewind**—encouraging experimental, cinematic Rube Goldberg knockbacks through fourth-story windows before committing End Turn ([GameBrief, 2026](https://www.gamebrief.net/blog/tactical-breach-wizards-review-2026)). *Metal Slug Tactics* (2024) hybridized deterministic grid movement with run-and-gun momentum (**Adrenaline/Dodge** gained by moving *further* each turn) plus finite **Reset Turn** charges to make errors recoverable without removing risk.

![Metal Slug Tactics isometric pixel-art desert village rooftop battle displaying a glowing orange explosion for 12 damage, the SV-001 tank unit with 25/25 Armor and Eject button, three squad portraits with 10/10 HP, UNDO MOVE, and RESET TURN X 2 button in the upper-right objective panel](../screenshots/metal_slug_tactics_01.jpg)
*Figure 2.3: **Metal Slug Tactics** (2024) illustrates the **bounded-rewind deterministic hybrid**: players command a squad plus the `SV-001` armored tank (`25/25 Armor`, weapon costs `15`/`65`/`15`) across stepped pixel-art rooftops with volatile `DANGER` explosive barrels. Notice the dual safety valves in the HUD: `UNDO MOVE` for single-step path testing (center-top) and `RESET TURN X 2` (top-right) beside secondary objectives (`Take less than 7 HP of damage: (0/7)`).*

### 4.4 True Ballistics, Free-Aim & 2D Ricochet Physics

Rather than computing an abstract percentage roll, **physicalized aim** games simulate literal rays or projectiles:

- ***Phoenix Point* (2019) & *Valkyria Chronicles* (2008):** Players enter an over-the-shoulder or first-person reticle projecting two concentric circles (50% / 100% shot dispersion cones) directly onto 3D enemy meshes ([GameSpot, 2019](https://www.gamespot.com/reviews/phoenix-point-review-the-life-aquatic/1900-6417382/); [RPGamer, 2024](https://rpgamer.com/2024/09/valkyria-chronicles-a-retrospective/)). Every bullet ray traces actual geometry—meaning stray shots miss a head only to shatter an arm, hit a barrel, or ping off a carapace.
- ***SteamWorld Heist* (2015) & *SteamWorld Heist II* (2024):** Side-view 2D geometry eliminates 3D camera occlusion completely; players manually aim weapons with subtle hand-sway and bounce shots off steel ceilings behind shield-bearing bots ([Wikipedia, 2026](https://en.wikipedia.org/wiki/SteamWorld_Heist); [SteamDB, 2026](https://steamdb.info/app/2396240/)). Note the risk: **manual aiming adds physical dexterity**, slightly alienating pure-puzzle players who prefer mouse-idle accessibility.

### 4.5 Hybrid Graze, Armor-Shred & Hidden Odds

Two smart compromises preserve firearms realism without raw binary "all-or-nothing" misses:

- **Graze / Dual-Health Bars:** *The Banner Saga* removes miss-chance entirely and splits durability into **Armor** and **Strength** (simultaneously HP *and* attack power!), turning every turn into a crisp choice between shredding armor or chipping HP ([Wikipedia, 2026](https://en.wikipedia.org/wiki/The_Banner_Saga)). *XCOM 2*'s Graze band converts borderline misses into partial damage. *Warhammer 40,000: Mechanicus* guarantees hits entirely, shifting tactical mastery to positioning and Cognition generation.
- **Hidden Hit Percentages (*Jagged Alliance 3*):** Bucking 2010s UX orthodoxy, Haemimont Games *deliberately hid numerical hit percentages* in *Jagged Alliance 3* (2023), forcing players to evaluate visual cover, stance, laser sights, and AP aiming pips rather than treating combat as an Excel spreadsheet ([Jagged Alliance Wiki, 2026](https://jaggedalliance.fandom.com/wiki/Jagged_Alliance_3)). Critics praised the visceral tension—though a significant segment of players immediately installed UI mods exposing the underlying numbers, highlighting a permanent split between **immersionist** and **optimizationist** segments.

---

## 5. Axis 4: Spatial Grammars, Cover, Line-of-Sight & Destruction

Spatial topology determines how immediately players can *read* flanking angles, range bands, and choke points at a single glance.

### 5.1 Square Grids vs. Hex Grids vs. Continuous 3D

| Topology | Adjacency & Distance Metric | Best Fit Subgenres | Trade-off |
| :--- | :--- | :--- | :--- |
| **Orthogonal Square Grid** | 4 cardinal (Manhattan) or 8-way (Chebyshev / $\approx 1.5\times$ diag.) | Architectural CQB, interior cover (*XCOM*, *FFT*, *Into the Breach*, *TBW*) | Matches rectangular walls/doors cleanly; diagonal movement creates subtle distortion if unweighted |
| **Hexagonal Grid** | 6 equidistant neighbors | Open-field melee, flanking shields, wargaming (*Battle Brothers*, *BATTLETECH*, *Hoplite*, *Trials of Fire*) | Eliminates diagonal distortion; organic surround arcs (Zone of Control); awkward against straight walls |
| **Continuous 3D / Free-Spline** | Euclidean radius & raycast distance | Hybrid shooters, combined arms (*Valkyria Chronicles*, *Mordheim*, *Phantom Doctrine* variants) | Natural organic terrain; harder to preview exact cover status & movement edges with a D-pad |

### 5.2 Abstract Cover Shields vs. True Voxel/Raycast LoS

- **Binary Half/Full Cover (*XCOM* model):** Adjacent low walls confer e.g. `-20` defense (Half Cover) and tall walls `-40` defense (Full Cover), communicated via unmistakable blue/empty shield glyphs indicating flanked tiles ([Canossa et al., 2014](https://gup.ub.gu.se/file/128206)). **Weakness:** "Board-gamey" edge cases where leaning out diagonally feels disconnected from rendered barrels or thin lampposts; sometimes fails the player's eye-test.
- **True Voxel / Multi-Layer Raycast LoS (*UFO*, *Silent Storm*, *Phoenix Point*, *Xenonauts 2*):** Walls, smoke clouds, trees, and multi-story floors physically intersect bullet trajectories; shooting a floor out beneath a sniper drops them into the room below ([Wikipedia, 2026](https://en.wikipedia.org/wiki/Silent_Storm)). **Weakness:** Massive engineering, QA, and performance cost—plus occasional "stray pixel blocks my 90% shot" UX bugs.

### 5.3 Elevation, Knockback & Structural Destructibility

Adding a **Z-axis** transforms flat geometry into leverage. In *Tactics Ogre* and *Final Fantasy Tactics*, high ground extends bow ranges and multiplies damage; in *Silent Storm* and *XCOM 2*, explosives collapse rooftops and strip cover mid-turn so **terrain itself behaves as a consumable HP bar**. Meanwhile, **displacement/collision physics**—pioneered by *Disgaea*'s throws, perfected in *Into the Breach*'s bump damage (`+1` impact damage), and weaponized in *Fights in Tight Spaces* (knocking thugs into glass walls or off rooftops) ([Steam, 2026](https://store.steampowered.com/app/1265820/Fights_in_Tight_Spaces/)) and *Tactical Breach Wizards* (defenestration chains)—creates emergent comedy and spatial puzzle density on tiny maps.

![Fights in Tight Spaces minimalist monochrome-grey industrial rooftop showing a black player silhouette encircled by green hostile silhouettes and a yellow VIP target, fanned card hand centered on Roll Throw (cost 2, deal 10 damage and knock down), combo +2 badge, energy 3/3, and gamepad button prompts](../screenshots/fights_in_tight_spaces_01.jpg)
*Figure 2.4: **Fights in Tight Spaces** (2021) demonstrates how **minimalist silhouette contrast** supercharges Axis 4's displacement readability on tiny arenas. By stripping visual clutter down to flat grey architecture, black player silhouette, green enemies (with floor arrows telegraphing next attacks), and a yellow VIP, every card in the fanned hand (`Shift`, `Shove`, `Roll Throw`, `Double Jump Kick`, `Throwing Knife`, `Emergency Move`) resolves cleanly as a spatial knockback equation—playable identically on mouse/keyboard or controller (`LT`, `A`, `X`, `Y`).*

---

## 6. Axis 5: Morale, Suppression, Injuries & Permadeath

Combat stakes only resonate emotionally when units carry fragile, persistent states between turns and missions.

- **Morale & Panic Loops:** *Laser Squad* and *UFO* introduced bravery/panic checks triggered by witnessing squadmate deaths or psychic assaults, temporarily seizing control from the player (causing berserk firing or weapon dropping) ([Canossa et al., 2014](https://gup.ub.gu.se/file/128206)). *Battle Brothers* refined morale into a dynamic **Resolve tug-of-war** (*Confident* +10% stats down to *Wavering*, *Breaking*, and *Fleeing*) where flanking surround bonuses trigger chain-rout collapses across entire bandit lines—offering a tactical win condition *orthogonal to HP depletion*.
- **Suppression & Pinning:** *Jagged Alliance 2*, *Valkyria Chronicles*, *Xenonauts*, and *MENACE* (2026 EA) decouple **neutralization** from **lethality**. Spending AP on suppressive machine-gun bursts deals minimal direct damage yet pins enemy squads in place, slashes their AP/accuracy, and enables safe flanking maneuvers—solving the "bullet-sponge HP trade" problem in gritty military sims ([Turn Based Lovers, 2026](https://turnbasedlovers.com/review/menace-early-access-review/)).
- **Wound Scars vs. Binary Permadeath:** Binary permadeath (*Fire Emblem*, *UFO*, *Star Wars Zero Company*) delivers peak drama—yet risks triggering **compulsive save-scumming** whenever an irreplaceable leveled carry dies to a 4% crit ([The Digital Antiquarian, 2020](https://www.filfre.net/2020/09/x-com/); [PC Gamer, 2026](https://www.pcgamer.com/games/strategy/star-wars-zero-company-devs-said-there-were-some-fights-about-its-story-centric-squadmates-suffering-permadeath-but-accepting-that-star-wars-is-about-loss-made-the-game-stronger/)). Era 3–4 softened this cliff via **persistent non-lethal wounds and scars** (*Battle Brothers* missing eyes/fingers, *Wildermyth* maiming and eventual retirement into legacy heroes, *XCOM 2*'s infirmary recovery forcing **roster rotation**), alongside *Fire Emblem: Three Houses*' bounded **Divine Pulse** charges.

---

## 7. Axis 6: Strategic-to-Tactical Coupling & Classical Failure Modes

The hardest engineering problem in squad tactics is rarely the battle grid—it is preventing **dominant-strategy degeneration** and **campaign collapse** when the tactical battle connects to a strategic layer (Geoscape, sector map, mercenary ledger, or roguelite node tree). Below are the six classical failure modes documented across 1988–2026:

1. **Overwatch Creep:** *Cause:* Unchecked IGOUGO turns + fog-of-war enemy pods + unlimited safe turn budgets. *Behavior:* Rational players advance 1 blue tile, put all 6 soldiers on Overwatch, End Turn, and repeat for 25 minutes—excruciatingly dull yet statistically optimal. *Cures:* Objective **turn timers** (*XCOM 2*), escalating **Alarm/Security clocks** (*Invisible, Inc.*, *Cyber Knights: Flashpoint*), **Meld canisters** (*Enemy Within*), or replacing fog-pod waiting with **active enemies/assault missions** (*MENACE*, *Gears Tactics*).
2. **Alpha-Strike Dominance:** *Cause:* Player actions scale faster than enemy HP, letting IGOUGO teams kill every activated threat before retaliation occurs. *Behavior:* Defense, smoke, armor, and healing become useless dead stats ("just stack damage and Mimic Beacons"). *Cures:* **Interleaved turn queues** (*Chimera Squad*, *Battle Brothers*), **reinforcements/waves**, **armor/suppression pacing**, or **damage-immune telegraph phases**.
3. **Pod-Activation Roulette:** *Cause:* Firaxis-style sleeping enemy squads that trigger a free scatter move upon entering a single unseen tile's sightline. *Behavior:* Moving the *last* soldier of your turn into fog risks waking 3 new enemies with zero squad AP left—creating perverse punishment for bold flanking! *Cures:* *Phantom Doctrine* / *Chimera Squad* room-breach separation, *Wildermyth*/*Battle Brothers* globally active AI, or **true Concealment stealth** (*XCOM 2*) separating scout movement from engagement onset.
4. **Inverse Difficulty Curve:** *Cause:* Tight early budgets and rookie stats paired with unbounded multiplicative end-game perks, armor tiers, and veteran accuracy. *Behavior:* Months 1–2 are terrifyingly brutal (often causing new-player churn), whereas the final third becomes an effortless victory lap (infamous in *UFO*, *XCOM EU/2*, *Mechanicus*, and *Silent Storm*'s Panzerklein drop) ([Metacritic, 2026](https://www.metacritic.com/game/warhammer-40000-mechanicus/user-reviews/); [Wikipedia, 2026](https://en.wikipedia.org/wiki/Silent_Storm)). *Cures:* **Dynamic alien mutation/adaptation** (*Phoenix Point* concept, *WotC* Chosen escalation), horizontal sidegrade loot (*Battle Brothers* famed items / *Into the Breach* power caps), and **fixed scenario pacing** (*Tactical Breach Wizards*).
5. **Death Spirals & Attrition Traps:** *Cause:* Zero-sum strategic resource feedback—losing a battle loses veteran soldiers *and* cash *and* nation funding, making the next battle strictly harder. *Behavior:* Campaigns become unwinnable hours before the game-over screen appears ("walking dead saves"). *Cures:* **Mercenary wage elasticity**, retreat/evac without full wipe (*XCOM 2*, *Battle Brothers*), **rubber-banding mission rewards / council rescue contracts**, or short roguelite run lengths (*Into the Breach*, *Fights in Tight Spaces*—1–2 hours per run!).
6. **Last-Enemy Hunt Syndrome:** *Cause:* "Eliminate all hostiles" victory condition + large maps + hiding AI. *Behavior:* Twenty minutes spent combing empty farmhouses for one panicked Sectoid ([The Digital Antiquarian, 2020](https://www.filfre.net/2020/09/x-com/)). *Cures:* **Extraction/objective wins** (*XCOM 2*, *Chimera Squad*), **automatic surrender/rout** when morale collapses (*Battle Brothers*), or **all-enemies-reveal sonar ping** after X quiet turns.

---

## 8. Comprehensive "Worked Well vs. Failed & Why" Matrix

| Mechanic / Pattern | Worked Well Exemplars | Failed / Strained Cases | Root Architectural Cause | Senior PM Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| **Granular TU / AP Pool** | *UFO* (1994), *JA2* (1999), *MENACE* (2026 EA) | Mid-2000s unpolished clones; *X-COM* Amiga AI wait times | High micro-flexibility rewards experts but explodes click count & UI clutter | Expose live AP preview + auto-stance hotkeys; cap click depth at $\le 2$ per action |
| **Two-Action ("Firaxis")** | *XCOM EU/2*, *Mario + Rabbids*, *Zero Company* (2026) | Rigid corridor clones lacking flanking/synergy tools | Streamlines onboarding & pad UX, but penalizes defensive repositioning | Pair with at least 1 tempo-breaker (free move, dash attack, team jump, or grapple) |
| **Interleaved Turn Queue** | *FFT* (1997), *Battle Brothers*, *Chimera Squad* | *The Banner Saga* (wounding beats killing exploit) | Equalizing team actions regardless of roster count creates perverse HP-chipping | Tie queue slots strictly to *living unit initiative*, not team count |
| **WEGO Simultaneous** | *Frozen Synapse* (2011), *LSN* (2002) | Single-player WEGO launches lacking ghost previews | Simultaneous timing breaks intuition without deterministic path simulation | Ship an instant "simulate ghost outcome" button before turn commit |
| **1RN Pure Probability** | *UFO*, *Battle Brothers*, *XCOM* (Legend) | Early *Fire Emblem* frustrating 1% crit wipes; mid-budget clones | Transparent honesty meets human loss aversion when permadeath hits | Use streak protection / visible graze bands, OR offer Ironman/Honest toggles |
| **2RN / Hybrid True Hit** | *Fire Emblem* GBA–*Three Houses* / *Engage* | Hidden *BATTLETECH* roll correction backlash | Skewed odds *feel* fair, but undisclosed math erodes community trust | Disclose smoothing toggle in Options ("Classic 1RN" vs. "Smoothed") |
| **Zero-RNG Telegraphed Intent** | *Into the Breach*, *Tactical Breach Wizards* | Repetitive puzzle maps lacking build variance | Perfect info swaps gambling tension for combinatorics; finite handcrafted ceiling | Pair with high-synergy knockbacks/hazards and either short roguelite runs or sharp authored comedy |
| **Free Within-Turn Rewind** | *Tactical Breach Wizards* (2024), *ItB* (1 undo) | Removes tension when paired with RNG scouting (save-scum) | Free rewind breaks fog-of-war discovery and RNG commitment | Lock rewind strictly to **pre-hidden-reveal** deterministic states until End Turn |
| **Manual Free-Aim / Ricochet** | *SteamWorld Heist I–II*, *Valkyria Chronicles* | *Phoenix Point* clunky late-game precision chores | Adds kinetic skill expression, yet demands crisp 2D/3D collision geometry | Keep projectile collisions forgiving; offer zoom-snap + controller aim-assist |
| **Hidden Hit Percentages** | *Jagged Alliance 3* (2023 immersionist praise) | Frustrated optimizationists who modded % UI back in | Obscures math to accelerate instinct play, but creates opaque failure blame | Provide qualitative confidence tiers (or an official UI toggle at launch) |
| **3D Voxel Destruction** | *Silent Storm*, *XCOM 2* cover-blasting | *Silent Storm* Panzerklein endgame; frame-rate & LOS bugs | Destruction creates legendary emergent stories but multiplies QA edge cases | Restrict full destruction to authored cover/floor props with baked navmesh updates |
| **Shared Team CP Pool** | *Mechanicus* (Cognition), *Valkyria* (CP) | *Valkyria* Scout-rush turn-1 clears for S-ranks | Concentrating every point on one hyper-mobile unit trivializes balanced squads | Enforce diminishing returns / per-unit activation fatigue or heat caps |
| **Card-Grid Combat** | *Fights in Tight Spaces*, *Trials of Fire*, *Midnight Suns* (combat) | *Midnight Suns* commercial flop (marketing + Abbey bloat) | Cards solve ability-cooldown tedium, yet carry severe F2P/deckbuilder audience bias | Prototype UI without booster-pack cues; market spatial knockback, not "deckbuilder" |
| **Turn Timers / Escalation** | *XCOM 2* (fixed Overwatch creep), *Invisible, Inc.*, *Cyber Knights* | Over-tight launch timers criticized by slow methodical players | Hard timers force forward tempo but punish defensive turtle fantasies | Make soft escalation (reinforcements, alarm levels) default over instant mission fail |
| **Locational Limb Targeting** | *Front Mission* (1995), *JA2*, *Phoenix Point* | Clunky camera/menu bloat when armor scales inconsistently | Deepens tactical agency ("cripple gun arm") if UI stays snappy | Reserve sub-targeting for bosses/elites or single-click silhouette radial menus |
| **Roster Fatigue / Scars** | *XCOM 2: WotC*, *Battle Brothers*, *Wildermyth* | Punishing double-whammy if recovery blocks progress | Prevents "A-Team only" monotony and enriches emergent storytelling | Ensure cheap reserve rookies or B-squad contracts remain viable mid-campaign |

---

## 9. Formal Architectural Design Contracts for New Tactics Titles

When greenlighting a turn-based squad tactics project in 2026, apply these **five testable engineering and PM contracts** before entering full production:

1. **The Action-Transparency Contract:** Every unit hover must reveal (a) exact remaining action currency after moving, (b) cover/elevation deltas, (c) enemy LoS / reaction-fire threat lines, and (d) whether the move commits irreversibly (fog reveal / pod wake / no undo).
2. **The Anti-Stall Tempo Contract:** No mission should admit a zero-cost optimal strategy of "advance 1 tile + Overwatch." At least one anti-stall force—soft alarm escalation, flanking loot timers, suppression mechanics, or aggressive AI—must reward calculated forward momentum.
3. **The Variance-Legibility Contract:** Pick *one* honest probability contract early: **(A)** transparent RNG with Graze/armor buffering, **(B)** deterministic telegraphed intent with displacement verbs, or **(C)** physicalized manual aim. Never mix hidden unannounced roll-fudging with Ironman stakes.
4. **The Anti-Spiral Recovery Contract:** A single bad turn or lost veteran must hurt emotionally without mathematically soft-locking a 30-hour campaign. Validate via headless bot runs that losing 25% of squad value in Act I remains recoverable via mission selection, retreats, or roster elasticity.
5. **The Input-Parity Contract:** Grid topology, camera rotation, undo hotkeys, and shot-confirmation flows must pass Steam Deck/gamepad testing inside the first 90-day vertical slice—retrofitting free-aim or TU menus onto gamepads post-launch consistently stalls console port quality (see Chapter 10).

---

## References

1. Canossa, A., Björk, S., & Mark, J. (2014). *X-COM: UFO Defense vs. XCOM: Enemy Unknown — Using Gameplay Design Patterns to Understand Game Remakes*. FDG 2014. https://gup.ub.gu.se/file/128206
2. Fire Emblem Wiki (2026). *True hit*. https://fireemblemwiki.org/wiki/True_hit
3. GameBrief (2026). *Tactical Breach Wizards review: Tom Francis' tactics classic*. https://www.gamebrief.net/blog/tactical-breach-wizards-review-2026
4. GameSpot (2019). *Phoenix Point Review — The Life Aquatic*. https://www.gamespot.com/reviews/phoenix-point-review-the-life-aquatic/1900-6417382/
5. Jagged Alliance Wiki (2026). *Jagged Alliance 3*. https://jaggedalliance.fandom.com/wiki/Jagged_Alliance_3
6. Metacritic (2026). *Gears Tactics Critic Reviews*. https://www.metacritic.com/game/gears-tactics/critic-reviews/
7. Metacritic (2026). *Warhammer 40,000: Mechanicus User Reviews*. https://www.metacritic.com/game/warhammer-40000-mechanicus/user-reviews/
8. PC Gamer / Litchfield, T. (2026). *Star Wars Zero Company permadeath coverage*. https://www.pcgamer.com/games/strategy/star-wars-zero-company-devs-said-there-were-some-fights-about-its-story-centric-squadmates-suffering-permadeath-but-accepting-that-star-wars-is-about-loss-made-the-game-stronger/
9. PCGamesN (2018). *Mutant Year Zero: Road to Eden scores*. https://www.pcgamesn.com/mutant-year-zero-road-to-eden/Mutant-year-zero-score-round-up
10. Reddit / r/Battletechgame (2018). *To-hit chances as displayed are not legitimate [GetCorrectedRoll disassembly]*. https://www.reddit.com/r/Battletechgame/comments/8gav8n/tohit_chances_as_displayed_are_not_legitimate/
11. Reddit / r/Xcom (2024). *Why is XCOM the only game with a "BS RNG" reputation?*. https://www.reddit.com/r/Xcom/comments/1durnns/why_is_xcom_the_only_game_with_a_bs_rng_reputation/
12. RPGamer (2024). *Valkyria Chronicles: A Retrospective*. https://rpgamer.com/2024/09/valkyria-chronicles-a-retrospective/
13. Shacknews (2017). *Into the Breach Preview: FTL's Creators Pit Mechs Against Aliens*. https://www.shacknews.com/article/99108/into-the-breach-preview-ftls-creators-pit-mechs-against-aliens-in-post-apocalyptic-warfare
14. Steam (2026). *Cyber Knights: Flashpoint*. https://store.steampowered.com/app/1021210/Cyber_Knights_Flashpoint/
15. Steam (2026). *Fights in Tight Spaces*. https://store.steampowered.com/app/1265820/Fights_in_Tight_Spaces/
16. Steam (2026). *MENACE*. https://store.steampowered.com/app/2432860/MENACE/
17. SteamDB (2026). *SteamWorld Heist II*. https://steamdb.info/app/2396240/
18. The Digital Antiquarian / Maher, J. (2020). *X-COM*. https://www.filfre.net/2020/09/x-com/
19. Turn Based Lovers (2026). *MENACE Early Access Review*. https://turnbasedlovers.com/review/menace-early-access-review/
20. Wikipedia (2026). *Final Fantasy Tactics*. https://en.wikipedia.org/wiki/Final_Fantasy_Tactics
21. Wikipedia (2026). *Frozen Synapse*. https://en.wikipedia.org/wiki/Frozen_Synapse
22. Wikipedia (2026). *Laser Squad Nemesis*. https://en.wikipedia.org/wiki/Laser_Squad_Nemesis
23. Wikipedia (2026). *Silent Storm*. https://en.wikipedia.org/wiki/Silent_Storm
24. Wikipedia (2026). *SteamWorld Heist*. https://en.wikipedia.org/wiki/SteamWorld_Heist
25. Wikipedia (2026). *Tactical role-playing game*. https://en.wikipedia.org/wiki/Tactical_role-playing_game
26. Wikipedia (2026). *The Banner Saga*. https://en.wikipedia.org/wiki/The_Banner_Saga
27. Wikipedia (2026). *Valkyria Chronicles (video game)*. https://en.wikipedia.org/wiki/Valkyria_Chronicles_(video_game)
28. Wikipedia (2026). *XCOM*. https://en.wikipedia.org/wiki/XCOM

---

[← Topic Index](../README.md) | [← Previous](./01_history_of_genre.md) | [Next →](./03_critical_game_compendium.md)
