"""Shared Markdown AST parser for Typst PDF and EPUB 3.3 book builders.

Mirrors scripts/build_site.py's exact repository conventions:
- strip_nav_bars
- mermaid fenced blocks
- $$...$$ display math, $...$ inline math, \\(...\\) inline math
- standalone images with italic captions
- GFM pipe tables with alignments
- nested unordered/ordered lists, blockquotes, horizontal rules, code blocks
- escaped currency \\$
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from typing import Any

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\s)([^$\n]*[\\_^=][^$\n]*?)(?<!\s)(?<!\\)\$")
INLINE_MATH_PAREN_RE = re.compile(r"\\\((.+?)\\\)")
FENCE_START_RE = re.compile(r"^```(\S*)\s*$")
ATX_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HR_RE = re.compile(r"^([-*_])(?:\s*\1){2,}\s*$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
IMG_ONLY_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")
CAPTION_ONLY_RE = re.compile(r"^\*(?!\*)(.+?)(?<!\*)\*\s*$")
SPLIT_PIPE_RE = re.compile(r"(?<!\\)\|")
TABLE_SEP_RE = re.compile(r"^:?-{1,}:?$")

# Inline tokenizer: ordered from highest precedence to lowest
INLINE_TOKEN_RE = re.compile(
    r"(?P<code>`[^`]+`)"
    r"|(?P<math_paren>\\\((?:(?!\\\)).)+\\\))"
    r"|(?P<math_dollar>(?<!\\)\$(?!\s)[^$\n]*[\\_^=][^$\n]*?(?<!\s)(?<!\\)\$)"
    r"|(?P<autolink><https?://[^>\s]+>)"
    r"|(?P<img_inl>!\[[^\]]*\]\([^)\s]+\))"
    r"|(?P<link>\[[^\[\]\n]*(?:\[[^\[\]\n]*\][^\[\]\n]*)*\]\([^\s\n()]+(?:\([^\s\n()]*\)[^\s\n()]*)*\))"
    r"|(?P<esc_dollar>\\\$)"
    r"|(?P<esc_star>\\\*)"
    r"|(?P<bold_italic>\*\*\*[^*\n]+?\*\*\*)"
    r"|(?P<bold>\*\*(?:[^*\n]|\*(?!\*))+?\*\*)"
    r"|(?P<italic>(?<!\*)\*(?!\s)(?:[^*\n])+?(?<!\s)\*(?!\*))"
    r"|(?P<raw_url>https?://[^\s<>)\]]+)"
)


def content_hash(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def strip_nav_bars(text: str) -> str:
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].startswith("[← Topic Index]")):
        lines.pop(0)
    while lines and (
        not lines[-1].strip()
        or lines[-1].startswith("[← Topic Index]")
        or lines[-1].strip() == "---"
    ):
        lines.pop()
    return "\n".join(lines).strip() + "\n"


def split_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    return [c.strip().replace(r"\|", "|") for c in SPLIT_PIPE_RE.split(s)]


def is_table_separator(line: str) -> list[str] | None:
    s = line.strip()
    if not s or "|" not in s:
        return None
    cells = split_table_row(s)
    if not cells:
        return None
    aligns: list[str] = []
    for cell in cells:
        c = cell.strip()
        if not c or not TABLE_SEP_RE.match(c):
            return None
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def parse_inline(text: str) -> list[dict[str, Any]]:
    """Parse inline Markdown into a list of typed nodes."""
    nodes: list[dict[str, Any]] = []
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            nodes.append({"type": "text", "text": text[pos : m.start()]})
        kind = m.lastgroup
        raw = m.group(0)
        if kind == "code":
            nodes.append({"type": "code", "text": raw[1:-1]})
        elif kind == "math_paren":
            tex = raw[2:-2].strip()
            nodes.append({"type": "math", "tex": tex, "hash": content_hash("I:" + tex)})
        elif kind == "math_dollar":
            tex = raw[1:-1].strip()
            nodes.append({"type": "math", "tex": tex, "hash": content_hash("I:" + tex)})
        elif kind == "esc_dollar":
            nodes.append({"type": "text", "text": "$"})
        elif kind == "esc_star":
            nodes.append({"type": "text", "text": "*"})
        elif kind == "autolink":
            url = raw[1:-1]
            nodes.append({"type": "link", "href": url, "children": [{"type": "text", "text": url}], "raw_url": True})
        elif kind == "raw_url":
            # Trim trailing punctuation commonly attached in prose
            url = raw.rstrip(".,;:!?'\"")
            trail = raw[len(url) :]
            nodes.append({"type": "link", "href": url, "children": [{"type": "text", "text": url}], "raw_url": True})
            if trail:
                nodes.append({"type": "text", "text": trail})
        elif kind == "img_inl":
            im = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", raw)
            if im:
                nodes.append({"type": "image_inline", "alt": im.group(1), "src": im.group(2)})
            else:
                nodes.append({"type": "text", "text": raw})
        elif kind == "link":
            lm = re.match(r"^\[((?:[^\[\]]|\[[^\]]*\])*)\]\((.+)\)$", raw)
            if lm:
                label, href = lm.group(1), lm.group(2).strip()
                nodes.append({"type": "link", "href": href, "children": parse_inline(label), "raw_url": False})
            else:
                nodes.append({"type": "text", "text": raw})
        elif kind == "bold_italic":
            nodes.append({"type": "bold_italic", "children": parse_inline(raw[3:-3])})
        elif kind == "bold":
            nodes.append({"type": "bold", "children": parse_inline(raw[2:-2])})
        elif kind == "italic":
            nodes.append({"type": "italic", "children": parse_inline(raw[1:-1])})
        pos = m.end()
    if pos < len(text):
        nodes.append({"type": "text", "text": text[pos:]})
    return nodes


def _is_outer_italic(text: str) -> bool:
    """Return True if the entire paragraph is wrapped in a single matching *...* italic span."""
    s = text.strip()
    if len(s) < 3 or not s.startswith("*") or not s.endswith("*"):
        return False
    if s.startswith("**") or s.endswith("**"):
        return False
    if s[1].isspace() or s[-2].isspace():
        return False
    inner = s[1:-1]
    cleaned = re.sub(r"`[^`]+`", "", inner)
    cleaned = re.sub(r"\\\((?:(?!\\\)).)+\\\)", "", cleaned)
    cleaned = re.sub(r"(?<!\\)\$(?!\s)[^$\n]*[\\_^=][^$\n]*?(?<!\s)(?<!\\)\$", "", cleaned)
    cleaned = cleaned.replace(r"\*", "")
    cleaned = re.sub(r"\*{2,}", "", cleaned)
    in_it = False
    for m in re.finditer(r"\*", cleaned):
        i = m.start()
        prev_c = cleaned[i - 1] if i > 0 else " "
        next_c = cleaned[i + 1] if i + 1 < len(cleaned) else " "
        can_open = (not next_c.isspace()) and (prev_c.isspace() or prev_c in "([{\"'“‘—–-/")
        can_close = (not prev_c.isspace()) and (next_c.isspace() or next_c in ".,;:!?)]}\"'”’—–-/")
        if not in_it:
            if can_open:
                in_it = True
            else:
                return False
        else:
            if can_close:
                in_it = False
            else:
                return False
    return not in_it


def parse_paragraph_inline(text: str) -> list[dict[str, Any]]:
    """Parse paragraph inline markup, handling outer *...* spans that wrap nested bold/italic."""
    if _is_outer_italic(text):
        return [{"type": "italic", "children": parse_inline(text.strip()[1:-1])}]
    return parse_inline(text)


def inline_to_plain(nodes: list[dict[str, Any]]) -> str:
    out: list[str] = []
    for n in nodes:
        t = n["type"]
        if t in ("text", "code"):
            out.append(n["text"])
        elif t == "math":
            out.append(n["tex"])
        elif t in ("bold", "italic", "bold_italic", "link"):
            out.append(inline_to_plain(n["children"]))
        elif t == "image_inline":
            out.append(n["alt"])
    return "".join(out)


def _list_match(line: str) -> tuple[int, str, str] | None:
    m_ul = UL_RE.match(line)
    if m_ul:
        return len(m_ul.group(1).expandtabs(2)), "ul", m_ul.group(2)
    m_ol = OL_RE.match(line)
    if m_ol:
        return len(m_ol.group(1).expandtabs(2)), "ol", m_ol.group(3)
    return None


def _parse_list(lines: list[str], start: int) -> tuple[dict[str, Any], int]:
    first = _list_match(lines[start])
    assert first is not None
    base_indent, list_kind, _ = first
    items: list[dict[str, Any]] = []
    i = start
    n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            # Look ahead to see if list continues
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                nxt = _list_match(lines[j])
                if nxt is not None and nxt[0] >= base_indent:
                    i = j
                    continue
            break
        m = _list_match(ln)
        if m is None:
            # Continuation line of previous item if indented
            if items and (ln.startswith("  ") or ln.startswith("\t")):
                items[-1]["text"] += " " + ln.strip()
                i += 1
                continue
            break
        indent, kind, content = m
        if indent < base_indent:
            break
        if indent > base_indent:
            if not items:
                break
            sub, i = _parse_list(lines, i)
            items[-1]["children"].append(sub)
            continue
        if kind != list_kind:
            break
        items.append({"text": content.strip(), "children": []})
        i += 1

    for it in items:
        it["inlines"] = parse_inline(it["text"])
        del it["text"]
    return {"type": "list", "ordered": list_kind == "ol", "items": items}, i


def _clean_diagram_caption(heading: str, idx_in_chapter: int) -> str:
    h = heading.strip()
    if h:
        # Remove leading numbering like "3.2 " or "Section 1: "
        h = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", h)
        if len(h) > 78:
            h = h[:75].rsplit(" ", 1)[0].rstrip(",;:-–—") + "…"
        return h
    return f"Analytical Diagram {idx_in_chapter}"


def parse_chapter_markdown(raw_md: str, chapter_file: str) -> dict[str, Any]:
    """Parse a chapter Markdown file into structured AST blocks."""
    cleaned = strip_nav_bars(raw_md.replace("\r\n", "\n"))
    lines = cleaned.splitlines()
    blocks: list[dict[str, Any]] = []
    i = 0
    n = len(lines)
    h1_title = ""
    current_heading = ""
    mmd_count = 0
    stripped_h1 = False

    while i < n:
        ln = lines[i]
        st = ln.strip()
        if not st:
            i += 1
            continue

        # Fenced code or Mermaid
        fm = FENCE_START_RE.match(ln.lstrip())
        if fm:
            lang = fm.group(1).strip().lower()
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            if i < n:
                i += 1
            code = "\n".join(buf).rstrip("\n")
            if lang == "mermaid":
                mmd_count += 1
                blocks.append({
                    "type": "mermaid",
                    "code": code,
                    "hash": content_hash("M:" + code),
                    "caption": _clean_diagram_caption(current_heading, mmd_count),
                    "chapter_file": chapter_file,
                })
            else:
                blocks.append({"type": "code_block", "lang": lang, "code": code})
            continue

        # Display math $$...$$
        if st.startswith("$$"):
            if st.count("$$") >= 2 and len(st) > 4:
                tex = st[2 : st.rfind("$$")].strip()
                i += 1
            else:
                buf = []
                rest = st[2:].strip()
                if rest:
                    buf.append(rest)
                i += 1
                while i < n:
                    l_st = lines[i].strip()
                    if "$$" in l_st:
                        before = l_st.split("$$", 1)[0].strip()
                        if before:
                            buf.append(before)
                        i += 1
                        break
                    buf.append(lines[i])
                    i += 1
                tex = "\n".join(buf).strip()
            if tex:
                blocks.append({"type": "math_display", "tex": tex, "hash": content_hash("D:" + tex)})
            continue

        # Headings
        hm = ATX_HEADING_RE.match(ln)
        if hm:
            lvl = len(hm.group(1))
            htxt = hm.group(2).strip()
            if lvl == 1 and not stripped_h1:
                h1_title = htxt
                stripped_h1 = True
                i += 1
                continue
            inlines = parse_inline(htxt)
            plain = inline_to_plain(inlines)
            if lvl in (2, 3, 4):
                current_heading = plain
            blocks.append({"type": "heading", "level": lvl, "inlines": inlines, "plain": plain})
            i += 1
            continue

        # Horizontal rule
        if HR_RE.match(st):
            blocks.append({"type": "hr"})
            i += 1
            continue

        # Standalone image + optional italic caption
        im = IMG_ONLY_RE.match(st)
        if im:
            alt, src = im.group(1).strip(), im.group(2).strip()
            cap_inlines: list[dict[str, Any]] = []
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                mc = CAPTION_ONLY_RE.match(lines[j].strip())
                if mc:
                    cap_inlines = parse_inline(mc.group(1).strip())
                    i = j + 1
                else:
                    i += 1
            else:
                i += 1
            blocks.append({
                "type": "image",
                "alt": alt,
                "src": src,
                "caption_inlines": cap_inlines,
                "caption_plain": inline_to_plain(cap_inlines) if cap_inlines else alt,
            })
            continue

        # Pipe table
        if "|" in ln and i + 1 < n:
            aligns = is_table_separator(lines[i + 1])
            if aligns is not None:
                headers_raw = split_table_row(ln)
                ncols = len(aligns)
                if len(headers_raw) < ncols:
                    headers_raw.extend([""] * (ncols - len(headers_raw)))
                headers = [parse_inline(c) for c in headers_raw[:ncols]]
                i += 2
                rows: list[list[list[dict[str, Any]]]] = []
                while i < n and lines[i].strip() and "|" in lines[i]:
                    row_cells = split_table_row(lines[i])
                    if len(row_cells) < ncols:
                        row_cells.extend([""] * (ncols - len(row_cells)))
                    rows.append([parse_inline(c) for c in row_cells[:ncols]])
                    i += 1
                blocks.append({
                    "type": "table",
                    "aligns": aligns,
                    "headers": headers,
                    "rows": rows,
                    "ncols": ncols,
                })
                continue

        # Blockquote
        if st.startswith(">"):
            q_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^\s*>\s?", "", lines[i], count=1))
                i += 1
            if any(ql.strip() for ql in q_lines):
                inner_doc = parse_chapter_markdown("\n".join(q_lines), chapter_file)
                if inner_doc["blocks"]:
                    blocks.append({"type": "blockquote", "blocks": inner_doc["blocks"]})
            continue

        # List
        if _list_match(ln) is not None:
            lst, i = _parse_list(lines, i)
            blocks.append(lst)
            continue

        # Paragraph
        para_lines = [st]
        i += 1
        while i < n:
            nxt = lines[i]
            nst = nxt.strip()
            if (
                not nst
                or nst.startswith("```")
                or nst.startswith("$$")
                or nst.startswith(">")
                or ATX_HEADING_RE.match(nxt)
                or HR_RE.match(nst)
                or _list_match(nxt) is not None
                or IMG_ONLY_RE.match(nst)
            ):
                break
            if "|" in nxt and i + 1 < n and is_table_separator(lines[i + 1]) is not None:
                break
            para_lines.append(nst)
            i += 1
        para_text = " ".join(para_lines)
        blocks.append({"type": "paragraph", "inlines": parse_paragraph_inline(para_text)})

    word_count = len(re.findall(r"\b\w+\b", cleaned))
    return {
        "file": chapter_file,
        "h1_title": h1_title,
        "word_count": word_count,
        "blocks": blocks,
    }


def collect_media_assets(chapters: list[dict[str, Any]]) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    """Collect unique Mermaid diagrams and MathJax expressions across parsed chapters."""
    mermaid_seen: dict[str, dict[str, str]] = {}
    math_seen: dict[str, dict[str, Any]] = {}

    def walk_inlines(inlines: list[dict[str, Any]]) -> None:
        for n in inlines:
            t = n["type"]
            if t == "math":
                h = n["hash"]
                if h not in math_seen:
                    math_seen[h] = {"hash": h, "tex": n["tex"], "display": False}
            elif t in ("bold", "italic", "bold_italic", "link"):
                walk_inlines(n["children"])

    def walk_blocks(blocks: list[dict[str, Any]]) -> None:
        for b in blocks:
            bt = b["type"]
            if bt == "mermaid":
                h = b["hash"]
                if h not in mermaid_seen:
                    mermaid_seen[h] = {"hash": h, "code": b["code"]}
            elif bt == "math_display":
                h = b["hash"]
                if h not in math_seen:
                    math_seen[h] = {"hash": h, "tex": b["tex"], "display": True}
            elif bt in ("paragraph", "heading"):
                walk_inlines(b["inlines"])
            elif bt == "image":
                walk_inlines(b["caption_inlines"])
            elif bt == "table":
                for c in b["headers"]:
                    walk_inlines(c)
                for row in b["rows"]:
                    for c in row:
                        walk_inlines(c)
            elif bt == "list":
                def walk_list(lst: dict[str, Any]) -> None:
                    for it in lst["items"]:
                        walk_inlines(it["inlines"])
                        for sub in it["children"]:
                            walk_list(sub)
                walk_list(b)
            elif bt == "blockquote":
                walk_blocks(b["blocks"])

    for ch in chapters:
        walk_blocks(ch["blocks"])

    return list(mermaid_seen.values()), list(math_seen.values())
