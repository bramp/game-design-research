# Monograph Prompt Archive — Detective, Deduction & Information-Gated Mystery Games / "Metroidbrainias" (1981–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2026-12-28). Section 2 records the clarifying interview decisions, and Section 3 documents the finalized 37-chapter monograph specification.

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters or interactive companions.

## 1. Original Verbatim Prompt

```text
Read `AGENTS.md` and `prompts/genre_monograph.md`.

You are a senior product manager at a game design company. You are going to build a
detective, deduction, and information-gated mystery game / "Metroidbrainia" (e.g., Return
of the Obra Dinn, Outer Wilds, The Case of the Golden Idol, Blue Prince), and need to
compile a very detailed (almost PhD-thesis level) research monograph covering 1981–2026
under `topics/deduction-and-metroidbrainias/` with `"category": "genre"`.

Scope & Exclusions:
- Focus on player-reasoned deduction, clue dependency graphs, and knowledge-gated
  progression; exclude pure linear visual novels with no deduction verification and
  classic inventory-combinatorics point-and-clicks already deep-dived in
  `topics/point-and-click/` (cross-link them instead).

Please follow `prompts/genre_monograph.md` (5-part architecture, 48–60 surveyed games,
16–20 walkthrough-grounded case studies across 4 eras at ~5–8 pages of concise research
each, 11-section case-study anatomy, pixel-inspected screenshots, and an especially deep
"Cross-Cutting Thematic Analysis & Senior PM Commercial Strategy" section covering clue
verification locks, spoiler-resistant streamer marketing, demo design, procedural vs.
authored mystery ceilings, and small-indie product profiles).

Use parallel subagents to re-read primary walkthroughs, manuals, postmortems, and
oEmbed-verified YouTube longplays (never memory alone), cite inline, save the finalized
brief as `topics/deduction-and-metroidbrainias/PROMPT.md`, compile the single-file
`<monograph>.md` (`scripts/build_topic.py`), update `README.md` and `TODO.md`, and pass
`make validate`, `make audit`, and `make site`.

Ask me clarifying questions before you get started.
```

## 2. Clarifying Interview Decisions (2026-12-28)

1. **Templates & Roadmap Sync:** User pushed `prompts/genre_monograph.md`, `prompts/new_chapter.md`, `prompts/general_playbook.md`, and `TODO.md` to `origin/main` (`8f38d10`); pulled and used directly.
2. **Case-Study Balance (20 Case Studies, Exact 50/50 Split):**
   - 10 forensic / clue-verification mysteries (*Consulting Detective & Deadline*, *The Colonel's Bequest*, *The Last Express*—or temporal, *Phoenix Wright: Ace Attorney*, *Papers, Please*, *Her Story*, *Return of the Obra Dinn*, *Paradise Killer*, *Case & Rise of the Golden Idol*, *Shadows of Doubt*, *The Roottrees are Dead*).
   - 10 spatial, temporal, linguistic & rule-discovery Metroidbrainias (*Riven*, *The Last Express*, *La-Mulana*, *Fez*, *The Witness*, *Outer Wilds*, *Tunic*, *Chants of Sennaar*, *Lorelei and the Laser Eyes*, *Blue Prince*).
3. **Adjacent Subgenres Included in Part II Survey (and Eligible for Case Studies):**
   - Linguistic & glyph-decipherment deduction (*Heaven's Vault*, *Chants of Sennaar*, *Sethian*, *Homicipher*) — **Included**.
   - Database, OS & archival search mysteries (*Her Story*, *Hypnospace Outlaw*, *The Roottrees are Dead*, *Cyber Manhunt*, *The Operator*) — **Included**.
   - Contradiction & courtroom-verification mysteries (*Ace Attorney*, *Danganronpa*, *Pentiment*, *Paradise Killer*, *Overboard!*) — **Included** for verification mechanics (excluding pure unverified linear VNs).
   - Pure non-narrative rule-discovery puzzle Metroidbrainias (*The Witness*, *Toki Tori 2+*, *A Monster's Expedition*, *Taiji*) — **Included**.
   - Social / multiplayer deduction benchmarks (*SpyParty*, *Among Us*, *Blood on the Clocktower* digital) — **Included in Part II / IV taxonomy contrast only**, excluded from Part III solo case studies.
4. **Part IV Studio Envelope & Strategic Framing:** Open portfolio decision contrasting **5 distinct candidate product profiles** across **Micro (\$50K–\$150K, 1–3 devs)**, **Lean Boutique (\$200K–\$650K, 3–6 devs)**, and **AA (\$1.5M–\$4M)**, paired with dedicated small-indie execution playbooks (Ch. 14), spoiler-resistant streamer marketing & mystery demo design (Ch. 15), and a **100-Point BARS Comparative Deduction & Metroidbrainia Evaluation Scorecard** (Ch. 16).

## 3. Finalized Monograph Specification

- **Category & Slug:** `"category": "genre"` · `topics/deduction-and-metroidbrainias/`
- **Compiled Output:** `deduction_and_metroidbrainia_thesis.md` (via `scripts/build_topic.py`)
- **Coverage Window:** `1981–2026`
- **Total Chapters:** **37 chapters across 5 parts**
  - **Part I (Ch. 1–2):** 45-year lineage (`01_history_of_genre.md`) & epistemic/verification mechanical taxonomy (`02_mechanics_taxonomy.md`).
  - **Part II (Ch. 3):** Critical compendium of **56 landmark games** across 6 evolutionary branches (`03_critical_game_compendium.md`).
  - **Part III (Eras 1–4, 20 Case Studies, 11-Section Anatomy):**
    - *Era 1 (1981–1997):* *Consulting Detective & Deadline*, *The Colonel's Bequest*, *Riven*, *The Last Express*
    - *Era 2 (2001–2013):* *Phoenix Wright: Ace Attorney*, *La-Mulana*, *Fez*, *Papers, Please*
    - *Era 3 (2015–2020):* *Her Story*, *The Witness*, *Return of the Obra Dinn*, *Outer Wilds & Echoes of the Eye*, *Paradise Killer*
    - *Era 4 (2022–2026):* *Tunic*, *The Case & Rise of the Golden Idol*, *Chants of Sennaar*, *Shadows of Doubt*, *Lorelei and the Laser Eyes*, *The Roottrees are Dead*, *Blue Prince*
  - **Part IV (Ch. 4–16, 13 Chapters):** Clue dependency graphs & verification locks · Spatial epistemology & Metroidbrainia world architecture · Art styles & forensic readability · Deductive UI, notebooks, rumor maps & hints · Platforms, input ergonomics & couch co-detective UX · Writing, red herrings, conlangs & localization traps · Audio forensics & leitmotifs · Procedural vs. authored mystery ceilings · Engines, graph tooling, automated solvers & 2026 AI governance · 5 contrasting candidate product profiles · Small-indie execution playbooks · Commercial strategy, spoiler-resistant streamer virality & demo design · 100-Point BARS comparative evaluation scorecard.
  - **Part V:** Executive synthesis, 25-point Senior PM greenlight rubric, and deduplicated master consolidated bibliography.
- **Cross-Links:** Excludes classic inventory-combinatorics point-and-clicks by cross-linking [Point-and-Click Adventure Games](../point-and-click/README.md); cross-links general store discovery, conventions, contracts, and pricing to [The Indie Game Marketing, Conventions & Publishing Playbook](../indie-marketing-publishing/README.md).
