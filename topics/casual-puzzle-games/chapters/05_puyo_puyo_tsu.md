[← Topic Index](../README.md) | [← Previous](./04_tetris.md) | [Next →](./06_puzzle_bobble.md)

# Case Study 2: Puyo Puyo (1991) & Puyo Puyo Tsu (1994)

## 1. Metadata & Critical Dossier Table

| Field | Specification & Verified Context |
| :--- | :--- |
| **Title(s) Analyzed** | *Puyo Puyo* (MSX2/FDS 1991; Arcade 1992) & *Puyo Puyo Tsu* / *Puyo Puyo 2* (Arcade / Mega Drive 1994); modern esports reference *Puyo Puyo Champions* (2018/2019) |
| **Developer & Publishers** | Compile (Producer Masamitsu "Moo" Niitani; concept Kazunari Yonemitsu; Director Masanobu Tsukamoto) · Arcade/Mega Drive: Sega (1992/1994); Banpresto (SFC *Super Puyo Puyo*, 1993); Sega owns IP since 1998 ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo); [Wikipedia: Puyo Puyo (1991), 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game))) |
| **Original Release Dates** | *Puyo Puyo*: Oct 25, 1991 (MSX2/FDS JP), Oct 1992 (Arcade, System C2), Dec 18, 1992 (Mega Drive JP) · *Puyo Puyo Tsu*: **Sep 1994** (Arcade, System C2), Dec 2, 1994 (Mega Drive JP), Dec 8, 1995 (SFC JP) ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu)) |
| **Western Reskins** | *Dr. Robotnik's Mean Bean Machine* (Genesis/GG/SMS, 1993) & *Kirby's Avalanche* / *Ghost Trap* (SNES, 1995) — reskinned *Puyo Puyo 1* rules; *Puyo Pop* (NGPC, 1999) was first official Western *Tsu* release ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)) |
| **Playfield & Core Loop** | 6 columns × 12 visible rows (+hidden 13th/14th rows); top-out on **column 3, row 12** ("X" death tile); falling 2-puyo *tsumo* pairs; **4-connected orthogonal clear** triggers gravity cascades |
| **Control & Camera Model** | Fixed 2D split-screen vs. playfields; 4-way/2-way joystick + CW/CCW rotate buttons (fast soft drop, no hard drop in classic *Tsu*) |
| **Critical Benchmarks** | *Puyo Puyo 1* Mega Drive: *Mean Machines Sega* **90%**, *Famitsu* **24/40** (CD-ROM²) · *Puyo Puyo Tsu* hailed as definitive arcade ruleset; *Puyo Puyo Champions* (Switch/PS4): *Metacritic* **74/100** (*Nintendo Life* 80) ([Wikipedia: Puyo Puyo (1991), 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game)); [Wikipedia: Puyo Puyo Champions, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Champions)) |
| **Commercial Performance** | **Disclosed Actual / Charts:** *Puyo Puyo 1* was #5 table arcade unit (Dec 1992) and a 4-month Mega Drive bestseller; *Puyo Puyo Tsu* was **#4 highest-grossing arcade PCB in Japan in 1995**; Sega Sammy (2022) reported **37.7M** cumulative franchise units/F2P downloads/IDs ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu); [Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)) |
| **Esports Status** | Approved as an official **Japan Esports Union (JeSU)** competitive title in March 2018; *Puyo Puyo Tsu* rules remain tournament standard ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)) |

---

## 2. Walkthrough Video & Re-Read Primary Source Corpus

- **Primary Technical Wikis:** Puyo Nexus documentation for *Puyo Puyo Tsu* ([Puyo Nexus: Tsu, n.d.](https://puyonexus.com/wiki/Puyo_Puyo_Tsu)), exact Classic vs. Fever Scoring & Nuisance equations ([Puyo Nexus: Scoring, n.d.](https://puyonexus.com/wiki/Scoring)), Chain Power Tables 1–24+ ([Puyo Nexus: Chain Power Table, n.d.](https://puyonexus.com/wiki/Chain_Power_Table)), Margin Time pseudocode ([Puyo Nexus: Margin Time, n.d.](https://puyonexus.com/wiki/Margin_time)), and All Clear / *Zenkeshi* rules ([Puyo Nexus: All Clear, n.d.](https://puyonexus.com/wiki/All_Clear)).
- **Historical & Mechanical Guides:** SEGAbits *User's Guide to Puyo Puyo Tsu* covering the battle tower, Hidden Boss *Masked Satan*, and Offset tactics ([SEGAbits, 2016](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)); Steam storefront data for *Puyo Puyo Champions* ([Steam: Champions, 2019](https://store.steampowered.com/app/971620/Puyo_Puyo_Champions/)); and Wikipedia's *Puyo Puyo*, *Puyo Puyo (1991)*, *Puyo Puyo 2 (Tsu)*, and *Puyo Puyo Champions* dossiers.
- **oEmbed-Verified Video Corpus:**
  - *Puyo Puyo 2 Story Mode 19 chain (MAME)* by chainRabbit — [YouTube `qglEpGTrTFE`](https://www.youtube.com/watch?v=qglEpGTrTFE) (arcade capture of Stage 1 vs. Skeleton-T packed with a full-board 19-chain showcase; Figure 2.1).
  - *Puyo Puyo 2/Tsu (1994, Mega Drive) - Full Longplay (Take 2: Hardest) [720p50]* by Rubycored — [YouTube `uiLlatuDhRo`](https://www.youtube.com/watch?v=uiLlatuDhRo) (full Mega Drive tower run through Rulue; Figure 2.2).
  - *Puyo Puyo 2 Arcade Longplay* by Damian el gamer — [YouTube `LBSXWy2kw9E`](https://www.youtube.com/watch?v=LBSXWy2kw9E) (arcade pacing and opponent variety reference).
  - Official SEGA & community chaining tutorials: *Beginner Tutorial: Stair Chains* ([YouTube `PMinvx7QHOo`](https://www.youtube.com/watch?v=PMinvx7QHOo)), *Intermediate Tutorial: GTR Techniques* ([YouTube `tDt1w-qK1KQ`](https://www.youtube.com/watch?v=tDt1w-qK1KQ)), *A Beginners Guide to Puyo Puyo Part 3: Sandwiches* by flashman92 ([YouTube `UuHRXG2GSQs`](https://www.youtube.com/watch?v=UuHRXG2GSQs)), and *Puyo Puyo Champions - 19 Chain!!!* by Inhalez! ([YouTube `ebKzjvtjsns`](https://www.youtube.com/watch?v=ebKzjvtjsns)).

---

## 3. Macro-Structure / Battle Tower & Competitive Match Topology

Where *Tetris* began as solitary Zen packing, *Puyo Puyo*'s creator **Kazunari Yonemitsu** intentionally designed the 1992 arcade expansion around **Street Fighter II's competitive duel psychology**, replacing abstract silence with expressive characters drawn from Compile's 1990 dungeon-crawler RPG *Madō Monogatari* ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)).

In *Puyo Puyo Tsu* (a pun on Japanese *tsū*, meaning "expert," sounding like English "two"), Compile replaced the first game's strictly linear 13-stage gauntlet with a **roulette-based Battle Tower** governed by an experience-point gate per floor ([Puyo Nexus: Tsu, n.d.](https://puyonexus.com/wiki/Puyo_Puyo_Tsu); [SEGAbits, 2016](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)):

```mermaid
flowchart TD
    S["Start: Single Puyo Puyo (Battle Tower)"] --> F1["Lower Floors: Roulette Opponent Selection"]
    F1 --> EXP{"Floor EXP Goal Met?"}
    EXP -- "No, opponents left" --> F1
    EXP -- "No, all cleared" --> EX["Hidden Extra Opponent"]
    EX -- "Still short" --> OUT["Booted from Tower (Game Over)"]
    EXP -- "Yes" --> UP["Ascend Floor: Faster Gravity + Smarter AI"]
    UP --> TOP{"Top Floor Reached (Schezo / Rulue / Satan)"}
    TOP -- "Score >= 180,000 & 0 Continues" --> MS["Secret Boss: Masked Satan (Best Ending)"]
    TOP -- "Standard Conditions" --> DS["Final Boss: Dark Prince (Satan)"]
```

In *Tsu*'s **Double Puyo Puyo** competitive loop, the macro-structure operates as a **turn-synchronized tension exchange**: players alternate building buffered chains ("triggers") and launching medium harassment chains ("Harass" / 2–3 chains) to provoke premature pops before executing an overwhelming counter-chain via *Sousai* offsetting. Every match automatically accelerates toward closure via **Margin Time**, ensuring zero indefinite stalemates even between elite pros.

---

## 4. Spatial Well / Board Atlas & Readability Analysis

Every competitive *Puyo Puyo* board consists of a **6-column × 12-visible-row matrix** (72 visible cells), topped by a **hidden 13th row** (where puyos can rest briefly and still connect orthogonally in later chain checks/placements) and a **14th overflow row**—with the single **death cell located strictly at column 3, row 12** (marked by a red "X" in modern titles like *Puyo Puyo Champions*) ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu)).

- **The 6×12 Spatial Economics:** Narrower than *Tetris*'s 10×20 well, six columns create radical vertical compression. Only **three columns** can comfortably host a two-layer transition without risking column 3 obstruction. Crucially, the single death-cell rule creates brilliant risk/reward geometry: players routinely build **towers 11–12 rows tall in columns 1–2 and 4–6** while keeping column 3 hollow as an emergency trigger chute—visible directly in Figure 2.3 (*Puyo Puyo Champions*, where P1 stacks vertically up column 6!).
- **Dual-Next Queue Upgrade (1994):** *Puyo Puyo Tsu* doubled the center queue window from **one** upcoming pair to **two** (`NEXT` and `NEXT-NEXT`—plus modern previews showing both pairs cleanly), dramatically improving multi-step color planning ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)).
- **Blob Morphology & Connection Signifiers:** Puyos visually **stretch and fuse** along orthogonal edges whenever adjacent tiles share a color (clearly visible across both the 1994 arcade MAME capture in Figure 2.1 and modern *Champions* in Figure 2.3), giving instant pre-attentive grouping feedback—players count "two connected red" vs. "three connected red (one away from popping!)" without scanning cell boundaries. Distinct eye shapes and subtle color-blind silhouette variations evolved across sequels, though classic 1994 *Tsu* relies heavily on hue contrast.
- **Nuisance Tray Telegraphing:** Above each board sits an **attack warning tray** symbolizing incoming *Ojama* (Nuisance) Puyos via standardized icons (1 = small clear orb, 6 = large white orb / 1 full row, 30 = Rock Puyo, plus Star/Moon/Crown icons in cumulative stage displays as seen in Figure 2.2), converting raw math into instant peripheral danger intuition.

---

## 5. Piece / Entity / Mode / Character Roster & AI/Rule Behavior Ledger

*Puyo Puyo Tsu* pairs minimal piece variety (4 or 5 active colors per mode, delivered in 2-puyo vertical *tsumo* pairs) with **character-specific AI heuristics** and **specialized Nuisance entities** introduced in 1994 ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu); [SEGAbits, 2016](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)).

| Entity / Rule / Archetype | Introduced | Mechanical Behavior & Tactical Significance |
| :--- | :---: | :--- |
| **Colored Puyo (4–5 active)** | 1991 | 4+ orthogonally connected same-color Puyos pop simultaneously; 4 colors standard in vs. *Tsu* (3 in early tutorials; 5 in hardest modes/endless) |
| **Standard Nuisance (*Ojama*)** | 1991 | Translucent colorless blocker; cannot match itself; erased only when orthogonally adjacent to a colored pop (can absorb adjacent clears once) |
| **Hard Puyo ("Steely")** | 1994 (*Tsu*) | Opaque metallic/grey blocker via *Rule Henka*; takes **two** adjacent pops (first degrades to standard Nuisance, second clears) |
| **Point Puyo** | 1994 (*Tsu*) | Bonus tile adding `PB` directly to `(10 × PC + PB)` chain score when popped adjacently, spiking short-term counter damage ([Puyo Nexus: Scoring, n.d.](https://puyonexus.com/wiki/Scoring)) |
| **Double Rotation** | 1994 (*Tsu*) | Pressing rotate twice while a pair is trapped between two filled columns **flips it 180°** vertically—preventing lockups present in 1991/1992 |
| **Skeleton-T / Early Floor AI** | 1994 (*Tsu*) | Low-speed tutorialized AI (Stage 1, Figure 2.1); erratic stacking with minimal multi-chains |
| **Gimmick AIs (Harpy, Nohoho)** | 1992/1994 | **Harpy** mechanically stacks columns 1 and 6; **Nohoho** piles the right three columns chasing chaotic cascades ([SEGAbits, 2016](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)) |
| **Top Floor & Secret Boss** | 1994 (*Tsu*) | **Schezo**, **Rulue** (Stage 9, Figure 2.2), and **Satan (Dark Prince)**; **Masked Satan** triggers at **≥180,000 pts with 0 continues** |

Notice how *Tsu* also ships **five predefined versus rulesets** plus custom toggles including **`Rensa Shibari`** (Minimum Chain Restriction—chains shorter than *N* links deal zero damage and zero score, rewarding deliberate long-chain training) and **`Rule Henka`** ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu); [Puyo Nexus: Tsu, n.d.](https://puyonexus.com/wiki/Puyo_Puyo_Tsu)).

---

## 6. Mechanical, Scoring & Cascade Taxonomy & Quantitative Breakdown

### 6.1 The Exact *Puyo Puyo Tsu* Scoring & Nuisance Formula

Per Puyo Nexus's reverse-engineered specification ([Puyo Nexus: Scoring, n.d.](https://puyonexus.com/wiki/Scoring)), every chain link generates points according to:

```text
Score = (10 × PC + PB) × clamp(CP + CB + GB, 1, 999)
```

Where `PC` = Puyos cleared in that step, `PB` = Point Puyo bonus (if any), `CP` = Chain Power, `CB` = Color Bonus, and `GB` = Group Bonus. Nuisance Puyos sent (`NC`) derive from **Target Points (`TP`, default `70`)** plus carried fractional leftover nuisance (`NL`):

```text
NP = (Total Chain Score + Drop Bonus) / TP + NL
NC = floor(NP)      ;      NL_next = NP - NC
```

**Color Bonus (`CB`, Classic / *Tsu*):** 1 color = `0`, 2 colors = `3`, 3 colors = `6`, 4 colors = `12`, 5 colors = `24`, 6 colors = `48`.
**Group Bonus (`GB`, Classic / *Tsu*):** 4 = `0`, 5 = `2`, 6 = `3`, 7 = `4`, 8 = `5`, 9 = `6`, 10 = `7`, 11+ = `10` (summed across simultaneous groups).

### 6.2 Why *Tsu*'s Linear Chain Power Fixed *Puyo Puyo 1*

Compare *Puyo Puyo* (1992) against *Puyo Puyo Tsu* (1994) multiplayer **Chain Power (`CP`)** tables ([Puyo Nexus: Chain Power Table, n.d.](https://puyonexus.com/wiki/Chain_Power_Table)):

| Chain Step (`n`) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 | 19 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ***Puyo Puyo* (1992) CP** | 0* | 8 | 16 | 32 | 64 | **128** | **256** | **512** | **999** | 999 | 999 | 999 | 999 |
| ***Tsu* (1994) MP CP** | 0* | 8 | 16 | 32 | 64 | **96** | **128** | **160** | **192** | **224** | **288** | **384** | **512** |
| ***Tsu* (1994) 1P CP** | 4 | 20 | 24 | 32 | 48 | 96 | 160 | 240 | 320 | 480 | 700 | 999 | 999 |

*(\*Note: When `CP + CB + GB = 0`, the multiplier clamps up to `1`, so a bare 4-puyo 1-chain scores `40 × 1 = 40` pts, yielding `0.57` nuisance sent—0 dropped, `0.57` carried!)*

In 1992, exponential doubling meant an 8-chain (`CP = 512`) was so lethal—and **impossible to counter**—that the first player to fire a 4- or 5-chain usually ended the round instantly. *Tsu* capped the slope at **`+32` per chain from Chain 5 onward**, pairing softer damage scaling with **`Sousai` (Offsetting)**: while enemy garbage hovers in the warning tray above your well, any chain you pop **subtracts directly from the pending count** and returns any surplus ("Garbage Overflow") back at the opponent ([Wikipedia: Puyo Puyo Tsu, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu); [SEGAbits, 2016](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)).

```mermaid
xychart-beta
    title "Chain Power Multiplier Scaling: Puyo Puyo (1992) vs Tsu Multiplayer (1994)"
    x-axis ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12"]
    y-axis "Chain Power (CP)" 0 --> 1050
    line [0, 8, 16, 32, 64, 128, 256, 512, 999, 999, 999]
    line [0, 8, 16, 32, 64, 96, 128, 160, 192, 224, 288]
```

*(Upper curve = 1992 exponential runaway; lower curve = 1994 Tsu linear +32 step enabling Sousai comeback duels. Source: [Puyo Nexus: Chain Power Table, n.d.](https://puyonexus.com/wiki/Chain_Power_Table).)*

### 6.3 *Zenkeshi* (All Clear) & Margin Time Escalation

- **All Clear (*Zenkeshi*, `全消し`):** Introduced in *Tsu*, emptying the entire grid—including all nuisance—banks a **30-Nuisance bonus (one full Rock Puyo / 5 full rows)** appended to the player's very next chain, turning bare 1-chain clears into devastating tempo punishers ([Puyo Nexus: All Clear, n.d.](https://puyonexus.com/wiki/All_Clear)).
- **Margin Time:** To stop skilled defenders from stalling indefinitely through *Sousai*, *Tsu* activates **Margin Time** (typically 96 seconds in *Tsu* competitive rules—or 120s in Fever variants): once elapsed, Target Points (`TP`) multiplies by `0.75` (`4/3` multiplier) and **halves every 16 seconds** thereafter (up to 14 iterations or `TP = 1`), eventually turning a trivial 1-chain into a 40+ garbage finisher ([Puyo Nexus: Margin Time, n.d.](https://puyonexus.com/wiki/Margin_time)).

---

## 7. Walkthrough-Grounded Chaining Topology Analysis

Because a 6×12 matrix holds 72 visible cells and each chain step consumes at least 4 Puyos (`72 / 4 = 18`, plus overhanging 13th-row links enabling a **maximum 19-chain**—featured directly in chainRabbit's MAME showcase `qglEpGTrTFE` and Inhalez!'s *Champions* clip `ebKzjvtjsns`), competitive mastery rests on three canonical stacking grammars taught across SEGA's official tutorials ([SEGA: Stairs, 2019](https://www.youtube.com/watch?v=PMinvx7QHOo); [SEGA: GTR, 2019](https://www.youtube.com/watch?v=tDt1w-qK1KQ); [flashman92: Sandwiches, 2018](https://www.youtube.com/watch?v=UuHRXG2GSQs)):

1. **Stairs (*Kaidan*):** Vertical columns of three same-color Puyos capped by the *next* link's single trigger Puyo, stepping diagonally upward. Fast to teach and readable, but brittle under early harassment because columns are tall and exposed.
2. **Sandwich (*Hasami*):** Splits a 4-group into `2-below / 1-spacer / 1-above` (or `3-below / 1-above`) vertically, compressing chains horizontally across more compact rows so players can keep boards low while threatening 2–3 chain counters.
3. **GTR (*Great Tanaka Rensa*):** The modern pro meta transition hugging columns 1–3 at the floor—an L-shaped horizontal cushion lets vertical towers fold cleanly onto a **second floor** ("tailing" / *U-turn* transitions), unlocking 12–15+ chains without wasting corner cells! Figure 2.1 illustrates classic full-board vertical chain construction in Stage 1 of *Puyo Puyo 2* (Arcade/MAME), showing how stacked 3-puyo vertical stems link into a cascading 19-step avalanche.

---

## 8. Design Post-Mortem — Peak Brilliance vs. Worst Friction Point

- **Peak Brilliance — *Sousai* Offsetting Turned a Solitaire Race into Fighting-Game Neutral:** Adding **one single state-buffer rule** (pending garbage pauses until a piece locks without clearing, allowing counter-chains to cancel incoming damage) converted *Puyo Puyo* from a non-interactive coin-flip into a thrilling mind-game of reads, baits, *Zenkeshi* bluffing, and dramatic comebacks—earning it JeSU esports certification 24 years after launch ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)).
- **Worst Friction Point — Vertical Mastery Cliff & Western Brand Fragmentation:** *Puyo Puyo Tsu* is notoriously hostile to casual Western newcomers: the cognitive gap between seeing a 2-chain and visualizing a GTR second-floor transition across delayed gravity cascades is steeper than *Tetris*'s horizontal line-filling. Worse, Sega and Nintendo's 1990s reskins (*Dr. Robotnik's Mean Bean Machine*, *Kirby's Avalanche*) stripped out *Tsu*'s *Sousai* improvements (because both reskinned *Puyo 1*!) and fractured brand recognition in North America and Europe for nearly 25 years until *Puyo Puyo Tetris* (2017) ([Wikipedia: Puyo Puyo, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo)). Even modern *Puyo Puyo Champions* (*Metacritic* 74) drew criticism from *Pocket Gamer* and *Nintendo Life* for offering lean single-player onboarding to newcomers ([Wikipedia: Puyo Puyo Champions, 2026](https://en.wikipedia.org/wiki/Puyo_Puyo_Champions)).

---

## 9. Visual & UI Evidence

![Puyo Puyo 2 Tsu Arcade MAME window capture Stage 1 vs Skeleton-T](../screenshots/puyo_puyo_tsu_yt_qglEpGTrTFE.jpg)

*Figure 2.1 — 1994 arcade *Puyo Puyo 2 / Tsu* captured via a **Windows MAME emulation window** (`MAME: Puyo Puyo 2 (Japan) [puyopuy2]`). Stage 1 pits `ARLE` (left) against Skeleton-T (`SKEL`, right) under the top `乱入可能` (versus join-in enabled) banner and `CREDITS 12` indicator. Arle's 6×12 board is engineered edge-to-edge for a **full-board 19-chain showcase** (vertical 3-high stems of green, blue, purple, and red linked across upper bridges), while Skeleton-T's board holds 3 translucent nuisance (*Ojama*) Puyos bottom-right. Center score tray reads `406` / `16` beside Carbuncle.* Source: chainRabbit via [YouTube `qglEpGTrTFE`](https://www.youtube.com/watch?v=qglEpGTrTFE).

![Mega Drive Puyo Puyo Tsu win screen Stage 9 Arle vs Rulu](../screenshots/puyo_puyo_tsu_yt_uiLlatuDhRo.jpg)

*Figure 2.2 — 1994 Mega Drive / Genesis *Puyo Puyo II / Tsu* (`©COMPILE 1994`) post-match **YOU WIN** screen (Stage 9: `ARLE` vs. `RULU`, captured with bottom-left `25 June 2013 By Rubycored` watermark). Left panel reports `PLAY TIME 49 SEC` and `BONUS 6800 PTS` above Arle's sprite; center tower frame displays cumulative garbage indicators (moon, star, crown/sun icons) under `NEXT`, Rulue's fan portrait, cumulative score `145946`, and counter `3143` beside Carbuncle; right panel displays `STAGE POINT 8363 PTS` above Rulue's defeat sprite.* Source: Rubycored via [YouTube `uiLlatuDhRo`](https://www.youtube.com/watch?v=uiLlatuDhRo).

![Modern Puyo Puyo Champions competitive split-screen Steam release](../screenshots/puyo_puyo_champions_02.jpg)

*Figure 2.3 — **Modern competitive release** (*Puyo Puyo Champions*, 2018 console / 2019 Steam PC; **not** 1994 original hardware) running classic split-screen *Tsu* aesthetics. Notice modern clarity upgrades: **double-pair NEXT queues** flanking both wells, a crisp death marker behind column 3, bold digital scores (`00006740` left vs. `00000610` right), bottom `WIN` star counter, and **dramatic nuisance telegraphing**—the right-side `CPU1` board is crushed under white translucent *Ojama* Puyos with queued large and small garbage icons stacked along the top rim (4 large orbs + 2 small orbs). Left player displays Schezo's portrait labeled `Dr. Robotnik` in the Steam store capture.* Source: Steam (*Puyo Puyo Champions*).

---

## 10. Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)

| Category | Adopt Today (Proven Competitive / Craft Lever) | Retire or Modernize |
| :--- | :--- | :--- |
| **PvP Counter-Play** | Always build **pending-damage offsetting (*Sousai*)** into versus puzzle games—let defenders neutralize incoming garbage before it lands, eliminating "first-hit wins." | Retire non-interactive garbage dumping (as in *Puyo 1* / *Dr. Robotnik's Mean Bean Machine*). |
| **Match Pacing** | Include a transparent **escalation timer (Margin Time)** that progressively boosts damage multipliers so evenly matched players always resolve matches briskly. | Never leave competitive escalation hidden; surface the multiplier visibly on HUD (as in *20th Anniversary*'s `x1.33 / x2.00` badge, [Puyo Nexus: Margin Time, n.d.](https://puyonexus.com/wiki/Margin_time)). |
| **Comeback Mechanics** | Reward **board resets (*Zenkeshi*)** with banked bonus power carried to the next attack—encouraging bold spatial risk-taking. | Avoid snowball-only economies where trailing players have zero tactical spike opportunities. |
| **Onboarding Curve** | Ship interactive **chain-pattern drills** (Stairs, Sandwich, Transitions) and visual color-blind shape presets inside day-one *Lessons* mode. | Retire arcade-style "throw rookies at gimmick AI" onboarding; western audiences churn sharply without structured chain scaffolding. |
| **Regional IP Strategy** | Ship **consistent global branding and latest balanced rulesets** simultaneously (post-2017 *Puyo Puyo Tetris* model). | Retire fragmenting franchises behind unrelated cartoon reskins that ship outdated mechanics to Western territories. |
| **HUD Readability** | Show **connected blob morphology** (stretching/merging sprites) and **double-next queues** to lower working-memory load during fast cascades. | Don't rely on hue alone—pair distinct facial expressions, icons, or silhouettes per color to serve deuteranopic/protanopic players. |

---

## 11. References & Primary Sources

1. **Puyo Nexus Wiki (n.d.).** *Puyo Puyo Tsu.* [https://puyonexus.com/wiki/Puyo_Puyo_Tsu](https://puyonexus.com/wiki/Puyo_Puyo_Tsu)
2. **Puyo Nexus Wiki (n.d.).** *Scoring.* [https://puyonexus.com/wiki/Scoring](https://puyonexus.com/wiki/Scoring)
3. **Puyo Nexus Wiki (n.d.).** *List of attack powers (Chain Power Table).* [https://puyonexus.com/wiki/Chain_Power_Table](https://puyonexus.com/wiki/Chain_Power_Table)
4. **Puyo Nexus Wiki (n.d.).** *Margin time.* [https://puyonexus.com/wiki/Margin_time](https://puyonexus.com/wiki/Margin_time)
5. **Puyo Nexus Wiki (n.d.).** *All clear.* [https://puyonexus.com/wiki/All_Clear](https://puyonexus.com/wiki/All_Clear)
6. **SEGAbits (2016).** *A User's Guide to Puyo Puyo Tsu (Puyo Puyo 2).* [https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/](https://segabits.com/blog/2016/04/12/users-guide-puyo-puyo-tsu-puyo-puyo-2/)
7. **Steam (2019).** *Puyo Puyo Champions Store Page.* [https://store.steampowered.com/app/971620/Puyo_Puyo_Champions/](https://store.steampowered.com/app/971620/Puyo_Puyo_Champions/)
8. **Wikipedia (2026).** *Puyo Puyo (series).* [https://en.wikipedia.org/wiki/Puyo_Puyo](https://en.wikipedia.org/wiki/Puyo_Puyo)
9. **Wikipedia (2026).** *Puyo Puyo (video game).* [https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game)](https://en.wikipedia.org/wiki/Puyo_Puyo_(1991_video_game))
10. **Wikipedia (2026).** *Puyo Puyo 2 (Puyo Puyo Tsu).* [https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu](https://en.wikipedia.org/wiki/Puyo_Puyo_Tsu)
11. **Wikipedia (2026).** *Puyo Puyo Champions.* [https://en.wikipedia.org/wiki/Puyo_Puyo_Champions](https://en.wikipedia.org/wiki/Puyo_Puyo_Champions)
12. **YouTube — chainRabbit (n.d.).** *Puyo Puyo 2 Story Mode 19 chain (MAME).* [https://www.youtube.com/watch?v=qglEpGTrTFE](https://www.youtube.com/watch?v=qglEpGTrTFE)
13. **YouTube — Rubycored (2013).** *Puyo Puyo 2/Tsu (1994, Mega Drive) - Full Longplay (Take 2: Hardest)[720p50].* [https://www.youtube.com/watch?v=uiLlatuDhRo](https://www.youtube.com/watch?v=uiLlatuDhRo)
14. **YouTube — Damian el gamer (n.d.).** *Puyo Puyo 2 Arcade Longplay.* [https://www.youtube.com/watch?v=LBSXWy2kw9E](https://www.youtube.com/watch?v=LBSXWy2kw9E)
15. **YouTube — SEGA (2019).** *Puyo Puyo Champions | Beginner Tutorial: Stair Chains.* [https://www.youtube.com/watch?v=PMinvx7QHOo](https://www.youtube.com/watch?v=PMinvx7QHOo)
16. **YouTube — SEGA (2019).** *Puyo Puyo Champions | Intermediate Tutorial: GTR Techniques.* [https://www.youtube.com/watch?v=tDt1w-qK1KQ](https://www.youtube.com/watch?v=tDt1w-qK1KQ)
17. **YouTube — flashman92 (2018).** *A Beginners Guide to Puyo Puyo Part 3: Sandwiches.* [https://www.youtube.com/watch?v=UuHRXG2GSQs](https://www.youtube.com/watch?v=UuHRXG2GSQs)
18. **YouTube — Inhalez! (2019).** *Puyo Puyo Champions - 19 Chain!!!* [https://www.youtube.com/watch?v=ebKzjvtjsns](https://www.youtube.com/watch?v=ebKzjvtjsns)

[← Topic Index](../README.md) | [← Previous](./04_tetris.md) | [Next →](./06_puzzle_bobble.md)
