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
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"
REPO_URL = "https://github.com/bramp/game-design-research"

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


def rewrite_href(href: str, context: str, compiled_names: set[str], topic_slugs: set[str]) -> str:
    """Rewrite relative Markdown links into generated static HTML paths."""
    if not href or href.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return href
    if "#" in href:
        path_part, frag = href.split("#", 1)
        frag_suffix = f"#{frag}"
    else:
        path_part, frag_suffix = href, ""

    if any(path_part.endswith(name) for name in compiled_names):
        if context == "root" and path_part.startswith("topics/"):
            return path_part[len("topics/") :] + frag_suffix
        return path_part + frag_suffix

    if context == "chapter":
        if path_part == "../../README.md":
            return "../../index.html" + frag_suffix
        if path_part == "../README.md":
            return "../index.html" + frag_suffix
        if path_part.endswith(".md"):
            return path_part[:-3] + ".html" + frag_suffix
        return href
    if context == "topic":
        if path_part == "../../README.md":
            return "../index.html" + frag_suffix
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
    compiled_names: set[str],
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
        new_href = rewrite_href(raw_href, context, compiled_names, topic_slugs)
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


def parse_list_block(lines: list[str], start: int, context: str, compiled_names: set[str], topic_slugs: set[str]) -> tuple[str, int]:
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
        out.append(f"<li>{render_inline(content, context, compiled_names, topic_slugs)}")

    while stack:
        _, closing_tag = stack.pop()
        out.append(f"</li></{closing_tag}>")
    return "".join(out), i


def render_markdown(
    md_text: str,
    context: str,
    compiled_names: set[str],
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
            inner = render_inline(raw_title, context, compiled_names, topic_slugs)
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
                    caption_html = f"<figcaption>{render_inline(m_cap.group(1), context, compiled_names, topic_slugs)}</figcaption>"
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
                    f'<th style="text-align:{aligns[ci] if ci < len(aligns) else "left"}">{render_inline(cell, context, compiled_names, topic_slugs)}</th>'
                    for ci, cell in enumerate(headers)
                )
                tbody_rows = []
                for row in rows:
                    tds = "".join(
                        f'<td style="text-align:{aligns[ci] if ci < len(aligns) else "left"}">{render_inline(row[ci] if ci < len(row) else "", context, compiled_names, topic_slugs)}</td>'
                        for ci in range(max(len(headers), len(row)))
                    )
                    tbody_rows.append(f"<tr>{tds}</tr>")
                out.append(
                    f'<div class="table-wrap"><table><thead><tr>{thead_cells}</tr></thead><tbody>{"".join(tbody_rows)}</tbody></table></div>'
                )
                continue

        # Blockquote
        if st.startswith(">"):
            bq_lines: list[str] = []
            while i < n and processed[i].lstrip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", processed[i]))
                i += 1
            bq_html, _, _ = render_markdown(
                "\n".join(bq_lines), context, compiled_names, topic_slugs, strip_first_h1=False
            )
            out.append(f"<blockquote>{bq_html}</blockquote>")
            continue

        # Lists
        if UL_RE.match(ln) or OL_RE.match(ln):
            list_html, i = parse_list_block(processed, i, context, compiled_names, topic_slugs)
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
        out.append(f'<p>{render_inline(" ".join(para_lines), context, compiled_names, topic_slugs)}</p>')

    return "\n".join(out), toc, h1_title


STYLE_CSS = """/* Scholarly Book Theme — Video Game Design Research */
:root {
  --bg: #fafaf8;
  --bg-elev: #ffffff;
  --bg-muted: #f2f1ec;
  --border: #e3e0d8;
  --text: #1c1b18;
  --text-muted: #5f5b52;
  --accent: #1d4e89;
  --accent-soft: #e8f0f9;
  --accent-hover: #143a66;
  --code-bg: #f4f2ec;
  --shadow: 0 1px 3px rgba(20, 18, 12, 0.06), 0 8px 24px rgba(20, 18, 12, 0.05);
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-serif: "Source Serif 4", Georgia, "Times New Roman", serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  --sidebar-w: 290px;
  --toc-w: 230px;
  --topbar-h: 58px;
}

[data-theme="dark"] {
  --bg: #121417;
  --bg-elev: #191c21;
  --bg-muted: #20242b;
  --border: #2c313b;
  --text: #e8e6e1;
  --text-muted: #a1a6b0;
  --accent: #73aee8;
  --accent-soft: #1b2c3f;
  --accent-hover: #9bc5f0;
  --code-bg: #1d2128;
  --shadow: 0 1px 3px rgba(0, 0, 0, 0.35), 0 10px 28px rgba(0, 0, 0, 0.35);
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: calc(var(--topbar-h) + 18px); }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}

/* Progress Bar */
#progress-bar {
  position: fixed; top: 0; left: 0; height: 3px; width: 0%;
  background: var(--accent); z-index: 1200; transition: width 60ms linear;
}

/* Top Bar */
.topbar {
  position: sticky; top: 0; z-index: 1000; height: var(--topbar-h);
  background: var(--bg-elev); border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 18px; gap: 12px;
}
.topbar-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
.brand {
  font-weight: 700; font-size: 0.96rem; color: var(--text); text-decoration: none;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.brand:hover { color: var(--accent); }
.topbar-actions { display: flex; align-items: center; gap: 8px; }
.icon-btn {
  display: inline-flex; align-items: center; gap: 6px;
  background: var(--bg-muted); color: var(--text); border: 1px solid var(--border);
  border-radius: 7px; padding: 6px 10px; font-size: 0.84rem; font-family: inherit;
  cursor: pointer; text-decoration: none; white-space: nowrap;
}
.icon-btn:hover { border-color: var(--accent); color: var(--accent); }
.kbd {
  font-family: var(--font-mono); font-size: 0.72rem; padding: 1px 5px;
  border: 1px solid var(--border); border-radius: 4px; color: var(--text-muted);
}
#menu-toggle { display: none; }

/* Shell Layout */
.layout {
  display: grid; grid-template-columns: var(--sidebar-w) minmax(0, 1fr) var(--toc-w);
  max-width: 1520px; margin: 0 auto; min-height: calc(100vh - var(--topbar-h));
}
.layout.no-toc { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
.layout.catalog { display: block; max-width: 1080px; padding: 36px 24px 72px; }

/* Left Sidebar */
.sidebar {
  position: sticky; top: var(--topbar-h); height: calc(100vh - var(--topbar-h));
  overflow-y: auto; border-right: 1px solid var(--border);
  padding: 18px 14px 36px; background: var(--bg);
}
.sidebar-home {
  display: block; font-size: 0.82rem; font-weight: 600; color: var(--text-muted);
  text-decoration: none; padding: 4px 8px 10px; border-bottom: 1px solid var(--border); margin-bottom: 12px;
}
.sidebar-home:hover { color: var(--accent); }
.sidebar-group { margin-bottom: 10px; }
.sidebar-group summary {
  cursor: pointer; list-style: none; font-size: 0.78rem; font-weight: 700;
  text-transform: uppercase; letter-spacing: 0.04em; color: var(--text-muted);
  padding: 6px 8px; border-radius: 6px;
}
.sidebar-group summary:hover { background: var(--bg-muted); color: var(--text); }
.sidebar-group summary::-webkit-details-marker { display: none; }
.sidebar-list { list-style: none; margin: 2px 0 6px; padding: 0; }
.sidebar-list a {
  display: block; padding: 5px 10px 5px 14px; font-size: 0.84rem; line-height: 1.35;
  color: var(--text-muted); text-decoration: none; border-radius: 6px; border-left: 2px solid transparent;
}
.sidebar-list a:hover { background: var(--bg-muted); color: var(--text); }
.sidebar-list a.active {
  background: var(--accent-soft); color: var(--accent); border-left-color: var(--accent); font-weight: 600;
}

/* Main Reading Column */
.content-col { padding: 34px 44px 80px; min-width: 0; }
.article { max-width: 78ch; margin: 0 auto; font-family: var(--font-serif); font-size: 1.07rem; line-height: 1.72; }
.breadcrumbs {
  font-family: var(--font-sans); font-size: 0.83rem; color: var(--text-muted);
  margin-bottom: 14px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center;
}
.breadcrumbs a { color: var(--accent); text-decoration: none; }
.breadcrumbs a:hover { text-decoration: underline; }
.article-header { margin-bottom: 28px; padding-bottom: 18px; border-bottom: 1px solid var(--border); }
.article-header h1 {
  font-family: var(--font-sans); font-size: clamp(1.75rem, 2.8vw, 2.25rem);
  line-height: 1.22; letter-spacing: -0.02em; margin: 0 0 10px;
}
.article-meta {
  font-family: var(--font-sans); font-size: 0.85rem; color: var(--text-muted);
  display: flex; flex-wrap: wrap; gap: 14px;
}

.article h2, .article h3, .article h4, .article h5 {
  font-family: var(--font-sans); letter-spacing: -0.015em; line-height: 1.3; margin-top: 2.1em; margin-bottom: 0.65em;
}
.article h2 { font-size: 1.48rem; padding-bottom: 6px; border-bottom: 1px solid var(--border); }
.article h3 { font-size: 1.2rem; }
.article h4 { font-size: 1.05rem; }
.article .anchor {
  color: var(--text-muted); text-decoration: none; opacity: 0; margin-left: 6px; font-weight: 400; font-size: 0.88em;
}
.article h2:hover .anchor, .article h3:hover .anchor, .article h4:hover .anchor { opacity: 0.7; }
.article a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
.article a:hover { color: var(--accent-hover); }
.article p, .article ul, .article ol, .article blockquote { margin-top: 0; margin-bottom: 1.15em; }
.article li { margin-bottom: 0.35em; }
.article blockquote {
  margin-left: 0; padding: 12px 18px; border-left: 3px solid var(--accent);
  background: var(--bg-muted); border-radius: 0 8px 8px 0; color: var(--text-muted);
}
.article hr { border: 0; border-top: 1px solid var(--border); margin: 2.2em 0; }
.article code {
  font-family: var(--font-mono); font-size: 0.86em; background: var(--code-bg);
  padding: 2px 5px; border-radius: 4px;
}
.code-block {
  font-family: var(--font-mono); font-size: 0.84rem; line-height: 1.55;
  background: var(--code-bg); border: 1px solid var(--border); border-radius: 9px;
  padding: 14px 16px; overflow-x: auto; margin: 1.3em 0;
}
.code-block code { background: none; padding: 0; font-size: inherit; }

/* Tables */
.table-wrap {
  overflow-x: auto; margin: 1.5em 0; border: 1px solid var(--border); border-radius: 9px;
  background: var(--bg-elev); box-shadow: var(--shadow);
}
.article table { width: 100%; border-collapse: collapse; font-family: var(--font-sans); font-size: 0.87rem; line-height: 1.48; }
.article th, .article td { padding: 10px 13px; border-bottom: 1px solid var(--border); vertical-align: top; }
.article thead th { background: var(--bg-muted); font-weight: 600; position: sticky; top: 0; }
.article tbody tr:last-child td { border-bottom: 0; }
.article tbody tr:hover td { background: var(--accent-soft); }

/* Figures & Mermaid */
.doc-figure {
  margin: 1.8em 0; padding: 10px; background: var(--bg-elev); border: 1px solid var(--border);
  border-radius: 10px; box-shadow: var(--shadow); text-align: center;
}
.doc-figure img { max-width: 100%; height: auto; border-radius: 6px; display: block; margin: 0 auto; cursor: zoom-in; }
.doc-figure figcaption {
  font-family: var(--font-sans); font-size: 0.83rem; color: var(--text-muted);
  margin-top: 9px; text-align: left; line-height: 1.48; padding: 0 4px;
}
.mermaid-card {
  margin: 1.8em 0; padding: 18px 14px; background: var(--bg-elev); border: 1px solid var(--border);
  border-radius: 10px; overflow-x: auto; box-shadow: var(--shadow); text-align: center;
}
.mermaid-card pre.mermaid { margin: 0; font-family: var(--font-sans); background: none; }
.math-display { overflow-x: auto; padding: 8px 0; text-align: center; }

/* Right Rail TOC */
.toc-col {
  position: sticky; top: var(--topbar-h); height: calc(100vh - var(--topbar-h));
  overflow-y: auto; padding: 28px 18px 36px 8px; font-size: 0.82rem;
}
.toc-title {
  font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em;
  font-size: 0.72rem; color: var(--text-muted); margin-bottom: 10px;
}
.toc-list { list-style: none; padding: 0; margin: 0; border-left: 1px solid var(--border); }
.toc-list a {
  display: block; padding: 4px 10px; color: var(--text-muted); text-decoration: none;
  line-height: 1.35; border-left: 2px solid transparent; margin-left: -1px;
}
.toc-list a.lvl-3 { padding-left: 22px; font-size: 0.79rem; }
.toc-list a:hover, .toc-list a.active { color: var(--accent); border-left-color: var(--accent); }

/* Prev / Next Cards */
.pager {
  display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 44px;
  padding-top: 22px; border-top: 1px solid var(--border); font-family: var(--font-sans);
}
.pager-card {
  display: block; padding: 14px 16px; border: 1px solid var(--border); border-radius: 10px;
  background: var(--bg-elev); text-decoration: none; color: var(--text); transition: border-color 120ms;
}
.pager-card:hover { border-color: var(--accent); }
.pager-card.next { text-align: right; }
.pager-label { font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-muted); }
.pager-title { font-size: 0.92rem; font-weight: 600; margin-top: 4px; color: var(--accent); }

/* Catalog & Topic Landing Cards */
.hero {
  background: var(--bg-elev); border: 1px solid var(--border); border-radius: 14px;
  padding: 34px 36px; box-shadow: var(--shadow); margin-bottom: 28px;
}
.hero h1 { font-size: clamp(1.9rem, 3.2vw, 2.6rem); line-height: 1.18; letter-spacing: -0.025em; margin: 0 0 12px; }
.hero p.lead { font-family: var(--font-serif); font-size: 1.14rem; color: var(--text-muted); margin: 0 0 22px; max-width: 72ch; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 10px; }
.btn-primary {
  display: inline-block; background: var(--accent); color: #fff; text-decoration: none;
  padding: 10px 18px; border-radius: 8px; font-weight: 600; font-size: 0.92rem;
}
.btn-primary:hover { background: var(--accent-hover); color: #fff; }
.btn-secondary {
  display: inline-block; background: var(--bg-muted); color: var(--text); border: 1px solid var(--border);
  text-decoration: none; padding: 10px 18px; border-radius: 8px; font-weight: 600; font-size: 0.92rem;
}
.btn-secondary:hover { border-color: var(--accent); color: var(--accent); }

.stats-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 12px; margin: 22px 0 32px;
}
.stat-card {
  background: var(--bg-elev); border: 1px solid var(--border); border-radius: 10px; padding: 16px;
}
.stat-val { font-size: 1.45rem; font-weight: 700; color: var(--accent); line-height: 1.15; }
.stat-lbl { font-size: 0.8rem; color: var(--text-muted); margin-top: 4px; }

.topic-card {
  background: var(--bg-elev); border: 1px solid var(--border); border-radius: 12px;
  padding: 24px 26px; box-shadow: var(--shadow); margin-bottom: 20px;
}
.topic-card h2 { margin: 0 0 8px; font-size: 1.38rem; }
.topic-card h2 a { color: var(--text); text-decoration: none; }
.topic-card h2 a:hover { color: var(--accent); }
.chapter-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 12px; margin: 12px 0 28px;
}
.chapter-card {
  display: flex; flex-direction: column; justify-content: space-between;
  background: var(--bg-elev); border: 1px solid var(--border); border-radius: 10px;
  padding: 14px 16px; text-decoration: none; color: var(--text); transition: border-color 120ms, transform 120ms;
}
.chapter-card:hover { border-color: var(--accent); transform: translateY(-1px); }
.chapter-card-title { font-size: 0.94rem; font-weight: 600; line-height: 1.35; }
.chapter-card-meta { font-size: 0.78rem; color: var(--text-muted); margin-top: 8px; }

/* Search Modal */
.modal-backdrop {
  position: fixed; inset: 0; background: rgba(10, 12, 16, 0.55); z-index: 2000;
  display: none; align-items: flex-start; justify-content: center; padding-top: 10vh;
}
.modal-backdrop.open { display: flex; }
.search-modal {
  width: min(680px, 92vw); max-height: 76vh; background: var(--bg-elev);
  border: 1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow);
  display: flex; flex-direction: column; overflow: hidden;
}
.search-input-wrap { padding: 14px 16px; border-bottom: 1px solid var(--border); display: flex; gap: 8px; }
#search-input {
  flex: 1; font-size: 1rem; font-family: inherit; background: var(--bg-muted);
  color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 9px 12px;
}
#search-input:focus { outline: 2px solid var(--accent); border-color: transparent; }
.search-results { overflow-y: auto; padding: 8px 10px 14px; }
.search-item {
  display: block; padding: 10px 12px; border-radius: 8px; text-decoration: none; color: var(--text);
}
.search-item:hover { background: var(--accent-soft); }
.search-item-title { font-weight: 600; font-size: 0.92rem; color: var(--accent); }
.search-item-snip { font-size: 0.82rem; color: var(--text-muted); margin-top: 3px; line-height: 1.4; }
.search-empty { padding: 20px; text-align: center; color: var(--text-muted); font-size: 0.9rem; }

/* Lightbox */
.lightbox {
  position: fixed; inset: 0; background: rgba(0, 0, 0, 0.88); z-index: 2500;
  display: none; align-items: center; justify-content: center; flex-direction: column; padding: 24px;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 94vw; max-height: 82vh; border-radius: 6px; box-shadow: 0 12px 48px rgba(0,0,0,0.6); }
.lightbox-cap { color: #e8e6e1; font-size: 0.88rem; margin-top: 12px; max-width: 80ch; text-align: center; }

.site-footer {
  text-align: center; font-size: 0.82rem; color: var(--text-muted);
  padding: 28px 16px; border-top: 1px solid var(--border); margin-top: 40px;
}
.site-footer a { color: var(--accent); }

/* Responsive */
@media (max-width: 1180px) {
  .layout { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
  .toc-col { display: none; }
}
@media (max-width: 860px) {
  #menu-toggle { display: inline-flex; }
  .layout { grid-template-columns: 1fr; }
  .sidebar {
    position: fixed; top: var(--topbar-h); left: 0; width: min(310px, 86vw);
    z-index: 1100; transform: translateX(-100%); transition: transform 180ms ease;
    box-shadow: var(--shadow);
  }
  .sidebar.open { transform: translateX(0); }
  .content-col { padding: 22px 18px 64px; }
  .pager { grid-template-columns: 1fr; }
  .kbd { display: none; }
}
@media print {
  .topbar, .sidebar, .toc-col, #progress-bar, .pager, .modal-backdrop, .lightbox { display: none !important; }
  .layout { display: block; }
  .content-col { padding: 0; }
  body { background: #fff; color: #000; }
}
"""

APP_JS = """(function () {
  const root = document.documentElement;
  const saved = localStorage.getItem('gdr-theme');
  if (saved === 'dark' || saved === 'light') {
    root.setAttribute('data-theme', saved);
  } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    root.setAttribute('data-theme', 'dark');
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
  if (themeBtn) {
    const syncLabel = () => {
      themeBtn.textContent = root.getAttribute('data-theme') === 'dark' ? 'Light' : 'Dark';
    };
    syncLabel();
    themeBtn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('gdr-theme', next);
      syncLabel();
      renderMermaidDiagrams();
    });
  }

  // Mobile sidebar drawer
  const menuBtn = document.getElementById('menu-toggle');
  const sidebar = document.getElementById('sidebar');
  if (menuBtn && sidebar) {
    menuBtn.addEventListener('click', () => sidebar.classList.toggle('open'));
    document.addEventListener('click', (e) => {
      if (sidebar.classList.contains('open') && !sidebar.contains(e.target) && !menuBtn.contains(e.target)) {
        sidebar.classList.remove('open');
      }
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

  // Click-to-zoom screenshot lightbox
  const lightbox = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightbox-img');
  const lbCap = document.getElementById('lightbox-cap');
  if (lightbox && lbImg && lbCap) {
    document.addEventListener('click', (e) => {
      const img = e.target.closest('img.zoomable');
      if (img) {
        lbImg.src = img.src;
        lbImg.alt = img.alt;
        const fig = img.closest('figure');
        const cap = fig ? fig.querySelector('figcaption') : null;
        lbCap.textContent = cap ? cap.textContent : img.alt;
        lightbox.classList.add('open');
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

    menu_btn = '<button id="menu-toggle" class="icon-btn" type="button" aria-label="Toggle chapter menu">Menu</button>' if sidebar_html else ""
    search_btn = (
        '<button id="search-open" class="icon-btn" type="button" aria-label="Search monograph">Search <span class="kbd">/</span></button>'
        if search_index_rel
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="{rel_root}assets/style.css">
  {katex_head}
</head>
<body data-search-index="{html.escape(search_index_rel, quote=True)}" data-site-base="{html.escape(site_base_rel, quote=True)}">
  <div id="progress-bar" aria-hidden="true"></div>
  <header class="topbar">
    <div class="topbar-left">
      {menu_btn}
      <a class="brand" href="{rel_root}index.html">Video Game Design Research</a>
    </div>
    <div class="topbar-actions">
      {search_btn}
      <button id="theme-toggle" class="icon-btn" type="button" aria-label="Toggle light or dark theme">Dark</button>
      <a class="icon-btn" href="{REPO_URL}" target="_blank" rel="noopener">GitHub</a>
    </div>
  </header>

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


def build_sidebar(meta: dict, active_file: str | None, rel_to_topic: str) -> str:
    groups: list[str] = [
        '<aside id="sidebar" class="sidebar" aria-label="Chapter navigation">',
        f'<a class="sidebar-home" href="{rel_to_topic}index.html">← {html.escape(meta["title"])}</a>',
    ]
    for part in meta["parts"]:
        has_active = any(ch["file"] == active_file for ch in part["chapters"])
        open_attr = " open" if (has_active or active_file is None) else ""
        groups.append(f'<details class="sidebar-group"{open_attr}><summary>{html.escape(part["title"])}</summary><ul class="sidebar-list">')
        for ch in part["chapters"]:
            stem = Path(ch["file"]).stem
            cls = ' class="active"' if ch["file"] == active_file else ""
            groups.append(
                f'<li><a href="{rel_to_topic}chapters/{stem}.html"{cls}>{html.escape(ch["title"])}</a></li>'
            )
        groups.append("</ul></details>")
    groups.append("</aside>")
    return "\n".join(groups)


def build_toc(toc_entries: list[tuple[int, str, str]]) -> str:
    if not toc_entries:
        return ""
    items = [
        f'<li><a class="lvl-{lvl}" href="#{sid}">{html.escape(lbl)}</a></li>'
        for lvl, sid, lbl in toc_entries
    ]
    return f'<nav class="toc-col" aria-label="On this page"><div class="toc-title">On this page</div><ul class="toc-list">{"".join(items)}</ul></nav>'


def build_site(out_dir: Path) -> int:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    assets_dir = out_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (assets_dir / "app.js").write_text(APP_JS, encoding="utf-8")

    topic_dirs = sorted(p for p in TOPICS_DIR.iterdir() if p.is_dir() and (p / "topic.json").exists())
    if not topic_dirs:
        print("ERROR: no topics found under topics/", file=sys.stderr)
        return 1

    topic_slugs = {td.name for td in topic_dirs}
    metas = {td.name: json.loads((td / "topic.json").read_text(encoding="utf-8")) for td in topic_dirs}
    compiled_names = {m.get("compiled_filename", f"{slug}.md") for slug, m in metas.items()}

    topic_cards: list[str] = []
    total_pages = 0

    for td in topic_dirs:
        slug = td.name
        meta = metas[slug]
        t_out = out_dir / slug
        ch_out = t_out / "chapters"
        ch_out.mkdir(parents=True, exist_ok=True)

        # Copy screenshots, manifest, and single-file compiled monograph
        shots_src = td / "screenshots"
        shot_count = 0
        if shots_src.exists():
            shutil.copytree(shots_src, t_out / "screenshots")
            shot_count = sum(1 for f in shots_src.iterdir() if f.is_file())
        manifest_src = td / "screenshots_manifest.json"
        if manifest_src.exists():
            shutil.copy2(manifest_src, t_out / "screenshots_manifest.json")
        compiled_name = meta.get("compiled_filename", f"{slug}.md")
        compiled_src = td / compiled_name
        compiled_mb = 0.0
        if compiled_src.exists():
            shutil.copy2(compiled_src, t_out / compiled_name)
            compiled_mb = compiled_src.stat().st_size / (1024 * 1024)

        ordered: list[tuple[str, dict]] = [
            (part["title"], ch) for part in meta["parts"] for ch in part["chapters"]
        ]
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

            html_body, toc_entries, _ = render_markdown(raw, "chapter", compiled_names, topic_slugs, strip_first_h1=True)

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

            pager_parts = []
            if idx > 0:
                prev_ch = ordered[idx - 1][1]
                pstem = Path(prev_ch["file"]).stem
                pager_parts.append(
                    f'<a class="pager-card prev" href="./{pstem}.html"><div class="pager-label">← Previous</div><div class="pager-title">{html.escape(prev_ch["title"])}</div></a>'
                )
            else:
                pager_parts.append("<div></div>")
            if idx < len(ordered) - 1:
                next_ch = ordered[idx + 1][1]
                nstem = Path(next_ch["file"]).stem
                pager_parts.append(
                    f'<a class="pager-card next" href="./{nstem}.html"><div class="pager-label">Next →</div><div class="pager-title">{html.escape(next_ch["title"])}</div></a>'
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
    <div class="article-header">
      <h1>{html.escape(ch["title"])}</h1>
      <div class="article-meta">
        <span>{wc:,} words</span>
        <span>~{read_min} min read</span>
        <span>Chapter {idx + 1} of {len(ordered)}</span>
        <a href="{REPO_URL}/blob/main/topics/{html.escape(slug)}/chapters/{html.escape(fn)}" target="_blank" rel="noopener">Source Markdown</a>
      </div>
    </div>
    {html_body}
    <nav class="pager" aria-label="Chapter pagination">{"".join(pager_parts)}</nav>
    <footer class="site-footer">
      <a href="../index.html">{html.escape(meta["title"])}</a> · <a href="../../index.html">Research Catalog</a> · Published via GitHub Pages
    </footer>
  </article>
</main>"""
            sidebar_html = build_sidebar(meta, fn, "../")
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
                needs_mermaid=needs_mmd,
                needs_math=needs_math,
            )
            (ch_out / f"{stem}.html").write_text(out_html, encoding="utf-8")
            total_pages += 1

        (t_out / "search-index.json").write_text(json.dumps(search_docs, ensure_ascii=False), encoding="utf-8")

        # Build topic landing page
        first_stem = Path(ordered[0][1]["file"]).stem
        part_sections: list[str] = []
        for part in meta["parts"]:
            cards = []
            for ch in part["chapters"]:
                stem = Path(ch["file"]).stem
                wc = chapter_word_counts[ch["file"]]
                rm = max(1, math.ceil(wc / 230))
                cards.append(
                    f'<a class="chapter-card" href="./chapters/{stem}.html"><div class="chapter-card-title">{html.escape(ch["title"])}</div><div class="chapter-card-meta">{wc:,} words · ~{rm} min read</div></a>'
                )
            part_sections.append(f'<h2>{html.escape(part["title"])}</h2><div class="chapter-grid">{"".join(cards)}</div>')

        dl_btn = (
            f'<a class="btn-secondary" href="./{html.escape(compiled_name)}" download>Download Single-File .md ({compiled_mb:.1f} MB)</a>'
            if compiled_src.exists()
            else ""
        )
        topic_main = f"""<main class="content-col">
  <div class="article" style="max-width: 960px; font-family: var(--font-sans);">
    <nav class="breadcrumbs"><a href="../index.html">Catalog</a><span>/</span><span>{html.escape(slug)}</span></nav>
    <div class="hero">
      <h1>{html.escape(meta["title"])}</h1>
      <p class="lead">{html.escape(meta.get("subtitle", ""))}</p>
      <div class="hero-actions">
        <a class="btn-primary" href="./chapters/{first_stem}.html">Start Reading →</a>
        {dl_btn}
      </div>
    </div>
    <div class="stats-grid">
      <div class="stat-card"><div class="stat-val">{len(ordered)}</div><div class="stat-lbl">Chapter Files</div></div>
      <div class="stat-card"><div class="stat-val">{topic_words:,}</div><div class="stat-lbl">Total Words (~{topic_words // 300:,} pages)</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("surveyed_games", "—")}</div><div class="stat-lbl">Surveyed Games</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("deep_dive_games", "—")}</div><div class="stat-lbl">Full Case Studies</div></div>
      <div class="stat-card"><div class="stat-val">{shot_count}</div><div class="stat-lbl">Verified Screenshots</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("unique_sources", "—")}</div><div class="stat-lbl">Unique Cited Sources</div></div>
    </div>
    {"".join(part_sections)}
    <footer class="site-footer">
      Coverage: {html.escape(meta.get("coverage_window", ""))} · Compiled {html.escape(meta.get("compiled_date", ""))} · {mermaid_total} Mermaid diagrams · <a href="{REPO_URL}" target="_blank" rel="noopener">View Source Repository</a>
    </footer>
  </div>
</main>"""
        t_sidebar = build_sidebar(meta, None, "./")
        (t_out / "index.html").write_text(
            page_shell(
                title=meta["title"],
                rel_root="../",
                body_html=topic_main,
                layout_class="no-toc",
                sidebar_html=t_sidebar,
                search_index_rel="./search-index.json",
                site_base_rel="./",
            ),
            encoding="utf-8",
        )
        total_pages += 1

        topic_cards.append(
            f"""<section class="topic-card">
  <h2><a href="./{html.escape(slug)}/index.html">{html.escape(meta["title"])}</a></h2>
  <p style="color:var(--text-muted); margin-top:4px;">{html.escape(meta.get("subtitle", ""))}</p>
  <div class="article-meta" style="margin:12px 0 18px;">
    <span>{html.escape(meta.get("coverage_window", ""))}</span>
    <span>{len(ordered)} chapters</span>
    <span>{topic_words:,} words</span>
    <span>{meta.get("unique_sources", 0)} cited sources</span>
    <span>{shot_count} screenshots</span>
  </div>
  <div class="hero-actions">
    <a class="btn-primary" href="./{html.escape(slug)}/index.html">Browse Monograph →</a>
    <a class="btn-secondary" href="./{html.escape(slug)}/chapters/{first_stem}.html">Read Chapter 1</a>
    <a class="btn-secondary" href="./{html.escape(slug)}/{html.escape(compiled_name)}" download>Single-File .md</a>
  </div>
</section>"""
        )

    # Root catalog index.html
    root_readme_html = ""
    root_readme = REPO_ROOT / "README.md"
    if root_readme.exists():
        # Extract methodology section briefly
        rm_txt = root_readme.read_text(encoding="utf-8")
        if "## Methodology" in rm_txt:
            meth = rm_txt.split("## Methodology", 1)[1].split("## ", 1)[0]
            root_readme_html, _, _ = render_markdown(
                "## Research Methodology\n\n" + meth, "root", compiled_names, topic_slugs, strip_first_h1=False
            )

    root_body = f"""<main>
  <div class="hero">
    <h1>Video Game Design Research</h1>
    <p class="lead">Objective, source-cited, monograph-scale research analyzing video game genres — covering historical evolution, mechanical taxonomies, walkthrough-grounded case studies, craft theory, tooling pipelines, and commercial strategy.</p>
    <div class="hero-actions">
      <a class="btn-primary" href="./{html.escape(topic_dirs[0].name)}/index.html">Explore Published Monograph →</a>
      <a class="btn-secondary" href="{REPO_URL}" target="_blank" rel="noopener">GitHub Repository</a>
    </div>
  </div>
  <h2>Published Monographs</h2>
  {"".join(topic_cards)}
  <div class="article" style="max-width:none; margin-top:28px;">{root_readme_html}</div>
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
            search_index_rel=f"./{topic_dirs[0].name}/search-index.json",
            site_base_rel=f"./{topic_dirs[0].name}/",
        ),
        encoding="utf-8",
    )
    total_pages += 1
    print(f"BUILT SITE -> {out_dir} ({total_pages} HTML pages across {len(topic_dirs)} topic(s))")
    return 0


def verify_site(out_dir: Path) -> int:
    html_files = sorted(out_dir.rglob("*.html"))
    if not html_files:
        print("ERROR: no HTML files found in", out_dir, file=sys.stderr)
        return 1
    topic_metas = [json.loads((td / "topic.json").read_text(encoding="utf-8")) for td in TOPICS_DIR.iterdir() if td.is_dir() and (td / "topic.json").exists()]
    compiled_names = {m.get("compiled_filename", "") for m in topic_metas if m.get("compiled_filename")}
    errs: list[str] = []
    attr_re = re.compile(r'(?<![\w-])(?:href|src)="([^"]+)"')
    code_strip_re = re.compile(r"<pre class=\"code-block\">.*?</pre>|<code>.*?</code>", re.DOTALL)
    # Also strip data-mermaid-src attributes when scanning for leftover tokens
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
            if path_part.endswith(".md") and Path(path_part).name not in compiled_names:
                errs.append(f"{rel}: unexpected internal .md link -> {val}")
            target = (hf.parent / path_part).resolve()
            if not target.exists():
                errs.append(f"{rel}: broken local asset/link -> {val}")
        body_no_code = code_strip_re.sub("", attr_strip_re.sub("", text))
        if r"\$" in body_no_code:
            idx = body_no_code.index(r"\$")
            ctx = body_no_code[max(0, idx - 16) : idx + 20]
            errs.append(f"{rel}: raw '\\$' visible outside code -> {ctx!r}")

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
    parser.add_argument("--verify", action="store_true", help="Verify generated HTML links, assets, and escaping.")
    args = parser.parse_args()
    out_dir = Path(args.out).resolve()
    rc = build_site(out_dir)
    if rc != 0:
        return rc
    if args.verify:
        return verify_site(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
