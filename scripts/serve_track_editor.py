#!/usr/bin/env python3
"""Local HTTP server for interactive track spline editing with direct disk save.

Pure Python 3.12 stdlib server bound strictly to 127.0.0.1. Builds the static
site on startup, serves pages from `--out`, and exposes:
  - GET  /api/ping       -> {"ok": true, "mode": "local_disk", ...}
  - POST /api/save-game  -> validates and writes topics/top-down-racing/tracks/<slug>.json
                            (pass ?rerender=1 to regenerate SVGs and run --check)
"""

from __future__ import annotations

import argparse
import functools
import json
import re
import subprocess
import sys
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from tracks_loader import DEFAULT_TRACKS_DIR, load_tracks_data
from verify_track_overlays import validate_tracks

REPO_ROOT = Path(__file__).resolve().parent.parent
TOPIC_DIR = REPO_ROOT / "topics" / "top-down-racing"
SLUG_RE = re.compile(r"^[a-z0-9_]+$")


def write_game_json(
    tracks_dir: Path, out_dir: Path, game_slug: str, payload: dict[str, Any]
) -> tuple[bool, str]:
    if not SLUG_RE.match(game_slug):
        return False, f"Invalid game_slug: {game_slug!r}"
    target = (tracks_dir / f"{game_slug}.json").resolve()
    if not target.is_relative_to(tracks_dir.resolve()):
        return False, "Target path escapes tracks directory."
    if not isinstance(payload.get("tracks"), list) or not payload["tracks"]:
        return False, "Payload must contain a non-empty 'tracks' list."

    # Validate just this game bundle before overwriting on disk
    bundle = {
        "schema_version": str(payload.get("schema_version", "2.2")),
        "game_slug": game_slug,
        "game": str(payload.get("game", payload["tracks"][0].get("game", game_slug))),
        "era": str(payload.get("era", payload["tracks"][0].get("era", ""))),
        "tracks": payload["tracks"],
    }
    errs = validate_tracks(bundle, TOPIC_DIR)
    if errs:
        return False, "Validation failed: " + "; ".join(errs[:6])

    text = json.dumps(bundle, indent=2, ensure_ascii=False) + "\n"
    target.write_text(text, encoding="utf-8")

    # Sync served copy & assembled tracks_data.json inside --out
    served_tracks = out_dir / "top-down-racing" / "tracks"
    if served_tracks.is_dir():
        (served_tracks / f"{game_slug}.json").write_text(text, encoding="utf-8")
    served_td = out_dir / "top-down-racing"
    if served_td.is_dir():
        assembled = load_tracks_data(tracks_dir)
        (served_td / "tracks_data.json").write_text(
            json.dumps(assembled, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    return True, f"Saved {target.relative_to(REPO_ROOT)}"


class EditorHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args: Any, out_dir: Path, tracks_dir: Path, **kwargs: Any) -> None:
        self.out_dir = out_dir
        self.tracks_dir = tracks_dir
        super().__init__(*args, directory=str(out_dir), **kwargs)

    def _send_json(self, code: int, obj: dict[str, Any]) -> None:
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/api/ping":
            self._send_json(
                200,
                {
                    "ok": True,
                    "mode": "local_disk",
                    "tracks_dir": "topics/top-down-racing/tracks",
                },
            )
            return
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != "/api/save-game":
            self._send_json(404, {"ok": False, "error": "Unknown endpoint"})
            return

        qs = parse_qs(parsed.query)
        rerender = qs.get("rerender", ["0"])[0] == "1"
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(min(length, 4 * 1024 * 1024))
            req = json.loads(raw.decode("utf-8"))
        except Exception as exc:
            self._send_json(400, {"ok": False, "error": f"Bad JSON request: {exc}"})
            return

        slug = str(req.get("game_slug", "")).strip()
        bundle = req.get("bundle")
        if not isinstance(bundle, dict):
            self._send_json(400, {"ok": False, "error": "Missing 'bundle' object"})
            return

        ok, msg = write_game_json(self.tracks_dir, self.out_dir, slug, bundle)
        if not ok:
            self._send_json(400, {"ok": False, "error": msg})
            return

        extra: dict[str, Any] = {}
        if rerender:
            for cmd_label, cmd in (
                ("render_f1_tracks", [sys.executable, str(REPO_ROOT / "scripts" / "render_f1_tracks.py")]),
                (
                    "verify_track_overlays",
                    [sys.executable, str(REPO_ROOT / "scripts" / "verify_track_overlays.py"), "--check", "--render"],
                ),
            ):
                proc = subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True)
                extra[cmd_label] = proc.returncode
                if proc.returncode != 0:
                    self._send_json(
                        500,
                        {
                            "ok": False,
                            "error": f"{msg}, but {cmd_label} failed: {(proc.stderr or proc.stdout)[-400:]}",
                            "steps": extra,
                        },
                    )
                    return
            # Mirror freshly rendered screenshots back into served out_dir
            import shutil

            src_shots = TOPIC_DIR / "screenshots"
            dst_shots = self.out_dir / "top-down-racing" / "screenshots"
            if dst_shots.exists():
                shutil.rmtree(dst_shots)
            shutil.copytree(src_shots, dst_shots)
            msg += " + regenerated all F1 track SVGs & 3 overlay proof sheets"

        self._send_json(200, {"ok": True, "message": msg, "steps": extra})


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--port", type=int, default=8124, help="Local port on 127.0.0.1 (default: 8124)")
    ap.add_argument("--out", type=Path, default=None, help="Static-site output directory (default: temporary dir)")
    ap.add_argument("--tracks-dir", type=Path, default=DEFAULT_TRACKS_DIR, help="Per-game tracks directory")
    ap.add_argument("--no-build", action="store_true", help="Skip initial build_site.py run")
    args = ap.parse_args()

    tmp_ctx = None
    if args.out is None:
        tmp_ctx = tempfile.TemporaryDirectory(prefix="gdr_track_editor_")
        out_dir = Path(tmp_ctx.name).resolve()
    else:
        out_dir = args.out.resolve()

    if not args.no_build:
        print(f"Building static site into {out_dir} ...")
        rc = subprocess.call(
            [sys.executable, str(REPO_ROOT / "scripts" / "build_site.py"), "--out", str(out_dir)],
            cwd=str(REPO_ROOT),
        )
        if rc != 0:
            return rc

    handler = functools.partial(
        EditorHandler, out_dir=out_dir, tracks_dir=args.tracks_dir.resolve()
    )
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    print(f"Track Spline Editor live at http://127.0.0.1:{args.port}/top-down-racing/track-editor.html")
    print("Saving writes directly to topics/top-down-racing/tracks/<game_slug>.json. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()
        if tmp_ctx is not None:
            tmp_ctx.cleanup()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
