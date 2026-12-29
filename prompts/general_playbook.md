# Canonical Prompt Template — General Strategy & Business Playbook

Reusable brief and structural blueprint for cross-genre monographs with `"category": "general"` under `topics/<topic-slug>/` (modeled on [Indie Game Marketing, Conventions & Publishing Playbook](../topics/indie-marketing-publishing/PROMPT.md)). See [AGENTS.md](../AGENTS.md) for repo-wide standards and [new_chapter.md](./new_chapter.md) for single-chapter additions.

## 1. Canonical Seed Prompt & Parameterized Brief

```markdown
You are a senior product manager / studio lead at a game design company. Compile a
standalone, cross-genre General Strategy & Business Playbook (almost PhD-thesis level
empirical rigor) covering {{PLAYBOOK_TITLE}} ({{COVERAGE_WINDOW}}) under
`topics/{{TOPIC_SLUG}}/` with `"category": "general"` and
`"category_label": "General Strategy & Publishing Playbook"` (or an appropriate domain
label).

Scope & Audience:
- Target studio tier: {{TARGET_STUDIO_TIER}} (default: 1–5 person indie teams, \$0–\$50K
  non-salary budget)
- Applicable across all genre monographs in `topics/` (explicitly link back to genre
  companions where relevant)
- Current-as-of verification date: {{VERIFIED_DATE}} (include a Currency Note flagging
  recent platform/legal shifts)

Quantitative Targets:
- Benchmarked entities (campaigns, venues, deals, models, or programs):
  {{BENCHMARKED_ENTITIES_COUNT}} (target: 35–50+)
- Deep-dive success & cautionary postmortem case studies: {{CASE_STUDIES_COUNT}}
  (target: 8–12+)
- Verified local screenshots: >= 2 pixel-inspected images on visual/storefront/venue/
  case-study chapters
- Unique verified cited URLs: 160+ minimum in Master Consolidated Bibliography
  (14–22+ per chapter)

Research, Evidence & Output Standards:
- Actively re-read primary documents, contracts, postmortems, regulatory orders, and
  market data rather than writing from memory; cite inline as ([Source, Year](https://...)).
- Strictly label every financial figure as Disclosed Actual, Third-Party Estimate, or
  Illustrative Model; separate empirical multipliers from cargo-cult folklore.
- Coordinate parallel research subagents to cover empirical benchmarking, unit economics,
  and case-study forensics thoroughly.
- Use the exact file format and output structure of the existing monographs: modular
  `chapters/XX_<slug>.md` files, `topic.json`, `README.md`, and one compiled single-file
  `<monograph>.md` built with `scripts/build_topic.py`.

Ask me clarifying questions before you get started.
```

## 2. Six-Part General Playbook Architecture

Adapt the part titles to the domain (Marketing/Publishing, Game PM & Validation, Production Economics, Finance/Legal/Grants, Telemetry/UX, or Alternative Platforms):

### Part I — Empirical Foundations & Macro Economics
- Power laws, baseline market distributions, crowding metrics, and platform/storefront mechanics.
- Gross-to-net waterfalls illustrating why sticker price, headline funding, or gross revenue misleads small teams.
- Worked baseline funnel diagrams (`flowchart` / `xychart-beta`).

### Part II — Taxonomy, Real Cost Models & Decision Matrices
- Structural taxonomy of venues, programs, funding sources, channels, or platform lanes.
- **Hidden-cost anatomy** (e.g., drayage/power/travel, fulfillment/shipping, cert/porting, tax withholding, FX fees).
- Breakeven ROI formulas and sensitivity matrices showing expected value under conservative, base, and breakout outcomes.

### Part III — Empirical Effectiveness Audit (What Works vs. Traps)
- Tiered evidence ranking (**Tier S → Tier A → Tier B → Tier F**), calling out cargo-cult busywork and echo-chamber traps.
- Concrete execution SOPs, outreach/negotiation scripts, tooling audits, and genre × tactic fit matrices.
- Regulatory, compliance, and platform-policy guardrails verified to current date.

### Part IV — Deal Structures, Legal/Platform Rules & Worked Unit Economics
- Side-by-side comparison of business models, contracts, pricing tiers, or funding instruments.
- Waterfall math, predatory red-flag checklists, IP retention rules, and platform rulebooks.
- **Worked unit-economics target tables** (e.g., "What it takes to net \$100,000 across 4 models").

### Part V — Empirical Case Studies & Cautionary Postmortems (5-Section Template)
Pair breakout successes with cautionary failures (restructurings, budget ceilings, relaunch rescues, money-pit events). Each case study chapter covers:
1. **Executive Framing** — Why the case matters structurally (beyond survivorship-bias myths).
2. **Primary Case Forensics** — Verified timeline, channel/deal mechanics, budgets, and outcomes (`Disclosed Actual` vs. `Third-Party Estimate`).
3. **Comparative Paired Case / Failure Mode** — Contrasting execution path or cautionary failure.
4. **Side-by-Side Comparison Matrix** — Inputs, leverage points, costs, timing, and risk profile.
5. **Transferable Lessons for Small Teams (1–5 Developers)** — Concrete adopt/avoid takeaways.

### Part VI — Small-Team Execution Playbook, 25-Point Rubric & Master Bibliography
- **Execution Playbook Chapter**: Worked team archetypes & budget tiers (e.g., \$0, \$10K, \$50K), weekly time-budget operating rhythm, multi-month pre-launch to Year-2 roadmap, genre adjustments matrix, launch/crisis runbook, go/no-go gate thresholds, and **ready-to-copy operational templates/checklists**.
- **Synthesis & Bibliography Chapter**: 10–12 Empirical Laws, a **25-Point (100-Point) Readiness Rubric**, and a deduplicated **Master Consolidated & Categorized Bibliography**.

## 3. Recommended `topic.json` Thresholds

| Chapter Type | `min_words` | `min_urls` | `min_images` | Mermaid |
| :--- | :---: | :---: | :---: | :---: |
| Parts I–III (Foundations / Venues / Audits) | 3,400–4,000 | 15–20 | 0–2 | 1–3 |
| Part IV (Contracts / Monetization / Deep Rules) | 3,600–4,200 | 16–22 | 0–2 | 1–3 |
| Part V (Case Studies & Postmortems) | 3,000–3,400 | 14–16 | 2–3 | 1–2 |
| Part VI Playbook (Roadmap & Templates) | 4,600+ | 18+ | 0 | 1–2 |
| Part VI Synthesis & Master Bibliography | 3,000+ | 160+ | 0 | 0–1 |

Set `"stat_labels"` in `topic.json` when overriding default `"surveyed_games"` / `"deep_dive_games"` labels (e.g., `"Benchmarked Campaigns & Venues"`, `"GTM & Postmortem Case Studies"`).

## 4. Formatting & Quality Guardrails

- Mirror top and bottom `[← Topic Index](../README.md) | [← Previous](./XX_prev.md) | [Next →](./XX_next.md)` navigation lines on every chapter.
- Cite inline as `([Source, Year](https://...))`, escape prose currency as `\$`, keep LF line endings, use supported Mermaid syntax without raw HTML, and avoid local absolute paths.
- Harvest and pixel-inspect screenshots with `scripts/fetch_screenshots.py` and record provenance in `screenshots_manifest.json`.
- Cross-link cleanly from `README.md` (General Strategy section) and companion genre monograph READMEs.
