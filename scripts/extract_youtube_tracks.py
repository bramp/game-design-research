#!/usr/bin/env python3
"""Optional local YouTube HUD-minimap & lap-timer frame extractor.

Wraps locally installed `yt-dlp` and `ffmpeg` (plus optional `Pillow`) to
download 1080p gameplay/time-trial videos, sample frames at a fixed interval
or scene threshold, and crop game-specific HUD minimap and lap-timer regions
so designers can trace additional track layouts and verify lap-time telemetry.

Examples:
    python3 scripts/extract_youtube_tracks.py --list
    python3 scripts/extract_youtube_tracks.py \\
        --game circuit_superstars \\
        --video-url "https://www.youtube.com/watch?v=VIDEO_ID" \\
        --interval-sec 5 \\
        --out-dir ./extracted_tracks
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

# Normalized ROI presets: (x1, y1, x2, y2) as fractions of frame width/height.
# Grounded in 1920x1080 store/HUD captures across modern top-down/arcade racers.
GAME_PRESETS: dict[str, dict[str, Any]] = {
    "circuit_superstars": {
        "title": "Circuit Superstars (2021)",
        "suggested_queries": [
            "Circuit Superstars all tracks hot lap time trial 1080p",
            "Circuit Superstars weekly time trial world record",
            "Circuit Superstars Top Gear Test Track Stig lap",
        ],
        "rois": {
            "minimap": (0.81, 0.72, 1.00, 0.99),
            "timer": (0.78, 0.02, 0.99, 0.22),
            "standings": (0.01, 0.02, 0.22, 0.28),
        },
        "notes": "Bottom-right spline minimap includes pit lane; top-right shows LAP/BEST timers.",
    },
    "super_woden_gp_2": {
        "title": "Super Woden GP 2 (2023)",
        "suggested_queries": [
            "Super Woden GP 2 all tracks gameplay 1080p",
            "Super Woden GP 2 endurance championship lap times",
        ],
        "rois": {
            "minimap": (0.82, 0.00, 1.00, 0.32),
            "timer": (0.00, 0.85, 0.26, 0.99),
        },
        "notes": "Top-right white spline minimap shows S/F tick; bottom-left shows current/best lap.",
    },
    "new_star_gp": {
        "title": "New Star GP (2024)",
        "suggested_queries": [
            "New Star GP all 17 tracks gameplay 1080p",
            "New Star GP hot lap career mode 2020s",
        ],
        "rois": {
            "minimap": (0.02, 0.33, 0.21, 0.78),
            "timer": (0.01, 0.05, 0.21, 0.26),
            "lap_counter": (0.82, 0.04, 0.98, 0.20),
        },
        "notes": "Mid-left gold minimap marks S/F checkered line and [P] pit lane entry.",
    },
    "generally_2": {
        "title": "GeneRally 2 (2023 EA)",
        "suggested_queries": [
            "GeneRally 2 default tracks hot lap 1080p",
            "GeneRally 2 track editor overview",
        ],
        "rois": {
            "minimap": (0.78, 0.02, 0.99, 0.32),
            "timer": (0.02, 0.02, 0.28, 0.16),
        },
        "notes": "Static overhead camera often reveals the whole diorama; adjust ROIs if HUD is hidden.",
    },
    "art_of_rally": {
        "title": "Art of Rally (2020)",
        "suggested_queries": [
            "art of rally all stages world record Finland Japan Kenya",
            "art of rally Australia DLC stage run 1080p",
        ],
        "rois": {
            "minimap": (0.82, 0.02, 0.98, 0.28),
            "timer": (0.02, 0.02, 0.24, 0.16),
        },
        "notes": "Stage progress bar/timer top-left or top-center depending on HUD preset; pair with full frames.",
    },
    "parking_garage_rally_circuit": {
        "title": "Parking Garage Rally Circuit (2024)",
        "suggested_queries": [
            "Parking Garage Rally Circuit all tracks gold medal run",
            "Parking Garage Rally Circuit European Tour DLC",
        ],
        "rois": {
            "minimap": (0.76, 0.66, 0.99, 0.98),
            "timer": (0.02, 0.02, 0.32, 0.18),
        },
        "notes": "Multi-deck garages may cross vertically; keep full frames to verify upper vs lower deck paths.",
    },
}


def check_tool(name: str) -> str | None:
    return shutil.which(name)


def run_cmd(cmd: list[str], dry_run: bool = False) -> int:
    print("$", " ".join(cmd))
    if dry_run:
        return 0
    proc = subprocess.run(cmd, check=False)
    return proc.returncode


def crop_with_pillow(frame_path: Path, roi_name: str, box_norm: tuple[float, float, float, float], out_dir: Path) -> Path | None:
    try:
        from PIL import Image  # type: ignore
    except ImportError:
        return None
    with Image.open(frame_path) as im:
        w, h = im.size
        x1 = max(0, min(w - 1, int(round(box_norm[0] * w))))
        y1 = max(0, min(h - 1, int(round(box_norm[1] * h))))
        x2 = max(x1 + 1, min(w, int(round(box_norm[2] * w))))
        y2 = max(y1 + 1, min(h, int(round(box_norm[3] * h))))
        crop = im.crop((x1, y1, x2, y2))
        dest = out_dir / f"{frame_path.stem}_{roi_name}.png"
        crop.save(dest)
        return dest


def crop_with_ffmpeg(ffmpeg_bin: str, frame_path: Path, roi_name: str, box_norm: tuple[float, float, float, float], out_dir: Path, dry_run: bool) -> Path:
    x1, y1, x2, y2 = box_norm
    cw = max(0.01, x2 - x1)
    ch = max(0.01, y2 - y1)
    dest = out_dir / f"{frame_path.stem}_{roi_name}.png"
    vf = f"crop=iw*{cw:.4f}:ih*{ch:.4f}:iw*{x1:.4f}:ih*{y1:.4f}"
    run_cmd([ffmpeg_bin, "-y", "-loglevel", "error", "-i", str(frame_path), "-vf", vf, str(dest)], dry_run=dry_run)
    return dest


def list_presets() -> None:
    print("Available game presets for scripts/extract_youtube_tracks.py:\n")
    for slug, info in GAME_PRESETS.items():
        print(f"  {slug:30s} {info['title']}")
        print(f"    ROIs: {', '.join(f'{k}={v}' for k, v in info['rois'].items())}")
        print(f"    Note: {info['notes']}")
        print(f"    Search ideas: {info['suggested_queries'][0]}")
        print()


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Extract 1080p gameplay frames and cropped HUD minimap/timer regions from YouTube videos."
    )
    p.add_argument("--list", action="store_true", help="List supported game ROI presets and suggested search queries.")
    p.add_argument("--game", choices=sorted(GAME_PRESETS.keys()), help="Game preset key for HUD ROI crops.")
    p.add_argument("--video-url", help="YouTube video URL to download (requires local yt-dlp).")
    p.add_argument("--input-file", type=Path, help="Optional local video file instead of downloading via yt-dlp.")
    p.add_argument("--out-dir", type=Path, default=Path("extracted_tracks"), help="Output directory (default: ./extracted_tracks).")
    p.add_argument("--interval-sec", type=float, default=5.0, help="Frame sampling interval in seconds (default: 5.0).")
    p.add_argument("--max-frames", type=int, default=120, help="Maximum sampled frames to keep (default: 120).")
    p.add_argument("--start-sec", type=float, default=0.0, help="Optional start offset in seconds.")
    p.add_argument("--duration-sec", type=float, default=0.0, help="Optional duration window in seconds (0 = full video).")
    p.add_argument("--keep-video", action="store_true", help="Keep downloaded source video on disk.")
    p.add_argument("--no-crops", action="store_true", help="Only extract full frames without ROI cropping.")
    p.add_argument("--dry-run", action="store_true", help="Print planned commands without executing them.")
    return p.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if args.list:
        list_presets()
        return 0

    if not args.game:
        print("ERROR: --game is required (or pass --list to view presets).", file=sys.stderr)
        return 2
    if not args.video_url and not args.input_file:
        print("ERROR: provide either --video-url or --input-file.", file=sys.stderr)
        return 2
    if args.video_url and args.input_file:
        print("ERROR: pass only one of --video-url or --input-file.", file=sys.stderr)
        return 2

    ffmpeg_bin = check_tool("ffmpeg") or "ffmpeg"
    ytdlp_bin = check_tool("yt-dlp") or "yt-dlp"
    if not args.dry_run:
        if not check_tool("ffmpeg"):
            print("ERROR: ffmpeg not found on PATH. Install it (e.g., brew install ffmpeg / apt install ffmpeg).", file=sys.stderr)
            return 1
        if args.video_url and not check_tool("yt-dlp"):
            print("ERROR: yt-dlp not found on PATH. Install it (e.g., pipx install yt-dlp / brew install yt-dlp).", file=sys.stderr)
            return 1

    preset = GAME_PRESETS[args.game]
    out_root = args.out_dir / args.game
    frames_dir = out_root / "frames"
    crops_dir = out_root / "crops"
    frames_dir.mkdir(parents=True, exist_ok=True)
    if not args.no_crops:
        crops_dir.mkdir(parents=True, exist_ok=True)

    downloaded_video: Path | None = None
    if args.input_file:
        video_path = args.input_file.resolve()
        if not args.dry_run and not video_path.exists():
            print(f"ERROR: input file not found: {video_path}", file=sys.stderr)
            return 1
    else:
        downloaded_video = out_root / "source.mp4"
        video_path = downloaded_video
        dl_cmd = [
            ytdlp_bin,
            "-f",
            "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080]/best",
            "--merge-output-format",
            "mp4",
            "-o",
            str(video_path),
            args.video_url,
        ]
        rc = run_cmd(dl_cmd, dry_run=args.dry_run)
        if rc != 0:
            print(f"ERROR: yt-dlp exited with code {rc}", file=sys.stderr)
            return rc

    ff_cmd = [ffmpeg_bin, "-y", "-loglevel", "warning"]
    if args.start_sec > 0:
        ff_cmd += ["-ss", f"{args.start_sec:.2f}"]
    ff_cmd += ["-i", str(video_path)]
    if args.duration_sec > 0:
        ff_cmd += ["-t", f"{args.duration_sec:.2f}"]
    fps = 1.0 / max(0.25, args.interval_sec)
    ff_cmd += [
        "-vf",
        f"fps={fps:.5f}",
        "-frames:v",
        str(max(1, args.max_frames)),
        str(frames_dir / "frame_%04d.png"),
    ]
    rc = run_cmd(ff_cmd, dry_run=args.dry_run)
    if rc != 0:
        print(f"ERROR: ffmpeg exited with code {rc}", file=sys.stderr)
        return rc

    manifest: dict[str, Any] = {
        "game": args.game,
        "title": preset["title"],
        "source": args.video_url or str(args.input_file.name if args.input_file else ""),
        "interval_sec": args.interval_sec,
        "rois": preset["rois"],
        "frames": [],
    }

    if not args.dry_run:
        frame_files = sorted(frames_dir.glob("frame_*.png"))
        has_pillow = True
        try:
            import PIL  # noqa: F401
        except ImportError:
            has_pillow = False
        print(f"Extracted {len(frame_files)} frame(s) -> {frames_dir}")
        for fp in frame_files:
            entry: dict[str, Any] = {"frame": fp.name, "crops": {}}
            if not args.no_crops:
                for roi_name, box in preset["rois"].items():
                    if has_pillow:
                        dest = crop_with_pillow(fp, roi_name, box, crops_dir)
                    else:
                        dest = crop_with_ffmpeg(ffmpeg_bin, fp, roi_name, box, crops_dir, dry_run=False)
                    if dest is not None:
                        entry["crops"][roi_name] = dest.name
            manifest["frames"].append(entry)
        (out_root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote manifest -> {out_root / 'manifest.json'}")
        if downloaded_video and not args.keep_video and downloaded_video.exists():
            downloaded_video.unlink()
            print("Removed temporary source.mp4 (pass --keep-video to retain).")
    else:
        print(f"[DRY RUN] Would crop ROIs ({', '.join(preset['rois'].keys())}) into {crops_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
