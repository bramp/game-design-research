# Agent Instructions — `game-design-research`

This repository collects standalone, objective, source-cited video game design, history, mechanics, and Senior PM commercial strategy monographs.

## Repository Structure

- `README.md` — Root catalog of published research monographs.
- `prompts/` — Canonical reusable brief templates for consistency across future work:
  - [`prompts/genre_monograph.md`](prompts/genre_monograph.md) — 5-part blueprint & 11-section case-study anatomy for `"category": "genre"` monographs.
  - [`prompts/general_playbook.md`](prompts/general_playbook.md) — 6-part blueprint for cross-genre `"category": "general"` business/strategy playbooks.
  - [`prompts/new_chapter.md`](prompts/new_chapter.md) — Reusable prompt and insertion SOP for adding chapters, case studies, or interactive companions.
- `topics/<topic-slug>/` — One self-contained directory per research monograph:
  - `topic.json` — Declarative manifest of parts, chapters, thresholds, and book output stem (`output_stem`).
  - `PROMPT.md` — Archived research brief and expansion history for that monograph.
  - `README.md` — Topic landing page, abstract, corpus metrics, and browsable per-chapter index.
  - `chapters/XX_<slug>.md` — Individual GitHub-browsable chapters with top/bottom navigation links.
  - `screenshots/` & `screenshots_manifest.json` — Verified local screenshots with provenance URLs.
  - `cover_art.jpg` & `cover.jpg` — Bespoke lithograph plate and composed 7" × 10" book cover.
- `scripts/` — Reusable multi-topic tooling (`validate_repo.py`, `audit_topic.py`, `build_books.py`, `build_site.py`, `fetch_screenshots.py`).

## Prompt Templates & Monograph Consistency

- Before creating a **new monograph**, read the matching template in `prompts/` (`genre_monograph.md` or `general_playbook.md`) and save the filled-in brief as `topics/<topic-slug>/PROMPT.md`.
- Before adding a **chapter, case study, or interactive companion** to an existing monograph, read `topics/<topic-slug>/PROMPT.md`, `topics/<topic-slug>/topic.json`, and [`prompts/new_chapter.md`](prompts/new_chapter.md) so structure, thresholds, and tone stay consistent.
- **Clarifying Questions First**: Before starting a new monograph (or major multi-chapter wave), ask brief clarifying questions on scope exclusions, anchor titles/product profiles, target platform lanes, and per-chapter depth (~5–10 pages of concise research).
- **Parallel Subagents & Modular Output**: Use parallel subagents to actively re-read primary references and YouTube walkthroughs/longplays (never memory alone), authoring modular `chapters/XX_<slug>.md` files compiled into the static HTML site (`build_site.py`) and bound PDF/EPUB editions (`build_books.py` / `make -j site-full`) in the exact format of existing monographs.

## Research & Citation Standards

1. **Source-First Drafting**: Re-read primary walkthroughs, longplay references, postmortems, reviews, and market data before writing—never rely on memory alone.
2. **Inline Citations & Bibliography**: Cite factual claims, dates, review scores, puzzle steps, and market metrics inline as `([Source, Year](https://...))`, mirrored in each chapter's `References` section and deduplicated into the topic's master bibliography.
3. **Pixel-Grounded Screenshots**: Visually inspect every screenshot before writing its caption; explicitly note when a screenshot depicts a remaster, collection, or remake rather than an original release.
4. **Actuals vs. Estimates**: Clearly distinguish developer-disclosed financials from third-party estimates and illustrative models.
5. **Formatting Safety**:
   - Use LF line endings.
   - Escape prose currency dollar signs as `\$` (e.g., `\$19.99`) so Markdown math renderers never misinterpret prose as LaTeX.
   - In `mermaid` blocks, use supported headers (`flowchart TD`/`LR`, `sequenceDiagram`, `stateDiagram-v2`, `xychart-beta`), quote labels containing parentheses/colons/slashes, avoid bare `end` node IDs, and omit raw HTML tags.
   - Never commit absolute local machine paths or IDE cache directories.
6. **Accuracy Over Speed & Transient Retry Discipline**: Prioritize accuracy and primary-source fidelity over execution speed. When primary sources, APIs, or screenshot harvesters (Wikipedia/Wikimedia, Steam, oEmbed, archives) return transient failures, timeouts, or rate limits (`HTTP 429`, `502`, `503`, `504`), pause and retry with polite pacing and exponential backoff (`Retry-After`)—and fix underlying harvester retry/header gaps—rather than settling prematurely for lower-fidelity substitutes (such as box-art covers or duplicate thumbnails in place of live gameplay captures).

## Validation

Run before committing any new or updated topic:

```bash
make validate
make audit
```
