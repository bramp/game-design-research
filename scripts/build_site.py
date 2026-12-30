#!/usr/bin/env python3
"""Zero-dependency static book-site generator for GitHub Pages (pure Python 3.12 stdlib).

Reads every topics/<slug>/topic.json manifest dynamically and outputs a polished,
multi-topic, searchable scholarly documentation site with Mermaid v11 diagrams,
KaTeX v0.16 math, responsive tables, click-to-zoom screenshot lightbox, sticky
section TOC, reading progress bar, and light/dark themes.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

from tracks_loader import load_game_bundles, load_tracks_data

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"
REPO_URL = "https://github.com/bramp/game-design-research"
SITE_BASE_URL = "https://bramp.net/game-design-research/"
SITE_NAME = "Video Game Design Research"
AUTHOR_NAME = "Andrew Brampton"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
W3C_DATETIME_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2}))?$"
)

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\s)([^$\n]*[\\_^=][^$\n]*?)(?<!\s)(?<!\\)\$")
FENCE_START_RE = re.compile(r"^```(\S*)\s*$")
ATX_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HR_RE = re.compile(r"^([-*_])(?:\s*\1){2,}\s*$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
IMG_ONLY_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")
CAPTION_ONLY_RE = re.compile(r"^\*(?!\*)(.+?)(?<!\*)\*\s*$")
AUTOLINK_RE = re.compile(r"<(https?://[^>\s]+)>")
INLINE_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD_ITALIC_RE = re.compile(r"\*\*\*([^*]+)\*\*\*")
BOLD_RE = re.compile(r"\*\*((?:(?!\*\*).)+)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\s)((?:(?!\*).)+?)(?<!\s)\*(?!\*)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
SPLIT_PIPE_RE = re.compile(r"(?<!\\)\|")
TABLE_SEP_RE = re.compile(r"^:?-{1,}:?$")


def slugify(title: str, seen: dict[str, int] | None = None) -> str:
    s = re.sub(r"`([^`]*)`", r"\1", title)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[*_~]", "", s)
    s = s.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-") or "section"
    if seen is None:
        return s
    count = seen.get(s, 0)
    seen[s] = count + 1
    return s if count == 0 else f"{s}-{count}"


def strip_md_to_plain(text: str) -> str:
    text = re.sub(r"```mermaid.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<https?://[^>]+>", " ", text)
    text = re.sub(r"[`*_#>|]", " ", text)
    text = text.replace(r"\$", "$")
    return re.sub(r"\s+", " ", text).strip()


def strip_nav_bars(text: str) -> str:
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].startswith("[← Topic Index]")):
        lines.pop(0)
    while lines and (
        not lines[-1].strip() or lines[-1].startswith("[← Topic Index]") or lines[-1].strip() == "---"
    ):
        lines.pop()
    return "\n".join(lines).strip() + "\n"


GAME_TITLE_OVERRIDES = {
    "gran_trak_10": "Gran Trak 10",
    "rc_pro_am": "R.C. Pro-Am",
    "super_off_road": "Super Off Road",
    "super_cars_ii": "Super Cars II",
    "micro_machines_1": "Micro Machines",
    "super_mario_kart": "Super Mario Kart",
    "rock_n_roll_racing": "Rock n' Roll Racing",
    "skidmarks": "Skidmarks",
    "micro_machines_v3": "Micro Machines V3",
    "motorstorm_rc": "MotorStorm RC",
    "generally": "GeneRally",
    "ikari_warriors": "Ikari Warriors",
    "gain_ground": "Gain Ground",
}

SHOWCASE_DEFAULTS = {
    "point-and-click": [
        "foolish_mortals_01.jpg",
        "disco_elysium_01.jpg",
        "return_to_monkey_island_01.jpg",
        "day_of_the_tentacle_01.jpg",
    ],
    "top-down-racing": [
        "art_of_rally_01.jpg",
        "circuit_superstars_01.jpg",
        "make_way_01.jpg",
        "super_woden_gp_2_01.jpg",
    ],
    "squad-tactics-shmup": [
        "door_kickers_2_01.jpg",
        "shadow_tactics_01.jpg",
        "aliens_dark_descent_01.jpg",
        "helldivers_1_01.jpg",
    ],
    "indie-marketing-publishing": [
        "balatro_01.jpg",
        "dredge_01.jpg",
        "animal_well_01.jpg",
        "manor_lords_01.jpg",
    ],
    "deduction-and-metroidbrainias": [
        "case_golden_idol_01.jpg",
        "blue_prince_01.jpg",
        "chants_of_sennaar_01.jpg",
        "ace_attorney_01.jpg",
    ],
    "turn-based-tactics": [
        "tactical_breach_wizards_01.jpg",
        "into_the_breach_01.jpg",
        "battle_brothers_01.jpg",
        "xcom_2_01.jpg",
    ],
}


def clean_game_title(game_key: str, raw_title: str | None) -> str:
    if raw_title and "_" not in raw_title:
        return raw_title.strip()
    if game_key in GAME_TITLE_OVERRIDES:
        return GAME_TITLE_OVERRIDES[game_key]
    return game_key.replace("_", " ").title()


def resolve_topic_media(td: Path, meta: dict) -> tuple[dict[str, dict], list[dict]]:
    """Assign a unique gameplay hero screenshot to every chapter and pick 4 topic showcase frames."""
    shots_dir = td / "screenshots"
    manifest_path = td / "screenshots_manifest.json"
    manifest: dict = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    all_shots: list[str] = []
    file_to_gkey: dict[str, str] = {}
    file_to_game: dict[str, str] = {}
    seen_shots: set[str] = set()
    for gk, gv in manifest.items():
        if not isinstance(gv, dict):
            continue
        gtitle = clean_game_title(gk, gv.get("title"))
        for im in gv.get("images", []):
            fn = im.get("filename", "")
            if fn and fn not in seen_shots and (shots_dir / fn).exists():
                all_shots.append(fn)
                seen_shots.add(fn)
                file_to_gkey[fn] = gk
                file_to_game[fn] = gtitle

    # Include any unlisted local image files as a safe fallback
    if shots_dir.exists():
        for fp in sorted(shots_dir.iterdir()):
            if fp.is_file() and fp.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"} and fp.name not in seen_shots:
                gk = fp.stem.rsplit("_", 1)[0]
                all_shots.append(fp.name)
                seen_shots.add(fp.name)
                file_to_gkey[fp.name] = gk
                file_to_game[fp.name] = clean_game_title(gk, None)

    ordered: list[tuple[str, dict]] = [
        (part["title"], ch) for part in meta.get("parts", []) for ch in part.get("chapters", [])
    ]

    # Harvest verified alt text and captions from chapter Markdown files
    known_meta: dict[str, tuple[str, str]] = {}
    chapter_inline: dict[str, list[str]] = {}
    chapter_texts: dict[str, str] = {}
    for _, ch in ordered:
        ch_file = ch["file"]
        src_md = td / "chapters" / ch_file
        raw = src_md.read_text(encoding="utf-8").replace("\r\n", "\n")
        chapter_texts[ch_file] = raw
        lines = raw.splitlines()
        inline_shots: list[str] = []
        for idx, ln in enumerate(lines):
            m = IMG_ONLY_RE.match(ln.strip())
            if not m or "screenshots/" not in m.group(2):
                continue
            alt, src = m.group(1).strip(), m.group(2).strip()
            fn = Path(src.split("#", 1)[0]).name
            if not (shots_dir / fn).exists():
                continue
            inline_shots.append(fn)
            cap_plain = ""
            j = idx + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                mc = CAPTION_ONLY_RE.match(lines[j].strip())
                if mc:
                    cap_plain = strip_md_to_plain(mc.group(1))
            if fn not in known_meta or (cap_plain and not known_meta[fn][1]):
                known_meta[fn] = (alt, cap_plain)
        chapter_inline[ch_file] = inline_shots

    assigned_file: dict[str, str] = {}
    used_files: set[str] = set()
    shot_order = {fn: i for i, fn in enumerate(all_shots)}

    # Pass 0: explicit topic.json override
    for _, ch in ordered:
        ch_file = ch["file"]
        override = ch.get("hero_image")
        if override and (shots_dir / override).exists():
            assigned_file[ch_file] = override
            used_files.add(override)

    # Pass 1a: chapters whose inline screenshots all belong to a single game (e.g., Case Studies)
    for _, ch in ordered:
        ch_file = ch["file"]
        if ch_file in assigned_file:
            continue
        own = chapter_inline.get(ch_file, [])
        if not own:
            continue
        gkeys = {file_to_gkey.get(s, s) for s in own}
        if len(gkeys) == 1:
            cands = sorted(
                enumerate(own),
                key=lambda item: (item[1] in used_files, "_yt_" in item[1], item[0]),
            )
            pick = cands[0][1]
            assigned_file[ch_file] = pick
            used_files.add(pick)

    # Pass 1b: remaining chapters with inline screenshots (multi-game surveys/history)
    for _, ch in ordered:
        ch_file = ch["file"]
        if ch_file in assigned_file:
            continue
        own = chapter_inline.get(ch_file, [])
        if not own:
            continue
        cands = sorted(
            enumerate(own),
            key=lambda item: (item[1] in used_files, "_yt_" in item[1], item[0]),
        )
        pick = cands[0][1]
        assigned_file[ch_file] = pick
        used_files.add(pick)

    # Pass 2: cross-cutting chapters without inline screenshots
    for part in meta.get("parts", []):
        part_used_games = {
            file_to_gkey.get(assigned_file[c["file"]], "")
            for c in part.get("chapters", [])
            if c["file"] in assigned_file
        }
        for ch in part.get("chapters", []):
            ch_file = ch["file"]
            if ch_file in assigned_file:
                continue
            low = chapter_texts[ch_file].lower()
            best_shot = ""
            best_key = (-10**9, 0)
            for s in all_shots:
                gk = file_to_gkey.get(s, "")
                gtitle = file_to_game.get(s, "")
                short = gtitle.split(":")[0].split("(")[0].strip()
                mentions = low.count(gtitle.lower()) if gtitle else 0
                if len(short) >= 4 and short.lower() != gtitle.lower():
                    mentions += low.count(short.lower())
                score = (
                    (10000 if s not in used_files else 0)
                    + (2000 if "_yt_" not in s else 0)
                    + (400 if gk not in part_used_games else 0)
                    + min(mentions, 25) * 60
                    + (80 if s in known_meta else 0)
                )
                key = (score, -shot_order[s])
                if key > best_key:
                    best_key = key
                    best_shot = s
            if best_shot:
                assigned_file[ch_file] = best_shot
                used_files.add(best_shot)
                part_used_games.add(file_to_gkey.get(best_shot, ""))

    def _shot_entry(fn: str) -> dict:
        gtitle = file_to_game.get(fn, clean_game_title(Path(fn).stem, None))
        alt, cap = known_meta.get(fn, ("", ""))
        resolved_alt = alt if alt else f"{gtitle} gameplay screenshot"
        resolved_cap = cap if cap else (alt if alt else f"Featured frame from {gtitle}.")
        return {
            "filename": fn,
            "game": gtitle,
            "alt": resolved_alt,
            "caption": resolved_cap,
        }

    chapter_heroes = {ch_file: _shot_entry(fn) for ch_file, fn in assigned_file.items()}

    # Build 4-image showcase filmstrip for book landing page and catalog card
    slug = meta.get("slug", td.name)
    preferred = list(meta.get("hero_images") or SHOWCASE_DEFAULTS.get(slug, []))
    showcase_files: list[str] = []
    showcase_games: set[str] = set()
    for fn in preferred:
        if fn in seen_shots and fn not in showcase_files:
            showcase_files.append(fn)
            showcase_games.add(file_to_gkey.get(fn, fn))
            if len(showcase_files) >= 4:
                break

    if len(showcase_files) < 4:
        clean_pool = [s for s in all_shots if "_yt_" not in s and s not in showcase_files]
        fallback_pool = clean_pool or [s for s in all_shots if s not in showcase_files]
        distinct_cands = [s for s in fallback_pool if file_to_gkey.get(s, s) not in showcase_games]
        need = 4 - len(showcase_files)
        if len(distinct_cands) >= need:
            step = len(distinct_cands) / need
            for k in range(need):
                pick = distinct_cands[int(k * step)]
                showcase_files.append(pick)
                showcase_games.add(file_to_gkey.get(pick, pick))
        else:
            for s in fallback_pool:
                if s not in showcase_files:
                    showcase_files.append(s)
                    if len(showcase_files) >= 4:
                        break

    showcase_shots = [_shot_entry(fn) for fn in showcase_files[:4]]
    return chapter_heroes, showcase_shots


def rewrite_href(href: str, context: str, topic_slugs: set[str]) -> str:
    """Rewrite relative Markdown links into generated static HTML paths."""
    if not href or href.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return href
    if "#" in href:
        path_part, frag = href.split("#", 1)
        frag_suffix = f"#{frag}"
    else:
        path_part, frag_suffix = href, ""

    if context == "chapter":
        if path_part == "../../../README.md":
            return "../../index.html" + frag_suffix
        if any(path_part == f"../../{s}/README.md" for s in topic_slugs):
            return path_part[: -len("README.md")] + "index.html" + frag_suffix
        if path_part == "../../README.md":
            return "../../index.html" + frag_suffix
        if path_part == "../README.md":
            return "../index.html" + frag_suffix
        if path_part.endswith("/README.md"):
            return path_part[: -len("README.md")] + "index.html" + frag_suffix
        if path_part.endswith(".md"):
            return path_part[:-3] + ".html" + frag_suffix
        return href
    if context == "topic":
        if path_part == "../../README.md":
            return "../index.html" + frag_suffix
        if path_part.endswith("/README.md"):
            return path_part[: -len("README.md")] + "index.html" + frag_suffix
        if path_part.startswith("./chapters/") and path_part.endswith(".md"):
            return path_part[:-3] + ".html" + frag_suffix
        if path_part.startswith("chapters/") and path_part.endswith(".md"):
            return "./" + path_part[:-3] + ".html" + frag_suffix
        if path_part.endswith(".md"):
            return path_part[:-3] + ".html" + frag_suffix
        return href
    # context == "root"
    for slug in topic_slugs:
        if path_part == f"topics/{slug}/README.md":
            return f"./{slug}/index.html" + frag_suffix
        if path_part.startswith(f"topics/{slug}/") and path_part.endswith(".md"):
            return "./" + path_part[len("topics/") : -3] + ".html" + frag_suffix
    if path_part.endswith("README.md"):
        return "./index.html" + frag_suffix
    return href


INLINE_MATH_PAREN_RE = re.compile(r"\\\((.+?)\\\)")


def render_inline(
    text: str,
    context: str,
    topic_slugs: set[str],
) -> str:
    store: list[str] = []

    def stash(fragment: str) -> str:
        tok = f"\x00INL{len(store)}\x00"
        store.append(fragment)
        return tok

    # 1. Inline code spans
    s = INLINE_CODE_RE.sub(lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"), text)

    # 2. Inline LaTeX math ($...$ with \ _ ^ =, plus \(...\))
    s = INLINE_MATH_RE.sub(
        lambda m: stash(f'<span class="math-inline">\\({html.escape(m.group(1))}\\)</span>'), s
    )
    s = INLINE_MATH_PAREN_RE.sub(
        lambda m: stash(f'<span class="math-inline">\\({html.escape(m.group(1))}\\)</span>'), s
    )

    # 3. Escaped currency dollar signs -> literal HTML entity &#36;
    s = s.replace(r"\$", stash("&#36;"))

    # 4. Angle-bracket autolinks
    s = AUTOLINK_RE.sub(
        lambda m: stash(
            f'<a href="{html.escape(m.group(1), quote=True)}" target="_blank" rel="noopener">{html.escape(m.group(1))}</a>'
        ),
        s,
    )

    # 5. Images inside prose/tables
    def _img_sub(m: re.Match[str]) -> str:
        alt, src = m.group(1), m.group(2)
        return stash(
            f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}" class="inline-img zoomable" loading="lazy">'
        )

    s = INLINE_IMG_RE.sub(_img_sub, s)

    # 6. Markdown links (supports nested code/emphasis labels inside link text)
    def _link_sub(m: re.Match[str]) -> str:
        raw_label, raw_href = m.group(1), m.group(2)
        new_href = rewrite_href(raw_href, context, topic_slugs)
        lbl_html = render_inline_basic(html.escape(raw_label))
        if new_href.startswith(("http://", "https://")):
            return stash(
                f'<a href="{html.escape(new_href, quote=True)}" target="_blank" rel="noopener">{lbl_html}</a>'
            )
        return stash(f'<a href="{html.escape(new_href, quote=True)}">{lbl_html}</a>')

    s = INLINE_LINK_RE.sub(_link_sub, s)

    # 7. Escape remaining raw HTML characters
    s = html.escape(s)

    # 8. Bold / italic emphasis
    s = render_inline_basic(s)

    # 9. Unescape common Markdown backslash escapes outside code
    s = s.replace(r"\|", "|").replace(r"\[", "[").replace(r"\]", "]").replace(r"\*", "*")

    # 10. Restore placeholders (loop for nested stash tokens inside links)
    for _ in range(3):
        if "\x00INL" not in s:
            break
        s = re.sub(r"\x00INL(\d+)\x00", lambda m: store[int(m.group(1))], s)
    return s


def render_inline_basic(escaped_text: str) -> str:
    s = BOLD_ITALIC_RE.sub(r"<strong><em>\1</em></strong>", escaped_text)
    s = BOLD_RE.sub(r"<strong>\1</strong>", s)
    s = ITALIC_RE.sub(r"<em>\1</em>", s)
    return s


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]
    return [c.strip() for c in SPLIT_PIPE_RE.split(stripped)]


def is_table_separator(line: str) -> list[str] | None:
    if "|" not in line:
        return None
    cells = split_table_row(line)
    if not cells or not all(TABLE_SEP_RE.match(c) for c in cells):
        return None
    aligns: list[str] = []
    for c in cells:
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def parse_list_block(lines: list[str], start: int, context: str, topic_slugs: set[str]) -> tuple[str, int]:
    """Parse nested Markdown unordered/ordered lists starting at lines[start]."""
    items: list[tuple[int, str, str]] = []  # (indent, tag 'ul'/'ol', text)
    i = start
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            # Allow single blank line only if next non-empty line is an indented list continuation or sibling
            if i + 1 < len(lines) and (UL_RE.match(lines[i + 1]) or OL_RE.match(lines[i + 1])):
                i += 1
                continue
            break
        mu = UL_RE.match(ln)
        mo = OL_RE.match(ln)
        if mu:
            items.append((len(mu.group(1).expandtabs(4)), "ul", mu.group(2)))
            i += 1
        elif mo:
            items.append((len(mo.group(1).expandtabs(4)), "ol", mo.group(3)))
            i += 1
        elif items and (ln.startswith("  ") or ln.startswith("\t")):
            ind, tg, prev = items[-1]
            items[-1] = (ind, tg, prev + " " + ln.strip())
            i += 1
        else:
            break

    # Build nested HTML via stack of (indent, tag)
    out: list[str] = []
    stack: list[tuple[int, str]] = []
    for ind, tag, content in items:
        if not stack:
            out.append(f"<{tag}>")
            stack.append((ind, tag))
        elif ind > stack[-1][0]:
            # Nested inside previous <li>
            out.append(f"<{tag}>")
            stack.append((ind, tag))
        else:
            out.append("</li>")
            while stack and ind < stack[-1][0]:
                _, closing_tag = stack.pop()
                out.append(f"</{closing_tag}>")
                if stack:
                    out.append("</li>")
            if stack and stack[-1][1] != tag:
                _, closing_tag = stack.pop()
                out.append(f"</{closing_tag}>")
                out.append(f"<{tag}>")
                stack.append((ind, tag))
            elif not stack:
                out.append(f"<{tag}>")
                stack.append((ind, tag))
        out.append(f"<li>{render_inline(content, context, topic_slugs)}")

    while stack:
        _, closing_tag = stack.pop()
        out.append(f"</li></{closing_tag}>")
    return "".join(out), i


def render_markdown(
    md_text: str,
    context: str,
    topic_slugs: set[str],
    strip_first_h1: bool = True,
) -> tuple[str, list[tuple[int, str, str]], str]:
    """Return (html_body, toc_entries[(level, id, label)], h1_title)."""
    text = strip_nav_bars(md_text.replace("\r\n", "\n"))
    lines = text.splitlines()

    # Pass 1: extract fenced code blocks and $$...$$ display math into block placeholders
    blocks: list[str] = []
    processed: list[str] = []
    i = 0
    while i < len(lines):
        m_fence = FENCE_START_RE.match(lines[i].lstrip())
        if m_fence:
            lang = m_fence.group(1).lower()
            i += 1
            buf: list[str] = []
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            code_body = "\n".join(buf)
            idx = len(blocks)
            if lang == "mermaid":
                esc = html.escape(code_body)
                blocks.append(
                    f'<div class="mermaid-card"><pre class="mermaid" data-mermaid-src="{html.escape(code_body, quote=True)}">{esc}</pre></div>'
                )
            else:
                cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
                blocks.append(f'<pre class="code-block"><code{cls}>{html.escape(code_body)}</code></pre>')
            processed.append(f"\x00BLK{idx}\x00")
            continue

        stripped = lines[i].strip()
        if stripped.startswith("$$"):
            idx = len(blocks)
            if stripped.endswith("$$") and len(stripped) > 4:
                expr = stripped[2:-2].strip()
                blocks.append(f'<div class="math-display">\\[{html.escape(expr)}\\]</div>')
                i += 1
            else:
                i += 1
                buf = []
                while i < len(lines) and not lines[i].strip().startswith("$$"):
                    buf.append(lines[i])
                    i += 1
                if i < len(lines):
                    i += 1
                expr = "\n".join(buf).strip()
                blocks.append(f'<div class="math-display">\\[{html.escape(expr)}\\]</div>')
            processed.append(f"\x00BLK{idx}\x00")
            continue

        if stripped.startswith(r"\["):
            idx = len(blocks)
            if stripped.endswith(r"\]") and len(stripped) > 4:
                expr = stripped[2:-2].strip()
                blocks.append(f'<div class="math-display">\\[{html.escape(expr)}\\]</div>')
                i += 1
            else:
                i += 1
                buf = []
                while i < len(lines) and not lines[i].strip().startswith(r"\]"):
                    buf.append(lines[i])
                    i += 1
                if i < len(lines):
                    i += 1
                expr = "\n".join(buf).strip()
                blocks.append(f'<div class="math-display">\\[{html.escape(expr)}\\]</div>')
            processed.append(f"\x00BLK{idx}\x00")
            continue

        processed.append(lines[i])
        i += 1

    # Pass 2: block-level rendering
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    seen_slugs: dict[str, int] = {}
    h1_title = ""
    skipped_h1 = False
    i = 0
    n = len(processed)

    while i < n:
        ln = processed[i]
        st = ln.strip()
        if not st:
            i += 1
            continue

        m_blk = re.match(r"^\x00BLK(\d+)\x00$", st)
        if m_blk:
            out.append(blocks[int(m_blk.group(1))])
            i += 1
            continue

        m_hdr = ATX_HEADING_RE.match(ln)
        if m_hdr:
            lvl = len(m_hdr.group(1))
            raw_title = m_hdr.group(2).strip()
            if lvl == 1 and strip_first_h1 and not skipped_h1:
                h1_title = raw_title
                skipped_h1 = True
                i += 1
                continue
            sid = slugify(raw_title, seen_slugs)
            inner = render_inline(raw_title, context, topic_slugs)
            plain_title = strip_md_to_plain(raw_title)
            if lvl in (2, 3):
                toc.append((lvl, sid, plain_title))
            out.append(
                f'<h{lvl} id="{sid}">{inner} <a class="anchor" href="#{sid}" aria-label="Link to section">#</a></h{lvl}>'
            )
            i += 1
            continue

        if HR_RE.match(st):
            out.append("<hr>")
            i += 1
            continue

        # Standalone image (+ optional italic Figure caption on next non-empty line)
        m_img = IMG_ONLY_RE.match(st)
        if m_img:
            alt, src = m_img.group(1), m_img.group(2)
            caption_html = ""
            j = i + 1
            while j < n and not processed[j].strip():
                j += 1
            if j < n:
                m_cap = CAPTION_ONLY_RE.match(processed[j].strip())
                if m_cap and ("figure" in m_cap.group(1).lower() or len(m_cap.group(1)) < 260):
                    caption_html = f"<figcaption>{render_inline(m_cap.group(1), context, topic_slugs)}</figcaption>"
                    i = j + 1
                else:
                    i += 1
            else:
                i += 1
            out.append(
                f'<figure class="doc-figure"><img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}" class="zoomable" loading="lazy">{caption_html}</figure>'
            )
            continue

        # GFM Table
        if "|" in ln and i + 1 < n:
            aligns = is_table_separator(processed[i + 1])
            if aligns is not None:
                headers = split_table_row(ln)
                i += 2
                rows: list[list[str]] = []
                while i < n and processed[i].strip() and "|" in processed[i]:
                    rows.append(split_table_row(processed[i]))
                    i += 1
                thead_cells = "".join(
                    f'<th style="text-align:{aligns[ci] if ci < len(aligns) else "left"}">{render_inline(cell, context, topic_slugs)}</th>'
                    for ci, cell in enumerate(headers)
                )
                tbody_rows = []
                for row in rows:
                    tds = "".join(
                        f'<td style="text-align:{aligns[ci] if ci < len(aligns) else "left"}">{render_inline(row[ci] if ci < len(row) else "", context, topic_slugs)}</td>'
                        for ci in range(max(len(headers), len(row)))
                    )
                    tbody_rows.append(f"<tr>{tds}</tr>")
                out.append(
                    f'<div class="table-wrap" tabindex="0" role="region" aria-label="Data table"><table><thead><tr>{thead_cells}</tr></thead><tbody>{"".join(tbody_rows)}</tbody></table></div>'
                )
                continue

        # Blockquote
        if st.startswith(">"):
            bq_lines: list[str] = []
            while i < n and processed[i].lstrip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", processed[i]))
                i += 1
            bq_html, _, _ = render_markdown(
                "\n".join(bq_lines), context, topic_slugs, strip_first_h1=False
            )
            out.append(f"<blockquote>{bq_html}</blockquote>")
            continue

        # Lists
        if UL_RE.match(ln) or OL_RE.match(ln):
            list_html, i = parse_list_block(processed, i, context, topic_slugs)
            out.append(list_html)
            continue

        # Paragraph
        para_lines: list[str] = [st]
        i += 1
        while i < n:
            nxt = processed[i].strip()
            if (
                not nxt
                or re.match(r"^\x00BLK\d+\x00$", nxt)
                or ATX_HEADING_RE.match(processed[i])
                or HR_RE.match(nxt)
                or nxt.startswith(">")
                or UL_RE.match(processed[i])
                or OL_RE.match(processed[i])
                or IMG_ONLY_RE.match(nxt)
            ):
                break
            if "|" in processed[i] and i + 1 < n and is_table_separator(processed[i + 1]) is not None:
                break
            para_lines.append(nxt)
            i += 1
        out.append(f'<p>{render_inline(" ".join(para_lines), context, topic_slugs)}</p>')

    return "\n".join(out), toc, h1_title


STYLE_CSS = """/* Game-Editorial Artbook Theme — Video Game Design Research */
:root {
  color-scheme: light dark;
  --bg: #f2f4f8;
  --bg-elev: #ffffff;
  --bg-muted: #e6ebf2;
  --bg-stage: #0d1219;
  --border: #d5dce6;
  --text: #101622;
  --text-muted: #4b586c;
  --accent: #c2610c;
  --accent-2: #0284c7;
  --accent-ink: #ffffff;
  --accent-soft: #fff1e2;
  --accent-hover: #9a4a06;
  --code-bg: #e9eef5;
  --shadow: 0 1px 2px rgba(10, 16, 28, 0.06), 0 10px 28px rgba(10, 16, 28, 0.07);
  --shadow-lift: 0 4px 12px rgba(10, 16, 28, 0.08), 0 18px 38px rgba(10, 16, 28, 0.12);
  --font-display: "Space Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  --sidebar-w: 292px;
  --toc-w: 236px;
  --topbar-h: 58px;
  --target-size: 32px;
  --scrollbar-track: #e6ebf2;
  --scrollbar-thumb: #8a97ab;
  accent-color: var(--accent);
  scrollbar-color: var(--scrollbar-thumb) var(--scrollbar-track);
}

[data-theme="dark"] {
  --bg: #0c1016;
  --bg-elev: #141a23;
  --bg-muted: #1b2330;
  --bg-stage: #080b10;
  --border: #263142;
  --text: #edf1f7;
  --text-muted: #98a6ba;
  --accent: #f59e0b;
  --accent-2: #38bdf8;
  --accent-ink: #090d14;
  --accent-soft: #261e12;
  --accent-hover: #fbbf24;
  --code-bg: #18202c;
  --shadow: 0 2px 6px rgba(0, 0, 0, 0.42), 0 14px 34px rgba(0, 0, 0, 0.36);
  --shadow-lift: 0 6px 16px rgba(0, 0, 0, 0.5), 0 22px 44px rgba(0, 0, 0, 0.48);
  --scrollbar-track: #141a23;
  --scrollbar-thumb: #5b6a80;
}

/* Per-Book Signature Game Palettes (Zero Purple/Violet) */
[data-topic="point-and-click"] {
  --accent: #b85d00;
  --accent-2: #0f766e;
  --accent-ink: #ffffff;
  --accent-soft: #fef0e1;
  --accent-hover: #8f4700;
}
[data-theme="dark"] [data-topic="point-and-click"],
[data-theme="dark"][data-topic="point-and-click"] {
  --accent: #f59e0b;
  --accent-2: #2dd4bf;
  --accent-ink: #090d14;
  --accent-soft: #282012;
  --accent-hover: #fbbf24;
}

[data-topic="top-down-racing"] {
  --accent: #cf2e1d;
  --accent-2: #b45309;
  --accent-ink: #ffffff;
  --accent-soft: #fdebe8;
  --accent-hover: #a72214;
}
[data-theme="dark"] [data-topic="top-down-racing"],
[data-theme="dark"][data-topic="top-down-racing"] {
  --accent: #ff6b35;
  --accent-2: #fbbf24;
  --accent-ink: #090d14;
  --accent-soft: #2b1914;
  --accent-hover: #ff8c5e;
}

[data-topic="squad-tactics-shmup"] {
  --accent: #157f3c;
  --accent-2: #b45309;
  --accent-ink: #ffffff;
  --accent-soft: #e6f6ec;
  --accent-hover: #10632f;
}
[data-theme="dark"] [data-topic="squad-tactics-shmup"],
[data-theme="dark"][data-topic="squad-tactics-shmup"] {
  --accent: #34d399;
  --accent-2: #fbbf24;
  --accent-ink: #06140e;
  --accent-soft: #10261f;
  --accent-hover: #6ee7b7;
}

[data-topic="indie-marketing-publishing"] {
  --accent: #0369a1;
  --accent-2: #e11d48;
  --accent-ink: #ffffff;
  --accent-soft: #e6f4fc;
  --accent-hover: #075985;
}
[data-theme="dark"] [data-topic="indie-marketing-publishing"],
[data-theme="dark"][data-topic="indie-marketing-publishing"] {
  --accent: #38bdf8;
  --accent-2: #fb7185;
  --accent-ink: #061019;
  --accent-soft: #0f2433;
  --accent-hover: #7dd3fc;
}

[data-topic="deduction-and-metroidbrainias"] {
  --accent: #0d5c63;
  --accent-2: #b45309;
  --accent-ink: #ffffff;
  --accent-soft: #e6f5f5;
  --accent-hover: #09454a;
}
[data-theme="dark"] [data-topic="deduction-and-metroidbrainias"],
[data-theme="dark"][data-topic="deduction-and-metroidbrainias"] {
  --accent: #2dd4bf;
  --accent-2: #fbbf24;
  --accent-ink: #061414;
  --accent-soft: #0e2729;
  --accent-hover: #5eead4;
}

[data-topic="turn-based-tactics"] {
  --accent: #4f46e5;
  --accent-2: #d97706;
  --accent-ink: #ffffff;
  --accent-soft: #eef2ff;
  --accent-hover: #4338ca;
}
[data-theme="dark"] [data-topic="turn-based-tactics"],
[data-theme="dark"][data-topic="turn-based-tactics"] {
  --accent: #818cf8;
  --accent-2: #fbbf24;
  --accent-ink: #0b0d1f;
  --accent-soft: rgba(129, 140, 248, 0.16);
  --accent-hover: #a5b4fc;
}

@media (pointer: coarse) {
  :root { --target-size: 44px; }
}

@supports not (scrollbar-color: auto) {
  .sidebar, .toc-col, .table-wrap, .search-results {
    scrollbar-width: auto;
  }
  .sidebar::-webkit-scrollbar,
  .toc-col::-webkit-scrollbar,
  .table-wrap::-webkit-scrollbar,
  .search-results::-webkit-scrollbar {
    width: 10px;
    height: 10px;
  }
  .sidebar::-webkit-scrollbar-thumb,
  .toc-col::-webkit-scrollbar-thumb,
  .table-wrap::-webkit-scrollbar-thumb,
  .search-results::-webkit-scrollbar-thumb {
    background: var(--scrollbar-thumb);
  }
  .sidebar::-webkit-scrollbar-track,
  .toc-col::-webkit-scrollbar-track,
  .table-wrap::-webkit-scrollbar-track,
  .search-results::-webkit-scrollbar-track {
    background: var(--scrollbar-track);
  }
}

*, *::before, *::after { box-sizing: border-box; }
html {
  scroll-behavior: smooth;
  scroll-padding-top: calc(var(--topbar-h) + 18px + env(safe-area-inset-top, 0px));
}
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  line-height: 1.66;
  overflow-wrap: break-word;
  -webkit-font-smoothing: antialiased;
}
img, video { max-inline-size: 100%; block-size: auto; }
h1, h2, h3 { text-wrap: balance; }
:where(a, code) { overflow-wrap: anywhere; }

/* Progress Bar */
#progress-bar {
  position: fixed;
  top: 0;
  left: 0;
  height: 3px;
  width: 0%;
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  z-index: 1200;
  transition: width 60ms linear;
}

/* Top Bar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 1000;
  min-height: calc(var(--topbar-h) + env(safe-area-inset-top, 0px));
  background: color-mix(in srgb, var(--bg-elev) 88%, transparent);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: env(safe-area-inset-top, 0px) max(16px, env(safe-area-inset-right, 0px)) 0 max(16px, env(safe-area-inset-left, 0px));
  gap: 10px;
}
.topbar-left {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
  flex: 1 1 auto;
}
.brand {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 0.98rem;
  letter-spacing: -0.02em;
  color: var(--text);
  text-decoration: none;
  min-width: 0;
  white-space: nowrap;
}
.brand-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 7px;
  background: var(--accent);
  color: var(--accent-ink);
  flex-shrink: 0;
}
.brand-short { display: none; }
.brand-full { overflow: hidden; text-overflow: ellipsis; }
.brand:hover { color: var(--accent); }
.topbar-actions {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-shrink: 0;
}
.icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  min-block-size: var(--target-size);
  min-inline-size: var(--target-size);
  background: var(--bg-muted);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 6px 11px;
  font-size: 0.82rem;
  font-weight: 600;
  font-family: var(--font-sans);
  cursor: pointer;
  text-decoration: none;
  white-space: nowrap;
  transition: background-color 140ms ease, color 140ms ease, border-color 140ms ease, transform 140ms ease;
}
.icon-btn svg { flex-shrink: 0; }
.icon-btn:hover { background: var(--accent-soft); border-color: var(--border); color: var(--accent); }
.icon-btn:focus-visible,
.btn-primary:focus-visible,
.btn-secondary:focus-visible,
.hero-frame-btn:focus-visible,
.chapter-card:focus-visible,
.pager-card:focus-visible,
.table-wrap:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
.kbd {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  padding: 1px 5px;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 4px;
  color: var(--text-muted);
}
#menu-toggle { display: none; }

/* Shell Layout */
.layout {
  display: grid;
  grid-template-columns: var(--sidebar-w) minmax(0, 1fr) var(--toc-w);
  max-width: 1560px;
  margin: 0 auto;
  min-height: calc(100vh - var(--topbar-h));
  min-height: calc(100dvh - var(--topbar-h));
}
.layout.no-toc { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
.layout.catalog { display: block; max-width: 1180px; padding: 28px 22px 72px; }

/* Left Sidebar */
.sidebar-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(6, 9, 14, 0.62);
  backdrop-filter: blur(2px);
  z-index: 1090;
  opacity: 0;
  pointer-events: none;
  transition: opacity 180ms ease;
}
.sidebar-backdrop.open { opacity: 1; pointer-events: auto; }
.sidebar {
  position: sticky;
  top: var(--topbar-h);
  height: calc(100vh - var(--topbar-h));
  height: calc(100dvh - var(--topbar-h));
  overflow-y: auto;
  border-right: 1px solid var(--border);
  padding: 16px 12px max(36px, env(safe-area-inset-bottom, 0px));
  background: var(--bg-elev);
}
.sidebar-home {
  display: block;
  font-family: var(--font-display);
  font-size: 0.84rem;
  font-weight: 700;
  color: var(--text);
  text-decoration: none;
  padding: 6px 8px 12px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 12px;
  line-height: 1.3;
}
.sidebar-home:hover { color: var(--accent); }
.sidebar-group { margin-bottom: 8px; }
.sidebar-group summary {
  cursor: pointer;
  list-style: none;
  font-family: var(--font-display);
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
  padding: 7px 8px;
  border-radius: 6px;
}
.sidebar-group summary:hover { background: var(--bg-muted); color: var(--text); }
.sidebar-group summary::-webkit-details-marker { display: none; }
.sidebar-list { list-style: none; margin: 2px 0 8px; padding: 0; }
.sidebar-list a {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 6px 9px;
  font-size: 0.82rem;
  line-height: 1.35;
  color: var(--text-muted);
  text-decoration: none;
  border-radius: 7px;
  transition: background-color 120ms ease, color 120ms ease;
}
.sidebar-list a:hover { background: var(--bg-muted); color: var(--text); }
.sidebar-list a.active {
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 700;
}
.ch-num {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  font-weight: 600;
  line-height: 1.5;
  padding: 1px 5px;
  border-radius: 4px;
  background: var(--bg-muted);
  color: var(--text-muted);
  flex-shrink: 0;
  margin-top: 1px;
}
.sidebar-list a.active .ch-num {
  background: var(--accent);
  color: var(--accent-ink);
}
.sidebar-scorecard {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.81rem;
  font-weight: 700;
  color: var(--accent);
  text-decoration: none;
  padding: 8px 10px;
  border-radius: 8px;
  margin-bottom: 10px;
  background: var(--accent-soft);
  transition: transform 120ms ease, opacity 120ms ease;
}
.sidebar-scorecard:hover, .sidebar-scorecard.active {
  background: var(--accent);
  color: var(--accent-ink);
}

/* Main Reading Column */
.content-col {
  padding: 26px clamp(20px, 3.6vw, 48px) 84px;
  min-width: 0;
  width: 100%;
}
.article {
  max-width: 82ch;
  margin: 0 auto;
  font-family: var(--font-sans);
  font-size: 1.01rem;
  line-height: 1.72;
}
.article p, .article li { text-wrap: pretty; }
.breadcrumbs {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--text-muted);
  margin-bottom: 14px;
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
}
.breadcrumbs a { color: var(--accent); text-decoration: none; font-weight: 600; }
.breadcrumbs a:hover { text-decoration: underline; }

/* Chapter Hero Banner */
.chapter-hero {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  border-radius: 16px;
  overflow: hidden;
  background: #0d1219;
  box-shadow: var(--shadow-lift);
  margin-bottom: 30px;
  position: relative;
}
.chapter-hero-media {
  grid-area: 1 / 1;
  position: relative;
  min-height: 330px;
  background: #080b10;
  overflow: hidden;
}
.chapter-hero-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 28%;
  display: block;
  cursor: zoom-in;
  transition: transform 420ms ease;
}
.chapter-hero:hover .chapter-hero-img { transform: scale(1.025); }
.chapter-hero-media::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: linear-gradient(
    180deg,
    rgba(8, 11, 16, 0.06) 0%,
    rgba(8, 11, 16, 0.16) 36%,
    rgba(8, 11, 16, 0.68) 64%,
    rgba(8, 11, 16, 0.96) 100%
  );
}
.hero-frame-btn {
  position: absolute;
  top: 12px;
  right: 12px;
  z-index: 3;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-block-size: 32px;
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(8, 11, 16, 0.72);
  backdrop-filter: blur(8px);
  color: #f1f5f9;
  font-family: var(--font-sans);
  font-size: 0.74rem;
  font-weight: 600;
  cursor: pointer;
  transition: background-color 140ms ease, transform 140ms ease;
}
.hero-frame-btn:hover { background: rgba(8, 11, 16, 0.92); transform: translateY(-1px); }
.hero-frame-tag {
  font-family: var(--font-mono);
  font-size: 0.64rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #cbd5e1;
}
.hero-frame-game { color: #ffffff; max-width: 24ch; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.chapter-hero-body {
  grid-area: 1 / 1;
  align-self: end;
  position: relative;
  z-index: 2;
  padding: clamp(190px, 24vw, 280px) 28px 24px;
  pointer-events: none;
}
.chapter-hero-body a, .chapter-hero-body button { pointer-events: auto; }
.chapter-kicker {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #fbbf24;
  margin-bottom: 8px;
}
[data-topic="top-down-racing"] .chapter-kicker { color: #ff9a6c; }
[data-topic="squad-tactics-shmup"] .chapter-kicker { color: #6ee7b7; }
[data-topic="indie-marketing-publishing"] .chapter-kicker { color: #7dd3fc; }
.chapter-hero-body h1 {
  font-family: var(--font-display);
  font-size: clamp(1.5rem, 1.15rem + 1.5vw, 2.25rem);
  line-height: 1.16;
  letter-spacing: -0.025em;
  color: #f8fafc;
  margin: 0 0 14px;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.55);
}
.article-meta {
  font-family: var(--font-mono);
  font-size: 0.76rem;
  color: var(--text-muted);
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.meta-chip {
  display: inline-flex;
  align-items: center;
  padding: 4px 10px;
  border-radius: 6px;
  background: var(--bg-muted);
  color: var(--text-muted);
  font-size: 0.74rem;
  font-weight: 600;
  text-decoration: none;
}
.chapter-hero .meta-chip {
  background: rgba(255, 255, 255, 0.12);
  color: #e2e8f0;
  backdrop-filter: blur(4px);
}
.chapter-hero a.meta-link:hover { background: rgba(255, 255, 255, 0.22); color: #ffffff; }
.article .meta-link { color: var(--accent); text-decoration: none; }

/* Article Typography & Elements */
.article h2, .article h3, .article h4, .article h5 {
  font-family: var(--font-display);
  letter-spacing: -0.02em;
  line-height: 1.26;
  margin-top: 2.15em;
  margin-bottom: 0.65em;
}
.article h2 {
  font-size: clamp(1.28rem, 1.1rem + 0.55vw, 1.56rem);
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
}
.article h3 { font-size: clamp(1.08rem, 1rem + 0.3vw, 1.24rem); }
.article h4 { font-size: 1.02rem; }
.article .anchor {
  color: var(--text-muted);
  text-decoration: none;
  opacity: 0;
  margin-left: 6px;
  font-weight: 400;
  font-size: 0.85em;
  transition: opacity 120ms ease;
}
.article h2:hover .anchor, .article h3:hover .anchor, .article h4:hover .anchor { opacity: 0.75; }
.article a { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1.5px; }
.article a:hover { color: var(--accent-hover); }
.article p, .article ul, .article ol, .article blockquote { margin-top: 0; margin-bottom: 1.18em; }
.article li { margin-bottom: 0.38em; }
.article blockquote {
  margin-left: 0;
  margin-right: 0;
  padding: 14px 18px;
  border-left: 4px solid var(--accent);
  background: var(--bg-elev);
  border-radius: 0 10px 10px 0;
  color: var(--text-muted);
  box-shadow: var(--shadow);
}
.article hr { border: 0; border-top: 1px solid var(--border); margin: 2.2em 0; }
.article code {
  font-family: var(--font-mono);
  font-size: 0.85em;
  background: var(--code-bg);
  padding: 2px 5px;
  border-radius: 5px;
}
.code-block {
  font-family: var(--font-mono);
  font-size: 0.83rem;
  line-height: 1.55;
  background: #0f151f;
  color: #e6edf6;
  border-radius: 12px;
  padding: 16px 18px;
  overflow-x: auto;
  margin: 1.4em 0;
  box-shadow: var(--shadow);
}
.code-block code { background: none; color: inherit; padding: 0; font-size: inherit; }

/* Tables */
.table-wrap {
  overflow-x: auto;
  margin: 1.6em 0;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--bg-elev);
  box-shadow: var(--shadow);
  -webkit-overflow-scrolling: touch;
}
.article table { width: 100%; border-collapse: collapse; font-family: var(--font-sans); font-size: 0.86rem; line-height: 1.5; }
.article th, .article td { padding: 11px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }
.article thead th {
  background: var(--bg-muted);
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 0.8rem;
  letter-spacing: 0.02em;
}
.article tbody tr:last-child td { border-bottom: 0; }
.article tbody tr:hover td { background: var(--accent-soft); }

/* Figures & Mermaid */
.doc-figure {
  margin: 1.9em 0;
  padding: 10px;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 14px;
  box-shadow: var(--shadow);
  text-align: center;
}
.doc-figure img {
  width: 100%;
  max-width: 100%;
  height: auto;
  background: #0d1219;
  border-radius: 9px;
  display: block;
  margin: 0 auto;
  cursor: zoom-in;
  transition: transform 220ms ease;
}
.doc-figure img:hover { transform: scale(1.008); }
.doc-figure figcaption {
  font-family: var(--font-sans);
  font-size: 0.82rem;
  color: var(--text-muted);
  margin-top: 10px;
  text-align: left;
  line-height: 1.5;
  padding: 0 4px 2px;
}
.mermaid-card {
  margin: 1.8em 0;
  padding: 18px 14px;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 14px;
  overflow-x: auto;
  box-shadow: var(--shadow);
  text-align: center;
}
.mermaid-card pre.mermaid { margin: 0; font-family: var(--font-sans); background: none; }
.math-display { overflow-x: auto; padding: 10px 0; text-align: center; }

/* Right Rail TOC */
.toc-col {
  position: sticky;
  top: var(--topbar-h);
  height: calc(100vh - var(--topbar-h));
  height: calc(100dvh - var(--topbar-h));
  overflow-y: auto;
  padding: 26px 16px 36px 8px;
  font-size: 0.8rem;
}
.toc-title {
  font-family: var(--font-display);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  font-size: 0.7rem;
  color: var(--text-muted);
  margin-bottom: 10px;
  padding-left: 10px;
}
.toc-list { list-style: none; padding: 0; margin: 0; border-left: 1px solid var(--border); }
.toc-list a {
  display: block;
  padding: 4px 10px;
  color: var(--text-muted);
  text-decoration: none;
  line-height: 1.35;
  border-left: 2px solid transparent;
  margin-left: -1px;
  transition: color 120ms ease, border-color 120ms ease;
}
.toc-list a.lvl-3 { padding-left: 22px; font-size: 0.76rem; }
.toc-list a:hover, .toc-list a.active { color: var(--accent); border-left-color: var(--accent); font-weight: 600; }

/* Illustrated Prev / Next Chapter Cards */
.pager {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-top: 48px;
  padding-top: 24px;
  border-top: 1px solid var(--border);
}
.pager-card {
  display: grid;
  grid-template-columns: 96px minmax(0, 1fr);
  gap: 12px;
  align-items: center;
  padding: 10px;
  border-radius: 12px;
  background: var(--bg-elev);
  box-shadow: var(--shadow);
  text-decoration: none;
  color: var(--text);
  transition: transform 160ms ease, box-shadow 160ms ease;
}
.pager-card.next { grid-template-columns: minmax(0, 1fr) 96px; text-align: right; }
.pager-card:hover { transform: translateY(-2px); box-shadow: var(--shadow-lift); }
.pager-thumb {
  width: 96px;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 7px;
  display: block;
  background: #0d1219;
}
.pager-copy { min-width: 0; }
.pager-label {
  font-family: var(--font-mono);
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
}
.pager-title {
  font-family: var(--font-display);
  font-size: 0.88rem;
  font-weight: 700;
  line-height: 1.28;
  margin-top: 3px;
  color: var(--text);
}
.pager-card:hover .pager-title { color: var(--accent); }

/* Buttons & Badges */
.hero-actions { display: flex; flex-wrap: wrap; gap: 10px; }
.btn-primary, .btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  min-block-size: var(--target-size);
  padding: 10px 18px;
  border-radius: 9px;
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 0.9rem;
  text-decoration: none;
  transition: transform 140ms ease, background-color 140ms ease, opacity 140ms ease;
}
.btn-primary {
  background: var(--accent);
  color: var(--accent-ink);
}
.btn-primary:hover { background: var(--accent-hover); color: var(--accent-ink); transform: translateY(-1px); }
.btn-secondary {
  background: var(--bg-muted);
  color: var(--text);
}
.btn-secondary:hover { background: var(--accent-soft); color: var(--accent); transform: translateY(-1px); }
.topic-hero .btn-secondary,
.catalog-hero .btn-secondary {
  background: rgba(255, 255, 255, 0.14);
  color: #f8fafc;
  backdrop-filter: blur(6px);
}
.topic-hero .btn-secondary:hover,
.catalog-hero .btn-secondary:hover {
  background: rgba(255, 255, 255, 0.24);
  color: #ffffff;
}

.cat-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent);
  background: var(--accent-soft);
  border-radius: 6px;
  padding: 4px 9px;
  margin-bottom: 10px;
}
.topic-hero .cat-badge {
  background: var(--accent);
  color: var(--accent-ink);
}

/* Topic Landing Page */
.topic-landing {
  max-width: 1080px;
  margin: 0 auto;
  font-family: var(--font-sans);
}
.topic-hero {
  border-radius: 18px;
  overflow: hidden;
  background: #0d1219;
  box-shadow: var(--shadow-lift);
  margin-bottom: 22px;
}
.topic-hero-stage {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  position: relative;
}
.topic-hero-bg {
  grid-area: 1 / 1;
  width: 100%;
  height: 100%;
  min-height: 360px;
  object-fit: cover;
  object-position: center 30%;
  display: block;
}
.topic-hero-scrim {
  grid-area: 1 / 1;
  background: linear-gradient(
    98deg,
    rgba(8, 11, 16, 0.96) 0%,
    rgba(8, 11, 16, 0.84) 48%,
    rgba(8, 11, 16, 0.28) 100%
  ), linear-gradient(180deg, rgba(8, 11, 16, 0.05) 0%, rgba(8, 11, 16, 0.82) 100%);
  pointer-events: none;
}
.topic-hero-copy {
  grid-area: 1 / 1;
  position: relative;
  z-index: 2;
  padding: clamp(28px, 4vw, 44px) clamp(20px, 3.8vw, 40px) clamp(24px, 3vw, 34px);
  align-self: end;
  max-width: 720px;
}
.topic-hero-copy h1 {
  font-family: var(--font-display);
  font-size: clamp(1.65rem, 1.2rem + 1.8vw, 2.55rem);
  line-height: 1.12;
  letter-spacing: -0.025em;
  color: #f8fafc;
  margin: 0 0 12px;
}
.topic-hero-copy .lead {
  font-size: clamp(0.95rem, 0.9rem + 0.2vw, 1.08rem);
  color: #cbd5e1;
  line-height: 1.55;
  margin: 0 0 22px;
}
.topic-hero-meta {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  color: #e2e8f0;
  margin-left: 8px;
  vertical-align: middle;
}
.hero-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
  padding: 10px 12px 12px;
  background: #0a0e14;
}
.hero-strip-item {
  position: relative;
  border-radius: 9px;
  overflow: hidden;
  aspect-ratio: 16 / 9;
  background: #121822;
}
.hero-strip-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  cursor: zoom-in;
  transition: transform 280ms ease;
}
.hero-strip-item:hover img { transform: scale(1.05); }
.hero-strip-cap {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 18px 8px 6px;
  font-size: 0.7rem;
  font-weight: 700;
  color: #f8fafc;
  background: linear-gradient(180deg, transparent, rgba(6, 9, 14, 0.88));
  pointer-events: none;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* HUD Telemetry Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(142px, 100%), 1fr));
  gap: 10px;
  margin: 0 0 34px;
}
.stat-card {
  background: var(--bg-elev);
  border-radius: 12px;
  padding: 14px 16px;
  box-shadow: var(--shadow);
}
.stat-val {
  font-family: var(--font-mono);
  font-size: 1.4rem;
  font-weight: 700;
  color: var(--accent);
  line-height: 1.15;
  font-variant-numeric: tabular-nums;
}
.stat-lbl {
  font-family: var(--font-sans);
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--text-muted);
  margin-top: 4px;
}

.part-heading {
  font-family: var(--font-display);
  font-size: clamp(1.18rem, 1.05rem + 0.45vw, 1.42rem);
  letter-spacing: -0.02em;
  margin: 34px 0 14px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.part-count {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--text-muted);
  white-space: nowrap;
}

/* Illustrated Chapter Cards */
.chapter-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(275px, 100%), 1fr));
  gap: 16px;
  margin: 12px 0 30px;
}
.chapter-card {
  display: flex;
  flex-direction: column;
  background: var(--bg-elev);
  border-radius: 13px;
  overflow: hidden;
  text-decoration: none;
  color: var(--text);
  box-shadow: var(--shadow);
  transition: transform 180ms ease, box-shadow 180ms ease;
}
.chapter-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-lift);
}
.chapter-card-media {
  position: relative;
  aspect-ratio: 16 / 9;
  background: #0d1219;
  overflow: hidden;
}
.chapter-card-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 30%;
  display: block;
  transition: transform 360ms ease;
}
.chapter-card:hover .chapter-card-media img { transform: scale(1.06); }
.chapter-card-media::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(8, 11, 16, 0) 46%, rgba(8, 11, 16, 0.78) 100%);
  pointer-events: none;
}
.chapter-card-num {
  position: absolute;
  top: 9px;
  left: 9px;
  z-index: 2;
  font-family: var(--font-mono);
  font-size: 0.7rem;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 5px;
  background: rgba(8, 11, 16, 0.8);
  color: #f8fafc;
  backdrop-filter: blur(4px);
}
.chapter-card-game {
  position: absolute;
  left: 10px;
  right: 10px;
  bottom: 7px;
  z-index: 2;
  font-family: var(--font-mono);
  font-size: 0.68rem;
  font-weight: 600;
  color: #f1f5f9;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.chapter-card-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 13px 15px 14px;
}
.chapter-card-title {
  font-family: var(--font-display);
  font-size: 0.94rem;
  font-weight: 700;
  line-height: 1.32;
  color: var(--text);
}
.chapter-card:hover .chapter-card-title { color: var(--accent); }
.chapter-card-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 0.71rem;
  color: var(--text-muted);
  margin-top: 12px;
  padding-top: 9px;
  border-top: 1px solid var(--border);
}

/* Catalog Page Showcase */
.catalog-hero {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
  gap: 28px;
  align-items: center;
  background: #0d1219;
  color: #f8fafc;
  border-radius: 20px;
  padding: clamp(24px, 3.6vw, 40px);
  box-shadow: var(--shadow-lift);
  margin-bottom: 36px;
}
.catalog-hero h1 {
  font-family: var(--font-display);
  font-size: clamp(1.85rem, 1.3rem + 2vw, 2.85rem);
  line-height: 1.08;
  letter-spacing: -0.03em;
  margin: 0 0 14px;
  color: #ffffff;
}
.catalog-hero .lead {
  font-size: clamp(0.95rem, 0.9rem + 0.18vw, 1.05rem);
  line-height: 1.6;
  color: #cbd5e1;
  margin: 0 0 20px;
}
.catalog-kpis {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  margin-bottom: 22px;
  font-family: var(--font-mono);
}
.catalog-kpi-val { display: block; font-size: 1.25rem; font-weight: 700; color: #f59e0b; line-height: 1.1; }
.catalog-kpi-lbl { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; color: #94a3b8; }
.catalog-mosaic {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}
.mosaic-tile {
  position: relative;
  aspect-ratio: 16 / 10;
  border-radius: 10px;
  overflow: hidden;
  display: block;
  background: #161d29;
}
.mosaic-tile img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 360ms ease;
}
.mosaic-tile:hover img { transform: scale(1.07); }
.mosaic-label {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 18px 8px 6px;
  font-family: var(--font-mono);
  font-size: 0.64rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #ffffff;
  background: linear-gradient(180deg, transparent, rgba(6, 9, 14, 0.88));
}

.section-title {
  font-family: var(--font-display);
  font-size: clamp(1.3rem, 1.1rem + 0.6vw, 1.65rem);
  letter-spacing: -0.02em;
  margin: 28px 0 6px;
}
.cat-lead { color: var(--text-muted); margin: 0 0 18px; font-size: 0.94rem; max-width: 72ch; }

/* Visual Book Showcase Cards on Catalog */
.topic-card {
  display: grid;
  grid-template-columns: minmax(0, 390px) minmax(0, 1fr);
  background: var(--bg-elev);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: var(--shadow);
  margin-bottom: 22px;
  transition: transform 180ms ease, box-shadow 180ms ease;
}
.topic-card:hover { transform: translateY(-2px); box-shadow: var(--shadow-lift); }
.topic-card-media {
  display: flex;
  flex-direction: column;
  gap: 4px;
  background: #0a0e14;
  padding: 6px;
}
.topic-card-cover {
  display: block;
  aspect-ratio: 16 / 9;
  border-radius: 9px;
  overflow: hidden;
  background: #141a23;
}
.topic-card-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 360ms ease;
}
.topic-card:hover .topic-card-cover img { transform: scale(1.04); }
.topic-card-strip {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4px;
}
.topic-card-strip img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 5px;
  display: block;
}
.topic-card-body {
  padding: 22px 26px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-width: 0;
}
.topic-card-body h2 {
  font-family: var(--font-display);
  margin: 0 0 8px;
  font-size: clamp(1.2rem, 1.05rem + 0.5vw, 1.48rem);
  line-height: 1.2;
}
.topic-card-body h2 a { color: var(--text); text-decoration: none; }
.topic-card-body h2 a:hover { color: var(--accent); }
.topic-card-desc { color: var(--text-muted); margin: 0 0 14px; font-size: 0.92rem; line-height: 1.55; }
.topic-card .article-meta { margin: 0 0 18px; }

/* Bound Book Covers & Edition Downloads */
.topic-hero-inner {
  grid-area: 1 / 1;
  position: relative;
  z-index: 2;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 216px;
  gap: clamp(18px, 3vw, 34px);
  align-items: end;
  padding: clamp(26px, 3.8vw, 42px) clamp(20px, 3.8vw, 40px) clamp(22px, 3vw, 32px);
}
.topic-hero-inner .topic-hero-copy {
  grid-area: auto;
  padding: 0;
  max-width: 680px;
}
.topic-hero-cover {
  justify-self: end;
  align-self: center;
  width: 216px;
}
.book-cover-3d {
  display: block;
  width: 100%;
  height: auto;
  aspect-ratio: 7 / 10;
  object-fit: cover;
  border-radius: 4px 8px 8px 4px;
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow:
    -6px 0 12px rgba(0, 0, 0, 0.35) inset,
    0 18px 42px rgba(0, 0, 0, 0.62),
    0 4px 10px rgba(0, 0, 0, 0.35);
  cursor: zoom-in;
  transition: transform 240ms cubic-bezier(0.22, 1, 0.36, 1), box-shadow 240ms ease;
}
.book-cover-3d:hover {
  transform: translateY(-4px) scale(1.02);
  box-shadow:
    -6px 0 12px rgba(0, 0, 0, 0.35) inset,
    0 24px 48px rgba(0, 0, 0, 0.72);
}
.topic-card-media.has-book-cover {
  display: grid;
  grid-template-columns: 174px minmax(0, 1fr);
  gap: 8px;
  padding: 10px;
  align-items: center;
}
.topic-card-book {
  display: block;
  width: 100%;
  aspect-ratio: 7 / 10;
  border-radius: 4px 7px 7px 4px;
  overflow: hidden;
  background: #141a23;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45);
}
.topic-card-book img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  transition: transform 320ms ease;
}
.topic-card:hover .topic-card-book img { transform: scale(1.03); }
.topic-card-media.has-book-cover .topic-card-strip {
  grid-template-columns: 1fr;
  grid-template-rows: repeat(3, minmax(0, 1fr));
  gap: 5px;
  height: 248px;
}
.topic-card-media.has-book-cover .topic-card-strip img {
  width: 100%;
  height: 100%;
  aspect-ratio: auto;
  object-fit: cover;
}
.sidebar-downloads {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  margin: 0 0 12px;
}
.sidebar-dl-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  padding: 6px 8px;
  border-radius: 7px;
  border: 1px solid var(--border);
  background: var(--bg-elev);
  color: var(--text);
  font-family: var(--font-mono);
  font-size: 0.7rem;
  font-weight: 700;
  text-decoration: none;
  transition: border-color 140ms ease, color 140ms ease, background-color 140ms ease;
}
.sidebar-dl-btn:hover {
  border-color: var(--accent);
  color: var(--accent);
  background: var(--accent-soft);
}
.btn-dl {
  background: var(--accent-2);
  color: #ffffff;
}
.btn-dl:hover {
  filter: brightness(0.92);
  color: #ffffff;
  transform: translateY(-1px);
}
.topic-hero .btn-dl {
  background: rgba(255, 255, 255, 0.92);
  color: #0d1219;
}
.topic-hero .btn-dl:hover {
  background: #ffffff;
  color: #0d1219;
}

/* Search Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(8, 11, 16, 0.65);
  backdrop-filter: blur(4px);
  z-index: 2000;
  display: none;
  align-items: flex-start;
  justify-content: center;
  padding-top: 10vh;
}
.modal-backdrop.open { display: flex; }
.search-modal {
  width: min(680px, 92vw);
  max-height: 76vh;
  max-height: 76dvh;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 14px;
  box-shadow: var(--shadow-lift);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}
.search-input-wrap { padding: 14px 16px; border-bottom: 1px solid var(--border); display: flex; gap: 8px; }
#search-input {
  flex: 1;
  min-width: 0;
  font-size: 1rem;
  font-family: inherit;
  background: var(--bg-muted);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 9px 12px;
}
#search-input:focus { outline: 2px solid var(--accent); border-color: transparent; }
.search-results { overflow-y: auto; padding: 8px 10px 14px; }
.search-item {
  display: block;
  padding: 10px 12px;
  border-radius: 8px;
  text-decoration: none;
  color: var(--text);
}
.search-item:hover { background: var(--accent-soft); }
.search-item-title { font-weight: 700; font-size: 0.92rem; color: var(--accent); }
.search-item-snip { font-size: 0.82rem; color: var(--text-muted); margin-top: 3px; line-height: 1.4; }
.search-empty { padding: 20px; text-align: center; color: var(--text-muted); font-size: 0.9rem; }

/* Lightbox */
.lightbox {
  position: fixed;
  inset: 0;
  background: rgba(5, 8, 12, 0.92);
  z-index: 2500;
  display: none;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  padding: 20px;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 94vw; max-height: 80dvh; border-radius: 8px; box-shadow: 0 12px 48px rgba(0, 0, 0, 0.65); }
.lightbox-cap { color: #e2e8f0; font-size: 0.86rem; margin-top: 12px; max-width: 80ch; text-align: center; line-height: 1.5; }

.site-footer {
  text-align: center;
  font-size: 0.8rem;
  color: var(--text-muted);
  padding: 28px 12px;
  border-top: 1px solid var(--border);
  margin-top: 40px;
}
.site-footer a { color: var(--accent); }

/* Responsive Breakpoints */
@media (max-width: 1180px) {
  .layout, .layout.no-toc { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
  .toc-col { display: none; }
}
@media (max-width: 960px) {
  .catalog-hero { grid-template-columns: minmax(0, 1fr); }
  .topic-card { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 860px) {
  #menu-toggle { display: inline-flex; }
  .layout, .layout.no-toc { grid-template-columns: minmax(0, 1fr); }
  .content-col { width: 100%; padding: 16px 14px 56px; }
  .layout.catalog { padding: 16px 14px 56px; }
  .sidebar {
    position: fixed;
    top: var(--topbar-h);
    left: 0;
    width: min(320px, 86vw);
    height: calc(100vh - var(--topbar-h));
    height: calc(100dvh - var(--topbar-h));
    z-index: 1100;
    transform: translateX(-100%);
    transition: transform 200ms cubic-bezier(0.22, 1, 0.36, 1);
    box-shadow: var(--shadow-lift);
  }
  .sidebar.open { transform: translateX(0); }
  .pager { grid-template-columns: 1fr; }
  .kbd { display: none; }
}
@media (max-width: 680px) {
  .chapter-hero-media {
    grid-area: auto;
    min-height: 0;
    aspect-ratio: 16 / 9;
  }
  .chapter-hero-media::after {
    background: linear-gradient(180deg, rgba(8, 11, 16, 0) 58%, #0e131b 100%);
  }
  .chapter-hero-body {
    grid-area: auto;
    padding: 14px 16px 18px;
    background: #0e131b;
  }
  .chapter-hero-body h1 { font-size: 1.38rem; margin-bottom: 12px; }
  .hero-frame-tag { display: none; }
  .hero-frame-game { max-width: 18ch; }
  .topic-hero-bg { min-height: 220px; grid-area: auto; aspect-ratio: 16 / 9; height: auto; }
  .topic-hero-scrim { display: none; }
  .topic-hero-inner { grid-area: auto; grid-template-columns: minmax(0, 1fr); gap: 16px; padding: 18px 16px 20px; background: #0e131b; }
  .topic-hero-cover { justify-self: center; width: 156px; order: -1; }
  .topic-hero-copy { grid-area: auto; padding: 18px 16px 20px; background: #0e131b; }
  .topic-hero-inner .topic-hero-copy { padding: 0; background: transparent; }
  .topic-card-media.has-book-cover { grid-template-columns: 120px minmax(0, 1fr); }
  .topic-hero-meta { margin-left: 0; margin-top: 4px; display: flex; }
  .hero-strip { padding: 8px 10px 10px; gap: 6px; }
  .hero-strip-cap { display: none; }
  .topic-card-body { padding: 18px 16px; }
  .pager-card { grid-template-columns: 74px minmax(0, 1fr); }
  .pager-card.next { grid-template-columns: minmax(0, 1fr) 74px; }
  .pager-thumb { width: 74px; }
}
@media (max-width: 640px) {
  .topbar {
    padding: env(safe-area-inset-top, 0px) max(10px, env(safe-area-inset-right, 0px)) 0 max(10px, env(safe-area-inset-left, 0px));
    gap: 6px;
  }
  .topbar-left { gap: 6px; }
  .topbar-actions { gap: 4px; }
  .icon-btn { padding: 6px 8px; }
  .topbar .btn-label { display: none; }
  .brand-full { display: none; }
  .brand-short { display: inline; font-size: 0.9rem; overflow: hidden; text-overflow: ellipsis; }
}
@media (max-width: 390px) {
  .brand-short { display: none; }
}
@media print {
  .topbar, .sidebar, .sidebar-backdrop, .toc-col, #progress-bar, .pager, .modal-backdrop, .lightbox, .hero-frame-btn { display: none !important; }
  .layout, .layout.no-toc { display: block; }
  .content-col { padding: 0; }
  body { background: #fff; color: #000; }
}

/* Interactive Scorecard */
:root { --sc-c1: #b85d00; --sc-c2: #0f766e; --sc-ok: #15803d; --sc-bad: #b91c1c; --sc-warn: #a16207; }
[data-theme="dark"] { --sc-c1: #f59e0b; --sc-c2: #2dd4bf; --sc-ok: #4ade80; --sc-bad: #f87171; --sc-warn: #facc15; }
.sc-wrap { max-width: 1260px; margin: 0 auto; font-family: var(--font-sans); }
.sc-wrap a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
.sc-wrap a:hover { color: var(--accent-hover); }
.sc-card {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 18px 20px;
  box-shadow: var(--shadow);
  margin-bottom: 16px;
}
.sc-head-row { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 12px; }
.sc-head-row > div:first-child { flex: 1 1 320px; min-width: 0; }
.sc-head-row h1 { font-family: var(--font-display); margin: 4px 0 6px; font-size: clamp(1.4rem, 1.15rem + 1vw, 2rem); line-height: 1.18; }
.sc-meta-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(170px, 100%), 1fr)); gap: 10px; margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--border); }
.sc-label { display: flex; flex-direction: column; gap: 4px; font-size: 0.78rem; color: var(--text-muted); font-weight: 600; }
.sc-input, .sc-select, .sc-textarea {
  font-family: inherit;
  font-size: 0.86rem;
  color: var(--text);
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 7px 9px;
  max-width: 100%;
}
.sc-input:focus, .sc-select:focus, .sc-textarea:focus { outline: 2px solid var(--accent); border-color: transparent; }
.sc-toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 12px; font-size: 0.8rem; }
.sc-grid { display: grid; grid-template-columns: minmax(0, 420px) minmax(0, 1fr); gap: 18px; align-items: start; }
.sc-sticky { position: sticky; top: calc(var(--topbar-h) + 14px); }
.sc-score-big { font-family: var(--font-mono); font-size: 2.5rem; font-weight: 700; line-height: 1.05; font-variant-numeric: tabular-nums; }
.sc-tier { display: inline-block; padding: 4px 11px; border-radius: 999px; font-size: 0.8rem; font-weight: 700; border: 1.5px solid var(--border); }
.sc-kpis { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--border); text-align: center; }
.sc-kpi { background: var(--bg); border: 1px solid var(--border); border-radius: 8px; padding: 8px 6px; }
.sc-kpi-val { font-family: var(--font-mono); font-size: 0.96rem; font-weight: 700; font-variant-numeric: tabular-nums; }
.sc-kpi-lbl { font-size: 0.72rem; color: var(--text-muted); }
.sc-legend { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; font-size: 0.78rem; margin-top: 8px; }
.sc-swatch { display: inline-block; width: 11px; height: 11px; border-radius: 2px; margin-right: 4px; vertical-align: middle; }
.sc-radar { width: 100%; max-width: 390px; display: block; margin: 0 auto; }
.sc-bar-row { margin-bottom: 9px; font-size: 0.79rem; }
.sc-bar-head { display: flex; justify-content: space-between; gap: 8px; margin-bottom: 3px; }
.sc-bar-track { position: relative; height: 8px; border-radius: 999px; background: var(--bg); border: 1px solid var(--border); overflow: hidden; }
.sc-bar-bench { position: absolute; left: 0; top: 0; bottom: 0; opacity: 0.5; background: var(--sc-c2); }
.sc-bar-cur { position: absolute; left: 0; top: 18%; height: 64%; border-radius: 999px; background: var(--sc-c1); }
.sc-pillar { background: var(--bg-elev); border: 1px solid var(--border); border-radius: 12px; margin-bottom: 10px; overflow: hidden; }
.sc-pillar summary {
  cursor: pointer;
  list-style: none;
  padding: 12px 15px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  font-size: 0.9rem;
  font-weight: 600;
}
.sc-pillar summary::-webkit-details-marker { display: none; }
.sc-pillar summary:hover { background: var(--bg-muted); }
.sc-pillar-body { padding: 12px 15px 15px; border-top: 1px solid var(--border); }
.sc-anchors { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 12px; font-size: 0.78rem; }
.sc-anchor-box { background: var(--bg); border: 1px solid var(--border); border-radius: 7px; padding: 8px 10px; color: var(--text-muted); line-height: 1.4; }
.sc-sub-row { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 8px; font-size: 0.82rem; }
.sc-slider-wrap { display: flex; align-items: center; gap: 8px; width: 175px; flex-shrink: 0; }
.sc-slider-wrap input[type="range"] { flex: 1; accent-color: var(--accent); }
.sc-rf-item { display: flex; align-items: flex-start; gap: 9px; padding: 10px; border: 1px solid var(--border); border-radius: 8px; background: var(--bg); margin-bottom: 8px; cursor: pointer; font-size: 0.82rem; }
.sc-rf-item:hover { border-color: var(--sc-bad); }
.sc-table { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
.sc-table th, .sc-table td { padding: 8px 10px; border-bottom: 1px solid var(--border); }
.sc-table tbody tr { cursor: pointer; }
.sc-table tbody tr:hover, .sc-table tbody tr.sc-active { background: var(--accent-soft); }
.sc-toast { font-size: 0.8rem; color: var(--sc-ok); font-weight: 600; margin-top: 8px; min-height: 1.1em; }
.sc-btn-sm { padding: 6px 10px; min-block-size: var(--target-size); border-radius: 7px; font-size: 0.78rem; font-weight: 700; border: 1px solid var(--border); background: var(--bg-muted); color: var(--text); cursor: pointer; }
.sc-btn-sm:hover { border-color: var(--accent); color: var(--accent); }
.sc-btn-pri { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.sc-btn-pri:hover { background: var(--accent-hover); color: var(--accent-ink); }
.sc-btn-del { color: var(--sc-bad); }
@media (max-width: 980px) {
  .sc-grid { grid-template-columns: minmax(0, 1fr); }
  .sc-sticky { position: static; }
  .sc-anchors { grid-template-columns: 1fr; }
  .sc-sub-row { flex-direction: column; align-items: stretch; gap: 4px; }
  .sc-slider-wrap { width: 100%; }
}
.ta-wrap { max-width: 1380px; margin: 0 auto; font-family: var(--font-sans); }
.ta-controls { display: grid; grid-template-columns: repeat(auto-fit, minmax(155px, 1fr)); gap: 10px; margin-top: 12px; }
.ta-presets { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--border); font-size: 0.78rem; }
.ta-presets-lbl { font-weight: 700; color: var(--text-muted); margin-right: 4px; text-transform: uppercase; letter-spacing: 0.04em; font-size: 0.7rem; }
.ta-preset-btn { background: var(--bg); color: var(--text); border: 1px solid var(--border); border-radius: 999px; padding: 4px 11px; font-size: 0.75rem; font-weight: 600; cursor: pointer; }
.ta-preset-btn:hover { border-color: #e10600; color: #e10600; }
.ta-toggles { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--border); font-size: 0.8rem; }
.ta-check { display: inline-flex; align-items: center; gap: 6px; padding: 5px 10px; border-radius: 7px; border: 1px solid var(--border); background: var(--bg); cursor: pointer; font-weight: 600; color: var(--text); }
.ta-check input { accent-color: #e10600; }
.ta-speed-group { display: inline-flex; border: 1px solid var(--border); border-radius: 7px; overflow: hidden; margin-left: auto; }
.ta-speed-btn { background: var(--bg); color: var(--text-muted); border: 0; border-right: 1px solid var(--border); padding: 6px 10px; font-size: 0.77rem; font-weight: 700; cursor: pointer; }
.ta-speed-btn:last-child { border-right: 0; }
.ta-speed-btn.active { background: #e10600; color: #fff; }
.ta-kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 10px; margin-bottom: 16px; }
.ta-kpi { background: var(--bg-elev); border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; }
.ta-kpi-val { font-size: 1.45rem; font-weight: 800; line-height: 1.1; font-variant-numeric: tabular-nums; }
.ta-kpi-lbl { font-size: 0.74rem; color: var(--text-muted); margin-top: 2px; }
.ta-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }
.ta-card { background: #111827; border: 1px solid #1f2937; border-radius: 12px; overflow: hidden; color: #f1f5f9; box-shadow: 0 8px 24px rgba(0,0,0,0.22); display: flex; flex-direction: column; }
.ta-card-bar { height: 4px; background: #e10600; }
.ta-card-head { padding: 12px 14px 8px; }
.ta-card-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 4px; }
.ta-kicker { font-family: var(--font-mono, ui-monospace, monospace); font-size: 0.68rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; }
.ta-pill { font-family: var(--font-mono, ui-monospace, monospace); font-size: 0.66rem; font-weight: 700; padding: 2px 7px; border-radius: 4px; border: 1px solid; white-space: nowrap; }
.ta-title { font-size: 1.02rem; font-weight: 800; color: #f8fafc; line-height: 1.2; margin: 0; }
.ta-sub { font-size: 0.76rem; color: #94a3b8; margin-top: 3px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ta-svg-box { margin: 0 12px; background: #0d1320; border: 1px solid #1f2937; border-radius: 8px; overflow: hidden; }
.ta-svg-box svg { display: block; width: 100%; height: auto; }
.ta-stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; padding: 10px 12px 8px; }
.ta-stat { background: #0d1320; border: 1px solid #1f2937; border-radius: 6px; padding: 6px 7px; min-width: 0; }
.ta-stat-k { font-family: var(--font-mono, ui-monospace, monospace); font-size: 0.58rem; color: #64748b; text-transform: uppercase; }
.ta-stat-v { font-family: var(--font-mono, ui-monospace, monospace); font-size: 0.8rem; font-weight: 700; color: #f1f5f9; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 1px; }
.ta-card-actions { display: flex; flex-wrap: wrap; gap: 6px; padding: 0 12px 12px; margin-top: auto; }
.ta-btn-dark { font-size: 0.73rem; font-weight: 600; padding: 5px 9px; border-radius: 6px; border: 1px solid #334155; background: #1e293b; color: #e2e8f0; cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; }
.ta-btn-dark:hover { border-color: #e10600; color: #fff; }
.ta-btn-dark.pri { background: #e10600; border-color: #e10600; color: #fff; }
.ta-cmp-slots { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
.ta-cmp-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 12px; }
.ta-cmp-grid.cols-3 { grid-template-columns: repeat(3, 1fr); }
.ta-cmp-panel { background: #0b0f19; border: 1px solid #1f2937; border-radius: 10px; padding: 12px; color: #f1f5f9; }
.ta-cmp-panel svg { display: block; width: 100%; height: auto; background: #0d1320; border-radius: 8px; border: 1px solid #1f2937; }
.ta-cmp-meta { font-size: 0.72rem; color: #94a3b8; margin-top: 6px; display: flex; justify-content: space-between; gap: 6px; flex-wrap: wrap; }
.ta-delta-tbl { width: 100%; border-collapse: collapse; font-size: 0.82rem; margin-top: 12px; }
.ta-delta-tbl th, .ta-delta-tbl td { padding: 7px 10px; border-bottom: 1px solid var(--border); text-align: left; }
.ta-modal-backdrop { position: fixed; inset: 0; background: rgba(2,6,23,0.72); z-index: 900; display: none; align-items: center; justify-content: center; padding: 18px; }
.ta-modal-backdrop.open { display: flex; }
.ta-modal { background: #111827; color: #f1f5f9; border: 1px solid #334155; border-radius: 14px; max-width: 780px; width: 100%; max-height: 88vh; overflow: auto; padding: 20px; box-shadow: 0 24px 64px rgba(0,0,0,0.55); }
.ta-modal table { width: 100%; border-collapse: collapse; font-size: 0.8rem; margin-top: 10px; }
.ta-modal th, .ta-modal td { padding: 6px 8px; border-bottom: 1px solid #1f2937; text-align: left; }
.ta-modal a { color: #38bdf8; }
.ta-overlay-box { margin: 12px 0; padding: 12px; background: #0d1320; border: 1px solid #1f2937; border-radius: 8px; }
.ta-overlay-hdr { display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 8px; font-size: 0.82rem; }
.ta-overlay-stage { text-align: center; background: #060a12; border: 1px solid #1f2937; border-radius: 6px; padding: 8px; overflow: hidden; }
.ta-overlay-wrap { position: relative; display: inline-block; max-width: 100%; line-height: 0; }
.ta-overlay-wrap img { display: block; max-width: 100%; max-height: 360px; width: auto; height: auto; border-radius: 4px; }
.ta-overlay-wrap svg { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.ta-overlay-meta { margin-top: 6px; font-family: var(--font-mono); font-size: 0.72rem; color: #94a3b8; }
@media (max-width: 1024px) {
  .ta-cmp-grid.cols-3 { grid-template-columns: repeat(2, 1fr); }
  .ta-cmp-slots { grid-template-columns: 1fr; }
}
@media (max-width: 860px) {
  .ta-grid { grid-template-columns: 1fr; }
  .ta-cmp-grid, .ta-cmp-grid.cols-3 { grid-template-columns: 1fr; }
  .ta-speed-group { margin-left: 0; }
}
.te-wrap { max-width: 1480px; margin: 0 auto; font-family: var(--font-sans); }
.te-mode-pill { display: inline-flex; align-items: center; gap: 6px; font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; padding: 4px 10px; border-radius: 999px; border: 1px solid #334155; background: #0f172a; color: #f59e0b; }
.te-mode-pill.local { border-color: #10b981; color: #34d399; background: rgba(16,185,129,0.1); }
.te-toolbar { display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr)); gap: 10px; margin-top: 12px; }
.te-subbar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--border); font-size: 0.78rem; }
.te-seg { display: inline-flex; border: 1px solid var(--border); border-radius: 7px; overflow: hidden; }
.te-seg-btn { background: var(--bg); color: var(--text-muted); border: 0; border-right: 1px solid var(--border); padding: 5px 10px; font-size: 0.75rem; font-weight: 700; cursor: pointer; }
.te-seg-btn:last-child { border-right: 0; }
.te-seg-btn.active { background: #e10600; color: #fff; }
.te-layout { display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(320px, 0.85fr); gap: 16px; margin-top: 14px; align-items: start; }
.te-stage-card { background: #0b0f19; border: 1px solid #1f2937; border-radius: 12px; padding: 12px; color: #f1f5f9; }
.te-stage-hdr { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 8px; font-size: 0.78rem; color: #cbd5e1; }
.te-viewport { background: #05080f; border: 1px solid #1f2937; border-radius: 8px; overflow: auto; max-height: 70vh; min-height: 360px; display: flex; align-items: center; justify-content: center; padding: 12px; }
.te-canvas-wrap { position: relative; display: inline-block; line-height: 0; user-select: none; touch-action: none; flex-shrink: 0; }
.te-canvas-wrap img { display: block; max-width: none; border-radius: 3px; pointer-events: none; }
.te-canvas-wrap img.pixelated { image-rendering: pixelated; }
.te-canvas-wrap svg { position: absolute; inset: 0; width: 100%; height: 100%; cursor: crosshair; }
.te-canvas-wrap svg .te-dot { cursor: grab; }
.te-canvas-wrap svg .te-dot:active { cursor: grabbing; }
.te-side { display: flex; flex-direction: column; gap: 12px; }
.te-panel { background: #111827; border: 1px solid #1f2937; border-radius: 12px; padding: 12px 14px; color: #f1f5f9; }
.te-panel h3 { margin: 0 0 8px; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.04em; color: #94a3b8; display: flex; justify-content: space-between; align-items: center; }
.te-preview-box { background: #0d1320; border: 1px solid #1f2937; border-radius: 8px; overflow: hidden; }
.te-preview-box svg { display: block; width: 100%; height: auto; }
.te-kv { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin-bottom: 8px; }
.te-kv label { display: flex; flex-direction: column; gap: 3px; font-size: 0.72rem; color: #94a3b8; font-family: var(--font-mono); }
.te-input-dark { background: #0d1320; border: 1px solid #334155; color: #f1f5f9; border-radius: 6px; padding: 5px 8px; font-size: 0.8rem; font-family: var(--font-mono); width: 100%; box-sizing: border-box; }
.te-input-dark:focus { outline: none; border-color: #38bdf8; }
.te-marker-list { max-height: 220px; overflow-y: auto; display: flex; flex-direction: column; gap: 5px; margin-top: 8px; }
.te-marker-row { display: grid; grid-template-columns: 42px 1fr 78px 54px 26px; gap: 4px; align-items: center; background: #0d1320; border: 1px solid #1f2937; border-radius: 6px; padding: 4px; }
.te-marker-row.selected { border-color: #38bdf8; }
.te-status { margin-top: 8px; padding: 8px 10px; border-radius: 7px; font-family: var(--font-mono); font-size: 0.73rem; background: #0d1320; border: 1px solid #1f2937; color: #cbd5e1; white-space: pre-wrap; word-break: break-word; }
.te-status.ok { border-color: #10b981; color: #6ee7b7; }
.te-status.err { border-color: #ef4444; color: #fca5a5; }
.te-status.warn { border-color: #f59e0b; color: #fcd34d; }
.te-hint { font-size: 0.72rem; color: #94a3b8; margin-top: 6px; line-height: 1.45; }
@media (max-width: 1080px) {
  .te-layout { grid-template-columns: 1fr; }
}
"""

APP_JS = """(function () {
  const root = document.documentElement;
  const saved = localStorage.getItem('gdr-theme');
  if (saved === 'dark' || saved === 'light') {
    root.setAttribute('data-theme', saved);
  } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    root.setAttribute('data-theme', 'dark');
  } else {
    root.setAttribute('data-theme', 'light');
  }

  function currentMermaidTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'default';
  }

  async function renderMermaidDiagrams() {
    if (!window.__mermaid) return;
    const nodes = document.querySelectorAll('pre.mermaid');
    if (!nodes.length) return;
    window.__mermaid.initialize({ startOnLoad: false, theme: currentMermaidTheme(), securityLevel: 'strict' });
    nodes.forEach((el) => {
      const src = el.getAttribute('data-mermaid-src');
      if (src !== null) {
        el.removeAttribute('data-processed');
        el.textContent = src;
      }
    });
    try { await window.__mermaid.run({ nodes }); } catch (err) { console.warn('Mermaid render error:', err); }
  }
  window.__rerenderMermaid = renderMermaidDiagrams;

  const themeBtn = document.getElementById('theme-toggle');
  const syncThemeUI = () => {
    const isDark = root.getAttribute('data-theme') === 'dark';
    if (!themeBtn) return;
    const lbl = themeBtn.querySelector('.btn-label');
    const iconSun = themeBtn.querySelector('.icon-sun');
    const iconMoon = themeBtn.querySelector('.icon-moon');
    if (lbl) lbl.textContent = isDark ? 'Light' : 'Dark';
    if (iconSun) iconSun.style.display = isDark ? '' : 'none';
    if (iconMoon) iconMoon.style.display = isDark ? 'none' : '';
    themeBtn.setAttribute('aria-label', isDark ? 'Switch to light theme' : 'Switch to dark theme');
  };
  syncThemeUI();
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('gdr-theme', next);
      syncThemeUI();
      renderMermaidDiagrams();
      if (window.__rerenderScorecard) window.__rerenderScorecard();
    });
  }
  if (window.matchMedia) {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onSchemeChange = (e) => {
      if (localStorage.getItem('gdr-theme')) return;
      root.setAttribute('data-theme', e.matches ? 'dark' : 'light');
      syncThemeUI();
      renderMermaidDiagrams();
      if (window.__rerenderScorecard) window.__rerenderScorecard();
    };
    if (mq.addEventListener) mq.addEventListener('change', onSchemeChange);
  }

  // Mobile sidebar drawer + backdrop + aria-expanded
  const menuBtn = document.getElementById('menu-toggle');
  const sidebar = document.getElementById('sidebar');
  const sidebarBackdrop = document.getElementById('sidebar-backdrop');
  const setSidebarOpen = (open) => {
    if (!sidebar) return;
    sidebar.classList.toggle('open', open);
    if (sidebarBackdrop) sidebarBackdrop.classList.toggle('open', open);
    if (menuBtn) menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  };
  if (menuBtn && sidebar) {
    menuBtn.addEventListener('click', () => setSidebarOpen(!sidebar.classList.contains('open')));
    if (sidebarBackdrop) sidebarBackdrop.addEventListener('click', () => setSidebarOpen(false));
    document.addEventListener('click', (e) => {
      if (sidebar.classList.contains('open') && !sidebar.contains(e.target) && !menuBtn.contains(e.target)) {
        setSidebarOpen(false);
      }
    });
    sidebar.addEventListener('click', (e) => {
      if (e.target.closest('a') && window.innerWidth <= 860) setSidebarOpen(false);
    });
  }

  // Scroll progress bar
  const bar = document.getElementById('progress-bar');
  if (bar) {
    const updateBar = () => {
      const doc = document.documentElement;
      const max = doc.scrollHeight - doc.clientHeight;
      bar.style.width = max > 0 ? Math.min(100, (window.scrollY / max) * 100) + '%' : '0%';
    };
    window.addEventListener('scroll', updateBar, { passive: true });
    updateBar();
  }

  // Scrollspy for right-rail TOC
  const tocLinks = Array.from(document.querySelectorAll('.toc-list a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const map = new Map();
    tocLinks.forEach((a) => {
      const id = a.getAttribute('href').slice(1);
      const target = document.getElementById(id);
      if (target) map.set(target, a);
    });
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          tocLinks.forEach((l) => l.classList.remove('active'));
          const active = map.get(en.target);
          if (active) active.classList.add('active');
        }
      });
    }, { rootMargin: '-72px 0px -70% 0px' });
    map.forEach((_, el) => obs.observe(el));
  }

  // Click-to-zoom screenshot lightbox (supports figures, hero image & hero button)
  const lightbox = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightbox-img');
  const lbCap = document.getElementById('lightbox-cap');
  const openLightboxFor = (img) => {
    if (!lightbox || !lbImg || !lbCap || !img) return;
    lbImg.src = img.currentSrc || img.src;
    lbImg.alt = img.alt || '';
    const dataCap = img.getAttribute('data-caption');
    const fig = img.closest('figure');
    const figCap = fig ? fig.querySelector('figcaption') : null;
    lbCap.textContent = dataCap || (figCap ? figCap.textContent : img.alt);
    lightbox.classList.add('open');
  };
  if (lightbox && lbImg && lbCap) {
    document.addEventListener('click', (e) => {
      const heroBtn = e.target.closest('[data-zoom-hero]');
      if (heroBtn) {
        const hero = heroBtn.closest('.chapter-hero, .topic-hero');
        const img = hero ? hero.querySelector('img.zoomable') : null;
        if (img) openLightboxFor(img);
        return;
      }
      const img = e.target.closest('img.zoomable');
      if (img) {
        openLightboxFor(img);
      } else if (e.target === lightbox || e.target === lbImg) {
        lightbox.classList.remove('open');
      }
    });
  }

  // Client-side full-text search
  const searchBackdrop = document.getElementById('search-backdrop');
  const searchOpen = document.getElementById('search-open');
  const searchClose = document.getElementById('search-close');
  const searchInput = document.getElementById('search-input');
  const searchResults = document.getElementById('search-results');
  const searchUrl = document.body.getAttribute('data-search-index');
  const siteBase = document.body.getAttribute('data-site-base') || './';
  let searchDocs = null;

  async function loadSearch() {
    if (searchDocs || !searchUrl) return searchDocs || [];
    try {
      const res = await fetch(searchUrl);
      searchDocs = await res.json();
    } catch {
      searchDocs = [];
    }
    return searchDocs;
  }

  function openSearch() {
    if (!searchBackdrop) return;
    setSidebarOpen(false);
    searchBackdrop.classList.add('open');
    loadSearch();
    if (searchInput) setTimeout(() => searchInput.focus(), 20);
  }
  function closeSearch() {
    if (searchBackdrop) searchBackdrop.classList.remove('open');
  }
  if (searchOpen) searchOpen.addEventListener('click', openSearch);
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  if (searchBackdrop) {
    searchBackdrop.addEventListener('click', (e) => {
      if (e.target === searchBackdrop) closeSearch();
    });
  }
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape') {
      closeSearch();
      setSidebarOpen(false);
      if (lightbox) lightbox.classList.remove('open');
    }
  });

  if (searchInput && searchResults) {
    let timer = null;
    searchInput.addEventListener('input', () => {
      clearTimeout(timer);
      timer = setTimeout(async () => {
        const q = searchInput.value.trim().toLowerCase();
        if (q.length < 2) {
          searchResults.innerHTML = '<div class="search-empty">Type at least 2 characters to search across chapters.</div>';
          return;
        }
        const docs = await loadSearch();
        const terms = q.split(/\\s+/).filter(Boolean);
        const hits = [];
        for (const doc of docs) {
          const hayTitle = doc.title.toLowerCase();
          const hayBody = doc.body.toLowerCase();
          let score = 0;
          let firstPos = -1;
          let ok = true;
          for (const t of terms) {
            const tp = hayTitle.indexOf(t);
            const bp = hayBody.indexOf(t);
            if (tp === -1 && bp === -1) { ok = false; break; }
            if (tp !== -1) score += 8;
            if (bp !== -1) {
              score += 2;
              if (firstPos === -1 || bp < firstPos) firstPos = bp;
            }
          }
          if (!ok) continue;
          const start = Math.max(0, firstPos - 55);
          const snip = (start > 0 ? '…' : '') + doc.body.slice(start, start + 190) + (start + 190 < doc.body.length ? '…' : '');
          hits.push({ score, title: doc.title, url: siteBase + doc.url, snip, part: doc.part });
        }
        hits.sort((a, b) => b.score - a.score);
        if (!hits.length) {
          searchResults.innerHTML = '<div class="search-empty">No matches found.</div>';
          return;
        }
        searchResults.innerHTML = hits.slice(0, 24).map((h) => {
          const esc = (str) => str.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
          return `<a class="search-item" href="${esc(h.url)}"><div class="search-item-title">${esc(h.title)}</div><div class="search-item-snip">${esc(h.part)} — ${esc(h.snip)}</div></a>`;
        }).join('');
      }, 90);
    });
  }

  // KaTeX render strictly inside .math-inline / .math-display
  window.addEventListener('load', () => {
    if (window.renderMathInElement) {
      document.querySelectorAll('.math-inline, .math-display').forEach((el) => {
        window.renderMathInElement(el, {
          delimiters: [
            { left: '\\\\[', right: '\\\\]', display: true },
            { left: '\\\\(', right: '\\\\)', display: false },
          ],
          throwOnError: false,
        });
      });
    }
  });
})();
"""


SVG_MENU = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/></svg>'
SVG_BRAND = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="4"/><line x1="6" y1="12" x2="10" y2="12"/><line x1="8" y1="10" x2="8" y2="14"/><circle cx="15" cy="11" r="1" fill="currentColor"/><circle cx="18" cy="13" r="1" fill="currentColor"/></svg>'
SVG_SCORE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V10"/><path d="M18 20V4"/><path d="M6 20v-6"/></svg>'
SVG_SEARCH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.2" y2="16.2"/></svg>'
SVG_MOON = '<svg class="icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SVG_SUN = '<svg class="icon-sun" style="display:none" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><line x1="12" y1="2" x2="12" y2="4"/><line x1="12" y1="20" x2="12" y2="22"/><line x1="4.9" y1="4.9" x2="6.3" y2="6.3"/><line x1="17.7" y1="17.7" x2="19.1" y2="19.1"/><line x1="2" y1="12" x2="4" y2="12"/><line x1="20" y1="12" x2="22" y2="12"/><line x1="4.9" y1="19.1" x2="6.3" y2="17.7"/><line x1="17.7" y1="6.3" x2="19.1" y2="4.9"/></svg>'
SVG_GH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.26c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49 0-.24-.01-.88-.01-1.72-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06.89 1.57 2.34 1.12 2.91.85.09-.66.35-1.12.63-1.38-2.22-.26-4.56-1.14-4.56-5.08 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.3 9.3 0 0 1 12 6.84c.85 0 1.71.12 2.51.35 1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.64 1.03 2.76 0 3.95-2.34 4.82-4.57 5.07.36.32.68.94.68 1.9 0 1.37-.01 2.47-.01 2.81 0 .27.18.6.69.49A10.27 10.27 0 0 0 22 12.26C22 6.58 17.52 2 12 2z"/></svg>'

THEME_INIT_SCRIPT = "<script>(function(){try{var s=localStorage.getItem('gdr-theme');var t=(s==='dark'||s==='light')?s:(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"
GA4_MEASUREMENT_ID = "G-8L223FGX0D"
GA4_CONTENT_GROUP = "game-design-research"
GA4_HEAD_SNIPPET = f"""<!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag() {{ dataLayer.push(arguments); }}
    gtag('js', new Date());
    gtag('config', '{GA4_MEASUREMENT_ID}', {{ content_group: '{GA4_CONTENT_GROUP}' }});
  </script>"""


_CITATION_PAREN_RE = re.compile(
    r"\s*\((?:[^()\[\]]*\[[^\]]+\]\(https?://(?:[^()]|\([^()]*\))+\)[^()\[\]]*(?:[;,]\s*)?)+\)"
)
_MD_LINK_NESTED_RE = re.compile(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))+\)")
_THESIS_PREFIX_RE = re.compile(
    r"^(?:Executive\s+Thesis|Core\s+Thesis|Thesis\s+Statement|Thesis\s+Position|Thesis|Instrument\s+Purpose)\s*[:.]\s*",
    re.IGNORECASE,
)
_SKIP_DESC_PREFIX_RE = re.compile(
    r"^(?:\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]|"
    r"Verified\s+YouTube\s+References|"
    r"Re-?read\s+(?:primary\s+)?corpus|"
    r"Primary\s+(?:source\s+)?corpus|"
    r"Disclaimer\b|"
    r"Cross-?Reference\s*(?:&|and)\s*Scope|"
    r"Edition\s+Note\b|"
    r"Version\s*(?:&|and)\s*Geography\s+Clarification)",
    re.IGNORECASE,
)


def _md_to_clean_prose(text: str) -> str:
    s = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
    s = _MD_LINK_NESTED_RE.sub(r"\1", s)
    s = re.sub(r"<https?://[^>]+>", "", s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = s.replace(r"\$", "$")
    s = re.sub(r"\s*\(\s*\)", "", s)
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def _truncate_description(text: str, max_len: int = 160) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
    if not cleaned:
        return ""
    if len(cleaned) <= max_len:
        return cleaned
    # Prefer a complete first sentence (skipping common abbreviations like "vs.") within 180 chars.
    for m in re.finditer(r"[.!?](?:\s|$)", cleaned):
        end = m.end()
        if end < 55:
            continue
        if end > 181:
            break
        cand = cleaned[:end].strip()
        if re.search(r"\b(?:vs|e\.g|i\.e|etc|Mr|Mrs|Ms|Dr|St|No|Ch|Fig|Ep)\.$", cand, re.IGNORECASE):
            continue
        if cand.count("(") == cand.count(")"):
            return cand
    cut = cleaned[: max_len - 1].rsplit(" ", 1)[0].rstrip(",;:-–—(")
    return f"{cut}…"


def extract_chapter_description(raw_md: str, fallback: str) -> str:
    """Extract a concise plain-text description from the opening thesis or prose paragraph."""
    lines = strip_nav_bars(raw_md).splitlines()
    in_fence = False
    skip_quote_block = False
    para_lines: list[str] = []

    def _flush_candidate() -> str | None:
        if not para_lines:
            return None
        raw_joined = " ".join(para_lines)
        para_lines.clear()
        if raw_joined.count("](http") >= 4 and len(raw_joined.split()) < 160:
            return None
        if re.match(r"^(?:\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\])", raw_joined.strip(), re.IGNORECASE):
            return None
        joined = _CITATION_PAREN_RE.sub("", raw_joined)
        plain = _md_to_clean_prose(joined)
        if _SKIP_DESC_PREFIX_RE.match(plain):
            return None
        plain = _THESIS_PREFIX_RE.sub("", plain).strip()
        if len(plain) >= 55:
            return _truncate_description(plain)
        return None

    for line in lines:
        st = line.strip()
        if FENCE_START_RE.match(st):
            cand = _flush_candidate()
            if cand:
                return cand
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not st:
            skip_quote_block = False
            cand = _flush_candidate()
            if cand:
                return cand
            continue
        if st.startswith(">"):
            inner = st.lstrip(">").strip()
            if not para_lines and re.match(r"^\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", inner, re.IGNORECASE):
                skip_quote_block = True
                continue
            if skip_quote_block:
                continue
            if inner:
                para_lines.append(inner)
            continue
        skip_quote_block = False
        if (
            ATX_HEADING_RE.match(st)
            or HR_RE.match(st)
            or IMG_ONLY_RE.match(st)
            or st.startswith("|")
            or st.startswith("$$")
            or UL_RE.match(st)
            or OL_RE.match(st)
        ):
            cand = _flush_candidate()
            if cand:
                return cand
            continue
        if not para_lines and CAPTION_ONLY_RE.match(st):
            continue
        para_lines.append(st)

    cand = _flush_candidate()
    if cand:
        return cand
    return _truncate_description(fallback)


def _load_git_lastmods(repo_root: Path = REPO_ROOT) -> dict[str, datetime]:
    """Return latest git committer timestamp per repo-relative POSIX path."""
    try:
        res = subprocess.run(
            ["git", "-c", "core.quotepath=false", "log", "--format=%x1e%cI", "--name-only"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"WARNING: unable to read git history for sitemap lastmod ({exc})", file=sys.stderr)
        return {}
    lastmods: dict[str, datetime] = {}
    for block in res.stdout.split("\x1e"):
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        try:
            ts = datetime.fromisoformat(lines[0].strip())
        except ValueError:
            continue
        for line in lines[1:]:
            rel = line.strip()
            if rel and rel not in lastmods:
                lastmods[rel] = ts
    return lastmods


def _max_lastmod(
    paths: list[Path],
    git_lastmods: dict[str, datetime],
    repo_root: Path = REPO_ROOT,
) -> str | None:
    root_resolved = repo_root.resolve()
    dates: list[datetime] = []
    for p in paths:
        try:
            rel = p.resolve().relative_to(root_resolved).as_posix()
        except ValueError:
            continue
        dt = git_lastmods.get(rel)
        if dt is not None:
            dates.append(dt)
    if not dates:
        return None
    return max(dates).isoformat()


def page_shell(
    *,
    title: str,
    rel_root: str,
    body_html: str,
    description: str = "",
    canonical_url: str = "",
    og_type: str = "website",
    json_ld: dict | None = None,
    layout_class: str = "",
    sidebar_html: str = "",
    toc_html: str = "",
    search_index_rel: str = "",
    site_base_rel: str = "./",
    scorecard_href: str = "",
    topic_slug: str = "catalog",
    tool_label: str = "Scorecard",
    needs_mermaid: bool = False,
    needs_math: bool = False,
) -> str:
    katex_head = ""
    katex_scripts = ""
    if needs_math:
        katex_head = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">'
        katex_scripts = (
            '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>'
            '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"></script>'
        )
    mermaid_script = ""
    if needs_mermaid:
        mermaid_script = """<script type="module">
import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
window.__mermaid = mermaid;
if (window.__rerenderMermaid) window.__rerenderMermaid();
</script>"""

    seo_head_lines: list[str] = []
    esc_title = html.escape(title, quote=True)
    esc_site_name = html.escape(SITE_NAME, quote=True)
    if description:
        esc_desc = html.escape(description, quote=True)
        seo_head_lines.append(f'  <meta name="description" content="{esc_desc}">')
    if canonical_url:
        esc_url = html.escape(canonical_url, quote=True)
        seo_head_lines.append(f'  <link rel="canonical" href="{esc_url}">')
    seo_head_lines.append(f'  <meta property="og:type" content="{html.escape(og_type, quote=True)}">')
    seo_head_lines.append(f'  <meta property="og:site_name" content="{esc_site_name}">')
    seo_head_lines.append(f'  <meta property="og:title" content="{esc_title}">')
    if description:
        seo_head_lines.append(f'  <meta property="og:description" content="{html.escape(description, quote=True)}">')
    if canonical_url:
        seo_head_lines.append(f'  <meta property="og:url" content="{html.escape(canonical_url, quote=True)}">')
    seo_head_lines.append('  <meta name="twitter:card" content="summary">')
    seo_head_lines.append(f'  <meta name="twitter:title" content="{esc_title}">')
    if description:
        seo_head_lines.append(f'  <meta name="twitter:description" content="{html.escape(description, quote=True)}">')
    if json_ld is not None:
        json_ld_str = json.dumps(json_ld, indent=2, ensure_ascii=False).replace("</", r"<\/")
        seo_head_lines.append(f'  <script type="application/ld+json">\n{json_ld_str}\n  </script>')
    seo_head_block = "\n".join(seo_head_lines)

    menu_btn = (
        f'<button id="menu-toggle" class="icon-btn" type="button" aria-label="Toggle chapter menu" aria-expanded="false" aria-controls="sidebar">{SVG_MENU}<span class="btn-label">Menu</span></button>'
        if sidebar_html
        else ""
    )
    backdrop_html = '<div id="sidebar-backdrop" class="sidebar-backdrop" aria-hidden="true"></div>' if sidebar_html else ""
    search_btn = (
        f'<button id="search-open" class="icon-btn" type="button" aria-label="Search monograph">{SVG_SEARCH}<span class="btn-label">Search</span> <span class="kbd">/</span></button>'
        if search_index_rel
        else ""
    )
    sc_btn = (
        f'<a class="icon-btn" href="{html.escape(scorecard_href, quote=True)}" aria-label="Open {html.escape(tool_label, quote=True)}">{SVG_SCORE}<span class="btn-label">{html.escape(tool_label)}</span></a>'
        if scorecard_href
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="color-scheme" content="light dark">
  <title>{html.escape(title)}</title>
{seo_head_block}
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23c2610c'/%3E%3Crect x='5' y='10' width='22' height='12' rx='4' fill='none' stroke='%23ffffff' stroke-width='2.2'/%3E%3Cline x1='9' y1='16' x2='13' y2='16' stroke='%23ffffff' stroke-width='2.2' stroke-linecap='round'/%3E%3Cline x1='11' y1='14' x2='11' y2='18' stroke='%23ffffff' stroke-width='2.2' stroke-linecap='round'/%3E%3Ccircle cx='19' cy='15' r='1.3' fill='%23ffffff'/%3E%3Ccircle cx='22' cy='17' r='1.3' fill='%23ffffff'/%3E%3C/svg%3E">
  {THEME_INIT_SCRIPT}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Space+Grotesk:wght@500;600;700&display=swap">
  <link rel="stylesheet" href="{rel_root}assets/style.css">
  {katex_head}
  {GA4_HEAD_SNIPPET}
</head>
<body data-topic="{html.escape(topic_slug, quote=True)}" data-search-index="{html.escape(search_index_rel, quote=True)}" data-site-base="{html.escape(site_base_rel, quote=True)}">
  <div id="progress-bar" aria-hidden="true"></div>
  <header class="topbar">
    <div class="topbar-left">
      {menu_btn}
      <a class="brand" href="{rel_root}index.html" aria-label="Video Game Design Research">
        <span class="brand-mark">{SVG_BRAND}</span>
        <span class="brand-full">Video Game Design Research</span>
        <span class="brand-short">Game Research</span>
      </a>
    </div>
    <div class="topbar-actions">
      {sc_btn}
      {search_btn}
      <button id="theme-toggle" class="icon-btn" type="button" aria-label="Toggle light or dark theme">{SVG_MOON}{SVG_SUN}<span class="btn-label">Dark</span></button>
      <a class="icon-btn" href="{REPO_URL}" target="_blank" rel="noopener" aria-label="View GitHub repository">{SVG_GH}<span class="btn-label">GitHub</span></a>
    </div>
  </header>

  {backdrop_html}
  <div class="layout {layout_class}">
    {sidebar_html}
    {body_html}
    {toc_html}
  </div>

  <div id="search-backdrop" class="modal-backdrop" role="dialog" aria-modal="true" aria-label="Search chapters">
    <div class="search-modal">
      <div class="search-input-wrap">
        <input id="search-input" type="search" placeholder="Search games, mechanics, puzzles, quotes, sources…" autocomplete="off">
        <button id="search-close" class="icon-btn" type="button">Esc</button>
      </div>
      <div id="search-results" class="search-results">
        <div class="search-empty">Type at least 2 characters to search across chapters.</div>
      </div>
    </div>
  </div>

  <div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-label="Enlarged screenshot">
    <img id="lightbox-img" src="" alt="">
    <div id="lightbox-cap" class="lightbox-cap"></div>
  </div>

  <script src="{rel_root}assets/app.js"></script>
  {katex_scripts}
  {mermaid_script}
</body>
</html>
"""


def build_sidebar(
    meta: dict,
    active_file: str | None,
    rel_to_topic: str,
    *,
    has_publishing_playbook: bool = False,
    book_downloads: dict | None = None,
) -> str:
    groups: list[str] = [
        '<aside id="sidebar" class="sidebar" aria-label="Chapter navigation">',
        f'<a class="sidebar-home" href="{rel_to_topic}index.html">← {html.escape(meta["title"])}</a>',
    ]
    if book_downloads and (book_downloads.get("pdf_filename") or book_downloads.get("epub_filename")):
        dl_links: list[str] = []
        if book_downloads.get("pdf_filename"):
            pp = book_downloads.get("pdf_pages")
            lbl = f"↓ PDF ({pp}p)" if pp else "↓ PDF"
            dl_links.append(
                f'<a class="sidebar-dl-btn" href="{rel_to_topic}{html.escape(book_downloads["pdf_filename"], quote=True)}" download>{lbl}</a>'
            )
        if book_downloads.get("epub_filename"):
            dl_links.append(
                f'<a class="sidebar-dl-btn" href="{rel_to_topic}{html.escape(book_downloads["epub_filename"], quote=True)}" download>↓ EPUB</a>'
            )
        groups.append(f'<div class="sidebar-downloads" aria-label="Download offline edition">{"".join(dl_links)}</div>')
    if meta.get("slug") == "point-and-click":
        sc_cls = ' class="sidebar-scorecard active"' if active_file == "__scorecard__" else ' class="sidebar-scorecard"'
        groups.append(f'<a{sc_cls} href="{rel_to_topic}scorecard.html"><span>Interactive 100-Pt Scorecard</span><span aria-hidden="true">→</span></a>')
    elif meta.get("slug") == "top-down-racing":
        ta_cls = ' class="sidebar-scorecard active"' if active_file == "__tracks_atlas__" else ' class="sidebar-scorecard"'
        te_cls = ' class="sidebar-scorecard active"' if active_file == "__track_editor__" else ' class="sidebar-scorecard"'
        groups.append(f'<a{ta_cls} href="{rel_to_topic}tracks.html"><span>Interactive F1 Track Atlas</span><span aria-hidden="true">→</span></a>')
        groups.append(f'<a{te_cls} href="{rel_to_topic}track-editor.html"><span>Track Spline Editor</span><span aria-hidden="true">✎</span></a>')
    if has_publishing_playbook and meta.get("category", "genre") != "general":
        groups.append(
            f'<a class="sidebar-scorecard" href="{rel_to_topic}../indie-marketing-publishing/index.html"><span>Indie Publishing Playbook</span><span aria-hidden="true">→</span></a>'
        )
    ch_num = 0
    for part in meta["parts"]:
        has_active = any(ch["file"] == active_file for ch in part["chapters"])
        open_attr = " open" if (has_active or active_file is None) else ""
        groups.append(f'<details class="sidebar-group"{open_attr}><summary>{html.escape(part["title"])}</summary><ul class="sidebar-list">')
        for ch in part["chapters"]:
            ch_num += 1
            stem = Path(ch["file"]).stem
            cls = ' class="active"' if ch["file"] == active_file else ""
            groups.append(
                f'<li><a href="{rel_to_topic}chapters/{stem}.html"{cls}><span class="ch-num">{ch_num:02d}</span><span>{html.escape(ch["title"])}</span></a></li>'
            )
        groups.append("</ul></details>")
    groups.append("</aside>")
    return "\n".join(groups)


SCORECARD_BODY = r"""<main class="content-col">
  <div class="sc-wrap">
    <nav class="breadcrumbs"><a href="../index.html">Catalog</a><span>/</span><a href="./index.html">point-and-click</a><span>/</span><span>Interactive Scorecard</span></nav>
    <div class="sc-card">
      <div class="sc-head-row">
        <div>
          <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:0.05em;color:var(--text-muted);font-weight:700;">100-Point BARS Methodology · <a href="./chapters/42_comparative_game_evaluation_scorecard.html">Chapter 16 Spec</a></div>
          <h1>Point-and-Click Comparative Evaluation Scorecard</h1>
          <p style="margin:0;color:var(--text-muted);font-size:0.9rem;">Rate any adventure title across 10 weighted pillars (30 sub-criteria, 0–5 scale), apply Red-Flag deductions, and compare live against 17 calibrated benchmarks.</p>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button id="sc-new" type="button" class="sc-btn-sm">Reset Blank</button>
          <button id="sc-save" type="button" class="sc-btn-sm sc-btn-pri">Save Title</button>
        </div>
      </div>
      <div class="sc-meta-grid">
        <label class="sc-label">Game Title<input id="sc-title" class="sc-input" type="text" value="My New Review Title"></label>
        <label class="sc-label">Year<input id="sc-year" class="sc-input" type="number" value="2026"></label>
        <label class="sc-label">Studio / Platform<input id="sc-dev" class="sc-input" type="text" placeholder="Indie Studio / PC"></label>
        <label class="sc-label">Subgenre Weight Profile
          <select id="sc-profile" class="sc-select">
            <option value="balanced">Balanced (Default)</option>
            <option value="classic">Classic Inventory</option>
            <option value="deduction">Deduction Mystery</option>
            <option value="narrative">Narrative Drama</option>
            <option value="hybrid">Procedural / Time-Loop</option>
          </select>
        </label>
      </div>
      <div class="sc-toolbar">
        <label style="color:var(--text-muted);">Load Preset: <select id="sc-preset" class="sc-select"></select></label>
        <button id="sc-load-preset" type="button" class="sc-btn-sm">Load</button>
        <span style="color:var(--border);">|</span>
        <label style="color:var(--text-muted);">Saved Reviews: <select id="sc-saved" class="sc-select"><option value="">(None saved yet)</option></select></label>
        <button id="sc-load-saved" type="button" class="sc-btn-sm">Open</button>
        <button id="sc-del-saved" type="button" class="sc-btn-sm sc-btn-del">Delete</button>
      </div>
    </div>

    <div class="sc-grid">
      <div class="sc-sticky">
        <section class="sc-card">
          <div class="sc-head-row" style="align-items:center;">
            <div>
              <div style="font-size:0.74rem;text-transform:uppercase;letter-spacing:0.05em;color:var(--text-muted);font-weight:700;">Final Calibrated Score</div>
              <div style="display:flex;align-items:baseline;gap:6px;"><span id="sc-final" class="sc-score-big">0.0</span><span style="color:var(--text-muted);font-size:0.9rem;">/ 100</span></div>
            </div>
            <div style="text-align:right;">
              <span id="sc-tier" class="sc-tier">Tier D</span>
              <div id="sc-tier-desc" style="font-size:0.76rem;color:var(--text-muted);margin-top:4px;">Systemic friction</div>
            </div>
          </div>
          <div class="sc-kpis">
            <div class="sc-kpi"><div id="sc-raw" class="sc-kpi-val">0.0</div><div class="sc-kpi-lbl">Raw Sum</div></div>
            <div class="sc-kpi"><div id="sc-rf" class="sc-kpi-val" style="color:var(--sc-bad);">0</div><div class="sc-kpi-lbl">Red Flags</div></div>
            <div class="sc-kpi"><div id="sc-mean" class="sc-kpi-val">0.00</div><div class="sc-kpi-lbl">Mean / 5</div></div>
          </div>
          <div style="margin-top:12px;padding-top:12px;border-top:1px solid var(--border);">
            <label class="sc-label">Compare Overlay Against:<select id="sc-compare" class="sc-select"></select></label>
            <div class="sc-legend">
              <span><span class="sc-swatch" style="background:var(--sc-c1);"></span><span id="sc-leg-cur">Current</span></span>
              <span><span class="sc-swatch" style="background:var(--sc-c2);"></span><span id="sc-leg-ben">Benchmark</span></span>
              <strong id="sc-delta" style="font-family:var(--font-mono);"></strong>
            </div>
          </div>
        </section>

        <section class="sc-card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
            <strong style="font-size:0.92rem;">10-Pillar Radar Profile</strong>
            <span style="font-size:0.75rem;color:var(--text-muted);">0–5 scale</span>
          </div>
          <svg id="sc-radar" viewBox="0 0 380 340" class="sc-radar" role="img" aria-label="10-pillar comparison radar chart"></svg>
        </section>

        <section class="sc-card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <strong style="font-size:0.92rem;">Pillar-by-Pillar Delta</strong>
            <span style="font-size:0.75rem;color:var(--text-muted);">Current vs. Overlay</span>
          </div>
          <div id="sc-bars"></div>
        </section>

        <section class="sc-card">
          <strong style="font-size:0.92rem;display:block;margin-bottom:8px;">Export Evaluation</strong>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <button id="sc-copy-md" type="button" class="sc-btn-sm sc-btn-pri">Copy Markdown</button>
            <button id="sc-dl-json" type="button" class="sc-btn-sm">Download JSON</button>
            <button id="sc-dl-csv" type="button" class="sc-btn-sm">Download CSV</button>
          </div>
          <div id="sc-toast" class="sc-toast"></div>
        </section>
      </div>

      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
          <h2 style="margin:0;font-size:1.1rem;">10 Craft &amp; Product Pillars (30 Sub-Criteria)</h2>
          <div style="display:flex;gap:6px;">
            <button id="sc-exp" type="button" class="sc-btn-sm">Expand All</button>
            <button id="sc-col" type="button" class="sc-btn-sm">Collapse All</button>
          </div>
        </div>
        <div id="sc-pillars"></div>

        <section class="sc-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;">
            <div>
              <h2 style="margin:0;font-size:1.05rem;">Critical Red-Flag Deductions</h2>
              <div style="font-size:0.8rem;color:var(--text-muted);">Subtracted after weighted sum; capped at &minus;25 pts.</div>
            </div>
            <strong id="sc-rf-badge" style="font-family:var(--font-mono);font-size:0.86rem;">0 pts</strong>
          </div>
          <div id="sc-rfs"></div>
        </section>

        <section class="sc-card">
          <h2 style="margin:0 0 10px;font-size:1.05rem;">Qualitative Synthesis Notes</h2>
          <div class="sc-anchors">
            <label class="sc-label">Top 3 Things That Worked<textarea id="sc-works" class="sc-textarea" rows="3" placeholder="e.g., Fair Three-Clue puzzles, fast-travel map…"></textarea></label>
            <label class="sc-label">Top 3 Friction Points<textarea id="sc-fails" class="sc-textarea" rows="3" placeholder="e.g., Act 2 chokepoint, camouflaged hotspot…"></textarea></label>
          </div>
          <label class="sc-label">One Lesson Worth Stealing (PM Takeaway)<input id="sc-takeaway" class="sc-input" type="text" placeholder="Distill the sharpest lesson for future titles…"></label>
        </section>

        <section class="sc-card">
          <h2 style="margin:0 0 4px;font-size:1.05rem;">17 Calibrated Historical Benchmarks</h2>
          <p style="margin:0 0 10px;font-size:0.8rem;color:var(--text-muted);">Ranked live by active subgenre profile. Click any row to overlay on the radar chart.</p>
          <div class="table-wrap" tabindex="0" role="region" aria-label="Calibrated benchmarks table" style="margin:0;">
            <table class="sc-table">
              <thead><tr><th style="text-align:left;">Title (Year)</th><th style="text-align:left;">Profile</th><th style="text-align:right;">RF</th><th style="text-align:right;">Score</th><th style="text-align:center;">Tier</th></tr></thead>
              <tbody id="sc-lb"></tbody>
            </table>
          </div>
        </section>
      </div>
    </div>
    <footer class="site-footer">
      <a href="./index.html">Point-and-Click Monograph Index</a> · <a href="./chapters/42_comparative_game_evaluation_scorecard.html">Read Chapter 16 Methodology</a> · <a href="../index.html">Catalog</a>
    </footer>
  </div>
</main>
<script>
(function () {
  const WEIGHTS = {
    balanced:[18,12,12,12,10,10,10,6,5,5],
    classic:[20,14,13,12,10,10,9,5,3,4],
    deduction:[24,12,9,12,10,8,10,5,5,5],
    narrative:[8,8,20,13,9,12,16,5,5,4],
    hybrid:[18,14,9,10,10,7,9,6,11,6],
  };
  const PLABELS = { balanced:"Balanced", classic:"Classic Inventory", deduction:"Deduction Mystery", narrative:"Narrative Drama", hybrid:"Procedural / Time-Loop" };
  const PILLARS = [
    { id:"P1", short:"Puzzles", name:"Puzzle Craft & Deductive Fairness", subs:["1a Problem-Before-Solution Signposting & Goal Clarity","1b Causal/Deductive Synthesis vs. Moon Logic","1c Multi-Clue Redundancy (Three-Clue Rule) & Aha! Payoff"], good:"5/5: Earned 'Of course!' epiphanies; fair Three-Clue redundancy (Obra Dinn, Day of the Tentacle).", bad:"1/5: Moon logic, retroactive clue spawning, or brute-force combination spraying." },
    { id:"P2", short:"Pacing", name:"Spatial Pacing & Dependency Topology", subs:["2a Parallel Thread Width (3–5 Open Leads)","2b Act-Boundary Inventory & State Culling","2c Traversal Economy & Minimal Empty Backtracking"], good:"5/5: Open 3–5 concurrent leads, clean Act culling, fast-travel map (Day of the Tentacle, Foolish Mortals).", bad:"1/5: Single-lock cage syndrome, 20+ dead items, or empty screen-to-screen slog." },
    { id:"P3", short:"Writing", name:"Writing, Humor/Tone & Character Voice", subs:["3a Distinct Character Voices & Tone Precision","3b Contextual Failure/Inspection Depth (No Bloat)","3c Non-Telegraphing Prose & Translation Durability"], good:"5/5: Unmistakable voices, earned wrong-item gags, subtle prose (Disco Elysium, Monkey Island, Grim Fandango).", bad:"1/5: Interchangeable NPCs, unlikeable protagonist, untranslatable puns, or hint-telegraphing barks." },
    { id:"P4", short:"Art", name:"Visual Art Direction & Hotspot Readability", subs:["4a Aesthetic Cohesion & Human-Craft Identity","4b Figure-Ground Hotspot Separation","4c Staging, Silhouettes & Expressive Animation"], good:"5/5: Cohesive human-crafted style; interactive props pop naturally (Machinarium, Broken Sword, Foolish Mortals).", bad:"1/5: Clashing assets, smeared AI-upscaled textures, or camouflaged pixel hunts." },
    { id:"P5", short:"UX/UI", name:"Interface, Input Parity & Hint Ergonomics", subs:["5a Verb/Cursor Economy & Low Click Friction","5b Progressive, Spoiler-Safe Diegetic Hint System","5c Cross-Platform Parity (Mouse/Pad/Touch/Deck)"], good:"5/5: Smart 1–2 verb cursor, hotspot toggle, escalating Hint Book (Return to MI, Foolish Mortals).", bad:"1/5: Tank controls, cryptic 15-verb guesswork, or broken console/touch ergonomics." },
    { id:"P6", short:"Audio", name:"Audio Architecture, Voice & Dual-Coding", subs:["6a Musical Identity & Dynamic State Transitions","6b Voice Acting Direction (or Wordless Craft)","6c Tactile Foley & Visual Dual-Coding of Audio Clues"], good:"5/5: Dynamic leitmotifs, crisp directed human VO, dual-coded audio clues (Grim Fandango, Obra Dinn).", bad:"1/5: Repetitive loops, synthetic GenAI voices, or un-captioned audio-only gates." },
    { id:"P7", short:"Narrative", name:"Narrative Architecture, Failure & Ending", subs:["7a First-30-Min Inciting Hook & Momentum","7b Respectful Failure Philosophy & Zero Soft-Locks","7c Act III Pacing & Earned Resolution"], good:"5/5: Hook lands early, respectful/deathless failure, rewarding finale (Unavowed, Lucy Dreaming).", bad:"1/5: Silent soft-locks, arbitrary trial-and-error death traps, or flat/broken ending." },
    { id:"P8", short:"Tech/A11y", name:"Technical Polish, Save Hygiene & Accessibility", subs:["8a Stability, Skip/Fast-Walk & Save Slots","8b Multi-Distance Typography & Color/Hearing A11y","8c Localization Quality & Port Fidelity"], good:"5/5: Rock-solid saves, instant skips, 10-ft legible fonts, colorblind-safe clues (Blue Prince v1.7+).", bad:"1/5: Crashes, unskippable cutscenes, tiny fonts, or color-only puzzle blockers." },
    { id:"P9", short:"Scope", name:"Scope Discipline, Density & Replay Value", subs:["9a Content-to-Runtime Density (No Padding)","9b Branching, Companions or Run Replayability","9c Price-to-Satisfaction Value Proposition"], good:"5/5: Tight zero-filler pacing plus rich replayability (Unavowed, Blue Prince).", bad:"1/5: Bloated filler stretching a thin premise or poor value-for-price." },
    { id:"P10", short:"Hook", name:"Concept Hook & Genre Advancement", subs:["10a High-Concept Pitch & Capsule Clarity","10b Mechanical/Thematic Genre Advancement","10c Crossover Appeal Beyond Nostalgia"], good:"5/5: One-sentence hook, fresh structure, expands the audience (Obra Dinn, Disco Elysium, Blue Prince).", bad:"1/5: Derivative nostalgia clone indistinguishable from dozens of launches." },
  ];
  const RED_FLAGS = [
    { id:"RF1", pts:10, name:"Undocumented Silent Soft-Lock / Unwinnable Save State", desc:"Critical item can be missed or wasted without warning, forcing a full restart." },
    { id:"RF2", pts:5, name:"Trigger-Gated 'Runaway Syndrome' or Severe Pixel Hunting", desc:"Items stay invisible until unrelated dialogue fires or hide in camouflaged pixels." },
    { id:"RF3", pts:4, name:"Unskippable Repeat Cutscenes / Slow Traversal / Loop Chore", desc:"Repeated unskippable dialogue, sluggish walks, or un-scrubbable loop re-clicking." },
    { id:"RF4", pts:4, name:"Single-Sense Accessibility Hard-Lock", desc:"Critical puzzle demands un-captioned audio pitch or color discrimination alone." },
    { id:"RF5", pts:5, name:"Jarring Shipped GenAI Slop, Hallucinated Logic, or Severe Bugs", desc:"Visible low-craft GenAI seams, broken live-LLM mystery testimony, or major crashes." },
  ];
  const BENCHMARKS = [
    { id:"dott", title:"Day of the Tentacle", year:1993, dev:"LucasArts", profile:"classic", scores:[4.8,5.0,4.9,4.7,4.2,4.6,4.6,4.2,4.2,4.9], rf:[] },
    { id:"fm", title:"Foolish Mortals", year:2025, dev:"Inklingwood Studios", profile:"classic", scores:[4.4,4.6,4.6,4.9,4.6,4.7,4.6,4.5,4.4,4.3], rf:[] },
    { id:"od", title:"Return of the Obra Dinn", year:2018, dev:"Lucas Pope (3909)", profile:"deduction", scores:[5.0,4.4,4.2,4.8,4.0,4.8,4.6,4.1,4.5,5.0], rf:[] },
    { id:"de", title:"Disco Elysium: The Final Cut", year:2019, dev:"ZA/UM", profile:"narrative", scores:[3.8,4.4,5.0,4.8,4.1,4.9,4.8,4.0,4.7,5.0], rf:[] },
    { id:"smi", title:"The Secret of Monkey Island", year:1990, dev:"Lucasfilm Games", profile:"classic", scores:[4.5,4.6,4.9,4.3,4.1,4.5,4.7,3.8,4.0,5.0], rf:[] },
    { id:"bp", title:"Blue Prince", year:2025, dev:"Dogubomb / Raw Fury", profile:"hybrid", scores:[4.6,4.3,4.2,4.7,4.1,4.2,4.3,3.9,4.8,5.0], rf:[] },
    { id:"rtmi", title:"Return to Monkey Island", year:2022, dev:"Terrible Toybox", profile:"classic", scores:[4.2,4.3,4.6,4.1,4.9,4.6,4.0,4.7,4.2,4.0], rf:[] },
    { id:"ld", title:"Lucy Dreaming", year:2022, dev:"Tall Story Games", profile:"classic", scores:[4.3,4.2,4.6,4.3,4.3,4.3,4.5,4.4,4.3,3.8], rf:[] },
    { id:"mac", title:"Machinarium", year:2009, dev:"Amanita Design", profile:"classic", scores:[4.1,4.0,4.0,4.9,4.3,4.7,4.2,4.0,4.1,4.7], rf:[] },
    { id:"una", title:"Unavowed", year:2018, dev:"Wadjet Eye Games", profile:"narrative", scores:[3.9,4.2,4.7,4.1,4.2,4.3,4.7,4.4,4.6,4.1], rf:[] },
    { id:"bs1", title:"Broken Sword: Shadow of the Templars", year:1996, dev:"Revolution Software", profile:"classic", scores:[3.9,4.0,4.5,4.8,4.2,4.6,4.4,3.9,4.0,4.4], rf:[] },
    { id:"gi", title:"The Case of the Golden Idol", year:2022, dev:"Color Gray Games", profile:"deduction", scores:[4.8,4.3,4.1,3.9,4.1,3.6,4.1,4.0,4.4,4.8], rf:[] },
    { id:"gf", title:"Grim Fandango (1998 Orig.)", year:1998, dev:"LucasArts", profile:"classic", scores:[3.2,3.8,5.0,4.9,2.0,5.0,4.8,2.6,4.0,4.8], rf:["RF3"] },
    { id:"tlj", title:"The Longest Journey", year:1999, dev:"Funcom", profile:"narrative", scores:[3.3,3.5,4.6,4.0,3.6,4.4,4.6,3.0,3.7,4.3], rf:["RF3"] },
    { id:"dep", title:"Deponia", year:2012, dev:"Daedalic", profile:"classic", scores:[3.3,3.5,3.4,4.3,3.7,3.8,3.4,3.8,3.6,3.2], rf:[] },
    { id:"run", title:"Runaway: A Road Adventure", year:2001, dev:"Pendulo Studios", profile:"classic", scores:[2.5,2.8,3.0,4.2,3.2,3.4,3.1,3.2,3.2,2.9], rf:["RF2"] },
    { id:"sg", title:"Shadowgate", year:1987, dev:"ICOM Simulations", profile:"classic", scores:[3.2,3.0,3.2,3.6,2.8,3.0,2.6,2.5,3.2,4.2], rf:["RF1"] },
  ];
  const STORE_KEY = "gdr-saved-scorecards-v1";
  const rfPts = Object.fromEntries(RED_FLAGS.map(r => [r.id, r.pts]));
  const st = {
    title:"My New Review Title", year:2026, dev:"", profile:"balanced", compareId:"fm",
    subs:PILLARS.reduce((a,p)=>{a[p.id]=[3.5,3.5,3.5];return a;},{}),
    rf:new Set(), notes:PILLARS.reduce((a,p)=>{a[p.id]="";return a;},{}),
    works:"", fails:"", takeaway:"",
  };
  const $ = (id) => document.getElementById(id);
  const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const esc = (s) => String(s).replace(/[&<>"]/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;" }[c]));
  const meansOf = (subs) => PILLARS.map(p => (subs[p.id][0]+subs[p.id][1]+subs[p.id][2])/3);
  const calc = (ms, prof, rfs) => {
    const w = WEIGHTS[prof];
    const raw = ms.reduce((s,m,i)=>s+w[i]*(m/5),0);
    const pen = Math.min(25, Array.from(rfs).reduce((s,id)=>s+(rfPts[id]||0),0));
    return { raw, pen, final: Math.max(0, raw - pen) };
  };
  const tierOf = (s) => s>=90?["Tier S","Genre-defining masterwork","var(--sc-ok)"]:s>=80?["Tier A","Benchmark craft / essential","var(--sc-c1)"]:s>=70?["Tier B","Strong with localized friction","var(--accent)"]:s>=60?["Tier C","Flawed cult / curio","var(--sc-warn)"]:["Tier D","Systemic friction / postmortem","var(--sc-bad)"];
  const toast = (m) => { const t=$("sc-toast"); t.textContent=m; clearTimeout(t._t); t._t=setTimeout(()=>t.textContent="",2600); };
  const loadSaved = () => { try { return JSON.parse(localStorage.getItem(STORE_KEY)||"[]"); } catch { return []; } };
  const refreshSaved = () => {
    const list = loadSaved();
    $("sc-saved").innerHTML = list.length ? list.map((it,i)=>`<option value="${i}">${esc(it.title)} (${it.year}) — ${it.final_score.toFixed(1)}</option>`).join("") : '<option value="">(None saved yet)</option>';
  };
  const renderRadar = (cm, bm) => {
    const cx=190, cy=170, R=112, bc=css("--border")||"#aaa", tc=css("--text")||"#222", mc=css("--text-muted")||"#666", c1=css("--sc-c1")||"#1d4e89", c2=css("--sc-c2")||"#b45309";
    const ang = (i) => -Math.PI/2 + i*2*Math.PI/10;
    const pt = (i,v) => [cx+Math.cos(ang(i))*(v/5)*R, cy+Math.sin(ang(i))*(v/5)*R];
    const poly = (vs) => vs.map((v,i)=>pt(i,v).map(n=>n.toFixed(1)).join(",")).join(" ");
    let g="", ax="", lb="";
    for(let r=1;r<=5;r++) g+=`<polygon points="${poly(Array(10).fill(r))}" fill="none" stroke="${bc}" stroke-width="${r===5?1.4:0.9}" stroke-dasharray="${r<5?'3,3':''}"/>`;
    for(let i=0;i<10;i++){
      const [x,y]=pt(i,5); ax+=`<line x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke="${bc}" stroke-width="0.9"/>`;
      const [lx,ly]=pt(i,6.28); const an=Math.abs(lx-cx)<12?"middle":(lx>cx?"start":"end");
      lb+=`<text x="${lx.toFixed(1)}" y="${(ly+4).toFixed(1)}" text-anchor="${an}" fill="${tc}" font-size="12" font-weight="600">${PILLARS[i].short}</text>`;
    }
    const dots = cm.map((v,i)=>{ const [x,y]=pt(i,v); return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.2" fill="${c1}"/>`; }).join("");
    $("sc-radar").innerHTML = `${g}${ax}<polygon points="${poly(bm)}" fill="${c2}" fill-opacity="0.16" stroke="${c2}" stroke-width="2" stroke-dasharray="5,3"/><polygon points="${poly(cm)}" fill="${c1}" fill-opacity="0.24" stroke="${c1}" stroke-width="2.4"/>${dots}${lb}<text x="${cx+4}" y="${cy-R*0.6+4}" fill="${mc}" font-size="11">3</text><text x="${cx+4}" y="${cy-R+12}" fill="${mc}" font-size="11">5</text>`;
  };
  const update = () => {
    const ms = meansOf(st.subs), w = WEIGHTS[st.profile], cur = calc(ms, st.profile, st.rf);
    const ben = BENCHMARKS.find(b=>b.id===st.compareId)||BENCHMARKS[0], br = calc(ben.scores, st.profile, ben.rf);
    const [tl, td, tc] = tierOf(cur.final);
    $("sc-final").textContent = cur.final.toFixed(1);
    $("sc-raw").textContent = cur.raw.toFixed(1);
    $("sc-rf").textContent = cur.pen ? `-${cur.pen}` : "0";
    $("sc-rf-badge").textContent = cur.pen ? `-${cur.pen} pts` : "0 pts";
    $("sc-mean").textContent = (ms.reduce((a,b)=>a+b,0)/10).toFixed(2);
    $("sc-tier").textContent = tl; $("sc-tier").style.borderColor = tc; $("sc-tier").style.color = tc; $("sc-tier-desc").textContent = td;
    $("sc-leg-cur").textContent = st.title || "Current"; $("sc-leg-ben").textContent = `${ben.title} (${ben.year})`;
    const df = cur.final - br.final;
    $("sc-delta").textContent = `${df>=0?"+":""}${df.toFixed(1)} vs ${br.final.toFixed(1)}`;
    $("sc-delta").style.color = df>=0 ? "var(--sc-ok)" : "var(--sc-bad)";
    PILLARS.forEach((p,i)=>{ $(`${p.id}-m`).textContent = `${ms[i].toFixed(2)}/5`; $(`${p.id}-p`).textContent = `${(w[i]*ms[i]/5).toFixed(1)}/${w[i]}`; });
    renderRadar(ms, ben.scores);
    $("sc-bars").innerHTML = PILLARS.map((p,i)=>{
      const d=ms[i]-ben.scores[i], dc=d>0.04?"var(--sc-ok)":(d<-0.04?"var(--sc-bad)":"var(--text-muted)");
      return `<div class="sc-bar-row"><div class="sc-bar-head"><span><strong>${p.id}</strong> ${p.short} (w${w[i]})</span><span style="font-family:var(--font-mono);">${ms[i].toFixed(1)} vs ${ben.scores[i].toFixed(1)} <strong style="color:${dc};">(${d>=0?"+":""}${d.toFixed(1)})</strong></span></div><div class="sc-bar-track"><div class="sc-bar-bench" style="width:${(ben.scores[i]/5)*100}%;"></div><div class="sc-bar-cur" style="width:${(ms[i]/5)*100}%;"></div></div></div>`;
    }).join("");
    const rows = BENCHMARKS.map(b=>({b,r:calc(b.scores,st.profile,b.rf)})).sort((a,b)=>b.r.final-a.r.final);
    $("sc-lb").innerHTML = rows.map(({b,r})=>{
      const [btl,,btc]=tierOf(r.final);
      return `<tr class="${b.id===st.compareId?'sc-active':''}" data-bid="${b.id}"><td>${esc(b.title)} <span style="color:var(--text-muted);">(${b.year})</span></td><td style="color:var(--text-muted);">${PLABELS[b.profile]}</td><td style="text-align:right;font-family:var(--font-mono);color:var(--sc-bad);">${r.pen?'-'+r.pen:'0'}</td><td style="text-align:right;font-family:var(--font-mono);">${r.final.toFixed(1)}</td><td style="text-align:center;font-weight:700;color:${btc};">${btl.replace("Tier ","")}</td></tr>`;
    }).join("");
    $("sc-lb").querySelectorAll("tr[data-bid]").forEach(tr=>tr.addEventListener("click",()=>{ st.compareId=tr.dataset.bid; $("sc-compare").value=st.compareId; update(); }));
  };
  window.__rerenderScorecard = update;

  $("sc-preset").innerHTML = BENCHMARKS.map(b=>`<option value="${b.id}">${esc(b.title)} (${b.year})</option>`).join("");
  $("sc-compare").innerHTML = BENCHMARKS.map(b=>`<option value="${b.id}">${esc(b.title)} (${b.year})</option>`).join("");
  $("sc-compare").value = st.compareId;
  refreshSaved();

  $("sc-pillars").innerHTML = PILLARS.map((p,i)=>`<details class="sc-pillar" ${i<2?"open":""}><summary><span><code style="color:var(--accent);margin-right:6px;">${p.id}</code>${esc(p.name)}</span><span style="font-family:var(--font-mono);font-size:0.8rem;"><span id="${p.id}-m" style="color:var(--text-muted);margin-right:8px;">3.50/5</span><span id="${p.id}-p">0/0</span></span></summary><div class="sc-pillar-body"><div class="sc-anchors"><div class="sc-anchor-box"><strong style="color:var(--sc-ok);">Works:</strong> ${esc(p.good)}</div><div class="sc-anchor-box"><strong style="color:var(--sc-bad);">Fails:</strong> ${esc(p.bad)}</div></div>${p.subs.map((lb,si)=>`<div class="sc-sub-row"><label for="${p.id}-s${si}">${esc(lb)}</label><div class="sc-slider-wrap"><input id="${p.id}-s${si}" data-pid="${p.id}" data-si="${si}" type="range" min="0" max="5" step="0.5" value="${st.subs[p.id][si]}"><span id="${p.id}-sv${si}" style="width:28px;text-align:right;font-family:var(--font-mono);font-weight:700;">${st.subs[p.id][si].toFixed(1)}</span></div></div>`).join("")}<input id="${p.id}-n" data-npid="${p.id}" class="sc-input" style="width:100%;margin-top:6px;font-size:0.8rem;" type="text" placeholder="Notes: what worked / what didn't in ${p.short.toLowerCase()}…"></div></details>`).join("");
  $("sc-pillars").querySelectorAll('input[type="range"]').forEach(el=>el.addEventListener("input",()=>{ const p=el.dataset.pid, s=Number(el.dataset.si); st.subs[p][s]=parseFloat(el.value); $(`${p}-sv${s}`).textContent=st.subs[p][s].toFixed(1); update(); }));
  $("sc-pillars").querySelectorAll("input[data-npid]").forEach(el=>el.addEventListener("input",()=>{ st.notes[el.dataset.npid]=el.value; }));

  $("sc-rfs").innerHTML = RED_FLAGS.map(r=>`<label class="sc-rf-item"><input type="checkbox" data-rf="${r.id}"><div style="flex:1;"><div style="display:flex;justify-content:space-between;gap:8px;font-weight:600;"><span><code>${r.id}</code> — ${esc(r.name)}</span><span style="color:var(--sc-bad);font-family:var(--font-mono);">&minus;${r.pts} pts</span></div><div style="color:var(--text-muted);font-size:0.77rem;">${esc(r.desc)}</div></div></label>`).join("");
  $("sc-rfs").querySelectorAll("input[data-rf]").forEach(el=>el.addEventListener("change",()=>{ if(el.checked) st.rf.add(el.dataset.rf); else st.rf.delete(el.dataset.rf); update(); }));

  const sync = () => {
    $("sc-title").value=st.title; $("sc-year").value=st.year; $("sc-dev").value=st.dev; $("sc-profile").value=st.profile;
    $("sc-works").value=st.works; $("sc-fails").value=st.fails; $("sc-takeaway").value=st.takeaway;
    PILLARS.forEach(p=>{ p.subs.forEach((_,si)=>{ $(`${p.id}-s${si}`).value=st.subs[p.id][si]; $(`${p.id}-sv${si}`).textContent=st.subs[p.id][si].toFixed(1); }); $(`${p.id}-n`).value=st.notes[p.id]||""; });
    $("sc-rfs").querySelectorAll("input[data-rf]").forEach(el=>{ el.checked=st.rf.has(el.dataset.rf); });
    update();
  };
  const rec = () => {
    const ms=meansOf(st.subs), tot=calc(ms,st.profile,st.rf);
    return { schema_version:1, title:st.title, year:Number(st.year)||2026, developer:st.dev, evaluated_at:new Date().toISOString().slice(0,10), profile:st.profile, sub_scores:JSON.parse(JSON.stringify(st.subs)), red_flags:Array.from(st.rf), notes:{...st.notes}, summary:{works:st.works,fails:st.fails,takeaway:st.takeaway}, raw_score:Number(tot.raw.toFixed(1)), penalty:tot.pen, final_score:Number(tot.final.toFixed(1)), tier:tierOf(tot.final)[0].replace("Tier ","") };
  };
  const dl = (n,c,m) => { const a=document.createElement("a"); a.href=URL.createObjectURL(new Blob([c],{type:m})); a.download=n; a.click(); setTimeout(()=>URL.revokeObjectURL(a.href),500); };

  $("sc-title").addEventListener("input",e=>{st.title=e.target.value;update();});
  $("sc-year").addEventListener("input",e=>{st.year=e.target.value;});
  $("sc-dev").addEventListener("input",e=>{st.dev=e.target.value;});
  $("sc-profile").addEventListener("change",e=>{st.profile=e.target.value;update();});
  $("sc-compare").addEventListener("change",e=>{st.compareId=e.target.value;update();});
  $("sc-works").addEventListener("input",e=>{st.works=e.target.value;});
  $("sc-fails").addEventListener("input",e=>{st.fails=e.target.value;});
  $("sc-takeaway").addEventListener("input",e=>{st.takeaway=e.target.value;});
  $("sc-exp").addEventListener("click",()=>document.querySelectorAll(".sc-pillar").forEach(d=>d.open=true));
  $("sc-col").addEventListener("click",()=>document.querySelectorAll(".sc-pillar").forEach(d=>d.open=false));
  $("sc-new").addEventListener("click",()=>{ st.title="Untitled Adventure";st.year=2026;st.dev="";st.profile="balanced";PILLARS.forEach(p=>{st.subs[p.id]=[3,3,3];st.notes[p.id]="";});st.rf.clear();st.works="";st.fails="";st.takeaway="";sync();toast("Reset to blank 3.0 baseline."); });
  $("sc-load-preset").addEventListener("click",()=>{ const b=BENCHMARKS.find(x=>x.id===$("sc-preset").value); if(!b)return; st.title=b.title;st.year=b.year;st.dev=b.dev;st.profile=b.profile;PILLARS.forEach((p,i)=>{st.subs[p.id]=[b.scores[i],b.scores[i],b.scores[i]];st.notes[p.id]="";});st.rf=new Set(b.rf);sync();toast(`Loaded preset: ${b.title}`); });
  $("sc-save").addEventListener("click",()=>{ const r=rec(), list=loadSaved(), i=list.findIndex(x=>x.title===r.title&&x.year===r.year); if(i>=0)list[i]=r; else list.push(r); localStorage.setItem(STORE_KEY,JSON.stringify(list)); refreshSaved(); toast(`Saved "${r.title}" (${r.final_score.toFixed(1)}).`); });
  $("sc-load-saved").addEventListener("click",()=>{ const r=loadSaved()[Number($("sc-saved").value)]; if(!r)return; st.title=r.title;st.year=r.year;st.dev=r.developer||"";st.profile=r.profile||"balanced";st.subs=JSON.parse(JSON.stringify(r.sub_scores));st.rf=new Set(r.red_flags||[]);st.notes={...(r.notes||{})};st.works=r.summary?.works||"";st.fails=r.summary?.fails||"";st.takeaway=r.summary?.takeaway||"";sync();toast(`Opened "${r.title}".`); });
  $("sc-del-saved").addEventListener("click",()=>{ const list=loadSaved(), i=Number($("sc-saved").value); if(isNaN(i)||!list[i])return; const nm=list[i].title; list.splice(i,1); localStorage.setItem(STORE_KEY,JSON.stringify(list)); refreshSaved(); toast(`Deleted "${nm}".`); });
  $("sc-copy-md").addEventListener("click",async()=>{
    const r=rec(), w=WEIGHTS[r.profile], ms=meansOf(r.sub_scores);
    const rows=PILLARS.map((p,i)=>`| ${p.id} ${p.name} | ${r.sub_scores[p.id].map(x=>x.toFixed(1)).join(" | ")} | ${ms[i].toFixed(2)} | ${w[i]} | ${(w[i]*ms[i]/5).toFixed(1)} | ${(r.notes[p.id]||"").replace(/\|/g,"\\|")} |`).join("\n");
    const md=`# Game Evaluation Scorecard: ${r.title} (${r.year})\n\n- **Studio / Platform:** ${r.developer||"—"}\n- **Profile:** ${PLABELS[r.profile]} · **Evaluated:** ${r.evaluated_at}\n- **Raw:** ${r.raw_score.toFixed(1)} · **Red Flags:** ${r.red_flags.length?r.red_flags.join(", "):"None"} (-${r.penalty}) · **Final:** **${r.final_score.toFixed(1)} / 100 (Tier ${r.tier})**\n\n| Pillar | Sub-1 | Sub-2 | Sub-3 | Mean | Weight | Pts | Notes |\n| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :--- |\n${rows}\n\n- **What Worked:** ${r.summary.works||"—"}\n- **Friction Points:** ${r.summary.fails||"—"}\n- **PM Takeaway:** ${r.summary.takeaway||"—"}\n`;
    try { await navigator.clipboard.writeText(md); toast("Copied Markdown scorecard."); } catch { dl("scorecard.md",md,"text/markdown"); toast("Downloaded scorecard.md."); }
  });
  $("sc-dl-json").addEventListener("click",()=>{ const r=rec(), s=(r.title||"scorecard").toLowerCase().replace(/[^a-z0-9]+/g,"_"); dl(`${s}_scorecard.json`,JSON.stringify(r,null,2),"application/json"); toast("Downloaded JSON."); });
  $("sc-dl-csv").addEventListener("click",()=>{ const r=rec(), ms=meansOf(r.sub_scores), w=WEIGHTS[r.profile], q=v=>`"${String(v).replace(/"/g,'""')}"`; const body=PILLARS.map((p,i)=>[q(r.title),r.year,r.profile,p.id,...r.sub_scores[p.id],ms[i].toFixed(2),w[i],(w[i]*ms[i]/5).toFixed(2),q(r.notes[p.id]||"")].join(",")).join("\n"); const s=(r.title||"scorecard").toLowerCase().replace(/[^a-z0-9]+/g,"_"); dl(`${s}_scorecard.csv`,"Title,Year,Profile,Pillar,Sub1,Sub2,Sub3,Mean,Weight,WeightedPts,Notes\n"+body+"\n","text/csv"); toast("Downloaded CSV."); });
  update();
})();
</script>
"""


def build_scorecard_page(
    t_out: Path,
    meta: dict,
    *,
    has_publishing_playbook: bool = False,
    book_downloads: dict | None = None,
    lastmod: str | None = None,
) -> None:
    slug = meta.get("slug", "point-and-click")
    sc_url = f"{SITE_BASE_URL}{slug}/scorecard.html"
    topic_url = f"{SITE_BASE_URL}{slug}/"
    sc_title = f'Interactive 100-Pt Evaluation Scorecard — {meta["title"]}'
    sc_desc = (
        "Rate any point-and-click adventure title across 10 weighted pillars "
        "(30 sub-criteria, 0–5 scale), apply Red-Flag deductions, and compare "
        "live against 17 calibrated benchmarks."
    )
    sc_ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": sc_title,
        "description": sc_desc,
        "url": sc_url,
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "Any",
        "author": {"@type": "Person", "name": AUTHOR_NAME},
        "isPartOf": {
            "@type": "Book",
            "name": meta["title"],
            "url": topic_url,
        },
    }
    if lastmod:
        sc_ld["dateModified"] = lastmod
    sidebar_html = build_sidebar(
        meta,
        "__scorecard__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = page_shell(
        title=sc_title,
        rel_root="../",
        body_html=SCORECARD_BODY,
        description=sc_desc,
        canonical_url=sc_url,
        og_type="website",
        json_ld=sc_ld,
        layout_class="no-toc",
        sidebar_html=sidebar_html,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./scorecard.html",
        topic_slug=slug,
    )
    (t_out / "scorecard.html").write_text(out_html, encoding="utf-8")



TRACKS_ATLAS_BODY = r"""<main class="content-col">
  <div class="ta-wrap">
    <nav class="breadcrumbs"><a href="../index.html">Catalog</a><span>/</span><a href="./index.html">top-down-racing</a><span>/</span><span>Interactive F1 Track Atlas</span></nav>

    <div class="sc-card">
      <div class="sc-head-row">
        <div>
          <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:0.05em;color:#e10600;font-weight:800;">F1 Broadcast-Style Vector Atlas · <a href="./chapters/34_modern_track_layout_atlas_and_ideal_track_blueprint.html">Chapter 16 Spec</a></div>
          <h1>Interactive Cross-Era Track Layout Atlas</h1>
          <p style="margin:0;color:var(--text-muted);font-size:0.9rem;">Compare 69 entries (66 historical &amp; modern track layouts across 20 games/collections, 1974–2026, plus 3 Ideal Track Blueprints). Every spline renders as vector SVG with animated ghost-car pacing, standalone infographic links, and live source-pixel overlay verification on traced maps.</p>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <a class="sc-btn-sm" href="./track-editor.html">Open Spline Editor ✎</a>
          <a class="sc-btn-sm" href="./tracks_data.json" download="tracks_data.json">Download Dataset JSON</a>
          <a class="sc-btn-sm sc-btn-pri" href="./chapters/34_modern_track_layout_atlas_and_ideal_track_blueprint.html">Read Chapter 16 →</a>
        </div>
      </div>

      <div class="ta-controls">
        <label class="sc-label">Era
          <select id="ta-era" class="sc-select">
            <option value="all">All Eras (1974–2026)</option>
            <option value="Era 1 (1974-1991)">Era 1 (1974–1991)</option>
            <option value="Era 2 (1991-1996)">Era 2 (1991–1996)</option>
            <option value="Era 3 (1997-2013)">Era 3 (1997–2013)</option>
            <option value="Era 4 (2014-2026)">Era 4 (2014–2026)</option>
            <option value="Blueprint">Ideal Blueprints</option>
          </select>
        </label>
        <label class="sc-label">Game
          <select id="ta-game" class="sc-select"><option value="all">All Games (20 + Blueprints)</option></select>
        </label>
        <label class="sc-label">Archetype / Analogue
          <select id="ta-analogue" class="sc-select"><option value="all">All Archetypes</option></select>
        </label>
        <label class="sc-label">Format / Type
          <select id="ta-type" class="sc-select">
            <option value="all">All Formats</option>
            <option value="circuit">Closed Circuits</option>
            <option value="p2p">P2P / Modular Stages</option>
            <option value="blueprint">Ideal Blueprints Only</option>
          </select>
        </label>
        <label class="sc-label">Provenance
          <select id="ta-prov" class="sc-select">
            <option value="all">All Provenances</option>
            <option value="direct">Direct Traces Only (HUD/Tilemap/Diorama)</option>
            <option value="HUD Trace">HUD Trace</option>
            <option value="Tilemap Trace">Tilemap Trace</option>
            <option value="Diorama Trace">Diorama Trace</option>
            <option value="Homage Spec">Homage Spec</option>
            <option value="Modular Spec">Modular Spec</option>
            <option value="Blueprint">Blueprint</option>
          </select>
        </label>
        <label class="sc-label">Lap / Stage Window
          <select id="ta-window" class="sc-select">
            <option value="all">All Durations</option>
            <option value="lt25">&lt; 25s (Classic / Micro / Oval)</option>
            <option value="25_45">25–45s (Indie GP Sweet Spot)</option>
            <option value="45_80">45–80s (F1 / Club / Garage)</option>
            <option value="gt80">&gt; 80s (P2P Rally Stages)</option>
          </select>
        </label>
        <label class="sc-label">Search Track / Analogue
          <input id="ta-search" class="sc-input" type="search" placeholder="e.g. Faenza, Imola, figure-8…">
        </label>
      </div>

      <div class="ta-presets">
        <span class="ta-presets-lbl">Compare Presets:</span>
        <button type="button" class="ta-preset-btn" data-preset="imola">Imola: CS Faenza vs. NSGP Adriatic Sea</button>
        <button type="button" class="ta-preset-btn" data-preset="fig8">Figure-8s Across 4 Eras</button>
        <button type="button" class="ta-preset-btn" data-preset="onboard">Onboarding Loops</button>
        <button type="button" class="ta-preset-btn" data-preset="zerorail">Zero-Rail Gauntlets</button>
      </div>

      <div class="ta-toggles">
        <label class="ta-check"><input id="ta-sectors" type="checkbox" checked> S1 / S2 / S3 Sectors</label>
        <label class="ta-check"><input id="ta-turns" type="checkbox" checked> Turn Numbers</label>
        <label class="ta-check"><input id="ta-pits" type="checkbox" checked> Pit &amp; Shortcuts</label>
        <label class="ta-check"><input id="ta-ghost" type="checkbox" checked> Ghost Car Pace</label>
        <div class="ta-speed-group" role="group" aria-label="Ghost car playback speed">
          <button type="button" class="ta-speed-btn active" data-speed="1">1× Real-Time</button>
          <button type="button" class="ta-speed-btn" data-speed="2">2× Speed</button>
          <button type="button" class="ta-speed-btn" data-speed="0">Pause</button>
        </div>
      </div>
    </div>

    <div class="ta-kpis" id="ta-kpis"></div>

    <div class="sc-card" id="ta-compare-card" style="display:none;">
      <div class="sc-head-row" style="align-items:center;">
        <div>
          <div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:0.05em;color:#e10600;font-weight:800;">Side-by-Side Comparison (Any 2 or 3 Tracks)</div>
          <h2 id="ta-cmp-title" style="margin:2px 0 0;font-size:1.15rem;">Track Comparator</h2>
        </div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
          <button type="button" id="ta-cmp-close" class="sc-btn-sm">Close</button>
        </div>
      </div>
      <div class="ta-cmp-slots">
        <label class="sc-label">Slot A<select id="ta-cmp-a" class="sc-select"></select></label>
        <label class="sc-label">Slot B<select id="ta-cmp-b" class="sc-select"></select></label>
        <label class="sc-label">Slot C (Optional)<select id="ta-cmp-c" class="sc-select"></select></label>
      </div>
      <div class="ta-cmp-grid" id="ta-cmp-grid"></div>
      <div id="ta-cmp-table"></div>
    </div>

    <div id="ta-empty" class="sc-card" style="display:none;text-align:center;color:var(--text-muted);">No tracks match your current filters.</div>
    <div class="ta-grid" id="ta-grid"></div>

    <footer class="site-footer" style="margin-top:26px;">
      <a href="./index.html">Top-Down Racing Monograph Index</a> · <a href="./chapters/34_modern_track_layout_atlas_and_ideal_track_blueprint.html">Chapter 16: Cross-Game Track Synthesis</a> · <a href="../index.html">Catalog</a>
    </footer>
  </div>

  <div id="ta-modal-bg" class="ta-modal-backdrop" role="dialog" aria-modal="true" aria-label="Track details">
    <div class="ta-modal" id="ta-modal-content"></div>
  </div>
</main>
__TRACKS_JSON_TAG__
<script>
(function(){
  const rawEl = document.getElementById("tracks-atlas-data");
  if (!rawEl) return;
  const DATA = JSON.parse(rawEl.textContent);
  const TRACKS = DATA.tracks || [];
  const IDEALS = TRACKS.filter(t => t.game_slug === "ideal_blueprint");
  const GCOL = {
    "Super Sprint": "#f59e0b",
    "R.C. Pro-Am": "#fbbf24",
    "Super Off Road": "#d97706",
    "Super Cars II": "#eab308",
    "Micro Machines 1 & 2": "#38bdf8",
    "Super Mario Kart": "#0ea5e9",
    "Rock n' Roll Racing": "#ef4444",
    "Skidmarks & Super Skidmarks": "#60a5fa",
    "Death Rally": "#f87171",
    "Micro Machines V3 & Mashed": "#a78bfa",
    "Ignition": "#8b5cf6",
    "GeneRally (2002)": "#818cf8",
    "Reckless Racing & MotorStorm: RC": "#c084fc",
    "Circuit Superstars": "#ef4444",
    "Super Woden GP 2": "#f59e0b",
    "New Star GP": "#38bdf8",
    "Art of Rally": "#34d399",
    "Make Way": "#f472b6",
    "GeneRally 2": "#a78bfa",
    "Parking Garage Rally Circuit": "#fb923c",
    "Ideal Blueprint": "#e10600"
  };
  const PCOL = {
    "HUD Trace": "#10b981",
    "Tilemap Trace": "#38bdf8",
    "Diorama Trace": "#06b6d4",
    "Stage Map": "#f59e0b",
    "Homage Spec": "#a78bfa",
    "Modular Spec": "#f472b6",
    "Blueprint": "#ef4444"
  };
  const PRESETS = {
    imola: ["cs_faenza", "nsgp_adriatic_sea", "ideal_simcade_gp"],
    fig8: ["ss_figure8_overpass", "cs_top_gear", "nsgp_tokyo_long"],
    onboard: ["smk_mario_circuit_1", "gr2_stadium_n", "cs_maple_ridge_gp"],
    zerorail: ["smk_rainbow_road", "mashed_polar_wharf", "pgrc_liberty_island"]
  };
  const el = id => document.getElementById(id);
  const esc = s => String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  const fmtTime = s => {
    const v = Number(s || 0);
    if (v >= 60) { const m = Math.floor(v/60); const r = v - m*60; return m + ":" + (r < 10 ? "0" : "") + r.toFixed(1); }
    return v.toFixed(1) + "s";
  };

  let state = {
    era: "all", game: "all", analogue: "all", type: "all", prov: "all", win: "all", q: "",
    sectors: true, turns: true, pits: true, ghost: true, speed: 1,
    cmpOpen: false, cmpSlots: ["", "", ""]
  };
  let animNodes = [];
  let rafId = null;
  let startTs = performance.now();

  // Populate Game, Archetype & Compare Slot dropdowns
  const games = [...new Set(TRACKS.map(t => t.game))];
  games.forEach(g => { const o = document.createElement("option"); o.value = g; o.textContent = g; el("ta-game").appendChild(o); });
  const analogues = [...new Set(TRACKS.map(t => t.analogue_tag).filter(Boolean))].sort();
  analogues.forEach(a => { const o = document.createElement("option"); o.value = a; o.textContent = a; el("ta-analogue").appendChild(o); });

  const sortedForCmp = [...TRACKS].sort((a,b) => (a.game + " " + a.name).localeCompare(b.game + " " + b.name));
  ["ta-cmp-a", "ta-cmp-b", "ta-cmp-c"].forEach((sid, idx) => {
    const sel = el(sid);
    if (idx === 2) {
      const noneOpt = document.createElement("option");
      noneOpt.value = ""; noneOpt.textContent = "— None (2-Track View) —";
      sel.appendChild(noneOpt);
    }
    sortedForCmp.forEach(t => {
      const o = document.createElement("option");
      o.value = t.id;
      o.textContent = t.name + " (" + t.game + " · " + fmtTime(t.lap_time_avg_s) + ")";
      sel.appendChild(o);
    });
  });

  function syncSlotSelects(){
    el("ta-cmp-a").value = state.cmpSlots[0] || "";
    el("ta-cmp-b").value = state.cmpSlots[1] || "";
    el("ta-cmp-c").value = state.cmpSlots[2] || "";
  }

  function catmullPts(pts, closed, samples){
    const n = pts.length;
    if (n < 2) return { dense: pts.slice(), ctrl: [0] };
    const gp = i => closed ? pts[((i%n)+n)%n] : (i<0 ? [2*pts[0][0]-pts[1][0], 2*pts[0][1]-pts[1][1]] : (i>=n ? [2*pts[n-1][0]-pts[n-2][0], 2*pts[n-1][1]-pts[n-2][1]] : pts[i]));
    const kn = (ti, a, b) => ti + Math.max(Math.hypot(b[0]-a[0], b[1]-a[1])**0.5, 1e-4);
    const segs = closed ? n : n-1;
    const dense = [], ctrl = new Array(n).fill(0);
    for (let i=0;i<segs;i++){
      const p0=gp(i-1), p1=gp(i), p2=gp(i+1), p3=gp(i+2);
      const t0=0, t1=kn(t0,p0,p1), t2=kn(t1,p1,p2), t3=kn(t2,p2,p3);
      ctrl[i] = dense.length;
      for (let s=0;s<samples;s++){
        const t = t1 + (t2-t1)*(s/samples);
        const a1x=(t1-t)/(t1-t0)*p0[0]+(t-t0)/(t1-t0)*p1[0], a1y=(t1-t)/(t1-t0)*p0[1]+(t-t0)/(t1-t0)*p1[1];
        const a2x=(t2-t)/(t2-t1)*p1[0]+(t-t1)/(t2-t1)*p2[0], a2y=(t2-t)/(t2-t1)*p1[1]+(t-t1)/(t2-t1)*p2[1];
        const a3x=(t3-t)/(t3-t2)*p2[0]+(t-t2)/(t3-t2)*p3[0], a3y=(t3-t)/(t3-t2)*p2[1]+(t-t2)/(t3-t2)*p3[1];
        const b1x=(t2-t)/(t2-t0)*a1x+(t-t0)/(t2-t0)*a2x, b1y=(t2-t)/(t2-t0)*a1y+(t-t0)/(t2-t0)*a2y;
        const b2x=(t3-t)/(t3-t1)*a2x+(t-t1)/(t3-t1)*a3x, b2y=(t3-t)/(t3-t1)*a2y+(t-t1)/(t3-t1)*a3y;
        dense.push([(t2-t)/(t2-t1)*b1x+(t-t1)/(t2-t1)*b2x, (t2-t)/(t2-t1)*b1y+(t-t1)/(t2-t1)*b2y]);
      }
    }
    if (closed) dense.push(dense[0]); else { ctrl[n-1]=dense.length; dense.push(pts[n-1]); }
    return { dense, ctrl };
  }

  function polyD(pts){
    if (pts.length < 2) return "";
    let d = "M " + pts[0][0].toFixed(1) + " " + pts[0][1].toFixed(1);
    for (let i=1;i<pts.length;i++) d += " L " + pts[i][0].toFixed(1) + " " + pts[i][1].toFixed(1);
    return d;
  }

  function bezierD(pts, closed){
    const n = pts.length;
    if (n < 2) return "";
    const gp = i => closed ? pts[((i%n)+n)%n] : (i<0 ? [2*pts[0][0]-pts[1][0], 2*pts[0][1]-pts[1][1]] : (i>=n ? [2*pts[n-1][0]-pts[n-2][0], 2*pts[n-1][1]-pts[n-2][1]] : pts[i]));
    const count = closed ? n : n-1;
    const k = 0.5/3;
    let d = "M " + pts[0][0].toFixed(1) + " " + pts[0][1].toFixed(1);
    for (let i=0;i<count;i++){
      const p0=gp(i-1), p1=gp(i), p2=gp(i+1), p3=gp(i+2);
      const c1x=p1[0]+(p2[0]-p0[0])*k, c1y=p1[1]+(p2[1]-p0[1])*k;
      const c2x=p2[0]-(p3[0]-p1[0])*k, c2y=p2[1]-(p3[1]-p1[1])*k;
      d += " C " + c1x.toFixed(1) + " " + c1y.toFixed(1) + ", " + c2x.toFixed(1) + " " + c2y.toFixed(1) + ", " + p2[0].toFixed(1) + " " + p2[1].toFixed(1);
    }
    if (closed) d += " Z";
    return d;
  }

  function physPts(t, seq){
    if (!seq || !seq.length) return [];
    const cs = t.crop_size;
    if (Array.isArray(cs) && cs.length === 2 && Number(cs[0]) > 0 && Number(cs[1]) > 0){
      const cw = Number(cs[0]), ch = Number(cs[1]);
      return seq.map(p => [Number(p[0]) * cw, Number(p[1]) * ch]);
    }
    return seq.map(p => [Number(p[0]), Number(p[1])]);
  }

  function segCross(a, b, c, d){
    const r1x = b[0]-a[0], r1y = b[1]-a[1], r2x = d[0]-c[0], r2y = d[1]-c[1];
    const denom = r1x*r2y - r1y*r2x;
    if (Math.abs(denom) < 1e-9) return false;
    const qpx = c[0]-a[0], qpy = c[1]-a[1];
    const tt = (qpx*r2y - qpy*r2x)/denom;
    const uu = (qpx*r1y - qpy*r1x)/denom;
    return tt > 0 && tt < 1 && uu > 0 && uu < 1;
  }

  function buildTrackSvg(t, W, H, uid){
    const closed = t.closed !== false;
    const pMain = physPts(t, t.points);
    const pPit = physPts(t, t.pit_lane);
    const pCut = physPts(t, t.shortcut);
    const all = [...pMain, ...pPit, ...pCut];
    const xs = all.map(p=>p[0]), ys = all.map(p=>p[1]);
    const minx=Math.min(...xs), maxx=Math.max(...xs), miny=Math.min(...ys), maxy=Math.max(...ys);
    const pad = 0.14;
    const sc = Math.min(W*(1-2*pad)/Math.max(maxx-minx,1e-4), H*(1-2*pad)/Math.max(maxy-miny,1e-4));
    const rcx=(minx+maxx)/2, rcy=(miny+maxy)/2;
    const xf = pts => pts.map(p => [W/2 + (p[0]-rcx)*sc, H/2 + (p[1]-rcy)*sc]);

    const sPts = xf(pMain);
    const { dense, ctrl } = catmullPts(sPts, closed, 14);
    const fullD = polyD(dense);
    const sfI = ctrl[(t.sf_idx||0)%sPts.length];
    const rot = closed ? [...dense.slice(sfI,-1), ...dense.slice(0,sfI+1)] : dense;
    const cum=[0]; for(let i=0;i<rot.length-1;i++) cum.push(cum[i]+Math.hypot(rot[i+1][0]-rot[i][0], rot[i+1][1]-rot[i][1]));
    const tot = cum[cum.length-1] || 1;
    const splits = (t.sector_splits && t.sector_splits.length>=2) ? t.sector_splits : (t.sector_splits && t.sector_splits.length===1 ? [t.sector_splits[0],1] : [0.33,0.67]);
    const s1=[], s2=[], s3=[];
    for(let i=0;i<rot.length;i++){
      const f = cum[i]/tot;
      if (f <= splits[0]) s1.push(rot[i]);
      else if (f <= splits[1]) { if (!s2.length && s1.length) s2.push(s1[s1.length-1]); s2.push(rot[i]); }
      else { if (!s3.length && s2.length) s3.push(s2[s2.length-1]); s3.push(rot[i]); }
    }
    if (s2.length && s1.length) s1.push(s2[0]);
    if (s3.length && s2.length) s2.push(s3[0]);

    let extra = "";
    if (state.pits && pPit.length >= 2){
      const pp = xf(pPit);
      const pm = pp[Math.floor(pp.length/2)];
      extra += `<path d="${polyD(catmullPts(pp,false,8).dense)}" fill="none" stroke="#94a3b8" stroke-width="2.6" stroke-dasharray="6 5" stroke-linecap="round"/>`
        + `<rect x="${(pm[0]-6).toFixed(1)}" y="${(pm[1]-6).toFixed(1)}" width="12" height="12" rx="3" fill="#1e293b" stroke="#94a3b8" stroke-width="1"/>`
        + `<text x="${pm[0].toFixed(1)}" y="${(pm[1]+3).toFixed(1)}" font-family="ui-monospace,monospace" font-size="8" font-weight="700" fill="#f1f5f9" text-anchor="middle">P</text>`;
    }
    if (state.pits && pCut.length >= 2){
      extra += `<path d="${polyD(catmullPts(xf(pCut),false,8).dense)}" fill="none" stroke="#22c55e" stroke-width="2.6" stroke-dasharray="6 4" stroke-linecap="round"/>`;
    }

    const gc = GCOL[t.game] || "#e10600";
    const secCol = f => f <= splits[0] ? "#ef4444" : (f <= splits[1] ? "#06b6d4" : "#eab308");
    let ribbon = "";
    if (state.sectors){
      ribbon += s1.length>=2 ? `<path d="${polyD(s1)}" fill="none" stroke="#ef4444" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>` : "";
      ribbon += s2.length>=2 ? `<path d="${polyD(s2)}" fill="none" stroke="#06b6d4" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>` : "";
      ribbon += s3.length>=2 ? `<path d="${polyD(s3)}" fill="none" stroke="#eab308" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>` : "";
    } else {
      ribbon = `<path d="${fullD}" fill="none" stroke="${gc}" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
    }

    // F1 Suzuka-style overpass bridge caps on non-adjacent self-intersections
    const nRot = rot.length;
    const minGap = Math.max(12, Math.floor(nRot / 10));
    const crossings = [];
    for (let i=0;i<nRot-1;i++){
      for (let j=i+minGap;j<nRot-1;j++){
        if (closed && (nRot - 1 - j + i) < minGap) continue;
        if (segCross(rot[i], rot[i+1], rot[j], rot[j+1])){
          if (!crossings.length || Math.abs(j - crossings[crossings.length-1]) >= 8) crossings.push(j);
        }
      }
    }
    let bridges = "";
    crossings.forEach(cj => {
      const lo = Math.max(0, cj - 7), hi = Math.min(nRot, cj + 8);
      if (hi - lo >= 2){
        const bd = polyD(rot.slice(lo, hi));
        const bcol = state.sectors ? secCol(cum[Math.min(cj, nRot-1)] / tot) : gc;
        bridges += `<path d="${bd}" fill="none" stroke="#28344a" stroke-width="13.5" stroke-linecap="butt" stroke-linejoin="round" stroke-opacity="0.96"/>`
          + `<path d="${bd}" fill="none" stroke="#05080f" stroke-width="11.5" stroke-linecap="butt" stroke-linejoin="round"/>`
          + `<path d="${bd}" fill="none" stroke="${bcol}" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
      }
    });

    const sf = rot[0], sf2 = rot[Math.min(2,rot.length-1)];
    const ang = Math.atan2(sf2[1]-sf[1], sf2[0]-sf[0])*180/Math.PI;
    let chk = `<g transform="translate(${sf[0].toFixed(1)},${sf[1].toFixed(1)}) rotate(${ang.toFixed(1)})">`;
    for(let r=0;r<2;r++) for(let c=0;c<6;c++) chk += `<rect x="${(-2.5+r*2.5).toFixed(1)}" y="${(-9+c*3).toFixed(1)}" width="2.5" height="3" fill="${(r+c)%2===0?'#fff':'#0f172a'}"/>`;
    chk += `</g>`;
    const ai = Math.max(1, Math.min(rot.length-2, Math.floor(rot.length*0.09)));
    const aa = Math.atan2(rot[ai+1][1]-rot[ai-1][1], rot[ai+1][0]-rot[ai-1][0])*180/Math.PI;
    const arr = `<polygon points="8,0 -5,-5 -2,0 -5,5" transform="translate(${rot[ai][0].toFixed(1)},${rot[ai][1].toFixed(1)}) rotate(${aa.toFixed(1)})" fill="#f8fafc" stroke="#0b0f19" stroke-width="0.9"/>`;
    const fin = !closed ? `<circle cx="${rot[rot.length-1][0].toFixed(1)}" cy="${rot[rot.length-1][1].toFixed(1)}" r="6.5" fill="#0f172a" stroke="#f8fafc" stroke-width="1.6"/><circle cx="${rot[rot.length-1][0].toFixed(1)}" cy="${rot[rot.length-1][1].toFixed(1)}" r="2.8" fill="#ef4444"/>` : "";

    let tBadges = "";
    if (state.turns && t.turn_markers){
      let area = 0; for(let i=0;i<sPts.length;i++){ const a=sPts[i], b=sPts[(i+1)%sPts.length]; area += a[0]*b[1]-b[0]*a[1]; }
      const sgn = area >= 0 ? 1 : -1;
      t.turn_markers.slice(0,12).forEach(tm => {
        const ci = Math.max(0, Math.min(sPts.length-1, Number(tm.idx||0)));
        const di = ctrl[ci];
        const dp = closed ? (di-2+dense.length-1)%(dense.length-1) : Math.max(0,di-2);
        const dn = closed ? (di+2)%(dense.length-1) : Math.min(dense.length-1,di+2);
        const vx = dense[dn][0]-dense[dp][0], vy = dense[dn][1]-dense[dp][1];
        const vl = Math.hypot(vx,vy) || 1;
        let nx = -vy/vl*sgn, ny = vx/vl*sgn;
        if (tm.side === "in"){ nx=-nx; ny=-ny; }
        const bx = Math.max(11, Math.min(W-11, dense[di][0]+nx*15));
        const by = Math.max(11, Math.min(H-11, dense[di][1]+ny*15));
        const sc2 = (tm.severity==="hairpin"||tm.severity==="heavy") ? "#ef4444" : ((tm.severity==="chicane"||tm.severity==="medium") ? "#eab308" : "#94a3b8");
        tBadges += `<circle cx="${bx.toFixed(1)}" cy="${by.toFixed(1)}" r="7.2" fill="#0f172a" stroke="${sc2}" stroke-width="1.2"/>`
          + `<text x="${bx.toFixed(1)}" y="${(by+2.6).toFixed(1)}" font-family="ui-monospace,monospace" font-size="7.2" font-weight="700" fill="#f1f5f9" text-anchor="middle">${esc(tm.num)}</text>`;
      });
    }

    const animPathD = polyD(rot);
    const ghostEl = state.ghost
      ? `<circle class="ta-ghost-dot" data-uid="${uid}" cx="${rot[0][0].toFixed(1)}" cy="${rot[0][1].toFixed(1)}" r="5.2" fill="#ffffff" stroke="#e10600" stroke-width="2"/>`
      : "";

    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t.name)} layout">`
      + `<line x1="8" y1="${H/2}" x2="${W-8}" y2="${H/2}" stroke="#161f31" stroke-width="0.8"/>`
      + `<line x1="${W/2}" y1="8" x2="${W/2}" y2="${H-8}" stroke="#161f31" stroke-width="0.8"/>`
      + `<path d="${fullD}" fill="none" stroke="#28344a" stroke-width="13.5" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path d="${fullD}" fill="none" stroke="#05080f" stroke-width="11.5" stroke-linecap="round" stroke-linejoin="round"/>`
      + extra + ribbon + bridges
      + `<path d="${fullD}" fill="none" stroke="#ffffff" stroke-width="0.9" stroke-opacity="0.14" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path id="anim-${uid}" d="${animPathD}" fill="none" stroke="none"/>`
      + chk + arr + fin + tBadges + ghostEl + `</svg>`;
  }

  const DIRECT_PROVS = new Set(["HUD Trace", "Tilemap Trace", "Diorama Trace"]);

  function filtered(){
    const q = state.q.trim().toLowerCase();
    return TRACKS.filter(t => {
      if (state.era !== "all" && (t.era||"") !== state.era) return false;
      if (state.game !== "all" && t.game !== state.game) return false;
      if (state.analogue !== "all" && (t.analogue_tag||"") !== state.analogue) return false;
      if (state.type === "circuit" && (t.closed === false || t.game_slug === "ideal_blueprint")) return false;
      if (state.type === "p2p" && (t.closed !== false || t.game_slug === "ideal_blueprint")) return false;
      if (state.type === "blueprint" && t.game_slug !== "ideal_blueprint") return false;
      if (state.prov === "direct" && !DIRECT_PROVS.has(t.layout_provenance)) return false;
      if (state.prov !== "all" && state.prov !== "direct" && t.layout_provenance !== state.prov) return false;
      const a = Number(t.lap_time_avg_s || 0);
      if (state.win === "lt25" && a >= 25) return false;
      if (state.win === "25_45" && (a < 25 || a > 45)) return false;
      if (state.win === "45_80" && (a < 45 || a > 80)) return false;
      if (state.win === "gt80" && a <= 80) return false;
      if (q && !(t.name+" "+t.game+" "+(t.era||"")+" "+(t.analogue_tag||"")+" "+(t.inspiration||"")+" "+t.track_type+" "+t.surface+" "+(t.layout_provenance||"")).toLowerCase().includes(q)) return false;
      return true;
    });
  }

  function renderKpis(list){
    const circuits = list.filter(t => t.closed !== false && t.game_slug !== "ideal_blueprint");
    const avgC = circuits.length ? circuits.reduce((a,b)=>a+Number(b.lap_time_avg_s),0)/circuits.length : 0;
    const avgTurns = list.length ? list.reduce((a,b)=>a+Number(b.corners||0),0)/list.length : 0;
    const traced = list.filter(t => DIRECT_PROVS.has(t.layout_provenance)).length;
    el("ta-kpis").innerHTML = [
      [list.length, "Matching Tracks (of "+TRACKS.length+")"],
      [circuits.length ? fmtTime(avgC) : "—", "Mean Circuit Lap Time"],
      [list.length ? avgTurns.toFixed(1) : "—", "Avg Corners / Pieces"],
      [traced + " / " + list.length, "Direct Pixel Traces"],
    ].map(([v,l]) => `<div class="ta-kpi"><div class="ta-kpi-val">${esc(v)}</div><div class="ta-kpi-lbl">${esc(l)}</div></div>`).join("");
  }

  function downloadFile(name, content, mime){
    const blob = new Blob([content], { type: mime });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1500);
  }

  function makeSvgLink(trackId, label){
    const a = document.createElement("a");
    a.className = "ta-btn-dark";
    a.setAttribute("href", "./screenshots/tracks/" + encodeURIComponent(trackId) + ".svg");
    a.target = "_blank";
    a.rel = "noopener";
    a.textContent = label;
    return a;
  }

  function buildOverlaySvgEl(t){
    const NS = "http://www.w3.org/2000/svg";
    const [sx, sy, ox, oy] = t.overlay_uv_transform;
    const closed = t.closed !== false;
    const toUv = pts => pts.map(p => [(sx * Number(p[0]) + ox) * 1000, (sy * Number(p[1]) + oy) * 1000]);
    const pcol = PCOL[t.layout_provenance] || "#38bdf8";

    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 1000 1000");
    svg.setAttribute("preserveAspectRatio", "none");
    svg.setAttribute("aria-hidden", "true");

    const addPath = (d, stroke, width, dash) => {
      const p = document.createElementNS(NS, "path");
      p.setAttribute("d", d);
      p.setAttribute("fill", "none");
      p.setAttribute("stroke", stroke);
      p.setAttribute("stroke-width", String(width));
      p.setAttribute("stroke-linecap", "round");
      p.setAttribute("stroke-linejoin", "round");
      p.setAttribute("vector-effect", "non-scaling-stroke");
      if (dash) p.setAttribute("stroke-dasharray", dash);
      svg.appendChild(p);
    };

    if (t.pit_lane && t.pit_lane.length >= 2){
      const pd = polyD(catmullPts(toUv(t.pit_lane), false, 8).dense);
      addPath(pd, "#05080f", 5);
      addPath(pd, "#cbd5e1", 2.2, "6 4");
    }
    if (t.shortcut && t.shortcut.length >= 2){
      const sd = polyD(catmullPts(toUv(t.shortcut), false, 8).dense);
      addPath(sd, "#05080f", 5);
      addPath(sd, "#22c55e", 2.2, "6 4");
    }

    const ctrl = toUv(t.points);
    const { dense } = catmullPts(ctrl, closed, 12);
    // Sequential painter's-ordered chunks so self-crossings read cleanly
    const step = 6;
    for (let i = 0; i < dense.length - 1; i += step){
      const chunk = dense.slice(i, Math.min(dense.length, i + step + 1));
      if (chunk.length >= 2){
        const cd = polyD(chunk);
        addPath(cd, "#05080f", 5.0);
        addPath(cd, pcol, 2.2);
      }
    }

    ctrl.forEach((pt, idx) => {
      const isSf = idx === ((t.sf_idx || 0) % ctrl.length);
      const c = document.createElementNS(NS, "ellipse");
      c.setAttribute("cx", pt[0].toFixed(1));
      c.setAttribute("cy", pt[1].toFixed(1));
      c.setAttribute("rx", isSf ? "10" : "5.5");
      c.setAttribute("ry", isSf ? "10" : "5.5");
      c.setAttribute("fill", isSf ? "#22c55e" : "#ff3b7f");
      c.setAttribute("stroke", "#05080f");
      c.setAttribute("stroke-width", "1.6");
      c.setAttribute("vector-effect", "non-scaling-stroke");
      svg.appendChild(c);
    });
    return svg;
  }

  function makeEditorLink(trackId, label){
    const a = document.createElement("a");
    a.className = "ta-btn-dark pri";
    a.setAttribute("href", "./track-editor.html?track=" + encodeURIComponent(trackId));
    a.textContent = label;
    return a;
  }

  function openModal(t){
    const rows = (t.turn_markers||[]).map(m => `<tr><td><strong>T${esc(m.num)}</strong></td><td>${esc(m.name||"—")}</td><td>${esc(m.severity||"—")}</td><td>${esc(m.side||"—")}</td></tr>`).join("") || `<tr><td colspan="4">No turn markers annotated.</td></tr>`;
    const srcs = (t.source_urls||[]);
    const hasOverlay = Boolean(t.reference_crop && Array.isArray(t.overlay_uv_transform) && t.overlay_uv_transform.length === 4);
    el("ta-modal-content").innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;">
        <div>
          <div class="ta-kicker" style="color:${GCOL[t.game]||'#e10600'}">${esc(t.game)} · ${esc(t.era||"")} · ${esc(t.track_type)}</div>
          <h2 style="margin:4px 0;">${esc(t.name)}</h2>
          <div style="color:#94a3b8;font-size:0.84rem;">${esc(t.direction)} · ${esc(t.surface)} · Archetype: <strong>${esc(t.analogue_tag||"—")}</strong> · ${esc(t.inspiration||"")}</div>
        </div>
        <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;" id="ta-modal-hdr-btns">
          <button type="button" id="ta-modal-x" class="ta-btn-dark">Close</button>
        </div>
      </div>
      <div style="margin:12px 0;background:#0d1320;border:1px solid #1f2937;border-radius:8px;overflow:hidden;">${buildTrackSvg(t, 440, 260, "modal-"+t.id)}</div>
      <div id="ta-modal-overlay-slot"></div>
      <div style="font-size:0.82rem;color:#cbd5e1;margin-bottom:10px;"><strong>Provenance:</strong> ${esc(t.layout_provenance)} / ${esc(t.timing_provenance)}<br>${esc(t.timing_note||"")}</div>
      <h3 style="margin:10px 0 4px;font-size:0.9rem;">Turn-by-Turn Markers (${(t.turn_markers||[]).length})</h3>
      <table><thead><tr><th>#</th><th>Label</th><th>Severity</th><th>Side</th></tr></thead><tbody>${rows}</tbody></table>
      <h3 style="margin:12px 0 4px;font-size:0.9rem;">Cited Sources</h3>
      <ul id="ta-modal-srcs" style="margin:4px 0 0 18px;font-size:0.78rem;"></ul>`;
    el("ta-modal-hdr-btns").insertBefore(makeEditorLink(t.id, "Edit Spline ✎"), el("ta-modal-x"));
    el("ta-modal-hdr-btns").insertBefore(makeSvgLink(t.id, "Open Infographic SVG ↗"), el("ta-modal-x"));

    if (hasOverlay){
      const slot = el("ta-modal-overlay-slot");
      const box = document.createElement("div");
      box.className = "ta-overlay-box";
      const hdr = document.createElement("div");
      hdr.className = "ta-overlay-hdr";
      const title = document.createElement("strong");
      title.textContent = "Source Pixel Overlay (Anti-Hallucination Proof)";
      const lbl = document.createElement("label");
      lbl.className = "ta-check";
      const cb = document.createElement("input");
      cb.type = "checkbox";
      cb.checked = true;
      cb.id = "ta-ov-toggle";
      lbl.appendChild(cb);
      lbl.appendChild(document.createTextNode(" Show Vector Spline Overlay"));
      hdr.appendChild(title);
      hdr.appendChild(lbl);

      const stage = document.createElement("div");
      stage.className = "ta-overlay-stage";
      const wrap = document.createElement("div");
      wrap.className = "ta-overlay-wrap";
      const img = document.createElement("img");
      img.setAttribute("src", "./" + String(t.reference_crop).replace(/^\/+/, ""));
      img.setAttribute("alt", "Un-gridded source reference crop for " + t.name);
      const ovSvg = buildOverlaySvgEl(t);
      wrap.appendChild(img);
      wrap.appendChild(ovSvg);
      stage.appendChild(wrap);
      cb.addEventListener("change", () => { ovSvg.style.display = cb.checked ? "block" : "none"; });

      const meta = document.createElement("div");
      meta.className = "ta-overlay-meta";
      const cs = Array.isArray(t.crop_size) ? t.crop_size.join("×") + "px" : "—";
      meta.textContent = t.layout_provenance + " · " + (t.coord_space || "crop_uv") + " (" + cs + ") · crop: " + t.reference_crop + " · pink=control pts · green=S/F";

      box.appendChild(hdr);
      box.appendChild(stage);
      box.appendChild(meta);
      slot.appendChild(box);
    }

    const ul = el("ta-modal-srcs");
    if (srcs.length){
      srcs.forEach(u => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.setAttribute("href", u); a.target = "_blank"; a.rel = "noopener"; a.textContent = u;
        li.appendChild(a); ul.appendChild(li);
      });
    } else {
      const li = document.createElement("li");
      li.textContent = "Prescriptive blueprint synthesized from corpus.";
      ul.appendChild(li);
    }
    el("ta-modal-bg").classList.add("open");
    el("ta-modal-x").onclick = () => el("ta-modal-bg").classList.remove("open");
  }

  function pickPeersFor(t){
    const peer = TRACKS.find(x => x.id !== t.id && x.game_slug !== "ideal_blueprint" && x.game !== t.game && x.analogue_tag && x.analogue_tag === t.analogue_tag)
      || TRACKS.find(x => x.id !== t.id && x.game_slug !== "ideal_blueprint" && x.game !== t.game && (x.closed !== false) === (t.closed !== false))
      || IDEALS[0];
    let ideal = IDEALS[0];
    if (t.closed === false && IDEALS[2]) ideal = IDEALS[2];
    else if ((t.game === "Make Way" || t.analogue_tag === "figure-8" || t.analogue_tag === "combat") && IDEALS[1]) ideal = IDEALS[1];
    return [t.id, peer ? peer.id : "", ideal && ideal.id !== t.id && (!peer || ideal.id !== peer.id) ? ideal.id : ""];
  }

  function collectGhostNodes(list){
    animNodes = [];
    if (!state.ghost) return;
    document.querySelectorAll(".ta-ghost-dot").forEach(dot => {
      const uid = dot.dataset.uid;
      const path = document.getElementById("anim-"+uid);
      if (!path || typeof path.getTotalLength !== "function") return;
      let t = null;
      if (uid.startsWith("g-")) t = list[Number(uid.slice(2))];
      else if (uid.startsWith("cmp-0-")) t = TRACKS.find(x => x.id === state.cmpSlots[0]);
      else if (uid.startsWith("cmp-1-")) t = TRACKS.find(x => x.id === state.cmpSlots[1]);
      else if (uid.startsWith("cmp-2-")) t = TRACKS.find(x => x.id === state.cmpSlots[2]);
      if (!t) return;
      const len = path.getTotalLength();
      if (len > 1) animNodes.push({ dot, path, len, dur: Math.max(5, Number(t.lap_time_avg_s || 30)) });
    });
  }

  function renderCompare(){
    const card = el("ta-compare-card");
    if (!state.cmpOpen){ card.style.display = "none"; return; }
    const active = state.cmpSlots.map((id, i) => ({ slot: i, t: id ? TRACKS.find(x => x.id === id) : null })).filter(x => x.t);
    if (!active.length){ card.style.display = "none"; return; }
    card.style.display = "block";
    syncSlotSelects();
    el("ta-cmp-title").textContent = active.map(x => x.t.name).join("  vs.  ");
    const grid = el("ta-cmp-grid");
    grid.className = "ta-cmp-grid" + (active.length === 3 ? " cols-3" : "");
    grid.innerHTML = active.map(({slot, t}) => `<div class="ta-cmp-panel">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:6px;">
        <strong style="font-size:0.9rem;">${esc(t.name)}</strong>
        <span class="ta-kicker" style="color:${GCOL[t.game]||'#e10600'}">${esc(t.game)}</span>
      </div>${buildTrackSvg(t, 360, 215, "cmp-"+slot+"-"+t.id)}
      <div class="ta-cmp-meta" id="ta-cmp-meta-${slot}">
        <span>${esc(t.era||"")} · ${esc(t.analogue_tag||"—")}</span>
      </div></div>`).join("");
    active.forEach(({slot, t}) => {
      const m = el("ta-cmp-meta-" + slot);
      if (m) m.appendChild(makeSvgLink(t.id, "SVG ↗"));
    });
    const spc = t => (Number(t.lap_time_avg_s)/Math.max(1,Number(t.corners||1))).toFixed(1)+"s/c";
    const hdr = active.map(x => `<th>${esc(x.t.name)}</th>`).join("");
    const row = (lbl, fn) => `<tr><td><strong>${lbl}</strong></td>${active.map(x => `<td>${fn(x.t)}</td>`).join("")}</tr>`;
    el("ta-cmp-table").innerHTML = `<table class="ta-delta-tbl"><thead><tr><th>Metric</th>${hdr}</tr></thead><tbody>`
      + row("Game / Era", t => esc(t.game) + " <span style=\"color:var(--text-muted);font-size:0.75rem;\">(" + esc(t.era||"") + ")</span>")
      + row("Avg Lap / Stage", t => fmtTime(t.lap_time_avg_s))
      + row("Pro / Fast Time", t => t.lap_time_pro_s!=null ? fmtTime(t.lap_time_pro_s) : "—")
      + row("Corners / Pieces", t => esc(t.corners))
      + row("Corner Cadence", t => spc(t))
      + row("Laps / Pit Delta", t => esc(t.typical_laps) + "L" + (t.pit_delta_s>0 ? " · +" + t.pit_delta_s + "s" : ""))
      + row("Archetype", t => esc(t.analogue_tag||"—"))
      + row("Provenance", t => esc(t.layout_provenance) + " / " + esc(t.timing_provenance))
      + `</tbody></table>`;
  }

  function render(){
    const list = filtered();
    renderKpis(list);
    renderCompare();
    el("ta-empty").style.display = list.length ? "none" : "block";
    el("ta-grid").innerHTML = list.map((t, i) => {
      const gc = GCOL[t.game] || "#e10600";
      const pc = PCOL[t.layout_provenance] || "#94a3b8";
      const spc = (Number(t.lap_time_avg_s)/Math.max(1,Number(t.corners||1))).toFixed(1);
      return `<article class="ta-card">
        <div class="ta-card-bar" style="background:${gc};"></div>
        <div class="ta-card-head">
          <div class="ta-card-top">
            <span class="ta-kicker" style="color:${gc};">${esc(t.game)} · ${esc(t.analogue_tag||t.track_type)}</span>
            <span class="ta-pill" style="color:${pc};border-color:${pc};background:rgba(15,23,42,0.7);">${esc(t.layout_provenance)}</span>
          </div>
          <h3 class="ta-title">${esc(t.name)}</h3>
          <div class="ta-sub">${esc(t.era||"")} · ${esc(t.direction)} · ${esc(t.surface)}</div>
        </div>
        <div class="ta-svg-box">${buildTrackSvg(t, 340, 200, "g-"+i)}</div>
        <div class="ta-stats">
          <div class="ta-stat"><div class="ta-stat-k">${t.closed===false?"Avg Stage":"Avg Lap"}</div><div class="ta-stat-v">${fmtTime(t.lap_time_avg_s)}</div></div>
          <div class="ta-stat"><div class="ta-stat-k">Pro / Fast</div><div class="ta-stat-v">${t.lap_time_pro_s!=null?fmtTime(t.lap_time_pro_s):"—"}</div></div>
          <div class="ta-stat"><div class="ta-stat-k">Corners</div><div class="ta-stat-v">${esc(t.corners)} (${spc}s)</div></div>
          <div class="ta-stat"><div class="ta-stat-k">${t.closed===false?"Length":"Laps / Pit"}</div><div class="ta-stat-v">${t.closed===false?("~"+(Number(t.est_length_m||0)/1000).toFixed(1)+"km"):(t.typical_laps+"L"+(t.pit_delta_s>0?" +"+Math.round(t.pit_delta_s)+"s":""))}</div></div>
        </div>
        <div class="ta-card-actions" data-card-actions="${esc(t.id)}">
          <button type="button" class="ta-btn-dark pri" data-act="cmp" data-id="${esc(t.id)}">Compare</button>
          <button type="button" class="ta-btn-dark" data-act="info" data-id="${esc(t.id)}">Turns &amp; Sources</button>
          <button type="button" class="ta-btn-dark" data-act="json" data-id="${esc(t.id)}">JSON</button>
        </div>
      </article>`;
    }).join("");

    // Inject standalone individual SVG links safely via DOM API
    el("ta-grid").querySelectorAll(".ta-card-actions").forEach(bar => {
      const tid = bar.dataset.cardActions;
      const jsonBtn = bar.querySelector('button[data-act="json"]');
      bar.insertBefore(makeSvgLink(tid, "SVG ↗"), jsonBtn);
    });

    el("ta-grid").querySelectorAll("button[data-act]").forEach(btn => {
      btn.addEventListener("click", () => {
        const t = TRACKS.find(x => x.id === btn.dataset.id);
        if (!t) return;
        const act = btn.dataset.act;
        if (act === "info") openModal(t);
        else if (act === "cmp"){
          state.cmpSlots = pickPeersFor(t);
          state.cmpOpen = true;
          renderCompare();
          collectGhostNodes(list);
          startAnim();
          el("ta-compare-card").scrollIntoView({ behavior:"smooth", block:"start" });
        }
        else if (act === "json"){ downloadFile(t.id+".json", JSON.stringify(t, null, 2), "application/json"); }
      });
    });

    collectGhostNodes(list);
    startAnim();
  }

  function tick(now){
    if (state.speed > 0 && animNodes.length){
      const elapsed = ((now - startTs) / 1000) * state.speed;
      for (const n of animNodes){
        const frac = (elapsed / n.dur) % 1;
        const pt = n.path.getPointAtLength(frac * n.len);
        n.dot.setAttribute("cx", pt.x.toFixed(1));
        n.dot.setAttribute("cy", pt.y.toFixed(1));
      }
      rafId = requestAnimationFrame(tick);
    } else {
      rafId = null;
    }
  }
  function startAnim(){
    if (rafId){ cancelAnimationFrame(rafId); rafId = null; }
    if (state.ghost && state.speed > 0 && animNodes.length) rafId = requestAnimationFrame(tick);
  }

  function refreshCompareAndAnim(){
    renderCompare();
    collectGhostNodes(filtered());
    startAnim();
  }

  el("ta-era").addEventListener("change", e => { state.era = e.target.value; render(); });
  el("ta-game").addEventListener("change", e => { state.game = e.target.value; render(); });
  el("ta-analogue").addEventListener("change", e => { state.analogue = e.target.value; render(); });
  el("ta-type").addEventListener("change", e => { state.type = e.target.value; render(); });
  el("ta-prov").addEventListener("change", e => { state.prov = e.target.value; render(); });
  el("ta-window").addEventListener("change", e => { state.win = e.target.value; render(); });
  el("ta-search").addEventListener("input", e => { state.q = e.target.value; render(); });
  el("ta-sectors").addEventListener("change", e => { state.sectors = e.target.checked; render(); });
  el("ta-turns").addEventListener("change", e => { state.turns = e.target.checked; render(); });
  el("ta-pits").addEventListener("change", e => { state.pits = e.target.checked; render(); });
  el("ta-ghost").addEventListener("change", e => { state.ghost = e.target.checked; render(); });
  ["ta-cmp-a", "ta-cmp-b", "ta-cmp-c"].forEach((sid, idx) => {
    el(sid).addEventListener("change", e => { state.cmpSlots[idx] = e.target.value; refreshCompareAndAnim(); });
  });
  el("ta-cmp-close").addEventListener("click", () => { state.cmpOpen = false; refreshCompareAndAnim(); });
  document.querySelectorAll(".ta-preset-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const ids = PRESETS[btn.dataset.preset];
      if (!ids) return;
      state.cmpSlots = [ids[0]||"", ids[1]||"", ids[2]||""];
      state.cmpOpen = true;
      refreshCompareAndAnim();
      el("ta-compare-card").scrollIntoView({ behavior:"smooth", block:"start" });
    });
  });
  el("ta-modal-bg").addEventListener("click", e => { if (e.target.id === "ta-modal-bg") e.target.classList.remove("open"); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") el("ta-modal-bg").classList.remove("open"); });
  document.querySelectorAll(".ta-speed-btn").forEach(b => {
    b.addEventListener("click", () => {
      document.querySelectorAll(".ta-speed-btn").forEach(x => x.classList.remove("active"));
      b.classList.add("active");
      state.speed = Number(b.dataset.speed);
      startTs = performance.now();
      startAnim();
    });
  });

  render();
})();
</script>
"""


def build_tracks_atlas_page(
    t_out: Path,
    meta: dict,
    td: Path,
    *,
    has_publishing_playbook: bool = False,
    book_downloads: dict | None = None,
    lastmod: str | None = None,
) -> None:
    slug = meta.get("slug", "top-down-racing")
    ta_url = f"{SITE_BASE_URL}{slug}/tracks.html"
    topic_url = f"{SITE_BASE_URL}{slug}/"
    ta_title = f'Interactive F1 Track Atlas — {meta["title"]}'
    ta_desc = (
        "Explore and filter canonical top-down racing circuit layouts across eras "
        "from 1974–2026, inspect geometry metrics, and open tracks in the spline editor."
    )
    ta_ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": ta_title,
        "description": ta_desc,
        "url": ta_url,
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "Any",
        "author": {"@type": "Person", "name": AUTHOR_NAME},
        "isPartOf": {
            "@type": "Book",
            "name": meta["title"],
            "url": topic_url,
        },
    }
    if lastmod:
        ta_ld["dateModified"] = lastmod
    tracks_dir = td / "tracks"
    if tracks_dir.is_dir():
        raw_json = json.dumps(load_tracks_data(tracks_dir), ensure_ascii=False)
    else:
        raw_json = (td / "tracks_data.json").read_text(encoding="utf-8")
    # Escape closing script tags safely while keeping raw valid JSON
    safe_json = raw_json.replace("</", "<\\/")
    json_tag = f'<script id="tracks-atlas-data" type="application/json">\n{safe_json}\n</script>'
    body_html = TRACKS_ATLAS_BODY.replace("__TRACKS_JSON_TAG__", json_tag)
    sidebar_html = build_sidebar(
        meta,
        "__tracks_atlas__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = page_shell(
        title=ta_title,
        rel_root="../",
        body_html=body_html,
        description=ta_desc,
        canonical_url=ta_url,
        og_type="website",
        json_ld=ta_ld,
        layout_class="no-toc",
        sidebar_html=sidebar_html,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./tracks.html",
        topic_slug=slug,
        tool_label="Track Atlas",
    )
    (t_out / "tracks.html").write_text(out_html, encoding="utf-8")


TRACK_EDITOR_BODY = r"""<main class="content-col">
  <div class="te-wrap">
    <nav class="breadcrumbs"><a href="../index.html">Catalog</a><span>/</span><a href="./index.html">top-down-racing</a><span>/</span><a href="./tracks.html">Track Atlas</a><span>/</span><span>Spline Editor</span></nav>

    <div class="sc-card">
      <div class="sc-head-row" style="align-items:center;">
        <div style="min-width:280px;flex:1 1 420px;">
          <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:0.05em;color:#e10600;font-weight:800;">Schema v2.2 · Per-Game Native crop_uv Spline Tool</div>
          <h1 style="margin:2px 0 4px;">Interactive Track Spline Editor</h1>
          <p style="margin:0;color:var(--text-muted);font-size:0.86rem;">Drag vertices over source pixels · Click curve or <strong>Shift+Click</strong> to insert · <strong>Alt+Click</strong> / right-click / <strong>Delete</strong> to remove · Run <code>make edit-tracks</code> locally to write directly to <code>tracks/&lt;game_slug&gt;.json</code>.</p>
        </div>
        <div style="display:flex;flex-direction:column;align-items:flex-end;gap:7px;flex:0 0 auto;">
          <span id="te-mode-pill" class="te-mode-pill">Static Preview Mode</span>
          <div style="display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;">
            <button type="button" id="te-save-local" class="sc-btn-sm sc-btn-pri" style="display:none;">Save to tracks/&lt;slug&gt;.json</button>
            <button type="button" id="te-save-rerender" class="sc-btn-sm" style="display:none;border-color:#10b981;color:#10b981;">Save &amp; Re-render SVGs</button>
            <button type="button" id="te-download" class="sc-btn-sm sc-btn-pri">Download Game JSON</button>
            <button type="button" id="te-copy-track" class="sc-btn-sm">Copy Track JSON</button>
            <label class="sc-btn-sm" style="cursor:pointer;">Load JSON<input id="te-load-file" type="file" accept="application/json,.json" style="display:none;"></label>
            <a class="sc-btn-sm" href="./tracks.html">← Track Atlas</a>
          </div>
        </div>
      </div>

      <div class="te-toolbar">
        <label class="sc-label"><span>Game File (<code>tracks/*.json</code>)</span>
          <select id="te-game" class="sc-select"></select>
        </label>
        <label class="sc-label"><span>Track</span>
          <select id="te-track" class="sc-select"></select>
        </label>
        <div class="sc-label"><span>Zoom</span>
          <div class="te-seg" id="te-zoom-grp" role="group" aria-label="Zoom level" style="width:fit-content;">
            <button type="button" class="te-seg-btn active" data-zoom="fit">Fit</button>
            <button type="button" class="te-seg-btn" data-zoom="1">1×</button>
            <button type="button" class="te-seg-btn" data-zoom="1.5">1.5×</button>
            <button type="button" class="te-seg-btn" data-zoom="2.5">2.5×</button>
            <button type="button" class="te-seg-btn" data-zoom="4">4×</button>
          </div>
        </div>
        <label class="sc-label"><span>Backdrop Brightness (<span id="te-bright-val">85%</span>)</span>
          <input id="te-bright" type="range" min="20" max="100" value="85" style="width:100%;accent-color:#e10600;margin-top:6px;">
        </label>
      </div>

      <div class="te-subbar">
        <span style="font-weight:700;color:var(--text-muted);text-transform:uppercase;font-size:0.7rem;">Active Polyline:</span>
        <div class="te-seg" id="te-layer-grp" role="group" aria-label="Active polyline">
          <button type="button" class="te-seg-btn active" data-layer="points">Main Track</button>
          <button type="button" class="te-seg-btn" data-layer="pit_lane">Pit Lane</button>
          <button type="button" class="te-seg-btn" data-layer="shortcut">Shortcut</button>
        </div>
        <button type="button" id="te-clear-layer" class="sc-btn-sm" style="display:none;">Clear Layer</button>
        <label class="ta-check"><input id="te-show-spline" type="checkbox" checked> Spline</label>
        <label class="ta-check"><input id="te-show-dots" type="checkbox" checked> Control Dots</label>
        <label class="ta-check"><input id="te-show-idx" type="checkbox"> Vertex #</label>
        <label class="ta-check"><input id="te-show-halos" type="checkbox" checked> Crossover Halos</label>
        <label class="ta-check"><input id="te-pixelated" type="checkbox"> Pixelated</label>
        <label class="ta-check"><input id="te-snap" type="checkbox"> Snap 0.0005</label>
        <div style="margin-left:auto;display:flex;gap:6px;flex-wrap:wrap;">
          <button type="button" id="te-undo" class="sc-btn-sm">Undo</button>
          <button type="button" id="te-redo" class="sc-btn-sm">Redo</button>
          <button type="button" id="te-reset-track" class="sc-btn-sm">Reset Track</button>
          <button type="button" id="te-clear-drafts" class="sc-btn-sm" style="display:none;">Clear Drafts</button>
        </div>
      </div>
    </div>

    <div class="te-layout">
      <section class="te-stage-card">
        <div class="te-stage-hdr">
          <strong id="te-stage-title">—</strong>
          <span id="te-stage-meta" style="font-family:var(--font-mono);font-size:0.72rem;color:#94a3b8;"></span>
        </div>
        <div class="te-viewport" id="te-viewport">
          <div class="te-canvas-wrap" id="te-canvas-wrap"></div>
        </div>
        <div class="te-hint">
          <strong>Shortcuts:</strong> Drag dot to move · Click spline curve or <code>Shift+Click</code> anywhere to insert · <code>Alt+Click</code>, right-click, or <code>Delete</code>/<code>Backspace</code> to remove · <code>Ctrl+Z</code> / <code>Ctrl+Y</code> undo/redo · Green dot = Start/Finish · Pink = Main control · Slate = Pit · Green dashed = Shortcut.
        </div>
      </section>

      <aside class="te-side">
        <div class="te-panel">
          <h3><span>Live F1 Broadcast Preview</span><span id="te-svg-slot"></span></h3>
          <div class="te-preview-box" id="te-f1-preview"></div>
          <div id="te-status" class="te-status">Ready. Select a vertex or drag directly on the reference crop.</div>
        </div>

        <div class="te-panel">
          <h3><span>Selected Vertex Inspector</span><span id="te-sel-badge" style="color:#38bdf8;font-family:var(--font-mono);">None</span></h3>
          <div class="te-kv">
            <label>u (0..1)<input id="te-inp-u" class="te-input-dark" type="number" step="0.0005" min="0" max="1" disabled></label>
            <label>v (0..1)<input id="te-inp-v" class="te-input-dark" type="number" step="0.0005" min="0" max="1" disabled></label>
          </div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            <button type="button" id="te-set-sf" class="ta-btn-dark" disabled>Set as Start/Finish</button>
            <button type="button" id="te-rev-wind" class="ta-btn-dark">Reverse Winding</button>
            <button type="button" id="te-del-pt" class="ta-btn-dark" disabled style="border-color:#7f1d1d;color:#fca5a5;">Delete Vertex</button>
          </div>
        </div>

        <div class="te-panel">
          <h3>
            <span>Turn Markers (<span id="te-tm-count">0</span>)</span>
            <button type="button" id="te-tm-add" class="ta-btn-dark" style="padding:2px 8px;font-size:0.7rem;" disabled>+ Add at Selected</button>
          </h3>
          <div id="te-tm-list" class="te-marker-list"></div>
        </div>
      </aside>
    </div>

    <footer class="site-footer" style="margin-top:24px;">
      <a href="./tracks.html">Interactive F1 Track Atlas</a> · <a href="./chapters/34_modern_track_layout_atlas_and_ideal_track_blueprint.html">Chapter 16 Spec</a> · <a href="./index.html">Monograph Index</a>
    </footer>
  </div>
</main>
__TRACK_EDITOR_JSON_TAG__
<script>
(function(){
  const rawEl = document.getElementById("track-editor-data");
  if (!rawEl) return;
  const PAYLOAD = JSON.parse(rawEl.textContent);
  const GAME_ORDER = PAYLOAD.gameOrder || Object.keys(PAYLOAD.bundles || {});
  const ORIGINAL = JSON.parse(JSON.stringify(PAYLOAD.bundles || {}));
  const BUNDLES = JSON.parse(JSON.stringify(PAYLOAD.bundles || {}));
  const DRAFT_KEY = "gdr-track-editor-drafts-v2.2";
  const NS = "http://www.w3.org/2000/svg";

  const PCOL = {
    "HUD Trace": "#10b981",
    "Tilemap Trace": "#38bdf8",
    "Diorama Trace": "#06b6d4",
    "Homage Spec": "#a78bfa",
    "Modular Spec": "#f472b6",
    "Blueprint": "#ef4444"
  };

  const el = id => document.getElementById(id);
  const esc = s => String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  const clone = o => JSON.parse(JSON.stringify(o));
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

  let st = {
    gameSlug: "",
    trackId: "",
    layer: "points",
    selectedIdx: -1,
    zoom: "fit",
    brightness: 85,
    showSpline: true,
    showDots: true,
    showIdx: false,
    showHalos: true,
    pixelated: false,
    snap: false,
    localApi: false,
    dirtyGames: new Set(),
    dirtyTracks: new Set(),
    undo: {},
    redo: {},
    dragging: null
  };

  function setStatus(msg, cls){
    const box = el("te-status");
    box.textContent = msg;
    box.className = "te-status" + (cls ? " " + cls : "");
  }

  function loadDrafts(){
    try {
      const raw = localStorage.getItem(DRAFT_KEY);
      if (!raw) return;
      const drafts = JSON.parse(raw);
      let count = 0;
      Object.keys(drafts).forEach(slug => {
        if (!BUNDLES[slug]) return;
        const map = drafts[slug] || {};
        BUNDLES[slug].tracks.forEach((t, i) => {
          if (map[t.id]){
            BUNDLES[slug].tracks[i] = map[t.id];
            st.dirtyGames.add(slug);
            st.dirtyTracks.add(t.id);
            count++;
          }
        });
      });
      if (count > 0){
        el("te-clear-drafts").style.display = "inline-flex";
        setStatus("Restored " + count + " unsaved browser draft(s) from localStorage.", "warn");
      }
    } catch(_e){}
  }

  function persistDraft(slug, trackObj){
    try {
      const drafts = JSON.parse(localStorage.getItem(DRAFT_KEY) || "{}");
      if (!drafts[slug]) drafts[slug] = {};
      drafts[slug][trackObj.id] = trackObj;
      localStorage.setItem(DRAFT_KEY, JSON.stringify(drafts));
      el("te-clear-drafts").style.display = "inline-flex";
    } catch(_e){}
  }

  function removeDraft(slug, trackId){
    try {
      const drafts = JSON.parse(localStorage.getItem(DRAFT_KEY) || "{}");
      if (drafts[slug]){
        delete drafts[slug][trackId];
        if (!Object.keys(drafts[slug]).length) delete drafts[slug];
        if (!Object.keys(drafts).length){
          localStorage.removeItem(DRAFT_KEY);
          el("te-clear-drafts").style.display = "none";
        } else {
          localStorage.setItem(DRAFT_KEY, JSON.stringify(drafts));
        }
      }
    } catch(_e){}
  }

  function curBundle(){ return BUNDLES[st.gameSlug]; }
  function curTrack(){
    const b = curBundle();
    return b ? b.tracks.find(x => x.id === st.trackId) || b.tracks[0] : null;
  }
  function origTrack(slug, tid){
    const b = ORIGINAL[slug];
    return b ? b.tracks.find(x => x.id === tid) || null : null;
  }
  function findByTrackId(tid){
    for (const slug of GAME_ORDER){
      const b = BUNDLES[slug];
      if (!b) continue;
      if (b.tracks.some(x => x.id === tid)) return slug;
    }
    return null;
  }
  function roundCoord(v){
    const c = clamp(v, 0.0, 1.0);
    const s = st.snap ? Math.round(c / 0.0005) * 0.0005 : c;
    return Number(s.toFixed(4));
  }
  function ensureLayerArray(t, layer){
    if (layer === "points") return t.points;
    if (!Array.isArray(t[layer])) t[layer] = [];
    return t[layer];
  }
  function pushUndo(t){
    if (!st.undo[t.id]) st.undo[t.id] = [];
    st.undo[t.id].push(clone(t));
    if (st.undo[t.id].length > 60) st.undo[t.id].shift();
    st.redo[t.id] = [];
  }
  function markDirty(t){
    st.dirtyGames.add(st.gameSlug);
    st.dirtyTracks.add(t.id);
    persistDraft(st.gameSlug, t);
    populateGameSelect();
    populateTrackSelect();
    updateSaveButtons();
  }

  function populateGameSelect(){
    const sel = el("te-game");
    const val = st.gameSlug;
    sel.innerHTML = "";
    GAME_ORDER.forEach(slug => {
      const b = BUNDLES[slug];
      if (!b) return;
      const o = document.createElement("option");
      o.value = slug;
      o.textContent = (st.dirtyGames.has(slug) ? "* " : "") + slug + ".json (" + b.tracks.length + ")";
      sel.appendChild(o);
    });
    if (val) sel.value = val;
  }

  function populateTrackSelect(){
    const sel = el("te-track");
    const b = curBundle();
    if (!b) return;
    const val = st.trackId;
    sel.innerHTML = "";
    b.tracks.forEach(t => {
      const o = document.createElement("option");
      o.value = t.id;
      const tag = t.reference_crop ? "CROP" : "GRID";
      o.textContent = (st.dirtyTracks.has(t.id) ? "* " : "") + t.name + " [" + t.id + " · " + tag + "]";
      sel.appendChild(o);
    });
    if (val && b.tracks.some(x => x.id === val)) sel.value = val;
    else if (b.tracks[0]) { st.trackId = b.tracks[0].id; sel.value = st.trackId; }
  }

  function updateSaveButtons(){
    const slug = st.gameSlug || "game";
    const saveLocal = el("te-save-local");
    const saveRr = el("te-save-rerender");
    const dl = el("te-download");
    saveLocal.textContent = "Save to tracks/" + slug + ".json";
    dl.textContent = "Download " + slug + ".json";
    if (st.localApi){
      saveLocal.style.display = "inline-flex";
      saveRr.style.display = "inline-flex";
      dl.className = "sc-btn-sm";
    } else {
      saveLocal.style.display = "none";
      saveRr.style.display = "none";
      dl.className = "sc-btn-sm sc-btn-pri";
    }
  }

  // Geometry math matching render_f1_tracks.py v2.2
  function catmullPts(pts, closed, samples){
    const n = pts.length;
    if (n < 2) return { dense: pts.slice(), ctrl: n ? [0] : [] };
    const gp = i => closed ? pts[((i%n)+n)%n] : (i<0 ? [2*pts[0][0]-pts[1][0], 2*pts[0][1]-pts[1][1]] : (i>=n ? [2*pts[n-1][0]-pts[n-2][0], 2*pts[n-1][1]-pts[n-2][1]] : pts[i]));
    const kn = (ti, a, b) => ti + Math.max(Math.hypot(b[0]-a[0], b[1]-a[1])**0.5, 1e-4);
    const segs = closed ? n : n-1;
    const dense = [], ctrl = new Array(n).fill(0);
    for (let i=0;i<segs;i++){
      const p0=gp(i-1), p1=gp(i), p2=gp(i+1), p3=gp(i+2);
      const t0=0, t1=kn(t0,p0,p1), t2=kn(t1,p1,p2), t3=kn(t2,p2,p3);
      ctrl[i] = dense.length;
      for (let s=0;s<samples;s++){
        const t = t1 + (t2-t1)*(s/samples);
        const a1x=(t1-t)/(t1-t0)*p0[0]+(t-t0)/(t1-t0)*p1[0], a1y=(t1-t)/(t1-t0)*p0[1]+(t-t0)/(t1-t0)*p1[1];
        const a2x=(t2-t)/(t2-t1)*p1[0]+(t-t1)/(t2-t1)*p2[0], a2y=(t2-t)/(t2-t1)*p1[1]+(t-t1)/(t2-t1)*p2[1];
        const a3x=(t3-t)/(t3-t2)*p2[0]+(t-t2)/(t3-t2)*p3[0], a3y=(t3-t)/(t3-t2)*p2[1]+(t-t2)/(t3-t2)*p3[1];
        const b1x=(t2-t)/(t2-t0)*a1x+(t-t0)/(t2-t0)*a2x, b1y=(t2-t)/(t2-t0)*a1y+(t-t0)/(t2-t0)*a2y;
        const b2x=(t3-t)/(t3-t1)*a2x+(t-t1)/(t3-t1)*a3x, b2y=(t3-t)/(t3-t1)*a2y+(t-t1)/(t3-t1)*a3y;
        dense.push([(t2-t)/(t2-t1)*b1x+(t-t1)/(t2-t1)*b2x, (t2-t)/(t2-t1)*b1y+(t-t1)/(t2-t1)*b2y]);
      }
    }
    if (closed) dense.push(dense[0]); else { ctrl[n-1]=dense.length; dense.push(pts[n-1]); }
    return { dense, ctrl };
  }

  function polyD(pts){
    if (pts.length < 2) return "";
    let d = "M " + pts[0][0].toFixed(1) + " " + pts[0][1].toFixed(1);
    for (let i=1;i<pts.length;i++) d += " L " + pts[i][0].toFixed(1) + " " + pts[i][1].toFixed(1);
    return d;
  }

  function physPts(t, seq){
    if (!seq || !seq.length) return [];
    const cs = t.crop_size;
    if (Array.isArray(cs) && cs.length === 2 && Number(cs[0]) > 0 && Number(cs[1]) > 0){
      const cw = Number(cs[0]), ch = Number(cs[1]);
      return seq.map(p => [Number(p[0]) * cw, Number(p[1]) * ch]);
    }
    return seq.map(p => [Number(p[0]), Number(p[1])]);
  }

  function segCross(a, b, c, d){
    const r1x = b[0]-a[0], r1y = b[1]-a[1], r2x = d[0]-c[0], r2y = d[1]-c[1];
    const denom = r1x*r2y - r1y*r2x;
    if (Math.abs(denom) < 1e-9) return false;
    const qpx = c[0]-a[0], qpy = c[1]-a[1];
    const tt = (qpx*r2y - qpy*r2x)/denom;
    const uu = (qpx*r1y - qpy*r1x)/denom;
    return tt > 0 && tt < 1 && uu > 0 && uu < 1;
  }

  function buildF1PreviewSvg(t){
    const W = 440, H = 265;
    const closed = t.closed !== false;
    const pMain = physPts(t, t.points);
    const pPit = physPts(t, t.pit_lane);
    const pCut = physPts(t, t.shortcut);
    if (pMain.length < 2) return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}"></svg>`;
    const all = [...pMain, ...pPit, ...pCut];
    const xs = all.map(p=>p[0]), ys = all.map(p=>p[1]);
    const minx=Math.min(...xs), maxx=Math.max(...xs), miny=Math.min(...ys), maxy=Math.max(...ys);
    const pad = 0.14;
    const sc = Math.min(W*(1-2*pad)/Math.max(maxx-minx,1e-4), H*(1-2*pad)/Math.max(maxy-miny,1e-4));
    const rcx=(minx+maxx)/2, rcy=(miny+maxy)/2;
    const xf = pts => pts.map(p => [W/2 + (p[0]-rcx)*sc, H/2 + (p[1]-rcy)*sc]);
    const sPts = xf(pMain);
    const { dense, ctrl } = catmullPts(sPts, closed, 14);
    const fullD = polyD(dense);
    const sfI = ctrl[((t.sf_idx||0) % sPts.length + sPts.length) % sPts.length];
    const rot = closed ? [...dense.slice(sfI,-1), ...dense.slice(0,sfI+1)] : dense;
    const cum=[0]; for(let i=0;i<rot.length-1;i++) cum.push(cum[i]+Math.hypot(rot[i+1][0]-rot[i][0], rot[i+1][1]-rot[i][1]));
    const tot = cum[cum.length-1] || 1;
    const splits = (t.sector_splits && t.sector_splits.length>=2) ? t.sector_splits : [0.33, 0.67];
    const s1=[], s2=[], s3=[];
    for(let i=0;i<rot.length;i++){
      const f = cum[i]/tot;
      if (f <= splits[0]) s1.push(rot[i]);
      else if (f <= splits[1]) { if (!s2.length && s1.length) s2.push(s1[s1.length-1]); s2.push(rot[i]); }
      else { if (!s3.length && s2.length) s3.push(s2[s2.length-1]); s3.push(rot[i]); }
    }
    if (s2.length && s1.length) s1.push(s2[0]);
    if (s3.length && s2.length) s2.push(s3[0]);
    const secCol = f => f <= splits[0] ? "#ef4444" : (f <= splits[1] ? "#06b6d4" : "#eab308");
    let extra = "";
    if (pPit.length >= 2){
      const pp = xf(pPit), pm = pp[Math.floor(pp.length/2)];
      extra += `<path d="${polyD(catmullPts(pp,false,8).dense)}" fill="none" stroke="#94a3b8" stroke-width="2.6" stroke-dasharray="6 5" stroke-linecap="round"/>`
        + `<rect x="${(pm[0]-6).toFixed(1)}" y="${(pm[1]-6).toFixed(1)}" width="12" height="12" rx="3" fill="#1e293b" stroke="#94a3b8" stroke-width="1"/>`
        + `<text x="${pm[0].toFixed(1)}" y="${(pm[1]+3).toFixed(1)}" font-family="ui-monospace,monospace" font-size="8" font-weight="700" fill="#f1f5f9" text-anchor="middle">P</text>`;
    }
    if (pCut.length >= 2){
      extra += `<path d="${polyD(catmullPts(xf(pCut),false,8).dense)}" fill="none" stroke="#22c55e" stroke-width="2.6" stroke-dasharray="6 4" stroke-linecap="round"/>`;
    }
    let ribbon = "";
    if (s1.length>=2) ribbon += `<path d="${polyD(s1)}" fill="none" stroke="#ef4444" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
    if (s2.length>=2) ribbon += `<path d="${polyD(s2)}" fill="none" stroke="#06b6d4" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
    if (s3.length>=2) ribbon += `<path d="${polyD(s3)}" fill="none" stroke="#eab308" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
    const nRot = rot.length, minGap = Math.max(12, Math.floor(nRot/10)), crossings = [];
    for (let i=0;i<nRot-1;i++){
      for (let j=i+minGap;j<nRot-1;j++){
        if (closed && (nRot - 1 - j + i) < minGap) continue;
        if (segCross(rot[i], rot[i+1], rot[j], rot[j+1])){
          if (!crossings.length || Math.abs(j - crossings[crossings.length-1]) >= 8) crossings.push(j);
        }
      }
    }
    let bridges = "";
    crossings.forEach(cj => {
      const lo = Math.max(0, cj - 7), hi = Math.min(nRot, cj + 8);
      if (hi - lo >= 2){
        const bd = polyD(rot.slice(lo, hi));
        const bcol = secCol(cum[Math.min(cj, nRot-1)] / tot);
        bridges += `<path d="${bd}" fill="none" stroke="#28344a" stroke-width="13.5" stroke-linecap="butt" stroke-linejoin="round" stroke-opacity="0.96"/>`
          + `<path d="${bd}" fill="none" stroke="#05080f" stroke-width="11.5" stroke-linecap="butt" stroke-linejoin="round"/>`
          + `<path d="${bd}" fill="none" stroke="${bcol}" stroke-width="7.2" stroke-linecap="round" stroke-linejoin="round"/>`;
      }
    });
    const sf = rot[0], sf2 = rot[Math.min(2, rot.length-1)];
    const ang = Math.atan2(sf2[1]-sf[1], sf2[0]-sf[0])*180/Math.PI;
    let chk = `<g transform="translate(${sf[0].toFixed(1)},${sf[1].toFixed(1)}) rotate(${ang.toFixed(1)})">`;
    for (let r=0;r<2;r++) for (let c=0;c<6;c++) chk += `<rect x="${(-2.5+r*2.5).toFixed(1)}" y="${(-9+c*3).toFixed(1)}" width="2.5" height="3" fill="${(r+c)%2===0?'#fff':'#0f172a'}"/>`;
    chk += `</g>`;
    let selRing = "";
    if (st.layer === "points" && st.selectedIdx >= 0 && st.selectedIdx < sPts.length){
      const sp = sPts[st.selectedIdx];
      selRing = `<circle cx="${sp[0].toFixed(1)}" cy="${sp[1].toFixed(1)}" r="8" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="3 2"/>`;
    }
    let tBadges = "";
    if (t.turn_markers){
      let area = 0; for (let i=0;i<sPts.length;i++){ const a=sPts[i], b=sPts[(i+1)%sPts.length]; area += a[0]*b[1]-b[0]*a[1]; }
      const sgn = area >= 0 ? 1 : -1;
      t.turn_markers.slice(0, 12).forEach(tm => {
        const ci = clamp(Number(tm.idx||0), 0, sPts.length-1);
        const di = ctrl[ci];
        const dp = closed ? (di-2+dense.length-1)%(dense.length-1) : Math.max(0, di-2);
        const dn = closed ? (di+2)%(dense.length-1) : Math.min(dense.length-1, di+2);
        const vx = dense[dn][0]-dense[dp][0], vy = dense[dn][1]-dense[dp][1];
        const vl = Math.hypot(vx, vy) || 1;
        let nx = -vy/vl*sgn, ny = vx/vl*sgn;
        if (tm.side === "in"){ nx=-nx; ny=-ny; }
        const bx = clamp(dense[di][0]+nx*15, 11, W-11);
        const by = clamp(dense[di][1]+ny*15, 11, H-11);
        const sc2 = (tm.severity==="hairpin"||tm.severity==="heavy") ? "#ef4444" : ((tm.severity==="chicane"||tm.severity==="medium") ? "#eab308" : "#94a3b8");
        tBadges += `<circle cx="${bx.toFixed(1)}" cy="${by.toFixed(1)}" r="7.2" fill="#0f172a" stroke="${sc2}" stroke-width="1.2"/>`
          + `<text x="${bx.toFixed(1)}" y="${(by+2.6).toFixed(1)}" font-family="ui-monospace,monospace" font-size="7.2" font-weight="700" fill="#f1f5f9" text-anchor="middle">${esc(tm.num)}</text>`;
      });
    }
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">`
      + `<line x1="8" y1="${H/2}" x2="${W-8}" y2="${H/2}" stroke="#161f31" stroke-width="0.8"/>`
      + `<line x1="${W/2}" y1="8" x2="${W/2}" y2="${H-8}" stroke="#161f31" stroke-width="0.8"/>`
      + `<path d="${fullD}" fill="none" stroke="#28344a" stroke-width="13.5" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path d="${fullD}" fill="none" stroke="#05080f" stroke-width="11.5" stroke-linecap="round" stroke-linejoin="round"/>`
      + extra + ribbon + bridges
      + `<path d="${fullD}" fill="none" stroke="#ffffff" stroke-width="0.9" stroke-opacity="0.14" stroke-linecap="round" stroke-linejoin="round"/>`
      + chk + tBadges + selRing + `</svg>`;
  }

  function canvasDims(t){
    if (t.reference_crop && Array.isArray(t.crop_size) && t.crop_size.length === 2){
      return [Number(t.crop_size[0]), Number(t.crop_size[1])];
    }
    return [600, 600];
  }

  function applyZoomSize(t){
    const [cw, ch] = canvasDims(t);
    const wrap = el("te-canvas-wrap");
    const vp = el("te-viewport");
    let scale = 1;
    if (st.zoom === "fit"){
      const vw = Math.max(300, vp.clientWidth - 28);
      const vh = Math.max(320, Math.min(window.innerHeight * 0.54, 520));
      scale = Math.min(vw / cw, vh / ch);
      if (!t.reference_crop) scale = Math.min(scale, 1.0);
    } else {
      scale = Number(st.zoom) || 1;
    }
    const dw = Math.max(120, Math.round(cw * scale));
    const dh = Math.max(120, Math.round(ch * scale));
    wrap.style.width = dw + "px";
    wrap.style.height = dh + "px";
    const img = wrap.querySelector("img");
    if (img){
      img.style.width = dw + "px";
      img.style.height = dh + "px";
      img.style.filter = "brightness(" + (st.brightness / 100) + ")";
      img.classList.toggle("pixelated", st.pixelated);
    }
  }

  function renderStageOverlay(t){
    const wrap = el("te-canvas-wrap");
    let svg = wrap.querySelector("svg.te-overlay-svg");
    const [cw, ch] = canvasDims(t);
    if (!svg){
      svg = document.createElementNS(NS, "svg");
      svg.classList.add("te-overlay-svg");
      wrap.appendChild(svg);
      wireSvgEvents(svg);
    }
    svg.setAttribute("viewBox", "0 0 " + cw + " " + ch);
    svg.innerHTML = "";

    if (!t.reference_crop){
      const bg = document.createElementNS(NS, "rect");
      bg.setAttribute("width", String(cw)); bg.setAttribute("height", String(ch));
      bg.setAttribute("fill", "#0b1120");
      svg.appendChild(bg);
      for (let k=1;k<10;k++){
        const pos = (cw * k / 10).toFixed(1);
        const l1 = document.createElementNS(NS, "line");
        l1.setAttribute("x1", pos); l1.setAttribute("y1", "0"); l1.setAttribute("x2", pos); l1.setAttribute("y2", String(ch));
        l1.setAttribute("stroke", k===5 ? "#334155" : "#1e293b"); l1.setAttribute("stroke-width", "1");
        svg.appendChild(l1);
        const l2 = document.createElementNS(NS, "line");
        l2.setAttribute("x1", "0"); l2.setAttribute("y1", pos); l2.setAttribute("x2", String(cw)); l2.setAttribute("y2", pos);
        l2.setAttribute("stroke", k===5 ? "#334155" : "#1e293b"); l2.setAttribute("stroke-width", "1");
        svg.appendChild(l2);
      }
    }

    const toPx = seq => (seq || []).map(p => [Number(p[0]) * cw, Number(p[1]) * ch]);
    const scaleFactor = Math.max(0.55, Math.min(2.2, Math.max(cw, ch) / 520));
    const addPath = (d, stroke, width, dash, op) => {
      const p = document.createElementNS(NS, "path");
      p.setAttribute("d", d); p.setAttribute("fill", "none");
      p.setAttribute("stroke", stroke); p.setAttribute("stroke-width", (width * scaleFactor).toFixed(2));
      p.setAttribute("stroke-linecap", "round"); p.setAttribute("stroke-linejoin", "round");
      if (dash) p.setAttribute("stroke-dasharray", dash);
      if (op != null) p.setAttribute("stroke-opacity", String(op));
      p.style.pointerEvents = "none";
      svg.appendChild(p);
    };

    const drawSeq = (key, col, closed, dash) => {
      const seq = t[key] || [];
      if (seq.length < 2) return;
      if (!st.showSpline) return;
      const isAct = st.layer === key;
      const { dense } = catmullPts(toPx(seq), closed, 10);
      if (st.showHalos && key === "points"){
        const step = 6;
        for (let i=0;i<dense.length-1;i+=step){
          const chPts = dense.slice(i, Math.min(dense.length, i+step+1));
          if (chPts.length >= 2){
            const d = polyD(chPts);
            addPath(d, "#05080f", 4.6, null, isAct ? 0.92 : 0.45);
            addPath(d, col, 2.2, dash, isAct ? 0.98 : 0.55);
          }
        }
      } else {
        const d = polyD(dense);
        addPath(d, "#05080f", 4.2, null, isAct ? 0.9 : 0.45);
        addPath(d, col, isAct ? 2.3 : 1.7, dash, isAct ? 0.98 : 0.65);
      }
    };

    const mainCol = PCOL[t.layout_provenance] || "#38bdf8";
    drawSeq("pit_lane", "#cbd5e1", false, "6 4");
    drawSeq("shortcut", "#22c55e", false, "6 4");
    drawSeq("points", mainCol, t.closed !== false, null);

    if (st.showDots){
      const drawDots = (key, dotCol) => {
        const seq = toPx(t[key] || []);
        const isAct = st.layer === key;
        const rBase = (isAct ? 5.2 : 3.2) * scaleFactor;
        seq.forEach((pt, idx) => {
          const isSf = key === "points" && idx === (((t.sf_idx||0) % seq.length + seq.length) % seq.length);
          const isSel = isAct && idx === st.selectedIdx;
          const c = document.createElementNS(NS, "circle");
          c.setAttribute("cx", pt[0].toFixed(1));
          c.setAttribute("cy", pt[1].toFixed(1));
          c.setAttribute("r", (isSel ? rBase + 2.4 : (isSf ? rBase + 1.5 : rBase)).toFixed(2));
          c.setAttribute("fill", isSf ? "#22c55e" : (isSel ? "#facc15" : dotCol));
          c.setAttribute("stroke", isSel ? "#05080f" : "#05080f");
          c.setAttribute("stroke-width", (isSel ? 2.4 : 1.4) * scaleFactor + "");
          c.setAttribute("fill-opacity", isAct ? "1" : "0.5");
          c.setAttribute("data-layer", key);
          c.setAttribute("data-idx", String(idx));
          c.classList.add("te-dot");
          svg.appendChild(c);

          if (st.showIdx && isAct){
            const tx = document.createElementNS(NS, "text");
            tx.setAttribute("x", (pt[0] + rBase + 2.5).toFixed(1));
            tx.setAttribute("y", (pt[1] + 3 * scaleFactor).toFixed(1));
            tx.setAttribute("font-family", "ui-monospace,monospace");
            tx.setAttribute("font-size", (9.5 * scaleFactor).toFixed(1));
            tx.setAttribute("font-weight", "700");
            tx.setAttribute("fill", isSel ? "#fde047" : "#f8fafc");
            tx.setAttribute("stroke", "#05080f");
            tx.setAttribute("stroke-width", (2.6 * scaleFactor).toFixed(1));
            tx.setAttribute("paint-order", "stroke");
            tx.style.pointerEvents = "none";
            tx.textContent = String(idx);
            svg.appendChild(tx);
          }
        });
      };
      ["pit_lane", "shortcut", "points"].forEach(k => {
        if (k !== st.layer) drawDots(k, k==="points" ? "#ff3b7f" : (k==="pit_lane" ? "#cbd5e1" : "#22c55e"));
      });
      drawDots(st.layer, st.layer==="points" ? "#ff3b7f" : (st.layer==="pit_lane" ? "#cbd5e1" : "#22c55e"));
    }
  }

  function svgClientToUv(svg, clientX, clientY){
    const rect = svg.getBoundingClientRect();
    const u = (clientX - rect.left) / Math.max(rect.width, 1);
    const v = (clientY - rect.top) / Math.max(rect.height, 1);
    return [roundCoord(u), roundCoord(v)];
  }

  function closestInsertIndex(pts, uv, closed){
    if (pts.length < 2) return pts.length;
    const segs = closed ? pts.length : pts.length - 1;
    let bestI = pts.length, bestD = Infinity;
    for (let i=0;i<segs;i++){
      const a = pts[i], b = pts[(i+1)%pts.length];
      const dx = b[0]-a[0], dy = b[1]-a[1];
      const l2 = dx*dx + dy*dy || 1e-9;
      const tt = clamp(((uv[0]-a[0])*dx + (uv[1]-a[1])*dy) / l2, 0, 1);
      const px = a[0] + tt*dx, py = a[1] + tt*dy;
      const d = Math.hypot(uv[0]-px, uv[1]-py);
      if (d < bestD){ bestD = d; bestI = i + 1; }
    }
    return bestI;
  }

  function insertVertex(t, uv){
    const seq = ensureLayerArray(t, st.layer);
    pushUndo(t);
    const closed = st.layer === "points" && t.closed !== false;
    const idx = closestInsertIndex(seq, uv, closed);
    seq.splice(idx, 0, uv);
    if (st.layer === "points"){
      if ((t.sf_idx || 0) >= idx) t.sf_idx = (t.sf_idx || 0) + 1;
      (t.turn_markers || []).forEach(m => { if (Number(m.idx) >= idx) m.idx = Number(m.idx) + 1; });
    }
    st.selectedIdx = idx;
    markDirty(t);
    renderDynamic(t);
    setStatus("Inserted " + st.layer + "[" + idx + "] at [" + uv[0].toFixed(4) + ", " + uv[1].toFixed(4) + "].", "ok");
  }

  function deleteVertex(t, idx){
    const seq = ensureLayerArray(t, st.layer);
    const minLen = st.layer === "points" ? (t.closed !== false ? 3 : 2) : 0;
    if (idx < 0 || idx >= seq.length) return;
    if (seq.length <= minLen){
      setStatus("Cannot delete: " + st.layer + " requires at least " + minLen + " vertices.", "warn");
      return;
    }
    pushUndo(t);
    seq.splice(idx, 1);
    if (st.layer === "points"){
      const n = seq.length;
      if ((t.sf_idx || 0) > idx) t.sf_idx = t.sf_idx - 1;
      if ((t.sf_idx || 0) >= n) t.sf_idx = 0;
      (t.turn_markers || []).forEach(m => {
        if (Number(m.idx) > idx) m.idx = Number(m.idx) - 1;
        else if (Number(m.idx) >= n) m.idx = Math.max(0, n - 1);
      });
    }
    st.selectedIdx = seq.length ? Math.min(idx, seq.length - 1) : -1;
    markDirty(t);
    renderDynamic(t);
    setStatus("Deleted " + st.layer + "[" + idx + "].", "ok");
  }

  function wireSvgEvents(svg){
    svg.addEventListener("pointerdown", e => {
      const t = curTrack(); if (!t) return;
      const dot = e.target.closest(".te-dot");
      if (e.button === 2 && dot){
        e.preventDefault();
        if (dot.dataset.layer !== st.layer){ st.layer = dot.dataset.layer; syncLayerBtns(); }
        deleteVertex(t, Number(dot.dataset.idx));
        return;
      }
      if (e.button !== 0) return;
      if (dot){
        const layer = dot.dataset.layer, idx = Number(dot.dataset.idx);
        if (layer !== st.layer){ st.layer = layer; syncLayerBtns(); }
        if (e.altKey){ e.preventDefault(); deleteVertex(t, idx); return; }
        pushUndo(t);
        st.selectedIdx = idx;
        st.dragging = { layer, idx, moved: false };
        svg.setPointerCapture(e.pointerId);
        renderDynamic(t);
        return;
      }
      const uv = svgClientToUv(svg, e.clientX, e.clientY);
      if (e.shiftKey || (st.layer !== "points" && (t[st.layer] || []).length < 2)){
        insertVertex(t, uv);
        return;
      }
      // Click close to spline inserts a vertex smoothly
      const seq = t[st.layer] || [];
      if (seq.length >= 2){
        const { dense } = catmullPts(seq, st.layer === "points" && t.closed !== false, 10);
        let minD = Infinity;
        for (const p of dense){ const d = Math.hypot(uv[0]-p[0], uv[1]-p[1]); if (d < minD) minD = d; }
        if (minD < 0.025){ insertVertex(t, uv); return; }
      }
      st.selectedIdx = -1;
      renderDynamic(t);
    });
    svg.addEventListener("pointermove", e => {
      if (!st.dragging) return;
      const t = curTrack(); if (!t) return;
      const uv = svgClientToUv(svg, e.clientX, e.clientY);
      const seq = ensureLayerArray(t, st.dragging.layer);
      seq[st.dragging.idx] = uv;
      st.dragging.moved = true;
      renderDynamic(t);
    });
    const endDrag = e => {
      if (!st.dragging) return;
      const t = curTrack();
      const moved = st.dragging.moved;
      st.dragging = null;
      try { svg.releasePointerCapture(e.pointerId); } catch(_e){}
      if (t && moved){
        markDirty(t);
        setStatus("Moved " + st.layer + "[" + st.selectedIdx + "] -> [" + t[st.layer][st.selectedIdx][0].toFixed(4) + ", " + t[st.layer][st.selectedIdx][1].toFixed(4) + "]", "");
      } else if (t && st.undo[t.id] && st.undo[t.id].length){
        st.undo[t.id].pop();
      }
    };
    svg.addEventListener("pointerup", endDrag);
    svg.addEventListener("pointercancel", endDrag);
    svg.addEventListener("contextmenu", e => {
      if (e.target.closest(".te-dot")) e.preventDefault();
    });
  }

  function renderInspector(t){
    const seq = t[st.layer] || [];
    const hasSel = st.selectedIdx >= 0 && st.selectedIdx < seq.length;
    el("te-sel-badge").textContent = hasSel ? (st.layer + "[" + st.selectedIdx + "]") : "None";
    const iu = el("te-inp-u"), iv = el("te-inp-v");
    iu.disabled = !hasSel; iv.disabled = !hasSel;
    iu.value = hasSel ? seq[st.selectedIdx][0].toFixed(4) : "";
    iv.value = hasSel ? seq[st.selectedIdx][1].toFixed(4) : "";
    el("te-set-sf").disabled = !(hasSel && st.layer === "points");
    el("te-del-pt").disabled = !hasSel;
    el("te-tm-add").disabled = !(hasSel && st.layer === "points");
    el("te-clear-layer").style.display = st.layer !== "points" && (t[st.layer]||[]).length ? "inline-flex" : "none";
    el("te-undo").disabled = !(st.undo[t.id] && st.undo[t.id].length);
    el("te-redo").disabled = !(st.redo[t.id] && st.redo[t.id].length);

    const tms = t.turn_markers || [];
    el("te-tm-count").textContent = String(tms.length);
    const list = el("te-tm-list");
    list.innerHTML = "";
    tms.forEach((m, mi) => {
      const row = document.createElement("div");
      row.className = "te-marker-row" + (st.layer === "points" && Number(m.idx) === st.selectedIdx ? " selected" : "");
      const numInp = document.createElement("input");
      numInp.className = "te-input-dark"; numInp.value = String(m.num ?? "");
      numInp.title = "Turn number";
      numInp.addEventListener("change", () => { pushUndo(t); m.num = numInp.value; markDirty(t); renderDynamic(t); });
      const nameInp = document.createElement("input");
      nameInp.className = "te-input-dark"; nameInp.value = String(m.name ?? "");
      nameInp.placeholder = "Corner name";
      nameInp.addEventListener("change", () => { pushUndo(t); m.name = nameInp.value; markDirty(t); });
      const sevSel = document.createElement("select");
      sevSel.className = "te-input-dark";
      ["fast", "medium", "heavy", "hairpin", "chicane"].forEach(sv => {
        const o = document.createElement("option"); o.value = sv; o.textContent = sv; sevSel.appendChild(o);
      });
      sevSel.value = m.severity || "medium";
      sevSel.addEventListener("change", () => { pushUndo(t); m.severity = sevSel.value; markDirty(t); renderDynamic(t); });
      const sideSel = document.createElement("select");
      sideSel.className = "te-input-dark";
      ["out", "in"].forEach(sd => { const o = document.createElement("option"); o.value = sd; o.textContent = sd; sideSel.appendChild(o); });
      sideSel.value = m.side || "out";
      sideSel.addEventListener("change", () => { pushUndo(t); m.side = sideSel.value; markDirty(t); renderDynamic(t); });
      const rmBtn = document.createElement("button");
      rmBtn.type = "button"; rmBtn.className = "ta-btn-dark"; rmBtn.textContent = "×";
      rmBtn.style.cssText = "padding:2px 6px;justify-content:center;";
      rmBtn.title = "Remove marker at vertex " + m.idx;
      rmBtn.addEventListener("click", () => { pushUndo(t); t.turn_markers.splice(mi, 1); markDirty(t); renderDynamic(t); });
      row.addEventListener("click", ev => {
        if (ev.target === row){ st.layer = "points"; syncLayerBtns(); st.selectedIdx = clamp(Number(m.idx||0), 0, t.points.length-1); renderDynamic(t); }
      });
      row.append(numInp, nameInp, sevSel, sideSel, rmBtn);
      list.appendChild(row);
    });
  }

  function renderDynamic(t){
    renderStageOverlay(t);
    el("te-f1-preview").innerHTML = buildF1PreviewSvg(t);
    renderInspector(t);
  }

  function loadTrackIntoStage(){
    const t = curTrack(); if (!t) return;
    st.selectedIdx = -1;
    const wrap = el("te-canvas-wrap");
    wrap.innerHTML = "";
    if (t.reference_crop){
      const img = document.createElement("img");
      img.setAttribute("src", "./" + String(t.reference_crop).replace(/^\/+/, ""));
      img.setAttribute("alt", "Reference crop for " + t.name);
      wrap.appendChild(img);
    }
    const [cw, ch] = canvasDims(t);
    el("te-stage-title").textContent = t.name + " (" + t.game + ")";
    el("te-stage-meta").textContent = t.layout_provenance + " · " + (t.coord_space || "crop_uv") + " · " + cw + "×" + ch + "px · " + t.points.length + " pts · S/F=" + (t.sf_idx||0);
    const slot = el("te-svg-slot");
    slot.innerHTML = "";
    const a = document.createElement("a");
    a.setAttribute("href", "./screenshots/tracks/" + encodeURIComponent(t.id) + ".svg");
    a.target = "_blank"; a.rel = "noopener";
    a.style.cssText = "color:#38bdf8;font-size:0.72rem;text-transform:none;letter-spacing:0;";
    a.textContent = "Committed SVG ↗";
    slot.appendChild(a);
    applyZoomSize(t);
    renderDynamic(t);
    try {
      const url = new URL(window.location.href);
      url.searchParams.set("track", t.id);
      window.history.replaceState(null, "", url.toString());
    } catch(_e){}
  }

  function syncLayerBtns(){
    document.querySelectorAll("#te-layer-grp .te-seg-btn").forEach(b => {
      b.classList.toggle("active", b.dataset.layer === st.layer);
    });
  }

  async function saveGameToLocalServer(rerender){
    const slug = st.gameSlug;
    const bundle = curBundle();
    if (!slug || !bundle) return;
    setStatus(rerender ? "Saving " + slug + ".json & regenerating SVGs + proof sheets..." : "Saving " + slug + ".json to disk...", "warn");
    try {
      const res = await fetch("/api/save-game" + (rerender ? "?rerender=1" : ""), {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ game_slug: slug, bundle })
      });
      const data = await res.json();
      if (!res.ok || !data.ok){
        setStatus("Save error: " + (data.error || res.status), "err");
        return;
      }
      ORIGINAL[slug] = clone(bundle);
      st.dirtyGames.delete(slug);
      bundle.tracks.forEach(t => { st.dirtyTracks.delete(t.id); removeDraft(slug, t.id); });
      populateGameSelect(); populateTrackSelect();
      setStatus("Saved! " + data.message, "ok");
    } catch(err){
      setStatus("Request failed: " + err.message, "err");
    }
  }

  async function downloadGameJson(){
    const slug = st.gameSlug;
    const bundle = curBundle();
    if (!slug || !bundle) return;
    const fname = slug + ".json";
    const text = JSON.stringify(bundle, null, 2) + "\n";
    if (window.showSaveFilePicker){
      try {
        const handle = await window.showSaveFilePicker({
          suggestedName: fname,
          types: [{ description: "JSON", accept: { "application/json": [".json"] } }]
        });
        const w = await handle.createWritable();
        await w.write(text);
        await w.close();
        setStatus("Saved " + fname + " via File System picker. Place in topics/top-down-racing/tracks/" + fname, "ok");
        return;
      } catch(e){
        if (e && e.name === "AbortError") return;
      }
    }
    const blob = new Blob([text], { type: "application/json" });
    const a = document.createElement("a");
    a.setAttribute("href", URL.createObjectURL(blob));
    a.download = fname;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1500);
    setStatus("Downloaded " + fname + ". Replace topics/top-down-racing/tracks/" + fname + " and run make validate.", "ok");
  }

  async function probeLocalServer(){
    try {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), 900);
      const res = await fetch("/api/ping", { signal: ctrl.signal, cache: "no-store" });
      clearTimeout(timer);
      if (res.ok){
        const j = await res.json();
        if (j && j.ok && j.mode === "local_disk"){
          st.localApi = true;
          const pill = el("te-mode-pill");
          pill.textContent = "● Local Disk Server Connected";
          pill.classList.add("local");
          updateSaveButtons();
        }
      }
    } catch(_e){}
  }

  // Event bindings
  el("te-game").addEventListener("change", e => {
    st.gameSlug = e.target.value;
    st.trackId = (curBundle().tracks[0] || {}).id || "";
    populateTrackSelect(); updateSaveButtons(); loadTrackIntoStage();
  });
  el("te-track").addEventListener("change", e => {
    st.trackId = e.target.value;
    loadTrackIntoStage();
  });
  document.querySelectorAll("#te-zoom-grp .te-seg-btn").forEach(b => {
    b.addEventListener("click", () => {
      document.querySelectorAll("#te-zoom-grp .te-seg-btn").forEach(x => x.classList.remove("active"));
      b.classList.add("active");
      st.zoom = b.dataset.zoom;
      const t = curTrack(); if (t) applyZoomSize(t);
    });
  });
  document.querySelectorAll("#te-layer-grp .te-seg-btn").forEach(b => {
    b.addEventListener("click", () => {
      st.layer = b.dataset.layer; st.selectedIdx = -1;
      syncLayerBtns();
      const t = curTrack(); if (t) renderDynamic(t);
    });
  });
  el("te-clear-layer").addEventListener("click", () => {
    const t = curTrack(); if (!t || st.layer === "points") return;
    pushUndo(t); t[st.layer] = []; st.selectedIdx = -1;
    markDirty(t); renderDynamic(t);
    setStatus("Cleared " + st.layer + ".", "warn");
  });
  el("te-bright").addEventListener("input", e => {
    st.brightness = Number(e.target.value);
    el("te-bright-val").textContent = st.brightness + "%";
    const t = curTrack(); if (t) applyZoomSize(t);
  });
  el("te-show-spline").addEventListener("change", e => { st.showSpline = e.target.checked; const t = curTrack(); if (t) renderDynamic(t); });
  el("te-show-dots").addEventListener("change", e => { st.showDots = e.target.checked; const t = curTrack(); if (t) renderDynamic(t); });
  el("te-show-idx").addEventListener("change", e => { st.showIdx = e.target.checked; const t = curTrack(); if (t) renderDynamic(t); });
  el("te-show-halos").addEventListener("change", e => { st.showHalos = e.target.checked; const t = curTrack(); if (t) renderDynamic(t); });
  el("te-pixelated").addEventListener("change", e => { st.pixelated = e.target.checked; const t = curTrack(); if (t) applyZoomSize(t); });
  el("te-snap").addEventListener("change", e => { st.snap = e.target.checked; });

  ["te-inp-u", "te-inp-v"].forEach((id, axis) => {
    el(id).addEventListener("change", e => {
      const t = curTrack(); if (!t || st.selectedIdx < 0) return;
      const val = parseFloat(e.target.value);
      if (Number.isNaN(val)) return;
      pushUndo(t);
      t[st.layer][st.selectedIdx][axis] = roundCoord(val);
      markDirty(t); renderDynamic(t);
    });
  });
  el("te-set-sf").addEventListener("click", () => {
    const t = curTrack(); if (!t || st.layer !== "points" || st.selectedIdx < 0) return;
    pushUndo(t); t.sf_idx = st.selectedIdx;
    markDirty(t); renderDynamic(t);
    setStatus("Start/Finish set to points[" + st.selectedIdx + "].", "ok");
  });
  el("te-rev-wind").addEventListener("click", () => {
    const t = curTrack(); if (!t) return;
    pushUndo(t);
    const n = t.points.length;
    t.points.reverse();
    t.sf_idx = (n - 1) - (((t.sf_idx || 0) % n + n) % n);
    (t.turn_markers || []).forEach(m => { m.idx = (n - 1) - clamp(Number(m.idx||0), 0, n-1); });
    if (st.layer === "points" && st.selectedIdx >= 0) st.selectedIdx = (n - 1) - st.selectedIdx;
    markDirty(t); renderDynamic(t);
    setStatus("Reversed main track winding order and remapped sf_idx & turn markers.", "ok");
  });
  el("te-del-pt").addEventListener("click", () => {
    const t = curTrack(); if (t) deleteVertex(t, st.selectedIdx);
  });
  el("te-tm-add").addEventListener("click", () => {
    const t = curTrack(); if (!t || st.layer !== "points" || st.selectedIdx < 0) return;
    pushUndo(t);
    if (!Array.isArray(t.turn_markers)) t.turn_markers = [];
    const nextNum = t.turn_markers.length + 1;
    t.turn_markers.push({ idx: st.selectedIdx, num: nextNum, name: "Turn " + nextNum, severity: "medium", side: "out" });
    markDirty(t); renderDynamic(t);
  });
  const doUndo = () => {
    const t = curTrack(); if (!t) return;
    const stack = st.undo[t.id]; if (!stack || !stack.length) return;
    if (!st.redo[t.id]) st.redo[t.id] = [];
    st.redo[t.id].push(clone(t));
    const prev = stack.pop();
    const b = curBundle();
    const bi = b.tracks.findIndex(x => x.id === t.id);
    b.tracks[bi] = prev;
    markDirty(prev); renderDynamic(prev);
    setStatus("Undid last change.", "");
  };
  const doRedo = () => {
    const t = curTrack(); if (!t) return;
    const stack = st.redo[t.id]; if (!stack || !stack.length) return;
    if (!st.undo[t.id]) st.undo[t.id] = [];
    st.undo[t.id].push(clone(t));
    const nxt = stack.pop();
    const b = curBundle();
    const bi = b.tracks.findIndex(x => x.id === t.id);
    b.tracks[bi] = nxt;
    markDirty(nxt); renderDynamic(nxt);
    setStatus("Redid change.", "");
  };
  el("te-undo").addEventListener("click", doUndo);
  el("te-redo").addEventListener("click", doRedo);
  el("te-reset-track").addEventListener("click", () => {
    const t = curTrack(); if (!t) return;
    const orig = origTrack(st.gameSlug, t.id); if (!orig) return;
    pushUndo(t);
    const b = curBundle();
    const bi = b.tracks.findIndex(x => x.id === t.id);
    b.tracks[bi] = clone(orig);
    st.dirtyTracks.delete(t.id);
    removeDraft(st.gameSlug, t.id);
    if (!b.tracks.some(x => st.dirtyTracks.has(x.id))) st.dirtyGames.delete(st.gameSlug);
    populateGameSelect(); populateTrackSelect(); loadTrackIntoStage();
    setStatus("Reset " + t.id + " to committed JSON.", "warn");
  });
  el("te-clear-drafts").addEventListener("click", () => {
    localStorage.removeItem(DRAFT_KEY);
    el("te-clear-drafts").style.display = "none";
    Object.keys(ORIGINAL).forEach(slug => { BUNDLES[slug] = clone(ORIGINAL[slug]); });
    st.dirtyGames.clear(); st.dirtyTracks.clear();
    populateGameSelect(); populateTrackSelect(); loadTrackIntoStage();
    setStatus("Cleared all localStorage drafts and reverted to committed JSON.", "warn");
  });
  el("te-save-local").addEventListener("click", () => saveGameToLocalServer(false));
  el("te-save-rerender").addEventListener("click", () => saveGameToLocalServer(true));
  el("te-download").addEventListener("click", downloadGameJson);
  el("te-copy-track").addEventListener("click", async () => {
    const t = curTrack(); if (!t) return;
    try {
      await navigator.clipboard.writeText(JSON.stringify(t, null, 2));
      setStatus("Copied " + t.id + " JSON to clipboard.", "ok");
    } catch(_e){
      setStatus("Clipboard copy blocked — use Download Game JSON.", "warn");
    }
  });
  el("te-load-file").addEventListener("change", e => {
    const file = e.target.files && e.target.files[0]; if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const obj = JSON.parse(String(reader.result));
        if (Array.isArray(obj.tracks) && obj.game_slug && BUNDLES[obj.game_slug]){
          BUNDLES[obj.game_slug] = obj;
          st.gameSlug = obj.game_slug;
          st.trackId = obj.tracks[0].id;
          st.dirtyGames.add(obj.game_slug);
          obj.tracks.forEach(tr => { st.dirtyTracks.add(tr.id); persistDraft(obj.game_slug, tr); });
          populateGameSelect(); populateTrackSelect(); updateSaveButtons(); loadTrackIntoStage();
          setStatus("Loaded " + file.name + " into " + obj.game_slug + ".json.", "ok");
        } else {
          setStatus("Unrecognized game JSON format (expected game_slug + tracks[]).", "err");
        }
      } catch(err){
        setStatus("Failed to parse JSON: " + err.message, "err");
      }
    };
    reader.readAsText(file);
    e.target.value = "";
  });

  document.addEventListener("keydown", e => {
    const tag = (e.target && e.target.tagName || "").toLowerCase();
    if (tag === "input" || tag === "select" || tag === "textarea") return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z"){
      e.preventDefault();
      if (e.shiftKey) doRedo(); else doUndo();
    } else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "y"){
      e.preventDefault(); doRedo();
    } else if (e.key === "Delete" || e.key === "Backspace"){
      const t = curTrack(); if (t && st.selectedIdx >= 0){ e.preventDefault(); deleteVertex(t, st.selectedIdx); }
    }
  });
  window.addEventListener("resize", () => { const t = curTrack(); if (t && st.zoom === "fit") applyZoomSize(t); });

  // Init from ?track=<id> or default to nsgp_cote_dazur_short
  loadDrafts();
  const params = new URLSearchParams(window.location.search);
  const reqId = params.get("track") || "nsgp_cote_dazur_short";
  const foundSlug = findByTrackId(reqId);
  st.gameSlug = foundSlug || (GAME_ORDER.includes("new_star_gp") ? "new_star_gp" : GAME_ORDER[0]);
  st.trackId = foundSlug ? reqId : (curBundle().tracks[0].id);
  populateGameSelect();
  populateTrackSelect();
  updateSaveButtons();
  loadTrackIntoStage();
  probeLocalServer();
})();
</script>
"""


def build_track_editor_page(
    t_out: Path,
    meta: dict,
    td: Path,
    *,
    has_publishing_playbook: bool = False,
    book_downloads: dict | None = None,
    lastmod: str | None = None,
) -> None:
    slug = meta.get("slug", "top-down-racing")
    te_url = f"{SITE_BASE_URL}{slug}/track-editor.html"
    topic_url = f"{SITE_BASE_URL}{slug}/"
    te_title = f'Interactive Track Spline Editor — {meta["title"]}'
    te_desc = (
        "Interactive browser-based spline editor for tracing and refining top-down "
        "racing circuit centerlines against source reference overlays."
    )
    te_ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": te_title,
        "description": te_desc,
        "url": te_url,
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "Any",
        "author": {"@type": "Person", "name": AUTHOR_NAME},
        "isPartOf": {
            "@type": "Book",
            "name": meta["title"],
            "url": topic_url,
        },
    }
    if lastmod:
        te_ld["dateModified"] = lastmod
    tracks_dir = td / "tracks"
    bundles = load_game_bundles(tracks_dir)
    payload = {
        "gameOrder": list(bundles.keys()),
        "bundles": bundles,
    }
    raw_json = json.dumps(payload, ensure_ascii=False)
    safe_json = raw_json.replace("</", "<\\/")
    json_tag = f'<script id="track-editor-data" type="application/json">\n{safe_json}\n</script>'
    body_html = TRACK_EDITOR_BODY.replace("__TRACK_EDITOR_JSON_TAG__", json_tag)
    sidebar_html = build_sidebar(
        meta,
        "__track_editor__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = page_shell(
        title=te_title,
        rel_root="../",
        body_html=body_html,
        description=te_desc,
        canonical_url=te_url,
        og_type="website",
        json_ld=te_ld,
        layout_class="no-toc",
        sidebar_html=sidebar_html,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./tracks.html",
        topic_slug=slug,
        tool_label="Track Atlas",
    )
    (t_out / "track-editor.html").write_text(out_html, encoding="utf-8")


def build_toc(toc_entries: list[tuple[int, str, str]]) -> str:
    if not toc_entries:
        return ""
    items = [
        f'<li><a class="lvl-{lvl}" href="#{sid}">{html.escape(lbl)}</a></li>'
        for lvl, sid, lbl in toc_entries
    ]
    return f'<nav class="toc-col" aria-label="On this page"><div class="toc-title">On this page</div><ul class="toc-list">{"".join(items)}</ul></nav>'


MOSAIC_LABELS = {
    "indie-marketing-publishing": "Publishing Playbook",
    "point-and-click": "Point & Click",
    "squad-tactics-shmup": "Squad Tactics",
    "top-down-racing": "Top-Down Racing",
    "deduction-and-metroidbrainias": "Deduction & Mystery",
    "turn-based-tactics": "Turn-Based Tactics",
}


def build_site(out_dir: Path, books_dir: Path | None = None) -> int:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    assets_dir = out_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (assets_dir / "app.js").write_text(APP_JS, encoding="utf-8")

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
    git_lastmods = _load_git_lastmods(REPO_ROOT)
    page_lastmods: dict[str, str] = {}
    all_root_source_paths: list[Path] = []
    if (REPO_ROOT / "README.md").exists():
        all_root_source_paths.append(REPO_ROOT / "README.md")

    for td in topic_dirs:
        slug = td.name
        meta = metas[slug]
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
        total_shots_all += shot_count
        manifest_src = td / "screenshots_manifest.json"
        if manifest_src.exists():
            shutil.copy2(manifest_src, t_out / "screenshots_manifest.json")
        cover_src = td / "cover.jpg"
        has_cover_jpg = cover_src.exists()
        if has_cover_jpg:
            shutil.copy2(cover_src, t_out / "cover.jpg")

        # Copy built PDF & EPUB editions when --books-dir is supplied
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

        chapter_heroes, showcase_shots = resolve_topic_media(td, meta)
        if showcase_shots:
            mosaic_candidates.append((slug, showcase_shots[0]))

        ordered: list[tuple[str, dict]] = [
            (part["title"], ch) for part in meta["parts"] for ch in part["chapters"]
        ]
        total_chapters_all += len(ordered)
        search_docs: list[dict] = []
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
            ch_lastmod = _max_lastmod([src_md], git_lastmods)
            if ch_lastmod:
                page_lastmods[ch_url] = ch_lastmod
            ch_desc = extract_chapter_description(raw, fallback=f'{ch["title"]} — {meta["title"]}')
            ch_ld: dict = {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": ch["title"],
                "description": ch_desc,
                "url": ch_url,
                "author": {"@type": "Person", "name": AUTHOR_NAME},
                "inLanguage": "en",
                "wordCount": wc,
                "articleSection": part_title,
                "isPartOf": {
                    "@type": "Book",
                    "name": meta["title"],
                    "url": topic_url,
                },
            }
            if ch_lastmod:
                ch_ld["dateModified"] = ch_lastmod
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
            total_pages += 1

        (t_out / "search-index.json").write_text(json.dumps(search_docs, ensure_ascii=False), encoding="utf-8")
        if slug == "point-and-click":
            sc_spec = td / "chapters" / "42_comparative_game_evaluation_scorecard.md"
            sc_lastmod = _max_lastmod([sc_spec], git_lastmods)
            if sc_lastmod:
                page_lastmods[f"{SITE_BASE_URL}{slug}/scorecard.html"] = sc_lastmod
            build_scorecard_page(
                t_out,
                meta,
                has_publishing_playbook=has_publishing_playbook,
                book_downloads=book_dl,
                lastmod=sc_lastmod,
            )
            total_pages += 1
        elif has_tracks:
            track_sources: list[Path] = []
            track_spec = td / "chapters" / "34_modern_track_layout_atlas_and_ideal_track_blueprint.md"
            if track_spec.exists():
                track_sources.append(track_spec)
            if (td / "tracks").is_dir():
                track_sources.extend(sorted((td / "tracks").glob("*.json")))
                tracks_lastmod = _max_lastmod(track_sources, git_lastmods)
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
                total_pages += 1
                build_track_editor_page(
                    t_out,
                    meta,
                    td,
                    has_publishing_playbook=has_publishing_playbook,
                    book_downloads=book_dl,
                    lastmod=tracks_lastmod,
                )
                total_pages += 1
            else:
                if (td / "tracks_data.json").exists():
                    track_sources.append(td / "tracks_data.json")
                tracks_lastmod = _max_lastmod(track_sources, git_lastmods)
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
                total_pages += 1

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
        all_root_source_paths.extend(topic_source_paths)
        topic_lastmod = _max_lastmod(topic_source_paths, git_lastmods)
        if topic_lastmod:
            page_lastmods[topic_url] = topic_lastmod
        topic_desc = meta.get("subtitle") or f'{meta["title"]} — {len(ordered)}-chapter research monograph.'
        book_ld: dict = {
            "@context": "https://schema.org",
            "@type": "Book",
            "name": meta["title"],
            "description": topic_desc,
            "url": topic_url,
            "author": {"@type": "Person", "name": AUTHOR_NAME},
            "inLanguage": "en",
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_BASE_URL},
        }
        if meta.get("compiled_date"):
            book_ld["datePublished"] = meta["compiled_date"]
        if topic_lastmod:
            book_ld["dateModified"] = topic_lastmod
        if has_cover_jpg:
            book_ld["image"] = f"{topic_url}cover.jpg"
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
        total_pages += 1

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
        if meta.get("category", "genre") == "general":
            general_cards.append(card_html)
        else:
            genre_cards.append(card_html)

    # Combined global search index across all monographs
    (out_dir / "search-index.json").write_text(
        json.dumps(global_search_docs, ensure_ascii=False), encoding="utf-8"
    )

    # Root catalog index.html
    root_readme_html = ""
    root_readme = REPO_ROOT / "README.md"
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
    root_lastmod = _max_lastmod(all_root_source_paths, git_lastmods)
    if root_lastmod:
        page_lastmods[SITE_BASE_URL] = root_lastmod
    root_ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_NAME,
        "url": SITE_BASE_URL,
        "description": root_desc,
        "author": {"@type": "Person", "name": AUTHOR_NAME},
        "hasPart": [
            {
                "@type": "Book",
                "name": metas[td.name]["title"],
                "url": f"{SITE_BASE_URL}{td.name}/",
            }
            for td in topic_dirs
        ],
    }
    if root_lastmod:
        root_ld["dateModified"] = root_lastmod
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
    total_pages += 1
    sitemap_count = write_sitemap(out_dir, page_lastmods=page_lastmods)
    print(
        f"BUILT SITE -> {out_dir} ({total_pages} HTML pages across {len(topic_dirs)} topic(s); sitemap.xml with {sitemap_count} URLs)"
    )
    return 0


def _canonical_page_url(rel: Path, base_url: str = SITE_BASE_URL) -> str:
    rel_posix = rel.as_posix()
    if rel_posix == "index.html":
        return base_url
    if rel_posix.endswith("/index.html"):
        return f"{base_url}{rel_posix[:-len('index.html')]}"
    return f"{base_url}{rel_posix}"


def write_sitemap(
    out_dir: Path,
    base_url: str = SITE_BASE_URL,
    page_lastmods: dict[str, str] | None = None,
) -> int:
    all_urls = {_canonical_page_url(hf.relative_to(out_dir), base_url) for hf in out_dir.rglob("*.html")}
    ordered = ([base_url] if base_url in all_urls else []) + sorted(all_urls - {base_url})
    lastmods = page_lastmods or {}

    ET.register_namespace("", SITEMAP_NS)
    urlset = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    for url in ordered:
        url_el = ET.SubElement(urlset, f"{{{SITEMAP_NS}}}url")
        loc_el = ET.SubElement(url_el, f"{{{SITEMAP_NS}}}loc")
        loc_el.text = url
        lm = lastmods.get(url)
        if lm:
            lm_el = ET.SubElement(url_el, f"{{{SITEMAP_NS}}}lastmod")
            lm_el.text = lm

    ET.indent(urlset, space="  ")
    sitemap_path = out_dir / "sitemap.xml"
    ET.ElementTree(urlset).write(sitemap_path, encoding="utf-8", xml_declaration=True)
    sitemap_path.write_text(
        sitemap_path.read_text(encoding="utf-8").rstrip("\n") + "\n",
        encoding="utf-8",
    )
    return len(ordered)


def verify_site(out_dir: Path) -> int:
    html_files = sorted(out_dir.rglob("*.html"))
    if not html_files:
        print("ERROR: no HTML files found in", out_dir, file=sys.stderr)
        return 1
    errs: list[str] = []
    attr_re = re.compile(r'(?<![\w-])(?:href|src)="([^"]+)"')
    img_tag_re = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
    code_strip_re = re.compile(r"<pre class=\"code-block\">.*?</pre>|<code>.*?</code>", re.DOTALL)
    attr_strip_re = re.compile(r'data-mermaid-src="[^"]*"')
    json_ld_re = re.compile(
        r'<script type="application/ld\+json">\s*(.*?)\s*</script>',
        re.DOTALL,
    )
    meta_desc_re = re.compile(r'<meta name="description" content="([^"]+)">')

    for hf in html_files:
        rel = hf.relative_to(out_dir)
        text = hf.read_text(encoding="utf-8")
        if "\x00" in text:
            errs.append(f"{rel}: contains unresolved placeholder NUL token")
        for m in attr_re.finditer(text):
            val = html.unescape(m.group(1)).strip()
            if not val or val.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:")):
                continue
            path_part = unquote(val.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            if path_part.endswith(".md"):
                errs.append(f"{rel}: unexpected internal .md link -> {val}")
            target = (hf.parent / path_part).resolve()
            if not target.exists():
                errs.append(f"{rel}: broken local asset/link -> {val}")
        for im_tag in img_tag_re.findall(text):
            if 'fetchpriority="high"' in im_tag and 'loading="lazy"' in im_tag:
                errs.append(f"{rel}: LCP image combines fetchpriority='high' with loading='lazy'")
        if len(rel.parts) == 3 and rel.parts[1] == "chapters":
            if 'class="chapter-hero"' not in text:
                errs.append(f"{rel}: missing chapter-hero header")
            if 'fetchpriority="high"' not in text:
                errs.append(f"{rel}: missing fetchpriority='high' hero image")
        elif len(rel.parts) == 2 and rel.name == "index.html":
            if 'class="topic-hero"' not in text:
                errs.append(f"{rel}: missing topic-hero banner")
            if 'class="chapter-card-media"' not in text:
                errs.append(f"{rel}: missing illustrated chapter-card-media")
        if f"googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}" not in text:
            errs.append(f"{rel}: missing GA4 gtag.js snippet ({GA4_MEASUREMENT_ID})")
        if f"gtag('config', '{GA4_MEASUREMENT_ID}', {{ content_group: '{GA4_CONTENT_GROUP}' }})" not in text:
            errs.append(f"{rel}: missing GA4 config call for {GA4_MEASUREMENT_ID} ({GA4_CONTENT_GROUP})")
        expected_url = _canonical_page_url(rel)
        if not meta_desc_re.search(text):
            errs.append(f"{rel}: missing or empty meta description")
        if f'<link rel="canonical" href="{html.escape(expected_url, quote=True)}">' not in text:
            errs.append(f"{rel}: missing canonical link for {expected_url}")
        for prop in ("og:type", "og:site_name", "og:title", "og:description", "og:url"):
            if f'property="{prop}"' not in text:
                errs.append(f"{rel}: missing {prop} meta tag")
        if f'<meta property="og:url" content="{html.escape(expected_url, quote=True)}">' not in text:
            errs.append(f"{rel}: og:url does not match canonical {expected_url}")
        for name in ("twitter:card", "twitter:title", "twitter:description"):
            if f'name="{name}"' not in text:
                errs.append(f"{rel}: missing {name} meta tag")
        ld_match = json_ld_re.search(text)
        if not ld_match:
            errs.append(f"{rel}: missing JSON-LD script block")
        else:
            ld_raw = ld_match.group(1)
            if "</" in ld_raw:
                errs.append(f"{rel}: JSON-LD contains unescaped '</'")
            try:
                ld_obj = json.loads(ld_raw)
            except json.JSONDecodeError as exc:
                errs.append(f"{rel}: invalid JSON-LD ({exc})")
            else:
                if not isinstance(ld_obj, dict) or not ld_obj.get("@context") or not ld_obj.get("@type"):
                    errs.append(f"{rel}: JSON-LD missing @context or @type")
        body_no_code = code_strip_re.sub("", attr_strip_re.sub("", text))
        if r"\$" in body_no_code:
            idx = body_no_code.index(r"\$")
            ctx = body_no_code[max(0, idx - 16) : idx + 20]
            errs.append(f"{rel}: raw '\\$' visible outside code -> {ctx!r}")

    sitemap_path = out_dir / "sitemap.xml"
    if not sitemap_path.is_file():
        errs.append("sitemap.xml: missing generated sitemap.xml")
    else:
        try:
            sm_root = ET.parse(sitemap_path).getroot()
        except ET.ParseError as exc:
            errs.append(f"sitemap.xml: invalid XML ({exc})")
        else:
            if sm_root.tag != f"{{{SITEMAP_NS}}}urlset":
                errs.append(f"sitemap.xml: expected root tag <urlset>, got {sm_root.tag!r}")
            url_els = sm_root.findall(f"{{{SITEMAP_NS}}}url")
            found_urls = [
                el.text.strip()
                for url_el in url_els
                if (el := url_el.find(f"{{{SITEMAP_NS}}}loc")) is not None and el.text
            ]
            if len(found_urls) != len(set(found_urls)):
                errs.append("sitemap.xml: contains duplicate <loc> entries")
            if SITE_BASE_URL not in found_urls:
                errs.append(f"sitemap.xml: missing root URL {SITE_BASE_URL}")
            out_of_scope = sorted(u for u in found_urls if not u.startswith(SITE_BASE_URL))
            if out_of_scope:
                errs.append(f"sitemap.xml: out-of-scope URLs -> {out_of_scope[:5]}")
            expected_urls = {_canonical_page_url(hf.relative_to(out_dir)) for hf in html_files}
            missing_urls = sorted(expected_urls - set(found_urls))
            extra_urls = sorted(set(found_urls) - expected_urls)
            if missing_urls or extra_urls:
                errs.append(
                    f"sitemap.xml: URL mismatch (missing={len(missing_urls)}, extra={len(extra_urls)})"
                )
            if sm_root.findall(f".//{{{SITEMAP_NS}}}priority") or sm_root.findall(
                f".//{{{SITEMAP_NS}}}changefreq"
            ):
                errs.append("sitemap.xml: should omit <priority> and <changefreq>")
            invalid_lastmods: list[str] = []
            lastmod_count = 0
            for url_el in url_els:
                lm_el = url_el.find(f"{{{SITEMAP_NS}}}lastmod")
                if lm_el is None or not lm_el.text:
                    continue
                lastmod_count += 1
                lm_text = lm_el.text.strip()
                if not W3C_DATETIME_RE.match(lm_text):
                    invalid_lastmods.append(lm_text)
                else:
                    try:
                        datetime.fromisoformat(lm_text)
                    except ValueError:
                        invalid_lastmods.append(lm_text)
            if invalid_lastmods:
                errs.append(f"sitemap.xml: invalid <lastmod> values -> {invalid_lastmods[:5]}")
            if (REPO_ROOT / ".git").exists() and lastmod_count != len(found_urls):
                errs.append(
                    f"sitemap.xml: expected {len(found_urls)} <lastmod> entries, found {lastmod_count}"
                )

    print(f"Verified {len(html_files)} HTML pages in {out_dir}.")
    if errs:
        print(f"FAILED site verification with {len(errs)} error(s):")
        for e in errs[:40]:
            print(f"  - {e}")
        return 1
    print("PASS: zero static-site verification errors.")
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
        return verify_site(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
