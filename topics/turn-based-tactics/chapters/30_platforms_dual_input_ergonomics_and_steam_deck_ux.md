[← Topic Index](../README.md) | [← Previous](./29_tactical_ui_shot_previews_rewind_ux_and_onboarding.md) | [Next →](./31_permadeath_emergent_narrative_tone_and_tactical_audio.md)

# Chapter 10: Target Platforms & Dual-Input Ergonomics — Mouse/Keyboard, Gamepad Grids, Steam Deck, Switch 2 & Touch

*Turn-based tactics is uniquely blessed—zero twitch reflex gates mean a single rules engine can thrive on a 32-inch ultrawide monitor, a couch TV controller, a `1280×800` Steam Deck, a Nintendo Switch 2 Joy-Con 2 in Mouse Mode, or a 6.5-inch phone on a commuter train. Yet naive "one UI fits all" ports routinely fail: mouse UIs shrink into unreadable ant-text on handhelds, while clunky radial console wheels infuriate PC veterans. True multi-platform leverage comes from designing a **shared command grammar** wrapped in **device-native input adapters**.*

This chapter surveys the five dominant input/platform paradigms as of late 2026: **Mouse/Keyboard precision**, **Gamepad Grid Cursors & Card Wheels**, **Steam Deck (`1280×800`) Verified/Playable engineering**, **Nintendo Switch & Switch 2 Joy-Con 2 Mouse Mode (2025–2026)**, and **iOS/Android/Tablet Touch**. It concludes with a sourced **Platform Verification Matrix** across twelve landmark titles.

---

## 1. Dual-Input Architecture: Four Interaction Pipelines

Rather than treating console or touch as a cursor-emulation afterthought, treat each device as a **different verb-selection latency profile** mapping onto the exact same tactical simulation API (`PreviewCommand`, `ValidateTarget`, `CommitCommand`, `UndoCommand`):

```mermaid
flowchart LR
    core["Shared Tactical Command API (Select, Preview, Confirm, Undo, Cycle)"] --> mkb["Mouse & Keyboard: Direct hover raycast -> Right-click move -> Left-click fire + Hotkeys"]
    core --> pad["Gamepad Grid / Card: D-pad/Stick snap -> Shoulder unit cycle -> Radial / Fanned hand"]
    core --> hybrid["Hybrid Handheld: Steam Deck Trackpad/Gyro OR Switch 2 Joy-Con 2 Mouse Mode"]
    core --> touch["Capacitive Touch: Pinch zoom -> Tap select -> Drag preview -> Dedicated Confirm button"]

    mkb --> m1["Risk: Small hitboxes & tooltip clutter"]
    pad --> p1["Risk: Cycling fatigue & elevation-layer pain"]
    hybrid --> h1["Best-of-both precision without desk ergonomics penalty"]
    touch --> t1["Risk: Fat-finger occlusion & hover-state loss"]
```

---

## 2. Mouse & Keyboard Engineering: Why PC Deserves Its Own UI

When Firaxis revealed [*XCOM: Enemy Unknown*](./13_xcom_enemy_unknown.md) (2012) using Xbox 360 screenshots, PC fans panicked about getting a "consolized" port. Creative director **Jake Solomon** famously pushed back with *"six noes"* (*"No, no, no. Nooo. Oh man, no"*), confirming Firaxis built a **standalone PC tactical UI** because *"mouse driven with a tactical game — being able to select objects of interest — [is distinct from] a gamepad, where you're cycling through objects of interest"* ([PC Gamer, 2012](https://www.pcgamer.com/xcom-enemy-unknown-will-support-mods-and-have-a-standalone-pc-tactical-ui/)). Yet Solomon also sounded an honest engineering warning: every divergence between PC and console HUD code creates parallel QA surfaces and bug risk ([GameWatcher, 2012](https://www.gamewatcher.com/2012-10-08-firaxis-reveal-more-of-xcom-enemy-unknown-s-pc-ui)).

Four non-negotiable PC ergonomics rules justify maintaining a dedicated mouse-and-keyboard adapter:
1. **Free Hover Previews Without Clicking:** Moving the cursor across tiles must live-update movement paths, post-move flanking shields, and LoS previews *immediately*—zero click-to-inspect latency.
2. **Separated Move vs. Confirm Semantics:** Classic PC ergonomics map **Left-Click** to *select/aim/fire* and **Right-Click** to *move/orient/cancel* (with explicit visual cursor glyphs so accidental move-clicks never happen inside combat).
3. **Scroll-Wheel Elevation & Edge-Free Camera Pan:** Use `WASD` or middle-mouse drag for smooth panning, `Q`/`E` for crisp 90-degree camera snaps, and **Shift + Scroll / PageUp–PageDown** to slice cleanly through multi-story rooftops.
4. **Numeric Hotkeys + `Tab` Cycling:** Bind `1–9` to active abilities, `Tab` to cycle units with remaining AP, `R` to reload, `Y`/`O` to Overwatch, `Z`/`Ctrl+Z` to Undo Move, and `Backspace`/`End` (guarded against double-tap!) to end turn.

---

## 3. Gamepad Grid Cursors, Shoulder Cycling & Card Wheels

When [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md) launched PC-only in February 2016 without gamepad support ([Eurogamer, 2015](https://www.eurogamer.net/xcom-2-wont-launch-with-gamepad-support)), lead producer **Garth DeAngelis** and external partner **Blind Squirrel Entertainment** had to retrofit console controls onto a UI designed with *"a blue sky approach"* for mouse pointers ([Game Developer, 2016](https://www.gamedeveloper.com/design/the-challenges-of-porting-i-xcom-2-i-to-consoles)). Their postmortem revealed two lasting truths:
- **Simple Strips Beat Dense Ability Grids:** After prototyping a complex console ability grid, testers found it *"more cumbersome"* than sticking close to the clean, unobtrusive bottom strip so the battlefield stayed visible.
- **Strategic Overworlds Are Often Harder Than Combat:** DeAngelis noted that adapting the **Geoscape globe** for analog sticks was *"the most fun challenge they had to tackle"*—a reminder that base menus, inventory drag-and-drop, and world maps break gamepad ports far more frequently than tactical grids!

![Valkyria Chronicles PC remaster Steam controller book menu](../screenshots/valkyria_chronicles_02.jpg)
*Figure 10.1: Personnel dossier screen from the 2014 PC Steam remaster/port of **Valkyria Chronicles** (originally PS3, 2008; Steam App 294860), depicting Xbox controller glyphs (`Y Menu`, `A Change Outfit`, `X Reset Camera`, plus dual-stick `Move Model` / `Zoom` prompts). Console-native JRPG/SRPG lineages integrate generous font sizes, high-contrast parchment tabs, and explicit button-prompt callouts natively across both living-room TVs and handheld screens.*

**Best Practices for Gamepad Tactical Grids (Learned from *Fire Emblem*, *FFT: Ivalice Chronicles*, *Triangle Strategy*, *Valkyria Chronicles*, & *Midnight Suns*):**
- **Hybrid `D-pad` Snap + Analog Camera Glide:** Give precision-minded players tile-by-tile `D-pad` stepping (snapped to the camera's *screen-space* up/down/left/right rather than confusing rotated world axes!), while letting the left stick glide smoothly and snapping softly toward occupied units or interactive doors via radial magnetism.
- **Shoulder-Button (`LB`/`RB`) Unit & Target Cycling:** Never force a player to drive a cursor 14 tiles across a map just to cycle between squadmates or check who has an enemy in range. `LB`/`RB` steps cleanly across remaining AP allies; `LT`/`RT` jumps across visible targets during aiming (cf. *XCOM* / *Midnight Suns*).
- **Card-Driven & Low-Unit-Count Layouts Excel on Pads:** As Figure 10.2 illustrates in [*Marvel's Midnight Suns*](./20_marvels_midnight_suns.md) (2022), replacing a 20-button PC toolbar with a compact **3–6 card horizontal hand** (`X` Redraw, `B` Cancel, stick aim arc, `End Turn` button) feels effortlessly native on living-room controllers and handhelds alike—a core reason *Midnight Suns* earned **Steam Deck Verified** status despite heavy 3D arenas ([Fanatical, 2026](https://www.fanatical.com/en/game/marvels-midnight-suns)).

![Marvel's Midnight Suns combat screen with Xbox controller prompts](../screenshots/midnight_suns_02.jpg)
*Figure 10.2: Tactical arena combat capture from **Marvel's Midnight Suns** (Steam App 368260, PC Steam store screenshot displaying active Xbox controller prompts). Captain Marvel raises `Knee Strike` centered cleanly above a low-density fanned card strip (`X 2 REDRAWS`, `B CANCEL`, `R Photo Mode`, `END TURN` bottom-right). Because every combat turn draws from a compact horizontal hand rather than nested icon matrices, gamepad navigation requires minimal horizontal taps and keeps `>75%` of the intersection arena unobstructed.*

---

## 4. Steam Deck (`1280×800`) Verified / Playable Engineering

Between 2022 and 2026, Valve's **Steam Deck** (plus the shared compatibility checklist covering **Steam Machine**) transformed handheld ergonomics from a "nice-to-have" port perk into a primary revenue channel for turn-based tactics. Valve's **official Steamworks Steam Deck & Steam Machine Compatibility Review** documentation sets exact, auditable bars ([Steamworks Docs, 2026](https://partner.steamgames.com/doc/steamdeck/compat)):

1. **Resolution & Aspect Support:** Must support `1280×800` (16:10 native, preferred) or `1280×720` (16:9, incurring slight top/bottom letterboxing—as *Final Fantasy Tactics: The Ivalice Chronicles* displays on Deck).
2. **Text Legibility Threshold:** Interface text must remain easily readable at `12 inches / 30 cm`. Valve mandates **`9 pixels` minimum height** at `1280×800` for approval—and explicitly **recommends `12 pixels` whenever possible**, plus user-configurable UI scaling and contrast.
3. **Default Configuration & Performance:** Must ship out-of-the-box holding at least **`30 fps` at `800p`** on Steam Deck (and `30 fps` at `1080p` on Steam Machine)—no manual INI edits or launcher clicks required!
4. **Controller Support, Matching Glyphs & Text Entry:** Full functionality must be accessible via default controller config *without* entering Settings to flip a toggle; glyphs must match active Deck/Xbox/Steam Controller hardware (recommending the **SteamInput API**); any naming/save-slot text entry must invoke the Steamworks on-screen keyboard API automatically.
5. **Tactics-Specific Bonus — Battery, TDP & Suspend/Resume:** Light 2D/stylized tactics games (*Battle Brothers*, *Invisible, Inc.*, *Into the Breach*) sip `5–8W` TDP for **5–7+ hours of battery life**, turning turn-based combat into an ideal airplane/commute genre—provided suspend/resume preserves audio and exact turn state cleanly without online DRM reconnect kicks!

### 4.1 The Verified vs. Playable vs. Unsupported Divide in Real Tactics Releases

Valve's badge gap separates **native controller ergonomics** from **trackpad workarounds**:
- **Gold-Standard Verified (`Verified`):** [*Into the Breach*](./17_into_the_breach.md) (tested Feb 16, 2022, native Linux runtime — note Subset patched in full controller UI Nov 2, 2018!) ([SteamDB, 2026](https://steamdb.info/app/590380/info/); [Steam News, 2018](https://steamcommunity.com/app/590380/allnews/)), [*Tactical Breach Wizards*](./22_tactical_breach_wizards.md) (Dec 2024 Gamepad/Deck patch, tested Dec 10, 2024 — `small_text: 0`, matching Deck glyphs, full default config!) ([SteamDB, 2026](https://steamdb.info/app/1043810/charts/)), [*Triangle Strategy*](./19_triangle_strategy.md) (tested Dec 21, 2022) ([SteamDB, 2026](https://steamdb.info/app/1850510/info/)), [*Marvel's Midnight Suns*](./20_marvels_midnight_suns.md) ([Fanatical, 2026](https://www.fanatical.com/en/game/marvels-midnight-suns)), and *SteamWorld Heist II* ([Fanatical, 2026](https://www.fanatical.com/en/game/steamworld-heist-ii)). Look at Figure 10.3 (`steamworld_heist_2_02.jpg`) to see *why* clean negative-space menus earn effortless Deck Verified badges.

![SteamWorld Heist II submarine equipment screen showing large handheld-safe fonts](../screenshots/steamworld_heist_2_02.jpg)
*Figure 10.3: Submarine equipment loadout screen from **SteamWorld Heist II** (Steam App 2396240, PC Steam store screenshot). Notice the textbook `1280×800` handheld typography: oversized bold sans-serif labels (`Machine Guns III`, `Armored Plating I`, `Hull: 125/125`, `Speed: 100`), generous touch/focus hitboxes, crisp high-contrast icons, and zero dense floating micro-tables—principles that contributed directly to Steam Deck Verified certification and seamless Nintendo Switch legibility.*

- **Trackpad-Rescued Playable (`Playable`):** [*Battle Brothers*](./16_battle_brothers.md) (ProtonDB **Platinum** compatibility, Deck **Playable** — fans log 1,000+ hours using right-trackpad mouse emulation / community `dev0` layouts while sipping battery!) ([ProtonDB, 2026](https://www.protondb.com/app/365360?device=steamDeck)), [*Invisible, Inc.*](./14_invisible_inc.md) (Native Linux, Deck **Playable** — custom grip/trackpad configs shine) ([ProtonDB, 2026](https://www.protondb.com/app/243970?device=steamDeck)), [*XCOM 2*](./15_xcom_2_war_of_the_chosen.md) (Deck **Playable** — requires manually toggling controller support in Settings, plus small-text & virtual-keyboard flags) ([Fanatical, 2026](https://www.fanatical.com/en/game/xcom-2)), [*Jagged Alliance 3*](./21_jagged_alliance_3.md) (Deck **Playable**) ([Fanatical, 2026](https://www.fanatical.com/en/game/jagged-alliance-3)), and [*FFT: The Ivalice Chronicles*](./07_final_fantasy_tactics.md) (Deck **Playable** solely for Valve's small-text flag; RPG Site notes binding **right trackpad as mouse** makes it superior to standard analog play!) ([RPG Site, 2025](https://www.rpgsite.net/feature/18483-final-fantasy-tactics-the-ivalice-chronicles-nintendo-switch-2-vs-steam-deck-pc-rog-ally-best-portable-version)).
- **The Performance Cautionary Tale — *Star Wars Zero Company* (`Unsupported`):** Released August 27, 2026 by Bit Reactor and EA, *Zero Company* exemplifies why heavy AAA Unreal Engine lighting can forfeit the handheld market even when **controller ergonomics themselves work**. As of November 18, 2026 testing (Build `24414723`), SteamDB lists *Zero Company* as **officially `Unsupported`** on Steam Deck and SteamOS (`#SteamMachine_TestResult_SteamOSDoesNotSupport`) ([SteamDB, 2026](https://steamdb.info/app/2075800/info/)). *PC Gamer* explicitly concluded *"I am sorry to say that Zero Company is not a Steam Deck candidate"* ([PC Gamer, 2026](https://www.pcgamer.com/games/strategy/star-wars-zero-company-review/)), *TechPowerUp* documented Deck performance struggles against higher-wattage handhelds ([TechPowerUp, 2026](https://www.techpowerup.com/review/star-wars-zero-company-steam-deck-xbox-ally-x-claw-8-ex-performance-benchmark/4.html)), and *Pixel Bandits* echoed that while controls work, low frame rates earn an *"understandably, Unsupported"* rating ([Pixel Bandits, 2026](https://www.pixelbandits.org/2026/10/star-wars-zero-company-review/)). For a **turn-based** game, failing Deck verification due to shader/GPU bloat leaves substantial addressable sales on the table!

---

## 5. Nintendo Switch & Switch 2: Hybrid Consoles & Joy-Con 2 Mouse Mode (2025–2026)

Nintendo's launch of the **Switch 2** in June 2025 introduced the single most exciting hardware input innovation for tactics games in a decade: **detachable Joy-Con 2 controllers doubling sideways as optical mice** on any flat surface ([Nintendo Life, 2026](https://www.nintendolife.com/guides/nintendo-switch-2-all-mouse-mode-compatible-games)). Hands-on strategy impressions immediately praised Mouse Mode as a genuine breakthrough—bridging sofa controller comfort and desktop hex-clicking precision ([Digitally Downloaded, 2025](https://www.digitallydownloaded.net/2025/06/two-strategy-titles-and-the-switch-2s-mouse-controls-testing-this-great-feature-where-it-matters-most.html)).

By late 2026, a clear **ecosystem split** has emerged across tactics/strategy releases:
- **Mouse-Mode Adopters (2025–2026):** *Sid Meier's Civilization VII* (June 5, 2025), *Nobunaga's Ambition: Awakening Complete Edition* (June 5, 2025), *Factorio* (Dec 22, 2025), *Shadow Tactics: Blades of the Shogun* (Mar 18, 2026), *Starship Troopers: Ultimate Bug War!* (Mar 16, 2026), *R-Type Tactics I • II Cosmos* (June 18, 2026), *Fire Emblem: Fortune's Weave* (Sept 17, 2026), and *Darkest Dungeon II* (Oct 22, 2026)—plus Nintendo Classics SNES ports like *Nobunaga's Ambition*—all expose Joy-Con 2 Mouse Mode as an optional pointer layer ([Nintendo Life, 2026](https://www.nintendolife.com/guides/nintendo-switch-2-all-mouse-mode-compatible-games)).
- **Missed Opportunity (*FFT: The Ivalice Chronicles*, Sept 30, 2025):** Despite shipping **Day-1 mouse support on PC**, Square Enix's *Nintendo Switch 2 Edition* upgrade (free from Switch 1) ships **neither Joy-Con 2 Mouse Mode nor handheld touch controls**—and renders noticeably softer UI fonts on 1440p docked monitors than PC/Steam Deck! ([RPG Site, 2025](https://www.rpgsite.net/feature/18483-final-fantasy-tactics-the-ivalice-chronicles-nintendo-switch-2-vs-steam-deck-pc-rog-ally-best-portable-version)). **Load-Time Benchmark Context (RPG Site, 2025):** Switch 2 cuts battle load times slightly (`4–5s` vs. `5–6s` on Switch 1 OLED SD card, `4s` on Steam Deck SSD) and title launch (`7–8s` vs. `9–10s` Switch 1, `12s` Steam Deck)—making it a brisk portable, yet losing docked sharpness and mouse flexibility to Steam Deck OLED.
- **Hardware Scaling Note (Switch 1):** Heavy UE3/UE4 tactical ports *can* squeeze onto Switch 1 (*XCOM 2 Collection* earned guarded praise as a portable miracle despite long loads and softer handheld text) ([Nintendo Life, 2020](https://www.nintendolife.com/reviews/nintendo-switch/xcom_2_collection)), so **Switch 2** primarily resolves RAM/load-time ceilings—shifting the remaining engineering gap squarely to **1080p–1440p UI crispness and seamless controller↔mouse hot-swapping**.

### 5.1 Handheld Load-Time & Thermal Benchmarks (*FFT: The Ivalice Chronicles*, 2025)

Because players consume portable tactics in fragmented 8–15 minute commuter bursts, **cold-boot latency and display quirks** matter nearly as much as combat frame rates. Testing by *RPG Site* on *Final Fantasy Tactics: The Ivalice Chronicles* (September 2025) quantified how modern handheld hardware narrows—yet reshapes—those gaps ([RPG Site, 2025](https://www.rpgsite.net/feature/18483-final-fantasy-tactics-the-ivalice-chronicles-nintendo-switch-2-vs-steam-deck-pc-rog-ally-best-portable-version)):

| Device *(Storage)* | Dash → Title (sec) | Version Select (sec) | Load Save (sec) | Story Scene (sec) | Battle Ready (sec) | Key Ergonomic / Display Quirk |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nintendo Switch OLED** *(SD card)* | 9–10s | 5–6s | 2s | 4–5s | 5–6s | Softer docked output on 1440p screens; crisp OLED handheld contrast |
| **Nintendo Switch 2** *(internal)* | 7–8s | 4s | 1–2s | 4s | 4–5s | No Joy-Con 2 mouse mode or touch; minor world-map cursor stutter |
| **Steam Deck OLED** *(internal SSD)* | 12s | 3–4s | 1–2s | 4s | 4s | 16:9 letterbox bars on 16:10 panel; cap OLED refresh to 60 Hz for 60 fps scroll smoothness; occasional `DXVK_HDR=0 %command%` override needed |
| **ROG Ally** *(internal SSD, 15W)* | 7s | 3s | 1–2s | 3s | 4s | Runs locked 60 fps at 15W (10W shows minor slowdown) |

Two subtle **Deck OLED display traps** jump straight out of that test log for engineering leads: first, **games capped at 60 fps can exhibit subtle panning jitter on the OLED's 90 Hz screen** unless you frame-pace cleanly or recommend capping refresh to `60 Hz`; second, Linux/Proton HDR auto-detection can produce **washed-out gamma** when a game ships no native HDR toggle—making explicit color-pipeline QA on Deck OLED mandatory prior to release.

---

## 6. iOS, Android & Tablet Touch Ergonomics

Touch removes *hover* entirely—**the single biggest UX casualty in PC-to-mobile tactics ports.** Because fingers obscure `~44×44pt` underneath the point of contact and cannot "mouse over" a tile without clicking it, direct 1:1 mouse ports generate catastrophic fat-finger misclicks.

Three battle-tested touch patterns solve this:
1. **Tap-Preview → Dedicated Confirm (`Into the Breach` Netflix Games, July 19, 2022):** When Subset Games partnered with **Netflix Games** (ad-free, IAP-free iOS/Android alongside the Advanced Edition launch—plus a native **PC touch-screen toggle** on Steam!), they explicitly *"revisited and redesigned"* the touch UI from the ground up ([Mashable ME, 2022](https://me.mashable.com/tech/17702/netflix-games-brings-a-new-mobile-exclusive-game-called-into-the-breach); [Steam News, 2018–2022](https://steamcommunity.com/app/590380/allnews/)). Tapping selects and previews push arrows; a second explicit confirm (or tap-outside cancel) executes—eliminating accidental Power Grid catastrophes on 6-inch phones.
2. **Two-Finger Camera + Dedicated Command Rail (`XCOM 2 Collection` Mobile, Feral Interactive):** Feral Interactive's iOS/Android port (*Commander's Interface*) rebuilds bottom ability trays into oversized thumb-friendly tiles, separates **pinch-zoom / two-finger pan** strictly from single-finger tile selection, and provides clear double-tap confirmation rings before dashing into fog ([Feral Interactive, 2021](https://www.feralinteractive.com/en/games/xcom2collection/android-ios/features/)).
3. **Touch-Native Waypoint Sliders & Asynchronous Lobbies (`Frozen Synapse Prime`, PS Vita / Tablet):** Gareth Wright noted that *"using touch is intuitive and really enhances every aspect"* of waypoint dragging in *Frozen Synapse*'s Vita/tablet redesign—pairing touch sliders for cover/window map generation with an **Active Matches UI** built specifically around asynchronous mobile check-ins ([Pocket Gamer, 2013](https://www.pocketgamer.com/frozen-synapse-prime/frozen-synapse-tactics-team-talks-about-new-looks-multiplayer-and-some-huge-chan/)).

### 6.1 Recurring Gamepad & Touch Failure Modes (Pre-Ship QA Audit)

Before locking any console, handheld, or tablet port, run QA across six notorious edge cases that rarely surface on desktop monitors:
- **Camera-Relative vs. World-Relative `D-pad` Drift:** Rotating an isometric map 90 degrees must immediately remap `Up` on the D-pad to the tile visually *up-screen*, never locked to original North—nothing disorients console players faster.
- **Unreachable Elevation Tiles:** On multi-floor *XCOM*-like stages, analog cursors often hover ambiguously between a ground-floor doorway and the roof slab above it. Expose an explicit **dedicated elevation-layer button** (e.g., `Up`/`Down` bumpers or held modifier + stick) rather than relying purely on camera ray angle.
- **Tooltip Focus Starvation on Gamepads:** PC players casually mouse over an enemy status buff icon mid-aim; console players lose that ability unless an explicit **Inspect Mode toggle** (`Select`/`Back`/click-stick) detaches the cursor from active unit actions and lets players freely inspect *any* buff, cover icon, or turn-order badge.
- **Virtual Keyboard Deadlocks:** Valve explicitly fails Steam Deck Verified reviews if save-file or squad-rename screens hang waiting for a physical keyboard ([Steamworks Docs, 2026](https://partner.steamgames.com/doc/steamdeck/compat)). Every text field must trigger Steamworks or OS-native on-screen keyboard callbacks cleanly—*and* provide randomized default names so players can skip typing altogether.
- **Analog Deadzone Creep & Overscroll:** Stiff cursor snapping prevents accidental jumps across adjacent cover walls; always add mild **edge deceleration** near lethal pits or exposed tiles when driven by stick or Joy-Con 2 mouse mode.
- **Motor-Impaired & One-Handed Accessibility:** Because turn-based tactics removes reflex clocks, it has **extraordinary natural accessibility upside**. Supporting **full button remapping**, **single-mouse-button or single-Joy-Con play** (moving the camera smoothly via edge-pan or drag without requiring simultaneous chorded modifiers), **toggle rather than hold** for preview overlays, and **adjustable UI text scaling (`100%–140%`)** immediately widens your addressable audience across aging and motor-impaired players at minimal engineering cost.

---

## 7. Master Platform Verification & Input Matrix (12 Benchmark Titles)

| Game | Steam Deck Status *(Source)* | Default Input Ergonomics | Switch / Switch 2 | Mobile / Touch | Key UI / Port Caveat |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***Into the Breach*** | **Verified** *(SteamDB, Feb 2022; Native Linux)* | Mouse + Native Gamepad + PC Touch toggle | Switch *(great handheld)* | iOS/Android *(Netflix Games redesigned touch)* | Gold-standard 4-way input parity across every form factor |
| ***Tactical Breach Wizards*** | **Verified** *(SteamDB, Dec 2024; `small_text: 0`)* | Mouse + Full Gamepad *(Dec 2024 patch)* | — *(PC primary)* | PC Touch usable *(un-targeted)* | Late-2024 gamepad overhaul unlocked seamless Deck UX |
| ***Triangle Strategy*** | **Verified** *(SteamDB, Dec 2022)* | Controller-first + PC Mouse | Switch native *(strong)* | — | Crisp HD-2D handheld legibility; clean shoulder unit cycle |
| ***SteamWorld Heist II*** | **Verified** *(Fanatical / Valve)* | Gamepad + Mouse precision aiming | Switch *(strong)* | — | Bold oversized menu typography excels at `1280×800` |
| ***Marvel's Midnight Suns*** | **Verified** *(Fanatical / Valve)* | Controller-native card strip + M&K | — *(PS5/Xbox/PC)* | — | Fanned card hand eliminates toolbar clutter on pads |
| ***FFT: The Ivalice Chronicles*** | **Playable** *(Small text flag; 16:9 bars)* | Gamepad + PC Mouse *(Enhanced only)* | Switch + **Switch 2 Edition** *(no mouse/touch!)* | Classic *WotL* older iOS/Android *(separate)* | Right-trackpad-as-mouse makes Deck outperform docked Switch 2 |
| ***Battle Brothers*** | **Playable** *(ProtonDB Platinum)* | Mouse-first; **right trackpad** / `dev0` Deck layout | Switch *(solid, tiny text)* | — | Huge battery efficiency (`5–7h+`); steep non-mouse learning curve |
| ***Invisible, Inc.*** | **Playable** *(ProtonDB Native Linux)* | Mouse-first; custom Deck grip layouts | Switch *(released 2020)* | iPad port *(historical)* | Slight scroll pacing stutter noted in ProtonDB reports |
| ***XCOM 2*** | **Playable** *(Manual pad toggle, small text)* | M&K native; Blind Squirrel pad port | Switch *Collection* *(playable, soft text)* | iOS/Android *(Feral touch UI)* | Must toggle controller **on** inside Deck Settings manually |
| ***Jagged Alliance 3*** | **Playable** *(Fanatical / Valve)* | M&K + post-launch Console/Gamepad UI | — *(PS/Xbox/PC)* | — | Small tooltip text at `800p` requires occasional magnifier |
| ***Valkyria Chronicles (1)*** | *(Not listed here; controller-native PC remaster)* | Dual-stick/pad-native + PC M&K | Switch *(1 & 4)* | — | 2014 PC remaster ships clean Xbox glyphs & 60 fps |
| ***Star Wars Zero Company*** | **Unsupported** *(SteamDB, Nov 2026)* | Controls functional; **GPU/FPS fails Deck** | — *(PC/PS5/XSX only)* | — | Major 2026 cautionary tale: AAA shader load forfeits Deck market |

---

## 8. Senior PM Multi-Platform Checklist

1. **Architect a Single Command Layer + Hot-Swapping Input Glyphs Day 1:** Support live switching between Mouse, Xbox/PlayStation/Deck, and Switch 2 Mouse Mode prompts without requiring a game restart or Settings toggle (required for Steam Deck Verified!).
2. **Design Fonts at `≥ 12px` for `1280×800` From Sprint 1:** Scaling a `1440p` PC UI down by `50%` destroys readability; test every tooltip weekly at `30 cm` distance on a 7-inch handheld.
3. **Target 30+ fps @ `800p` on Deck *Before* Locking Shaders:** Remember *Star Wars Zero Company*'s **Unsupported** warning—if your lighting stack drops below 30 fps on Steam Deck, budget scalable low-preset lighting/shadows (like *Gears Tactics*' auto-benchmark!) early.
4. **On Touch & Switch 2 Mouse Mode, Ban Accidental Single-Tap Commits:** Always separate *Select/Preview* from *Confirm*, enforce pinch/pan thresholds, and test left-handed/one-hand Joy-Con 2 mouse grip comfort for multi-hour sessions.
5. **Invest First in High-ROI Deck Verification:** For \$100K–\$2M indie tactics titles, earning **Steam Deck Verified** (via `12px` fonts, SteamInput glyphs, and `30 fps+` default config) generally yields far higher ROI per engineering hour than shipping a bespoke mobile touch port.
6. **Audit Suspend/Resume & Offline Integrity Before Gold Master:** Commuters expect instant wake from sleep mid-enemy-turn with zero audio crackle, zero dropped cloud-sync tokens, and zero online-DRM disconnect kicks—test 25 rapid sleep/wake cycles across every handheld build.

---

## References

1. Valve / Steamworks Documentation. (2026). *Steam Deck and Steam Machine Compatibility Review*. [https://partner.steamgames.com/doc/steamdeck/compat](https://partner.steamgames.com/doc/steamdeck/compat)
2. PC Gamer. (2012). *XCOM: Enemy Unknown will support mods and have a "standalone PC tactical UI"*. [https://www.pcgamer.com/xcom-enemy-unknown-will-support-mods-and-have-a-standalone-pc-tactical-ui/](https://www.pcgamer.com/xcom-enemy-unknown-will-support-mods-and-have-a-standalone-pc-tactical-ui/)
3. GameWatcher. (2012). *Firaxis reveal more of XCOM: Enemy Unknown's PC UI*. [https://www.gamewatcher.com/2012-10-08-firaxis-reveal-more-of-xcom-enemy-unknown-s-pc-ui](https://www.gamewatcher.com/2012-10-08-firaxis-reveal-more-of-xcom-enemy-unknown-s-pc-ui)
4. DeAngelis, G. / Game Developer. (2016). *The challenges of porting XCOM 2 to consoles*. [https://www.gamedeveloper.com/design/the-challenges-of-porting-i-xcom-2-i-to-consoles](https://www.gamedeveloper.com/design/the-challenges-of-porting-i-xcom-2-i-to-consoles)
5. Eurogamer. (2015). *XCOM 2 likely won't launch with gamepad support*. [https://www.eurogamer.net/xcom-2-wont-launch-with-gamepad-support](https://www.eurogamer.net/xcom-2-wont-launch-with-gamepad-support)
6. SteamDB. (2026). *Into the Breach (App ID 590380) — Steam Deck Compatibility*. [https://steamdb.info/app/590380/info/](https://steamdb.info/app/590380/info/)
7. SteamDB. (2026). *Tactical Breach Wizards (App ID 1043810) — Steam Deck Compatibility*. [https://steamdb.info/app/1043810/charts/](https://steamdb.info/app/1043810/charts/)
8. SteamDB. (2026). *TRIANGLE STRATEGY (App ID 1850510) — Steam Deck Compatibility*. [https://steamdb.info/app/1850510/info/](https://steamdb.info/app/1850510/info/)
9. SteamDB. (2026). *STAR WARS Zero Company (App ID 2075800) — Steam Deck Compatibility*. [https://steamdb.info/app/2075800/info/](https://steamdb.info/app/2075800/info/)
10. ProtonDB. (2026). *Game Details for Battle Brothers (Steam Deck)*. [https://www.protondb.com/app/365360?device=steamDeck](https://www.protondb.com/app/365360?device=steamDeck)
11. ProtonDB. (2026). *Game Details for Invisible, Inc. (Steam Deck)*. [https://www.protondb.com/app/243970?device=steamDeck](https://www.protondb.com/app/243970?device=steamDeck)
12. Fanatical. (2026). *XCOM 2 — Steam Deck Compatibility (Playable)*. [https://www.fanatical.com/en/game/xcom-2](https://www.fanatical.com/en/game/xcom-2)
13. Fanatical. (2026). *Jagged Alliance 3 — Steam Deck Compatibility (Playable)*. [https://www.fanatical.com/en/game/jagged-alliance-3](https://www.fanatical.com/en/game/jagged-alliance-3)
14. Fanatical. (2026). *Marvel's Midnight Suns — Steam Deck Compatibility (Verified)*. [https://www.fanatical.com/en/game/marvels-midnight-suns](https://www.fanatical.com/en/game/marvels-midnight-suns)
15. Fanatical. (2026). *SteamWorld Heist II — Steam Deck Compatibility (Verified)*. [https://www.fanatical.com/en/game/steamworld-heist-ii](https://www.fanatical.com/en/game/steamworld-heist-ii)
16. PC Gamer. (2026). *Star Wars Zero Company review*. [https://www.pcgamer.com/games/strategy/star-wars-zero-company-review/](https://www.pcgamer.com/games/strategy/star-wars-zero-company-review/)
17. TechPowerUp. (2026). *Star Wars Zero Company Handheld Performance Review*. [https://www.techpowerup.com/review/star-wars-zero-company-steam-deck-xbox-ally-x-claw-8-ex-performance-benchmark/4.html](https://www.techpowerup.com/review/star-wars-zero-company-steam-deck-xbox-ally-x-claw-8-ex-performance-benchmark/4.html)
18. Pixel Bandits. (2026). *STAR WARS Zero Company Review (Steam Deck Notes)*. [https://www.pixelbandits.org/2026/10/star-wars-zero-company-review/](https://www.pixelbandits.org/2026/10/star-wars-zero-company-review/)
19. Madnani, M. (2025). *Final Fantasy Tactics – The Ivalice Chronicles Nintendo Switch 2, Switch 1, Steam Deck, & PC Port Impressions*. RPG Site. [https://www.rpgsite.net/feature/18483-final-fantasy-tactics-the-ivalice-chronicles-nintendo-switch-2-vs-steam-deck-pc-rog-ally-best-portable-version](https://www.rpgsite.net/feature/18483-final-fantasy-tactics-the-ivalice-chronicles-nintendo-switch-2-vs-steam-deck-pc-rog-ally-best-portable-version)
20. Hagues, A. (2026). *Nintendo Switch 2: All Mouse Mode Compatible Games*. Nintendo Life. [https://www.nintendolife.com/guides/nintendo-switch-2-all-mouse-mode-compatible-games](https://www.nintendolife.com/guides/nintendo-switch-2-all-mouse-mode-compatible-games)
21. Digitally Downloaded. (2025). *Two strategy titles and the Switch 2's mouse controls*. [https://www.digitallydownloaded.net/2025/06/two-strategy-titles-and-the-switch-2s-mouse-controls-testing-this-great-feature-where-it-matters-most.html](https://www.digitallydownloaded.net/2025/06/two-strategy-titles-and-the-switch-2s-mouse-controls-testing-this-great-feature-where-it-matters-most.html)
22. Nintendo Life. (2020). *XCOM 2 Collection Review (Switch)*. [https://www.nintendolife.com/reviews/nintendo-switch/xcom_2_collection](https://www.nintendolife.com/reviews/nintendo-switch/xcom_2_collection)
23. Feral Interactive. (2021). *XCOM 2 Collection for Mobile (iOS & Android Features)*. [https://www.feralinteractive.com/en/games/xcom2collection/android-ios/features/](https://www.feralinteractive.com/en/games/xcom2collection/android-ios/features/)
24. Mashable ME. (2022). *Netflix Games brings a new mobile-exclusive game called 'Into The Breach'*. [https://me.mashable.com/tech/17702/netflix-games-brings-a-new-mobile-exclusive-game-called-into-the-breach](https://me.mashable.com/tech/17702/netflix-games-brings-a-new-mobile-exclusive-game-called-into-the-breach)
25. Subset Games / Steam Community. (2018–2022). *Into the Breach All News (Controller Support & Touch Interface)*. [https://steamcommunity.com/app/590380/allnews/](https://steamcommunity.com/app/590380/allnews/)
26. Willington, P. (2013). *Frozen Synapse: Tactics team talks about new looks, multiplayer, and 'some huge changes'*. Pocket Gamer. [https://www.pocketgamer.com/frozen-synapse-prime/frozen-synapse-tactics-team-talks-about-new-looks-multiplayer-and-some-huge-chan/](https://www.pocketgamer.com/frozen-synapse-prime/frozen-synapse-tactics-team-talks-about-new-looks-multiplayer-and-some-huge-chan/)

[← Topic Index](../README.md) | [← Previous](./29_tactical_ui_shot_previews_rewind_ux_and_onboarding.md) | [Next →](./31_permadeath_emergent_narrative_tone_and_tactical_audio.md)
