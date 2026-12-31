[← Topic Index](../README.md) | [← Previous](./03_critical_game_compendium.md) | [Next →](./05_puyo_puyo_tsu.md)

# Case Study 1: Tetris (1984 Electronika 60 / 1989 Game Boy & Modern Guideline)

## 1. Metadata & Critical Dossier Table

| Field | Specification & Verified Context |
| :--- | :--- |
| **Title(s) Analyzed** | *Tetris* (Electronika 60, 1984; IBM PC, 1985), *Tetris* (Game Boy, 1989), *Tetris* (NES, 1989), & *Tetris Guideline* lineage (2001–2026) |
| **Original Creator** | Alexey Pajitnov (Dorodnitsyn Computing Center, Soviet Academy of Sciences); IBM PC port with Vadim Gerasimov & Dmitry Pavlovsky ([Gerasimov, n.d.](https://vadim.oversigma.com/Tetris.htm)) |
| **Key Developers & Publishers** | Electronika 60: Pajitnov · Game Boy / NES: Nintendo R&D1 (Director Satoru Okada, Producer Gunpei Yokoi, Composer Hirokazu Tanaka), licensed via Bullet-Proof Software (Henk Rogers) · Post-1996 stewardship: The Tetris Company / Blue Planet Software ([Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris)) |
| **Original Release Dates** | Electronika 60 prototype: June 1984 (1985 MS-DOS spread; West IBM PC: Jan 27–29, 1988) · Game Boy: Jun 14, 1989 (JP), Jul 31, 1989 (NA), Sep 28, 1990 (EU) · NES: Nov 1989 (NA), Feb 23, 1990 (EU) ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game)); [Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))) |
| **Playfield & Core Loop** | 10×20 well (Electronika 60, NES, Guideline + hidden buffer rows ≥22) · **10×18 well** (Game Boy) · 7 one-sided tetrominoes (`I, J, L, O, S, T, Z`) ([Hard Drop: Guideline, 2024](https://harddrop.com/wiki/Tetris_Guideline)) |
| **Control & Camera Model** | Fixed 2D orthographic well; D-pad / numpad horizontal shift & drop, clockwise/counterclockwise rotation buttons (1-button in Electronika 60; 2-button in Game Boy/NES/Guideline) |
| **Critical Benchmarks** | *GameRankings*: 90% (Game Boy) / 81% (GBC *Tetris DX*); *Famitsu*: 26/40 (or component sum listed as 29/40 in cross-review table—note source discrepancy); World Video Game Hall of Fame inaugural inductee (2015) ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game)); [The Strong Museum of Play, 2015](https://www.museumofplay.org/games/tetris/)) |
| **Commercial Performance** | **Disclosed Actual / Aggregated:** 520M+ copies franchise-wide as of 2022; **35M+** Game Boy units sold (incl. pack-in bundles); EA Mobile hit **100M** paid downloads by Jan 2010; **\$15M** 2003/2005 Elorg settlement bought out remaining rights ([Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris)) |
| **Modern Preservation** | Game Boy *Tetris* on Nintendo Switch Online (*Nintendo Classics*, Feb 2023 w/ online multiplayer); *Tetris Effect: Connected* (2018/2020); *Tetris Forever* (2024) ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game)); [Wikipedia: Tetris Effect, 2026](https://en.wikipedia.org/wiki/Tetris_Effect)) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

This case study synthesizes primary accounts, technical wiki specifications, legal decisions, and HTTP-200 oEmbed-verified video references re-read directly rather than recalled from memory:

- **Primary Developer Memoir:** Vadim Gerasimov's first-person account ([Gerasimov, n.d.](https://vadim.oversigma.com/Tetris.htm)) documents the June 1984 Elektronika 60 Pascal prototype, the Turbo Pascal IBM PC port (v3.12), the bottomless two-player Soviet test build, and the lack of private IP agreements inside the Soviet Academy of Sciences.
- **Technical & Frame-Data Specifications:** Hard Drop Tetris Wiki entries for the *Tetris Guideline* ([Hard Drop: Guideline, 2024](https://harddrop.com/wiki/Tetris_Guideline)), Super Rotation System ([Hard Drop: SRS, 2026](https://harddrop.com/wiki/SRS)), 7-Bag Random Generator ([Hard Drop: Random Generator, 2017](https://harddrop.com/wiki/Random_Generator)), Lock Delay ([Hard Drop: Lock Delay, 2023](https://harddrop.com/wiki/Lock_delay)), Delayed Auto Shift ([Hard Drop: DAS, n.d.](https://harddrop.com/wiki/DAS)), NES mechanics ([Hard Drop: NES Tetris, n.d.](https://harddrop.com/wiki/Tetris_(NES,_Nintendo))), and *Tetris: The Grand Master* ([Hard Drop: TGM, 2025](https://harddrop.com/wiki/Tetris_The_Grand_Master)).
- **Historical, Press & Legal Sources:** Comprehensive histories across Wikipedia's *Tetris*, *Tetris (Game Boy)*, *Tetris (NES)*, and *Tetris Holding, LLC v. Xio Interactive, Inc.* (863 F.Supp.2d 394, D.N.J. 2012) entries; University of Toronto's *Falling Blocks* exhibit ([U of T Archives, 2025](https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris)); *Time Extension* reporting on the rare "Minuet" Game Boy cart ([Time Extension, 2025](https://www.timeextension.com/news/2025/04/random-this-rare-version-of-tetris-stumped-the-tetris-companys-co-founder)); and *IGN* coverage of Michael "dogplayingtetris" Artiaga's October 2024 NES "rebirth" ([IGN, 2024](https://www.ign.com/articles/teen-becomes-first-tetris-nes-player-to-clear-level-255-and-achieve-the-mythical-rebirth)).
- **oEmbed-Verified Video Corpus:**
  - *Tetris Game Boy (1989) Gameplay - No Commentary* by Hoxi — [YouTube `3udorPe_w1M`](https://www.youtube.com/watch?v=3udorPe_w1M) (captured via Nintendo Switch Online Game Boy wrapper; used for Figure 1.2 HUD verification).
  - *How Blue Scuti Beat Tetris After 34 Years* by EricICX — [YouTube `T2-9wvKD1z4`](https://www.youtube.com/watch?v=T2-9wvKD1z4) (frame-level breakdown of rolling inputs, Level 155–157 crash triggers, and Willis "Blue Scuti" Gibson's Dec 21, 2023 run).
  - *Game Boy Color Longplay [033] Tetris-DX* by World-of-Longplays — [YouTube `DwZBJhbiz78`](https://www.youtube.com/watch?v=DwZBJhbiz78) (reference for the 1998 colorized handheld evolution adding battery saves, Ultra, and 40 Lines).

---

## 3. Macro-Structure / Edition Lineage & Mode Topology

*Tetris* has no story campaign; its macro-structure is defined by **session-frame rulesets** that evolved across three distinct eras: pure Soviet survival (1984), Nintendo's portable/esports dual-mode framing (1989), and the standardized multi-modal *Guideline* ecosystem (2001–present).

```mermaid
flowchart LR
    E60["Electronika 60 (1984): ASCII Well, 10x20, No Levels"] --> PC["IBM PC Turbo Pascal (1985): Color, Score, Timer"]
    PC --> GB["Game Boy (1989): 10x18 Well, Type-A/B, Link PvP"]
    PC --> NES["NES (1989): 10x20 Well, Lv29 Wall, CTWC Esports"]
    GB --> TGM["Arika TGM (1998): 20G, Lock Delay, Grade S9/GM"]
    GB --> N64["The New Tetris (1999): Hold, Hard Drop, Ghost"]
    TGM --> GL["Tetris Guideline (2001+): SRS, 7-Bag, Infinity"]
    N64 --> GL
    GL --> MOD["Modern Pillars: Tetris Effect (2018) & Tetris 99 (2019)"]
```

In Nintendo's 1989 Game Boy release, **two single-player loops and one wired PvP loop** crystallized casual puzzle session design ([U of T Archives, 2025](https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris); [Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game))):

1. **A-Type (Endless Marathon):** Unbounded survival focused on score escalation; every 10 lines cleared advances the level and accelerates gravity until topping out.
2. **B-Type (25-Line Challenge):** Bounded micro-session requiring exactly 25 cleared lines atop selectable garbage height (0–5) and starting level (0–9), rewarding victory with animated rocket-launch vignettes culminating in the Buran shuttle and dancing Cossacks.
3. **2-Player Game Link Mode:** First Game Boy software compatible with the Game Link Cable, pitting two players head-to-head to survive longer or clear 30 lines first while sending incomplete garbage rows on Doubles, Triples, and Tetrises ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game))).

Subsequent landmarks grafted **fixed-length time attacks** (*Tetris DX*'s 3-minute *Ultra* and *40 Lines* Sprint, 1998), **finite speed mastery** (*TGM*'s Level 000–999 Grade attack), and **battle royale elimination** (*Tetris 99*, 2019, drawing 2.8M Nintendo Switch Online players within months—*Disclosed Actual*, [Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris)).

---

## 4. Spatial Well / Board Atlas & Readability Analysis

The single most consequential spatial parameter in *Tetris* is its **aspect ratio**: **10 cells wide by 20 cells tall** (1:2 vertical rectangle) in the Elektronika 60 prototype, NES edition, and modern Guideline (which mandates at least 22 internal rows with rows 21+ hidden above the frame buffer) ([Hard Drop: Guideline, 2024](https://harddrop.com/wiki/Tetris_Guideline)). Crucially, Nintendo's **Game Boy** release trimmed the visible matrix to **10×18** to preserve legible chunky tiles on the 160×144 olive-green dot-matrix LCD ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game))). That two-row reduction subtly compresses recovery margin when garbage rises or droughts strike, turning vertical misdrops into immediate top-out threats.

- **Monospace Grid Clarity (1984):** Without bitmap graphics, Pajitnov drew each unit cell with two ASCII brackets `[]`, creating a remarkably sharp square-ish block grid bounded by `<! . . . . . . . . . . !>` dots—providing subtle vertical column alignment guides thirty years before modern faint playfield grids ([Gerasimov, n.d.](https://vadim.oversigma.com/Tetris.htm)).
- **Silhouette & Monochrome Patterning (1989):** On the four-shade Game Boy LCD, Nintendo R&D1 assigned distinct inner tile textures (hollow frames, dotted fills, solid dark centers, concentric squares) to each piece family so stacked blocks retained micro-contrast without color hue—an early, accidental triumph of grayscale readability.
- **Guideline Color Standardization (2001+):** The modern *Tetris Guideline* locks hue-to-shape identity globally (`I` Cyan, `O` Yellow, `T` Purple, `S` Green, `Z` Red, `J` Blue, `L` Orange) alongside a **Ghost Piece** shadow showing exact landing coordinates ([Hard Drop: Guideline, 2024](https://harddrop.com/wiki/Tetris_Guideline)).
- **The Critical Role of the Next Box:** Empirical 2018 research cited in Wikipedia's NES dossier tested 11 classic *Tetris* experts with the Next preview hidden: average scores collapsed from **465,371** to **6,457**, and **zero** Tetrises were recorded across all blinded games ([Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))). Peripheral look-ahead is not a luxury HUD widget; it is the cognitive scaffold supporting forward packing.

---

## 5. Piece Roster & Rotation / RNG Behavior Ledger

Pajitnov downsized his office pentomino set (12 five-square shapes) to the **7 one-sided tetrominoes** (4 squares each) because pentominoes created excessive combinatorics and visual clutter in real time ([Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris)).

| Tetromino | Guideline Color | Spawn Alignment & Pivot | Modern SRS Kick Behavior | Classic Tactical Role |
| :---: | :---: | :--- | :--- | :--- |
| **I** | Cyan | Centered horizontally (row 22 in *Worlds*); grid-intersection pivot | Unique asymmetric 5-test wall-kick table ([Hard Drop: SRS, 2026](https://harddrop.com/wiki/SRS)) | Only piece enabling 4-line *Tetris* clears; drought-critical in NES |
| **O** | Yellow | Centered horizontally; geometric center | No kick or visual displacement (offset cancels internal wobble) | Flat surface builder; safe filler during high-gravity scrambles |
| **T** | Purple | Left-middle cols, flat-side down; center-mino pivot | Symmetric 5-test table; exploits overhangs for **T-Spins** | Highest modern scoring efficiency via T-Spin Doubles/Triples |
| **J** | Blue | Left-middle cols, flat-side down; center-mino pivot | Shared 3×3 symmetric 5-test table (mirrors `L`) | Well-lip builder and vertical column equalizer |
| **L** | Orange | Left-middle cols, flat-side down; center-mino pivot | Shared 3×3 symmetric 5-test table (mirrors `J`) | Parity balancer opposite `J`; tight overhang setups |
| **S** | Green | Left-middle cols; center-mino pivot | Shared 3×3 table; 4 states enable kick finesse | Creates parity imbalances; alternating S/Z droughts kill stacks |
| **Z** | Red | Left-middle cols; center-mino pivot | Shared 3×3 table; mirrors `S` kick geometry | Same hazard profile as `S`; requires horizontal valleys |

**RNG & Rotation Divergence — Why Modern and Classic *Tetris* Feel Like Different Genres:**

- **NES / Game Boy Memoryless-Style RNG:** Nintendo's Game Boy prototype exhibited severe S/Z bias until Henk Rogers caught it via piece-counting tests in Yokohama and patched a cycling `+0/+1/+2/+3` offset fix ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game))). NES *Tetris* still permitted brutal "I-piece droughts" (13+ pieces without an `I`), making survival deeply stochastic.
- **Guideline 7-Bag ("Random Generator"):** Introduced under Blue Planet Software standardization, the 7-Bag permutes all 7 tetrominoes (`7! = 5,040` permutations) before dealing a new bag. Mathematically, this **caps maximum I-piece drought at 12 pieces** and maximum consecutive snake (`S`/`Z`) runs at **4 pieces** (occurring across bag seams with probability `1/441` at seam start, or `1/3,087` from any arbitrary piece) ([Hard Drop: Random Generator, 2017](https://harddrop.com/wiki/Random_Generator)).
- **Rotation Systems:** Game Boy used a **left-handed** Nintendo Rotation System without wall kicks; NES used a **right-handed** variant ([Hard Drop: GB Tetris, 2024](https://harddrop.com/wiki/Tetris_(Game_Boy)); [Hard Drop: NES Tetris, n.d.](https://harddrop.com/wiki/Tetris_(NES,_Nintendo))). *Tetris Worlds* (2001) standardized **SRS**, which tests **five sequential `(x, y)` offsets** per attempted rotation—letting pieces kick off walls, climb out of flat beds, or "twist" downward beneath overhangs ([Hard Drop: SRS, 2026](https://harddrop.com/wiki/SRS)).

---

## 6. Mechanical, Scoring & Input Taxonomy & Quantitative Breakdown

### 6.1 Edition-by-Edition Ruleset Comparison

| Parameter | Electronika 60 (1984) | Game Boy (1989) | NES (1989) | Arika *TGM1* (1998) | Modern Guideline (2001+) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Visible Well** | 10×20 | **10×18** | 10×20 | 10×20 | 10×20 (+hidden ≥2 rows) |
| **RNG** | Uniform-style | Offset-patched PRNG | Memoryless w/ 1-reroll | History-4 | **7-Bag** (5,040 perms) |
| **Next Queue** | 1 (toggleable `1`) | 1 (toggleable) | 1 | 1 | 3–6 (typical) |
| **Hold Piece** | No | No | No | No | **Yes** (1× per lock) |
| **Hard Drop** | Yes (`5` / Space) | No (soft only) | No (soft only) | No (sonic in *TGM2+*) | **Yes** (Up, locks) |
| **Ghost Piece** | No | No | No | Code (`TLS`) | **Mandatory** |
| **Lock Delay** | Immediate | Immediate | Immediate | **30 frames** (step reset) | **~500 ms** (move reset / Infinity) |
| **Gravity Ceiling** | Fixed/slow | Level 20 | **1G at Lv 29** (NTSC) | **20G at Lv 500** | Mode-dependent (up to 20G) |
| **Rotation** | Original (1-dir) | Nintendo (Left) | Nintendo (Right) | ARS (wall kicks) | **SRS** (5-test kicks + T-Spins) |

*(Sources: [Hard Drop: Guideline, 2024](https://harddrop.com/wiki/Tetris_Guideline); [Hard Drop: TGM, 2025](https://harddrop.com/wiki/Tetris_The_Grand_Master); [Hard Drop: Lock Delay, 2023](https://harddrop.com/wiki/Lock_delay); [Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris).)*

### 6.2 Classic Scoring Formula & Tetris Efficiency Curve

Both NES and classic BPS-lineage scoring follow a **non-linear multi-line multiplier** scaling with `(n + 1)` where `n` is the current level ([Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))):

- **Single (1 line):** `40 × (n + 1)` — `40` pts/line at Level 0 (`1,200` at Lv 29)
- **Double (2 lines):** `100 × (n + 1)` — `50` pts/line at Level 0
- **Triple (3 lines):** `300 × (n + 1)` — `100` pts/line at Level 0
- **Tetris (4 lines):** `1,200 × (n + 1)` — **`300` pts/line** at Level 0 (`36,000` at Lv 29) — **7.5× more efficient per line** than clearing singles!

Soft-dropping awards `1` point per cell continuously held (unscaled by level). In *TGM1*, scoring incorporates consecutive combos and an `×4` **Bravo** (Perfect Clear) multiplier via `Score = ((Level + Lines)/4 + Soft) × Lines × Combo × Bravo`, driving a finite **13:30:00 Grand Master** time-attack threshold at Level 999 with 126,000+ points ([Hard Drop: TGM, 2025](https://harddrop.com/wiki/Tetris_The_Grand_Master)).

```mermaid
xychart-beta
    title "NES Tetris Points per Cleared Line at Level 0 vs Level 9"
    x-axis ["Single (1L)", "Double (2L)", "Triple (3L)", "Tetris (4L)"]
    y-axis "Points per Line" 0 --> 3200
    bar [40, 50, 100, 300]
    line [400, 500, 1000, 3000]
```

*(Bar = Level 0; Line = Level 9, illustrating why risk-taking for 4-line clears dominates scoring efficiency. Source: [Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game)).)*

### 6.3 Competitive NES Frame Data: DAS, Hypertapping & Rolling

Memory analysis documented on Hard Drop reveals how **NES Delayed Auto Shift (DAS)** constrained movement ([Hard Drop: DAS, n.d.](https://harddrop.com/wiki/DAS); [Hard Drop: NES Tetris, n.d.](https://harddrop.com/wiki/Tetris_(NES,_Nintendo))): holding Left/Right shifts one column immediately, waits **16 frames** (~266 ms at 60.0988 fps), then resets the counter to `10` so subsequent auto-shifts occur every **6 frames** (~10 Hz). At Level 29 (`1G`, one row per frame), a piece hits bottom in under a third of a second—too fast for 6-frame DAS to reach walls reliably.

Players shattered this "kill screen" through two input revolutions ([Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))):
- **Hypertapping (2011–2018):** Vibrating the thumb via forearm tension >10 Hz bypasses the 16-frame charge; 15-year-old Joseph Saelee used it to hit Level 31 and win the 2018 CTWC.
- **Rolling (2020–present):** Adapted by Chris "Cheez_fish" Martinez from *Track & Field* arcade play—drumming the back of the NES pad with one hand into a stationary thumb yields **up to 30 Hz** horizontal taps with less strain. In **December 2023**, 13-year-old **Willis "Blue Scuti" Gibson** pushed rolling to **Level 157** (1,511 lines), triggering an integer-multiplication crash; in **October 2024**, 16-year-old **Michael "dogplayingtetris" Artiaga** used a crash-patched ROM to survive an 810-line Level 235 glitch and achieve the first **"Rebirth"** past Level 255 (**29,486,164 points**, 4,216 lines total) ([IGN, 2024](https://www.ign.com/articles/teen-becomes-first-tetris-nes-player-to-clear-level-255-and-achieve-the-mythical-rebirth)).

---

## 7. Walkthrough-Grounded Signature-Systems Analysis

Three signature architectural decisions explain why *Tetris* transcended 1980s computing:

1. **The "Zero-Instruction" Affordance Loop (1984 → 1989):** Watching the initial `[]` brackets fall on an Elektronika 60 terminal communicates gravity, lateral steering, and horizontal gap filling within **five seconds**—requiring only the compact Russian keybind legend shown in Figure 1.1 (`7` Left, `9` Right, `8` Rotate, `4` Soft, `5`/Space Drop). By 1989, the Game Boy stripped even text prompts during play, pairing Gunpei Yokoi's handheld ergonomics with Hirokazu Tanaka's **Korobeiniki** arrangement (a public-domain Russian folk song—zero licensing fees!) alongside Bach's *French Suite No. 3 Menuet* (Type-C) ([Wikipedia: Tetris (GB), 2026](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game)); [Time Extension, 2025](https://www.timeextension.com/news/2025/04/random-this-rare-version-of-tetris-stumped-the-tetris-companys-co-founder)).
2. **SRS + Hold + Infinity = Modern Flow Expression:** Critics initially attacked *Tetris Worlds* (2001) for **Easy Spin / Infinity**—resetting the 500 ms lock delay on every shift or rotation, enabling players to stall indefinitely even under low gravity ([Hard Drop: SRS, 2026](https://harddrop.com/wiki/SRS); [Wikipedia: Tetris, 2026](https://en.wikipedia.org/wiki/Tetris)). Yet pairing **7-Bag**, **Hold**, **Ghost**, and **SRS** transformed modern *Tetris* from pure panic survival into a deep **fighting-game-adjacent opener & T-Spin economy**, where players memorize Perfect Clear bags and send garbage spikes in *Tetris 99* and *Puyo Puyo Tetris*.
3. **Intellectual Property & the "Look-and-Feel" Moat:** *Tetris* also taught the industry how IP boundaries operate. In *Tetris Holding, LLC v. Xio Interactive, Inc.* (863 F.Supp.2d 394, D.N.J. 2012), Judge Freda Wolfson affirmed that falling-block *rules* are uncopyrightable ideas—yet **ruled for Tetris** because the iOS clone *Mino* copied the exact **10×20 dimensions, piece hues, shadow/ghost, Next box, and landing flash** ([Wikipedia: Tetris Holding v. Xio, 2026](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)). Mechanics are free; holistic visual expression is defensible.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

- **Peak Brilliance — Self-Balancing Entropy & Zero-Dead-State Progression:** Unlike fixed-level puzzles that exhaust replayability once solved, *Tetris* converts every player error (an enclosed hole) into **persistent spatial debt** that remains visible on screen, raising tension organically without arbitrary timers. The player always *feels* their own mistake caused their loss—producing extraordinary retry compulsion and giving birth to the clinically documented "Tetris Effect" visuospatial carryover.
- **Worst Friction Point — Lock-Delay / Guideline Standardization Trade-offs & Hard-Skill Hardware Walls:** On the classic side, NES *Tetris*'s **16-frame DAS** and lack of modern kicks locked out players unwilling to learn eccentric controller-drumming techniques (rolling) or endure memoryless 30-piece I-droughts. On the modern side, *Tetris Guideline*'s **Infinite Spin** and overly permissive 7-Bag + Hold combo allow high-skill players in low-gravity modes to "play forever" with trivial stalling, forcing modern competitive rulesets to add **15-action move-reset caps** and artificial garbage escalation—while rigid TTC licensing guidelines can stifle radical rotation experimentation outside special spin-offs like *Tetris Effect*'s Zone mechanic ([Wikipedia: Tetris Effect, 2026](https://en.wikipedia.org/wiki/Tetris_Effect)).

---

## 9. Visual & UI Evidence

![1984 Electronika 60 Tetris ASCII terminal capture showing green-on-black text-mode 10x20 well](../screenshots/tetris_classic_wiki_01.png)

*Figure 1.1 — Original 1984 Elektronika 60 text-mode implementation (shown in green-on-black terminal emulation). Note the exact 10-column dotted well (`<! . . . . . . . . . . !>`), Russian telemetry counters on the left (`ПОЛНЫХ СТРОК: 0` lines, `УРОВЕНЬ: 0` level, `СЧЕТ: 57` score), the `O`-tetromino next-piece preview beside the well, an `S`-tetromino descending in-play, and the complete right-hand numpad control key (`7`/`9` shift, `8` rotate, `4` soft drop, `5`/Space hard drop, `1` toggle next, `0` hide text).* Source: Wikipedia (*Tetris*).

![1989 Game Boy Tetris gameplay captured via Nintendo Switch Online emulator wrapper](../screenshots/tetris_classic_yt_3udorPe_w1M.jpg)

*Figure 1.2 — 1989 Game Boy *Tetris* captured via the **Nintendo Switch Online modern emulation wrapper** (note the black dotted bezel, top-left profile badge, bottom `ZL + ZR Suspend Menu (Press and hold to rewind)` prompt, and faint corner watermark—not native dot-matrix LCD photography). Gameplay displays `SCORE 19358`, `LEVEL 3`, `LINES 39`, a `T`-tetromino in the Next box, and an `I`-tetromino descending toward a high brick-walled stack rendered with four distinct olive-green monochrome tile patterns for shape-independent readability.* Source: Hoxi via [YouTube `3udorPe_w1M`](https://www.youtube.com/watch?v=3udorPe_w1M).

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Category | Adopt Today (Proven Retention / Craft Lever) | Retire or Modernize |
| :--- | :--- | :--- |
| **RNG & Fairness** | Use bounded **bag randomizers** (like 7-Bag) for competitive/casual PvP so droughts never feel rigged ([Hard Drop: Random Generator, 2017](https://harddrop.com/wiki/Random_Generator)). | Retire pure memoryless PRNGs in casual modes—reserve "classic harsh RNG" strictly as an opt-in retro/esports toggle. |
| **Onboarding & Look-Ahead** | Display **at least 1–3 Next pieces** and a **Ghost landing preview**; blinding look-ahead slashes player efficacy by >98% in empirical testing ([Wikipedia: Tetris (NES), 2026](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))). | Avoid unprompted single-page manuals or invisible spawn zones; communicate keybindings diegetically or via concise side-rail cues. |
| **Input & Forgiveness** | Ship **two-button bidirectional rotation**, configurable **DAS/ARR tuning**, **Lock Delay** with clear visual lock flash, and **15-move reset caps** to prevent stalling. | Retire immediate-lock zero-kick physics and rigid 16-frame DAS for default modes; never force physical "hypertapping" ergonomics on mainstream players. |
| **Session Modularity** | Pair an **unbounded marathon** (Type-A) with **bite-sized goal modes** (Type-B 25 lines, 40-Line Sprint, 3-Min Ultra) for mobile/handheld session fit. | Avoid hiding victory states behind arbitrary endless fatigue; give casual sessions crisp 2–5 minute arcs and celebratory feedback. |
| **Legal / IP Differentiation** | Protect your product's **look-and-feel trade dress** (palette, grid proportions, audio motifs) and avoid cloning *Tetris*'s 10×20 color/ghost grammar ([Wikipedia: Tetris Holding v. Xio, 2026](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)). | Never assume "mechanics aren't copyrightable" shields a reskin—differentiate grid ratios, visual grammar, and piece rules structurally. |
| **Audio Identity** | Anchor abstract puzzles with **unforgettable, rhythmically looping public-domain or bespoke earworms** plus clear tactile lock/line-clear SFX. | Avoid generic silent utility grids; audio synesthesia (*Tetris Effect*) proves presentation multiplies LTV and critical score headroom. |

---

## 11. References & Primary Sources

1. **Gerasimov, V. (n.d.).** *Original Tetris: Story and Download.* [https://vadim.oversigma.com/Tetris.htm](https://vadim.oversigma.com/Tetris.htm)
2. **Hard Drop Tetris Wiki (2024).** *Tetris Guideline.* [https://harddrop.com/wiki/Tetris_Guideline](https://harddrop.com/wiki/Tetris_Guideline)
3. **Hard Drop Tetris Wiki (2026).** *SRS (Super Rotation System).* [https://harddrop.com/wiki/SRS](https://harddrop.com/wiki/SRS)
4. **Hard Drop Tetris Wiki (2017).** *Random Generator.* [https://harddrop.com/wiki/Random_Generator](https://harddrop.com/wiki/Random_Generator)
5. **Hard Drop Tetris Wiki (2025).** *Tetris The Grand Master.* [https://harddrop.com/wiki/Tetris_The_Grand_Master](https://harddrop.com/wiki/Tetris_The_Grand_Master)
6. **Hard Drop Tetris Wiki (2023).** *Lock delay.* [https://harddrop.com/wiki/Lock_delay](https://harddrop.com/wiki/Lock_delay)
7. **Hard Drop Tetris Wiki (n.d.).** *DAS (Delayed Auto Shift).* [https://harddrop.com/wiki/DAS](https://harddrop.com/wiki/DAS)
8. **Hard Drop Tetris Wiki (n.d.).** *Tetris (NES, Nintendo).* [https://harddrop.com/wiki/Tetris_(NES,_Nintendo)](https://harddrop.com/wiki/Tetris_(NES,_Nintendo))
9. **Hard Drop Tetris Wiki (2024).** *Tetris (Game Boy).* [https://harddrop.com/wiki/Tetris_(Game_Boy)](https://harddrop.com/wiki/Tetris_(Game_Boy))
10. **IGN (2024).** Bailey, K. *Teen Becomes First Tetris NES Player to Clear Level 255 and Achieve the Mythical 'Rebirth'.* [https://www.ign.com/articles/teen-becomes-first-tetris-nes-player-to-clear-level-255-and-achieve-the-mythical-rebirth](https://www.ign.com/articles/teen-becomes-first-tetris-nes-player-to-clear-level-255-and-achieve-the-mythical-rebirth)
11. **The Strong National Museum of Play (2015).** *World Video Game Hall of Fame: Tetris.* [https://www.museumofplay.org/games/tetris/](https://www.museumofplay.org/games/tetris/)
12. **Time Extension (2025).** *Random: This Rare Version Of Tetris Stumped The Tetris Company's Co-Founder.* [https://www.timeextension.com/news/2025/04/random-this-rare-version-of-tetris-stumped-the-tetris-companys-co-founder](https://www.timeextension.com/news/2025/04/random-this-rare-version-of-tetris-stumped-the-tetris-companys-co-founder)
13. **University of Toronto Mississauga Archives (2025).** *Falling Blocks: The Legacy of Tetris.* [https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris](https://collections.utm.utoronto.ca/exhibits/falling-blocks-the-legacy-of-tetris)
14. **Wikipedia (2026).** *Tetris.* [https://en.wikipedia.org/wiki/Tetris](https://en.wikipedia.org/wiki/Tetris)
15. **Wikipedia (2026).** *Tetris (Game Boy video game).* [https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game)](https://en.wikipedia.org/wiki/Tetris_(Game_Boy_video_game))
16. **Wikipedia (2026).** *Tetris (NES video game).* [https://en.wikipedia.org/wiki/Tetris_(NES_video_game)](https://en.wikipedia.org/wiki/Tetris_(NES_video_game))
17. **Wikipedia (2026).** *Tetris Effect.* [https://en.wikipedia.org/wiki/Tetris_Effect](https://en.wikipedia.org/wiki/Tetris_Effect)
18. **Wikipedia (2026).** *Tetris Holding, LLC v. Xio Interactive, Inc.* [https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)
19. **YouTube — Hoxi (n.d.).** *Tetris Game Boy (1989) Gameplay - No Commentary.* [https://www.youtube.com/watch?v=3udorPe_w1M](https://www.youtube.com/watch?v=3udorPe_w1M)
20. **YouTube — EricICX (2024).** *How Blue Scuti Beat Tetris After 34 Years.* [https://www.youtube.com/watch?v=T2-9wvKD1z4](https://www.youtube.com/watch?v=T2-9wvKD1z4)
21. **YouTube — World-of-Longplays (2013).** *Game Boy Color Longplay [033] Tetris-DX.* [https://www.youtube.com/watch?v=DwZBJhbiz78](https://www.youtube.com/watch?v=DwZBJhbiz78)

[← Topic Index](../README.md) | [← Previous](./03_critical_game_compendium.md) | [Next →](./05_puyo_puyo_tsu.md)
