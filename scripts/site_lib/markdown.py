"""Markdown parsing, inline rendering, slugification, and relative link rewriting."""

from __future__ import annotations

import html
import re

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\s)([^$\n]*[\\_^=][^$\n]*?)(?<!\s)(?<!\\)\$")
INLINE_MATH_PAREN_RE = re.compile(r"\\\((.+?)\\\)")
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


NON_IMG_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")


def rewrite_md_href(
    href: str,
    context: str,
    topic_slugs: set[str],
    *,
    repo_url: str = "",
    topic_slug: str = "",
) -> str:
    """Rewrite relative Markdown links for published static-site .md mirrors."""
    if not href or href.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return href
    if "#" in href:
        path_part, frag = href.split("#", 1)
        frag_suffix = f"#{frag}"
    else:
        path_part, frag_suffix = href, ""

    if context == "chapter":
        if path_part in ("../../../README.md", "../../README.md"):
            return "../../index.md" + frag_suffix
        if path_part == "../README.md":
            return "../index.md" + frag_suffix
        if path_part.endswith("/README.md"):
            return path_part[: -len("README.md")] + "index.md" + frag_suffix
        return href
    if context == "topic":
        if path_part == "../../README.md":
            return "../index.md" + frag_suffix
        if path_part.endswith("/README.md"):
            return path_part[: -len("README.md")] + "index.md" + frag_suffix
        if path_part in ("./PROMPT.md", "PROMPT.md") and repo_url and topic_slug:
            return f"{repo_url}/blob/main/topics/{topic_slug}/PROMPT.md{frag_suffix}"
        return href
    # context == "root"
    for slug in topic_slugs:
        if path_part == f"topics/{slug}/README.md":
            return f"./{slug}/index.md" + frag_suffix
        if path_part.startswith(f"topics/{slug}/") and path_part.endswith(".md"):
            return "./" + path_part[len("topics/") :] + frag_suffix
    if path_part in ("README.md", "./README.md"):
        return "./index.md" + frag_suffix
    return href


def rewrite_markdown_links(
    raw: str,
    context: str,
    topic_slugs: set[str],
    *,
    repo_url: str = "",
    topic_slug: str = "",
) -> str:
    """Rewrite relative links in Markdown text while preserving fenced and inline code."""
    normalized = raw.replace("\r\n", "\n").replace("\r", "\n")
    out_lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in normalized.split("\n"):
        stripped = line.lstrip()
        if not in_fence:
            fm = FENCE_START_RE.match(stripped)
            if fm:
                in_fence = True
                fence_char = "`"
                fence_len = 3
                out_lines.append(line)
                continue
        else:
            if stripped.startswith(fence_char * fence_len) and stripped.strip() == fence_char * len(stripped.strip()):
                in_fence = False
            out_lines.append(line)
            continue

        code_spans: list[str] = []

        def _stash_code(match: re.Match[str]) -> str:
            tok = f"\x00MDCS{len(code_spans)}\x00"
            code_spans.append(match.group(0))
            return tok

        protected = INLINE_CODE_RE.sub(_stash_code, line)

        def _replace_link(match: re.Match[str]) -> str:
            label, target = match.group(1), match.group(2)
            rewritten = rewrite_md_href(
                target,
                context,
                topic_slugs,
                repo_url=repo_url,
                topic_slug=topic_slug,
            )
            return f"[{label}]({rewritten})"

        updated = NON_IMG_LINK_RE.sub(_replace_link, protected)
        for i, original_code in enumerate(code_spans):
            updated = updated.replace(f"\x00MDCS{i}\x00", original_code)
        out_lines.append(updated)

    result = "\n".join(out_lines)
    if normalized.endswith("\n") and not result.endswith("\n"):
        result += "\n"
    return result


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
