"""Shared HTML shell, sidebar, table of contents, and UI icon constants."""

from __future__ import annotations

import html
from pathlib import Path

from .seo import GA4_HEAD_SNIPPET, render_seo_head_tags

REPO_URL = "https://github.com/bramp/game-design-research"
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "site_templates"

SVG_MENU = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/></svg>'
SVG_BRAND = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="4"/><line x1="6" y1="12" x2="10" y2="12"/><line x1="8" y1="10" x2="8" y2="14"/><circle cx="15" cy="11" r="1" fill="currentColor"/><circle cx="18" cy="13" r="1" fill="currentColor"/></svg>'
SVG_SCORE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V10"/><path d="M18 20V4"/><path d="M6 20v-6"/></svg>'
SVG_SEARCH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.2" y2="16.2"/></svg>'
SVG_MOON = '<svg class="icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SVG_SUN = '<svg class="icon-sun" style="display:none" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><line x1="12" y1="2" x2="12" y2="4"/><line x1="12" y1="20" x2="12" y2="22"/><line x1="4.9" y1="4.9" x2="6.3" y2="6.3"/><line x1="17.7" y1="17.7" x2="19.1" y2="19.1"/><line x1="2" y1="12" x2="4" y2="12"/><line x1="20" y1="12" x2="22" y2="12"/><line x1="4.9" y1="19.1" x2="6.3" y2="17.7"/><line x1="17.7" y1="6.3" x2="19.1" y2="4.9"/></svg>'
SVG_GH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.26c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49 0-.24-.01-.88-.01-1.72-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06.89 1.57 2.34 1.12 2.91.85.09-.66.35-1.12.63-1.38-2.22-.26-4.56-1.14-4.56-5.08 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.3 9.3 0 0 1 12 6.84c.85 0 1.71.12 2.51.35 1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.64 1.03 2.76 0 3.95-2.34 4.82-4.57 5.07.36.32.68.94.68 1.9 0 1.37-.01 2.47-.01 2.81 0 .27.18.6.69.49A10.27 10.27 0 0 0 22 12.26C22 6.58 17.52 2 12 2z"/></svg>'

THEME_INIT_SCRIPT = "<script>(function(){try{var s=localStorage.getItem('gdr-theme');var t=(s==='dark'||s==='light')?s:(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"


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

    seo_head_block = render_seo_head_tags(
        title=title,
        description=description,
        canonical_url=canonical_url,
        og_type=og_type,
        json_ld=json_ld,
    )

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


def build_toc(toc_entries: list[tuple[int, str, str]]) -> str:
    if not toc_entries:
        return ""
    items = [
        f'<li><a class="lvl-{lvl}" href="#{sid}">{html.escape(lbl)}</a></li>'
        for lvl, sid, lbl in toc_entries
    ]
    return f'<nav class="toc-col" aria-label="On this page"><div class="toc-title">On this page</div><ul class="toc-list">{"".join(items)}</ul></nav>'
