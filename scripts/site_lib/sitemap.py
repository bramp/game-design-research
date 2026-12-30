"""Canonical URL and sitemap.xml generator for the static site."""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    from .seo import SITE_BASE_URL
except ImportError:  # pragma: no cover - direct CLI execution
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from site_lib.seo import SITE_BASE_URL

SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


def canonical_page_url(rel: Path, base_url: str = SITE_BASE_URL) -> str:
    """Convert a site-relative HTML path into its canonical public URL."""
    rel_posix = rel.as_posix()
    if rel_posix == "index.html":
        return base_url
    if rel_posix.endswith("/index.html"):
        return f"{base_url}{rel_posix[:-len('index.html')]}"
    return f"{base_url}{rel_posix}"


def write_sitemap(
    out_dir: Path,
    base_url: str = SITE_BASE_URL,
    page_lastmods: dict[str, str] | None = None,
) -> int:
    """Write sitemap.xml for all generated HTML pages in out_dir."""
    all_urls = {canonical_page_url(hf.relative_to(out_dir), base_url) for hf in out_dir.rglob("*.html")}
    ordered = ([base_url] if base_url in all_urls else []) + sorted(all_urls - {base_url})
    lastmods = page_lastmods or {}

    ET.register_namespace("", SITEMAP_NS)
    urlset = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    for url in ordered:
        url_el = ET.SubElement(urlset, f"{{{SITEMAP_NS}}}url")
        loc_el = ET.SubElement(url_el, f"{{{SITEMAP_NS}}}loc")
        loc_el.text = url
        lm = lastmods.get(url)
        if lm:
            lm_el = ET.SubElement(url_el, f"{{{SITEMAP_NS}}}lastmod")
            lm_el.text = lm

    ET.indent(urlset, space="  ")
    sitemap_path = out_dir / "sitemap.xml"
    ET.ElementTree(urlset).write(sitemap_path, encoding="utf-8", xml_declaration=True)
    sitemap_path.write_text(
        sitemap_path.read_text(encoding="utf-8").rstrip("\n") + "\n",
        encoding="utf-8",
    )
    return len(ordered)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="_site", help="Built site directory (default: _site).")
    parser.add_argument("--base-url", default=SITE_BASE_URL, help="Canonical site base URL.")
    args = parser.parse_args()
    out_dir = Path(args.out).resolve()
    count = write_sitemap(out_dir, base_url=args.base_url)
    print(f"Wrote {out_dir / 'sitemap.xml'} ({count} URLs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
