"""SEO metadata, GA4 snippet, JSON-LD builders, description extraction, and git lastmod helpers."""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SITE_BASE_URL = "https://bramp.net/game-design-research/"
SITE_NAME = "Video Game Design Research"
AUTHOR_NAME = "Andrew Brampton"
W3C_DATETIME_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2}))?$"
)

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

_FENCE_START_RE = re.compile(r"^```(\S*)\s*$")
_ATX_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_HR_RE = re.compile(r"^([-*_])(?:\s*\1){2,}\s*$")
_UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
_OL_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
_IMG_ONLY_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")
_CAPTION_ONLY_RE = re.compile(r"^\*(?!\*)(.+?)(?<!\*)\*\s*$")
_CITATION_PAREN_RE = re.compile(
    r"\s*\((?:[^()\[\]]*\[[^\]]+\]\(https?://(?:[^()]|\([^()]*\))+\)[^()\[\]]*(?:[;,]\s*)?)+\)"
)
_MD_LINK_NESTED_RE = re.compile(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))+\)")
_THESIS_PREFIX_RE = re.compile(
    r"^(?:Executive\s+Thesis|Core\s+Thesis|Thesis\s+Statement|Thesis\s+Position|Thesis|Instrument\s+Purpose)\s*[:.]\s*",
    re.IGNORECASE,
)
_SKIP_DESC_PREFIX_RE = re.compile(
    r"^(?:\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]|"
    r"Verified\s+YouTube\s+References|"
    r"Re-?read\s+(?:primary\s+)?corpus|"
    r"Primary\s+(?:source\s+)?corpus|"
    r"Disclaimer\b|"
    r"Cross-?Reference\s*(?:&|and)\s*Scope|"
    r"Edition\s+Note\b|"
    r"Version\s*(?:&|and)\s*Geography\s+Clarification)",
    re.IGNORECASE,
)


def _strip_nav_bars(text: str) -> str:
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].startswith("[← Topic Index]")):
        lines.pop(0)
    while lines and (
        not lines[-1].strip() or lines[-1].startswith("[← Topic Index]") or lines[-1].strip() == "---"
    ):
        lines.pop()
    return "\n".join(lines).strip() + "\n"


def _md_to_clean_prose(text: str) -> str:
    s = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
    s = _MD_LINK_NESTED_RE.sub(r"\1", s)
    s = re.sub(r"<https?://[^>]+>", "", s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = s.replace(r"\$", "$")
    s = re.sub(r"\s*\(\s*\)", "", s)
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def _truncate_description(text: str, max_len: int = 160) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
    if not cleaned:
        return ""
    if len(cleaned) <= max_len:
        return cleaned
    # Prefer a complete first sentence (skipping common abbreviations like "vs.") within 180 chars.
    for m in re.finditer(r"[.!?](?:\s|$)", cleaned):
        end = m.end()
        if end < 55:
            continue
        if end > 181:
            break
        cand = cleaned[:end].strip()
        if re.search(r"\b(?:vs|e\.g|i\.e|etc|Mr|Mrs|Ms|Dr|St|No|Ch|Fig|Ep)\.$", cand, re.IGNORECASE):
            continue
        if cand.count("(") == cand.count(")"):
            return cand
    cut = cleaned[: max_len - 1].rsplit(" ", 1)[0].rstrip(",;:-–—(")
    return f"{cut}…"


def extract_chapter_description(raw_md: str, fallback: str) -> str:
    """Extract a concise plain-text description from the opening thesis or prose paragraph."""
    lines = _strip_nav_bars(raw_md).splitlines()
    in_fence = False
    skip_quote_block = False
    para_lines: list[str] = []

    def _flush_candidate() -> str | None:
        if not para_lines:
            return None
        raw_joined = " ".join(para_lines)
        para_lines.clear()
        if raw_joined.count("](http") >= 4 and len(raw_joined.split()) < 160:
            return None
        if re.match(r"^(?:\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\])", raw_joined.strip(), re.IGNORECASE):
            return None
        joined = _CITATION_PAREN_RE.sub("", raw_joined)
        plain = _md_to_clean_prose(joined)
        if _SKIP_DESC_PREFIX_RE.match(plain):
            return None
        plain = _THESIS_PREFIX_RE.sub("", plain).strip()
        if len(plain) >= 55:
            return _truncate_description(plain)
        return None

    for line in lines:
        st = line.strip()
        if _FENCE_START_RE.match(st):
            cand = _flush_candidate()
            if cand:
                return cand
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not st:
            skip_quote_block = False
            cand = _flush_candidate()
            if cand:
                return cand
            continue
        if st.startswith(">"):
            inner = st.lstrip(">").strip()
            if not para_lines and re.match(r"^\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", inner, re.IGNORECASE):
                skip_quote_block = True
                continue
            if skip_quote_block:
                continue
            if inner:
                para_lines.append(inner)
            continue
        skip_quote_block = False
        if (
            _ATX_HEADING_RE.match(st)
            or _HR_RE.match(st)
            or _IMG_ONLY_RE.match(st)
            or st.startswith("|")
            or st.startswith("$$")
            or _UL_RE.match(st)
            or _OL_RE.match(st)
        ):
            cand = _flush_candidate()
            if cand:
                return cand
            continue
        if not para_lines and _CAPTION_ONLY_RE.match(st):
            continue
        para_lines.append(st)

    cand = _flush_candidate()
    if cand:
        return cand
    return _truncate_description(fallback)


def load_git_lastmods(repo_root: Path) -> dict[str, datetime]:
    """Return latest git committer timestamp per repo-relative POSIX path."""
    try:
        res = subprocess.run(
            ["git", "-c", "core.quotepath=false", "log", "--format=%x1e%cI", "--name-only"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"WARNING: unable to read git history for sitemap lastmod ({exc})", file=sys.stderr)
        return {}
    lastmods: dict[str, datetime] = {}
    for block in res.stdout.split("\x1e"):
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        try:
            ts = datetime.fromisoformat(lines[0].strip())
        except ValueError:
            continue
        for line in lines[1:]:
            rel = line.strip()
            if rel and rel not in lastmods:
                lastmods[rel] = ts
    return lastmods


def max_lastmod(
    paths: list[Path],
    git_lastmods: dict[str, datetime],
    repo_root: Path,
) -> str | None:
    """Return the latest ISO-8601 timestamp across the given paths, if present in git history."""
    root_resolved = repo_root.resolve()
    dates: list[datetime] = []
    for p in paths:
        try:
            rel = p.resolve().relative_to(root_resolved).as_posix()
        except ValueError:
            continue
        dt = git_lastmods.get(rel)
        if dt is not None:
            dates.append(dt)
    if not dates:
        return None
    return max(dates).isoformat()


def render_seo_head_tags(
    *,
    title: str,
    description: str = "",
    canonical_url: str = "",
    og_type: str = "website",
    json_ld: dict | None = None,
    site_name: str = SITE_NAME,
) -> str:
    """Render meta description, canonical, Open Graph, Twitter Card, and JSON-LD tags."""
    seo_head_lines: list[str] = []
    esc_title = html.escape(title, quote=True)
    esc_site_name = html.escape(site_name, quote=True)
    if description:
        esc_desc = html.escape(description, quote=True)
        seo_head_lines.append(f'  <meta name="description" content="{esc_desc}">')
    if canonical_url:
        esc_url = html.escape(canonical_url, quote=True)
        seo_head_lines.append(f'  <link rel="canonical" href="{esc_url}">')
    seo_head_lines.append(f'  <meta property="og:type" content="{html.escape(og_type, quote=True)}">')
    seo_head_lines.append(f'  <meta property="og:site_name" content="{esc_site_name}">')
    seo_head_lines.append(f'  <meta property="og:title" content="{esc_title}">')
    if description:
        seo_head_lines.append(f'  <meta property="og:description" content="{html.escape(description, quote=True)}">')
    if canonical_url:
        seo_head_lines.append(f'  <meta property="og:url" content="{html.escape(canonical_url, quote=True)}">')
    seo_head_lines.append('  <meta name="twitter:card" content="summary">')
    seo_head_lines.append(f'  <meta name="twitter:title" content="{esc_title}">')
    if description:
        seo_head_lines.append(f'  <meta name="twitter:description" content="{html.escape(description, quote=True)}">')
    if json_ld is not None:
        json_ld_str = json.dumps(json_ld, indent=2, ensure_ascii=False).replace("</", r"<\/")
        seo_head_lines.append(f'  <script type="application/ld+json">\n{json_ld_str}\n  </script>')
    return "\n".join(seo_head_lines)


def build_website_ld(
    *,
    description: str,
    books: list[dict[str, str]],
    lastmod: str | None = None,
    name: str = SITE_NAME,
    url: str = SITE_BASE_URL,
    author: str = AUTHOR_NAME,
) -> dict:
    """Build schema.org WebSite JSON-LD for the catalog root page."""
    ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": name,
        "url": url,
        "description": description,
        "author": {"@type": "Person", "name": author},
        "hasPart": [{"@type": "Book", "name": b["name"], "url": b["url"]} for b in books],
    }
    if lastmod:
        ld["dateModified"] = lastmod
    return ld


def build_book_ld(
    *,
    title: str,
    description: str,
    url: str,
    compiled_date: str | None = None,
    lastmod: str | None = None,
    image_url: str | None = None,
    author: str = AUTHOR_NAME,
    site_name: str = SITE_NAME,
    site_url: str = SITE_BASE_URL,
) -> dict:
    """Build schema.org Book JSON-LD for a topic landing page."""
    ld: dict = {
        "@context": "https://schema.org",
        "@type": "Book",
        "name": title,
        "description": description,
        "url": url,
        "author": {"@type": "Person", "name": author},
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": site_name, "url": site_url},
    }
    if compiled_date:
        ld["datePublished"] = compiled_date
    if lastmod:
        ld["dateModified"] = lastmod
    if image_url:
        ld["image"] = image_url
    return ld


def build_article_ld(
    *,
    title: str,
    description: str,
    url: str,
    word_count: int,
    section: str,
    book_title: str,
    book_url: str,
    lastmod: str | None = None,
    author: str = AUTHOR_NAME,
) -> dict:
    """Build schema.org Article JSON-LD for a chapter page."""
    ld: dict = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": description,
        "url": url,
        "author": {"@type": "Person", "name": author},
        "inLanguage": "en",
        "wordCount": word_count,
        "articleSection": section,
        "isPartOf": {
            "@type": "Book",
            "name": book_title,
            "url": book_url,
        },
    }
    if lastmod:
        ld["dateModified"] = lastmod
    return ld


def build_webapp_ld(
    *,
    title: str,
    description: str,
    url: str,
    book_title: str,
    book_url: str,
    lastmod: str | None = None,
    author: str = AUTHOR_NAME,
) -> dict:
    """Build schema.org WebApplication JSON-LD for an interactive tool page."""
    ld: dict = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": title,
        "description": description,
        "url": url,
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "Any",
        "author": {"@type": "Person", "name": author},
        "isPartOf": {
            "@type": "Book",
            "name": book_title,
            "url": book_url,
        },
    }
    if lastmod:
        ld["dateModified"] = lastmod
    return ld
