#!/usr/bin/env python3
"""Load and assemble per-game track JSON files into the unified atlas dataset.

Reads `topics/top-down-racing/tracks/_meta.json` plus all `<game_slug>.json`
files in that directory (ordered by `GAME_ORDER`, then alphabetically), and
also supports loading a legacy single-file JSON path for backwards compatibility.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TRACKS_DIR = REPO_ROOT / "topics" / "top-down-racing" / "tracks"
DIRECT_PROVENANCES = {"HUD Trace", "Tilemap Trace", "Diorama Trace"}

GAME_ORDER: list[str] = [
    "super_sprint",
    "rc_pro_am",
    "super_off_road",
    "super_cars_ii",
    "micro_machines_1_and_2",
    "super_mario_kart",
    "rock_n_roll_racing",
    "skidmarks_and_super_skidmarks",
    "death_rally",
    "micro_machines_v3_and_mashed",
    "ignition",
    "generally",
    "reckless_racing_and_motorstorm_rc",
    "art_of_rally",
    "circuit_superstars",
    "super_woden_gp_2",
    "make_way",
    "new_star_gp",
    "generally_2",
    "pgrc",
    "ideal_blueprint",
]

_ORDER_INDEX = {slug: idx for idx, slug in enumerate(GAME_ORDER)}


def iter_game_files(tracks_dir: Path) -> list[Path]:
    files = [
        p
        for p in tracks_dir.iterdir()
        if p.is_file() and p.suffix == ".json" and not p.name.startswith("_")
    ]
    return sorted(files, key=lambda p: (_ORDER_INDEX.get(p.stem, 999), p.stem))


def load_tracks_data(path: Path = DEFAULT_TRACKS_DIR) -> dict[str, Any]:
    """Load the unified track atlas dictionary from a directory or single JSON file."""
    path = Path(path)
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))

    if not path.is_dir():
        raise FileNotFoundError(f"Track dataset path not found: {path}")

    meta_path = path / "_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}

    game_files = iter_game_files(path)
    tracks: list[dict[str, Any]] = []
    sources_set: set[str] = set(meta.get("extra_sources") or [])

    for gf in game_files:
        gdata = json.loads(gf.read_text(encoding="utf-8"))
        for t in gdata.get("tracks") or []:
            tracks.append(t)
            for u in t.get("source_urls") or []:
                if isinstance(u, str) and u:
                    sources_set.add(u)

    prov_counts = Counter(t.get("layout_provenance", "") for t in tracks)
    timing_counts = Counter(t.get("timing_provenance", "") for t in tracks)
    era_counts = Counter(t.get("era", "") for t in tracks)

    sources = sorted(sources_set)
    summary = {
        "total_entries": len(tracks),
        "real_tracks": sum(1 for t in tracks if t.get("game_slug") != "ideal_blueprint"),
        "blueprints": sum(1 for t in tracks if t.get("game_slug") == "ideal_blueprint"),
        "closed_circuits": sum(1 for t in tracks if t.get("closed", True)),
        "p2p_stages": sum(1 for t in tracks if not t.get("closed", True)),
        "direct_pixel_traces": sum(prov_counts[k] for k in DIRECT_PROVENANCES),
        "layout_provenance_counts": dict(prov_counts),
        "timing_provenance_counts": dict(timing_counts),
        "era_counts": dict(era_counts),
        "deduplicated_sources": len(sources),
        "game_files": [gf.name for gf in game_files],
    }

    return {
        "schema_version": str(meta.get("schema_version", "2.2")),
        "generated_date": meta.get("generated_date", ""),
        "summary": summary,
        "meta_notes": meta.get("meta_notes", {}),
        "sources": sources,
        "tracks": tracks,
    }


def load_game_bundles(tracks_dir: Path = DEFAULT_TRACKS_DIR) -> dict[str, dict[str, Any]]:
    """Return ordered mapping of game_slug -> raw per-game JSON object."""
    bundles: dict[str, dict[str, Any]] = {}
    for gf in iter_game_files(Path(tracks_dir)):
        bundles[gf.stem] = json.loads(gf.read_text(encoding="utf-8"))
    return bundles


def physical_points(
    track: dict[str, Any], seq: list[list[float]] | None
) -> list[list[float]]:
    """Scale native crop_uv points by crop_size [w, h] to preserve 1:1 pixel aspect."""
    if not seq:
        return []
    cs = track.get("crop_size")
    if (
        isinstance(cs, (list, tuple))
        and len(cs) == 2
        and all(isinstance(v, (int, float)) and float(v) > 0 for v in cs)
    ):
        cw, ch = float(cs[0]), float(cs[1])
        return [[float(p[0]) * cw, float(p[1]) * ch] for p in seq]
    return [[float(p[0]), float(p[1])] for p in seq]


def load_track_sources(path: Path = DEFAULT_TRACKS_DIR) -> list[str]:
    """Return sorted deduplicated source URLs across all tracks."""
    return load_tracks_data(path).get("sources", [])
