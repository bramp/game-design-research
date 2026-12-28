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
.cat-badge {
  display: inline-block; font-size: 0.72rem; font-weight: 700; text-transform: uppercase;
  letter-spacing: 0.05em; color: var(--accent); background: var(--accent-soft);
  border: 1px solid var(--border); border-radius: 999px; padding: 3px 9px; margin-bottom: 8px;
}
.cat-lead { color: var(--text-muted); margin: -6px 0 16px; font-size: 0.94rem; }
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

/* Interactive Scorecard */
:root { --sc-c1: #1d4e89; --sc-c2: #b45309; --sc-ok: #15803d; --sc-bad: #b91c1c; --sc-warn: #a16207; }
[data-theme="dark"] { --sc-c1: #73aee8; --sc-c2: #f59e0b; --sc-ok: #4ade80; --sc-bad: #f87171; --sc-warn: #facc15; }
.sidebar-scorecard {
  display: block; font-size: 0.84rem; font-weight: 600; color: var(--accent);
  text-decoration: none; padding: 7px 10px; border-radius: 6px; margin-bottom: 12px;
  background: var(--accent-soft); border: 1px solid var(--border);
}
.sidebar-scorecard:hover, .sidebar-scorecard.active { border-color: var(--accent); }
.sc-wrap { max-width: 1260px; margin: 0 auto; font-family: var(--font-sans); }
.sc-card {
  background: var(--bg-elev); border: 1px solid var(--border); border-radius: 12px;
  padding: 18px 20px; box-shadow: var(--shadow); margin-bottom: 16px;
}
.sc-head-row { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 12px; }
.sc-head-row h1 { margin: 4px 0 6px; font-size: clamp(1.5rem, 2.5vw, 2rem); line-height: 1.2; }
.sc-meta-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 10px; margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--border); }
.sc-label { display: flex; flex-direction: column; gap: 4px; font-size: 0.78rem; color: var(--text-muted); font-weight: 600; }
.sc-input, .sc-select, .sc-textarea {
  font-family: inherit; font-size: 0.86rem; color: var(--text); background: var(--bg);
  border: 1px solid var(--border); border-radius: 7px; padding: 7px 9px;
}
.sc-input:focus, .sc-select:focus, .sc-textarea:focus { outline: 2px solid var(--accent); border-color: transparent; }
.sc-toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 12px; font-size: 0.8rem; }
.sc-grid { display: grid; grid-template-columns: minmax(310px, 430px) minmax(0, 1fr); gap: 18px; align-items: start; }
.sc-sticky { position: sticky; top: calc(var(--topbar-h) + 14px); }
.sc-score-big { font-size: 2.5rem; font-weight: 700; line-height: 1.05; font-variant-numeric: tabular-nums; }
.sc-tier { display: inline-block; padding: 4px 11px; border-radius: 999px; font-size: 0.8rem; font-weight: 700; border: 1.5px solid var(--border); }
.sc-kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--border); text-align: center; }
.sc-kpi { background: var(--bg); border: 1px solid var(--border); border-radius: 8px; padding: 8px 6px; }
.sc-kpi-val { font-size: 0.96rem; font-weight: 700; font-variant-numeric: tabular-nums; }
.sc-kpi-lbl { font-size: 0.72rem; color: var(--text-muted); }
.sc-legend { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; font-size: 0.78rem; margin-top: 8px; }
.sc-swatch { display: inline-block; width: 11px; height: 11px; border-radius: 2px; margin-right: 4px; vertical-align: middle; }
.sc-radar { width: 100%; max-width: 390px; display: block; margin: 0 auto; }
.sc-bar-row { margin-bottom: 9px; font-size: 0.79rem; }
.sc-bar-head { display: flex; justify-content: space-between; gap: 8px; margin-bottom: 3px; }
.sc-bar-track { position: relative; height: 8px; border-radius: 999px; background: var(--bg); border: 1px solid var(--border); overflow: hidden; }
.sc-bar-bench { position: absolute; left: 0; top: 0; bottom: 0; opacity: 0.5; background: var(--sc-c2); }
.sc-bar-cur { position: absolute; left: 0; top: 18%; height: 64%; border-radius: 999px; background: var(--sc-c1); }
.sc-pillar { background: var(--bg-elev); border: 1px solid var(--border); border-radius: 10px; margin-bottom: 10px; overflow: hidden; }
.sc-pillar summary {
  cursor: pointer; list-style: none; padding: 12px 15px; display: flex; align-items: center;
  justify-content: space-between; gap: 10px; font-size: 0.9rem; font-weight: 600;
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
.sc-btn-sm { padding: 6px 10px; border-radius: 7px; font-size: 0.78rem; font-weight: 600; border: 1px solid var(--border); background: var(--bg-muted); color: var(--text); cursor: pointer; }
.sc-btn-sm:hover { border-color: var(--accent); color: var(--accent); }
.sc-btn-pri { background: var(--accent); color: #fff; border-color: var(--accent); }
.sc-btn-pri:hover { background: var(--accent-hover); color: #fff; }
.sc-btn-del { color: var(--sc-bad); }
@media (max-width: 980px) {
  .sc-grid { grid-template-columns: 1fr; }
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
      if (window.__rerenderScorecard) window.__rerenderScorecard();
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
    scorecard_href: str = "",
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
    sc_btn = (
        f'<a class="icon-btn" href="{html.escape(scorecard_href, quote=True)}">Scorecard</a>'
        if scorecard_href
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
      {sc_btn}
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


def build_sidebar(
    meta: dict,
    active_file: str | None,
    rel_to_topic: str,
    *,
    has_publishing_playbook: bool = False,
) -> str:
    groups: list[str] = [
        '<aside id="sidebar" class="sidebar" aria-label="Chapter navigation">',
        f'<a class="sidebar-home" href="{rel_to_topic}index.html">← {html.escape(meta["title"])}</a>',
    ]
    if meta.get("slug") == "point-and-click":
        sc_cls = ' class="sidebar-scorecard active"' if active_file == "__scorecard__" else ' class="sidebar-scorecard"'
        groups.append(f'<a{sc_cls} href="{rel_to_topic}scorecard.html">Interactive 100-Pt Scorecard →</a>')
    if has_publishing_playbook and meta.get("category", "genre") != "general":
        groups.append(
            f'<a class="sidebar-scorecard" href="{rel_to_topic}../indie-marketing-publishing/index.html">Indie Marketing &amp; Publishing Playbook →</a>'
        )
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
          <div class="table-wrap" style="margin:0;">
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


def build_scorecard_page(t_out: Path, meta: dict, *, has_publishing_playbook: bool = False) -> None:
    sidebar_html = build_sidebar(
        meta,
        "__scorecard__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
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

    has_publishing_playbook = "indie-marketing-publishing" in topic_slugs
    general_cards: list[str] = []
    genre_cards: list[str] = []
    global_search_docs: list[dict] = []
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
            global_search_docs.append(
                {
                    "title": ch["title"],
                    "part": f"{slug} · {part_title}",
                    "url": f"{slug}/chapters/{stem}.html",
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
            sidebar_html = build_sidebar(
                meta,
                fn,
                "../",
                has_publishing_playbook=has_publishing_playbook,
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
            )
            total_pages += 1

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
        sc_hero_btn = (
            '<a class="btn-secondary" href="./scorecard.html">Interactive 100-Pt Scorecard</a>'
            if slug == "point-and-click"
            else ""
        )
        stat_labels = meta.get("stat_labels", {})
        lbl_surveyed = html.escape(stat_labels.get("surveyed_games", "Surveyed Games"))
        lbl_deep = html.escape(stat_labels.get("deep_dive_games", "Full Case Studies"))
        cat_badge_html = (
            f'<div class="cat-badge">{html.escape(meta["category_label"])}</div>'
            if meta.get("category_label")
            else ""
        )
        topic_main = f"""<main class="content-col">
  <div class="article" style="max-width: 960px; font-family: var(--font-sans);">
    <nav class="breadcrumbs"><a href="../index.html">Catalog</a><span>/</span><span>{html.escape(slug)}</span></nav>
    <div class="hero">
      {cat_badge_html}
      <h1>{html.escape(meta["title"])}</h1>
      <p class="lead">{html.escape(meta.get("subtitle", ""))}</p>
      <div class="hero-actions">
        <a class="btn-primary" href="./chapters/{first_stem}.html">Start Reading →</a>
        {sc_hero_btn}
        {dl_btn}
      </div>
    </div>
    <div class="stats-grid">
      <div class="stat-card"><div class="stat-val">{len(ordered)}</div><div class="stat-lbl">Chapter Files</div></div>
      <div class="stat-card"><div class="stat-val">{topic_words:,}</div><div class="stat-lbl">Total Words (~{topic_words // 300:,} pages)</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("surveyed_games", "—")}</div><div class="stat-lbl">{lbl_surveyed}</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("deep_dive_games", "—")}</div><div class="stat-lbl">{lbl_deep}</div></div>
      <div class="stat-card"><div class="stat-val">{shot_count}</div><div class="stat-lbl">Verified Screenshots</div></div>
      <div class="stat-card"><div class="stat-val">{meta.get("unique_sources", "—")}</div><div class="stat-lbl">Unique Cited Sources</div></div>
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
            ),
            encoding="utf-8",
        )
        total_pages += 1

        sc_card_btn = (
            f'<a class="btn-secondary" href="./{html.escape(slug)}/scorecard.html">Interactive Scorecard</a>'
            if slug == "point-and-click"
            else ""
        )
        card_html = f"""<section class="topic-card">
  {cat_badge_html}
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
    {sc_card_btn}
    <a class="btn-secondary" href="./{html.escape(slug)}/chapters/{first_stem}.html">Read Chapter 1</a>
    <a class="btn-secondary" href="./{html.escape(slug)}/{html.escape(compiled_name)}" download>Single-File .md</a>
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
        # Extract methodology section briefly
        rm_txt = root_readme.read_text(encoding="utf-8")
        if "## Methodology" in rm_txt:
            meth = rm_txt.split("## Methodology", 1)[1].split("## ", 1)[0]
            root_readme_html, _, _ = render_markdown(
                "## Research Methodology\n\n" + meth, "root", compiled_names, topic_slugs, strip_first_h1=False
            )

    catalog_sections: list[str] = []
    if general_cards:
        catalog_sections.append(
            "<h2>General Strategy &amp; Publishing Playbooks</h2>"
            '<p class="cat-lead">Cross-genre commercial strategy, global convention &amp; showcase ROI, '
            "publisher contract economics, and small-team go-to-market execution applicable across all game genres.</p>"
            + "".join(general_cards)
        )
    if genre_cards:
        catalog_sections.append(
            '<h2 id="genre-monographs">Genre Design &amp; Review Monographs</h2>'
            '<p class="cat-lead">Deep historical lineages, mechanical taxonomies, walkthrough-grounded '
            "case studies, and genre-specific product strategy.</p>"
            + "".join(genre_cards)
        )

    primary_hero_btn = (
        '<a class="btn-primary" href="./indie-marketing-publishing/index.html">Indie Marketing &amp; Publishing Playbook →</a>'
        '<a class="btn-secondary" href="#genre-monographs">Explore Genre Monographs</a>'
        if has_publishing_playbook
        else f'<a class="btn-primary" href="./{html.escape(topic_dirs[0].name)}/index.html">Explore Published Monograph →</a>'
    )

    root_body = f"""<main>
  <div class="hero">
    <h1>Video Game Design Research</h1>
    <p class="lead">Objective, source-cited, monograph-scale research spanning both cross-genre indie marketing, convention ROI, and publishing playbooks and deep genre analyses — covering historical evolution, mechanical taxonomies, walkthrough-grounded case studies, craft theory, tooling pipelines, and commercial strategy.</p>
    <div class="hero-actions">
      {primary_hero_btn}
      <a class="btn-secondary" href="./point-and-click/scorecard.html">Interactive 100-Pt Scorecard</a>
      <a class="btn-secondary" href="{REPO_URL}" target="_blank" rel="noopener">GitHub Repository</a>
    </div>
  </div>
  {"".join(catalog_sections)}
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
            search_index_rel="./search-index.json",
            site_base_rel="./",
            scorecard_href="./point-and-click/scorecard.html",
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
