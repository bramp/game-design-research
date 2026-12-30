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
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"
REPO_URL = "https://github.com/bramp/game-design-research"
SITE_BASE_URL = "https://bramp.net/game-design-research/"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"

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


def page_shell(
    *,
    title: str,
    rel_root: str,
    body_html: str,
    layout_class: str = "",
    sidebar_html: str = "",
    toc_html: str = "",
    search_index_rel: str = "",
    site_base_rel: str = "./",
    scorecard_href: str = "",
    topic_slug: str = "catalog",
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
        f'<a class="icon-btn" href="{html.escape(scorecard_href, quote=True)}" aria-label="Open interactive scorecard">{SVG_SCORE}<span class="btn-label">Scorecard</span></a>'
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
) -> None:
    sidebar_html = build_sidebar(
        meta,
        "__scorecard__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = page_shell(
        title=f'Interactive 100-Pt Evaluation Scorecard — {meta["title"]}',
        rel_root="../",
        body_html=SCORECARD_BODY,
        layout_class="no-toc",
        sidebar_html=sidebar_html,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./scorecard.html",
        topic_slug=meta.get("slug", "point-and-click"),
    )
    (t_out / "scorecard.html").write_text(out_html, encoding="utf-8")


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

    for td in topic_dirs:
        slug = td.name
        meta = metas[slug]
        t_out = out_dir / slug
        ch_out = t_out / "chapters"
        ch_out.mkdir(parents=True, exist_ok=True)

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
            out_html = page_shell(
                title=f'{ch["title"]} — {meta["title"]}',
                rel_root="../../",
                body_html=main_html,
                layout_class=layout_cls,
                sidebar_html=sidebar_html,
                toc_html=toc_html,
                search_index_rel="../search-index.json",
                site_base_rel="../",
                scorecard_href="../scorecard.html" if slug == "point-and-click" else "",
                topic_slug=slug,
                needs_mermaid=needs_mmd,
                needs_math=needs_math,
            )
            (ch_out / f"{stem}.html").write_text(out_html, encoding="utf-8")
            total_pages += 1

        (t_out / "search-index.json").write_text(json.dumps(search_docs, ensure_ascii=False), encoding="utf-8")
        if slug == "point-and-click":
            build_scorecard_page(
                t_out,
                meta,
                has_publishing_playbook=has_publishing_playbook,
                book_downloads=book_dl,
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
            else ""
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
        (t_out / "index.html").write_text(
            page_shell(
                title=meta["title"],
                rel_root="../",
                body_html=topic_main,
                layout_class="no-toc",
                sidebar_html=t_sidebar,
                search_index_rel="./search-index.json",
                site_base_rel="./",
                scorecard_href="./scorecard.html" if slug == "point-and-click" else "",
                topic_slug=slug,
            ),
            encoding="utf-8",
        )
        total_pages += 1

        sc_card_btn = (
            f'<a class="btn-secondary" href="./{html.escape(slug)}/scorecard.html">Interactive Scorecard</a>'
            if slug == "point-and-click"
            else ""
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
    (out_dir / "index.html").write_text(
        page_shell(
            title="Video Game Design Research",
            rel_root="./",
            body_html=root_body,
            layout_class="catalog",
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./point-and-click/scorecard.html",
            topic_slug="catalog",
        ),
        encoding="utf-8",
    )
    total_pages += 1
    sitemap_count = write_sitemap(out_dir)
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


def write_sitemap(out_dir: Path, base_url: str = SITE_BASE_URL) -> int:
    all_urls = {_canonical_page_url(hf.relative_to(out_dir), base_url) for hf in out_dir.rglob("*.html")}
    ordered = ([base_url] if base_url in all_urls else []) + sorted(all_urls - {base_url})

    ET.register_namespace("", SITEMAP_NS)
    urlset = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    for url in ordered:
        url_el = ET.SubElement(urlset, f"{{{SITEMAP_NS}}}url")
        loc_el = ET.SubElement(url_el, f"{{{SITEMAP_NS}}}loc")
        loc_el.text = url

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
            found_urls = [
                el.text.strip()
                for el in sm_root.findall(f"{{{SITEMAP_NS}}}url/{{{SITEMAP_NS}}}loc")
                if el.text
            ]
            if len(found_urls) != len(set(found_urls)):
                errs.append("sitemap.xml: contains duplicate <loc> entries")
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
