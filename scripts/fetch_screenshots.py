#!/usr/bin/env python3
"""Harvest gameplay screenshots and provenance metadata for any topic under topics/<slug>/.

Usage:
  python3 scripts/fetch_screenshots.py --topic <slug> --config <games.json>
  python3 scripts/fetch_screenshots.py --topic <slug> --youtube-id <VIDEO_ID> --slug <game_slug>

games.json schema (array of objects):
  [{"slug": "game_id", "title": "Game Title", "steam_appid": 32360, "steam_query": "Game Title",
    "wiki_title": "Game_Title", "prefer_wiki": false, "max_steam": 3, "max_wiki": 2}]
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
USER_AGENT = "GameDesignResearchBot/1.0 (Academic Monograph Research)"

BAD_WIKI_TOKENS = (
    "commons-logo", "question_book", "symbol_", "folder_", "ambox", "edit-clear",
    "speakerlink", "wikimedia", "wiki_", "wikidata", "portal-puzzle", "star_",
    "sound-icon", "loudspeaker", "crystal_clear", "oojs_", "gnome-", "nuvola_",
    "text_document", "padlock", "merge-", "split-", "disambig", "red_pencil",
    "info_simple", "flag_of_", "us-logo", "box", "cover", "artwork", "poster",
    "logo", "title_card", "portrait", "headshot", "photo",
)
GOOD_WIKI_TOKENS = ("screenshot", "gameplay", "screen", "ingame", "in-game", "interface", "scene")


def valid_image_ext(data: bytes) -> str | None:
    if len(data) < 10000:
        return None
    if data[:3] == b"\xff\xd8\xff":
        return ".jpg"
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return ".png"
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return ".gif"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return ".webp"
    return None


def http_get(url: str, timeout: int = 12, accept: str = "*/*") -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def http_get_json(url: str, timeout: int = 12) -> dict[str, Any]:
    return json.loads(http_get(url, timeout=timeout, accept="application/json").decode("utf-8", "ignore"))


def fetch_steam(shots_dir: Path, slug: str, appid: int | None, query: str, max_count: int) -> list[dict[str, Any]]:
    saved: list[dict[str, Any]] = []
    target_appid = appid
    if target_appid is None and query:
        surl = f"https://store.steampowered.com/api/storesearch/?term={urllib.parse.quote(query)}&l=english&cc=US"
        items = http_get_json(surl).get("items", [])
        if items:
            target_appid = int(items[0]["id"])
    if not target_appid:
        return saved
    ddata = http_get_json(f"https://store.steampowered.com/api/appdetails?appids={target_appid}&l=english")
    entry = ddata.get(str(target_appid), {})
    if not entry.get("success"):
        return saved
    shots = entry.get("data", {}).get("screenshots", [])
    if not shots:
        return saved
    indices = list(range(len(shots))) if len(shots) <= max_count else sorted(
        set(int(round(i * (len(shots) - 1) / max(1, max_count - 1))) for i in range(max_count))
    )
    for out_num, si in enumerate(indices, 1):
        url = shots[si].get("path_full") or shots[si].get("path_thumbnail")
        if not url:
            continue
        blob = http_get(url, timeout=15)
        ext = valid_image_ext(blob)
        if not ext:
            continue
        fname = f"{slug}_{out_num:02d}{ext}"
        (shots_dir / fname).write_bytes(blob)
        saved.append(
            {
                "filename": fname,
                "path": f"screenshots/{fname}",
                "source": "steam",
                "source_url": url,
                "store_url": f"https://store.steampowered.com/app/{target_appid}/",
                "bytes": len(blob),
            }
        )
    return saved


def fetch_wiki(shots_dir: Path, slug: str, wiki_title: str | None, max_count: int) -> list[dict[str, Any]]:
    saved: list[dict[str, Any]] = []
    if not wiki_title:
        return saved
    decoded = urllib.parse.unquote(wiki_title)
    api = (
        "https://en.wikipedia.org/w/api.php?action=query"
        f"&titles={urllib.parse.quote(decoded)}&prop=images&imlimit=50&format=json"
    )
    pages = http_get_json(api).get("query", {}).get("pages", {})
    candidates: list[tuple[int, str]] = []
    for p in pages.values():
        for im in p.get("images", []):
            title = im.get("title", "")
            low = title.lower()
            if not low.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")):
                continue
            if any(b in low for b in BAD_WIKI_TOKENS):
                continue
            sc = sum(5 for g in GOOD_WIKI_TOKENS if g in low)
            candidates.append((sc, title))
    candidates.sort(key=lambda x: (-x[0], x[1]))
    out_num = 1
    for _, img_title in candidates[: max_count + 3]:
        if len(saved) >= max_count:
            break
        ii_url = (
            "https://en.wikipedia.org/w/api.php?action=query"
            f"&titles={urllib.parse.quote(img_title)}&prop=imageinfo&iiprop=url|size|mime&format=json"
        )
        for p in http_get_json(ii_url).get("query", {}).get("pages", {}).values():
            infos = p.get("imageinfo", [])
            if not infos:
                continue
            info = infos[0]
            w, h = info.get("width", 0), info.get("height", 0)
            if w < 240 or h < 160 or h > w * 1.45 or info.get("size", 0) > 12_000_000:
                continue
            iurl = info.get("url", "")
            if not iurl:
                continue
            blob = http_get(iurl, timeout=15)
            ext = valid_image_ext(blob)
            if not ext:
                continue
            fname = f"{slug}_wiki_{out_num:02d}{ext}"
            (shots_dir / fname).write_bytes(blob)
            saved.append(
                {
                    "filename": fname,
                    "path": f"screenshots/{fname}",
                    "source": "wikipedia",
                    "source_url": iurl,
                    "page_url": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(decoded)}",
                    "title": img_title,
                    "width": w,
                    "height": h,
                    "bytes": len(blob),
                }
            )
            out_num += 1
    return saved


def fetch_youtube_thumb(shots_dir: Path, vid: str, slug: str) -> dict[str, Any] | None:
    for variant in ("maxresdefault.jpg", "sddefault.jpg", "hqdefault.jpg"):
        url = f"https://i.ytimg.com/vi/{vid}/{variant}"
        try:
            blob = http_get(url, timeout=12)
            ext = valid_image_ext(blob)
            if not ext:
                continue
            fname = f"{slug}_yt_{vid}{ext}"
            (shots_dir / fname).write_bytes(blob)
            return {
                "filename": fname,
                "path": f"screenshots/{fname}",
                "source": "youtube_thumbnail",
                "source_url": url,
                "video_url": f"https://www.youtube.com/watch?v={vid}",
                "bytes": len(blob),
            }
        except Exception:
            continue
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", required=True, help="Target topic slug under topics/.")
    parser.add_argument("--config", help="Path to JSON array of game definitions.")
    parser.add_argument("--youtube-id", help="YouTube video ID to download thumbnail for.")
    parser.add_argument("--slug", help="Game slug used with --youtube-id.")
    args = parser.parse_args()

    topic_dir = REPO_ROOT / "topics" / args.topic
    shots_dir = topic_dir / "screenshots"
    manifest_path = topic_dir / "screenshots_manifest.json"
    shots_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}

    if args.youtube_id:
        gslug = args.slug or f"yt_{args.youtube_id}"
        item = fetch_youtube_thumb(shots_dir, args.youtube_id, gslug)
        if not item:
            print(f"FAILED fetching thumbnail for {args.youtube_id}")
            return 1
        entry = manifest.setdefault(gslug, {"title": gslug, "images": []})
        if not any(im.get("filename") == item["filename"] for im in entry["images"]):
            entry["images"].append(item)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"SAVED {item['path']} ({item['bytes']} bytes)")
        return 0

    if not args.config:
        parser.error("Provide either --config or --youtube-id.")

    games = json.loads(Path(args.config).read_text(encoding="utf-8"))
    for g in games:
        slug = g["slug"]
        title = g.get("title", slug)
        imgs: list[dict[str, Any]] = []
        if g.get("prefer_wiki"):
            imgs.extend(fetch_wiki(shots_dir, slug, g.get("wiki_title"), g.get("max_wiki", 2)))
            imgs.extend(fetch_steam(shots_dir, slug, g.get("steam_appid"), g.get("steam_query", title), g.get("max_steam", 2)))
        else:
            imgs.extend(fetch_steam(shots_dir, slug, g.get("steam_appid"), g.get("steam_query", title), g.get("max_steam", 3)))
            if len(imgs) < 2:
                imgs.extend(fetch_wiki(shots_dir, slug, g.get("wiki_title"), g.get("max_wiki", 2)))
        manifest[slug] = {"title": title, "images": imgs}
        print(f"{slug}: {len(imgs)} image(s)")
        time.sleep(0.15)

    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"DONE: updated {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
