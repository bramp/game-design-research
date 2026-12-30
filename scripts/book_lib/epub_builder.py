"""Pure-Python stdlib EPUB 3.3 builder (with legacy toc.ncx compat)."""

from __future__ import annotations

import html
import re
import uuid
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from .indexer import IndexEntry, find_index_hits
from .markdown_ast import inline_to_plain, parse_inline
from .metadata import (
    AUTHOR_NAME,
    IMPRINT_NAME,
    REPO_URL,
    SERIES_NAME,
    SITE_BASE_URL,
    split_chapter_kicker,
)


def _xhtml_doc(title: str, body_inner: str, css_rel: str = "styles/book.css") -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">\n'
        '<head>\n'
        '  <meta charset="utf-8"/>\n'
        f'  <title>{html.escape(title)}</title>\n'
        f'  <link rel="stylesheet" type="text/css" href="{html.escape(css_rel, quote=True)}"/>\n'
        '</head>\n'
        f'<body>\n{body_inner}\n</body>\n'
        '</html>\n'
    )


def _slug_id(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s or "item"


def _render_css(accent: str, accent_soft: str) -> str:
    return f"""/* Video Game Design Research — Reflowable EPUB 3.3 Stylesheet */
:root {{
  --accent: {accent};
  --accent-soft: {accent_soft};
}}
body {{
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.55;
  margin: 0;
  padding: 0 4%;
  text-align: left;
  color: inherit;
}}
h1, h2, h3, h4, h5 {{
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  line-height: 1.24;
  page-break-after: avoid;
  break-after: avoid;
}}
h1.part-title {{
  font-size: 1.7em;
  border-top: 3px solid {accent};
  padding-top: 0.5em;
  margin-top: 2em;
}}
h1.chapter-title {{
  font-size: 1.45em;
  border-bottom: 2px solid {accent};
  padding-bottom: 0.3em;
  margin-top: 0.3em;
}}
.kicker {{
  font-family: monospace;
  font-size: 0.78em;
  font-weight: bold;
  letter-spacing: 0.12em;
  color: {accent};
  text-transform: uppercase;
  margin: 1.2em 0 0.2em;
}}
.ch-meta {{
  font-family: monospace;
  font-size: 0.76em;
  opacity: 0.75;
  margin: 0.3em 0 1.2em;
}}
h2 {{ font-size: 1.2em; margin-top: 1.4em; border-bottom: 1px solid #cbd5e1; padding-bottom: 0.18em; }}
h3 {{ font-size: 1.05em; margin-top: 1.15em; color: {accent}; }}
h4 {{ font-size: 0.96em; margin-top: 0.95em; }}
p {{ margin: 0.55em 0; }}
a {{ color: {accent}; text-decoration: underline; word-break: break-word; }}
code {{ font-family: "Courier New", Courier, monospace; font-size: 0.88em; background: rgba(148,163,184,0.18); padding: 0.08em 0.25em; border-radius: 3px; }}
pre {{
  font-family: "Courier New", Courier, monospace;
  font-size: 0.78em;
  line-height: 1.42;
  white-space: pre-wrap;
  word-break: break-word;
  border-left: 3px solid {accent};
  background: rgba(148,163,184,0.14);
  padding: 0.7em 0.9em;
  margin: 0.9em 0;
  page-break-inside: avoid;
}}
pre code {{ background: none; padding: 0; }}
blockquote {{
  border-left: 3px solid {accent};
  background: rgba(148,163,184,0.10);
  margin: 0.9em 0;
  padding: 0.5em 0.9em;
  font-style: italic;
}}
figure {{
  margin: 1.1em 0;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}}
figure img {{
  max-width: 100%;
  height: auto;
  border: 1px solid #cbd5e1;
}}
figcaption {{
  font-size: 0.82em;
  font-style: italic;
  opacity: 0.82;
  text-align: left;
  margin-top: 0.35em;
}}
.diagram-figure img {{
  background: #ffffff;
  padding: 6px;
  border-radius: 4px;
}}
em em, i i, em i, i em {{
  font-style: normal;
}}
.math-display {{
  text-align: center;
  margin: 0.9em 0;
  page-break-inside: avoid;
}}
.math-display img {{
  max-width: 100%;
  height: auto;
  background: #ffffff;
  padding: 4px 6px;
  border-radius: 3px;
}}
img.math-inline {{
  height: 1.15em;
  width: auto;
  vertical-align: -0.22em;
  background: #ffffff;
  padding: 0 2px;
  border-radius: 2px;
}}
table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 0.78em;
  margin: 1em 0;
  line-height: 1.35;
}}
th, td {{
  border-bottom: 1px solid #cbd5e1;
  padding: 4px 5px;
  vertical-align: top;
  word-break: break-word;
}}
thead th {{
  border-bottom: 2px solid {accent};
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  font-weight: bold;
  text-align: left;
}}
.cover-page {{ text-align: center; margin: 0; padding: 0; }}
.cover-page img {{ max-width: 100%; max-height: 100vh; height: auto; }}
.title-page {{ margin-top: 12%; }}
.stats-table td {{ border: 1px solid #cbd5e1; padding: 6px 8px; }}
.idx-letter {{
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  font-weight: bold;
  font-size: 1.1em;
  color: {accent};
  border-bottom: 1px solid #cbd5e1;
  margin: 1em 0 0.35em;
}}
.idx-entry {{ margin: 0.2em 0 0.2em 1em; text-indent: -1em; font-size: 0.88em; }}
.idx-primary {{ font-weight: bold; }}
hr {{ border: 0; border-top: 1px solid #cbd5e1; margin: 1.5em 0; }}
.mini-toc {{ list-style: none; padding-left: 0; }}
.mini-toc li {{ margin: 0.35em 0; }}
"""


def _render_inlines(
    nodes: list[dict[str, Any]],
    *,
    ch_href_map: dict[str, str],
    asset_tracker: dict[str, tuple[Path, str]],
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
) -> str:
    out: list[str] = []
    for n in nodes:
        t = n["type"]
        if t == "text":
            out.append(html.escape(n["text"]))
        elif t == "code":
            out.append(f"<code>{html.escape(n['text'])}</code>")
        elif t == "math":
            h = n["hash"]
            svg_path = math_dir / f"{h}.svg"
            if svg_path.exists():
                ep_name = f"images/math_{h}.svg"
                asset_tracker[ep_name] = (svg_path, "image/svg+xml")
                m = math_metrics.get(h, {})
                h_ex = max(0.8, min(5.0, float(m.get("heightEx", 1.8))))
                va_ex = float(m.get("vAlignEx", 0.0))
                style = f"height:{h_ex * 0.52:.2f}em;vertical-align:{va_ex * 0.52:.2f}em;"
                alt = html.escape(n["tex"][:80], quote=True)
                out.append(f'<img class="math-inline" src="{ep_name}" alt="{alt}" style="{style}"/>')
            else:
                out.append(f"<code>{html.escape(n['tex'])}</code>")
        elif t == "bold":
            out.append(
                f"<strong>{_render_inlines(n['children'], ch_href_map=ch_href_map, asset_tracker=asset_tracker, math_dir=math_dir, math_metrics=math_metrics)}</strong>"
            )
        elif t == "italic":
            out.append(
                f"<em>{_render_inlines(n['children'], ch_href_map=ch_href_map, asset_tracker=asset_tracker, math_dir=math_dir, math_metrics=math_metrics)}</em>"
            )
        elif t == "bold_italic":
            out.append(
                f"<strong><em>{_render_inlines(n['children'], ch_href_map=ch_href_map, asset_tracker=asset_tracker, math_dir=math_dir, math_metrics=math_metrics)}</em></strong>"
            )
        elif t == "link":
            href = n["href"].strip()
            inner = _render_inlines(
                n["children"],
                ch_href_map=ch_href_map,
                asset_tracker=asset_tracker,
                math_dir=math_dir,
                math_metrics=math_metrics,
            )
            if href.startswith(("http://", "https://", "mailto:")):
                out.append(f'<a href="{html.escape(href, quote=True)}">{inner}</a>')
            elif href.endswith(".md") or ".md#" in href:
                fn = Path(href.split("#", 1)[0]).name
                if fn in ch_href_map:
                    out.append(f'<a href="{html.escape(ch_href_map[fn], quote=True)}">{inner}</a>')
                else:
                    out.append(inner)
            else:
                out.append(inner)
        elif t == "image_inline":
            out.append(html.escape(n["alt"]))
    return "".join(out)


def build_epub(
    *,
    slug: str,
    meta: dict[str, Any],
    cfg: dict[str, str],
    abstract_paras: list[str],
    parsed_chapters: list[dict[str, Any]],
    index_entries: list[IndexEntry],
    cover_jpg_path: Path | None,
    screenshots_epub_dir: Path,
    mermaid_dir: Path,
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    out_epub_path: Path,
    total_words: int,
    total_screenshots: int,
    total_diagrams: int,
) -> int:
    """Build a valid EPUB 3.3 archive and return number of indexed terms."""
    out_epub_path.parent.mkdir(parents=True, exist_ok=True)
    title = meta["title"]
    subtitle = meta.get("subtitle", "")
    coverage = meta.get("coverage_window", "")
    compiled_date = meta.get("compiled_date", "2026-12-29")
    stat_labels = meta.get("stat_labels", {})
    lbl_surveyed = stat_labels.get("surveyed_games", "Surveyed Games")
    lbl_deep = stat_labels.get("deep_dive_games", "Full Case Studies")
    online_url = f"{SITE_BASE_URL}/{slug}/"
    book_uuid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{SITE_BASE_URL}/{slug}/epub"))

    ch_by_file = {c["file"]: c for c in parsed_chapters}
    ch_href_map: dict[str, str] = {}
    ordered_ch_files: list[tuple[int, str, dict[str, Any]]] = []
    ch_num = 0
    for p_idx, part in enumerate(meta.get("parts", []), 1):
        for ch_m in part.get("chapters", []):
            ch_num += 1
            fn = ch_m["file"]
            xh = f"ch-{ch_num:03d}.xhtml"
            ch_href_map[fn] = xh
            ordered_ch_files.append((p_idx, xh, ch_m))

    # Track binary assets referenced in XHTML: epub_rel_path -> (disk_path, media_type)
    asset_tracker: dict[str, tuple[Path, str]] = {}
    xhtml_files: list[tuple[str, str, str]] = []  # (id, href, content)
    spine_ids: list[str] = []

    # Index hits: term -> list of (ch_num, href_with_anchor, is_primary)
    index_hits_map: dict[str, list[tuple[int, str, bool]]] = defaultdict(list)

    def render_blocks(
        blocks: list[dict[str, Any]],
        ch_file: str,
        ch_xh: str,
        ch_idx: int,
        seen_in_section: set[str],
        anchor_seq: list[int],
        in_blockquote: bool = False,
    ) -> str:
        parts_html: list[str] = []
        for b in blocks:
            bt = b["type"]
            if bt == "heading":
                lvl = max(2, min(5, b["level"]))
                if lvl == 2:
                    seen_in_section.clear()
                plain = b["plain"]
                hits = find_index_hits(plain, index_entries, ch_file, seen_in_section, is_heading=True)
                id_attr = ""
                if hits:
                    anchor_seq[0] += 1
                    aid = f"idx-{ch_idx}-{anchor_seq[0]}"
                    id_attr = f' id="{aid}"'
                    for term, prim in hits:
                        index_hits_map[term].append((ch_idx, f"{ch_xh}#{aid}", prim))
                inner = _render_inlines(
                    b["inlines"],
                    ch_href_map=ch_href_map,
                    asset_tracker=asset_tracker,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                )
                parts_html.append(f"<h{lvl}{id_attr}>{inner}</h{lvl}>")
            elif bt == "paragraph":
                plain = inline_to_plain(b["inlines"])
                id_attr = ""
                if not in_blockquote and plain.count("http") < 3:
                    hits = find_index_hits(plain, index_entries, ch_file, seen_in_section, is_heading=False)
                    if hits:
                        anchor_seq[0] += 1
                        aid = f"idx-{ch_idx}-{anchor_seq[0]}"
                        id_attr = f' id="{aid}"'
                        for term, prim in hits:
                            index_hits_map[term].append((ch_idx, f"{ch_xh}#{aid}", prim))
                inner = _render_inlines(
                    b["inlines"],
                    ch_href_map=ch_href_map,
                    asset_tracker=asset_tracker,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                )
                parts_html.append(f"<p{id_attr}>{inner}</p>")
            elif bt == "hr":
                parts_html.append("<hr/>")
            elif bt == "code_block":
                parts_html.append(f"<pre><code>{html.escape(b['code'])}</code></pre>")
            elif bt == "math_display":
                h = b["hash"]
                svg_path = math_dir / f"{h}.svg"
                if svg_path.exists():
                    ep_name = f"images/math_{h}.svg"
                    asset_tracker[ep_name] = (svg_path, "image/svg+xml")
                    alt = html.escape(b["tex"][:100], quote=True)
                    parts_html.append(f'<div class="math-display"><img src="{ep_name}" alt="{alt}"/></div>')
                else:
                    parts_html.append(f"<pre><code>{html.escape(b['tex'])}</code></pre>")
            elif bt == "mermaid":
                h = b["hash"]
                svg_path = mermaid_dir / f"{h}.svg"
                cap = html.escape(b["caption"])
                if svg_path.exists():
                    ep_name = f"images/mmd_{h}.svg"
                    asset_tracker[ep_name] = (svg_path, "image/svg+xml")
                    parts_html.append(
                        f'<figure class="diagram-figure"><img src="{ep_name}" alt="{html.escape(b["caption"], quote=True)}"/>'
                        f"<figcaption>Diagram — {cap}</figcaption></figure>"
                    )
            elif bt == "image":
                src = b["src"].split("#", 1)[0]
                fn = Path(src).name
                if fn.lower().endswith(".svg"):
                    opt_path = screenshots_epub_dir / fn
                else:
                    opt_path = screenshots_epub_dir / f"{Path(fn).stem}.png"
                    if not opt_path.exists():
                        opt_path = screenshots_epub_dir / f"{Path(fn).stem}.jpg"
                    if not opt_path.exists():
                        opt_path = screenshots_epub_dir / fn
                if opt_path.exists():
                    ext = opt_path.suffix.lower()
                    mime = "image/svg+xml" if ext == ".svg" else ("image/png" if ext == ".png" else "image/jpeg")
                    ep_name = f"images/shot_{_slug_id(opt_path.stem)}{ext}"
                    asset_tracker[ep_name] = (opt_path, mime)
                    cap_inner = (
                        _render_inlines(
                            b["caption_inlines"],
                            ch_href_map=ch_href_map,
                            asset_tracker=asset_tracker,
                            math_dir=math_dir,
                            math_metrics=math_metrics,
                        )
                        if b["caption_inlines"]
                        else html.escape(b["alt"])
                    )
                    parts_html.append(
                        f'<figure><img src="{ep_name}" alt="{html.escape(b["alt"], quote=True)}"/>'
                        f"<figcaption>{cap_inner}</figcaption></figure>"
                    )
            elif bt == "table":
                ncols = b["ncols"]
                thead = "".join(
                    f'<th style="text-align:{b["aligns"][c]};">'
                    + _render_inlines(
                        b["headers"][c],
                        ch_href_map=ch_href_map,
                        asset_tracker=asset_tracker,
                        math_dir=math_dir,
                        math_metrics=math_metrics,
                    )
                    + "</th>"
                    for c in range(ncols)
                )
                tb_rows = []
                for row in b["rows"]:
                    tds = "".join(
                        f'<td style="text-align:{b["aligns"][c]};">'
                        + _render_inlines(
                            row[c],
                            ch_href_map=ch_href_map,
                            asset_tracker=asset_tracker,
                            math_dir=math_dir,
                            math_metrics=math_metrics,
                        )
                        + "</td>"
                        for c in range(ncols)
                    )
                    tb_rows.append(f"<tr>{tds}</tr>")
                parts_html.append(
                    f"<table><thead><tr>{thead}</tr></thead><tbody>{''.join(tb_rows)}</tbody></table>"
                )
            elif bt == "list":
                parts_html.append(_render_list(b))
            elif bt == "blockquote":
                inner = render_blocks(
                    b["blocks"], ch_file, ch_xh, ch_idx, seen_in_section, anchor_seq, in_blockquote=True
                )
                parts_html.append(f"<blockquote>{inner}</blockquote>")
        return "\n".join(parts_html)

    def _render_list(lst: dict[str, Any]) -> str:
        tag = "ol" if lst["ordered"] else "ul"
        items_html = []
        for it in lst["items"]:
            inner = _render_inlines(
                it["inlines"],
                ch_href_map=ch_href_map,
                asset_tracker=asset_tracker,
                math_dir=math_dir,
                math_metrics=math_metrics,
            )
            subs = "".join(_render_list(s) for s in it["children"])
            items_html.append(f"<li>{inner}{subs}</li>")
        return f"<{tag}>{''.join(items_html)}</{tag}>"

    # Cover page
    cover_item_id = None
    if cover_jpg_path and cover_jpg_path.exists():
        asset_tracker["images/cover.jpg"] = (cover_jpg_path, "image/jpeg")
        cover_item_id = "cover-image"
        xhtml_files.append((
            "cover",
            "cover.xhtml",
            _xhtml_doc(
                "Cover",
                f'<div class="cover-page"><img src="images/cover.jpg" alt="{html.escape(title, quote=True)}"/></div>',
            ),
        ))
        spine_ids.append("cover")

    # Title & Copyright
    title_body = f"""<div class="title-page">
  <p class="kicker">{html.escape(SERIES_NAME)} · {html.escape(cfg['volume_label'])}</p>
  <h1 class="chapter-title">{html.escape(title)}</h1>
  <p><em>{html.escape(subtitle)}</em></p>
  <hr/>
  <p><strong>{html.escape(AUTHOR_NAME)}</strong><br/>{html.escape(IMPRINT_NAME)} · First Self-Published Edition ({html.escape(compiled_date)})</p>
  <p>Coverage Window: {html.escape(coverage)}</p>
  <hr/>
  <p>Copyright © 2026 {html.escape(AUTHOR_NAME)}. Original text, diagrams, taxonomies, and analyses reserved.</p>
  <p>Online Edition: <a href="{html.escape(online_url, quote=True)}">{html.escape(online_url)}</a><br/>
     Source Repository: <a href="{html.escape(REPO_URL, quote=True)}">{html.escape(REPO_URL)}</a></p>
  <p><em>Embedded video game screenshots are included strictly for historical criticism and design scholarship under fair-use principles. Developer-disclosed actuals are distinguished from third-party estimates throughout.</em></p>
</div>"""
    xhtml_files.append(("title", "title.xhtml", _xhtml_doc("Title & Copyright", title_body)))
    spine_ids.append("title")

    # Preface & Context
    abs_html = "\n".join(
        f"<p>{_render_inlines(parse_inline(p), ch_href_map=ch_href_map, asset_tracker=asset_tracker, math_dir=math_dir, math_metrics=math_metrics)}</p>"
        for p in abstract_paras
    )
    preface_body = f"""<p class="kicker">Front Matter · Context</p>
<h1 class="chapter-title">Preface &amp; Research Context</h1>
{abs_html}
<h2>Corpus At a Glance</h2>
<table class="stats-table">
  <tbody>
    <tr><td><strong>Chapters &amp; Deep Dives</strong></td><td>{len(parsed_chapters)}</td><td><strong>Words</strong></td><td>{total_words:,} (~{total_words // 300:,} pp.)</td></tr>
    <tr><td><strong>{html.escape(lbl_surveyed)}</strong></td><td>{html.escape(str(meta.get('surveyed_games', '—')))}</td><td><strong>{html.escape(lbl_deep)}</strong></td><td>{html.escape(str(meta.get('deep_dive_games', '—')))}</td></tr>
    <tr><td><strong>Verified Captures</strong></td><td>{total_screenshots}</td><td><strong>Cited Sources / Diagrams</strong></td><td>{html.escape(str(meta.get('unique_sources', '—')))} / {total_diagrams}</td></tr>
  </tbody>
</table>"""
    xhtml_files.append(("preface", "preface.xhtml", _xhtml_doc("Preface & Research Context", preface_body)))
    spine_ids.append("preface")

    # Parts & Chapters
    nav_tree: list[tuple[str, str, list[tuple[str, str]]]] = []
    ch_global = 0
    for p_idx, part in enumerate(meta.get("parts", []), 1):
        ptitle = part["title"]
        p_xh = f"part-{p_idx:02d}.xhtml"
        p_id = f"part-{p_idx:02d}"
        p_chs = part.get("chapters", [])
        mini_links = []
        nav_children: list[tuple[str, str]] = []
        for ch_m in p_chs:
            ch_xh = ch_href_map[ch_m["file"]]
            mini_links.append(f'<li><a href="{ch_xh}">{html.escape(ch_m["title"])}</a></li>')
            nav_children.append((ch_m["title"], ch_xh))
        part_body = (
            f'<p class="kicker">Part {p_idx} of {len(meta.get("parts", []))}</p>'
            f'<h1 class="part-title">{html.escape(ptitle)}</h1>'
            f'<h2>In This Part</h2><ul class="mini-toc">{"".join(mini_links)}</ul>'
        )
        xhtml_files.append((p_id, p_xh, _xhtml_doc(ptitle, part_body)))
        spine_ids.append(p_id)
        nav_tree.append((ptitle, p_xh, nav_children))

        for ch_m in p_chs:
            ch_global += 1
            fn = ch_m["file"]
            parsed = ch_by_file[fn]
            ch_xh = ch_href_map[fn]
            ch_id = f"ch-{ch_global:03d}"
            kicker, main_ch_title = split_chapter_kicker(ch_m["title"])
            wc = parsed["word_count"]
            rm = max(1, round(wc / 230))
            seen_in_section: set[str] = set()
            anchor_seq = [0]

            ch_hits = find_index_hits(ch_m["title"], index_entries, fn, seen_in_section, is_heading=True)
            for term, prim in ch_hits:
                index_hits_map[term].append((ch_global, f"{ch_xh}#ch-top", prim))

            kicker_html = f'<p class="kicker">{html.escape(kicker)}</p>' if kicker else ""
            body_inner = (
                f'<div id="ch-top">{kicker_html}'
                f'<h1 class="chapter-title">{html.escape(main_ch_title)}</h1>'
                f'<p class="ch-meta">{wc:,} words · ~{rm} min read</p></div>\n'
                + render_blocks(parsed["blocks"], fn, ch_xh, ch_global, seen_in_section, anchor_seq)
            )
            xhtml_files.append((ch_id, ch_xh, _xhtml_doc(ch_m["title"], body_inner)))
            spine_ids.append(ch_id)

    # Alphabetical Index XHTML
    def sort_key(t: str) -> str:
        k = t.lower().strip()
        for art in ("the ", "a ", "an "):
            if k.startswith(art) and len(k) > len(art) + 2:
                k = k[len(art) :]
                break
        return k

    idx_parts: list[str] = [
        '<p class="kicker">Back Matter</p>',
        '<h1 class="chapter-title">Index</h1>',
        '<p><em>Linked entries jump directly to the corresponding chapter section. <strong>Bold</strong> links indicate primary case-study or defining coverage.</em></p>',
    ]
    sorted_terms = sorted(index_hits_map.keys(), key=sort_key)
    cur_letter = ""
    for term in sorted_terms:
        sk = sort_key(term)
        fc = sk[0].upper() if sk else "#"
        letter = fc if ("A" <= fc <= "Z") else "0–9"
        if letter != cur_letter:
            cur_letter = letter
            idx_parts.append(f'<div class="idx-letter">{html.escape(letter)}</div>')
        # Deduplicate by chapter number (promoting primary)
        by_ch: dict[int, tuple[str, bool]] = {}
        for cnum, href, prim in index_hits_map[term]:
            prev = by_ch.get(cnum)
            if prev is None or (prim and not prev[1]):
                by_ch[cnum] = (href, prim)
        links = []
        for cnum in sorted(by_ch.keys()):
            href, prim = by_ch[cnum]
            cls = ' class="idx-primary"' if prim else ""
            links.append(f'<a{cls} href="{html.escape(href, quote=True)}">Ch.{cnum}</a>')
        idx_parts.append(f'<p class="idx-entry">{html.escape(term)}, {", ".join(links)}</p>')

    xhtml_files.append(("index-page", "index.xhtml", _xhtml_doc("Index", "\n".join(idx_parts))))
    spine_ids.append("index-page")

    # EPUB 3 Navigation Document (nav.xhtml)
    nav_lis = ['<li><a href="title.xhtml">Title &amp; Copyright</a></li>', '<li><a href="preface.xhtml">Preface &amp; Research Context</a></li>']
    for ptitle, p_xh, children in nav_tree:
        sub_lis = "".join(f'<li><a href="{xh}">{html.escape(ct)}</a></li>' for ct, xh in children)
        nav_lis.append(f'<li><a href="{p_xh}">{html.escape(ptitle)}</a><ol>{sub_lis}</ol></li>')
    nav_lis.append('<li><a href="index.xhtml">Index</a></li>')
    nav_body = (
        '<nav epub:type="toc" id="toc">'
        '<h1 class="chapter-title">Table of Contents</h1>'
        f'<ol>{"".join(nav_lis)}</ol>'
        '</nav>\n'
        '<nav epub:type="landmarks" id="landmarks" hidden="hidden">'
        '<h2>Landmarks</h2><ol>'
        + ('<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>' if cover_item_id else "")
        + '<li><a epub:type="toc" href="nav.xhtml">Table of Contents</a></li>'
        '<li><a epub:type="bodymatter" href="part-01.xhtml">Start Reading</a></li>'
        '<li><a epub:type="index" href="index.xhtml">Index</a></li>'
        '</ol></nav>'
    )
    nav_xhtml = _xhtml_doc("Table of Contents", nav_body)

    # Legacy NCX (toc.ncx)
    play_order = 0
    ncx_points: list[str] = []

    def add_ncx_point(label: str, src: str, children: list[tuple[str, str]] | None = None) -> str:
        nonlocal play_order
        play_order += 1
        pid = f"np-{play_order}"
        inner = ""
        if children:
            inner = "\n".join(add_ncx_point(cl, cs) for cl, cs in children)
        return (
            f'<navPoint id="{pid}" playOrder="{play_order}">'
            f'<navLabel><text>{html.escape(label)}</text></navLabel>'
            f'<content src="{html.escape(src, quote=True)}"/>{inner}</navPoint>'
        )

    ncx_points.append(add_ncx_point("Title & Copyright", "title.xhtml"))
    ncx_points.append(add_ncx_point("Preface & Research Context", "preface.xhtml"))
    for ptitle, p_xh, children in nav_tree:
        ncx_points.append(add_ncx_point(ptitle, p_xh, children))
    ncx_points.append(add_ncx_point("Index", "index.xhtml"))
    toc_ncx = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
        '<head>'
        f'<meta name="dtb:uid" content="urn:uuid:{book_uuid}"/>'
        '<meta name="dtb:depth" content="2"/>'
        '<meta name="dtb:totalPageCount" content="0"/>'
        '<meta name="dtb:maxPageNumber" content="0"/>'
        '</head>\n'
        f'<docTitle><text>{html.escape(title)}</text></docTitle>\n'
        f'<navMap>{"".join(ncx_points)}</navMap>\n'
        '</ncx>\n'
    )

    # OPF package document (content.opf)
    manifest_items = [
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '<item id="css" href="styles/book.css" media-type="text/css"/>',
    ]
    for iid, href, _ in xhtml_files:
        manifest_items.append(
            f'<item id="{iid}" href="{href}" media-type="application/xhtml+xml"/>'
        )
    for idx_a, (ep_rel, (_, mtype)) in enumerate(sorted(asset_tracker.items()), 1):
        props = ' properties="cover-image"' if ep_rel == "images/cover.jpg" else ""
        aid = "cover-img" if ep_rel == "images/cover.jpg" else f"asset-{idx_a}"
        manifest_items.append(
            f'<item id="{aid}" href="{html.escape(ep_rel, quote=True)}" media-type="{mtype}"{props}/>'
        )

    cover_meta = '<meta name="cover" content="cover-img"/>' if cover_item_id else ""
    spine_items = [f'<itemref idref="{sid}"/>' for sid in spine_ids]
    modified_ts = f"{compiled_date}T00:00:00Z" if re.match(r"^\d{4}-\d{2}-\d{2}$", compiled_date) else "2026-12-29T00:00:00Z"

    opf = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">\n'
        '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'    <dc:identifier id="bookid">urn:uuid:{book_uuid}</dc:identifier>\n'
        f'    <dc:title>{html.escape(title)}</dc:title>\n'
        f'    <dc:creator>{html.escape(AUTHOR_NAME)}</dc:creator>\n'
        f'    <dc:publisher>{html.escape(IMPRINT_NAME)}</dc:publisher>\n'
        '    <dc:language>en</dc:language>\n'
        f'    <dc:date>{html.escape(compiled_date)}</dc:date>\n'
        f'    <dc:description>{html.escape(subtitle)}</dc:description>\n'
        f'    <meta property="dcterms:modified">{modified_ts}</meta>\n'
        f'    {cover_meta}\n'
        '  </metadata>\n'
        f'  <manifest>\n    {chr(10).join("    " + m for m in manifest_items)}\n  </manifest>\n'
        f'  <spine toc="ncx">\n    {chr(10).join("    " + s for s in spine_items)}\n  </spine>\n'
        '</package>\n'
    )

    container_xml = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        '  <rootfiles>\n'
        '    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>\n'
        '  </rootfiles>\n'
        '</container>\n'
    )

    with zipfile.ZipFile(out_epub_path, "w") as zf:
        # EPUB spec mandates mimetype be first entry, stored uncompressed
        mi = zipfile.ZipInfo("mimetype")
        mi.compress_type = zipfile.ZIP_STORED
        zf.writestr(mi, b"application/epub+zip")
        zf.writestr("META-INF/container.xml", container_xml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", opf.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", toc_ncx.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/styles/book.css", _render_css(cfg["accent"], cfg["accent_soft"]).encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        for _, href, content in xhtml_files:
            zf.writestr(f"OEBPS/{href}", content.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        for ep_rel, (disk_path, _) in sorted(asset_tracker.items()):
            zf.write(disk_path, arcname=f"OEBPS/{ep_rel}", compress_type=zipfile.ZIP_DEFLATED)

    return len(sorted_terms)
