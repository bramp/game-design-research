#!/usr/bin/env python3
"""Build self-published bound books (covers, Typst PDFs, and EPUB 3.3 editions).

Usage:
  python3 scripts/build_books.py --all --out _books --verify
  python3 scripts/build_books.py --topic point-and-click --out _books --verify
  python3 scripts/build_books.py --all --covers-only
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from book_lib.epub_builder import build_epub
from book_lib.indexer import build_index_vocabulary
from book_lib.markdown_ast import collect_media_assets, parse_chapter_markdown
from book_lib.metadata import (
    AUTHOR_NAME,
    FONTS_DIR,
    IMPRINT_NAME,
    SERIES_NAME,
    TEMPLATES_DIR,
    TOPICS_DIR,
    extract_abstract_paragraphs,
    extract_output_stem,
    get_series_config,
    load_topic_meta,
)
from book_lib.typst_builder import write_book_typ
from book_lib.verify import verify_epub, verify_pdf


def find_typst() -> str:
    found = shutil.which("typst")
    if found:
        return found
    local_bin = Path.home() / ".local" / "bin" / "typst"
    if local_bin.exists():
        return str(local_bin)
    raise RuntimeError("typst binary not found in PATH or ~/.local/bin/typst")


def optimize_screenshots(
    src_dir: Path,
    dst_dir: Path,
    *,
    max_width: int,
    quality: int,
) -> int:
    """Resize/compress screenshots for print PDF or EPUB while preserving lossless retro PNGs."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    if not src_dir.exists():
        return 0
    count = 0
    for fp in sorted(src_dir.iterdir()):
        suffix = fp.suffix.lower()
        if not fp.is_file() or suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        count += 1
        if suffix == ".png":
            out = dst_dir / f"{fp.stem}.png"
            stale = dst_dir / f"{fp.stem}.jpg"
            if stale.exists():
                stale.unlink()
            if out.exists() and out.stat().st_mtime >= fp.stat().st_mtime:
                continue
            with Image.open(fp) as im:
                w, h = im.size
                if w > max_width:
                    nh = max(1, int(round(h * (max_width / w))))
                    im = im.resize((max_width, nh), Image.Resampling.LANCZOS)
                im.save(out, "PNG", optimize=True)
        else:
            out = dst_dir / f"{fp.stem}.jpg"
            stale = dst_dir / f"{fp.stem}.png"
            if stale.exists():
                stale.unlink()
            if out.exists() and out.stat().st_mtime >= fp.stat().st_mtime:
                continue
            with Image.open(fp) as im:
                rgb = im.convert("RGB")
                w, h = rgb.size
                q = min(84, quality + 10) if w <= 640 else quality
                if w > max_width:
                    nh = max(1, int(round(h * (max_width / w))))
                    rgb = rgb.resize((max_width, nh), Image.Resampling.LANCZOS)
                rgb.save(out, "JPEG", quality=q, optimize=True, progressive=True)
    # Copy vector SVG figures (excluding ref_crops/ to avoid stem collisions)
    svg_sources = [fp for fp in sorted(src_dir.iterdir()) if fp.is_file() and fp.suffix.lower() == ".svg"]
    tracks_svg_dir = src_dir / "tracks"
    if tracks_svg_dir.is_dir():
        svg_sources.extend(fp for fp in sorted(tracks_svg_dir.iterdir()) if fp.is_file() and fp.suffix.lower() == ".svg")
    for fp in svg_sources:
        count += 1
        out = dst_dir / fp.name
        if out.exists() and out.stat().st_mtime >= fp.stat().st_mtime:
            continue
        shutil.copy2(fp, out)
    return count


def optimize_pdf_with_qpdf(pdf_path: Path) -> bool:
    """Compress PDF object streams and linearize (Fast Web View) via qpdf without losing tags."""
    qpdf_bin = shutil.which("qpdf")
    if not qpdf_bin:
        print("NOTE: qpdf not found on PATH; skipping PDF object-stream compression & linearization.")
        return False
    tmp_path = pdf_path.with_suffix(".qpdf.tmp.pdf")
    cmd = [
        qpdf_bin,
        "--object-streams=generate",
        "--recompress-flate",
        "--compression-level=9",
        "--linearize",
        str(pdf_path),
        str(tmp_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode not in (0, 3):
        if tmp_path.exists():
            tmp_path.unlink()
        raise RuntimeError(f"qpdf failed on {pdf_path} (rc={res.returncode}): {res.stderr[:2000]}")
    os.replace(tmp_path, pdf_path)
    return True


def render_cover_jpg(
    typst_bin: str,
    topic_dir: Path,
    meta: dict[str, Any],
    cfg: dict[str, str],
    out_cover_jpg: Path,
    cache_dir: Path,
) -> Path:
    """Compile cover.typ standalone into a crisp 1400x2000 cover.jpg for EPUB and website."""
    cover_typ = TEMPLATES_DIR / "cover.typ"
    cover_art = topic_dir / "cover_art.jpg"
    tmp_png = cache_dir / f"{topic_dir.name}_cover.png"
    cache_dir.mkdir(parents=True, exist_ok=True)

    art_rel = ""
    if cover_art.exists():
        # Pass path relative to REPO_ROOT with leading slash for Typst --root
        art_rel = "/" + cover_art.resolve().relative_to(REPO_ROOT.resolve()).as_posix()

    def _cover_typo(s: str) -> str:
        # Curly quotes around quoted terms & non-breaking joiner inside (YYYY–YYYY)
        import re as _re
        s = _re.sub(r'"([^"]+)"', "\u201c\\1\u201d", s)
        s = _re.sub(r"\((\d{4})([–-])(\d{4})\)", "(\u2060\\1\\2\u2060\\3\u2060)", s)
        s = _re.sub(r"(?<=\s)'(?=[A-Za-z])", "\u2019", s)
        return s

    inputs = {
        "series": SERIES_NAME,
        "volume_label": cfg["volume_label"],
        "category_badge": cfg["category_badge"],
        "coverage": meta.get("coverage_window", ""),
        "title": _cover_typo(meta["title"]),
        "subtitle": _cover_typo(meta.get("subtitle", "")),
        "author": AUTHOR_NAME,
        "imprint": IMPRINT_NAME,
        "accent": cfg["accent"],
        "accent_light": cfg["accent_light"],
        "cover_bg": cfg["cover_bg"],
        "art_path": art_rel,
    }
    cmd = [
        typst_bin,
        "compile",
        "--root",
        str(REPO_ROOT),
        "--font-path",
        str(FONTS_DIR),
        "--format",
        "png",
        "--ppi",
        "200",
    ]
    for k, v in inputs.items():
        cmd.extend(["--input", f"{k}={v}"])
    cmd.extend([str(cover_typ), str(tmp_png)])

    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Typst cover compile failed for {topic_dir.name}:\n{res.stderr}")

    with Image.open(tmp_png) as im:
        rgb = im.convert("RGB")
        if rgb.size != (1400, 2000):
            rgb = rgb.resize((1400, 2000), Image.Resampling.LANCZOS)
        rgb.save(out_cover_jpg, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"COVER  -> {out_cover_jpg.relative_to(REPO_ROOT)} ({out_cover_jpg.stat().st_size // 1024} KB)")
    return out_cover_jpg


def run_node_renderer(jobs_path: Path) -> None:
    script = REPO_ROOT / "scripts" / "book_renderer" / "render_assets.mjs"
    if not (REPO_ROOT / "scripts" / "book_renderer" / "node_modules" / "mermaid").exists():
        raise RuntimeError(
            "Node renderer dependencies missing. Run: npm --prefix scripts/book_renderer ci"
        )
    cmd = ["node", str(script), "--jobs", str(jobs_path)]
    res = subprocess.run(cmd, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Node Mermaid/MathJax renderer failed (exit {res.returncode})")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", help="Single topic slug under topics/.")
    parser.add_argument("--all", action="store_true", help="Build all topics under topics/.")
    parser.add_argument("--out", default="_books", help="Output directory (default: _books).")
    parser.add_argument("--covers-only", action="store_true", help="Only render topics/<slug>/cover.jpg.")
    parser.add_argument("--skip-cover", action="store_true", help="Reuse existing topics/<slug>/cover.jpg instead of regenerating.")
    parser.add_argument("--no-manifest", action="store_true", help="Write only per-topic meta.json (safe for parallel make -j).")
    parser.add_argument("--merge-manifest", action="store_true", help="Merge all _books/*/meta.json files into _books/manifest.json and exit.")
    parser.add_argument("--skip-pdf", action="store_true", help="Skip PDF compilation.")
    parser.add_argument("--skip-epub", action="store_true", help="Skip EPUB generation.")
    parser.add_argument("--verify", action="store_true", help="Run automated PDF and EPUB verification.")
    args = parser.parse_args()

    out_root = (REPO_ROOT / args.out).resolve() if not Path(args.out).is_absolute() else Path(args.out).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    manifest_path = out_root / "manifest.json"

    if args.merge_manifest:
        merged_books: dict[str, dict[str, Any]] = {}
        for meta_file in sorted(out_root.glob("*/meta.json")):
            entry = json.loads(meta_file.read_text(encoding="utf-8"))
            slug_key = entry.get("slug") or meta_file.parent.name
            merged_books[slug_key] = entry
        if not merged_books:
            print(f"ERROR: no per-topic meta.json files found under {out_root}", file=sys.stderr)
            return 1
        manifest_path.write_text(
            json.dumps({"series": SERIES_NAME, "author": AUTHOR_NAME, "books": merged_books}, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"MERGED MANIFEST -> {manifest_path} ({len(merged_books)} book(s))")
        return 0

    if args.topic:
        topic_dirs = [TOPICS_DIR / args.topic]
    elif args.all:
        topic_dirs = sorted(
            p for p in TOPICS_DIR.iterdir() if p.is_dir() and (p / "topic.json").exists()
        )
    else:
        parser.print_help()
        return 1

    typst_bin = find_typst()
    cache_dir = out_root / ".cache"
    mermaid_cache = cache_dir / "mermaid"
    math_cache_root = cache_dir / "math"
    img_pdf_cache = cache_dir / "img_pdf"
    img_epub_cache = cache_dir / "img_epub"
    cover_cache = cache_dir / "covers"

    # Phase 1: Render covers (or reuse existing cover.jpg when --skip-cover is passed)
    topic_records: list[dict[str, Any]] = []
    for td in topic_dirs:
        slug = td.name
        meta = load_topic_meta(td)
        cfg = get_series_config(slug, meta)
        cover_jpg = td / "cover.jpg"
        if args.skip_cover:
            if not cover_jpg.exists():
                raise RuntimeError(f"Missing {cover_jpg} with --skip-cover; build cover first.")
        else:
            render_cover_jpg(typst_bin, td, meta, cfg, cover_jpg, cover_cache)
        topic_records.append({"td": td, "slug": slug, "meta": meta, "cfg": cfg, "cover_jpg": cover_jpg})

    if args.covers_only:
        return 0

    # Phase 2: Parse chapters & optimize screenshots; isolate Mermaid/MathJax caches per topic for parallel -j safety
    for rec in topic_records:
        td = rec["td"]
        slug = rec["slug"]
        meta = rec["meta"]
        cfg = rec["cfg"]
        parsed_chapters: list[dict[str, Any]] = []
        total_words = 0
        total_diagrams = 0
        unique_shots_used: set[str] = set()

        for part in meta.get("parts", []):
            for ch_m in part.get("chapters", []):
                ch_path = td / "chapters" / ch_m["file"]
                raw = ch_path.read_text(encoding="utf-8")
                ast = parse_chapter_markdown(raw, ch_m["file"])
                parsed_chapters.append(ast)
                total_words += ast["word_count"]
                for b in ast["blocks"]:
                    if b["type"] == "mermaid":
                        total_diagrams += 1
                    elif b["type"] == "image":
                        unique_shots_used.add(Path(b["src"].split("#", 1)[0]).name)

        mmds, maths = collect_media_assets(parsed_chapters)
        topic_mermaid_dir = mermaid_cache / slug
        topic_math_dir = math_cache_root / slug
        topic_metrics_path = topic_math_dir / "math_metrics.json"
        mermaid_jobs = [
            {
                "id": f"{slug}_{mm['hash']}",
                "hash": mm["hash"],
                "code": mm["code"],
                "accent": cfg["accent"],
                "accentSoft": cfg["accent_soft"],
                "outSvg": str(topic_mermaid_dir / f"{mm['hash']}.svg"),
            }
            for mm in mmds
        ]
        math_jobs = [
            {
                "hash": ma["hash"],
                "tex": ma["tex"],
                "display": ma["display"],
                "outSvg": str(topic_math_dir / f"{ma['hash']}.svg"),
            }
            for ma in maths
        ]

        # Optimize screenshots for PDF and EPUB
        shots_pdf_dir = img_pdf_cache / slug
        shots_epub_dir = img_epub_cache / slug
        if not args.skip_pdf:
            optimize_screenshots(td / "screenshots", shots_pdf_dir, max_width=1100, quality=74)
        if not args.skip_epub:
            optimize_screenshots(td / "screenshots", shots_epub_dir, max_width=960, quality=70)

        rec["parsed_chapters"] = parsed_chapters
        rec["total_words"] = total_words
        rec["total_diagrams"] = total_diagrams
        rec["total_screenshots"] = len(unique_shots_used) or len(list((td / "screenshots").glob("*")))
        rec["shots_pdf_dir"] = shots_pdf_dir
        rec["shots_epub_dir"] = shots_epub_dir
        rec["mermaid_dir"] = topic_mermaid_dir
        rec["math_dir"] = topic_math_dir
        rec["metrics_path"] = topic_metrics_path
        rec["mermaid_jobs"] = mermaid_jobs
        rec["math_jobs"] = math_jobs
        rec["abstract_paras"] = extract_abstract_paragraphs(td)

    # Phase 3: Render Mermaid SVGs & MathJax SVGs per topic (isolated jobs & metrics files)
    for rec in topic_records:
        slug = rec["slug"]
        jobs_path = cache_dir / f"render_jobs_{slug}.json"
        jobs_path.parent.mkdir(parents=True, exist_ok=True)
        jobs_path.write_text(
            json.dumps(
                {
                    "mermaid": rec["mermaid_jobs"],
                    "math": rec["math_jobs"],
                    "metricsOut": str(rec["metrics_path"]),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        run_node_renderer(jobs_path)
        rec["math_metrics"] = (
            json.loads(rec["metrics_path"].read_text(encoding="utf-8"))
            if rec["metrics_path"].exists()
            else {}
        )

    # Phase 4: Build PDF + EPUB per topic
    manifest_books: dict[str, dict[str, Any]] = {}
    all_errors: list[str] = []

    for rec in topic_records:
        td = rec["td"]
        slug = rec["slug"]
        meta = rec["meta"]
        cfg = rec["cfg"]
        stem = extract_output_stem(meta, slug)
        book_dir = out_root / slug
        book_dir.mkdir(parents=True, exist_ok=True)

        index_entries = build_index_vocabulary(td, meta, rec["parsed_chapters"], max_terms=280)
        print(f"\n=== {slug} ({len(rec['parsed_chapters'])} ch, {rec['total_words']:,} words, {len(index_entries)} index terms) ===")

        info: dict[str, Any] = {
            "slug": slug,
            "stem": stem,
            "volume_label": cfg["volume_label"],
            "cover_filename": "cover.jpg",
            "index_terms": len(index_entries),
            "words": rec["total_words"],
            "chapters": len(rec["parsed_chapters"]),
        }

        topic_errs = 0

        if not args.skip_pdf:
            t0 = time.time()
            book_typ = write_book_typ(
                slug=slug,
                meta=meta,
                cfg=cfg,
                abstract_paras=rec["abstract_paras"],
                parsed_chapters=rec["parsed_chapters"],
                index_entries=index_entries,
                cover_art_path=td / "cover_art.jpg" if (td / "cover_art.jpg").exists() else None,
                screenshots_pdf_dir=rec["shots_pdf_dir"],
                mermaid_dir=rec["mermaid_dir"],
                math_dir=rec["math_dir"],
                math_metrics=rec["math_metrics"],
                book_dir=book_dir,
                total_words=rec["total_words"],
                total_screenshots=rec["total_screenshots"],
                total_diagrams=rec["total_diagrams"],
            )
            pdf_out = book_dir / f"{stem}.pdf"
            cmd = [
                typst_bin,
                "compile",
                "--root",
                str(REPO_ROOT),
                "--font-path",
                str(FONTS_DIR),
                str(book_typ),
                str(pdf_out),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            dt = time.time() - t0
            if res.returncode != 0:
                print(f"ERROR compiling PDF for {slug}:\n{res.stderr[:4000]}", file=sys.stderr)
                all_errors.append(f"{slug}: Typst compile failed")
                topic_errs += 1
            else:
                qpdf_ok = optimize_pdf_with_qpdf(pdf_out)
                size_mb = pdf_out.stat().st_size / (1024 * 1024)
                opt_tag = ", qpdf+linearized" if qpdf_ok else ""
                print(f"PDF    -> {pdf_out.relative_to(REPO_ROOT)} ({size_mb:.1f} MB, {dt:.1f}s{opt_tag})")
                info["pdf_filename"] = pdf_out.name
                info["pdf_bytes"] = pdf_out.stat().st_size
                if args.verify:
                    perrs, npages = verify_pdf(pdf_out)
                    info["pdf_pages"] = npages
                    if perrs:
                        all_errors.extend(perrs)
                        topic_errs += len(perrs)
                    else:
                        print(f"VERIFIED PDF: {npages} pages, outline OK, index OK")
                else:
                    from pypdf import PdfReader
                    info["pdf_pages"] = len(PdfReader(str(pdf_out)).pages)

        if not args.skip_epub:
            t0 = time.time()
            epub_out = book_dir / f"{stem}.epub"
            idx_count = build_epub(
                slug=slug,
                meta=meta,
                cfg=cfg,
                abstract_paras=rec["abstract_paras"],
                parsed_chapters=rec["parsed_chapters"],
                index_entries=index_entries,
                cover_jpg_path=rec["cover_jpg"],
                screenshots_epub_dir=rec["shots_epub_dir"],
                mermaid_dir=rec["mermaid_dir"],
                math_dir=rec["math_dir"],
                math_metrics=rec["math_metrics"],
                out_epub_path=epub_out,
                total_words=rec["total_words"],
                total_screenshots=rec["total_screenshots"],
                total_diagrams=rec["total_diagrams"],
            )
            dt = time.time() - t0
            size_mb = epub_out.stat().st_size / (1024 * 1024)
            print(f"EPUB   -> {epub_out.relative_to(REPO_ROOT)} ({size_mb:.1f} MB, {idx_count} linked idx terms, {dt:.1f}s)")
            info["epub_filename"] = epub_out.name
            info["epub_bytes"] = epub_out.stat().st_size
            info["epub_indexed_terms"] = idx_count
            if args.verify:
                eerrs = verify_epub(epub_out)
                if eerrs:
                    all_errors.extend(eerrs)
                    topic_errs += len(eerrs)
                else:
                    print("VERIFIED EPUB: mimetype, XML, internal links, cover OK")

        if topic_errs == 0:
            (book_dir / "meta.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
        manifest_books[slug] = info

    if not args.no_manifest:
        # Merge if building a single topic into an existing manifest
        if args.topic and manifest_path.exists():
            prev = json.loads(manifest_path.read_text(encoding="utf-8"))
            merged = prev.get("books", {})
            merged.update(manifest_books)
            manifest_books = merged

        manifest_path.write_text(
            json.dumps({"series": SERIES_NAME, "author": AUTHOR_NAME, "books": manifest_books}, indent=2) + "\n",
            encoding="utf-8",
        )

    if all_errors:
        print(f"\nFAILED with {len(all_errors)} error(s):", file=sys.stderr)
        for e in all_errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"\nPASS: Built {len(topic_records)} book edition(s) -> {out_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
