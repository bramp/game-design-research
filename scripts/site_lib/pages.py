"""Topic chapter, landing page, and root catalog page builders."""

from __future__ import annotations

import html
import json
import math
import shutil
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from tracks_loader import load_tracks_data

from .layout import REPO_URL, build_sidebar, build_toc, page_shell
from .markdown import INLINE_MATH_RE, render_markdown, strip_md_to_plain, strip_nav_bars
from .media import resolve_topic_media
from .seo import (
    SITE_BASE_URL,
    SITE_NAME,
    build_article_ld,
    build_book_ld,
    build_website_ld,
    extract_chapter_description,
    max_lastmod,
)
from .tools import build_scorecard_page, build_track_editor_page, build_tracks_atlas_page

MOSAIC_LABELS = {
    "indie-marketing-publishing": "Publishing Playbook",
    "point-and-click": "Point & Click",
    "squad-tactics-shmup": "Squad Tactics",
    "top-down-racing": "Top-Down Racing",
    "deduction-and-metroidbrainias": "Deduction & Mystery",
    "turn-based-tactics": "Turn-Based Tactics",
}


@dataclass
class TopicBuildResult:
    pages_written: int
    chapter_count: int
    shot_count: int
    category: str
    card_html: str
    mosaic_candidate: tuple[str, dict] | None
    global_search_docs: list[dict]
    page_lastmods: dict[str, str]
    source_paths: list[Path]


def _copy_topic_books(
    books_dir: Path | None,
    slug: str,
    meta: dict,
    books_manifest: dict[str, dict],
    t_out: Path,
) -> dict:
    book_dl: dict = {}
    if books_dir and (books_dir / slug).exists():
        bm_entry = books_manifest.get(slug, {})
        stem = meta.get("output_stem") or (
            Path(meta["compiled_filename"]).stem if meta.get("compiled_filename") else slug.replace("-", "_")
        )
        pdf_name = bm_entry.get("pdf_filename") or f"{stem}.pdf"
        epub_name = bm_entry.get("epub_filename") or f"{stem}.epub"
        pdf_src = books_dir / slug / pdf_name
        epub_src = books_dir / slug / epub_name
        if pdf_src.exists():
            shutil.copy2(pdf_src, t_out / pdf_name)
            book_dl["pdf_filename"] = pdf_name
            book_dl["pdf_bytes"] = pdf_src.stat().st_size
            book_dl["pdf_pages"] = bm_entry.get("pdf_pages")
        if epub_src.exists():
            shutil.copy2(epub_src, t_out / epub_name)
            book_dl["epub_filename"] = epub_name
            book_dl["epub_bytes"] = epub_src.stat().st_size
    return book_dl


def build_topic_pages(
    td: Path,
    meta: dict,
    out_dir: Path,
    *,
    topic_slugs: set[str],
    has_publishing_playbook: bool,
    books_dir: Path | None,
    books_manifest: dict[str, dict],
    git_lastmods: dict[str, datetime],
    repo_root: Path,
) -> TopicBuildResult:
    """Build all chapter pages, interactive tools, landing page, and catalog card for one topic."""
    slug = td.name
    t_out = out_dir / slug
    ch_out = t_out / "chapters"
    ch_out.mkdir(parents=True, exist_ok=True)
    has_tracks = slug == "top-down-racing" and ((td / "tracks").is_dir() or (td / "tracks_data.json").exists())

    # Copy screenshots, manifest, and bespoke cover
    shots_src = td / "screenshots"
    shot_count = 0
    if shots_src.exists():
        shutil.copytree(shots_src, t_out / "screenshots")
        shot_count = sum(1 for f in shots_src.iterdir() if f.is_file())
    manifest_src = td / "screenshots_manifest.json"
    if manifest_src.exists():
        shutil.copy2(manifest_src, t_out / "screenshots_manifest.json")
    cover_src = td / "cover.jpg"
    has_cover_jpg = cover_src.exists()
    if has_cover_jpg:
        shutil.copy2(cover_src, t_out / "cover.jpg")

    # Copy built PDF & EPUB editions when --books-dir is supplied
    book_dl = _copy_topic_books(books_dir, slug, meta, books_manifest, t_out)

    chapter_heroes, showcase_shots = resolve_topic_media(td, meta)
    mosaic_candidate = (slug, showcase_shots[0]) if showcase_shots else None

    ordered: list[tuple[str, dict]] = [
        (part["title"], ch) for part in meta["parts"] for ch in part["chapters"]
    ]
    search_docs: list[dict] = []
    global_search_docs: list[dict] = []
    page_lastmods: dict[str, str] = {}
    pages_written = 0
    topic_words = 0
    mermaid_total = 0
    chapter_word_counts: dict[str, int] = {}

    # Render every chapter HTML
    for idx, (part_title, ch) in enumerate(ordered):
        fn = ch["file"]
        stem = Path(fn).stem
        src_md = td / "chapters" / fn
        raw = src_md.read_text(encoding="utf-8").replace("\r\n", "\n")
        wc = len(raw.split())
        topic_words += wc
        chapter_word_counts[fn] = wc
        read_min = max(1, math.ceil(wc / 230))
        needs_mmd = "```mermaid" in raw
        needs_math = (
            ("$$" in raw)
            or (r"\[" in raw)
            or (r"\(" in raw)
            or bool(INLINE_MATH_RE.search(raw))
        )
        if needs_mmd:
            mermaid_total += raw.count("```mermaid")

        html_body, toc_entries, _ = render_markdown(raw, "chapter", topic_slugs, strip_first_h1=True)

        # Search index entry (cap body slice to keep JSON compact & snappy)
        plain = strip_md_to_plain(strip_nav_bars(raw))
        search_docs.append(
            {
                "title": ch["title"],
                "part": part_title,
                "url": f"chapters/{stem}.html",
                "body": plain[:14000],
            }
        )
        global_search_docs.append(
            {
                "title": ch["title"],
                "part": f"{slug} · {part_title}",
                "url": f"{slug}/chapters/{stem}.html",
                "body": plain[:14000],
            }
        )

        hero = chapter_heroes.get(fn)
        if hero:
            hero_fn = html.escape(hero["filename"], quote=True)
            hero_alt = html.escape(hero["alt"], quote=True)
            hero_cap = html.escape(hero["caption"], quote=True)
            hero_game = html.escape(hero["game"])
            hero_media_html = f"""<div class="chapter-hero-media">
        <img src="../screenshots/{hero_fn}" alt="{hero_alt}" class="chapter-hero-img zoomable" fetchpriority="high" width="1920" height="1080" data-caption="{hero_cap}">
        <button type="button" class="hero-frame-btn" data-zoom-hero aria-label="Inspect full screenshot from {html.escape(hero['game'], quote=True)}">
          <span class="hero-frame-tag">Featured Frame</span>
          <span class="hero-frame-game">{hero_game}</span>
          <span aria-hidden="true">⤢</span>
        </button>
      </div>"""
        else:
            hero_media_html = ""

        pager_parts = []
        if idx > 0:
            prev_ch = ordered[idx - 1][1]
            pstem = Path(prev_ch["file"]).stem
            phero = chapter_heroes.get(prev_ch["file"])
            pthumb = (
                f'<img class="pager-thumb" src="../screenshots/{html.escape(phero["filename"], quote=True)}" alt="" loading="lazy" width="192" height="108">'
                if phero
                else '<span class="pager-thumb"></span>'
            )
            pager_parts.append(
                f'<a class="pager-card prev" href="./{pstem}.html">{pthumb}<div class="pager-copy"><div class="pager-label">← Previous</div><div class="pager-title">{html.escape(prev_ch["title"])}</div></div></a>'
            )
        else:
            pager_parts.append("<div></div>")
        if idx < len(ordered) - 1:
            next_ch = ordered[idx + 1][1]
            nstem = Path(next_ch["file"]).stem
            nhero = chapter_heroes.get(next_ch["file"])
            nthumb = (
                f'<img class="pager-thumb" src="../screenshots/{html.escape(nhero["filename"], quote=True)}" alt="" loading="lazy" width="192" height="108">'
                if nhero
                else '<span class="pager-thumb"></span>'
            )
            pager_parts.append(
                f'<a class="pager-card next" href="./{nstem}.html"><div class="pager-copy"><div class="pager-label">Next →</div><div class="pager-title">{html.escape(next_ch["title"])}</div></div>{nthumb}</a>'
            )
        else:
            pager_parts.append("<div></div>")

        main_html = f"""<main class="content-col">
  <article class="article">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../../index.html">Catalog</a><span>/</span>
      <a href="../index.html">{html.escape(meta["slug"])}</a><span>/</span>
      <span>{html.escape(part_title)}</span>
    </nav>
    <header class="chapter-hero">
      {hero_media_html}
      <div class="chapter-hero-body">
        <div class="chapter-kicker">Chapter {idx + 1:02d} of {len(ordered):02d} · {html.escape(part_title)}</div>
        <h1>{html.escape(ch["title"])}</h1>
        <div class="article-meta">
          <span class="meta-chip">{wc:,} words</span>
          <span class="meta-chip">~{read_min} min read</span>
          <a class="meta-chip meta-link" href="{REPO_URL}/blob/main/topics/{html.escape(slug)}/chapters/{html.escape(fn)}" target="_blank" rel="noopener">Source .md ↗</a>
        </div>
      </div>
    </header>
    {html_body}
    <nav class="pager" aria-label="Chapter pagination">{"".join(pager_parts)}</nav>
    <footer class="site-footer">
      <a href="../index.html">{html.escape(meta["title"])}</a> · <a href="../../index.html">Research Catalog</a> · Published via GitHub Pages
    </footer>
  </article>
</main>"""
        sidebar_html = build_sidebar(
            meta,
            fn,
            "../",
            has_publishing_playbook=has_publishing_playbook,
            book_downloads=book_dl,
        )
        toc_html = build_toc(toc_entries)
        layout_cls = "" if toc_entries else "no-toc"
        ch_url = f"{SITE_BASE_URL}{slug}/chapters/{stem}.html"
        topic_url = f"{SITE_BASE_URL}{slug}/"
        ch_lastmod = max_lastmod([src_md], git_lastmods, repo_root)
        if ch_lastmod:
            page_lastmods[ch_url] = ch_lastmod
        ch_desc = extract_chapter_description(raw, fallback=f'{ch["title"]} — {meta["title"]}')
        ch_ld = build_article_ld(
            title=ch["title"],
            description=ch_desc,
            url=ch_url,
            word_count=wc,
            section=part_title,
            book_title=meta["title"],
            book_url=topic_url,
            lastmod=ch_lastmod,
        )
        out_html = page_shell(
            title=f'{ch["title"]} — {meta["title"]}',
            rel_root="../../",
            body_html=main_html,
            description=ch_desc,
            canonical_url=ch_url,
            og_type="article",
            json_ld=ch_ld,
            layout_class=layout_cls,
            sidebar_html=sidebar_html,
            toc_html=toc_html,
            search_index_rel="../search-index.json",
            site_base_rel="../",
            scorecard_href="../scorecard.html" if slug == "point-and-click" else ("../tracks.html" if has_tracks else ""),
            topic_slug=slug,
            tool_label="Track Atlas" if has_tracks else "Scorecard",
            needs_mermaid=needs_mmd,
            needs_math=needs_math,
        )
        (ch_out / f"{stem}.html").write_text(out_html, encoding="utf-8")
        pages_written += 1

    (t_out / "search-index.json").write_text(json.dumps(search_docs, ensure_ascii=False), encoding="utf-8")
    if slug == "point-and-click":
        sc_spec = td / "chapters" / "42_comparative_game_evaluation_scorecard.md"
        sc_lastmod = max_lastmod([sc_spec], git_lastmods, repo_root)
        if sc_lastmod:
            page_lastmods[f"{SITE_BASE_URL}{slug}/scorecard.html"] = sc_lastmod
        build_scorecard_page(
            t_out,
            meta,
            has_publishing_playbook=has_publishing_playbook,
            book_downloads=book_dl,
            lastmod=sc_lastmod,
        )
        pages_written += 1
    elif has_tracks:
        track_sources: list[Path] = []
        track_spec = td / "chapters" / "34_modern_track_layout_atlas_and_ideal_track_blueprint.md"
        if track_spec.exists():
            track_sources.append(track_spec)
        if (td / "tracks").is_dir():
            track_sources.extend(sorted((td / "tracks").glob("*.json")))
            tracks_lastmod = max_lastmod(track_sources, git_lastmods, repo_root)
            if tracks_lastmod:
                page_lastmods[f"{SITE_BASE_URL}{slug}/tracks.html"] = tracks_lastmod
                page_lastmods[f"{SITE_BASE_URL}{slug}/track-editor.html"] = tracks_lastmod
            shutil.copytree(td / "tracks", t_out / "tracks")
            assembled = load_tracks_data(td / "tracks")
            (t_out / "tracks_data.json").write_text(
                json.dumps(assembled, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            build_tracks_atlas_page(
                t_out,
                meta,
                td,
                has_publishing_playbook=has_publishing_playbook,
                book_downloads=book_dl,
                lastmod=tracks_lastmod,
            )
            pages_written += 1
            build_track_editor_page(
                t_out,
                meta,
                td,
                has_publishing_playbook=has_publishing_playbook,
                book_downloads=book_dl,
                lastmod=tracks_lastmod,
            )
            pages_written += 1
        else:
            if (td / "tracks_data.json").exists():
                track_sources.append(td / "tracks_data.json")
            tracks_lastmod = max_lastmod(track_sources, git_lastmods, repo_root)
            if tracks_lastmod:
                page_lastmods[f"{SITE_BASE_URL}{slug}/tracks.html"] = tracks_lastmod
            shutil.copy2(td / "tracks_data.json", t_out / "tracks_data.json")
            build_tracks_atlas_page(
                t_out,
                meta,
                td,
                has_publishing_playbook=has_publishing_playbook,
                book_downloads=book_dl,
                lastmod=tracks_lastmod,
            )
            pages_written += 1

    # Build topic landing page
    first_stem = Path(ordered[0][1]["file"]).stem
    part_sections: list[str] = []
    ch_global_num = 0
    for part in meta["parts"]:
        cards = []
        for ch in part["chapters"]:
            ch_global_num += 1
            stem = Path(ch["file"]).stem
            wc = chapter_word_counts[ch["file"]]
            rm = max(1, math.ceil(wc / 230))
            chero = chapter_heroes.get(ch["file"])
            if chero:
                cm_html = (
                    f'<div class="chapter-card-media">'
                    f'<img src="./screenshots/{html.escape(chero["filename"], quote=True)}" alt="{html.escape(chero["alt"], quote=True)}" loading="lazy" width="640" height="360">'
                    f'<span class="chapter-card-num">#{ch_global_num:02d}</span>'
                    f'<span class="chapter-card-game">{html.escape(chero["game"])}</span>'
                    f'</div>'
                )
            else:
                cm_html = ""
            cards.append(
                f'<a class="chapter-card" href="./chapters/{stem}.html">{cm_html}'
                f'<div class="chapter-card-body"><div class="chapter-card-title">{html.escape(ch["title"])}</div>'
                f'<div class="chapter-card-meta"><span>{wc:,} words</span><span>~{rm} min read</span></div></div></a>'
            )
        pcount = len(part["chapters"])
        punit = "chapter" if pcount == 1 else "chapters"
        part_sections.append(
            f'<h2 class="part-heading"><span>{html.escape(part["title"])}</span><span class="part-count">{pcount} {punit}</span></h2>'
            f'<div class="chapter-grid">{"".join(cards)}</div>'
        )

    pdf_hero_btn = ""
    epub_hero_btn = ""
    if book_dl.get("pdf_filename"):
        pdf_mb = book_dl["pdf_bytes"] / (1024 * 1024)
        pp_lbl = f'{book_dl["pdf_pages"]} pp. · ' if book_dl.get("pdf_pages") else ""
        pdf_hero_btn = (
            f'<a class="btn-secondary btn-dl" href="./{html.escape(book_dl["pdf_filename"], quote=True)}" download>'
            f'↓ PDF ({pp_lbl}{pdf_mb:.1f} MB)</a>'
        )
    if book_dl.get("epub_filename"):
        epub_mb = book_dl["epub_bytes"] / (1024 * 1024)
        epub_hero_btn = (
            f'<a class="btn-secondary" href="./{html.escape(book_dl["epub_filename"], quote=True)}" download>'
            f'↓ EPUB ({epub_mb:.1f} MB)</a>'
        )
    sc_hero_btn = (
        '<a class="btn-secondary" href="./scorecard.html">Interactive 100-Pt Scorecard</a>'
        if slug == "point-and-click"
        else (
            '<a class="btn-secondary" href="./tracks.html">Interactive F1 Track Atlas</a>'
            '<a class="btn-secondary" href="./track-editor.html">Spline Editor</a>'
            if has_tracks
            else ""
        )
    )
    stat_labels = meta.get("stat_labels", {})
    lbl_surveyed = html.escape(stat_labels.get("surveyed_games", "Surveyed Games"))
    lbl_deep = html.escape(stat_labels.get("deep_dive_games", "Full Case Studies"))
    cat_label_text = meta.get("category_label") or ("General Playbook" if meta.get("category") == "general" else "Genre Monograph")
    cat_badge_html = f'<div class="cat-badge">{html.escape(cat_label_text)}</div>'

    lead_shot = showcase_shots[0] if showcase_shots else None
    strip_shots = showcase_shots[1:4] if len(showcase_shots) > 1 else []
    lead_bg_html = (
        f'<img class="topic-hero-bg zoomable" src="./screenshots/{html.escape(lead_shot["filename"], quote=True)}" alt="{html.escape(lead_shot["alt"], quote=True)}" data-caption="{html.escape(lead_shot["caption"], quote=True)}" fetchpriority="high" width="1920" height="1080">'
        if lead_shot
        else ""
    )
    hero_cover_html = (
        f'<div class="topic-hero-cover">'
        f'<img class="book-cover-3d zoomable" src="./cover.jpg" alt="Book cover for {html.escape(meta["title"], quote=True)}" data-caption="{html.escape(meta["title"], quote=True)} — Self-Published Edition Cover" width="350" height="500">'
        f'</div>'
        if has_cover_jpg
        else ""
    )
    strip_html = ""
    if strip_shots:
        strip_items = "".join(
            f'<div class="hero-strip-item">'
            f'<img class="zoomable" src="./screenshots/{html.escape(s["filename"], quote=True)}" alt="{html.escape(s["alt"], quote=True)}" data-caption="{html.escape(s["caption"], quote=True)}" loading="lazy" width="640" height="360">'
            f'<span class="hero-strip-cap">{html.escape(s["game"])}</span>'
            f'</div>'
            for s in strip_shots
        )
        strip_html = f'<div class="hero-strip">{strip_items}</div>'

    copy_html = f"""<div class="topic-hero-copy">
          <div>
            {cat_badge_html}
            <span class="topic-hero-meta">{html.escape(meta.get("coverage_window", ""))}</span>
          </div>
          <h1>{html.escape(meta["title"])}</h1>
          <p class="lead">{html.escape(meta.get("subtitle", ""))}</p>
          <div class="hero-actions">
            <a class="btn-primary" href="./chapters/{first_stem}.html">Start Reading →</a>
            {pdf_hero_btn}
            {epub_hero_btn}
            {sc_hero_btn}
          </div>
        </div>"""
    stage_content = (
        f'<div class="topic-hero-inner">{copy_html}{hero_cover_html}</div>'
        if has_cover_jpg
        else copy_html
    )

    topic_main = f"""<main class="content-col">
  <div class="topic-landing">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../index.html">Catalog</a><span>/</span><span>{html.escape(slug)}</span></nav>
    <section class="topic-hero">
      <div class="topic-hero-stage">
        {lead_bg_html}
        <div class="topic-hero-scrim" aria-hidden="true"></div>
        {stage_content}
      </div>
      {strip_html}
    </section>
    <div class="stats-grid">
      <div class="stat-card"><div class="stat-val">{len(ordered)}</div><div class="stat-lbl">Chapters</div></div>
      <div class="stat-card"><div class="stat-val">{topic_words:,}</div><div class="stat-lbl">Words (~{topic_words // 300:,} pp.)</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("surveyed_games", "—")}</div><div class="stat-lbl">{lbl_surveyed}</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("deep_dive_games", "—")}</div><div class="stat-lbl">{lbl_deep}</div></div>
      <div class="stat-card"><div class="stat-val">{shot_count}</div><div class="stat-lbl">Game Captures</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("unique_sources", "—")}</div><div class="stat-lbl">Cited Sources</div></div>
    </div>
    {"".join(part_sections)}
    <footer class="site-footer">
      Coverage: {html.escape(meta.get("coverage_window", ""))} · Compiled {html.escape(meta.get("compiled_date", ""))} · {mermaid_total} Mermaid diagrams · <a href="{REPO_URL}" target="_blank" rel="noopener">View Source Repository</a>
    </footer>
  </div>
</main>"""
    t_sidebar = build_sidebar(
        meta,
        None,
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_dl,
    )
    topic_url = f"{SITE_BASE_URL}{slug}/"
    topic_source_paths = [td / "topic.json"] + [td / "chapters" / ch["file"] for _, ch in ordered]
    if (td / "README.md").exists():
        topic_source_paths.append(td / "README.md")
    if has_cover_jpg:
        topic_source_paths.append(cover_src)
    if has_tracks:
        if (td / "tracks").is_dir():
            topic_source_paths.extend(sorted((td / "tracks").glob("*.json")))
        elif (td / "tracks_data.json").exists():
            topic_source_paths.append(td / "tracks_data.json")
    topic_lastmod = max_lastmod(topic_source_paths, git_lastmods, repo_root)
    if topic_lastmod:
        page_lastmods[topic_url] = topic_lastmod
    topic_desc = meta.get("subtitle") or f'{meta["title"]} — {len(ordered)}-chapter research monograph.'
    book_ld = build_book_ld(
        title=meta["title"],
        description=topic_desc,
        url=topic_url,
        compiled_date=meta.get("compiled_date"),
        lastmod=topic_lastmod,
        image_url=f"{topic_url}cover.jpg" if has_cover_jpg else None,
    )
    (t_out / "index.html").write_text(
        page_shell(
            title=meta["title"],
            rel_root="../",
            body_html=topic_main,
            description=topic_desc,
            canonical_url=topic_url,
            og_type="book",
            json_ld=book_ld,
            layout_class="no-toc",
            sidebar_html=t_sidebar,
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./scorecard.html" if slug == "point-and-click" else ("./tracks.html" if has_tracks else ""),
            topic_slug=slug,
            tool_label="Track Atlas" if has_tracks else "Scorecard",
        ),
        encoding="utf-8",
    )
    pages_written += 1

    sc_card_btn = (
        f'<a class="btn-secondary" href="./{html.escape(slug)}/scorecard.html">Interactive Scorecard</a>'
        if slug == "point-and-click"
        else (
            f'<a class="btn-secondary" href="./{html.escape(slug)}/tracks.html">F1 Track Atlas</a>'
            f'<a class="btn-secondary" href="./{html.escape(slug)}/track-editor.html">Spline Editor</a>'
            if has_tracks
            else ""
        )
    )
    pdf_card_btn = ""
    epub_card_btn = ""
    if book_dl.get("pdf_filename"):
        pp_short = f' ({book_dl["pdf_pages"]}p)' if book_dl.get("pdf_pages") else ""
        pdf_card_btn = (
            f'<a class="btn-secondary btn-dl" href="./{html.escape(slug)}/{html.escape(book_dl["pdf_filename"], quote=True)}" download>'
            f'↓ PDF{pp_short}</a>'
        )
    if book_dl.get("epub_filename"):
        epub_card_btn = (
            f'<a class="btn-secondary" href="./{html.escape(slug)}/{html.escape(book_dl["epub_filename"], quote=True)}" download>'
            f'↓ EPUB</a>'
        )
    card_media_html = ""
    if has_cover_jpg and showcase_shots:
        mini = "".join(
            f'<img src="./{html.escape(slug)}/screenshots/{html.escape(s["filename"], quote=True)}" alt="{html.escape(s["alt"], quote=True)}" loading="lazy" width="320" height="180">'
            for s in showcase_shots[:3]
        )
        card_media_html = (
            f'<div class="topic-card-media has-book-cover">'
            f'<a class="topic-card-book" href="./{html.escape(slug)}/index.html" aria-label="Open {html.escape(meta["title"], quote=True)}">'
            f'<img src="./{html.escape(slug)}/cover.jpg" alt="Book cover for {html.escape(meta["title"], quote=True)}" loading="lazy" width="280" height="400">'
            f'</a>'
            f'<div class="topic-card-strip">{mini}</div>'
            f'</div>'
        )
    elif showcase_shots:
        cover = showcase_shots[0]
        mini = "".join(
            f'<img src="./{html.escape(slug)}/screenshots/{html.escape(s["filename"], quote=True)}" alt="{html.escape(s["alt"], quote=True)}" loading="lazy" width="320" height="180">'
            for s in showcase_shots[1:4]
        )
        card_media_html = (
            f'<div class="topic-card-media">'
            f'<a class="topic-card-cover" href="./{html.escape(slug)}/index.html" aria-label="Open {html.escape(meta["title"], quote=True)}">'
            f'<img src="./{html.escape(slug)}/screenshots/{html.escape(cover["filename"], quote=True)}" alt="{html.escape(cover["alt"], quote=True)}" loading="lazy" width="640" height="360">'
            f'</a>'
            f'<div class="topic-card-strip">{mini}</div>'
            f'</div>'
        )

    card_html = f"""<section class="topic-card" data-topic="{html.escape(slug, quote=True)}">
  {card_media_html}
  <div class="topic-card-body">
    <div>{cat_badge_html}</div>
    <h2><a href="./{html.escape(slug)}/index.html">{html.escape(meta["title"])}</a></h2>
    <p class="topic-card-desc">{html.escape(meta.get("subtitle", ""))}</p>
    <div class="article-meta">
      <span class="meta-chip">{html.escape(meta.get("coverage_window", ""))}</span>
      <span class="meta-chip">{len(ordered)} chapters</span>
      <span class="meta-chip">{topic_words:,} words</span>
      <span class="meta-chip">{shot_count} captures</span>
      <span class="meta-chip">{meta.get("unique_sources", 0)} sources</span>
    </div>
    <div class="hero-actions">
      <a class="btn-primary" href="./{html.escape(slug)}/index.html">Browse Book →</a>
      {pdf_card_btn}
      {epub_card_btn}
      {sc_card_btn}
      <a class="btn-secondary" href="./{html.escape(slug)}/chapters/{first_stem}.html">Ch. 1</a>
    </div>
  </div>
</section>"""

    return TopicBuildResult(
        pages_written=pages_written,
        chapter_count=len(ordered),
        shot_count=shot_count,
        category=meta.get("category", "genre"),
        card_html=card_html,
        mosaic_candidate=mosaic_candidate,
        global_search_docs=global_search_docs,
        page_lastmods=page_lastmods,
        source_paths=topic_source_paths,
    )


def build_catalog_page(
    out_dir: Path,
    *,
    repo_root: Path,
    topic_dirs: list[Path],
    metas: dict[str, dict],
    topic_slugs: set[str],
    has_publishing_playbook: bool,
    general_cards: list[str],
    genre_cards: list[str],
    mosaic_candidates: list[tuple[str, dict]],
    total_chapters_all: int,
    total_shots_all: int,
    all_root_source_paths: list[Path],
    git_lastmods: dict[str, datetime],
    page_lastmods: dict[str, str],
) -> None:
    """Build the root catalog index.html and record its lastmod in page_lastmods."""
    root_readme_html = ""
    root_readme = repo_root / "README.md"
    if root_readme.exists():
        rm_txt = root_readme.read_text(encoding="utf-8")
        if "## Methodology" in rm_txt:
            meth = rm_txt.split("## Methodology", 1)[1].split("## ", 1)[0]
            root_readme_html, _, _ = render_markdown(
                "## Research Methodology\n\n" + meth, "root", topic_slugs, strip_first_h1=False
            )

    catalog_sections: list[str] = []
    if general_cards:
        catalog_sections.append(
            '<h2 class="section-title">General Strategy &amp; Publishing Playbooks</h2>'
            '<p class="cat-lead">Cross-genre commercial strategy, global convention &amp; showcase ROI, '
            "publisher contract economics, and small-team go-to-market execution applicable across all game genres.</p>"
            + "".join(general_cards)
        )
    if genre_cards:
        catalog_sections.append(
            '<h2 class="section-title" id="genre-monographs">Genre Design &amp; Review Monographs</h2>'
            '<p class="cat-lead">Deep historical lineages, mechanical taxonomies, walkthrough-grounded '
            "case studies, and genre-specific product strategy.</p>"
            + "".join(genre_cards)
        )

    mosaic_tiles_html = ""
    if mosaic_candidates:
        tiles = []
        for mi, (mslug, mshot) in enumerate(mosaic_candidates[:4]):
            mlabel = html.escape(MOSAIC_LABELS.get(mslug, mslug.replace("-", " ").title()))
            fp_attr = ' fetchpriority="high"' if mi == 0 else ""
            tiles.append(
                f'<a class="mosaic-tile" href="./{html.escape(mslug)}/index.html">'
                f'<img src="./{html.escape(mslug)}/screenshots/{html.escape(mshot["filename"], quote=True)}" alt="{html.escape(mshot["alt"], quote=True)}"{fp_attr} width="640" height="400">'
                f'<span class="mosaic-label">{mlabel}</span>'
                f'</a>'
            )
        mosaic_tiles_html = f'<div class="catalog-mosaic">{"".join(tiles)}</div>'

    primary_hero_btn = (
        '<a class="btn-primary" href="./indie-marketing-publishing/index.html">Indie Publishing Playbook →</a>'
        '<a class="btn-secondary" href="#genre-monographs">Explore Genre Books</a>'
        if has_publishing_playbook
        else f'<a class="btn-primary" href="./{html.escape(topic_dirs[0].name)}/index.html">Explore Published Monograph →</a>'
    )

    root_body = f"""<main>
  <section class="catalog-hero">
    <div>
      <h1>Video Game Design Research</h1>
      <p class="lead">Illustrated, source-cited monographs dissecting half a century of game craft — historical lineages, walkthrough-grounded case studies, mechanical taxonomies, tooling pipelines, and indie publishing strategy.</p>
      <div class="catalog-kpis">
        <div><span class="catalog-kpi-val">{len(topic_dirs)}</span><span class="catalog-kpi-lbl">Monographs</span></div>
        <div><span class="catalog-kpi-val">{total_chapters_all}</span><span class="catalog-kpi-lbl">Chapters</span></div>
        <div><span class="catalog-kpi-val">{total_shots_all}</span><span class="catalog-kpi-lbl">Game Captures</span></div>
      </div>
      <div class="hero-actions">
        {primary_hero_btn}
        <a class="btn-secondary" href="./point-and-click/scorecard.html">100-Pt Scorecard</a>
        <a class="btn-secondary" href="./top-down-racing/tracks.html">F1 Track Atlas</a>
      </div>
    </div>
    {mosaic_tiles_html}
  </section>
  {"".join(catalog_sections)}
  <div class="article" style="max-width:none; margin-top:34px;">{root_readme_html}</div>
  <footer class="site-footer">
    Multi-topic research catalog · Built with pure Python 3 &amp; deployed keyless via GitHub Pages · <a href="{REPO_URL}" target="_blank" rel="noopener">bramp/game-design-research</a>
  </footer>
</main>"""
    root_desc = (
        "Illustrated, source-cited monographs on game design history, walkthrough-grounded "
        "case studies, mechanical taxonomies, tooling pipelines, and indie publishing strategy."
    )
    root_lastmod = max_lastmod(all_root_source_paths, git_lastmods, repo_root)
    if root_lastmod:
        page_lastmods[SITE_BASE_URL] = root_lastmod
    root_ld = build_website_ld(
        description=root_desc,
        books=[{"name": metas[td.name]["title"], "url": f"{SITE_BASE_URL}{td.name}/"} for td in topic_dirs],
        lastmod=root_lastmod,
    )
    (out_dir / "index.html").write_text(
        page_shell(
            title=SITE_NAME,
            rel_root="./",
            body_html=root_body,
            description=root_desc,
            canonical_url=SITE_BASE_URL,
            og_type="website",
            json_ld=root_ld,
            layout_class="catalog",
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./point-and-click/scorecard.html",
            topic_slug="catalog",
        ),
        encoding="utf-8",
    )
