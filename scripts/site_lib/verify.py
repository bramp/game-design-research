"""Static-site verification for links, assets, analytics, SEO tags, JSON-LD, and sitemap.xml."""

from __future__ import annotations

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

from .seo import GA4_CONTENT_GROUP, GA4_MEASUREMENT_ID, SITE_BASE_URL, W3C_DATETIME_RE
from .sitemap import SITEMAP_NS, canonical_page_url


def verify_site(out_dir: Path, repo_root: Path) -> int:
    """Verify generated HTML pages and sitemap.xml in out_dir."""
    html_files = sorted(out_dir.rglob("*.html"))
    if not html_files:
        print("ERROR: no HTML files found in", out_dir, file=sys.stderr)
        return 1
    errs: list[str] = []
    attr_re = re.compile(r'(?<![\w-])(?:href|src)="([^"]+)"')
    tag_re = re.compile(r"<([a-zA-Z][\w:-]*)\b([^>]*)>")
    copy_md_re = re.compile(r'data-copy-md="([^"]+)"')
    img_tag_re = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
    code_strip_re = re.compile(r"<pre class=\"code-block\">.*?</pre>|<code>.*?</code>", re.DOTALL)
    attr_strip_re = re.compile(r'data-mermaid-src="[^"]*"')
    json_ld_re = re.compile(
        r'<script type="application/ld\+json">\s*(.*?)\s*</script>',
        re.DOTALL,
    )
    meta_desc_re = re.compile(r'<meta name="description" content="([^"]+)">')

    for hf in html_files:
        rel = hf.relative_to(out_dir)
        text = hf.read_text(encoding="utf-8")
        if "\x00" in text:
            errs.append(f"{rel}: contains unresolved placeholder NUL token")
        for tag_m in tag_re.finditer(text):
            tag_attrs = tag_m.group(2)
            has_md_mime = 'type="text/markdown"' in tag_attrs
            for m in attr_re.finditer(tag_attrs):
                val = html.unescape(m.group(1)).strip()
                if not val or val.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:")):
                    continue
                path_part = unquote(val.split("#", 1)[0].split("?", 1)[0])
                if not path_part:
                    continue
                target = (hf.parent / path_part).resolve()
                if path_part.endswith(".md"):
                    expected_md = (hf.parent / f"{hf.stem}.md").resolve()
                    if not (has_md_mime and target == expected_md):
                        errs.append(f"{rel}: unexpected internal .md link -> {val}")
                if not target.exists():
                    errs.append(f"{rel}: broken local asset/link -> {val}")
        for cm in copy_md_re.finditer(text):
            val = html.unescape(cm.group(1)).strip()
            path_part = unquote(val.split("#", 1)[0].split("?", 1)[0])
            target = (hf.parent / path_part).resolve()
            if not path_part.endswith(".md"):
                errs.append(f"{rel}: data-copy-md does not point to a .md file -> {val}")
            elif not target.exists():
                errs.append(f"{rel}: broken data-copy-md target -> {val}")
        for im_tag in img_tag_re.findall(text):
            if 'fetchpriority="high"' in im_tag and 'loading="lazy"' in im_tag:
                errs.append(f"{rel}: LCP image combines fetchpriority='high' with loading='lazy'")
        needs_md_mirror = False
        if len(rel.parts) == 3 and rel.parts[1] == "chapters":
            needs_md_mirror = True
            if 'class="chapter-hero"' not in text:
                errs.append(f"{rel}: missing chapter-hero header")
            if 'fetchpriority="high"' not in text:
                errs.append(f"{rel}: missing fetchpriority='high' hero image")
        elif len(rel.parts) == 2 and rel.name == "index.html":
            needs_md_mirror = True
            if 'class="topic-hero"' not in text:
                errs.append(f"{rel}: missing topic-hero banner")
            if 'class="chapter-card-media"' not in text:
                errs.append(f"{rel}: missing illustrated chapter-card-media")
        elif len(rel.parts) == 1 and rel.name == "index.html":
            needs_md_mirror = True
        if needs_md_mirror:
            alt_tag = f'<link rel="alternate" type="text/markdown" href="{html.escape(hf.stem + ".md", quote=True)}">'
            if alt_tag not in text:
                errs.append(f"{rel}: missing alternate text/markdown link for {hf.stem}.md")
            md_sibling = hf.parent / f"{hf.stem}.md"
            if not md_sibling.is_file() or md_sibling.stat().st_size == 0:
                errs.append(f"{rel}: missing or empty sibling Markdown mirror {md_sibling.name}")
        if f"googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}" not in text:
            errs.append(f"{rel}: missing GA4 gtag.js snippet ({GA4_MEASUREMENT_ID})")
        if f"gtag('config', '{GA4_MEASUREMENT_ID}', {{ content_group: '{GA4_CONTENT_GROUP}' }})" not in text:
            errs.append(f"{rel}: missing GA4 config call for {GA4_MEASUREMENT_ID} ({GA4_CONTENT_GROUP})")
        expected_url = canonical_page_url(rel)
        if not meta_desc_re.search(text):
            errs.append(f"{rel}: missing or empty meta description")
        if f'<link rel="canonical" href="{html.escape(expected_url, quote=True)}">' not in text:
            errs.append(f"{rel}: missing canonical link for {expected_url}")
        for prop in ("og:type", "og:site_name", "og:title", "og:description", "og:url"):
            if f'property="{prop}"' not in text:
                errs.append(f"{rel}: missing {prop} meta tag")
        if f'<meta property="og:url" content="{html.escape(expected_url, quote=True)}">' not in text:
            errs.append(f"{rel}: og:url does not match canonical {expected_url}")
        for name in ("twitter:card", "twitter:title", "twitter:description"):
            if f'name="{name}"' not in text:
                errs.append(f"{rel}: missing {name} meta tag")
        ld_match = json_ld_re.search(text)
        if not ld_match:
            errs.append(f"{rel}: missing JSON-LD script block")
        else:
            ld_raw = ld_match.group(1)
            if "</" in ld_raw:
                errs.append(f"{rel}: JSON-LD contains unescaped '</'")
            try:
                ld_obj = json.loads(ld_raw)
            except json.JSONDecodeError as exc:
                errs.append(f"{rel}: invalid JSON-LD ({exc})")
            else:
                if not isinstance(ld_obj, dict) or not ld_obj.get("@context") or not ld_obj.get("@type"):
                    errs.append(f"{rel}: JSON-LD missing @context or @type")
        body_no_code = code_strip_re.sub("", attr_strip_re.sub("", text))
        if r"\$" in body_no_code:
            idx = body_no_code.index(r"\$")
            ctx = body_no_code[max(0, idx - 16) : idx + 20]
            errs.append(f"{rel}: raw '\\$' visible outside code -> {ctx!r}")

    sitemap_path = out_dir / "sitemap.xml"
    if not sitemap_path.is_file():
        errs.append("sitemap.xml: missing generated sitemap.xml")
    else:
        try:
            sm_root = ET.parse(sitemap_path).getroot()
        except ET.ParseError as exc:
            errs.append(f"sitemap.xml: invalid XML ({exc})")
        else:
            if sm_root.tag != f"{{{SITEMAP_NS}}}urlset":
                errs.append(f"sitemap.xml: expected root tag <urlset>, got {sm_root.tag!r}")
            url_els = sm_root.findall(f"{{{SITEMAP_NS}}}url")
            found_urls = [
                el.text.strip()
                for url_el in url_els
                if (el := url_el.find(f"{{{SITEMAP_NS}}}loc")) is not None and el.text
            ]
            if len(found_urls) != len(set(found_urls)):
                errs.append("sitemap.xml: contains duplicate <loc> entries")
            if SITE_BASE_URL not in found_urls:
                errs.append(f"sitemap.xml: missing root URL {SITE_BASE_URL}")
            out_of_scope = sorted(u for u in found_urls if not u.startswith(SITE_BASE_URL))
            if out_of_scope:
                errs.append(f"sitemap.xml: out-of-scope URLs -> {out_of_scope[:5]}")
            expected_urls = {canonical_page_url(hf.relative_to(out_dir)) for hf in html_files}
            missing_urls = sorted(expected_urls - set(found_urls))
            extra_urls = sorted(set(found_urls) - expected_urls)
            if missing_urls or extra_urls:
                errs.append(
                    f"sitemap.xml: URL mismatch (missing={len(missing_urls)}, extra={len(extra_urls)})"
                )
            if sm_root.findall(f".//{{{SITEMAP_NS}}}priority") or sm_root.findall(
                f".//{{{SITEMAP_NS}}}changefreq"
            ):
                errs.append("sitemap.xml: should omit <priority> and <changefreq>")
            invalid_lastmods: list[str] = []
            lastmod_count = 0
            for url_el in url_els:
                lm_el = url_el.find(f"{{{SITEMAP_NS}}}lastmod")
                if lm_el is None or not lm_el.text:
                    continue
                lastmod_count += 1
                lm_text = lm_el.text.strip()
                if not W3C_DATETIME_RE.match(lm_text):
                    invalid_lastmods.append(lm_text)
                else:
                    try:
                        datetime.fromisoformat(lm_text)
                    except ValueError:
                        invalid_lastmods.append(lm_text)
            if invalid_lastmods:
                errs.append(f"sitemap.xml: invalid <lastmod> values -> {invalid_lastmods[:5]}")
            if (repo_root / ".git").exists() and lastmod_count != len(found_urls):
                errs.append(
                    f"sitemap.xml: expected {len(found_urls)} <lastmod> entries, found {lastmod_count}"
                )

    md_files = sorted(out_dir.rglob("*.md"))
    md_fenced_re = re.compile(r"```.*?```", re.DOTALL)
    md_inline_code_re = re.compile(r"`[^`\n]+`")
    md_ref_re = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
    for mf in md_files:
        mrel = mf.relative_to(out_dir)
        mtext = mf.read_text(encoding="utf-8")
        cleaned = md_inline_code_re.sub("", md_fenced_re.sub("", mtext))
        for m in md_ref_re.finditer(cleaned):
            val = m.group(1).strip()
            if not val or val.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            path_part = unquote(val.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            target = (mf.parent / path_part).resolve()
            if not target.exists():
                errs.append(f"{mrel}: broken relative Markdown link/image -> {val}")

    print(f"Verified {len(html_files)} HTML pages and {len(md_files)} Markdown mirrors in {out_dir}.")
    if errs:
        print(f"FAILED site verification with {len(errs)} error(s):")
        for e in errs[:40]:
            print(f"  - {e}")
        return 1
    print("PASS: zero static-site verification errors.")
    return 0
