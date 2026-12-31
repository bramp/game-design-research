"""Jinja2 template environment, sidebar context builder, and shared page renderer."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from .seo import (
    GA4_CONTENT_GROUP,
    GA4_MEASUREMENT_ID,
    SITE_NAME,
    serialize_json_ld,
)

REPO_URL = "https://github.com/bramp/game-design-research"
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "site_templates"


@lru_cache(maxsize=1)
def get_jinja_env() -> Environment:
    """Return a cached, autoescaped Jinja2 environment rooted at scripts/site_templates/."""
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
        undefined=StrictUndefined,
    )
    env.globals.update(
        repo_url=REPO_URL,
        site_name=SITE_NAME,
        ga4_measurement_id=GA4_MEASUREMENT_ID,
        ga4_content_group=GA4_CONTENT_GROUP,
    )
    return env


def build_sidebar_context(
    meta: dict,
    active_file: str | None,
    rel_to_topic: str,
    *,
    has_publishing_playbook: bool = False,
    book_downloads: dict | None = None,
) -> dict[str, Any]:
    """Build structured context consumed by scripts/site_templates/_sidebar.html."""
    parts: list[dict[str, Any]] = []
    ch_num = 0
    for part in meta["parts"]:
        has_active = any(ch["file"] == active_file for ch in part["chapters"])
        chapters: list[dict[str, Any]] = []
        for ch in part["chapters"]:
            ch_num += 1
            chapters.append(
                {
                    "num": ch_num,
                    "stem": Path(ch["file"]).stem,
                    "title": ch["title"],
                    "is_active": ch["file"] == active_file,
                }
            )
        parts.append(
            {
                "title": part["title"],
                "is_open": has_active or active_file is None,
                "chapters": chapters,
            }
        )
    return {
        "title": meta["title"],
        "slug": meta.get("slug", ""),
        "category": meta.get("category", "genre"),
        "rel_to_topic": rel_to_topic,
        "active_file": active_file,
        "has_publishing_playbook": has_publishing_playbook,
        "book_downloads": book_downloads or {},
        "parts": parts,
    }


def render_page(
    template_name: str,
    *,
    title: str,
    rel_root: str,
    description: str = "",
    canonical_url: str = "",
    og_type: str = "website",
    json_ld: dict | None = None,
    layout_class: str = "",
    sidebar: dict[str, Any] | None = None,
    toc_entries: list[tuple[int, str, str]] = (),
    search_index_rel: str = "",
    site_base_rel: str = "./",
    scorecard_href: str = "",
    topic_slug: str = "catalog",
    tool_label: str = "Scorecard",
    needs_mermaid: bool = False,
    needs_math: bool = False,
    markdown_href: str = "",
    **extra: Any,
) -> str:
    """Render a Jinja2 page template extending base.html."""
    template = get_jinja_env().get_template(template_name)
    rendered = template.render(
        title=title,
        rel_root=rel_root,
        description=description,
        canonical_url=canonical_url,
        og_type=og_type,
        json_ld_str=serialize_json_ld(json_ld),
        layout_class=layout_class,
        sidebar=sidebar,
        toc_entries=toc_entries,
        search_index_rel=search_index_rel,
        site_base_rel=site_base_rel,
        scorecard_href=scorecard_href,
        topic_slug=topic_slug,
        tool_label=tool_label,
        needs_mermaid=needs_mermaid,
        needs_math=needs_math,
        markdown_href=markdown_href,
        **extra,
    )
    return rendered.rstrip("\n") + "\n"
