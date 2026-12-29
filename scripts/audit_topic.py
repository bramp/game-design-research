#!/usr/bin/env python3
"""Audit research topics defined by topics/<slug>/topic.json."""

from __future__ import annotations

import argparse
import re
import struct
import sys
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = REPO_ROOT / "topics"

URL_RE = re.compile(r"https?://[^\s\)\]>\"'`]+")
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)
BAD_URL_TOKENS = ("example.com", "example.org", "placeholder", "localhost", "your-url")


def is_valid_local_image(path: Path) -> bool:
    if not path.exists():
        return False
    size = path.stat().st_size
    if size >= 10000:
        return True
    if path.suffix.lower() == ".png" and size >= 4000:
        header = path.read_bytes()[:24]
        if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", header[16:24])
            return w >= 240 and h >= 160
    return False


def audit_topic(topic_dir: Path) -> tuple[int, int, int, int]:
    meta_path = topic_dir / "topic.json"
    if not meta_path.exists():
        print(f"[SKIP] {topic_dir.name}: missing topic.json")
        return 0, 0, 0, 0

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    chapters_dir = topic_dir / "chapters"
    total_words = 0
    all_urls: set[str] = set()
    passed = 0
    failed = 0

    print(f"=== Topic: {meta.get('title', topic_dir.name)} ({topic_dir.name}) ===")
    for part in meta.get("parts", []):
        for ch in part.get("chapters", []):
            fn = ch["file"]
            fpath = chapters_dir / fn
            issues: list[str] = []
            if not fpath.exists():
                print(f"  [FAIL] {fn}: MISSING FILE")
                failed += 1
                continue
            text = fpath.read_text(encoding="utf-8", errors="replace")
            words = len(text.split())
            total_words += words
            urls = sorted(set(u.rstrip(".,;:)") for u in URL_RE.findall(text)))
            all_urls.update(urls)
            bad = [u for u in urls if any(tok in u.lower() for tok in BAD_URL_TOKENS)]
            imgs = IMG_RE.findall(text)
            valid_imgs = 0
            for im in imgs:
                if im.startswith(("http://", "https://")):
                    valid_imgs += 1
                    continue
                resolved = (fpath.parent / im.split("#", 1)[0]).resolve()
                if is_valid_local_image(resolved):
                    valid_imgs += 1
                else:
                    issues.append(f"invalid image: {im}")
            mmds = len(MERMAID_RE.findall(text))

            min_words = int(ch.get("min_words", 0))
            min_urls = int(ch.get("min_urls", 0))
            min_imgs = int(ch.get("min_images", 0))
            if words < min_words:
                issues.append(f"words {words} < {min_words}")
            if len(urls) < min_urls:
                issues.append(f"urls {len(urls)} < {min_urls}")
            if valid_imgs < min_imgs:
                issues.append(f"images {valid_imgs} < {min_imgs}")
            if bad:
                issues.append(f"placeholder URLs: {bad[:3]}")

            status = "PASS" if not issues else "FAIL"
            if issues:
                failed += 1
            else:
                passed += 1
            print(f"  [{status}] {fn:46s} words={words:6d} urls={len(urls):3d} imgs={valid_imgs} mmd={mmds}")
            for iss in issues:
                print(f"         ERROR: {iss}")

    print(
        f"  Summary: {passed} passed, {failed} failed | "
        f"{total_words:,} words (~{total_words / 300:.1f} pages @ 300 w/p) | "
        f"{len(all_urls)} unique chapter URLs\n"
    )
    return passed, failed, total_words, len(all_urls)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", help="Topic slug under topics/ to audit.")
    parser.add_argument("--all", action="store_true", help="Audit all topics under topics/.")
    args = parser.parse_args()

    if args.topic:
        targets = [TOPICS_DIR / args.topic]
    elif args.all or not args.topic:
        targets = sorted(p for p in TOPICS_DIR.iterdir() if p.is_dir() and (p / "topic.json").exists())
    if not targets:
        print("No topics found.", file=sys.stderr)
        return 1

    total_fail = 0
    for td in targets:
        _, fail, _, _ = audit_topic(td)
        total_fail += fail
    return 1 if total_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
