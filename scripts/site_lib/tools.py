"""Builders for interactive tool pages backed by scripts/site_templates/."""

from __future__ import annotations

import json
from pathlib import Path

from tracks_loader import load_game_bundles, load_tracks_data

from .layout import TEMPLATES_DIR, build_sidebar_context, render_page
from .seo import SITE_BASE_URL, build_webapp_ld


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
    sc_ld = build_webapp_ld(
        title=sc_title,
        description=sc_desc,
        url=sc_url,
        book_title=meta["title"],
        book_url=topic_url,
        lastmod=lastmod,
    )
    body_html = (TEMPLATES_DIR / "scorecard.html").read_text(encoding="utf-8")
    sidebar = build_sidebar_context(
        meta,
        "__scorecard__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = render_page(
        "tool_page.html",
        title=sc_title,
        rel_root="../",
        tool_body_html=body_html,
        description=sc_desc,
        canonical_url=sc_url,
        og_type="website",
        json_ld=sc_ld,
        layout_class="no-toc",
        sidebar=sidebar,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./scorecard.html",
        topic_slug=slug,
    )
    (t_out / "scorecard.html").write_text(out_html, encoding="utf-8")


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
    ta_ld = build_webapp_ld(
        title=ta_title,
        description=ta_desc,
        url=ta_url,
        book_title=meta["title"],
        book_url=topic_url,
        lastmod=lastmod,
    )
    tracks_dir = td / "tracks"
    if tracks_dir.is_dir():
        tracks_payload = load_tracks_data(tracks_dir)
        raw_json = json.dumps(tracks_payload, ensure_ascii=False)
    else:
        raw_json = (td / "tracks_data.json").read_text(encoding="utf-8")
        tracks_payload = json.loads(raw_json)
    all_t = tracks_payload.get("tracks", [])
    n_tot = len(all_t)
    n_bp = sum(1 for x in all_t if x.get("game_slug") == "ideal_blueprint")
    n_real = n_tot - n_bp
    n_games = len({x.get("game_slug") for x in all_t if x.get("game_slug") != "ideal_blueprint"})
    summary_copy = (
        f"{n_tot} entries ({n_real} historical &amp; modern track layouts across "
        f"{n_games} games/collections, 1974–2026, plus {n_bp} Ideal Track Blueprints)"
    )
    # Escape closing script tags safely while keeping raw valid JSON
    safe_json = raw_json.replace("</", "<\\/")
    json_tag = f'<script id="tracks-atlas-data" type="application/json">\n{safe_json}\n</script>'
    template = (TEMPLATES_DIR / "tracks_atlas.html").read_text(encoding="utf-8")
    body_html = template.replace("__TRACKS_JSON_TAG__", json_tag).replace(
        "__TRACKS_SUMMARY_COPY__", summary_copy
    )
    sidebar = build_sidebar_context(
        meta,
        "__tracks_atlas__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = render_page(
        "tool_page.html",
        title=ta_title,
        rel_root="../",
        tool_body_html=body_html,
        description=ta_desc,
        canonical_url=ta_url,
        og_type="website",
        json_ld=ta_ld,
        layout_class="no-toc",
        sidebar=sidebar,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./tracks.html",
        topic_slug=slug,
        tool_label="Track Atlas",
    )
    (t_out / "tracks.html").write_text(out_html, encoding="utf-8")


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
    te_ld = build_webapp_ld(
        title=te_title,
        description=te_desc,
        url=te_url,
        book_title=meta["title"],
        book_url=topic_url,
        lastmod=lastmod,
    )
    tracks_dir = td / "tracks"
    bundles = load_game_bundles(tracks_dir)
    payload = {
        "gameOrder": list(bundles.keys()),
        "bundles": bundles,
    }
    raw_json = json.dumps(payload, ensure_ascii=False)
    safe_json = raw_json.replace("</", "<\\/")
    json_tag = f'<script id="track-editor-data" type="application/json">\n{safe_json}\n</script>'
    template = (TEMPLATES_DIR / "track_editor.html").read_text(encoding="utf-8")
    body_html = template.replace("__TRACK_EDITOR_JSON_TAG__", json_tag)
    sidebar = build_sidebar_context(
        meta,
        "__track_editor__",
        "./",
        has_publishing_playbook=has_publishing_playbook,
        book_downloads=book_downloads,
    )
    out_html = render_page(
        "tool_page.html",
        title=te_title,
        rel_root="../",
        tool_body_html=body_html,
        description=te_desc,
        canonical_url=te_url,
        og_type="website",
        json_ld=te_ld,
        layout_class="no-toc",
        sidebar=sidebar,
        search_index_rel="./search-index.json",
        site_base_rel="./",
        scorecard_href="./tracks.html",
        topic_slug=slug,
        tool_label="Track Atlas",
    )
    (t_out / "track-editor.html").write_text(out_html, encoding="utf-8")
