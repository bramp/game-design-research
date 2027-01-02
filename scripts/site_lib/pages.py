"""Topic chapter, landing page, and root catalog page builders (Jinja2-backed)."""

from __future__ import annotations

import json
import math
import shutil
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from tracks_loader import load_tracks_data

from .layout import REPO_URL, build_sidebar_context, render_page
from .markdown import (
    INLINE_MATH_RE,
    render_markdown,
    rewrite_markdown_links,
    strip_md_to_plain,
    strip_nav_bars,
)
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
    "educational-games": "Educational Games",
}


@dataclass
class TopicBuildResult:
    pages_written: int
    chapter_count: int
    shot_count: int
    category: str
    card: dict[str, Any]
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


def _pager_entry(ch: dict, chapter_heroes: dict[str, dict]) -> dict[str, str | None]:
    hero = chapter_heroes.get(ch["file"])
    return {
        "stem": Path(ch["file"]).stem,
        "title": ch["title"],
        "hero_filename": hero["filename"] if hero else None,
    }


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
    """Build all chapter pages, interactive tools, landing page, and catalog card data for one topic."""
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

        sidebar = build_sidebar_context(
            meta,
            fn,
            "../",
            has_publishing_playbook=has_publishing_playbook,
            book_downloads=book_dl,
        )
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
        out_html = render_page(
            "chapter.html",
            title=f'{ch["title"]} — {meta["title"]}',
            rel_root="../../",
            description=ch_desc,
            canonical_url=ch_url,
            og_type="article",
            json_ld=ch_ld,
            layout_class=layout_cls,
            sidebar=sidebar,
            toc_entries=toc_entries,
            search_index_rel="../search-index.json",
            site_base_rel="../",
            scorecard_href="../scorecard.html" if slug == "point-and-click" else ("../tracks.html" if has_tracks else ""),
            topic_slug=slug,
            tool_label="Track Atlas" if has_tracks else "Scorecard",
            needs_mermaid=needs_mmd,
            needs_math=needs_math,
            markdown_href=f"{stem}.md",
            book_title=meta["title"],
            part_title=part_title,
            chapter_num=idx + 1,
            total_chapters=len(ordered),
            chapter_title=ch["title"],
            chapter_filename=fn,
            chapter_stem=stem,
            word_count=wc,
            read_min=read_min,
            hero=chapter_heroes.get(fn),
            html_body=html_body,
            prev_chapter=_pager_entry(ordered[idx - 1][1], chapter_heroes) if idx > 0 else None,
            next_chapter=_pager_entry(ordered[idx + 1][1], chapter_heroes) if idx < len(ordered) - 1 else None,
        )
        (ch_out / f"{stem}.html").write_text(out_html, encoding="utf-8")
        (ch_out / f"{stem}.md").write_text(
            rewrite_markdown_links(raw, "chapter", topic_slugs, repo_url=REPO_URL, topic_slug=slug),
            encoding="utf-8",
        )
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
    part_sections: list[dict[str, Any]] = []
    ch_global_num = 0
    for part in meta["parts"]:
        cards: list[dict[str, Any]] = []
        for ch in part["chapters"]:
            ch_global_num += 1
            wc = chapter_word_counts[ch["file"]]
            cards.append(
                {
                    "num": ch_global_num,
                    "stem": Path(ch["file"]).stem,
                    "title": ch["title"],
                    "word_count": wc,
                    "read_min": max(1, math.ceil(wc / 230)),
                    "hero": chapter_heroes.get(ch["file"]),
                }
            )
        part_sections.append(
            {
                "title": part["title"],
                "count": len(part["chapters"]),
                "cards": cards,
            }
        )

    stat_labels = meta.get("stat_labels", {})
    cat_label_text = meta.get("category_label") or (
        "General Playbook" if meta.get("category") == "general" else "Genre Monograph"
    )
    lead_shot = showcase_shots[0] if showcase_shots else None
    strip_shots = showcase_shots[1:4] if len(showcase_shots) > 1 else []

    t_sidebar = build_sidebar_context(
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
    topic_readme = td / "README.md"
    topic_md_href = "index.md" if topic_readme.exists() else ""
    if topic_readme.exists():
        (t_out / "index.md").write_text(
            rewrite_markdown_links(
                topic_readme.read_text(encoding="utf-8"),
                "topic",
                topic_slugs,
                repo_url=REPO_URL,
                topic_slug=slug,
            ),
            encoding="utf-8",
        )
    (t_out / "index.html").write_text(
        render_page(
            "topic.html",
            title=meta["title"],
            rel_root="../",
            description=topic_desc,
            canonical_url=topic_url,
            og_type="book",
            json_ld=book_ld,
            layout_class="no-toc",
            sidebar=t_sidebar,
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./scorecard.html" if slug == "point-and-click" else ("./tracks.html" if has_tracks else ""),
            topic_slug=slug,
            tool_label="Track Atlas" if has_tracks else "Scorecard",
            markdown_href=topic_md_href,
            subtitle=meta.get("subtitle", ""),
            category_label=cat_label_text,
            coverage_window=meta.get("coverage_window", ""),
            compiled_date=meta.get("compiled_date", ""),
            first_stem=first_stem,
            book_downloads=book_dl,
            has_tracks=has_tracks,
            has_cover_jpg=has_cover_jpg,
            lead_shot=lead_shot,
            strip_shots=strip_shots,
            chapter_count=len(ordered),
            topic_words=topic_words,
            surveyed_games=meta.get("surveyed_games", "—"),
            label_surveyed=stat_labels.get("surveyed_games", "Surveyed Games"),
            deep_dive_games=meta.get("deep_dive_games", "—"),
            label_deep=stat_labels.get("deep_dive_games", "Full Case Studies"),
            shot_count=shot_count,
            unique_sources=meta.get("unique_sources", "—"),
            mermaid_total=mermaid_total,
            part_sections=part_sections,
        ),
        encoding="utf-8",
    )
    pages_written += 1

    card = {
        "slug": slug,
        "title": meta["title"],
        "subtitle": meta.get("subtitle", ""),
        "category_label": cat_label_text,
        "coverage_window": meta.get("coverage_window", ""),
        "chapter_count": len(ordered),
        "topic_words": topic_words,
        "shot_count": shot_count,
        "unique_sources": meta.get("unique_sources", 0),
        "first_stem": first_stem,
        "has_cover_jpg": has_cover_jpg,
        "showcase_shots": showcase_shots,
        "book_downloads": book_dl,
        "has_tracks": has_tracks,
    }

    return TopicBuildResult(
        pages_written=pages_written,
        chapter_count=len(ordered),
        shot_count=shot_count,
        category=meta.get("category", "genre"),
        card=card,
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
    general_cards: list[dict[str, Any]],
    genre_cards: list[dict[str, Any]],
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
    root_md_href = "index.md" if root_readme.exists() else ""
    if root_readme.exists():
        rm_txt = root_readme.read_text(encoding="utf-8")
        (out_dir / "index.md").write_text(
            rewrite_markdown_links(rm_txt, "root", topic_slugs, repo_url=REPO_URL),
            encoding="utf-8",
        )
        if "## Methodology" in rm_txt:
            meth = rm_txt.split("## Methodology", 1)[1].split("## ", 1)[0]
            root_readme_html, _, _ = render_markdown(
                "## Research Methodology\n\n" + meth, "root", topic_slugs, strip_first_h1=False
            )

    mosaic_tiles = [
        {
            "slug": mslug,
            "filename": mshot["filename"],
            "alt": mshot["alt"],
            "label": MOSAIC_LABELS.get(mslug, mslug.replace("-", " ").title()),
        }
        for mslug, mshot in mosaic_candidates[:4]
    ]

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
        render_page(
            "catalog.html",
            title=SITE_NAME,
            rel_root="./",
            description=root_desc,
            canonical_url=SITE_BASE_URL,
            og_type="website",
            json_ld=root_ld,
            layout_class="catalog",
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./point-and-click/scorecard.html",
            topic_slug="catalog",
            markdown_href=root_md_href,
            topic_count=len(topic_dirs),
            total_chapters_all=total_chapters_all,
            total_shots_all=total_shots_all,
            has_publishing_playbook=has_publishing_playbook,
            first_topic_slug=topic_dirs[0].name,
            mosaic_tiles=mosaic_tiles,
            general_cards=general_cards,
            genre_cards=genre_cards,
            root_readme_html=root_readme_html,
        ),
        encoding="utf-8",
    )
