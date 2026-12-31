[← Topic Index](../README.md) | [← Previous](./23_platforms_touch_gamepad_and_mouse_ergonomics.md) | [Next →](./25_physics_grid_state_machines_and_engine_tooling.md)

# Chapter 8: UI/HUD Architecture, Zero-Text Interactive Onboarding, Queue Previews & Streak/Score Telemetry

*In casual puzzle games, nobody reads the manual—and every extra word inside a tutorial dialog quietly bleeds Day-1 retention. A player who clicks "Play" on Steam or installs a mobile F2P match-3 expects to **understand the core verb in under five seconds**, **read every remaining objective inside a one-second glance**, and **play effortlessly in Tokyo, Berlin, or São Paulo without a single clipped label**. Great puzzle UI behaves like a silent tour guide: transparent until needed, unmistakable the instant confusion threatens, and ruthlessly stripped of clutter.*

This chapter codifies the UX architecture powering the genre's highest-converting first-time user experiences (FTUE) and cleanest HUDs. Grounded in cognitive-UX onboarding science (**Celia Hodent**), primary developer correspondence (*Threes!*), and localization-expansion benchmarks, it covers the **first-60-second zero-text tutorial sequence**, **forward queue previews**, **idle hint shimmer pacing**, **undo vs. irreversible commitment**, **minimalist vs. multi-mode hub menus**, and **HUD localization bloat traps**.

---

## 1. Zero-Text Interactive Onboarding: The First 60 Seconds

As former Epic Games UX Director **Celia Hodent, PhD** emphasizes in her GDC 2016 talk *"The Gamer's Brain, Part 2: UX of Onboarding and Player Engagement"*, free-to-play and casual titles live or die inside the first minutes of exposure—meaning onboarding must respect human **working memory limits**, teach through **learning-by-doing** rather than wall-of-text modals, and preserve early **competence and autonomy** ([Celia Hodent, 2016](https://celiahodent.com/gamers-brain-ux-onboarding/); [GDC Vault, 2016](https://www.gdcvault.com/play/1023231/The-Gamer-s-Brain-Part); [GDC 2016 Slides PDF](https://media.gdcvault.com/gdc2016/Presentations/Hodent_Celia_TheGamersBrain.pdf)).

The gold-standard casual puzzle FTUE compresses *understanding, mastery, and reward* into a **four-beat zero-text sequence** executed directly on a live playable board (often with an impossible-to-fail Level 1, per [Elseland / King Level-Design Analysis, 2026](https://www.elseland.ai/blog/candy-crush-level-design)):

```mermaid
flowchart LR
    A["0-10s: Beat 1 — Forced Highlight Move 1 (Spotlight + Animated Hand, Zero Text)"] --> B["10-25s: Beat 2 — Safe Discovery Move 2 (Unmasked Board, Free 3-Match or Drop)"]
    B --> C["25-45s: Beat 3 — Special / Combo Reward (Authored 4-Match -> Rocket / Bomb Trigger)"]
    C --> D["45-60s+: Beat 4 — Blocker Intro (New Mechanic Shown Live on Level 2-3 Only)"]
    D --> E["Persistent Rule: 1 Mechanic per Stage, Zero Paragraph Popups"]
```

1. **Beat 1 — Forced-Highlight Action (`0–10 s`):** Darken irrelevant cells with a soft scrim, animate a glowing directional swipe or drop arrow across **two unmistakably highlighted tiles**, and accept *only* that legal move (preventing embarrassing accidental misses). Zero sentences; zero `"OK, Got It!"` buttons.
2. **Beat 2 — Safe Discovery (`10–25 s`):** Remove the scrim immediately so the player retains agency. Load a generous authored board with 3–4 blazingly obvious matches (or high-margin drop targets) and generous move count so the player feels **clever**, not micromanaged.
3. **Beat 3 — Escalated Payoff (`25–45 s`):** Engineer an early 4-in-a-row or chain reaction (teaching special creation organically through fireworks and flying goal icons snapping straight into the HUD target tray—spatial *signifier-to-counter* coupling!).
4. **Beat 4 — Progressive Blocker Introduction (`45–60 s+` / Level 2–5):** Never introduce two blockers simultaneously. Level 2 introduces *crates* next to easy matches; Level 3 introduces *ice/grass*; later episodes stagger *lock/key* or *shielded* mechanics one beat at a time so working memory never overflows.

Compare this against the classic **modal wall-of-text trap**: popping up a 4-sentence instruction card *before* the player has ever touched a tile triggers instant dismissal without reading—leaving the player helpless ten seconds later when the mechanic actually appears! As Asher Vollmer and Greg Wohlwend discovered over **multiple painful tutorial rewrites** chronicled in the *Threes!* email archive (August–December 2013), getting a seemingly tiny 4×4 sliding puzzle to teach `1 + 2 = 3` and `3 + 3 = 6` cleanly required stripping wordiness down to **physical drag previews**, live face reactions, and short staged board prompts ([Threes Emails](https://asherv.com/threes/threemails/)).

---

## 2. Information Architecture: 1-Second Glanceability & Minimalist vs. Hub HUDs

During active play, a puzzle HUD must answer **exactly three questions in under one second**:
1. **What am I trying to clear or achieve?** (Target icons / score threshold / goal ring)
2. **How much runway do I have left?** (Moves / balls / remaining tile stack / timer / top-out danger line)
3. **What is my next tactical opportunity?** (Next/Hold preview / evolution ring / booster stock)

### 2.1 Minimalist Floating HUD (*Dorfromantik*) vs. Multi-Mode Hub (*Bejeweled 3*)

Toukana Interactive's ***Dorfromantik*** (2021/2022) achieves arguably the cleanest HUD in modern cozy PC/console puzzle design: zero framing chrome, zero persistent text explanations, and pure floating vector signifiers anchored delicately to viewport corners.

![Dorfromantik minimal floating HUD with score, tile stack, and single undo icon](../screenshots/dorfromantik_01.jpg)
*Figure 8.1: Steam PC capture of **Dorfromantik** ([Steam App 1455840](https://store.steampowered.com/app/1455840/Dorfromantik/)). Nearly the entire pastel-pink canvas is reserved for the growing hexagonal village, river, forest, and steam-train diorama. Floating HUD elements reduce strictly to essentials: top-left biome/menu hex icon; top-right crisp score counter (`1600`) and two circular quest/biome progress gauges; bottom-right 3-tile vertical **preview stack** (`79` remaining tiles badge) paired with a single hexagonal **Undo** icon. Zero explanatory prose clutters the screen.*

Now contrast *in-game minimalism* with **entry-hub clarity**: how do you surface *multiple* distinct game modes without burying players under nested dropdowns? PopCap's ***Bejeweled 3*** (2010) solved this with an iconic **radial mode-tree hub**:

![Bejeweled 3 clean 4-mode hub menu with locked ? mystery orbs](../screenshots/bejeweled_3_03.jpg)
*Figure 8.2: Steam PC capture of **Bejeweled 3** ([Steam App 78000](https://store.steampowered.com/app/78000/)). On a calm sunset-cloud sky, four glittering diamond orbs expose the four core pillars immediately—`CLASSIC`, `ZEN`, `LIGHTNING`, and `QUEST`—while **four smaller `?` mystery orbs** sprout organically from the branches, telegraphing secret unlockable modes (*Butterflies*, *Diamond Mine*, *Ice Storm*, *Poker*) without walls of lock-text or greyed-out cluttered tiles. Only `BACK` and `QUIT` anchor the lower corners.*

Notice how Figure 8.2 **weaponizes curiosity** as UI architecture: players glance at four clear choices plus four intriguing `?` sockets and intuitively ask *"How do I light those up?"*—driving organic mode exploration without a single push notification.

---

## 3. Queue Previews, Idle Hint Timers & Undo vs. Commitment

Three micro-UX systems silently dictate whether a puzzle feels *strategic and fair* or *punitive and opaque*.

### 3.1 Forward Queue Previews Across Lineages

| Game / Subgenre | Visible Queue Depth | Why That Exact Depth Works | Failure Mode If Too Short or Too Long |
| :--- | :--- | :--- | :--- |
| **Guideline *Tetris*** (`tetris.com`, *Tetris Effect*) | **3–5 Next pieces + 1 Hold slot** ([Hard Drop Wiki](https://harddrop.com/wiki/Tetris_at_tetris.com)) | Enables planning combos, T-spins, and bag-seam deduction | `1 Next` (*NES Tetris*) spikes pure reaction panic; `Hold` removes recovery frustration for casuals |
| ***Puyo Puyo Tsu*** | **2 Next pairs** (standard modern queue) | Crucial for building multi-chain triggers before opponent garbage drops | `0` preview breaks deliberate chain engineering entirely |
| ***Threes!*** | **1 Next card** (color + `+` pip if bonus ≥ 6) | Forces deliberate spatial planning around *exact* incoming `1`/`2`/`3` card without overwhelming a 4×4 board | Removing preview turns tactical placement into blind gambling |
| ***Suika Game*** | **1 Next fruit + Evolution Ring** (circular 11-fruit sequence!) | Evolution ring eliminates memorizing merge order (Cherry → … → Watermelon) ([Wikipedia](https://en.wikipedia.org/wiki/Suika_Game)) | Hiding the evolution chart forces newcomers to alt-tab to wikis mid-run |
| ***Dorfromantik*** | **Top 3 hex tiles stacked vertically** (Fig. 8.1) | Shows immediate placement *plus* 2 upcoming tiles for river/railroad continuity without causing analysis paralysis | Showing 10+ tiles paralyzes cozy players into spreadsheet optimization |

### 3.2 Idle Hint Shimmer Timing (*Bejeweled*, *Candy Crush*, *Royal Match*)

When players scan a busy 8×8 grid and stall, frustration accumulates exponentially past 10 seconds. Classic PopCap and F2P match-3 standards address this with a **non-verbal idle hint shimmer** (*observed standard range: ~5–8 seconds of inactivity*, shorter inside onboarding tutorials at ~3 seconds):
- **Subtle Physical Affordance:** Gently wobble, pulse, or highlight the two swappable tiles (or illuminate a sparkling ring) rather than displaying a patronizing `"Stuck? Click Here!"` modal.
- **Prioritize Objective-Progress Moves:** Naive hint solvers point out the first legal match from `[0,0]`—often suggesting a useless top-corner 3-match when a killer 4-match rocket sits one row above an objective crate! Smart hint engines score candidate moves against remaining goals (without spoiling the *entire* level) so hints feel helpful rather than dim-witted.
- **Respect Toggle Preferences in Cozy / Skill Modes:** Hardcore timed-score or zen thinkers often find 5-second shimmers nagging; expose a quick **Hint Delay (`Off` / `Normal` / `Fast`)** or on-demand hint button (like *Bejeweled Deluxe*'s purple `+15` orb seen in Figure 6.1!).

### 3.3 Undo vs. Irreversible Commitment

The decision to ship an **Undo button** flips the fundamental emotional contract of a puzzle:

- **Ship Undo (1-Step or Unlimited)** for **cozy spatial optimizers & misclick-prone touch UIs** (*Dorfromantik*, *Picross*, *Mini Metro* line redraws, *A Little to the Left* free repositions). In *Dorfromantik* (Fig. 8.1), accidental rotation misplacements hurt *deeply* on a 90-minute town run—so a single-step hex Undo protects players from interface slips while keeping strategic commitment intact.
- **Kill Undo** when **committed tension, RNG surprise, or fast score-chasing** *is* the core thrill. On **November 27, 2013**, *Threes!* creator **Asher Vollmer** famously titled an internal dev email **`"Asher Kills Undos"`** ([Threes Emails](https://asherv.com/threes/threemails/))—removing undo because peeking at future card spawns turned taut survival risk into sterile undo-scumming! Similarly, *Suika Game*, *Peggle*, *Tetris*, and move-limited F2P match-3 titles (*Royal Match*, *Candy Crush*) lock every release—replacing undo with **high-visibility drag previews** and **pre-drop cancellation** (sliding a finger *away* from the board cancels a drop or swap before commit).

---

## 4. Streak, Score & Loss-Aversion Telemetry (*Super Light Ball* Lesson)

In modern F2P and roguelite hybrids, HUD telemetry is no longer passive bookkeeping—it drives **moment-to-moment emotional stakes**:

- **Win-Streak Buff Badges:** Naavik's March 2024 analysis of *Royal Match*'s **Super Light Ball** (unlocked at Level 292) documents how an ultra-visible powered-up streak badge simultaneously accelerates level-clear euphoria **and** dramatically intensifies **loss aversion**—driving higher D14+ revenue without harming D30 retention *so long as* the base game stays fair and relaxing ([Naavik, 2024](https://naavik.co/digest/puzzle-games-go-super/)).
- **Progress-to-Goal Micro-Telemetry:** Replacing bare numeric countdowns (`14/25 orange`) with **diegetic physical bars** (*Peggle*'s rising orange `FEVERMETER`, *Dorfromantik*'s circular quest rings, *Royal Match*'s green checkmarks popping on completed target cards) lowers numeracy load and amplifies *Zeigarnik effect* completion tension ("just 2 grass tiles left!").
- **Post-Run & Mid-Run Social Sharing Telemetry:** Clean summary badges displaying **Seed ID**, **Clear Time / Highest Chain**, and **Personal Best Delta** (*Balatro*-style, *Mini Metro* weekly scorecards, *Tetris Effect* zone-line peak) turn single-player HUD data into instant Discord/Reddit bragging artifacts.

### 4.1 Cross-Genre HUD Telemetry Matrix (1-Second Glance Audit)

| Title | Primary Goal Signifier | Runway / Pressure Counter | Streak / Risk Gauge | Recovery / Safety Valve | Visual Footprint (*Approx. Est.*) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ***Royal Match*** | Top-left `Target` icon cards w/ live green checkmarks | Top-right bold `Moves` numeral (`12`) | Central King Robert expression + Super Light Ball aura | Bottom centered booster tray (Hammer, Arrow, Cannon, Jester) | ~18%–22% chrome (top + bottom strips) |
| ***Candy Crush Saga*** | Floating order/jelly icons & star threshold bar | Large top/side move countdown | Golden crown / win-streak starting-booster icons | Bottom/side lollipop hammers & free reshuffle | ~20%–25% chrome |
| ***Peggle Deluxe*** | Orange peg count + lit `FEVERMETER` column | Left vertical `BALL-O-TRON` tube of physical balls | `x2` → `x3` → `x5` → `x10` right-hand multiplier glass | Top-center power-up portrait (`FLIPPERS 4`) | ~22% frame border (high diegetic clarity) |
| ***Tetris Effect*** | `LINES 26/30` objective counter | Rising stack height vs. top-out rim + `TIME` | Circular `ZONE` charge ring pulsing beside matrix | Dedicated top-left `HOLD` slot + `NEXT` queue | ~10%–12% floating numeric text |
| ***Dorfromantik*** | Circular biome/quest rings + `1600` score | Bottom-right 3-tile vertical preview stack (`79`) | Soft edge-snap glow on perfect 6-sided fits | Single hexagonal `↺` **Undo** button | **<8% chrome** (pure floating icons) |
| ***Peglin*** | Enemy HP bar above board + crit/refresh peg icons | Visible remaining orb deck strip | Damage preview floating beside aiming line | Relics shelf + discard/reload indicator | ~25%–30% upper combat band |

**Why Diegetic Anchoring Beats Dashboard Spreadsheets:** Notice that *Peggle* literally stacks physical silver spheres inside its `BALL-O-TRON` tube, *Dorfromantik* stacks literal hexagonal 3D tiles at the corner, and *Royal Match* pops animated green checkmarks directly onto objective pictures. Players never have to decode abstract labels like `"Turns Rem."` or `"Target Inventory"`—dramatically accelerating the **1-second glance test** on cramped mobile screens and **stream thumbnails** alike.

### 4.2 Diagnosing Real-World Onboarding: *Match-3* vs. *Cozy Sandbox*

The exact zero-text cadence flexes based on **punishment tolerance** and **cognitive verb count**:
- **Move-Limited F2P Match-3 (*Royal Match* / *Candy Crush*):** Because installs come heavily from 15-second paid-UA clips with zero commitment, the **first 20 seconds cannot afford a single failed swipe**. Forced-spotlight highlighting teaches swapping on Move 1, rewards with immediate cascading physics + flying collection orbs on Move 2, and reveals the castle meta *only after* Level 1 drops a gold-star victory burst.
- **Spatial Cozy Placement (*Dorfromantik*, *ISLANDERS*):** Rather than locking the screen with a mandatory scrim, *Dorfromantik* pairs **minimal non-blocking icon prompts** (hover rotation icon + glowing white perfect-edge outlines + subtle musical swell when matching a forest edge) with forgiving single-step Undo—inviting curiosity and tactile experimentation from Tile 1 without sacrificing cozy autonomy.
- **Warning — Over-Handholding in Premium Indies:** Conversely, forcing Steam puzzle veterans through five patronizing `"click HERE to rotate!"` spotlight pauses triggers immediate refund irritation. Best practice for dual-ecosystem launches: **keep Beat 1 mandatory-free or skippable after 1 input**, and surface deeper combo hints purely via responsive previews and micro-audio chimes.

---

## 5. HUD Localization Bloat Traps (German, Finnish & CJK!)

English is one of the most compact Western scripts—meaning puzzle UI designed exclusively around tight English button labels routinely **explodes** upon translation into global launch markets. Industry localization benchmarks document dramatic length swings ([Gridly, 2024](https://www.gridly.com/blog/game-ui-design-localization-best-practices); [Abdun Nahid, 2026](https://abdunnahid.com/blog/localization-what-breaks/); [UserIntuition, 2026](https://www.userintuition.ai/posts/multilingual-ux-research-test-products-across-languages/); [LILT, 2026](https://lilt.com/blog/software-localization)):

| Language / Script | Average Length vs. English | Extreme Short-UI Example | Classic HUD Failure Mode | Engineering Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| **German (`de-DE`)** | **`+30%` to `+35%`** | `"Save"` (4 chars) → `"Speichern"` (9 chars, **`+125%`**) | Compound nouns overflow rigid 1-line button pills & top target cards | Design elastic containers sized for `+40%` width; allow 2-line wrap over tiny font shrinking |
| **Finnish (`fi-FI`)** | **`+30%` to `+40%`** | Verb/noun suffixes stretch headers dramatically | Truncated tooltip badges & clipped modal headers | Stress-test CI layouts with pseudo-localized `[~~~Text~~~]` padding strings |
| **French (`fr-FR`)** | **`+15%` to `+30%`** (much higher on 1-word verbs!) | `"Save"` → `"Enregistrer"` (11 chars, **`+175%`**) | Primary `"PLAY"` / `"RETRY"` buttons clip horizontally | Replace prose buttons with **universal iconography** (`↺`, `▶`, `⚙`) wherever unambiguous! |
| **Chinese / Japanese (`CJK`)** | **`-30%` to `-50%`** shorter width | Tight character density but **taller visual stroke complexity** | Tiny 9–11 px English bitmap fonts turn complex Hanzi/Kanji into illegible smudges! | Ship dedicated crisp **fallback CJK font atlases** + higher minimum pixel height & line spacing |
| **Arabic / Hebrew (`RTL`)** | Often `-15%` to `-25%` shorter | Right-to-left reading & ligature shaping | Back/Next arrows, progress bars, & preview stacks point the wrong way | Mirror directional HUD flows & test ligature/line-height shaping explicitly |

**The Ultimate Puzzle Localization Shortcut:** Every sentence you replace with a **clear icon + crisp number** (compare *Dorfromantik*'s `79` stack badge and `↺` icon in Figure 8.1, or *Royal Match*'s `Moves 12` + objective pictures in Figure 7.1) cuts **both** your translation invoice **and** your LQA layout-bug backlog toward zero!

---

## 6. What Worked vs. What Failed & Why

| UI / Onboarding Lever | What Worked | What Failed | Why It Matters Commercially |
| :--- | :--- | :--- | :--- |
| **FTUE Sequence** | 4-beat zero-text forced-move → safe discovery → reward → staggered blocker | Multi-slide modal text tutorials before Move 1 | Drops D0/FTUE churn sharply; players learn verbs 3× faster via action than prose |
| **In-Game HUD Chrome** | *Dorfromantik* floating icons + *Royal Match* clear top-bar targets | Heavy stone/wood frames eating 30% of viewport with redundant stats | Maximizes live tile/piece size on small mobile & Steam Deck displays |
| **Mode-Select Hub** | *Bejeweled 3* 4-orb tree + 4 glowing `?` mystery sockets | Text-heavy carousel lists of locked modes requiring tooltip hovers | Sparks curiosity and drives cross-mode playtime & retention |
| **Queue Previews** | *Suika* evolution ring; *Tetris* Hold + 3–5 Next; *Dorfromantik* 3-tile stack | Hiding upcoming merge hierarchy or spawning blind into tight boards | Converts pure luck frustration into readable forward-planning satisfaction |
| **Undo Architecture** | 1-step Undo in *Dorfromantik* (anti-misclick); no Undo in *Threes!* (tension) | Adding unlimited undo to card/RNG survival games (*undo-scumming*) | Protects the intended emotional core while preventing UI-slip rage-quits |
| **Localization Strategy** | Icon-first HUD + elastic containers + CI pseudo-localization | Fixed-width English pills + tiny bitmap fonts failing on German/CJK | Prevents embarrassing store-page/LQA review hits in EU & East Asian revenue markets |

---

## 7. Senior PM Decision Guidelines

1. **Run the "Muted Non-English Speaker" FTUE Test:** Hand an alpha build with **all English text replaced by gibberish/pseudo-loc (`[Ñëxt~]`)** and **audio muted** to a fresh playtester. If they cannot finish Level 1–2 and accurately point to their win/loss conditions within 60 seconds, your zero-text onboarding is broken.
2. **Require One-Second Objective Audits:** Every level screenshot must pass the hallway glance test: cover the image after 1 second and ask a colleague *"What do you need to collect, and how many turns are left?"* If they hesitate, boost target icon contrast or strip decorative clutter.
3. **Right-Size Queue Preview Depth Through Playtesting:** Never default to "zero preview" out of minimalism or "ten previews" out of generosity. Test `1`, `2`, and `3` previews directly—watching whether players stall with analysis paralysis or groan at unfair spawns.
4. **Automate Pseudo-Localization in Your Build Pipeline:** Before spending a dime on human translators, enable a CI pseudo-loc locale expanding every string by `+35%` with accented tall glyphs (`ÅÉÎÕÜ`), plus verify real Noto/CJK font legibility at `1280×800` (Steam Deck) and `360 dp` (compact Android).
5. **Instrument Onboarding Funnel Drop-Off Move-by-Move:** Log `level_1_start`, `move_1_complete`, `level_1_win`, `level_2_win`, and `level_5_win` individually. Any single step losing **>8%–10%** of new installs signals a specific UI signifier or forced-move ambiguity bug—fix that before buying paid UA!

---

## References

- Abdun Nahid. (2026). *Localization Is a Process, Not a Feature*. [abdunnahid.com/blog/localization-what-breaks/](https://abdunnahid.com/blog/localization-what-breaks/)
- Elseland. (2026). *Candy Crush Match-3 Level Design Lessons*. [elseland.ai/blog/candy-crush-level-design](https://www.elseland.ai/blog/candy-crush-level-design)
- Gridly. (2024). *7 Localization Best Practices for Game UI Design*. [gridly.com/blog/game-ui-design-localization-best-practices](https://www.gridly.com/blog/game-ui-design-localization-best-practices)
- Hard Drop Tetris Wiki. (2025). *Tetris at tetris.com*. [harddrop.com/wiki/Tetris_at_tetris.com](https://harddrop.com/wiki/Tetris_at_tetris.com)
- Hodent, C. (2016). *The Gamer's Brain, Part 2: UX of Onboarding and Player Engagement* (GDC 2016). [celiahodent.com/gamers-brain-ux-onboarding/](https://celiahodent.com/gamers-brain-ux-onboarding/) · [gdcvault.com/play/1023231](https://www.gdcvault.com/play/1023231/The-Gamer-s-Brain-Part) · [Slides PDF](https://media.gdcvault.com/gdc2016/Presentations/Hodent_Celia_TheGamersBrain.pdf)
- Karvande, H. / Naavik. (2024). *Puzzle Games Go SUPER!* [naavik.co/digest/puzzle-games-go-super/](https://naavik.co/digest/puzzle-games-go-super/)
- Karvande, H. / Naavik. (2025). *The Royal Blueprint: Easy to Copy … Or Not?* [naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/](https://naavik.co/digest/why-dream-games-success-is-a-challenge-to-replicate/)
- LILT. (2026). *Software Localization: A Practical Guide for Product Teams*. [lilt.com/blog/software-localization](https://lilt.com/blog/software-localization)
- Steam Store. *Bejeweled 3* ([App 78000](https://store.steampowered.com/app/78000/)), *Dorfromantik* ([App 1455840](https://store.steampowered.com/app/1455840/Dorfromantik/)).
- UserIntuition. (2026). *Multilingual UX Research: How to Test Products Across Languages*. [userintuition.ai/posts/multilingual-ux-research-test-products-across-languages/](https://www.userintuition.ai/posts/multilingual-ux-research-test-products-across-languages/)
- Vollmer, A. *The Threes Emails* ("11/27/13 Asher Kills Undos" & Tutorial Iterations). [asherv.com/threes/threemails/](https://asherv.com/threes/threemails/)
- Wikipedia. *Bejeweled (video game)* ([en.wikipedia.org/wiki/Bejeweled_(video_game)](https://en.wikipedia.org/wiki/Bejeweled_(video_game))), *Suika Game* ([en.wikipedia.org/wiki/Suika_Game](https://en.wikipedia.org/wiki/Suika_Game)).

[← Topic Index](../README.md) | [← Previous](./23_platforms_touch_gamepad_and_mouse_ergonomics.md) | [Next →](./25_physics_grid_state_machines_and_engine_tooling.md)
