# Monograph Prompt Archive — Turn-Based Squad Tactics & Strategy-RPGs (1988–2026)

> [!NOTE]
> **Section 1 preserves the author's original verbatim prompt** (provided 2026-12-29). Section 2 records the clarifying interview decisions (including resolving two copy-paste lines from the preceding `deduction-and-metroidbrainias` brief), and Section 3 documents the finalized 37-chapter monograph specification.

Use [genre_monograph.md](../../prompts/genre_monograph.md) and [new_chapter.md](../../prompts/new_chapter.md) alongside this archive when adding future chapters or interactive companions.

## 1. Original Verbatim Prompt

```text
Read `AGENTS.md` and `prompts/genre_monograph.md`.

You are a senior product manager at a game design company. You are going to build a  Turn-Based Squad Tactics & Strategy game. slug topics/turn-based-tactics/, 1988–2026, anchors UFO: Enemy Unknown, Jagged Alliance 2, Into the Breach, Battle Brothers, Tactical Breach Wizards, XCom. 

need to
compile a very detailed (almost PhD-thesis level) research monograph.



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

## 2. Clarifying Interview Decisions (2026-12-29)

1. **Part III Case-Study Balance (20 Case Studies, ~75/25 Split):**
   - **15 Western PC & Indie Squad Tactics Landmarks** (incorporating all six anchors): *Laser Squad* (1988), *UFO: Enemy Unknown / X-COM: UFO Defense* (1994), *Jagged Alliance 2* (1999), *Silent Storm* (2003), *Frozen Synapse* (2011), *XCOM: Enemy Unknown / Enemy Within* (2012/2013), *Invisible, Inc.* (2015), *XCOM 2 & War of the Chosen* (2016/2017), *Battle Brothers* (2017), *Into the Breach* (2018 / *Advanced Edition* 2022), *Wildermyth* (2021), *Marvel's Midnight Suns* (2022), *Jagged Alliance 3* (2023), *Tactical Breach Wizards* (2024), and *MENACE* (2026 Early Access).
   - **5 Essential Japanese Console SRPG Benchmarks:** *Fire Emblem: Shadow Dragon and the Blade of Light* (1990) & *Mystery of the Emblem* (1994), *Final Fantasy Tactics* (1997 / *The Ivalice Chronicles* 2025), *Advance Wars* (2001), *Valkyria Chronicles* (2008), and *Triangle Strategy* (2022).
2. **Genre Boundaries & Exclusions (56 Surveyed Games across 6 Branches):**
   - **Included:** Granular AP/TU simulation tactics, mercenary sandboxes, streamlined two-action cover tactics, Japanese SRPGs (army-phase, isometric CTB/job grids, BLiTZ hybrid), deterministic telegraphed-intent / stealth / free-rewind puzzle tactics (*Into the Breach*, *Tactical Breach Wizards*, *Invisible, Inc.*), WEGO simultaneous turns (*Frozen Synapse*, *Laser Squad Nemesis*), tactical card/grid hybrids (*Marvel's Midnight Suns*, *Fights in Tight Spaces*, *Trials of Fire*), and 2D ballistic ricochet tactics (*SteamWorld Heist* I & II).
   - **Excluded / Cross-Linked:** Real-time tactics (RTT) and real-time-with-pause squad shooters are cross-linked to [Top-Down Action-Tactics & Squad Shoot 'Em Ups](../squad-tactics-shmup/README.md); 100-hour branching narrative CRPGs (*Baldur's Gate 3*), 4X/grand strategy (*Civilization*), and *Worms*-style physics artillery are excluded.
3. **Copy-Paste Cleanup & Tailored Part IV Craft Pillars:**
   - Finalized brief saved to `topics/turn-based-tactics/PROMPT.md` (leaving `topics/deduction-and-metroidbrainias/PROMPT.md` untouched).
   - Part IV mystery placeholders replaced with **13 Turn-Based Squad Tactics chapters**: RNG vs. deterministic intent & "95% miss" psychology; AP vs. two-action/WEGO turn economies & alpha-strike control; grid/cover/LoS/verticality/destruction engineering; Geoscape/mercenary strategic-layer coupling & anti-snowballing; art styles & camera projections; shot-preview/rewind UI & onboarding; dual-input & Steam Deck/Switch 2/touch ergonomics; permadeath/scars, tone & tactical audio; engines, utility/MCTS AI, deterministic QA & 2026 AI governance; 5 contrasting candidate product profiles; small-indie execution playbooks; commercial strategy, Early Access vs. 1.0, modding tails, Next Fest demos & Ironman streamer virality; and a 100-Point BARS comparative evaluation scorecard.
4. **Studio Budget Envelope, Platforms & Scale:**
   - Matches `deduction-and-metroidbrainias` monograph scale: **37 chapters**, **56 surveyed games**, **20 walkthrough-grounded case studies (~3,000–3,800+ words / ~6–8 pages each)**, open **5-profile portfolio contrast** spanning **Micro (\$50K–\$150K, 1–3 devs)**, **Lean Boutique (\$200K–\$750K, 3–6 devs)**, and **AA (\$1.8M–\$5.0M, 12–25 devs)**, targeting **PC/Steam + Steam Deck primary** with **Switch 2/console & tablet follow-ons**.

## 3. Finalized Monograph Specification

- **Category & Slug:** `"category": "genre"` · `topics/turn-based-tactics/`
- **Compiled Output:** `turn_based_tactics_thesis.md` (via `scripts/build_topic.py`)
- **Coverage Window:** `1988–2026`
- **Total Chapters:** **37 chapters across 5 parts**
  - **Part I (Ch. 1–2):** 38-year lineage (`01_history_of_genre.md`) & tactical action-economy/probability mechanical taxonomy (`02_mechanics_taxonomy.md`).
  - **Part II (Ch. 3):** Critical compendium of **56 landmark games** across 6 evolutionary branches (`03_critical_game_compendium.md`).
  - **Part III (Eras 1–4, 20 Case Studies, 11-Section Anatomy):**
    - *Era 1 (1988–1999):* *Laser Squad*, *Fire Emblem: Shadow Dragon & Mystery of the Emblem*, *UFO: Enemy Unknown*, *Final Fantasy Tactics*, *Jagged Alliance 2*
    - *Era 2 (2001–2011):* *Advance Wars*, *Silent Storm*, *Valkyria Chronicles*, *Frozen Synapse*
    - *Era 3 (2012–2018):* *XCOM: Enemy Unknown / Enemy Within*, *Invisible, Inc.*, *XCOM 2 & War of the Chosen*, *Battle Brothers*, *Into the Breach*
    - *Era 4 (2021–2026):* *Wildermyth*, *Triangle Strategy*, *Marvel's Midnight Suns*, *Jagged Alliance 3*, *Tactical Breach Wizards*, *MENACE*
  - **Part IV (Ch. 4–16, 13 Chapters):** RNG vs. deterministic intent · Action economies & alpha-strike control · Grids, cover, LoS, verticality & destruction · Strategic-to-tactical coupling & anti-snowballing · Art styles, camera projections & readability · Shot previews, rewind UX & onboarding · Dual-input, Steam Deck, Switch 2 & touch · Permadeath, emergent narrative, tone & audio · Engines, tactical AI, deterministic QA & 2026 AI governance · 5 contrasting product profiles · Small-indie execution playbooks · Commercial strategy, EA vs. 1.0, modding, demos & Ironman streamers · 100-Point BARS comparative evaluation scorecard.
  - **Part V:** Executive synthesis, 25-point Senior PM greenlight rubric, and deduplicated master consolidated bibliography.
- **Cross-Links:** Cross-links real-time squad tactics to [Top-Down Action-Tactics & Squad Shoot 'Em Ups](../squad-tactics-shmup/README.md) and general storefront discovery, convention ROI, contract waterfalls, pricing, and monetization rules to [The Indie Game Marketing, Conventions & Publishing Playbook](../indie-marketing-publishing/README.md).
