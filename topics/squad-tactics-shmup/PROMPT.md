# Monograph Prompt Archive — Top-Down Action-Tactics & Squad Shoot 'Em Ups (1985–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2026-12-28). Sections 2–3 archive the resulting published monograph specification and Wave 2 expansion, reconstructed from [topic.json](./topic.json), [README.md](./README.md), `chapters/`, and `git log` history (`b31f095`, `84a5052`).

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters.

## 1. Original Verbatim Prompt

```text
You are a senior product manager at a game design company. You are going to build a top down shoot 'em up and real-time tactics (e.g cannon fodder), but need to compile a very detailed (almost PhD thesis level) explaining:
The history of this genre. The different types of mechanics, what worked well, what didn't.
A overview of the games with critics pros and cons. What new mechanism they had.
Then for the top games, a very detailed look at the features of the game. Use walk through videos to compile as much information.
(I expect each game to be roughly 5 pages of concise research)
Then I need a overview of things like, art styles, platform etc. For each category (and you can define more) talk about what worked, what didn't, again with detailed summaries, screenshots, etc. The "Cross-Cutting Thematic Analysis & Senior PM Commercial Strategy" section is especially useful.


All in all I think this task will take a few sub agents, watching YouTube, doing deep research. The result should be one long compiled document. Use the same file format / output as the existing game analysis documentation.
I would like references cited, and ideally you re-read reference material than doing it from memory

And you can ask me questions before you get started.
```

## 2. Resulting Published Monograph Specification (Commit `b31f095`, 2026-12-28)

- **Category & Slug:** `"category": "genre"` · `topics/squad-tactics-shmup/`
- **Coverage Window:** `1985–2026` (rotary arcade run-and-guns through 2025 stealth-RTT & CQB 1.0 releases)
- **Quantitative Scope (Current Published Total):** 32 chapters · 154,559 compiled words · 48 surveyed titles across 5 evolutionary branches · 16 full case studies (4 per era) · 61 unique verified screenshots (66 placements) · 31 Mermaid diagrams · 916 unique cited URLs · 82 HTTP-200 oEmbed-verified YouTube longplays.
- **Core Anchor Question:** Tracing the lineage from *Ikari Warriors* and the 1993 Amiga synthesis (*Cannon Fodder*, *Syndicate*, *The Chaos Engine*) into modern squad-tactics hybrids — and contrasting **five concrete product profiles for a modern *Cannon Fodder* successor**.
- **Required Primary Source Corpus:** oEmbed-verified YouTube longplays/walkthroughs, written walkthroughs and wikis (`StrategyWiki`, `GameFAQs`, `ArcadeItalia`, `Lemon Amiga`, `Hall of Light`), developer postmortems (`Shmuplations`, `Game Developer`, `Factorio Friday Facts`, `Mimimi`), critical reviews (`Amiga Magazine Rack`, `Metacritic`, `Eurogamer`, `PC Gamer`, `Rock Paper Shotgun`), engine documentation, and storefront telemetry separating disclosed actuals from third-party estimates.
- **Five-Part Structure & Key Demands:**
  - **Part I (Ch. 1–2):** 41-year history + mechanical taxonomy of overhead squad shoot 'em ups and real-time tactics.
  - **Part II (Ch. 3):** Critical compendium of 48 landmark titles (1985–2025) across 5 evolutionary branches.
  - **Part III (Eras 1–4, 16 Flagship Case Studies, 4 per era):**
    - *Era 1 (1986–1993):* *Ikari Warriors*, *Gain Ground*, *Cannon Fodder*, *Syndicate*
    - *Era 2 (1993–2004):* *The Chaos Engine*, *Close Combat: A Bridge Too Far*, *Commandos: Behind Enemy Lines*, *Soldiers: Heroes of World War II*
    - *Era 3 (2009–2015):* *Warhammer 40,000: Dawn of War II*, *Alien Swarm*, *Helldivers* (2015), *Running With Rifles*
    - *Era 4 (2016–2025):* *Shadow Tactics: Blades of the Shogun*, *Strain Tactics*, *Aliens: Dark Descent*, *Door Kickers 2: Task Force North*
  - **11-Section Case Study Signature:** Metadata dossier · Walkthrough video & primary corpus · Campaign architecture & Mermaid diagram · Spatial battlefield/biomes/LoS/hazards atlas · Squad roster/vehicles/enemy AI ledger · Mechanical & encounter taxonomy · Walkthrough-grounded mission-by-mission analysis · Peak brilliance vs. worst friction postmortem · Visual & tactical UI evidence (2–4 screenshots) · Senior PM takeaways (Adopt vs. Retire/Modernize) · References.
  - **Part IV (Cross-Cutting Craft, Product Contrasts & PM Strategy, Ch. 4–14 originally):**
    - Visual/camera projections & battlefield readability · Dual-input UX (mouse cursor, twin-stick gamepad, Steam Deck, touch) · Command grammars, HUD telemetry & LoS visualization · Squad AI, formation pathfinding, ballistics & vehicles · Tone, anti-war satire, named permadeath & emergent attachment · Audio architecture, tactical voice barks & dynamic combat music · Campaign topologies, roguelite/extraction loops & co-op · Engines, deterministic netcode, AI debugging & automated QA · **Ch. 12: Five Strategic Blueprints for a Modern *Cannon Fodder* Successor** · Commercial strategy & storefront benchmarks · Indie studio roadmap & 2026 AI governance.
  - **Part V:** Executive synthesis, 25-point Senior PM greenlight rubric & deduplicated master bibliography.

## 3. Recorded Follow-Up Expansion Wave

### Wave 2 — Per-Profile Small-Indie Execution Playbooks (`84a5052`, 2026-12-28)
- Added **Ch. 15: Small-Indie Execution Playbooks by Product Profile** (`31_small_indie_profile_execution_playbooks.md`) — what works, what fails, ruthless scope cuts, and go-to-market roadmaps mapped separately to each of the 5 candidate product profiles from Ch. 12.
- Renumbered final Synthesis & Master Bibliography chapter to `32_synthesis_rubric_and_master_bibliography.md`.
