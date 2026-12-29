# Canonical Prompt Template — Adding a New Chapter, Case Study, or Interactive Tool

Use this prompt and SOP whenever expanding an existing monograph (e.g., items in [TODO.md](../TODO.md)) so new chapters match the tone, structure, citation rigor, and compilation conventions of the existing book.

## 1. Reusable Prompt Block

```markdown
Add a new {{CHAPTER_TYPE}} ("{{CHAPTER_TITLE}}") to `topics/{{TOPIC_SLUG}}/`.

Before writing:
1. Read `topics/{{TOPIC_SLUG}}/PROMPT.md` and `topics/{{TOPIC_SLUG}}/topic.json`.
2. Read 1–2 adjacent chapters in `topics/{{TOPIC_SLUG}}/chapters/` to match voice,
   section numbering, citation density, Mermaid style, and breadcrumb format.
3. Re-read primary sources, postmortems, walkthroughs, official docs, and market data;
   label commercial figures as `Disclosed Actual`, `Third-Party Estimate`, or `Illustrative Model`.

Target placement & specs:
- Part / position: {{TARGET_PART_AND_POSITION}}
- File: `topics/{{TOPIC_SLUG}}/chapters/{{CHAPTER_FILENAME}}`
- Thresholds: `min_words`: {{MIN_WORDS}}, `min_urls`: {{MIN_URLS}}, `min_images`: {{MIN_IMAGES}}
- Interactive companion (if applicable): {{OPTIONAL_HTML_TOOL_NOTES}}

After writing:
- Update adjacent chapters' `Previous`/`Next` breadcrumb bars (and renumber downstream files only if inserting before Part V Synthesis).
- Register in `topic.json`, merge new unique URLs into the Master Consolidated Bibliography, and update `README.md` metrics/index (plus root `README.md` summary row).
- Run `make validate`, `make audit`, and `make site` (or `make -j site-full` to rebuild PDF/EPUB books too).
```

## 2. Step-by-Step Insertion SOP

1. **Ground Context First**
   - Inspect `topics/<slug>/PROMPT.md`, `topics/<slug>/topic.json`, and 1–2 neighboring chapters.
   - Check whether the addition belongs **inside** Part III (new case study), Part IV (new thematic/engineering/commercial chapter), or Part VI (execution playbook), and whether it shifts the numbered filename of the final Synthesis & Master Bibliography chapter.
   - If renaming downstream files (matching prior expansions such as commit `7923f16` or `84a5052`), use `git mv` and update every sibling chapter cross-link, `topic.json`, and `README.md` reference.

2. **Harvest & Inspect Screenshots (When `min_images > 0`)**
   - Fetch verified local files via `scripts/fetch_screenshots.py --topic <slug> --config <games.json>`.
   - Visually inspect every screenshot prior to captioning; note explicitly when depicting a remaster, collection, remake, or later port.
   - Verify provenance URLs are recorded in `topics/<slug>/screenshots_manifest.json` and each file is `>= 10 KB`.

3. **Draft the Chapter**
   - Include identical top and bottom navigation links:
     ```markdown
     [← Topic Index](../README.md) | [← Previous](./XX_prev.md) | [Next →](./XX_next.md)
     ```
   - Cite factual claims inline as `([Source, Year](https://...))` and list every source in `## References` (or `## 11. References & Primary Sources` for genre case studies).
   - For **genre case studies**, follow the 11-section anatomy in [genre_monograph.md](./genre_monograph.md).
   - For **general playbook chapters**, follow the evidence-tagging, unit-economics, and copyable-template style in [general_playbook.md](./general_playbook.md).
   - Escape prose currency dollar signs as `\$`, use LF line endings, keep Mermaid syntax supported without raw HTML, and avoid local absolute paths.

4. **Update Metadata, Bibliography & Catalogs**
   - Register the chapter object (`file`, `title`, `min_words`, `min_urls`, `min_images`) in `topics/<slug>/topic.json`, updating `compiled_date`, `unique_sources`, and `surveyed_games`/`deep_dive_games` as appropriate.
   - Append deduplicated new source URLs into the topic's final Master Consolidated Bibliography chapter.
   - Update `topics/<slug>/README.md` (abstract if scope widened, quantitative corpus table, browsable chapter index) and the monograph's row in root [README.md](../README.md).
   - If adding an **interactive web companion** (e.g., `scorecard.html` or a business calculator), wire its generation and navigation links into `scripts/build_site.py` and verify output inside `_site/`.

5. **Validate & Verify**
   ```bash
   make validate
   make audit
   make site          # or: make -j site-full (rebuilds changed PDF/EPUB books + site)
   ```
   Confirm zero validation errors, every chapter passing `audit_topic.py` thresholds, and clean static-site verification.
