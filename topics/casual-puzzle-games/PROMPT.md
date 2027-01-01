# Monograph Prompt Archive — Casual & Arcade Action-Puzzle Games (1984–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2026-12-30). Section 2 records the four clarifying interview decisions, Section 3 documents the initial 32-chapter monograph specification, and Section 4 records the 2027-01-01 expansion to 38 chapters.

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters or interactive companions.

## 1. Original Verbatim Prompt

```text
You are a senior product manager at a game design company. You are going to build a casual puzzle game (e.g peggle, Bejeweled, candy crush, tetris), but need to compile a very detailed (almost PhD thesis level) explaining: 
The history of this genre. The different types of mechanics, what worked well, what didn't. 
A overview of the games with critics pros and cons. What new mechanism they had. 
Then for the top games, a very detailed look at the features of the game. Use walk through videos to compile as much information. 
(I expect each game to be roughly 5 pages of concise research)
Then I need a overview of things like, art styles, platform etc. For each category (and you can define more) talk about what worked, what didn't, again with detailed summaries, screenshots, etc. The "Cross-Cutting Thematic Analysis & Senior PM Commercial Strategy" section is especially useful.


All in all I think this task will take a few sub agents, watching YouTube, doing deep research. The result should be one long compiled document. Use the same format / output as the existing game analysis documentation.
I would like references cited, and ideally you re-read reference material than doing it from memory

And you can ask me questions before you get started
```

## 2. Clarifying Interview Decisions (2026-12-30)

1. **Subgenre Boundaries & Exclusions (6 Evolutionary Lineages, 48 Surveyed Titles):**
   - **Included:**
     1. *Falling-Block, Well-Packing & Synesthetic Cascades* (*Tetris*, *Columns*, *Dr. Mario*, *Puyo Puyo / Puyo Puyo Tsu*, *Super Puzzle Fighter II Turbo*, *Lumines*, *Meteos*, *Tetris Effect: Connected*)
     2. *Tile-Swapping, Match-3 & Tactical/RPG Grid Hybrids* (*SameGame*, *Shariki*, *Panel de Pon / Tetris Attack*, *Bejeweled* series, *Chuzzle*, *Puzzle Quest*, *10000000 / You Must Build a Boat*, *Grindstone*)
     3. *Trajectory Aiming, Marble-Poppers & Physics-Pachinko "Juice"* (*Puzzle Bobble / Bust-a-Move*, *Snood*, *Magical Drop III*, *Zuma*, *Luxor*, *Peggle*, *Peglin*, *Ballionaire*)
     4. *Number-Sliding, Combinatorial Synthesis & Physics-Merge* (*Drop7*, *Triple Town*, *Puzzle & Dragons*, *Threes!*, *2048*, *Merge Dragons!*, *Merge Mansion*, *Suika Game*)
     5. *F2P Saga-Map, Tap-Blast & Mobile Live-Ops Puzzles* (*Diamond Dash*, *Candy Crush Saga*, *Two Dots*, *Gardenscapes*, *Toon Blast*, *Homescapes*, *Royal Match*, *Block Blast!*)
     6. *Cozy Tactile Placement, Minimalist Flow & Hybrid Board Puzzles* (*Hexic HD*, *Picross DS / Picross S*, *Flow Free*, *Mini Metro*, *Islanders*, *Dorfromantik*, *A Little to the Left*, *Drop Duchy*)
   - **Excluded / Cross-Linked:** Hardcore Sokoban, rule-mutation, and Zachtronics engineering puzzles (*Baba Is You*, *Stephen's Sausage Roll*, *Opus Magnum*), 3D first-person spatial puzzles (*Portal*, *The Witness*, *Talos Principle*), and narrative deduction / point-and-click adventures (cross-linked to [Detective, Deduction & "Metroidbrainias"](../deduction-and-metroidbrainias/README.md) and [Point-and-Click Adventure Games](../point-and-click/README.md)).
2. **Dual-Ecosystem Commercial Equal Weight:**
   - Part IV gives **equal greenlight and analytical weight** to both:
     - **Premium PC / Console / Handheld / Mobile Indie (\$3–\$20 & Subscription Buyouts):** Steam, Steam Deck, Switch/Switch 2, premium/try-before-you-buy mobile, Apple Arcade, and Netflix Games.
     - **Mobile Free-to-Play (F2P) & Hybrid-Casual Live-Ops:** IAP pinch-point level funnels (`+5 Moves`, boosters, lives, win-streak shields), Battle Passes, post-ATT/SKAN UA (`CPI`, `D1/D7/D30/D90/D365` retention, `ROAS` payback windows), ad mediation vs. zero-forced-ad IAP (*Royal Match*), and soft-launch kill-gates.
3. **Portfolio Contrast (5 Product Profiles Across 3 Budget Tiers):**
   - Open portfolio contrast spanning **Micro (1–3 devs, \$50K–\$150K)**, **Lean Indie (3–8 devs, \$200K–\$750K)**, and **AA / Live-Ops (\$1.5M–\$5.0M)** across Physics/Pachinko "Juice" Arcade-Roguelite, Tactical/RPG Match-Grid Hybrid, Falling-Block/Merge Score-Chaser, Cozy Tile-Placement Relaxer, and Mobile Blast/Saga Live-Ops Benchmark.
4. **Scale & Per-Case-Study Depth:**
   - **32-chapter monograph** (`topics/casual-puzzle-games/`): **48 surveyed games**, **16 walkthrough-grounded case studies (~2,600–3,200 words / ~5–6 concise pages each)** across 4 eras, **12 Part IV cross-cutting craft, engineering, monetization, profile, playbook, GTM, and scorecard chapters**, and **Part V Executive Synthesis, 25-Point PM Greenlight Rubric & Master Consolidated Bibliography**, compiled into bound Typst PDF + EPUB 3.3 editions and the GitHub Pages static site.

## 3. Finalized Monograph Specification

- **Category & Slug:** `"category": "genre"` · `topics/casual-puzzle-games/`
- **Compiled Output Stem:** `casual_puzzle_games_thesis` (PDF & EPUB 3.3 + HTML Pages)
- **Coverage Window:** `1984–2026`
- **Total Chapters:** **32 chapters across 5 parts**
  - **Part I (Ch. 1–2):** 42-year historical evolution (`01_history_of_genre.md`) & combinatorial/physics mechanical taxonomy (`02_mechanics_taxonomy.md`).
  - **Part II (Ch. 3):** Critical compendium of **48 landmark games** across 6 evolutionary branches (`03_critical_game_compendium.md`).
  - **Part III (Eras 1–4, 16 Case Studies, 11-Section Anatomy):**
    - *Era 1 (1984–2001):* *Tetris*, *Puyo Puyo / Puyo Puyo Tsu*, *Puzzle Bobble / Bust-a-Move*, *Bejeweled* (to *Bejeweled 3*)
    - *Era 2 (2003–2008):* *Zuma* (& *Zuma's Revenge!*), *Lumines: Puzzle Fusion*, *Peggle* (& *Peggle Nights*), *Puzzle Quest: Challenge of the Warlords*
    - *Era 3 (2012–2019):* *Candy Crush Saga*, *Threes!* & *2048*, *Tetris Effect: Connected*, *Grindstone*
    - *Era 4 (2021–2026):* *Royal Match*, *Dorfromantik*, *Suika Game*, *Peglin*
  - **Part IV (Ch. 4–15, 12 Chapters):** "Juice" & audiovisual reward architecture · Board algorithms, RNG, solvability & DDA · Art styles, shape-color redundancy & colorblind UX · Platforms & touch/gamepad/mouse ergonomics · UI/HUD, zero-text onboarding & telemetry · 2D physics, async swipe state machines, bot solvers & 2026 AI governance · Meta-progression, roguelite hybrids & live-ops loops · Equal-weight dual-ecosystem monetization & unit economics · 5 contrasting product profiles · Execution playbooks (90-day vertical slices + soft-launch KPI gates) · Dual-track GTM, Steam Next Fest, VTuber virality & paid-UA creatives · 100-Point BARS comparative evaluation scorecard.
  - **Part V:** Executive synthesis, dual-track 25-point Senior PM greenlight rubric, gate-by-gate operationalization guide, and deduplicated master consolidated bibliography.
- **Cross-Links:** General discovery, convention ROI, publisher contract waterfalls, pricing, and regional PPP mechanics cross-link to [The Indie Game Marketing, Conventions & Publishing Playbook](../indie-marketing-publishing/README.md); narrative deduction/mystery and point-and-click adventures cross-link to [Deduction & "Metroidbrainias"](../deduction-and-metroidbrainias/README.md) and [Point-and-Click Adventure Games](../point-and-click/README.md).

## 4. Expansion Wave — Daily Ritual Suites, Touch-Physics Pioneers & Hybrid-Casual Buffer/Jam Boom (2027-01-01)

Following author review asking whether *NYT Games*, *LinkedIn Games*, and broader casual puzzle genres (logic grids, daily word suites, touch-physics classics, and 2023–2026 hybrid-casual sorting/jam/conveyor hits) were under-represented, the monograph expanded from **32 to 38 chapters**:

- **Part I (Ch. 1–2):** Widened historical lineage to include 19th-century print/*Le Siècle* (1892) & Nikoli logic roots, 2008–2013 touch-physics breakouts, 2021–2026 Daily Ritual Puzzle Suites, and the 2023–2026 Hybrid-Casual Sorting/Jam/Screw/Conveyor wave; expanded mechanical taxonomy with CSP/DLX unique-solution & daily-scarcity grammars plus holding-tray (`N=5`–`7`), spatial-unblock, and FIFO conveyor-queue grammars.
- **Part II (Ch. 3):** Expanded survey from **48 to 64 landmark titles across 8 branches**, adding **Branch 7: Daily Ritual, Logic Grid & Word Suites** (8 titles) and **Branch 8: Touch-Physics, Card Hybrids, Sorting, Jam & Tray-Match** (8 titles).
- **Part III (16 → 20 Case Studies, covering 23 surveyed entries):** Added 4 full 11-section case studies:
  - `12_angry_birds_and_cut_the_rope.md` (*Case Study 9: Angry Birds (2009) & Cut the Rope (2010)* — widening Era 3 to `2009–2019`)
  - `21_nyt_games_wordle_connections_pips.md` (*Case Study 18: The New York Times Games — Wordle, Connections, Strands & Pips (2021–2026)*)
  - `22_linkedin_games_queens_tango_zip.md` (*Case Study 19: LinkedIn Games — Queens, Tango, Zip, Patches & Sumbreak (2024–2026)*)
  - `23_match_factory_color_block_jam_and_pixel_flow.md` (*Case Study 20: Match Factory!, Color Block Jam, Screwdom & Pixel Flow! (2023–2026)*)
- **Part IV (12 → 14 Chapters):** Added `35_daily_ritual_logic_grids_and_word_suites.md` (*Chapter 15*) and `36_sorting_jam_screw_tray_match_and_card_hybrids.md` (*Chapter 16*), and renumbered/expanded `37_comparative_game_evaluation_scorecard.md` (*Chapter 17*) from 16 to **20 calibrated benchmark case studies**.
- **Part V (`38_synthesis_rubric_and_master_bibliography.md`):** Expanded synthesis to 8 structural laws, updated 25-point greenlight rubric references (`Ch. 15`–`Ch. 17`), and regenerated the deduplicated bibliography (**881 unique URLs**, including **109 YouTube URLs** and **147 screenshot provenance URLs**).
- **Out-of-Repo Design Deliverable:** The author's separate 60-game / 6-bundle App Store & Google Play portfolio grouping brief was intentionally kept *outside* this academic repository so the monograph remains focused on objective historical, mechanical, and commercial research.

