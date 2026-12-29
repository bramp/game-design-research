"""Automated verification checks for generated PDF and EPUB books."""

from __future__ import annotations

import posixpath
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

from pypdf import PdfReader


def verify_pdf(pdf_path: Path, min_pages: int = 150, max_mb: float = 65.0) -> tuple[list[str], int]:
    """Validate PDF structure, bookmarks, text presence, and size bounds."""
    errs: list[str] = []
    if not pdf_path.exists():
        return [f"Missing PDF: {pdf_path}"], 0
    raw_head = pdf_path.read_bytes()[:5]
    if raw_head != b"%PDF-":
        errs.append(f"{pdf_path.name}: invalid PDF header {raw_head!r}")
        return errs, 0

    size_mb = pdf_path.stat().st_size / (1024 * 1024)
    if size_mb < 0.5:
        errs.append(f"{pdf_path.name}: suspiciously small PDF ({size_mb:.2f} MB)")
    if size_mb > max_mb:
        errs.append(f"{pdf_path.name}: PDF exceeds {max_mb:.0f} MB ({size_mb:.1f} MB)")

    try:
        reader = PdfReader(str(pdf_path))
        npages = len(reader.pages)
    except Exception as exc:
        errs.append(f"{pdf_path.name}: failed to read PDF ({exc})")
        return errs, 0

    if npages < min_pages:
        errs.append(f"{pdf_path.name}: expected >= {min_pages} pages, got {npages}")
    if not reader.outline:
        errs.append(f"{pdf_path.name}: PDF outline/bookmarks are empty")

    # Verify non-empty text on title, ToC, mid-body, and final Index page
    sample_indices = {1, 2, 3, min(5, npages - 1), npages // 2, npages - 1}
    non_empty = 0
    for idx in sorted(sample_indices):
        if 0 <= idx < npages:
            try:
                t = (reader.pages[idx].extract_text() or "").strip()
                if len(t) > 20:
                    non_empty += 1
            except Exception as exc:
                errs.append(f"{pdf_path.name}: text extraction error on page {idx + 1}: {exc}")
    if non_empty < 3:
        errs.append(f"{pdf_path.name}: too few text-bearing sample pages ({non_empty}/{len(sample_indices)})")

    # Verify Index heading exists near the end of the PDF
    tail_txt = ""
    for idx in range(max(0, npages - 12), npages):
        tail_txt += "\n" + (reader.pages[idx].extract_text() or "")
    if "Index" not in tail_txt:
        errs.append(f"{pdf_path.name}: could not find 'Index' in last 12 pages")

    return errs, npages


def verify_epub(epub_path: Path, max_mb: float = 45.0) -> list[str]:
    """Validate EPUB 3.3 archive layout, XML well-formedness, internal links, and cover."""
    errs: list[str] = []
    if not epub_path.exists():
        return [f"Missing EPUB: {epub_path}"]

    size_mb = epub_path.stat().st_size / (1024 * 1024)
    if size_mb < 0.2:
        errs.append(f"{epub_path.name}: suspiciously small EPUB ({size_mb:.2f} MB)")
    if size_mb > max_mb:
        errs.append(f"{epub_path.name}: EPUB exceeds {max_mb:.0f} MB ({size_mb:.1f} MB)")

    try:
        with zipfile.ZipFile(epub_path, "r") as zf:
            infos = zf.infolist()
            names = set(zf.namelist())
            if not infos or infos[0].filename != "mimetype":
                errs.append(f"{epub_path.name}: 'mimetype' must be first ZIP entry")
            elif infos[0].compress_type != zipfile.ZIP_STORED:
                errs.append(f"{epub_path.name}: 'mimetype' must be ZIP_STORED (uncompressed)")
            else:
                mt = zf.read("mimetype")
                if mt != b"application/epub+zip":
                    errs.append(f"{epub_path.name}: invalid mimetype payload {mt!r}")

            if "META-INF/container.xml" not in names:
                errs.append(f"{epub_path.name}: missing META-INF/container.xml")
                return errs

            # Parse every XML / XHTML / OPF / NCX file
            ref_re = re.compile(r'\b(?:href|src)="([^"]+)"')
            for nm in sorted(names):
                if nm.endswith((".xml", ".xhtml", ".opf", ".ncx")):
                    raw = zf.read(nm)
                    try:
                        ET.fromstring(raw)
                    except ET.ParseError as exc:
                        errs.append(f"{epub_path.name}: XML parse error in {nm}: {exc}")
                        continue
                    if nm.endswith(".xhtml"):
                        text = raw.decode("utf-8", errors="replace")
                        base_dir = posixpath.dirname(nm)
                        for m in ref_re.finditer(text):
                            val = m.group(1).strip()
                            if not val or val.startswith(("http://", "https://", "mailto:", "#", "data:")):
                                continue
                            path_part = val.split("#", 1)[0].split("?", 1)[0]
                            if not path_part:
                                continue
                            resolved = posixpath.normpath(posixpath.join(base_dir, path_part))
                            if resolved not in names:
                                errs.append(f"{epub_path.name}: broken internal ref in {nm} -> {val} ({resolved})")

            if "OEBPS/content.opf" in names:
                opf_txt = zf.read("OEBPS/content.opf").decode("utf-8", errors="replace")
                if 'properties="cover-image"' not in opf_txt:
                    errs.append(f"{epub_path.name}: missing cover-image declaration in content.opf")
            else:
                errs.append(f"{epub_path.name}: missing OEBPS/content.opf")
    except zipfile.BadZipFile as exc:
        errs.append(f"{epub_path.name}: corrupt ZIP archive ({exc})")

    return errs


def verify_manifest(manifest: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if not manifest.get("books"):
        errs.append("Manifest contains zero books")
    return errs
