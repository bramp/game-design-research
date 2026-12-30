#!/usr/bin/env python3
"""Zero-dependency static book-site generator for GitHub Pages (pure Python 3.12 stdlib).

Reads every topics/<slug>/topic.json manifest dynamically and outputs a polished,
multi-topic, searchable scholarly documentation site with Mermaid v11 diagrams,
KaTeX v0.16 math, responsive tables, click-to-zoom screenshot lightbox, sticky
section TOC, reading progress bar, and light/dark themes.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"

if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

from site_lib.layout import TEMPLATES_DIR  # noqa: E402
from site_lib.pages import build_catalog_page, build_topic_pages  # noqa: E402
from site_lib.seo import load_git_lastmods  # noqa: E402
from site_lib.sitemap import write_sitemap  # noqa: E402
from site_lib.verify import verify_site  # noqa: E402


def build_site(out_dir: Path, books_dir: Path | None = None) -> int:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    assets_dir = out_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(TEMPLATES_DIR / "style.css", assets_dir / "style.css")
    shutil.copy2(TEMPLATES_DIR / "app.js", assets_dir / "app.js")

    books_manifest: dict[str, dict] = {}
    if books_dir and (books_dir / "manifest.json").exists():
        try:
            bm_src = books_dir / "manifest.json"
            bm = json.loads(bm_src.read_text(encoding="utf-8"))
            books_manifest = bm.get("books", {})
            shutil.copy2(bm_src, out_dir / "books-manifest.json")
        except (json.JSONDecodeError, OSError):
            books_manifest = {}

    topic_dirs = sorted(p for p in TOPICS_DIR.iterdir() if p.is_dir() and (p / "topic.json").exists())
    if not topic_dirs:
        print("ERROR: no topics found under topics/", file=sys.stderr)
        return 1

    topic_slugs = {td.name for td in topic_dirs}
    metas = {td.name: json.loads((td / "topic.json").read_text(encoding="utf-8")) for td in topic_dirs}

    has_publishing_playbook = "indie-marketing-publishing" in topic_slugs
    general_cards: list[str] = []
    genre_cards: list[str] = []
    mosaic_candidates: list[tuple[str, dict]] = []
    global_search_docs: list[dict] = []
    total_pages = 0
    total_chapters_all = 0
    total_shots_all = 0
    git_lastmods = load_git_lastmods(REPO_ROOT)
    page_lastmods: dict[str, str] = {}
    all_root_source_paths: list[Path] = []
    if (REPO_ROOT / "README.md").exists():
        all_root_source_paths.append(REPO_ROOT / "README.md")

    for td in topic_dirs:
        res = build_topic_pages(
            td,
            metas[td.name],
            out_dir,
            topic_slugs=topic_slugs,
            has_publishing_playbook=has_publishing_playbook,
            books_dir=books_dir,
            books_manifest=books_manifest,
            git_lastmods=git_lastmods,
            repo_root=REPO_ROOT,
        )
        total_pages += res.pages_written
        total_chapters_all += res.chapter_count
        total_shots_all += res.shot_count
        global_search_docs.extend(res.global_search_docs)
        page_lastmods.update(res.page_lastmods)
        all_root_source_paths.extend(res.source_paths)
        if res.mosaic_candidate is not None:
            mosaic_candidates.append(res.mosaic_candidate)
        if res.category == "general":
            general_cards.append(res.card_html)
        else:
            genre_cards.append(res.card_html)

    # Combined global search index across all monographs
    (out_dir / "search-index.json").write_text(
        json.dumps(global_search_docs, ensure_ascii=False), encoding="utf-8"
    )

    # Root catalog index.html
    build_catalog_page(
        out_dir,
        repo_root=REPO_ROOT,
        topic_dirs=topic_dirs,
        metas=metas,
        topic_slugs=topic_slugs,
        has_publishing_playbook=has_publishing_playbook,
        general_cards=general_cards,
        genre_cards=genre_cards,
        mosaic_candidates=mosaic_candidates,
        total_chapters_all=total_chapters_all,
        total_shots_all=total_shots_all,
        all_root_source_paths=all_root_source_paths,
        git_lastmods=git_lastmods,
        page_lastmods=page_lastmods,
    )
    total_pages += 1
    sitemap_count = write_sitemap(out_dir, page_lastmods=page_lastmods)
    print(
        f"BUILT SITE -> {out_dir} ({total_pages} HTML pages across {len(topic_dirs)} topic(s); sitemap.xml with {sitemap_count} URLs)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="_site", help="Output directory (default: _site).")
    parser.add_argument("--books-dir", default=None, help="Optional directory containing built PDF/EPUB editions and manifest.json.")
    parser.add_argument("--verify", action="store_true", help="Verify generated HTML links, assets, and escaping.")
    args = parser.parse_args()
    out_dir = Path(args.out).resolve()
    books_dir = Path(args.books_dir).resolve() if args.books_dir else None
    rc = build_site(out_dir, books_dir=books_dir)
    if rc != 0:
        return rc
    if args.verify:
        return verify_site(out_dir, REPO_ROOT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
