# Canonical Prompt Template — Genre Design & Review Monograph

Reusable brief and structural blueprint for any future monograph with `"category": "genre"` under `topics/<topic-slug>/`. See [AGENTS.md](../AGENTS.md) for repo-wide citation, screenshot, formatting, and validation rules, and [new_chapter.md](./new_chapter.md) when expanding an existing topic later.

## 1. Canonical Seed Prompt & Parameterized Brief

Copy and fill in this prompt (distilled from the original [point-and-click](../topics/point-and-click/PROMPT.md) and [squad-tactics-shmup](../topics/squad-tactics-shmup/PROMPT.md) briefs) before starting a new genre monograph:

```markdown
You are a senior product manager at a game design company. You are going to build
a {{GENRE_NAME}} (e.g., {{ANCHOR_EXAMPLES}}), and need to compile a very detailed
(almost PhD-thesis level) research monograph covering {{COVERAGE_WINDOW}} under
`topics/{{TOPIC_SLUG}}/` with `"category": "genre"`.

Scope & Exclusions:
- {{SCOPE_BOUNDARIES_AND_EXCLUSIONS}}

Please cover:
1. The history of this genre and the different types of mechanics — what worked well,
   what didn't, and why.
2. An overview of {{SURVEYED_GAMES_COUNT}} (target: 48–60) landmark games across
   5–6 evolutionary branches, with critics' pros and cons and the new mechanics each
   introduced.
3. For the top {{CASE_STUDIES_COUNT}} (target: 16–26 across 4 chronological eras)
   games, a very detailed walkthrough-grounded look at core features, systems, levels/
   rooms/tracks, entities/NPCs, and design trade-offs. Use YouTube walkthrough/longplay
   videos and written guides to compile as much factual detail as possible.
   (Target ~{{PAGES_PER_GAME}} pages — e.g., ~5–10 pages / ~2,600–5,000+ words — of
   concise research per game.)
4. Cross-Cutting Thematic Analysis & Senior PM Commercial Strategy (especially valuable):
   art styles, camera/readability, platforms/input ergonomics, UI/onboarding, audio,
   tone/writing, core engineering, tooling/QA, AI production economics, and any
   additional categories specific to this genre. For each category, analyze what worked
   and what didn't with detailed summaries, verified screenshots, and concrete trade-offs.
   Contrast candidate product profiles: {{CANDIDATE_PRODUCT_PROFILES_FOCUS}}.
   Evaluate target platform lanes: {{PLATFORM_LANES}} (cross-linking general marketing,
   conventions, contracts, pricing, and monetization rules to the General Strategy &
   Publishing Playbook rather than duplicating them in full).

Research, Evidence & Output Standards:
- Cite references inline as ([Source, Year](https://...)), and re-read primary
  reference material (walkthroughs, manuals, postmortems, reviews, market data) rather
  than writing from memory.
- Separate Disclosed Actual, Third-Party Estimate, and Illustrative Model on commercial
  figures.
- Include >= 2 pixel-inspected local screenshots per case study (>= 10 KB each) with
  provenance in `screenshots_manifest.json`.
- Target 150–200+ unique verified cited URLs in Part V Master Consolidated Bibliography
  (8–20+ per chapter/case study).
- Expect to coordinate multiple parallel subagents doing deep research and inspecting
  YouTube walkthroughs.
- Use the exact file format and output structure of the existing monographs: modular
  `chapters/XX_<slug>.md` files, `topic.json`, `README.md`, and one compiled single-file
  `<monograph>.md` built with `scripts/build_topic.py`.

Ask me clarifying questions before you get started.
```

## 2. Execution Workflow (Clarifying Interview → Parallel Subagents → Compiled Document)

1. **Ask Clarifying Questions First:** Before launching subagents or drafting, confirm subgenre boundaries and exclusions, anchor inspiration titles and candidate product profiles, target platform lanes, must-include games, and per-game depth target (~5 pages vs. ~10 pages of concise research). Save the final filled-in brief to `topics/<topic-slug>/PROMPT.md`.
2. **Scaffold `topic.json` & Harvest Screenshots:** Define the 5-part chapter manifest and thresholds, and fetch verified local screenshots via `scripts/fetch_screenshots.py` (visually inspecting every image before captioning and recording provenance in `screenshots_manifest.json`).
3. **Fan Out Parallel Research & Drafting Subagents:** Partition work across specialized subagents (Parts I–II; Part III Eras 1–4; Part IV Craft, Engineering & Senior PM Commercial Strategy). Require every subagent to actively re-read primary walkthroughs, manuals, reviews, postmortems, and HTTP-200 / oEmbed-verified YouTube longplays rather than working from memory.
4. **Compile, Audit & Verify Dual Output:** Deduplicate and categorize the Part V Master Consolidated Bibliography, compile the unified single-file `<monograph>.md` via `scripts/build_topic.py`, and pass `make validate`, `make audit`, and `make site`.

## 3. Five-Part Monograph Architecture

Organize `topics/<topic-slug>/topic.json` and `chapters/` into five parts:

### Part I — Historical Lineage & Mechanical Taxonomy
1. `01_history_of_genre.md` — Chronological sub-eras spanning the full 40–50+ year window, hardware/input inflection points, commercial booms/crashes/indie renaissances, an evolutionary timeline table, and a Mermaid lineage diagram (`flowchart TD` or `flowchart LR`).
2. `02_mechanics_taxonomy.md` — Structural Mermaid taxonomy diagram, core sub-system breakdowns (controls, camera, loop economy, state/rules, failure modes), theoretical design contracts, and a **"Worked Well vs. Failed & Why"** comparative matrix.

### Part II — Comprehensive Critical Game Survey (48–60 Landmark Titles)
3. `03_critical_game_compendium.md` — Historiographical methodology, 5–6 evolutionary branches diagram, **Master Comparative Matrix** covering all surveyed titles, **Detailed Critical Capsules** for non-deep-dive landmarks, **Cross-Referenced Synthesis Capsules** pointing to Part III deep-dive titles, and Cross-Lineage Product Synthesis & Structural Trade-Offs.

### Part III (Eras 1–4) — Walkthrough-Grounded Case Studies (16–26 Titles)
Split chronologically into `part-iii-era-1` through `part-iii-era-4` (4–8 games per era). Every case study follows the repository's **11-section case-study anatomy** (adapting sections 4–7 nouns to fit the genre, as established across [point-and-click](../topics/point-and-click/PROMPT.md), [top-down-racing](../topics/top-down-racing/PROMPT.md), and [squad-tactics-shmup](../topics/squad-tactics-shmup/PROMPT.md)):

1. **Metadata & Critical Dossier Table** — Developer, publisher, release dates, original/ported platforms, engine/hardware, camera & input model, review scores/aggregates, and disclosed/estimated commercial notes.
2. **Walkthrough Video & Re-Read Primary Source Corpus** — Actively re-read manuals, wikis, postmortems, reviews, and HTTP-200 / oEmbed-verified YouTube longplays or walkthroughs.
3. **Macro-Structure / Campaign or Championship Topology & Mermaid Diagram** — Puzzle dependency DAG, core loop diagram, act/campaign pacing topology, or championship structure.
4. **Spatial / Environment / Track / Battlefield Atlas & Readability Analysis** — Rooms, tracks, biomes, arenas, hazards, sightlines, and visual navigation landmarks.
5. **Cast / Vehicle / Squad Roster & Handling / Dialogue / AI Behavior Ledger** — Playable/enemy entities, NPC mechanics, vehicles/physics traits, weapons/tools, or AI archetypes.
6. **Mechanical / Puzzle / Camera / Encounter Taxonomy & Quantitative Breakdown** — Categorized table quantifying mechanics, pacing ratios, challenge curves, or system interactions.
7. **Walkthrough-Grounded Act-by-Act / Mission-by-Mission / Signature-Systems Analysis** — Concrete, source-verified walkthrough beats (puzzle chains, signature tracks/hardware features, or mission-by-mission tactical forensics).
8. **Design Post-Mortem — Peak Brilliance vs. Worst Friction Point** — Objective critical synthesis contrasting what holds up today against historical friction or design defects.
9. **Visual & UI Evidence** — 2–4 embedded local screenshots (`../screenshots/<file>.jpg`) inspected prior to captioning, explicitly noting when a screenshot shows a remaster, remake, collection, or modern port rather than the original release.
10. **Senior PM Product Takeaways (Adopt Today vs. Retire / Modernize)** — Actionable greenlight table translating historical lessons into modern product decisions.
11. **References & Primary Sources** — Numbered or categorized bibliography mirroring every inline `([Source, Year](https://...))` citation.

### Part IV — Cross-Cutting Engineering, Craft, Product Profiles & Senior PM Strategy (10–16 Chapters)
Cover the genre's cross-cutting pillars in dedicated chapters:
- **Visual & Art Styles, Camera Projections, Silhouette/Hotspot Readability & Production Budgets**
- **Target Platforms & Input Ergonomics** (Mouse/Keyboard, Gamepad, Steam Deck, Touch, Couch Co-op/Party)
- **UI/HUD Telemetry, Command/Verb Grammars, Hint Systems & Onboarding**
- **Core Genre Engineering** (e.g., 2D/2.5D Physics & Handling, Squad AI/Pathfinding/Ballistics, Puzzle Craft Theory, or Deterministic Netcode)
- **Tone, Writing, Humor, Satire, Permadeath & Emergent Narrative**
- **Audio Architecture** (Dynamic Music, Voice Acting / Tactical Barks, Engine/SFX Synthesis & Sound Puzzles)
- **Campaign / Meta-Progression Topologies, Roguelike/Procedural Hybrids, Co-op & UGC/Modding Editors**
- **Engine & Tooling Stack, Automated QA Pipelines & 2026 AI Production Governance**
- **Contrasting Candidate Product Profiles & Small-Indie (1–5 Dev) Execution Playbooks** (scope cuts, budget tiers, vertical-slice specs, GTM positioning)
- **Commercial Strategy, Market Benchmarks & Senior PM Greenlight Playbook** (cross-referencing [The Indie Game Marketing, Conventions & Publishing Playbook](../topics/indie-marketing-publishing/README.md) for general discovery, convention ROI, contract waterfalls, pricing, and monetization models)

### Part V — Executive Synthesis, 25-Point Senior PM Greenlight Rubric & Master Bibliography
- Executive Design & Commercial Synthesis tying Parts I–IV together.
- **25-Point (100-Point) Weighted Senior PM Greenlight Rubric** tailored to the genre's real failure modes.
- Mapping back to production practice (and optional interactive HTML scorecard companion).
- **Master Consolidated Bibliography** deduplicated and categorized across all chapters.
- Colophon & compilation verification summary.

## 4. Recommended `topic.json` Thresholds

| Chapter Type | `min_words` | `min_urls` | `min_images` | Mermaid |
| :--- | :---: | :---: | :---: | :---: |
| Part I (History / Taxonomy) | 2,800–4,000 | 12–20 | 0–2 | 1+ |
| Part II (48–60 Game Compendium) | 6,500–9,500 | 25–40 | 0–4 | 1+ |
| Part III (Case Study) | 2,600–3,600 | 8–12 | 2–3 | 1–2 |
| Part IV (Craft / Engineering / PM) | 2,800–4,500 | 12–22 | 0–4 | 1–2+ |
| Part V (Synthesis & Master Bibliography) | 1,200–2,500 | 150–200 | 0 | 0–1 |

## 5. Chapter Navigation & Formatting Conventions

Place identical top and bottom navigation bars on every chapter under `chapters/` (automatically stripped by `scripts/build_topic.py`):

```markdown
[← Topic Index](../README.md) | [← Previous](./XX_prev.md) | [Next →](./XX_next.md)
```

For factual rigor and safety:
- Cite inline as `([Source, Year](https://...))` and mirror in the chapter's `References` section.
- Tag commercial numbers explicitly as `Disclosed Actual`, `Third-Party Estimate`, or `Illustrative Model`.
- Escape prose currency dollar signs as `\$` (e.g., `\$19.99`, `\$50K`), keep LF line endings, keep Mermaid headers supported (`flowchart TD`/`LR`, `sequenceDiagram`, `stateDiagram-v2`, `xychart-beta`) with quoted special labels and zero raw HTML tags, and never commit local absolute paths.
- Harvest screenshots via `scripts/fetch_screenshots.py` and visually inspect every image before captioning.
