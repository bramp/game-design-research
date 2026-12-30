"""Typst v0.15 manuscript & cover builder for 7\" x 10\" technical monographs."""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

from PIL import Image

from .indexer import IndexEntry, find_index_hits
from .markdown_ast import inline_to_plain, parse_inline
from .metadata import (
    AUTHOR_NAME,
    IMPRINT_NAME,
    REPO_URL,
    SERIES_NAME,
    SITE_BASE_URL,
    shorten_chapter_title,
    split_chapter_kicker,
)


_SVG_ROOT_RE = re.compile(r"<svg\b[^>]*>", re.IGNORECASE)
_SVG_NUM_ATTR_RE = lambda name: re.compile(rf'\b{name}="([0-9]+(?:\.[0-9]+)?)(?:px)?"', re.IGNORECASE)
_SVG_VIEWBOX_RE = re.compile(r'\bviewBox="([^"]+)"', re.IGNORECASE)


def _svg_dimensions(path: Path) -> tuple[float, float] | None:
    """Extract numeric (width, height) from root <svg> tag attributes or viewBox."""
    try:
        head = path.read_text(encoding="utf-8", errors="replace")[:4096]
        m_root = _SVG_ROOT_RE.search(head)
        if not m_root:
            return None
        tag = m_root.group(0)
        mw = _SVG_NUM_ATTR_RE("width").search(tag)
        mh = _SVG_NUM_ATTR_RE("height").search(tag)
        if mw and mh:
            w, h = float(mw.group(1)), float(mh.group(1))
            if w > 0 and h > 0:
                return w, h
        mvb = _SVG_VIEWBOX_RE.search(tag)
        if mvb:
            parts = [float(p) for p in re.split(r"[\s,]+", mvb.group(1).strip()) if p]
            if len(parts) == 4 and parts[2] > 0 and parts[3] > 0:
                return parts[2], parts[3]
    except Exception:
        pass
    return None


def _image_dim_arg(path: Path, max_w_in: float, max_h_in: float) -> str:
    """Choose width: 100% or height: X.XXin so images preserve natural aspect ratio without letterboxing."""
    try:
        dims = _svg_dimensions(path) if path.suffix.lower() == ".svg" else None
        if dims is not None:
            w, h = dims
        else:
            with Image.open(path) as im:
                w, h = im.size
        if w > 0 and h > 0:
            scaled_h = max_w_in * (h / w)
            if scaled_h <= max_h_in:
                return "width: 100%"
            return f"height: {max_h_in:.2f}in"
    except Exception:
        pass
    return f'width: 100%, height: {max_h_in:.2f}in, fit: "contain"'

# Characters that carry special meaning in Typst markup mode
_TYPST_ESCAPE_RE = re.compile(r"([\\#$*_`<>@\[\]~/])")


def escape_typst(text: str) -> str:
    """Escape prose for safe Typst markup mode (including '/' to prevent // and /* comments)."""
    # Strip ASCII control characters except tab/newline
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)
    return _TYPST_ESCAPE_RE.sub(r"\\\1", text)


def escape_typst_str(text: str) -> str:
    """Escape a Python string for use inside Typst double-quoted string literals."""
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\r", " ")


def breakable_url_markup(url: str) -> str:
    """Format a URL string with zero-width break hints so long URLs wrap inside margins."""
    parts = re.split(r"([/\-?&=._:])", url)
    out: list[str] = []
    for p in parts:
        if not p:
            continue
        out.append(escape_typst(p))
        if p in ("/", "-", "?", "&", "=", "_"):
            out.append("\u200b")
    return "".join(out)


def rel_typst_path(target: Path, base_dir: Path) -> str:
    rel = os.path.relpath(target, base_dir).replace("\\", "/")
    if not rel.startswith(("./", "../")):
        rel = "./" + rel
    return rel


def _chapter_label(ch_file: str) -> str:
    stem = Path(ch_file).stem
    safe = re.sub(r"[^a-zA-Z0-9_-]", "-", stem)
    return f"ch-{safe}"


def _emit_idx_meta(term: str, is_primary: bool) -> str:
    p_str = "true" if is_primary else "false"
    return f'#metadata((term: "{escape_typst_str(term)}", primary: {p_str}))<book-idx>'


def _render_inlines(
    nodes: list[dict[str, Any]],
    *,
    chapter_map: dict[str, str],
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    book_dir: Path,
    in_table: bool = False,
) -> str:
    out: list[str] = []
    for n in nodes:
        t = n["type"]
        if t == "text":
            out.append(escape_typst(n["text"]))
        elif t == "code":
            code = n["text"]
            # Trailing ';' prevents adjacent '(' or '[' from chaining onto this code expression
            out.append(f'#raw("{escape_typst_str(code)}");')
        elif t == "math":
            h = n["hash"]
            svg_path = math_dir / f"{h}.svg"
            m = math_metrics.get(h)
            if svg_path.exists() and m:
                rel = rel_typst_path(svg_path, book_dir)
                h_ex = max(0.8, min(6.0, float(m.get("heightEx", 1.8))))
                va_ex = float(m.get("vAlignEx", 0.0))
                font_pt = 7.2 if in_table else 9.0
                # 1ex ~= 0.48em in Source Serif 4
                ex_pt = font_pt * 0.48
                h_pt = round(h_ex * ex_pt, 2)
                # MathJax vertical-align is negative for descenders; Typst baseline lifts/drops box
                base_pt = round(-va_ex * ex_pt, 2)
                out.append(
                    f'#box(baseline: {base_pt}pt, image("{escape_typst_str(rel)}", height: {h_pt}pt));'
                )
            else:
                out.append(f'#raw("{escape_typst_str(n["tex"])}");')
        elif t == "bold":
            inner = _render_inlines(
                n["children"],
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
                in_table=in_table,
            )
            if inner:
                out.append(f"#strong[{inner}];")
        elif t == "italic":
            inner = _render_inlines(
                n["children"],
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
                in_table=in_table,
            )
            if inner:
                out.append(f"#emph[{inner}];")
        elif t == "bold_italic":
            inner = _render_inlines(
                n["children"],
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
                in_table=in_table,
            )
            if inner:
                out.append(f"#strong[#emph[{inner}]];")
        elif t == "link":
            href = n["href"].strip()
            raw_url = n.get("raw_url", False)
            if raw_url:
                inner = breakable_url_markup(href)
            else:
                inner = _render_inlines(
                    n["children"],
                    chapter_map=chapter_map,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                    in_table=in_table,
                )
                # Also break long URL labels used as markdown link text
                plain_lbl = inline_to_plain(n["children"])
                if plain_lbl.startswith(("http://", "https://")) and len(plain_lbl) > 34:
                    inner = breakable_url_markup(plain_lbl)

            if href.startswith(("http://", "https://", "mailto:")):
                if raw_url or inline_to_plain(n["children"]).startswith(("http://", "https://")):
                    out.append(
                        f'#link("{escape_typst_str(href)}")[#text(fill: accent.darken(10%))[{inner}]];'
                    )
                else:
                    out.append(f'#link("{escape_typst_str(href)}")[{inner}];')
            elif href.endswith(".md") or ".md#" in href:
                fn = Path(href.split("#", 1)[0]).name
                if fn in chapter_map:
                    out.append(f"#link(<{chapter_map[fn]}>)[{inner}];")
                else:
                    out.append(inner)
            elif href.startswith("#"):
                out.append(inner)
            else:
                out.append(inner)
        elif t == "image_inline":
            out.append(escape_typst(n["alt"]))
    return "".join(out)


def _compute_col_widths(table: dict[str, Any], is_landscape: bool) -> str:
    ncols = table["ncols"]
    headers = table["headers"]
    rows = table["rows"]
    sample = rows[:80]
    max_lens: list[int] = []
    avg_lens: list[float] = []
    for c in range(ncols):
        hl = len(inline_to_plain(headers[c])) if c < len(headers) else 1
        lens = [len(inline_to_plain(r[c])) for r in sample if c < len(r)]
        ml = max([hl] + lens) if lens else hl
        al = (sum(lens) / len(lens)) if lens else float(hl)
        max_lens.append(ml)
        avg_lens.append(max(float(hl) * 0.7, al))

    specs: list[str] = []
    for c in range(ncols):
        ml = max_lens[c]
        al = avg_lens[c]
        # Ultra-narrow numeric/rank/pillar score columns stay auto
        if ml <= 5 and ncols >= 7:
            specs.append("auto")
        elif ml <= 8 and al <= 5.5 and ncols >= 9:
            specs.append("auto")
        else:
            # Damped square-root weight keeps prose columns roomy without starving medium columns
            w = max(0.75, min(3.8, (al ** 0.55) / (2.6 if not is_landscape else 2.2)))
            specs.append(f"{w:.2f}fr")
    # Ensure at least one fr column so table spans cleanly
    for c in range(ncols):
        hl = len(inline_to_plain(headers[c])) if c < len(headers) else 1
        if specs[c] == "auto" and hl >= 6 and ncols <= 8:
            specs[c] = "0.72fr"
    if all(s == "auto" for s in specs):
        specs[-1] = "1fr"
    return "(" + ", ".join(specs) + ")"


def _typst_align(al: str) -> str:
    return {"center": "center", "right": "right"}.get(al, "left")


def _render_table(
    table: dict[str, Any],
    *,
    chapter_map: dict[str, str],
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    book_dir: Path,
) -> str:
    ncols = table["ncols"]
    if ncols <= 0:
        return ""
    is_landscape = ncols >= 9
    if ncols >= 14:
        fsize = "6.2pt"
        pad_x, pad_y = "2.6pt", "3.0pt"
    elif is_landscape:
        fsize = "6.9pt"
        pad_x, pad_y = "3.8pt", "3.5pt"
    elif ncols >= 6:
        fsize = "7.1pt"
        pad_x, pad_y = "4.8pt", "3.8pt"
    else:
        fsize = "8.1pt"
        pad_x, pad_y = "5.5pt", "4.5pt"

    col_spec = _compute_col_widths(table, is_landscape)
    align_spec = "(" + ", ".join(_typst_align(a) for a in table["aligns"][:ncols]) + ")"

    hdr_cells: list[str] = []
    for hc in table["headers"][:ncols]:
        txt = _render_inlines(
            hc,
            chapter_map=chapter_map,
            math_dir=math_dir,
            math_metrics=math_metrics,
            book_dir=book_dir,
            in_table=True,
        )
        hdr_cells.append(f"table.cell[#strong[{txt}]]")

    body_cells: list[str] = []
    for row in table["rows"]:
        for rc in row[:ncols]:
            txt = _render_inlines(
                rc,
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
                in_table=True,
            )
            body_cells.append(f"[{txt}]")

    table_code = (
        f"#block(above: 10pt, below: 12pt)[\n"
        f"  #set text(font: \"Space Grotesk\", size: {fsize})\n"
        f"  #set par(justify: false, leading: 0.45em)\n"
        f"  #table(\n"
        f"    columns: {col_spec},\n"
        f"    align: {align_spec},\n"
        f"    inset: (x: {pad_x}, y: {pad_y}),\n"
        f"    stroke: (x, y) => (bottom: if y == 0 {{ 1pt + accent }} else {{ 0.4pt + rgb(\"#d5dce6\") }}),\n"
        f"    fill: (x, y) => if y == 0 {{ accent-soft }} else if calc.odd(y) {{ rgb(\"#f8fafc\") }} else {{ white }},\n"
        f"    table.header(repeat: true, {', '.join(hdr_cells)}),\n"
        f"    {', '.join(body_cells)}\n"
        f"  )\n"
        f"]\n"
    )
    if is_landscape:
        return (
            "\n#page(flipped: true, margin: (inside: 0.65in, outside: 0.55in, top: 0.68in, bottom: 0.65in))[\n"
            + table_code
            + "]\n"
        )
    return "\n" + table_code


def _render_blocks(
    blocks: list[dict[str, Any]],
    *,
    chapter_file: str,
    chapter_map: dict[str, str],
    screenshots_pdf_dir: Path,
    mermaid_dir: Path,
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    book_dir: Path,
    index_entries: list[IndexEntry],
    seen_in_section: set[str],
    in_blockquote: bool = False,
) -> list[str]:
    out: list[str] = []
    for b in blocks:
        bt = b["type"]

        if bt == "heading":
            lvl = b["level"]
            # Map chapter body headings: H2 -> Typst level 3, H3 -> 4, H4+ -> 5
            t_lvl = max(3, min(5, lvl + 1))
            plain = b["plain"]
            # Reset section-level index de-duplication at major sections
            if lvl <= 2:
                seen_in_section.clear()
            hits = find_index_hits(plain, index_entries, chapter_file, seen_in_section, is_heading=True)
            idx_tags = "".join(_emit_idx_meta(t, p) for t, p in hits)
            rendered = _render_inlines(
                b["inlines"],
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
            )
            # Only level 3 appears in PDF sidebar outline (outlined: false keeps printed ToC crisp)
            if t_lvl == 3:
                out.append(f"\n#heading(level: 3, outlined: false, bookmarked: true)[{rendered}{idx_tags}]\n")
            else:
                out.append(f"\n#heading(level: {t_lvl}, outlined: false, bookmarked: false)[{rendered}{idx_tags}]\n")

        elif bt == "paragraph":
            plain = inline_to_plain(b["inlines"])
            # Skip tagging bibliography raw-URL-dominated paragraphs
            idx_tags = ""
            if not in_blockquote and plain.count("http") < 3:
                hits = find_index_hits(plain, index_entries, chapter_file, seen_in_section, is_heading=False)
                idx_tags = "".join(_emit_idx_meta(t, p) for t, p in hits)
            rendered = _render_inlines(
                b["inlines"],
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
            )
            out.append(f"\n{idx_tags}{rendered}\n")

        elif bt == "hr":
            out.append('\n#align(center)[#v(4pt)#line(length: 40%, stroke: 0.6pt + rgb("#cbd5e1"))#v(4pt)]\n')

        elif bt == "code_block":
            code = b["code"]
            lang = b.get("lang", "")
            lang_arg = f', lang: "{escape_typst_str(lang)}"' if lang else ""
            out.append(
                f'\n#block(width: 100%, fill: rgb("#f1f5f9"), stroke: (left: 2.5pt + accent), '
                f'inset: (x: 9pt, y: 7pt), radius: (right: 3pt), breakable: true, above: 8pt, below: 10pt)[\n'
                f'  #set text(font: "JetBrains Mono", size: 7.1pt, fill: rgb("#0f172a"))\n'
                f'  #set par(justify: false, leading: 0.50em)\n'
                f'  #raw("{escape_typst_str(code)}", block: true{lang_arg})\n'
                f']\n'
            )

        elif bt == "math_display":
            h = b["hash"]
            svg_path = math_dir / f"{h}.svg"
            m = math_metrics.get(h)
            if svg_path.exists() and m:
                rel = rel_typst_path(svg_path, book_dir)
                w_ex = float(m.get("widthEx", 12.0))
                h_ex = float(m.get("heightEx", 3.0))
                # 1ex ~= 4.32pt at 9pt body
                nat_w_pt = w_ex * 4.5
                nat_h_pt = h_ex * 4.5
                max_w_pt = 385.0  # ~5.35in printable width
                if nat_w_pt > max_w_pt:
                    dim = f'width: 98%'
                elif nat_h_pt > 200:
                    dim = f'height: 2.8in'
                else:
                    dim = f'width: {round(nat_w_pt, 1)}pt'
                out.append(
                    f'\n#block(width: 100%, above: 9pt, below: 9pt, breakable: false)[\n'
                    f'  #align(center, image("{escape_typst_str(rel)}", {dim}))\n'
                    f']\n'
                )
            else:
                out.append(
                    f'\n#block(width: 100%, above: 8pt, below: 8pt, inset: 6pt, fill: rgb("#f8fafc"))[\n'
                    f'  #align(center, raw("{escape_typst_str(b["tex"])}", block: true))\n'
                    f']\n'
                )

        elif bt == "mermaid":
            h = b["hash"]
            svg_path = mermaid_dir / f"{h}.svg"
            cap = escape_typst(b["caption"])
            if svg_path.exists():
                rel = rel_typst_path(svg_path, book_dir)
                dims = _svg_dimensions(svg_path)
                is_wide = bool(dims and dims[0] >= 1350 and (dims[0] / dims[1]) >= 1.85)
                if is_wide:
                    dim_arg = _image_dim_arg(svg_path, 8.50, 4.90)
                    out.append(
                        f'\n#page(flipped: true, margin: (inside: 0.65in, outside: 0.55in, top: 0.68in, bottom: 0.65in))[\n'
                        f'  #block(breakable: false, above: 6pt, below: 8pt)[\n'
                        f'    #figure(\n'
                        f'      box(width: 100%, stroke: 0.6pt + rgb("#d5dce6"), radius: 4pt, inset: 6pt, fill: white,\n'
                        f'        align(center, image("{escape_typst_str(rel)}", {dim_arg}))\n'
                        f'      ),\n'
                        f'      kind: "diagram",\n'
                        f'      supplement: [Diagram],\n'
                        f'      caption: [{cap}],\n'
                        f'    )\n'
                        f'  ]\n'
                        f']\n'
                    )
                else:
                    dim_arg = _image_dim_arg(svg_path, 5.28, 7.30)
                    out.append(
                        f'\n#block(breakable: false, above: 10pt, below: 12pt)[\n'
                        f'  #figure(\n'
                        f'    box(width: 100%, stroke: 0.6pt + rgb("#d5dce6"), radius: 4pt, inset: 6pt, fill: white,\n'
                        f'      align(center, image("{escape_typst_str(rel)}", {dim_arg}))\n'
                        f'    ),\n'
                        f'    kind: "diagram",\n'
                        f'    supplement: [Diagram],\n'
                        f'    caption: [{cap}],\n'
                        f'  )\n'
                        f']\n'
                    )
            else:
                out.append(f'\n#emph[(Diagram omitted: {cap})]\n')

        elif bt == "image":
            src = b["src"].split("#", 1)[0]
            fn = Path(src).name
            if fn.lower().endswith(".svg"):
                opt_path = screenshots_pdf_dir / fn
            else:
                opt_path = screenshots_pdf_dir / f"{Path(fn).stem}.png"
                if not opt_path.exists():
                    opt_path = screenshots_pdf_dir / f"{Path(fn).stem}.jpg"
                if not opt_path.exists():
                    opt_path = screenshots_pdf_dir / fn
            cap_inlines = b["caption_inlines"]
            cap_markup = (
                _render_inlines(
                    cap_inlines,
                    chapter_map=chapter_map,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                )
                if cap_inlines
                else escape_typst(b["alt"])
            )
            if opt_path.exists():
                rel = rel_typst_path(opt_path, book_dir)
                dim_arg = _image_dim_arg(opt_path, 5.35, 3.85)
                out.append(
                    f'\n#block(breakable: false, above: 10pt, below: 12pt)[\n'
                    f'  #figure(\n'
                    f'    box(stroke: 0.6pt + rgb("#cbd5e1"), radius: 2pt, inset: 2pt, fill: rgb("#0d1219"),\n'
                    f'      image("{escape_typst_str(rel)}", {dim_arg})\n'
                    f'    ),\n'
                    f'    kind: "screenshot",\n'
                    f'    supplement: [Figure],\n'
                    f'    caption: [{cap_markup}],\n'
                    f'  )\n'
                    f']\n'
                )

        elif bt == "table":
            out.append(
                _render_table(
                    b,
                    chapter_map=chapter_map,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                )
            )

        elif bt == "list":
            out.append(
                "\n"
                + _render_list(
                    b,
                    chapter_map=chapter_map,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                    indent=0,
                )
                + "\n"
            )

        elif bt == "blockquote":
            inner = "\n".join(
                _render_blocks(
                    b["blocks"],
                    chapter_file=chapter_file,
                    chapter_map=chapter_map,
                    screenshots_pdf_dir=screenshots_pdf_dir,
                    mermaid_dir=mermaid_dir,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                    index_entries=index_entries,
                    seen_in_section=seen_in_section,
                    in_blockquote=True,
                )
            )
            out.append(
                f'\n#block(width: 100%, stroke: (left: 2.8pt + accent), fill: accent-soft.lighten(38%), '
                f'inset: (x: 11pt, y: 8pt), radius: (right: 3pt), above: 9pt, below: 10pt)[\n'
                f'  #set text(size: 8.9pt, fill: rgb("#1e293b"))\n'
                f'  {inner}\n'
                f']\n'
            )

    return out


def _render_list(
    lst: dict[str, Any],
    *,
    chapter_map: dict[str, str],
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    book_dir: Path,
    indent: int,
) -> str:
    prefix = "  " * indent
    marker = "+" if lst["ordered"] else "-"
    lines: list[str] = []
    for it in lst["items"]:
        rendered = _render_inlines(
            it["inlines"],
            chapter_map=chapter_map,
            math_dir=math_dir,
            math_metrics=math_metrics,
            book_dir=book_dir,
        )
        lines.append(f"{prefix}{marker} {rendered}")
        for sub in it["children"]:
            lines.append(
                _render_list(
                    sub,
                    chapter_map=chapter_map,
                    math_dir=math_dir,
                    math_metrics=math_metrics,
                    book_dir=book_dir,
                    indent=indent + 1,
                )
            )
    return "\n".join(lines)


def _render_cover_page(
    meta: dict[str, Any],
    cfg: dict[str, str],
    cover_art_path: Path | None,
    book_dir: Path,
) -> str:
    title = re.sub(r'"([^"]+)"', "\u201c\\1\u201d", meta["title"])
    title = re.sub(r"\((\d{4})([–-])(\d{4})\)", "(\u2060\\1\\2\u2060\\3\u2060)", title)
    title = re.sub(r"(?<=\s)'(?=[A-Za-z])", "\u2019", title)
    subtitle = re.sub(r'"([^"]+)"', "\u201c\\1\u201d", meta.get("subtitle", ""))
    coverage = meta.get("coverage_window", "")
    tlen = len(meta["title"])
    tsize = "19pt" if tlen > 82 else "20.5pt" if tlen > 68 else "22.5pt" if tlen > 52 else "25.5pt"
    art_block = (
        f'image("{escape_typst_str(rel_typst_path(cover_art_path, book_dir))}", width: 100%, height: 100%, fit: "cover")'
        if cover_art_path and cover_art_path.exists()
        else 'rect(width: 100%, height: 100%, fill: accent.darken(65%))'
    )
    return f"""#page(width: 7in, height: 10in, margin: 0pt, fill: cover-bg, header: none, footer: none)[
  #place(top + left, rect(width: 7in, height: 10pt, fill: accent, stroke: none))
  #place(top + left, dx: 0.42in, dy: 0.42in,
    rect(width: 6.16in, height: 9.16in, fill: none, stroke: 0.5pt + rgb(255, 255, 255, 32)))
  #pad(left: 0.62in, right: 0.62in, top: 0.60in, bottom: 0.58in)[
    #set text(fill: rgb("#f3f1ec"))
    #block(width: 100%, height: 100%)[
      #grid(
        columns: (1fr, auto),
        align: (left + horizon, right + horizon),
        text(font: "Space Grotesk", size: 8.2pt, weight: "bold", tracking: 1.8pt, fill: rgb("#d5dce6"))[#upper("{escape_typst_str(SERIES_NAME)}")],
        text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.1pt, fill: accent-light)[#upper("{escape_typst_str(cfg['volume_label'])}") · {escape_typst(coverage)}],
      )
      #v(7pt)
      #line(length: 100%, stroke: 0.75pt + accent-light)
      #v(14pt)
      #align(center)[
        #box(width: 4.05in, height: 5.40in, stroke: 1.2pt + accent-light, inset: 4pt, fill: rgb("#0a0e14"), {art_block})
      ]
      #v(1fr)
      #box(fill: accent, radius: 2pt, inset: (x: 7pt, y: 3.5pt),
        text(font: "JetBrains Mono", size: 6.7pt, weight: "bold", tracking: 1.1pt, fill: white)[#upper("{escape_typst_str(cfg['category_badge'])}")])
      #v(9pt)
      #par(leading: 0.50em, justify: false)[
        #text(font: "Space Grotesk", size: {tsize}, weight: "bold", fill: rgb("#f8fafc"), hyphenate: false)[{escape_typst(title)}]
      ]
      #v(7pt)
      #par(leading: 0.55em, justify: false)[
        #text(font: "Source Serif 4", size: 9.8pt, style: "italic", fill: rgb("#cbd5e1"))[{escape_typst(subtitle)}]
      ]
      #v(10pt)
      #line(length: 100%, stroke: 1.4pt + accent)
      #v(8pt)
      #grid(
        columns: (1fr, auto),
        align: (left + horizon, right + horizon),
        text(font: "Space Grotesk", size: 9.5pt, weight: "medium", tracking: 1.4pt, fill: rgb("#f3f1ec"))[#upper("{escape_typst_str(AUTHOR_NAME)}")],
        text(font: "JetBrains Mono", size: 8.2pt, weight: "bold", tracking: 0.9pt, fill: accent-light)[#upper("{escape_typst_str(IMPRINT_NAME)}")],
      )
    ]
  ]
]
"""


def write_book_typ(
    *,
    slug: str,
    meta: dict[str, Any],
    cfg: dict[str, str],
    abstract_paras: list[str],
    parsed_chapters: list[dict[str, Any]],
    index_entries: list[IndexEntry],
    cover_art_path: Path | None,
    screenshots_pdf_dir: Path,
    mermaid_dir: Path,
    math_dir: Path,
    math_metrics: dict[str, dict[str, Any]],
    book_dir: Path,
    total_words: int,
    total_screenshots: int,
    total_diagrams: int,
) -> Path:
    """Generate the complete self-contained _books/<slug>/book.typ manuscript."""
    book_dir.mkdir(parents=True, exist_ok=True)
    ch_by_file = {c["file"]: c for c in parsed_chapters}
    chapter_map = {c["file"]: _chapter_label(c["file"]) for c in parsed_chapters}

    title = meta["title"]
    subtitle = meta.get("subtitle", "")
    coverage = meta.get("coverage_window", "")
    compiled_date = meta.get("compiled_date", "2026")
    stat_labels = meta.get("stat_labels", {})
    lbl_surveyed = stat_labels.get("surveyed_games", "Surveyed Games")
    lbl_deep = stat_labels.get("deep_dive_games", "Full Case Studies")
    online_url = f"{SITE_BASE_URL}/{slug}/"

    # Build abstract Typst paragraphs
    abstract_typ_parts: list[str] = []
    for ap in abstract_paras:
        nodes = parse_inline(ap)
        abstract_typ_parts.append(
            _render_inlines(
                nodes,
                chapter_map=chapter_map,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
            )
        )
    abstract_typ = "\n\n".join(abstract_typ_parts) if abstract_typ_parts else escape_typst(subtitle)

    preamble = f"""// Auto-generated Typst 0.15 bound monograph: {slug}
#let accent = rgb("{cfg['accent']}")
#let accent-light = rgb("{cfg['accent_light']}")
#let accent-soft = rgb("{cfg['accent_soft']}")
#let cover-bg = rgb("{cfg['cover_bg']}")
#let short-book-title = "{escape_typst_str(cfg['short_title'])}"

#set document(
  title: "{escape_typst_str(title)}",
  author: "{escape_typst_str(AUTHOR_NAME)}",
  keywords: ("game design", "{escape_typst_str(slug)}", "research monograph"),
)

#set text(font: "Source Serif 4", size: 9.4pt, lang: "en", fill: rgb("#111827"))
#set par(justify: true, leading: 0.62em, spacing: 0.85em)
#set smartquote(enabled: true)
#show link: it => it

// Inline code subtle background styling
#show raw.where(block: false): it => box(
  fill: rgb("#f1f5f9"),
  inset: (x: 2.2pt, y: 0.5pt),
  outset: (y: 1pt),
  radius: 1.5pt,
  text(font: "JetBrains Mono", size: 0.84em, fill: rgb("#0f172a"), it),
)

// Headings
#show heading.where(level: 3): it => {{
  set text(font: "Space Grotesk", size: 12.2pt, weight: "bold", fill: rgb("#0f172a"))
  set par(justify: false, leading: 0.45em)
  block(above: 16pt, below: 6pt, sticky: true)[
    #it.body
    #v(2.5pt)
    #line(length: 100%, stroke: 0.6pt + rgb("#e2e8f0"))
  ]
}}
#show heading.where(level: 4): it => {{
  set text(font: "Space Grotesk", size: 10.2pt, weight: "bold", fill: accent.darken(15%))
  set par(justify: false, leading: 0.45em)
  block(above: 12pt, below: 4pt, sticky: true)[#it.body]
}}
#show heading.where(level: 5): it => {{
  set text(font: "Space Grotesk", size: 9.3pt, weight: "medium", fill: rgb("#334155"))
  set par(justify: false, leading: 0.45em)
  block(above: 9pt, below: 3pt, sticky: true)[#it.body]
}}

// Figure captions
#show figure.caption: it => {{
  set text(font: "Source Serif 4", size: 7.9pt, style: "italic", fill: rgb("#475569"))
  set par(justify: false, leading: 0.45em)
  align(left, block(above: 4pt)[#strong(it.supplement) #context it.counter.display(it.numbering) — #it.body])
}}

// Page-1 full-bleed cover
{_render_cover_page(meta, cfg, cover_art_path, book_dir)}

// Front matter — Roman numerals, mirrored 7" x 10" monograph margins
#set page(
  width: 7in,
  height: 10in,
  margin: (inside: 0.85in, outside: 0.65in, top: 0.78in, bottom: 0.80in),
  header: none,
  footer: context {{
    align(center, text(font: "Space Grotesk", size: 8pt, fill: rgb("#64748b"), counter(page).display()))
  }},
)
#set page(numbering: "i")
#counter(page).update(1)

// Half-Title Page
#v(2.6in)
#align(center)[
  #text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.8pt, fill: accent)[#upper("{escape_typst_str(SERIES_NAME)} · {escape_typst_str(cfg['volume_label'])}")]
  #v(14pt)
  #par(justify: false, leading: 0.50em)[
    #text(font: "Space Grotesk", size: 22pt, weight: "bold", fill: rgb("#0f172a"))[{escape_typst(title)}]
  ]
  #v(18pt)
  #line(length: 1.2in, stroke: 1.8pt + accent)
]
#pagebreak()

// Full Title Page
#v(1.2in)
#box(fill: accent-soft, stroke: 0.6pt + accent, radius: 2pt, inset: (x: 8pt, y: 4pt),
  text(font: "JetBrains Mono", size: 7.4pt, weight: "bold", tracking: 1.3pt, fill: accent)[#upper("{escape_typst_str(cfg['category_badge'])}")])
#v(16pt)
#par(justify: false, leading: 0.48em)[
  #text(font: "Space Grotesk", size: 25pt, weight: "bold", fill: rgb("#0f172a"), hyphenate: false)[{escape_typst(title)}]
]
#v(12pt)
#par(justify: false, leading: 0.58em)[
  #text(font: "Source Serif 4", size: 11.5pt, style: "italic", fill: rgb("#475569"))[{escape_typst(subtitle)}]
]
#v(24pt)
#line(length: 100%, stroke: 1.5pt + accent)
#v(16pt)
#grid(
  columns: (auto, 1fr),
  gutter: 16pt,
  text(font: "JetBrains Mono", size: 7.7pt, fill: rgb("#334155"))[COVERAGE WINDOW: #strong[{escape_typst(coverage)}]],
  align(right, text(font: "JetBrains Mono", size: 7.7pt, fill: rgb("#334155"))[FIRST SELF-PUBLISHED EDITION · {escape_typst(compiled_date)}]),
)
#v(1fr)
#text(font: "Space Grotesk", size: 14pt, weight: "bold", fill: rgb("#0f172a"))[{escape_typst(AUTHOR_NAME)}]
#v(4pt)
#text(font: "Source Serif 4", size: 9.5pt, fill: rgb("#475569"))[
  {escape_typst(SERIES_NAME)} · {escape_typst(cfg['volume_label'])} · {escape_typst(IMPRINT_NAME)}
]
#v(0.5in)
#pagebreak()

// Copyright & Colophon Page
#v(1fr)
#set par(justify: false, leading: 0.55em)
#set text(size: 8.3pt, fill: rgb("#334155"))
#strong[#text(font: "Space Grotesk", size: 9.5pt, fill: rgb("#0f172a"))[{escape_typst(title)}]]
#v(4pt)
{escape_typst(SERIES_NAME)} — {escape_typst(cfg['volume_label'])}

Copyright © 2026 {escape_typst(AUTHOR_NAME)}. All rights reserved for original text, diagrams, taxonomies, and comparative analyses.

#strong[Online Edition & Companion Materials:] #link("{escape_typst_str(online_url)}")[{breakable_url_markup(online_url)}]

#strong[Source Repository & Data Manifests:] #link("{escape_typst_str(REPO_URL)}")[{breakable_url_markup(REPO_URL)}]

#strong[Visual Evidence & Fair-Use Statement:] Embedded video game screenshots are included strictly for historical criticism, design scholarship, and comparative commentary under fair-use principles. Full capture provenance URLs are preserved in `screenshots_manifest.json` within the companion repository. All trademarks and game titles belong to their respective owners.

#strong[Commercial Financials Note:] Throughout this monograph, developer-disclosed actuals are explicitly distinguished from third-party storefront estimates and illustrative analytical models.

#line(length: 100%, stroke: 0.5pt + rgb("#cbd5e1"))
#v(4pt)
#strong[Colophon:] First self-published print & digital edition, compiled {escape_typst(compiled_date)}. Trim size 7" × 10" technical monograph (mirrored inner/outer margins). Typeset with Typst v0.15 in #emph[Source Serif 4], #emph[Space Grotesk], and #emph[JetBrains Mono]. Analytical diagrams rendered as vector SVG via Mermaid v11; mathematical equations typeset as vector SVG via MathJax. Cover artwork bespoke to the {escape_typst(SERIES_NAME)} series.
#set par(justify: true, leading: 0.62em)
#set text(size: 9.4pt, fill: rgb("#111827"))
#pagebreak()

// Preface & Research Context ("Page of Context")
#{{
  set text(size: 8.85pt)
  set par(leading: 0.54em, spacing: 0.68em)
  block(above: 0pt, below: 10pt)[
    #text(font: "JetBrains Mono", size: 7.6pt, weight: "bold", tracking: 1.5pt, fill: accent)[FRONT MATTER · CONTEXT]
    #v(4pt)
    #text(font: "Space Grotesk", size: 20pt, weight: "bold", fill: rgb("#0f172a"))[Preface & Research Context]
    #v(6pt)
    #line(length: 100%, stroke: 1.8pt + accent)
  ]

  [{abstract_typ}]

  v(8pt)
  text(font: "Space Grotesk", size: 10.5pt, weight: "bold", fill: rgb("#0f172a"))[Corpus At a Glance]
  v(4pt)
  grid(
    columns: (1fr, 1fr, 1fr),
    gutter: 6pt,
    ..((
      ("{len(parsed_chapters)}", "Chapters & Deep Dives"),
      ("{total_words:,}", "Words (~{total_words // 300:,} academic pp.)"),
      ("{meta.get('surveyed_games', '—')}", "{escape_typst_str(lbl_surveyed)}"),
      ("{meta.get('deep_dive_games', '—')}", "{escape_typst_str(lbl_deep)}"),
      ("{total_screenshots}", "Verified Game Captures"),
      ("{meta.get('unique_sources', '—')} / {total_diagrams}", "Cited Sources / Diagrams"),
    )).map(item => box(
      width: 100%,
      fill: accent-soft.lighten(25%),
      stroke: (top: 2pt + accent, rest: 0.4pt + rgb("#cbd5e1")),
      radius: 2pt,
      inset: (x: 8pt, y: 6pt),
      [
        #text(font: "JetBrains Mono", size: 12pt, weight: "bold", fill: accent.darken(12%))[#item.at(0)]
        #v(1pt)
        #text(font: "Space Grotesk", size: 7.3pt, fill: rgb("#334155"))[#item.at(1)]
      ],
    ))
  )

  v(8pt)
  text(font: "Space Grotesk", size: 10.5pt, weight: "bold", fill: rgb("#0f172a"))[How to Read This Edition]
  v(3pt)
  [
- #strong[Interactive Navigation:] Every entry in the Table of Contents, List of Analytical Diagrams, cross-chapter link, citation URL, and Back-of-Book Index entry is clickable in digital PDF readers.
- #strong[Wide Analytical Tables:] Matrices with nine or more columns (such as the Critical Compendium and Evaluation Scorecard) automatically rotate onto dedicated 10" × 7" landscape sheets with repeating headers.
- #strong[Source Grounding:] Every factual date, review score, design detail, and benchmark metric is cited inline and consolidated in the final chapter's Master Bibliography.
- #strong[Companion Web Edition:] Search the full text, inspect high-resolution screenshots with lightbox zoom, and browse interactive Mermaid diagrams online at #link("{escape_typst_str(online_url)}")[{breakable_url_markup(online_url)}];.
  ]
}}
#pagebreak()

// Table of Contents (Parts + Chapters only)
#block(above: 0pt, below: 14pt)[
  #text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.5pt, fill: accent)[FRONT MATTER]
  #v(5pt)
  #text(font: "Space Grotesk", size: 22pt, weight: "bold", fill: rgb("#0f172a"))[Table of Contents]
  #v(8pt)
  #line(length: 100%, stroke: 1.8pt + accent)
]

#{{
  set par(justify: false, leading: 0.48em)
  show outline.entry.where(level: 1): it => block(above: 10pt, below: 2.5pt)[
    #link(it.element.location())[
      #grid(
        columns: (1fr, auto),
        column-gutter: 8pt,
        align: (left + bottom, right + bottom),
        text(font: "Space Grotesk", size: 9.1pt, weight: "bold", fill: accent.darken(10%))[#it.body()],
        text(font: "JetBrains Mono", size: 8.1pt, weight: "bold", fill: accent.darken(10%))[#it.page()],
      )
    ]
  ]
  show outline.entry.where(level: 2): it => block(above: 2.2pt, below: 2.2pt, inset: (left: 12pt))[
    #link(it.element.location())[
      #grid(
        columns: (1fr, auto),
        column-gutter: 6pt,
        align: (left + bottom, right + bottom),
        [
          #text(font: "Source Serif 4", size: 8.35pt, fill: rgb("#1f2937"))[#it.body()]
          #h(3pt)
          #box(width: 1fr, repeat[#text(fill: rgb("#94a3b8"))[. ]])
        ],
        text(font: "JetBrains Mono", size: 7.8pt, fill: rgb("#334155"))[#it.page()],
      )
    ]
  ]
  outline(title: none, depth: 2, target: selector(heading.where(outlined: true)))
}}
#pagebreak()

// List of Analytical Diagrams
#block(above: 0pt, below: 14pt)[
  #text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.5pt, fill: accent)[FRONT MATTER]
  #v(5pt)
  #text(font: "Space Grotesk", size: 20pt, weight: "bold", fill: rgb("#0f172a"))[List of Analytical Diagrams]
  #v(8pt)
  #line(length: 100%, stroke: 1.6pt + accent)
]

#{{
  set par(justify: false, leading: 0.45em)
  show outline.entry: it => block(above: 2.5pt, below: 2.5pt)[
    #link(it.element.location())[
      #grid(
        columns: (1fr, auto),
        column-gutter: 6pt,
        align: (left + bottom, right + bottom),
        [
          #text(font: "Source Serif 4", size: 8.1pt, fill: rgb("#1f2937"))[#it.body()]
          #h(3pt)
          #box(width: 1fr, repeat[#text(fill: rgb("#94a3b8"))[. ]])
        ],
        text(font: "JetBrains Mono", size: 7.7pt, fill: rgb("#334155"))[#it.page()],
      )
    ]
  ]
  outline(title: none, target: figure.where(kind: "diagram"))
}}

// Main Matter — Arabic numerals starting at 1 with mirrored running headers
#set page(
  width: 7in,
  height: 10in,
  numbering: "1",
  margin: (inside: 0.85in, outside: 0.65in, top: 0.78in, bottom: 0.80in),
  header: context {{
    let pg = here().page()
    let has_open = (
      query(heading.where(level: 1)).any(h => h.location().page() == pg)
      or query(heading.where(level: 2)).any(h => h.location().page() == pg)
    )
    if has_open {{
      return none
    }}
    let disp_num = counter(page).get().first()
    let p_str = counter(page).display()
    let prev_rc = query(selector(<running-ch>).before(here()))
    let active_title = if prev_rc.len() > 0 {{ prev_rc.last().value }} else {{ short-book-title }}
    set text(font: "Space Grotesk", size: 7.6pt, fill: rgb("#64748b"))
    if calc.even(disp_num) {{
      grid(
        columns: (auto, 1fr),
        align: (left + bottom, right + bottom),
        strong(text(fill: rgb("#334155"))[#p_str]),
        text(tracking: 0.4pt)[#upper(short-book-title)],
      )
    }} else {{
      grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        text(style: "italic", size: 7.4pt, fill: rgb("#475569"))[#active_title],
        strong(text(fill: rgb("#334155"))[#p_str]),
      )
    }}
    v(-5pt)
    line(length: 100%, stroke: 0.45pt + rgb("#cbd5e1"))
  }},
  footer: context {{
    let pg = here().page()
    let has_open = (
      query(heading.where(level: 1)).any(h => h.location().page() == pg)
      or query(heading.where(level: 2)).any(h => h.location().page() == pg)
    )
    if has_open {{
      align(center, text(font: "Space Grotesk", size: 8pt, fill: rgb("#475569"), counter(page).display()))
    }} else {{
      none
    }}
  }},
)
#counter(page).update(1)
"""

    body_parts: list[str] = [preamble]

    for p_idx, part in enumerate(meta.get("parts", []), 1):
        ptitle = part["title"]
        p_chapters = part.get("chapters", [])
        # Part Opener page
        mini_toc = "\n".join(
            f'    #text(font: "JetBrains Mono", size: 7.8pt, fill: accent)[{i:02d}] #h(6pt) '
            f'#link(<{_chapter_label(c["file"])}>)[#text(font: "Source Serif 4", size: 9.2pt, fill: rgb("#334155"))[{escape_typst(c["title"])}]] \\'
            for i, c in enumerate(p_chapters, 1)
        )
        body_parts.append(f"""
#pagebreak(weak: true)
#v(1.6in)
#text(font: "JetBrains Mono", size: 8.6pt, weight: "bold", tracking: 2pt, fill: accent)[PART {p_idx} OF {len(meta.get('parts', []))}]
#v(8pt)
#line(length: 1.5in, stroke: 3pt + accent)
#v(12pt)
#heading(level: 1, outlined: true, bookmarked: true)[{escape_typst(ptitle)}]
#v(24pt)
#block(width: 100%, inset: (left: 12pt), stroke: (left: 1.5pt + rgb("#cbd5e1")))[
  #set par(justify: false, leading: 0.65em)
  #text(font: "Space Grotesk", size: 7.6pt, weight: "bold", tracking: 1.2pt, fill: rgb("#64748b"))[IN THIS PART]
  #v(6pt)
{mini_toc}
]
""")

        for ch_meta in p_chapters:
            fn = ch_meta["file"]
            parsed = ch_by_file[fn]
            kicker, main_ch_title = split_chapter_kicker(ch_meta["title"])
            short_ch = shorten_chapter_title(main_ch_title, 56)
            wc = parsed["word_count"]
            rm = max(1, round(wc / 230))
            lbl = _chapter_label(fn)

            seen_in_section: set[str] = set()
            kicker_line = (
                f'#text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.4pt, fill: accent)[{escape_typst(kicker)}]\n#v(4pt)'
                if kicker
                else ""
            )
            ch_outlined = "false" if (len(p_chapters) == 1 and ch_meta["title"].strip() == ptitle.strip()) else "true"
            heading_override = (
                f'  #show heading.where(level: 2): _ => block(above: 0pt, below: 0pt)[\n'
                f'    #set par(justify: false, leading: 0.45em)\n'
                f'    #text(font: "Space Grotesk", size: 17.5pt, weight: "bold", fill: rgb("#0f172a"))[{escape_typst(main_ch_title)}]\n'
                f'  ]\n'
                if kicker
                else ""
            )
            body_parts.append(f"""
#pagebreak(weak: true)
#block(above: 0pt, below: 14pt)[
  {kicker_line}
{heading_override}  #heading(level: 2, outlined: {ch_outlined}, bookmarked: true)[{escape_typst(ch_meta['title'])}] <{lbl}>
  #metadata("{escape_typst_str(short_ch)}")<running-ch>
  #v(3pt)
  #text(font: "JetBrains Mono", size: 7.3pt, fill: rgb("#64748b"))[{wc:,} words · ~{rm} min read]
  #v(7pt)
  #line(length: 100%, stroke: 1.4pt + accent)
]
""")
            # Tag case study subject on chapter opening as primary
            ch_hits = find_index_hits(
                ch_meta["title"], index_entries, fn, seen_in_section, is_heading=True
            )
            if ch_hits:
                body_parts.append("".join(_emit_idx_meta(t, p) for t, p in ch_hits))

            block_chunks = _render_blocks(
                parsed["blocks"],
                chapter_file=fn,
                chapter_map=chapter_map,
                screenshots_pdf_dir=screenshots_pdf_dir,
                mermaid_dir=mermaid_dir,
                math_dir=math_dir,
                math_metrics=math_metrics,
                book_dir=book_dir,
                index_entries=index_entries,
                seen_in_section=seen_in_section,
            )
            body_parts.extend(block_chunks)

    # Back-of-Book 2-Column Alphabetical Index
    body_parts.append("""
#pagebreak(weak: true)
#v(0.5in)
#text(font: "JetBrains Mono", size: 7.8pt, weight: "bold", tracking: 1.5pt, fill: accent)[BACK MATTER]
#v(4pt)
#heading(level: 1, outlined: true, bookmarked: true)[Index]
#metadata("Index")<running-ch>
#v(6pt)
#line(length: 100%, stroke: 1.6pt + accent)
#v(6pt)
#text(font: "Source Serif 4", size: 8.1pt, style: "italic", fill: rgb("#475569"))[
  Page numbers refer to the Arabic-numbered body pages of this edition. #strong[Bold] numbers indicate primary case-study or defining coverage. All page numbers are clickable in digital PDF readers.
]
#v(10pt)

#context {
  let raw_hits = query(<book-idx>)
  // term -> dict of page_num (str key) -> (p, primary, loc)
  let by_term = (:)
  for el in raw_hits {
    let info = el.value
    let term = info.term
    let prim = info.primary
    let loc = el.location()
    let pnum = counter(page).at(loc).first()
    let pkey = str(pnum)
    if term not in by_term {
      by_term.insert(term, (:))
    }
    let pmap = by_term.at(term)
    if pkey not in pmap {
      pmap.insert(pkey, (p: pnum, primary: prim, loc: loc))
    } else if prim and not pmap.at(pkey).primary {
      pmap.insert(pkey, (p: pnum, primary: true, loc: loc))
    }
    by_term.insert(term, pmap)
  }

  let sort_key = t => {
    let k = lower(t)
    if k.starts-with("the ") and k.len() > 6 { k = k.slice(4) }
    else if k.starts-with("a ") and k.len() > 4 { k = k.slice(2) }
    else if k.starts-with("an ") and k.len() > 5 { k = k.slice(3) }
    k
  }

  let sorted_terms = by_term.keys().sorted(key: sort_key)

  // Pre-group into (letter, terms) pairs in pure Typst before entering columns()
  let groups = ()
  for term in sorted_terms {
    let sk = sort_key(term)
    let first_ch = if sk.len() > 0 { upper(sk.first()) } else { "#" }
    let letter = if first_ch >= "A" and first_ch <= "Z" { first_ch } else { "0–9" }
    if groups.len() == 0 or groups.last().letter != letter {
      groups.push((letter: letter, terms: (term,)))
    } else {
      let last_g = groups.last()
      groups.at(groups.len() - 1) = (letter: last_g.letter, terms: last_g.terms + (term,))
    }
  }

  columns(2, gutter: 18pt)[
    #set par(justify: false, leading: 0.42em, hanging-indent: 10pt)
    #set text(font: "Source Serif 4", size: 7.7pt, fill: rgb("#1e293b"))
    #for grp in groups {
      block(above: 9pt, below: 3pt, sticky: true)[
        #text(font: "Space Grotesk", size: 9.5pt, weight: "bold", fill: accent)[#grp.letter]
        #v(-3pt)
        #line(length: 100%, stroke: 0.5pt + rgb("#cbd5e1"))
      ]
      for term in grp.terms {
        let pmap = by_term.at(term)
        let recs = pmap.values().sorted(key: r => r.p)
        let runs = ()
        for r in recs {
          if runs.len() > 0 {
            let prev = runs.last()
            if r.p == prev.end + 1 and r.primary == prev.primary {
              runs.at(runs.len() - 1) = (start: prev.start, end: r.p, primary: prev.primary, loc: prev.loc)
              continue
            }
          }
          runs.push((start: r.p, end: r.p, primary: r.primary, loc: r.loc))
        }
        let formatted_pages = runs.map(run => {
          let lbl = if run.start == run.end { str(run.start) } else { str(run.start) + "–" + str(run.end) }
          let linked = link(run.loc)[#lbl]
          if run.primary { strong(linked) } else { linked }
        })
        block(above: 0.8pt, below: 1.4pt)[#term, #formatted_pages.join(", ")]
      }
    }
  ]
}
""")

    main_heading_rules = """
#show heading.where(level: 1): it => {
  set text(font: "Space Grotesk", size: 22pt, weight: "bold", fill: rgb("#0f172a"), hyphenate: false)
  set par(justify: false, leading: 0.48em)
  block(above: 0pt, below: 0pt)[#it.body]
}
#show heading.where(level: 2): it => {
  set text(font: "Space Grotesk", size: 17pt, weight: "bold", fill: rgb("#0f172a"), hyphenate: false)
  set par(justify: false, leading: 0.48em)
  block(above: 0pt, below: 0pt)[#it.body]
}
"""
    marker = "// Figure captions"
    full_typ = "\n".join(body_parts).replace(marker, main_heading_rules + "\n" + marker, 1)

    out_path = book_dir / "book.typ"
    out_path.write_text(full_typ, encoding="utf-8")
    return out_path
