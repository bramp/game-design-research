# Monograph Prompt Archive — Point-and-Click Adventure Games (1976–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2026-12-28). Sections 2–3 archive the resulting published monograph specification and recorded follow-up expansion waves, reconstructed from [topic.json](./topic.json), [README.md](./README.md), `chapters/`, and `git log` history (`a0a2b6c`, `7923f16`, `a120f38`, `af51eb5`).

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters.

## 1. Original Verbatim Prompt

```text
You are a senior product manager at a game design company. You are going to build a point and click adventure, but need to compile a very detailed (almost PhD thesis level) explaining:

The history of point and click. The different types of mechanics, what worked well, what didn't.

A overview of the games with critics pros and cons. What new mechanism they had.

Then for the top games, a very detailed look at the type of puzzles, and lots of details on each puzzle, the npcs, the rooms. Use walk through videos up compile as much information.

(I expect each game to be already 10 pages of concise research)

Then I need a overview of things like, styles of humour, art styles, platform etc. For each category(and you can define more) talk about what worked, what didn't, again with detailed summaries, screenshots, etc.

All in all I think this task will take a few sub agents, watching YouTube, doing deep research. The result should be one long compiled document.
```

## 2. Resulting Published Monograph Specification (Commit `a0a2b6c`, 2026-12-27)

- **Category & Slug:** `"category": "genre"` · `topics/point-and-click/`
- **Coverage Window:** `1976–2026` (*Colossal Cave Adventure* through modern indie & hybrid releases)
- **Quantitative Scope (Current Published Total):** 43 chapters · 205,860 compiled words · 60 surveyed games · 26 full case studies · 103 verified screenshots (106 placements) · 54 Mermaid diagrams (26 Puzzle Dependency DAGs + 28 analytical charts) · 1,131 unique cited URLs.
- **Required Primary Source Corpus:** YouTube longplay/walkthrough references, written walkthrough archives (`StrategyWiki`, `GameFAQs`, `Universal Hint System`, `Just Adventure`, `Walkthrough King`), historical scholarship (`The Digital Antiquarian`, `Wikipedia`, `Adventure Gamers`, `Adventure Game Hotspot`, `Eurogamer`, `Metacritic`), developer postmortems, engine docs, and market/achievement telemetry.
- **Five-Part Structure & Key Demands:**
  - **Part I (Ch. 1–2):** 50-year history (*Colossal Cave* / Infocom → illustrated rooms → SCUMM vs. SCI → CD-ROM / *Myst* / FMV → post-1998 3D crash → European survival → indie/episodic/crowdfunded renaissance → deduction/narrative hybrids → 2024–2026 landscape) + mechanical taxonomy (verbs, cursors, inventory combinatorics, dialogue, failure modes).
  - **Part II (Ch. 3):** Critical compendium of 50+ (60) landmark adventure games across 6 evolutionary branches, with comparative matrix and synthesis capsules.
  - **Part III (Eras 1–4):** Walkthrough-grounded deep dives across 4 chronological eras (initially 24 titles; expanded to 26 in Wave 2):
    - *Era 1 (1984–1990):* *King's Quest I*, *Shadowgate*, *Maniac Mansion*, *Zak McKracken*, *Indiana Jones and the Last Crusade*, *Loom*
    - *Era 2 (1990–1998):* *The Secret of Monkey Island*, *Fate of Atlantis*, *Day of the Tentacle*, *Gabriel Knight*, *Broken Sword*, *Grim Fandango*
    - *Era 3 (1999–2008):* *The Longest Journey*, *Syberia*, *Runaway*, *The Black Mirror*, *Sam & Max Save the World S1*, *Edna & Harvey: The Breakout*
    - *Era 4 (2009–2026):* *Machinarium*, *Gemini Rue*, *Deponia*, *Thimbleweed Park*, *Unavowed*, *Return to Monkey Island* (+ Wave 2 additions)
  - **11-Section Case Study Signature:** Metadata dossier · Walkthrough & primary corpus · Act topology & **Mermaid Puzzle Dependency Graph (DAG)** · **Room & Spatial Atlas** · **NPC Cast & Dialogue Mechanics Ledger** · **Puzzle Taxonomy & Quantitative Breakdown** · **Exhaustive Act-by-Act Puzzle Breakdown** · Peak brilliance vs. worst friction postmortem · Visual/UI evidence (2–3 screenshots) · Senior PM takeaways (Adopt vs. Retire/Modernize) · References.
  - **Part IV (Thematic & PM Strategy, Ch. 4–11 originally):** Humor/writing/localization · Art styles & hotspot readability · Target platforms & input UX · UI/verbs/hints/onboarding · Audio/VO/iMUSE/sound puzzles · Narrative pacing & dead-end philosophy · Engines/tooling/QA pipelines · Commercial strategy & Senior PM greenlight playbook.
  - **Part V:** Executive synthesis, 25-point Senior PM greenlight rubric, and deduplicated master bibliography.

## 3. Recorded Follow-Up Expansion Waves

### Wave 2 — Modern Case Studies, Puzzle Craft & Indie Growth (`7923f16`, 2026-12-27)
- Added modern Era 4 case studies: **Case Study 25: *Lucy Dreaming* (2022)** (`28_lucy_dreaming.md`) and **Case Study 26: *Foolish Mortals* (2025)** (`29_foolish_mortals.md`), updating Part II compendium and adding 6 verified screenshots.
- Added **Ch. 12: The Craft & Theory of Good Puzzle Design** (`38_good_puzzle_design_craft_and_theory.md`) — what works, what fails, and architecting fair puzzles.
- Added **Ch. 13: The Indie Adventure Developer's Path to Sustainable Success** (`39_indie_developer_path_to_success.md`) — from zero audience to multi-game studio.
- Renumbered downstream Part IV chapters and final Synthesis/Bibliography chapter.

### Wave 3 — Roguelike Hybrids, AI Landscape & Site Launch (`a120f38`, 2026-12-27)
- Added **Ch. 14: Roguelike, Procedural & Time-Loop Point-and-Click Hybrids** (`40_roguelike_and_procedural_adventure_hybrids.md`) — resolving the "Information-Reset Paradox" (*Blue Prince*, *WORLD OF HORROR*, *Shadows of Doubt*, *Overboard!*, with 5 screenshots).
- Added **Ch. 15: AI Tools, Production Economics, Storefront Saturation & Shifting Consumer Craft Expectations** (`41_ai_tools_landscape_and_consumer_expectations.md`).
- Introduced the GitHub Pages reader site (`scripts/build_site.py`).

### Wave 4 — Comparative 100-Point Evaluation Scorecard (`af51eb5`, 2026-12-28)
- Added **Ch. 16: The Comparative Point-and-Click Evaluation Scorecard** (`42_comparative_game_evaluation_scorecard.md`) — behaviorally anchored criteria, subgenre weights, and calibrated benchmarks.
- Shipped companion interactive web app (`scorecard.html`) wired into `scripts/build_site.py`.
