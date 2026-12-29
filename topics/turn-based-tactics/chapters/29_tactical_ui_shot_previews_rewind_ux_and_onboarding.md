[← Topic Index](../README.md) | [← Previous](./28_art_styles_camera_projections_and_tactical_readability.md) | [Next →](./30_platforms_dual_input_ergonomics_and_steam_deck_ux.md)

# Chapter 9: Tactical UI/HUD Telemetry, Shot-Preview Math, Undo/Rewind State UX & Onboarding

*A turn-based tactics game is fundamentally a **decision-support instrument wrapped in fiction**. Players spend 70–85% of their session not executing reflexes, but interrogating a state space: how far can she move, who sees that tile, what breaks if I knock him left, and what happens if I fat-finger the click? When that instrument hides critical rules, lies in its previews, or punishes experimentation with loading screens, players abandon brilliant combat math out of sheer cognitive fatigue.*

This chapter builds a practical UX architecture for modern tactics games—comparing **diegetic world-space telemetry** against **spreadsheet HUD chrome**, dissecting **shot-preview honesty** across deterministic, simultaneous-turn, and hidden-percentage paradigms, classifying **Undo/Rewind depth** as an intentional psychological lever, diagnosing **animation-speed fatigue**, and mapping how landmark games onboard interlocking systems inside the opening 15 minutes.

---

## 1. The Tactical UI Telemetry Stack: Diegetic vs. Spreadsheet HUDs

Every turn-based tactics engine exposes the same underlying simulation state through five progressively abstract presentation layers. Great UI engineering keeps **80% of moment-to-moment decisions** in Layers 1–3 (anchored directly inside the 3D/isometric world) and reserves Layer 4–5 panels strictly for inspection, loadout planning, and confirmation.

```mermaid
flowchart TD
    sim["Layer 0: Authoritative Simulation State (HP, AP, LoS, Armor, AI Intent, Seed)"] --> world["Layer 1: Diegetic World Signifiers (Posture, Laser Sights, Cracked Props, Damaged Armor)"]
    world --> overlay["Layer 2: Spatial Grid Overlays (Move Envelope, Cover Shields, Overwatch Cones, Push Arrows)"]
    overlay --> preview["Layer 3: Hover / Target Preview Engine (Damage Pips, Kill Skull, Foresight Ghost, CTH Breakdown)"]
    preview --> chrome["Layer 4: Minimalist Screen-Edge Chrome (Turn Order, Ability Rail, Objectives, Reset/Undo)"]
    chrome --> confirm["Layer 5: State-Transition Gate & Undo Stack (Execute -> Commit / Rewind -> Log)"]
```

### 1.1 Pips vs. Integers: Health, Armor & Fatigue Readability

Choosing **discrete pips** versus **exact integers** changes how fast players perform mental lethal arithmetic:
- **Discrete Health Pips (`1–12` HP scale):** [*Into the Breach*](./17_into_the_breach.md), [*Tactical Breach Wizards*](./22_tactical_breach_wizards.md), and [*XCOM: Enemy Unknown*](./13_xcom_enemy_unknown.md) subdivide HP bars into chunky visual blocks. A player sees *"3 orange pips minus 2 blue attack pips = 1 survivor, push into wall for lethal!"* in under 300 milliseconds—zero subtraction needed.
- **Integers + Dual-Pool Bars (`30–150+` HP scale):** Simulation-heavy titles like [*Battle Brothers*](./16_battle_brothers.md) (head armor `0/0`, body armor `30/30`, HP `60/60`, Fatigue `0/106`), *Xenonauts 2* (`20` armor shield, `67` HP, `100` morale), and [*Jagged Alliance 3*](./21_jagged_alliance_3.md) rely on larger integer scales because armor degradation, bleed ticks, and weapon penetration produce fractional results that shatter tiny pip grids. Best practice: **pair numeric values inside selected-unit inspection cards with clean proportional bars overhead** so the macro board remains scannable.
- **Animated Micro-Tooltips (*Into the Breach*'s Breakthrough):** In playtesting *Into the Breach*, Subset Games co-founder **Justin Ma** discovered that three-sentence weapon descriptions left playtesters staring blankly and saying *"What?"* ([Game Developer, 2018](https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)). Their solution—which Ma called *"the most important decision we made"* and **Matthew Davis** echoed in post-launch interviews and his **GDC 2019 Design Postmortem**—was **animated in-tooltip weapon demos** running live mini-tiles using the currently hovering Mech to show push, pull, flip, or smoke behavior ([Game Developer, 2019](https://www.gamedeveloper.com/design/video-how-subset-games-designed-i-into-the-breach-i-); [GDC YouTube, 2019](https://www.youtube.com/watch?v=s_I07Iq_2XM); [Newsweek, 2018](https://www.newsweek.com/entertainment/video-games/breach-mods-soundtrack-mobile-nintendo-860670)). If a mechanic takes more than 12 words to explain, animate it in 2 seconds instead.

### 1.2 Spatial Threat Signifiers: Laser Sightlines, Overwatch Cones & Flanking Shields

Modern tactics games have largely retired "memorize enemy facing in your head" in favor of **live world-space lines of threat**:

![Tactical Breach Wizards glowing red enemy laser sightline lock-on](../screenshots/tactical_breach_wizards_03.jpg)
*Figure 9.1: HUD-cropped in-engine combat frame from **Tactical Breach Wizards** (Steam App 1043810). Note the unmistakable **diegetic threat language**: a heavy riot-armored enemy gunner projects a blazing dual red laser sightline directly onto the player wizard's orange backpack across crate cover, instantly communicating lethal lock-on without a single popup tooltip, while the blue-vested ally stands clear of the beam.*

- **Threat Sightlines (*TBW*, *Invisible, Inc.*):** Figure 9.1 exemplifies zero-text threat readability—bright glowing beams cut straight from enemy visor to locked target, instantly showing *who threatens whom* during puzzle choreography.
- **Overwatch Zone Painting:** Legacy *X-COM* kept reaction-fire eligibility hidden behind invisible Time-Unit reserves. Modern games (*JA3*, [*MENACE*](./23_menace.md), *Gears Tactics*) paint semi-transparent ground cones so players know *exactly* where an ambush triggers before moving a single foot.
- **Hover-Path Flanking Previews:** Never reveal that a tile is flanked *after* the soldier sprints there. In [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md) (and *Mod: Gotcha Again* expansions of it), hovering any candidate tile displays **predicted red/yellow sightline chevrons** and **enemy flanking shields** *from that destination*—preventing cruel accidental "I couldn't tell that pillar blocked sight" blunders.

### 1.3 Pre-Mission Environmental Telemetry (*Into the Breach*)

Tactical clarity begins **before Turn 1**. Justin Ma emphasized cutting *"cool ideas"* and complex firing patterns whenever playtesters could not parse board state instantly ([Game Developer, 2018](https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)). Figure 9.2 illustrates how *Into the Breach* compresses an entire mission contract—environmental hazards, grid stakes, turn threat, and bonus objectives—onto one zero-scroll screen before deployment.

![Into the Breach Reclamation Zone pre-mission preview telemetry](../screenshots/into_the_breach_03.jpg)
*Figure 9.2: Pre-mission briefing screen from **Into the Breach** ([Steam App 590380](https://store.steampowered.com/app/590380/), PC Steam store frame). Across one crisp panel, players inspect the exact `8×8` **Reclamation Zone** isometric miniature (showing mountain chokes, water channels, green acid tiles, and three red-arrow Vek spawn cracks), `A.C.I.D. STORMS` warning icon, two starred bonus objectives (`Destroy the ACID Storm Controller`, `Destroy 2 Vek Egg Sacks`), and the top persistent strategic bar (`POWER GRID` orange pips, `GRID DEFENSE 15%`, `5321` civilians).*

Notice what *is* and *isn't* shown: players immediately see **which objectives share the board**, **where the first Vek emerge**, and **how close the Power Grid stands to defeat**—without burying them in lore paragraphs. Compare this with deck-builder tactics like *Fights in Tight Spaces* (Figure 9.3), which keeps mission telemetry pinned top-right while offloading **damage, range, push direction, and combo resource gating** onto self-contained iconographic cards along the bottom edge.

![Fights in Tight Spaces minimalist card HUD and knockback pills](../screenshots/fights_in_tight_spaces_02.jpg)
*Figure 9.3: Combat frame from **Fights in Tight Spaces** ([Steam App 1265820](https://store.steampowered.com/app/1265820/), PC Steam capture with Xbox controller glyphs `LT`/`RT`). Black-vs.-red high-contrast figures fight on a pale grid while the bottom fanned card hand encodes range, damage, push direction, and resource cost entirely as compact pills (`Step`, `Quick Kick` `1-1` / `4` dmg / push `1`, `Combo Finisher` gated by 3-combo pip counter for `8` dmg, `Long Strike` `1-2` / `6` dmg, `Emergency Move`). Top-right tracks turn count and bonus goals (`Collect the briefcase in 4 turns`, `Knock 2 enemies out of the arena`).*

---

## 2. Shot-Preview Honesty: Four Competing Contracts

Nothing erodes player trust faster than a **dishonest shot preview**—promising `6` damage and leaving an enemy at `1 HP` due to hidden rounding, or failing to flag that an explosion will knock an ally off a cliff. Modern games split into four distinct preview contracts depending on whether uncertainty is *solved*, *tested*, *quantified*, or *intentionally obscured*.

| Preview Contract | Anchor Titles | What the UI Reveals Pre-Commit | Psychological Effect | Core Failure Risk |
| :--- | :--- | :--- | :--- | :--- |
| **1. Exact Deterministic Preview** | [*Into the Breach*](./17_into_the_breach.md), [*Fights in Tight Spaces*](./02_mechanics_taxonomy.md) | Blinking HP loss pips, exact knockback arrows, bump `+1` collisions, lethal skull/crack overlays, turn-order badges | Zero betrayal; empowers crisp multi-step chain math | If a **secondary chain reaction** (acid spread, mine, falling rock) is omitted from the preview, players feel cheated |
| **2. Non-Committal Simulation Sandbox ("Foresight" / "Test")** | [*Tactical Breach Wizards*](./22_tactical_breach_wizards.md) (`Foresight` + `Rewind`), [*Frozen Synapse*](./12_frozen_synapse.md) (`Test` / Simulate Turn) | Plays out **full physics/movement/reaction animations** inside a ghost timeline before committing orders | Transforms anxiety into *creative stunt choreography*; ideal for simultaneous-turn or combo-heavy breach rooms | In *Frozen Synapse*, testing against an *unknown* opponent only verifies your own sightlines—creating an expectation gap for novices |
| **3. Quantified Probability Breakdown** | [*XCOM: Enemy Unknown*](./13_xcom_enemy_unknown.md), [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md), [*Battle Brothers*](./16_battle_brothers.md), [*MENACE*](./23_menace.md) | Exact hit `%` + itemized modifiers (`+20% High Ground`, `-40% Full Cover`), damage min–max band, crit `%` | Transparent expected-value decisions; supports risk-management mastery | **"The 95% Miss"** fallacy: human perception expects `90%+` to mean certainty, breeding rage reloads (see [Chapter 4](./24_rng_probability_psychology_and_deterministic_intent.md)) |
| **4. Hidden-Percentage Qualitative ("By Feel")** | [*Jagged Alliance 3*](./21_jagged_alliance_3.md) *(default vanilla)* | Shows body-part reticle circles (`Head`, `Torso`, `Arms`, `Legs`, `Groin`) + positive/negative modifier tags, **no raw `%` number** | Discourages spreadsheet min-maxing; restores gritty chaotic immersion | Alienates Excel-minded tactics veterans who immediately install **"Show Chance to Hit"** mods |

### 2.1 Case Contrast: *Tactical Breach Wizards* "Foresight" vs. *Frozen Synapse* "Test"

In **simultaneous-turn (WEGO)** games like [*Frozen Synapse*](./12_frozen_synapse.md) (2011), players cannot intuit how a 5-second sprint intersects a patrolling shotgunner simply by eyeballing static lines. Mode 7 therefore built a **`Test` simulation** button: players drag hypothetical orders onto *both* their own squad and presumed enemy units to watch the exact ballistic resolution unfold before hitting **`Prime` / Submit**. That sandbox solves geometric uncertainty without spoiling the opponent's secret move—turning *Frozen Synapse* into pure mind-game engineering.

Thirteen years later, Tom Francis's [*Tactical Breach Wizards*](./22_tactical_breach_wizards.md) (2024) distilled that same impulse into single-player deterministic puzzle combat. In his original **2018 design pitch**, Francis framed the core loop around *acting and rewinding until satisfied*: *"you tell one wizard where to move and shoot, they do it, then you rewind and give the next one orders... you can play out a turn as many times as you like before you commit"* ([Pentadact, 2018](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)). Crucially, the shipped game pairs infinite free Rewind with **non-committal `Preview Turn` / `Foresight`**—so clicking **`End Turn`** never surprises you with an unexpected Predictive Bolt or knocked-open door ([Steam Store, 2026](https://store.steampowered.com/app/1043810/Tactical_Breach_Wizards/)).

### 2.2 Why *Jagged Alliance 3* Intentionally Hid the Hit-Chance Percentage

If *TBW* maximizes transparency, Haemimont Games took a provocative gamble in [*Jagged Alliance 3*](./21_jagged_alliance_3.md) (2023). In **DevDiary #6 (*Combat, Part One*)**, lead designer **Boian Spasov** explained that the team experimentally **hid the numerical chance-to-hit (`%`)** while keeping qualitative modifier chips (range, stance, cover, aiming AP, wounds) visible—and observed a dramatic behavioral shift ([Gazette du Wargamer, 2023](https://www.wargamer.fr/jagged-alliance-3-sixieme-dev-diary/)). Players engaged with terrain geometry *"by feel,"* tolerated wild gunfights better without raging over a `78%` miss, and earned **original *Jagged Alliance* creator Ian Curry's explicit endorsement** ([Gazette du Wargamer, 2023](https://www.wargamer.fr/jagged-alliance-3-sixieme-dev-diary/)). Wisely, Haemimont shipped **day-one mod hooks** specifically permitting players to toggle visible hit-chance percentages back on—acknowledging honestly that *"hiding CTH will never sit right with some players"* while protecting the vanilla aesthetic! That dual posture (**strong opinionated default + sanctioned escape valve**) is textbook Senior PM UX diplomacy.

---

## 3. Undo, Reset Turn & Infinite Rewind UX: Designing the Forgiveness Curve

Historically, hardcore tactics treated `Undo` as heresy—forcing every accidental misclick into an all-or-nothing Ironman tragedy or a slow `F9` quickload ritual. Modern design recognizes **five distinct rewind depths**, each tuning a completely different psychological contract between tension, creativity, and misclick forgiveness.

```mermaid
flowchart TD
    d0["Tier 0: Zero Undo (Strict Ironman / Classic X-COM)"] --> d1["Tier 1: Misclick Confirm Gate (Double-click / Hold-to-commit)"]
    d1 --> d2["Tier 2: Free Pre-Info Undo Move (ItB Undo Move, Fire Emblem non-RNG)"]
    d2 --> d3["Tier 3: Finite Rewind Charges (ItB 1x Reset Turn, Invisible Inc. Rewind, FE Divine Pulse)"]
    d3 --> d4["Tier 4: Infinite Within-Turn Rewind (Tactical Breach Wizards)"]
    d4 --> d5["Tier 5: Full Encounter Restart / Multi-Slot Manual Saves"]
```

| Undo / Rewind Tier | Representative Titles | What Can Be Rewound? | Impact on **Tension** | Impact on **Creative Play** | Exploitation / Save-Scum Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 0: Strict No-Undo** | *UFO* Ironman, [*Battle Brothers*](./16_battle_brothers.md) Ironman, *XCOM* Ironman | Nothing (auto-saves after every move/roll) | **Maximum** visceral dread; legendary streamer drama | Discourages risky combos; favors conservative overwatch crawl | Zero — *except* brutal **rage-quit risk** from fat-finger misclicks! |
| **Tier 1: Confirm Gate** | [*XCOM*](./13_xcom_enemy_unknown.md) movement/grenade confirm, *Val. Chronicles* aim lock | Prevents accidental commit before simulation starts | Preserves full Ironman stakes | Low — merely removes hardware/input error | Zero |
| **Tier 2: Pre-Info `Undo Move`** | [*Into the Breach*](./17_into_the_breach.md) (`Undo Move`), *Gloomhaven*-style digital mods | Refunds a move **only while zero new RNG/fog info is revealed** | **Zero loss of tension**! Pure input forgiveness | High — players test sightlines/ranges physically on the board | **Zero** (cannot fish for new intel or crit seeds!) |
| **Tier 3: Finite Rewind Charges** | *Into the Breach* (`1× Reset Turn`), [*Invisible, Inc.*](./14_invisible_inc.md) (`Rewind`), *Fire Emblem* (*Mila's Turnwheel* / *Divine Pulse*) | Rolls back an entire turn (including revealed enemies/rolls) using scarce charges | High *strategic* tension ("Do I burn my last rewind here?") | Moderate — encourages one bold gamble per mission | Controlled — *FE* critics note **excessive charges** (`10+` Divine Pulses) erase permadeath dread ([Medium, 2020](https://medium.com/@lfalbuquerque90/milas-turnwheel-how-more-forgiving-design-made-me-play-fire-emblem-f6c40ad4668e)) |
| **Tier 4: Infinite Within-Turn Rewind** | [*Tactical Breach Wizards*](./22_tactical_breach_wizards.md) (`Rewind` button) | Unlimited step-by-step undo back to start of current turn | Shifts dread from *survival loss* to **Confidence Goal mastery** | **Peak** — players choreograph wild 4-unit Rube Goldberg chains! | Works **only** with **deterministic** (zero-RNG) combat; breaks RNG games immediately |
| **Tier 5: Full Encounter Restart / Multi-Slot Saves** | [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md) non-Ironman, [*JA3*](./21_jagged_alliance_3.md), *FFT* | Arbitrary historical checkpoints | Low (self-policed "honestman" honor codes) | High *only* for players willing to eat loading-screen latency | High — manual save-scumming turns `20%` Hail Mary shots into tedious 6-load loops |

### 3.1 Separating "Misclick Forgiveness" from RNG Scumming

Even before designing *Tactical Breach Wizards*, Tom Francis articulated this exact boundary while playing *XCOM* in 2017: *"I allow myself to save and load any time I want to check 'how does X work?' or 'if I was there, could I do Y?', **but not to undo bad luck**"* ([Pentadact, 2017](https://www.pentadact.com/2017-09-14-a-leftfield-solution-to-an-xcom-disaster/)). Translating Francis's rule directly into game-state engineering yields a rock-solid standard for **any** tactics game with fog-of-war or RNG:
1. **Allow Free `Undo Move` Whenever `InfoGained == false && RngConsumed == false`:** If a soldier moves from tile `(3,4)` to `(3,6)` and reveals zero new fog tiles, zero traps, and zero reaction shots, locking them out of stepping back to `(3,4)` punishes *pointer errors*, not tactical judgment.
2. **Use Fixed Deterministic RNG Seeds on Rewind:** When finite turn rewinds (*Invisible, Inc.*, *Fire Emblem*) *do* allow rewinding past dice rolls, **persist the PRNG sequence** (saving the RNG index per action) so repeating the exact same `65%` shot produces the exact same miss—forcing players to *change their tactical plan*, never pull a slot-machine lever until it crits.
3. **Internalize Save-Scumming into Scarcity Mechanics:** On *Roguelike Radio* Episode 111, Klei developers explicitly explained that *Invisible, Inc.*'s finite **`Rewind`** feature was built to **internalize save-scumming as a balanced tactical resource**—complemented by what Tom Francis praised as a **wide failure spectrum** (noticed → seen → knocked out → carried to exit → left behind) that keeps runs tense without hard `Game Over` screens ([Roguelike Radio, 2015](http://www.roguelikeradio.com/2015/12/episode-111-invisible-inc.html); [Pentadact, 2014](https://www.pentadact.com/2014-12-29-what-works-and-why-invisible-inc/); [Game Developer, 2019](https://www.gamedeveloper.com/design/lesson-the-problems-of-modern-stealth-design-and-how-invisible-inc-solves-them)).
4. **Ironman Save Hygiene:** Never tie Ironman achievements exclusively to a fragile single save slot without **separate crash-recovery backups** (rotating `prev_turn.sav`) and **pre-commit UI confirmations** for irreversible self-harm (e.g., walking through fire, blowing up your own cover, ending a turn with unused AP). Nothing poisons Steam reviews faster than a corrupted 30-hour Ironman save!

---

## 4. Pacing Friction: Enemy-Turn Animation Speed & Camera-Snap Fatigue

In a 20-turn firefight featuring 14 enemies, **2.5 seconds of redundant camera pan, idle pause, and recoil settle per hostile equals nearly 12 minutes of dead waiting per mission.** That silent tax breaks flow far more ruthlessly than hard difficulty spikes.

Consider [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md) (2016): despite Firaxis later shipping an official **"Zip Mode"** speed toggle, one of the most subscribed quality-of-life mods in Steam Workshop history remained BlueRaja's ***Stop Wasting My Time*** (and Musashi's successor ***Still Stop Wasting My Time***)—which stripped silent post-shoot delays, redundant target lock-on pauses, and awkward dramatic framing dead-time without even accelerating unit animation playback unnaturally ([Steam Workshop, 2016](https://steamcommunity.com/sharedfiles/filedetails/?id=620600092); [Steam Workshop, 2019](https://steamcommunity.com/sharedfiles/filedetails/?id=1793418015)). The lesson is universal across the genre: **dramatic pacing delights on Turn 1 and grates by Hour 20.**

**Four Non-Negotiable Pacing Controls for Modern Tactics:**
1. **Discrete Speed Multipliers (`1×`, `1.5×`, `2×`, Instant):** Expose an always-visible HUD toggle (not buried 3 sub-menus deep) alongside independent sliders for **enemy movement speed** vs. **attack animation speed** (*Triangle Strategy* and *Battle Brothers*' modern patches excel here).
2. **Parallel Enemy Resolution for Off-Screen / Non-Lethal Moves:** If three AI melee units sprint through fog toward your squad line, animate them **simultaneously** rather than serially waiting for each grunt to jog 6 tiles one at a time.
3. **Kill the Camera-Snap Whip:** Never yank the player's camera back to a unit simply because a turn finished or an enemy *failed* to act. Only pan automatically for **new contact, incoming damage, or critical state shifts**—and allow instant scroll-override (`free-cam cancels follow`).
4. **Skip-Dead-State Audio/Barks:** Mute repeated "Moving out!" voice lines when the same soldier dashes twice or during `2×` turbo turns.

---

## 5. Onboarding Complex Tactical Rules in the First 15 Minutes

Turn-based tactics asks more upfront rule literacy than almost any consumer genre—action economies, cover, flanking, line-of-sight, verticality, status effects, *and* strategic resource loops. Comparing four landmark onboarding playbooks reveals exactly when scripted tutorials succeed versus when they choke retention:

| Game & Opening Sequence | Minutes 0–5 | Minutes 5–15 | Optional Skip? | Verdict / Primary Strength & Risk |
| :--- | :--- | :--- | :--- | :--- |
| ***XCOM: Enemy Unknown* — *Operation Devil's Moon*** (2012) | Fully scripted German street firefight; Central forces **exact tiles** (`yellow arrows`), demonstrating move, cover, dash, and grenades ([XCOM Wiki, 2026](https://xcom.fandom.com/wiki/Operation_Devil%27s_Moon); [XCOM Archive, 2026](https://xcom-archive.fandom.com/wiki/Operation_Devil%27s_Moon)) | Delta 3, Delta 1, and Delta 4 **die on rails**—viscerally teaching mind control, fog ambushes, and permadeath | **Yes** *(toggle checkbox at new game)* | **Iconic mass-market hook.** Funded by extra 2K resources late in dev ([Game Developer, 2017](https://www.gamedeveloper.com/design/classic-postmortem-i-xcom-enemy-unknown-i-which-turns-5-today)); *risk*: zero freedom if you forget to toggle off on replays |
| ***XCOM 2* — *Operation Gatecrasher*** (2016) | Optional scripted tutorial (*Gatecrasher* monument sabotage with forced squad losses) **OR** freeform live drop ([XCOM Wiki, 2026](https://xcom.fandom.com/wiki/Operation_Gatecrasher_(Sabotage_ADVENT_Monument,_XCOM_2))) | Introduces **Concealment**, rooftop ambushes, timed objectives, and immediate Avenger extraction | **Yes** *(distinct Tutorial off/on switch)* | **High veteran replayability**, though un-tutorialed *Legend/Ironman Gatecrasher* is notorious for brutal rookie RNG swings |
| ***Into the Breach* — Island 1 Archive** (2018) | Drops directly onto **a live `8×8` board**—zero forced-rail cutscene! Animated tooltip icons teach punch/artillery/push instantly ([Game Developer, 2018](https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)) | Complete 1–2 crisp 5-turn skirmishes teaching Vek intent blocking, bump damage, and Power Grid loss | *No tutorial gate needed* (optional brief tips) | **Gold-standard low-friction onboarding.** Players experience "Aha!" push-into-water combo in <90 seconds |
| ***MENACE* — Sept 2025 Demo & Official Guide** (2025–2026 EA) | Public **playable Pirate Operation vertical slice** holding back strategic starmap so players master squad supply, suppression & combined arms immediately ([MENACE Demo, 2025](https://store.steampowered.com/app/2432870/MENACE_Demo/)) | Backed by **6 live demo balance patches** (`v0.5.5–v0.5.10`) plus an **official Steam Community walkthrough video** ([Steam News v0.5.6, 2025](https://store.steampowered.com/news/app/2432860/view/542243728060843387); [Steam News v0.5.10, 2025](https://store.steampowered.com/news/app/2432860/view/655961606822299810); [Steam Community Guide, 2025](https://steamcommunity.com/app/2432860/discussions/0/598538723409518204/)) | Demo-first design; open play in EA | **Pro-tier complex-sim onboarding.** Still relies more on text/video explanation than *ItB*'s animated micro-tooltips—leaving room for steeper churn among casual XCOM cross-overs |

**The "15-Minute Rule" Synthesis:** Never dump a multi-panel PDF popup explaining Action Points, Armor Shred, Morale, *and* Initiative before Turn 1 ends. Sequence onboarding into **three 5-minute beats**:
- **Beat 1 (Min 0–5 — One Verb + Instant Payoff):** Move into cover, trigger **one juicy signature combo** (a knockback defenestration in *TBW*, a push-into-water drown in *ItB*, a frag-grenade wall blast in *XCOM*). Let players feel clever before explaining math.
- **Beat 2 (Min 5–10 — One Threat + Telegraph):** Introduce **one distinct enemy intent/hazard** (a red sniper beam, a burrowing Vek targeting a grid building, a suppressing MG nest) and teach **the exact visual signifier** predicting it.
- **Beat 3 (Min 10–15 — One Meaningful Failure Choice):** Put a **secondary objective or recoverable scar** on the table (protect civilians vs. finish the boss; lose armor vs. retreat). *Save base-building spreadsheets, skill trees, and research webs until **after** Mission 1's victory high!*

### 5.1 Four Silent UI Anti-Patterns & How to Playtest Them

Even well-funded tactics releases stumble over subtle information-architecture leaks that only appear after players pass Hour 5:
1. **Uninspectable Enemy Buffs & Perk State:** One of the sharpest frustrations players raise in tactical Steam reviews occurs when enemies display mystery status icons or allies swap classes dynamically with **no quick hover card** explaining active buffs, resistances, or unlocked passives mid-mission. Every icon rendered on screen must be inspectable in ≤1 hover/tap!
2. **Modal Traps Blocking Board Context:** Never pop an opaque full-screen level-up card or ability picker that hides the tactical map while asking players to choose *"Upgrade Range +1 vs. Damage +1"*. Use **translucent side-drawers** or allow free camera peeking so decisions stay spatially grounded.
3. **Click-Depth Taxation on Routine Verbs:** Count clicks per turn across a 6-unit squad: selecting unit → clicking Move → clicking destination → confirming → clicking Attack → clicking weapon → clicking enemy → confirming creates **48 clicks per turn**; smart defaults (hover-move preview, pre-selected primary weapon, auto-advance to next unit with AP) cut that in half without hiding tactical depth.
4. **Silent "Blind-Playtest" Verification Protocol:** Put 5 first-time genre-adjacent players on your vertical slice with **zero verbal coaching**. Record the exact timestamp where they ask *"Wait, why didn't he shoot?"*, *"Can he see me behind that box?"*, or *"Did I accidentally end my turn?"* Every verbal question is a **missing Layer 1–3 world signifier**—fix the visual language, never patch over it with an extra tutorial text box!

---

## 6. Actionable UI/UX Checklist for Vertical Slices

1. **Audit Every Tooltip Over 12 Words:** Replace prose mechanics explanations with **animated micro-diagrams** (or live board ghosting) modeled on *Into the Breach*.
2. **Ship Tier-2 `Undo Move` Day 1 — Even in Ironman:** Refund moves that reveal zero new information; persist PRNG seeds on finite rewinds to kill slot-machine scumming without punishing misclicks.
3. **Never Hide Secondary Chain Reactions in Previews:** If a knockback triggers a mine, fire barrel, bump damage, *and* pit drop, **every link** must highlight simultaneously in Layer 3 preview before the click.
4. **Bake Speed Multipliers (`1× / 2× / Skip`) Into Your Turn State Machine Early:** Adding `Time.timeScale` hacks after animations are tightly coupled to audio cues breeds desync bugs; build event-duration scalars directly into your action queue from Sprint 1.
5. **Offer Opinionated Defaults + Power-User Escape Valves:** Follow *Jagged Alliance 3*'s lesson—ship your bold artistic/UX vision unapologetically (hidden `%`, minimal HUD, or full math), and expose toggles/mod hooks for veterans who demand raw spreadsheets.

---

## References

1. Game Developer. (2018). *Into the Breach dev on UI design: 'Sacrifice cool ideas for the sake of clarity every time'*. [https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-](https://www.gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)
2. Game Developer. (2019). *Video: How Subset Games designed Into the Breach (GDC 2019 Postmortem)*. [https://www.gamedeveloper.com/design/video-how-subset-games-designed-i-into-the-breach-i-](https://www.gamedeveloper.com/design/video-how-subset-games-designed-i-into-the-breach-i-)
3. GDC / Davis, M. (2019). *Into the Breach Design Postmortem* [YouTube]. [https://www.youtube.com/watch?v=s_I07Iq_2XM](https://www.youtube.com/watch?v=s_I07Iq_2XM)
4. Newsweek. (2018). *'Into the Breach' Devs Talk Mods, Soundtrack And The Future*. [https://www.newsweek.com/entertainment/video-games/breach-mods-soundtrack-mobile-nintendo-860670](https://www.newsweek.com/entertainment/video-games/breach-mods-soundtrack-mobile-nintendo-860670)
5. Francis, T. (2018). *Pitch: Tactical Breach Wizards*. Pentadact. [https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/](https://www.pentadact.com/2018-02-02-pitch-tactical-breach-wizards/)
6. Francis, T. (2017). *A Leftfield Solution To An XCOM Disaster*. Pentadact. [https://www.pentadact.com/2017-09-14-a-leftfield-solution-to-an-xcom-disaster/](https://www.pentadact.com/2017-09-14-a-leftfield-solution-to-an-xcom-disaster/)
7. Francis, T. (2014). *What Works And Why: Invisible Inc*. Pentadact. [https://www.pentadact.com/2014-12-29-what-works-and-why-invisible-inc/](https://www.pentadact.com/2014-12-29-what-works-and-why-invisible-inc/)
8. Game Developer. (2019). *Lesson: The Problems of Modern Stealth Design, and How Invisible Inc. Solves Them*. [https://www.gamedeveloper.com/design/lesson-the-problems-of-modern-stealth-design-and-how-invisible-inc-solves-them](https://www.gamedeveloper.com/design/lesson-the-problems-of-modern-stealth-design-and-how-invisible-inc-solves-them)
9. Roguelike Radio. (2015). *Episode 111: Invisible Inc*. [http://www.roguelikeradio.com/2015/12/episode-111-invisible-inc.html](http://www.roguelikeradio.com/2015/12/episode-111-invisible-inc.html)
10. Spasov, B. / Gazette du Wargamer. (2023). *Jagged Alliance 3: DevDiary 6 — Combat, Part One*. [https://www.wargamer.fr/jagged-alliance-3-sixieme-dev-diary/](https://www.wargamer.fr/jagged-alliance-3-sixieme-dev-diary/)
11. Steam Store. (2026). *Tactical Breach Wizards* (App ID 1043810). [https://store.steampowered.com/app/1043810/Tactical_Breach_Wizards/](https://store.steampowered.com/app/1043810/Tactical_Breach_Wizards/)
12. Steam Store. (2026). *Into the Breach* (App ID 590380). [https://store.steampowered.com/app/590380/](https://store.steampowered.com/app/590380/)
13. Steam Store. (2026). *Fights in Tight Spaces* (App ID 1265820). [https://store.steampowered.com/app/1265820/](https://store.steampowered.com/app/1265820/)
14. XCOM Wiki. (2026). *Operation Devil's Moon*. Fandom. [https://xcom.fandom.com/wiki/Operation_Devil%27s_Moon](https://xcom.fandom.com/wiki/Operation_Devil%27s_Moon)
15. XCOM Archive Wiki. (2026). *Operation Devil's Moon (Scripted Walkthrough)*. Fandom. [https://xcom-archive.fandom.com/wiki/Operation_Devil%27s_Moon](https://xcom-archive.fandom.com/wiki/Operation_Devil%27s_Moon)
16. XCOM Wiki. (2026). *Operation Gatecrasher (Sabotage ADVENT Monument, XCOM 2)*. Fandom. [https://xcom.fandom.com/wiki/Operation_Gatecrasher_(Sabotage_ADVENT_Monument,_XCOM_2)](https://xcom.fandom.com/wiki/Operation_Gatecrasher_(Sabotage_ADVENT_Monument,_XCOM_2))
17. DeAngelis, G. (2017 [2013]). *Classic Postmortem: XCOM: Enemy Unknown, which turns 5 today*. Game Developer. [https://www.gamedeveloper.com/design/classic-postmortem-i-xcom-enemy-unknown-i-which-turns-5-today](https://www.gamedeveloper.com/design/classic-postmortem-i-xcom-enemy-unknown-i-which-turns-5-today)
18. BlueRaja. (2016–2017). *Stop Wasting My Time — WotC*. Steam Workshop. [https://steamcommunity.com/sharedfiles/filedetails/?id=620600092](https://steamcommunity.com/sharedfiles/filedetails/?id=620600092)
19. Musashi. (2019). *Still Stop Wasting My Time*. Steam Workshop. [https://steamcommunity.com/sharedfiles/filedetails/?id=1793418015](https://steamcommunity.com/sharedfiles/filedetails/?id=1793418015)
20. Overhype Studios. (2025). *MENACE Demo* (App ID 2432870). Steam Store. [https://store.steampowered.com/app/2432870/MENACE_Demo/](https://store.steampowered.com/app/2432870/MENACE_Demo/)
21. Overhype Studios. (2025). *MENACE Demo Update #2 (v0.5.6)*. Steam News. [https://store.steampowered.com/news/app/2432860/view/542243728060843387](https://store.steampowered.com/news/app/2432860/view/542243728060843387)
22. Overhype Studios. (2025). *MENACE Demo Update #6 (v0.5.10)*. Steam News. [https://store.steampowered.com/news/app/2432860/view/655961606822299810](https://store.steampowered.com/news/app/2432860/view/655961606822299810)
23. Overhype Studios / Steam Community. (2025). *MENACE Demo Strategy & Tactics (Official Guide Discussion)*. [https://steamcommunity.com/app/2432860/discussions/0/598538723409518204/](https://steamcommunity.com/app/2432860/discussions/0/598538723409518204/)
24. Albuquerque, L. F. (2020). *Mila's Turnwheel: How more forgiving design encouraged me to play Fire Emblem*. Medium. [https://medium.com/@lfalbuquerque90/milas-turnwheel-how-more-forgiving-design-made-me-play-fire-emblem-f6c40ad4668e](https://medium.com/@lfalbuquerque90/milas-turnwheel-how-more-forgiving-design-made-me-play-fire-emblem-f6c40ad4668e)

[← Topic Index](../README.md) | [← Previous](./28_art_styles_camera_projections_and_tactical_readability.md) | [Next →](./30_platforms_dual_input_ergonomics_and_steam_deck_ux.md)
