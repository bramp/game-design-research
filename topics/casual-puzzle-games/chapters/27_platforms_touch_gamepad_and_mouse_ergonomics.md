[← Topic Index](../README.md) | [← Previous](./26_art_styles_board_readability_and_colorblind_ux.md) | [Next →](./28_ui_hud_onboarding_and_zero_text_tutorials.md)

# Chapter 7: Target Platforms & Input Ergonomics — One-Thumb Portrait Touch, Mouse Precision, Low-Latency D-Pad & Handhelds

*A puzzle mechanic that feels transcendent with a mouse can feel miserable under a sweaty commuter thumb—and a portrait mobile layout ported naively onto a 16:9 television wastes two-thirds of the living-room glass. In casual puzzle games, **input ergonomics is gameplay balance**: the physical distance between a player's resting thumb and a booster tray, the millisecond window of Delayed Auto Shift (`DAS`), or whether a Nintendo Switch Joy-Con offers pointer gyro versus D-pad snapping directly governs win rates, fatigue, and review scores.*

From the 1989 Game Boy D-pad to the 2025–2026 handheld PC and Switch 2 ecosystem, every major commercial breakthrough in Part III aligned its spatial board geometry to the dominant posture of its host hardware. This chapter synthesizes empirical mobile grip research (**Steven Hoober**), portrait-vs-landscape trade-offs, mouse-vs-touch forgiveness math, competitive *Tetris* input-latency architecture (`DAS`/`ARR`/`DCD`/`lock delay`), and concrete multi-platform shipping standards for **Nintendo Switch / Switch 2** and **Steam Deck (`1280×800`)**.

---

## 1. Mobile Ergonomics: Steven Hoober's Thumb Zone & Grip-Shift Reality

Any mobile puzzle UI specification starts with **Steven Hoober's** landmark observational field study published on *UXmatters* in February 2013 (`n = 1,333` public-space observations; 780 actively touching the screen):

- **49% held and operated the device one-handed** (single thumb driving the UI)
- **36% cradled** the phone in one hand while tapping/swiping with the opposite hand
- **15% held with two hands** (dual thumbs) ([UXmatters, 2013](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php); [Scott Hurff, 2014](https://www.scotthurff.com/posts/facebook-paper-gestures/)).

Crucially, Hoober later updated and nuanced his own famous "green / yellow / red thumb-zone" chart—preventing a widespread design misinterpretation. In his 2017 follow-up cited across modern UX references, **75% of users still interacted using a single thumb**, yet **fewer than 50% held the phone strictly one-handed**, because larger modern slabs force constant mid-session grip shifts; moreover, **touch accuracy is actually highest in the center of the screen**, not shoved into the extreme bottom edge ([ux.center, 2026](https://ux.center/en/patterns/thumb-zone/)).

Translate that directly to mobile puzzle layout architecture:
1. **Center Band = Core Interactive Board:** Place the primary swipe/tap matrix across the middle 50%–65% of vertical height where thumb reach, visual focus, and touch accuracy converge.
2. **Lower Strip = Frequent Secondary Controls (Symmetrically Centered):** Boosters, undo, or power-up trays belong near the lower thumb arc—**centered horizontally**, never pinned exclusively to the bottom-right corner where left-handed grips suffer an ergonomic penalty.
3. **Top Band = Read-Only Telemetry + Rare Settings:** Score, remaining `Moves`, and objective icons belong above the board where fingers **never occlude them during drags**; tiny dangerous buttons (`Restart Level`, `Spend Coins`) still require confirmation dialogs rather than relying on the "hard-to-reach corner" myth.
4. **Waiting-Room Drop-Friendly Design:** As casual mobile research notes, one-handed waiting-room sessions average ~10–13 minutes with unpredictable interruptions ([Atay Games, 2026](https://ataygames.com/blogs/waiting-room-games-one-handed)). Untimed, instantly resumable turn loops (*Royal Match*, *Threes!*, *Block Blast!*) dramatically outperform two-handed timed reflex games in D30 commuter retention.

### 1.1 Portrait vs. Landscape: Commercial & Ergonomic Matrix

| Layout Dimension | Portrait (`9:16` / `9:19.5` Mobile) | Landscape (`16:9` / `16:10` PC, Console, Handheld) | Hybrid / Dual-Layout (*Grindstone*, *Threes!*, *Peglin*) |
| :--- | :--- | :--- | :--- |
| **One-Handed Commute Viability** | **Optimal** — native single-thumb subway/coffee grip | **Poor** — mandates two-handed hold or tabletop kickstand | **Strong** if UI reflows dynamically (high engineering cost) |
| **Core Board Archetypes** | Match-3 (`8×8`–`9×9`), *Threes!* (`4×4`), *Candy Crush*, *Block Blast!* | Dual-well PvP (*Tetris Effect*, *Puyo Puyo*), wide dioramas (*Dorfromantik*, *ISLANDERS*), *Mini Metro* | Vertical pegboards (*Peglin*, *Peggle*) framed by RPG/HUD sidebars on 16:9 |
| **Top-to-Bottom Occlusion** | Fingers briefly cross bottom rows; HUD stays cleanly clear overhead | Wide wings hold Next/Hold queues, opponents, & telemetry cleanly beside playfield | Sidebars absorb wide margins on PC; mobile strips collapse them top/bottom |
| **Paid-UA Video Feed Fit** | **Dominant** — fills TikTok, Reels, Shorts, and interstitial ads natively | Letterboxed inside vertical feeds unless cropped aggressively | Requires separate vertical ad-creative captures for mobile UA |

![Royal Match portrait mobile thumb-zone layout](../screenshots/royal_match_yt_UjDAoFAVsoU.jpg)
*Figure 7.1: Portrait mobile gameplay capture of **Royal Match** (letterboxed inside a 16:9 reference frame; sourced from [YouTube walkthrough `UjDAoFAVsoU`](https://www.youtube.com/watch?v=UjDAoFAVsoU)). Notice textbook three-zone vertical partitioning: the **read-only top bar** displays the `Target` card (owl jar and polka-dot box checked green, `17` grass, `5` yellow bars), King Robert portrait, and `Moves 12` completely clear of touch occlusion; the **center playfield** fills maximum width with the bright L-shaped 4-color tile matrix; and the **bottom thumb bar** centers four active boosters (Hammer `9`, Arrow `6`, Cannon `5`, Jester Hat `7`) alongside the Settings gear inside effortless single-thumb reach.*

Contrast Figure 7.1 directly against *Tetris Effect: Connected*'s horizontal living-room framing below:

![Tetris Effect Connected horizontal dual-well PC and console layout](../screenshots/tetris_effect_02.jpg)
*Figure 7.2: Steam PC capture of **Tetris Effect: Connected** ([Steam App 1003590](https://store.steampowered.com/app/1003590/)) illustrating native 16:9 **horizontal dual-well architecture** in cross-platform competitive play (`SteamQueen` vs. `TripleMonitorPC`, both displaying PC icons; spectators `NBWin10` and `xboxer84` showing gamepad icons alongside `mech keyboard 89`). Two tall `10×20` matrices sit side by side flanked by luminous avatar silhouettes, external Hold/Next queues, live `SCORE`/`LINES`/`TIME`/`ZONE` telemetry, and a central `WINS` tug-of-war indicator—an arrangement utterly unplayable inside a narrow portrait phone screen without losing opponent readability.*

---

## 2. Precision Input Engineering: Mouse Flick vs. Fat-Finger Touch Forgiveness

Translating mechanics across **mouse pointer** and **capacitive touchscreen** exposes a fundamental sensor gap: a desktop mouse reports a **1-pixel razor point** with zero hand occlusion, while an adult fingertip contacts a blurry **7–11 mm oval pad** directly *blocking* the tile underneath.

### 2.1 Essential Forgiveness Rules by Subgenre

- **Match-3 & Swap Grids (*Candy Crush*, *Royal Match*, *Bejeweled*):** Never require a rigid pixel-crossing threshold or lifting the finger before checking swap validity. Support **both** swipe-to-swap (triggering once drag delta exceeds ~20%–25% of tile width in the dominant cardinal axis, ignoring micro-diagonal jitter via axis hysteresis) **and** tap-A-then-tap-B fallback for motor accessibility and mouse/trackpad comfort.
- **Trajectory Aiming (*Peggle*, *Puzzle Bobble*, *Zuma*, *Peglin*):** *Direct finger-on-ball aiming obscures the target!* Solve this with **slingshot / offset aiming** (drag *below* the cannon or use a floating vertical offset) plus a crisp **dotted aim-guide line** terminating well outside the user's thumb radius. On PC mouse, enable **1:1 cursor sightlines** plus **scroll-wheel / arrow-key micro-nudge** so players can fine-tune 0.5-degree bank shots in *Peggle* or *Peglin*.
- **Drop-Column Stacking (*Suika Game*, *Drop7*):** Never lock drop position strictly to *tap-down* x-coordinate on mobile. Instead, allow **horizontal drag-anywhere steering** across the lower viewport (lifting finger releases the fruit) so the player's hand stays below the glass tank with 100% unobstructed view of the fruit stack.
- **Tactile Dragging (*A Little to the Left*, *Dorfromantik*):** Expand touch **hitboxes by 15%–25%** beyond narrow visual silhouettes (screws, nails, thin edges) and apply subtle **magnetic snap-radii** upon release—especially vital when dragging small items on Switch handheld touchscreens whose capacitive feel differs sharply from flagship iPads ([Declaration of VAR, 2023](https://decovar.dev/blog/2023/04/10/steam-deck/)).

### 2.2 Cross-Platform Ergonomics Matrix, Left-Handed Symmetry & Aspect Ratios

| Control Regime | Primary Contact Precision | Minimum Interactive Target (*Design Rule*) | Typical Haptic Actuator | Core Ergonomic Risk | Mandatory Accessibility / Remap Support |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Portrait One-Thumb Mobile** | Low (7–11 mm thumb pad; occlusion!) | `>= 44–48 pt/dp` tap bounds; centered lower tray | Linear Actuator (iOS Taptic / Android LRA) | Thumb fatigue at upper corners; left-hand vs. right-hand asymmetry | Tap-A-then-tap-B swap fallback; optional left-hand / mirrored bottom booster layout |
| **Tablet / iPad Landscape (`4:3` / `3:2`)** | Medium (index finger or stylus) | Generous grid scale without sprawling dead margins | Weak/absent on many tablets | Excessive arm travel across giant 12.9-inch boards during rapid chains | Compact centered board option; crisp Apple Pencil / stylus hover parity |
| **Desktop Mouse + Keyboard** | **Very High** (1 px cursor; zero occlusion) | Fast hover affordance + `2–4 px` forgiving snap hysteresis | None (audio carries weight) | Wrist strain from forced drag-only swaps; cramped mouse-only menus | Click-to-select alternative; full CW/CCW key remapping; scroll-wheel nudge |
| **Gamepad / Handheld** (`16:9` / `16:10`) | Discrete D-pad or analog-cursor | High-contrast focus ring + deterministic neighbor jump | Switch HD Rumble / HD Rumble 2.0 / DualSense | Sluggish emulated pointer sticks; accidental diagonal Hard Drops | Native grid-focus traversal; D-pad lock option; dynamic button-glyph switching |

Two frequently overlooked multi-device edge cases silently generate negative store reviews after launch:
1. **Left-Handed & One-Handed Mirroring:** Around 10% of players operate phones predominantly left-handed—and even right-handed commuters routinely swap hands while carrying groceries. Placing an un-mirrored Undo or Fire button solely in the lower-right corner forces constant stretching; symmetrical full-width bottom trays (Figure 7.1) or a simple **Handedness Toggle** in Settings eliminates that asymmetry immediately.
2. **Extreme Aspect Ratios (`4:3` iPad to `21:9` / `32:9` Ultrawide):** Never stretch a `16:9` puzzle canvas or clip side-HUD queues at `4:3` / `16:10`. Anchor core grids to **safe-area layout containers** (accounting for iOS Dynamic Island, Android gesture pills, and foldable creases!) and fill ultrawide desktop wings cleanly with **ambient background extension or subtle textured borders** rather than abrupt hard-black pillars that players often mistake for broken resolution support.

---

## 3. Low-Latency D-Pad & Keyboard Handling: The *Tetris* Benchmark

No puzzle genre punishes sloppy input code more visibly than falling-block action-puzzlers (*Tetris*, *Puyo Puyo*, *Lumines*). Competitive players evaluate a client by **five explicit handling timers** documented across modern Guideline clients such as *TETR.IO* and `tetris.com` ([Mythras Handling Guide, 2026](https://gamertagmythras.com/blog/tetris/tetris-tetrio-handling-settings-guide); [TETR.IO](https://tetr.io/)):

```mermaid
flowchart LR
    A["Key / D-Pad Press (t = 0 ms)"] --> B["Immediate 1-Cell Shift"]
    B --> C{"Still Held After DAS Window?"}
    C -->|"No"| D["Tap Completed"]
    C -->|"Yes (e.g., 100-167 ms)"| E["Auto-Repeat Loop Starts"]
    E --> F["Shift 1 Cell Every ARR ms (0 ms = Instant Wall Snap)"]
    F --> G["Piece Touches Stack → Lock Delay Starts (500 ms Default)"]
    G --> H["Move / Rotate Resets Lock Delay (Capped at 15 Resets)"]
    H --> I["Hard Drop → DCD Suppresses Accidental Repeat on Next Piece"]
```

- **DAS (`Delayed Auto Shift`):** Milliseconds between holding Left/Right and continuous auto-repeat engaging. Too short causes accidental wall-slams for novices; too long feels like wading through mud for veterans. *Guideline default* is historically conservative (~167 ms / 10 frames at 60 fps); competitive *TETR.IO* players commonly tune far lower while preserving **DAS charging** during spawn entry delay (`ARE`).
- **ARR (`Auto Repeat Rate`):** Milliseconds per lateral step once `DAS` fires. `ARR = 0` teleports the piece instantaneously to the left or right wall—enabling the mathematical **two-keypress finesse property** under SRS where *every* board column and orientation is reachable in ≤2 horizontal/rotation inputs prior to hard drop ([Mythras Finesse Guide, 2026](https://gamertagmythras.com/blog/tetris/tetris-finesse-guide)).
- **DCD (`DAS Cut Delay`):** Brief grace suppression immediately after a hard drop or rotation that prevents leftover directional holds from unintentionally flinging the *next* spawned piece sideways.
- **SDF (`Soft Drop Factor`):** Speed multiplier while holding Down (`1×`–`40×` or `∞` instant drop to stack surface for T-spin tucking).
- **Lock Delay & Reset Caps:** In `tetris.com`'s Guideline implementation, base lock delay tightens smoothly at high gravity—from **450 ms at Level 20** down to **200 ms at Level 25**, **167 ms at Level 28**, and **150 ms at Level 30**—with **move-reset capping** preventing infinite floating stalls ([Hard Drop Wiki — tetris.com](https://harddrop.com/wiki/Tetris_at_tetris.com)).

**Cross-genre takeaway for Senior PMs:** Even non-*Tetris* games benefit from **input buffering** (queueing a swap or rotate pressed 80–120 ms *before* a spawn/cascade ends so the action fires on Frame 1 of legal control) and **D-pad diagonal-locking** (disabling mushy analog sticks in favor of crisp discrete D-pad/keyboard mapping—or adding software deadzones so an Up press never misfires Hard Drop!).

---

## 4. Console & Handheld Targets: Switch / Switch 2 & Steam Deck

Portable consoles created a golden second home for premium indie puzzle games (*Suika Game*, *Dorfromantik*, *Grindstone*, *Tetris Effect*, *Peglin*, *Ballionaire*). Each carries non-negotiable ergonomic traps:

### 4.1 Nintendo Switch & Switch 2 (Docked vs. Handheld vs. Tabletop)

- **Dual-Context Viewing Distance:** Handheld mode sits **~30 cm** from the player's eyes with optional capacitive touch; docked TV mode sits **2–3 meters** across a living room using Joy-Con or Pro Controller. Fonts and tile silhouettes legible on a 6–7 inch screen held inches away can blur catastrophically from a couch unless **TV safe-zone margins** and minimum high-contrast glyphs are tested on an actual television!
- **Case Studies in Native Feel:**
  - ***Suika Game* (Aladdin X, 2021/2023):** Engineered directly for living-room Japanese Aladdin projector remotes and Joy-Con simplicity—Left/Right nudge + single Drop button—explaining its effortless Switch viral explosion ([Wikipedia — Suika Game](https://en.wikipedia.org/wiki/Suika_Game)).
  - ***Grindstone* (Capybara Games, Apple Arcade 2019 → Switch Dec 2020 → PC 2021):** Crucially adapted touch-drag chaining into **crisp stick/D-pad path-drawing with Undo-backtrack** and face-button confirm, winning glowing console reviews rather than feeling like a clumsy cursor port ([Nintendo Life, 2020](https://www.nintendolife.com/reviews/switch-eshop/grindstone); [OpenCritic](https://opencritic.com/game/10698/grindstone)).
  - ***Dorfromantik* (Toukana Interactive, 2021/2022):** Paired mouse-friendly PC camera pan/zoom with effortless analog tile-cursor snapping and bumper-rotation on Switch ([Wikipedia — Dorfromantik](https://en.wikipedia.org/wiki/Dorfromantik)).
- **Switch 2 (2025–2026 Ecosystem):** Switch 2's **HD Rumble 2.0** wideband LRAs deliver crisp sub-millisecond tactile clicks ideal for tile placement and bounce feedback ([MKAU Gaming, 2026](https://www.mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/)), while publishers like Max Inferno (*A Little to the Left*) shipped **Nintendo Switch 2 Edition** upgrade paths highlighting crisp handheld resolution and pointer ergonomics ([Nintendo Life, 2026](https://www.nintendolife.com/guides/all-nintendo-switch-2-edition-games-upgrade-packs-and-free-performance-updates)).

### 4.2 Steam Deck (`1280×800` Verified Checklist)

For PC-first puzzle indies (*Peglin*, *Ballionaire*, *Dorfromantik*, *ISLANDERS*, *Tetris Effect*), earning Valve's **Steam Deck Verified** badge directly boosts right-sidebar wishlist conversion ([IndieWolverine, 2026](https://indiewolverine.com/steam-wishlists-guide/)). Valve tests four pillars—**Input, Display, Seamlessness, and System Support** ([Steam Page Analyzer, 2026](https://www.steampageanalyzer.com/blog/steam-deck-store-page-optimization)):

1. **Native `1280×800` (`16:10`) Support:** Utilize the extra 80 vertical pixels gracefully rather than slapping black letterbox bars onto a `16:9` lock.
2. **Text Legibility Floor (`>= 9 px` @ `1280×800`):** Interface text must read comfortably at **~30 cm (12 inches)**; Valve's commonly documented baseline rejects glyphs falling below **9 px height** at `1280×800`—and best-in-class cozy puzzlers target `16–22 px+` for effortless squinting-free comfort ([Steam Deck Guide / GitHub](https://github.com/renpy/steam-deck-guide)).
3. **Full Controller Navigation + Matching Glyphs:** Zero mouse-only launchers; every menu, settings slider, and relic tooltip must support **D-pad focus traversal** with dynamic Steam Input / ABXY glyphs.
4. **Bulletproof Suspend / Resume:** Handheld puzzle players *constantly* hit the Sleep button mid-turn. Test putting the Deck to sleep mid-cascade, mid-audio-loop, and offline—confirming zero audio crackle, zero physics explosions on wake (`dt` clamping!), and zero lost progress!
5. **Thermal & Battery Efficiency:** A 2D puzzle game running uncapped at 400 fps drains battery and spins Deck fans unnecessarily. Cap defaults at a rock-solid **60 fps** (or 90 fps OLED opt-in) with lightweight shaders so players get 5–7 hours of quiet couch battery life.

---

## 5. What Worked vs. What Failed & Why

| Platform / Input Area | What Worked | What Failed | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **Mobile Orientation** | *Royal Match* / *Threes!* native portrait thumb-arc layout | Forcing landscape two-handed controls for a 3-minute match-3 commuter loop | Portrait doubles accessible micro-session moments & matches vertical UA ad feeds |
| **Touch vs. Aiming** | Offset/slingshot drag + visible dotted sightline; drag-anywhere drop steering | Placing trajectory ball/tile directly under an opaque thumbtip | Precision failures feel like "cheap controls," spiking D1 churn and 1-star reviews |
| **Input Latency & Buffering** | Custom `DAS`/`ARR`/`DCD` + SRS 2-keypress finesse + 80–120 ms action buffering | Unbuffered drop/swap inputs dropped silently during brief cascade animations | Responsive latency separates beloved classics from "sticky" clones |
| **Console Porting** | *Grindstone* native stick/D-pad pathing + backtrack undo | Lazily shipping an emulated slow thumbstick-driven mouse cursor on Switch | Console reviewers punish sluggish cursor emulation mercilessly |
| **Steam Deck Readiness** | Native `1280×800` `16:10` UI + full D-pad menus + rock-solid suspend/resume | Tiny 7 px PC tooltip fonts, mouse-only pause dialogs, audio glitches on wake | Verified badge removes purchase friction for the booming handheld PC market |
| **Platform Glyphs & Accessibility** | Dual tap-A-tap-B + swipe-drag support; dynamic ABXY/PS/keyboard prompts | Hardcoding `Press SPACE` hints inside a controller or touch port | Eliminates onboarding confusion & supports players with motor impairments |

---

## 6. Senior PM Decision Guidelines

1. **Pick One Primary Posture Before Coding:** Decide at Day 1 whether your game is **one-thumb portrait mobile-first** (then optionally framed in sidebars for PC) or **16:9 landscape PC/handheld-first** (with intentional mobile reflow). *Never* compromise both simultaneously into a cramped middle-ground canvas.
2. **Test on Your Worst Target Hardware Monthly:** Put real alpha builds onto (a) a cheap 5-year-old mid-tier Android phone *held one-handed while standing*, (b) a Steam Deck at `1280×800`, and (c) a TV 2.5 meters across the room. Ergonomic defects invisible on a 27-inch dev monitor jump out instantly.
3. **Budget Native Input Translation for Console Ports:** When pitching Switch/Switch 2 or Steam Deck ports of a touch/mouse game (*Peglin*, *Grindstone*, *Dorfromantik*), reserve **4–8 engineering weeks** exclusively for focus-graph D-pad UI navigation, glyph swapping, offset touch/stick aiming, and suspend/resume state hardening.
4. **Expose Handling Sliders on Action-Puzzlers:** Any real-time falling-block or speed-stacking title *must* expose tunable `DAS`, `ARR`, `DCD`, and `SDF` plus both CW and CCW rotation binds. Default conservatively for newcomers; let veterans dial in `0 ms` snap.
5. **Enforce a `dt` Clamp on Mobile/Deck Wake:** Never trust raw frame-delta after OS sleep—clamp simulation `dt` to `<= 0.05 s` and pause physics cleanly during app backgrounding so resuming on the subway never triggers a sudden unfair top-out or physics explosion.

---

## References

- Atay Games. (2026). *Best One-Handed Games to Play While Waiting*. [ataygames.com/blogs/waiting-room-games-one-handed](https://ataygames.com/blogs/waiting-room-games-one-handed)
- Declaration of VAR. (2023). *Steam Deck Hardware & Touchscreen Impressions*. [decovar.dev/blog/2023/04/10/steam-deck/](https://decovar.dev/blog/2023/04/10/steam-deck/)
- GamerTag Mythras. (2026). *TETR.IO Handling Settings Explained: DAS, ARR, SDF, DCD* ([gamertagmythras.com/blog/tetris/tetris-tetrio-handling-settings-guide](https://gamertagmythras.com/blog/tetris/tetris-tetrio-handling-settings-guide)) & *Tetris Finesse Guide* ([gamertagmythras.com/blog/tetris/tetris-finesse-guide](https://gamertagmythras.com/blog/tetris/tetris-finesse-guide)).
- Hard Drop Tetris Wiki. (2025). *Tetris at tetris.com (Lock Delay & Guideline Rules)*. [harddrop.com/wiki/Tetris_at_tetris.com](https://harddrop.com/wiki/Tetris_at_tetris.com)
- Hoober, S. / UXmatters. (2013). *How Do Users Really Hold Mobile Devices?* [uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)
- Hurff, S. (2014). *Facebook Paper's Gestural Hell (Thumb Zone)*. [scotthurff.com/posts/facebook-paper-gestures/](https://www.scotthurff.com/posts/facebook-paper-gestures/)
- IndieWolverine. (2026). *The Definitive Guide to Steam Wishlists*. [indiewolverine.com/steam-wishlists-guide/](https://indiewolverine.com/steam-wishlists-guide/)
- MKAU Gaming. (2026). *Haptic Heavens: How The Nintendo Switch 2 Joy-Cons Redefine Gaming Immersion*. [mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/](https://www.mkaugaming.com/haptic-heavens-how-the-nintendo-switch-2-joy-cons-redefine-gaming-immersion/)
- Nintendo Life. (2020). *Grindstone Review (Switch eShop)*. [nintendolife.com/reviews/switch-eshop/grindstone](https://www.nintendolife.com/reviews/switch-eshop/grindstone)
- Nintendo Life. (2026). *All Nintendo Switch 2 Edition Games & Upgrade Packs*. [nintendolife.com/guides/all-nintendo-switch-2-edition-games-upgrade-packs-and-free-performance-updates](https://www.nintendolife.com/guides/all-nintendo-switch-2-edition-games-upgrade-packs-and-free-performance-updates)
- OpenCritic. *Grindstone Reviews*. [opencritic.com/game/10698/grindstone](https://opencritic.com/game/10698/grindstone)
- Ren'Py / Steam Deck Guide (Archived). (2026). *Text Legibility Standards*. [github.com/renpy/steam-deck-guide](https://github.com/renpy/steam-deck-guide)
- Steam Page Analyzer. (2026). *Steam Deck Optimization for Store Pages*. [steampageanalyzer.com/blog/steam-deck-store-page-optimization](https://www.steampageanalyzer.com/blog/steam-deck-store-page-optimization)
- Steam Store. *Tetris Effect: Connected* ([App 1003590](https://store.steampowered.com/app/1003590/)).
- TETR.IO. *Competitive Stacker Client*. [tetr.io](https://tetr.io/)
- ux.center. (2026). *The Thumb Zone: Where Do Buttons Go on a Phone?* [ux.center/en/patterns/thumb-zone/](https://ux.center/en/patterns/thumb-zone/)
- Wikipedia. *Dorfromantik* ([en.wikipedia.org/wiki/Dorfromantik](https://en.wikipedia.org/wiki/Dorfromantik)), *Royal Match* ([en.wikipedia.org/wiki/Royal_Match](https://en.wikipedia.org/wiki/Royal_Match)), *Suika Game* ([en.wikipedia.org/wiki/Suika_Game](https://en.wikipedia.org/wiki/Suika_Game)).
- YouTube Walkthrough Reference. *Royal Match Portrait Gameplay Capture*. [youtube.com/watch?v=UjDAoFAVsoU](https://www.youtube.com/watch?v=UjDAoFAVsoU)

[← Topic Index](../README.md) | [← Previous](./26_art_styles_board_readability_and_colorblind_ux.md) | [Next →](./28_ui_hud_onboarding_and_zero_text_tutorials.md)
