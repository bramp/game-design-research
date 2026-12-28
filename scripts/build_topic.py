#!/usr/bin/env python3
"""Compile a topic's chapters/*.md into its single-file monograph using topics/<slug>/topic.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\s)([^$\n]*[\\_^=][^$\n]*?)(?<!\s)(?<!\\)\$")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
RAW_URL_RE = re.compile(r"https?://[^\s\)\]>\"'`]+")


def slugify_gh(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def sanitize_dollars(text: str) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    in_fence = False
    in_display_math = False
    for line in lines:
        st = line.lstrip()
        if st.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if st.startswith("$$"):
            if st.rstrip().count("$$") == 1:
                in_display_math = not in_display_math
            out.append(line)
            continue
        if in_display_math:
            out.append(line)
            continue
        parts = re.split(r"(`[^`]*`)", line)
        new_parts = []
        for idx, part in enumerate(parts):
            if idx % 2 == 1:
                new_parts.append(part)
            else:
                saved: list[str] = []

                def _keep(m: re.Match) -> str:
                    saved.append(m.group(0))
                    return f"\x00MATH{len(saved) - 1}\x00"

                prot = INLINE_MATH_RE.sub(_keep, part)
                prot = re.sub(r"(?<!\\)\$", r"\\$", prot)
                for mi, mv in enumerate(saved):
                    prot = prot.replace(f"\x00MATH{mi}\x00", mv)
                new_parts.append(prot)
        out.append("".join(new_parts))
    return "".join(out)


def strip_nav_bars(text: str) -> str:
    """Remove top/bottom breadcrumb lines added for per-chapter GitHub browsing."""
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].startswith("[← Topic Index]")):
        lines.pop(0)
    while lines and (not lines[-1].strip() or lines[-1].startswith("[← Topic Index]") or lines[-1].strip() == "---"):
        lines.pop()
    return "\n".join(lines).strip() + "\n"


def format_chapter(text: str, title: str, chapter_anchors: dict[str, str] | None = None) -> str:
    text = strip_nav_bars(text)
    # Convert ../screenshots/ -> ./screenshots/ and ../../ -> ../ for the topic-root compiled file
    text = text.replace("](../screenshots/", "](./screenshots/")
    text = text.replace("](../../", "](../")
    # Rewrite sibling chapter links (./XX_slug.md) -> self-contained #anchor links
    if chapter_anchors:
        def _anchor_sub(m: re.Match[str]) -> str:
            fn = m.group(1)
            if fn in chapter_anchors:
                return f"](#{chapter_anchors[fn]})"
            return m.group(0)

        text = re.sub(r"\]\(\./([^)#\s]+\.md)(?:#[^)\s]*)?\)", _anchor_sub, text)
    lines = text.splitlines(keepends=True)
    body_start = 0
    for i, ln in enumerate(lines):
        if re.match(r"^#{1,6}\s+", ln):
            body_start = i + 1
            break
    body = "".join(lines[body_start:]).lstrip("\n")
    # Shift body headings to ####+
    blines = body.splitlines(keepends=True)
    in_fence = False
    min_lvl = 6
    found = False
    for bl in blines:
        if bl.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+", bl)
        if m:
            found = True
            min_lvl = min(min_lvl, len(m.group(1)))
    if found and min_lvl != 4:
        delta = 4 - min_lvl
        in_fence = False
        new_blines = []
        for bl in blines:
            if bl.lstrip().startswith("```"):
                in_fence = not in_fence
                new_blines.append(bl)
                continue
            if in_fence:
                new_blines.append(bl)
                continue
            m = re.match(r"^(#{1,6})(\s+.*)$", bl)
            if m:
                nl = max(1, min(6, len(m.group(1)) + delta))
                new_blines.append("#" * nl + m.group(2) + ("\n" if bl.endswith("\n") and not m.group(2).endswith("\n") else ""))
            else:
                new_blines.append(bl)
        body = "".join(new_blines)
    return f"### {sanitize_dollars(title)}\n\n{sanitize_dollars(body).rstrip()}\n"


def build_topic(topic_dir: Path, output_override: Path | None = None) -> int:
    meta_path = topic_dir / "topic.json"
    if not meta_path.exists():
        print(f"ERROR: missing {meta_path}", file=sys.stderr)
        return 1
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    chapters_dir = topic_dir / "chapters"
    out_file = output_override or (topic_dir / meta.get("compiled_filename", f"{topic_dir.name}.md"))

    header = [
        f"# {meta['title']}" + (f": {meta['subtitle']}" if meta.get("subtitle") else ""),
        "",
        f"**Coverage Window:** {meta.get('coverage_window', 'N/A')} · **Compiled Date:** {meta.get('compiled_date', 'N/A')}",
        "",
        "## Master Table of Contents",
        "",
    ]
    url_count: set[str] = set()
    body_chunks: list[str] = []
    chapter_anchors = {
        ch["file"]: slugify_gh(ch["title"])
        for part in meta.get("parts", [])
        for ch in part.get("chapters", [])
    }

    for part in meta.get("parts", []):
        ptitle = part["title"]
        header.append(f"- [{sanitize_dollars(ptitle)}](#{slugify_gh(ptitle)})")
        body_chunks.append(f"## {sanitize_dollars(ptitle)}\n\n")
        for ch in part.get("chapters", []):
            ctitle = ch["title"]
            if ctitle != ptitle:
                header.append(f"  - [{sanitize_dollars(ctitle)}](#{slugify_gh(ctitle)})")
            cpath = chapters_dir / ch["file"]
            raw = cpath.read_text(encoding="utf-8").replace("\r\n", "\n")
            for u in RAW_URL_RE.findall(raw):
                url_count.add(u.rstrip(".,;:)"))
            body_chunks.append(format_chapter(raw, ctitle, chapter_anchors))
            body_chunks.append("\n\n---\n\n")

    header.extend(["", "---", "", f"*Unique URLs referenced across chapters: {len(url_count)}*", "", "---", ""])
    compiled = "\n".join(header) + "".join(body_chunks)
    out_file.write_text(compiled, encoding="utf-8")
    print(f"BUILT {out_file} ({len(compiled.split()):,} words, {len(url_count)} unique URLs)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", help="Topic slug under topics/.")
    parser.add_argument("--all", action="store_true", help="Build all topics under topics/.")
    parser.add_argument("--out", help="Optional output path override (single --topic only).")
    args = parser.parse_args()

    if args.topic:
        override = Path(args.out) if args.out else None
        return build_topic(TOPICS_DIR / args.topic, override)
    if args.all:
        rc = 0
        for td in sorted(p for p in TOPICS_DIR.iterdir() if p.is_dir() and (p / "topic.json").exists()):
            rc |= build_topic(td)
        return rc
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
