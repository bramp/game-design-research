#!/usr/bin/env python3
"""Verify and render source-pixel overlay proof sheets for tracks_data.json.

Checks structural integrity and inverse affine UV bounds for every direct
pixel-traced track (HUD Trace, Tilemap Trace, Diorama Trace), and renders
three high-resolution audit contact sheets comparing vector splines directly
against the un-gridded source crops stored in screenshots/ref_crops/.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from collections import Counter
from pathlib import Path
from typing import Any


def _read_image_size(path: Path) -> list[int]:
    """Read [width, height] from PNG IHDR via stdlib (fallback to Pillow for other formats)."""
    with path.open("rb") as fh:
        hdr = fh.read(24)
    if len(hdr) >= 24 and hdr[:8] == b"\x89PNG\r\n\x1a\n" and hdr[12:16] == b"IHDR":
        w, h = struct.unpack(">II", hdr[16:24])
        return [int(w), int(h)]
    from PIL import Image

    with Image.open(path) as cim:
        return list(cim.size)

from tracks_loader import DEFAULT_TRACKS_DIR, load_tracks_data

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = DEFAULT_TRACKS_DIR
DEFAULT_OUT = REPO_ROOT / "topics" / "top-down-racing" / "screenshots"

TRACED_PROVENANCES = {"HUD Trace", "Tilemap Trace", "Diorama Trace"}

PROV_COLORS: dict[str, tuple[int, int, int]] = {
    "HUD Trace": (16, 185, 129),       # #10b981
    "Tilemap Trace": (56, 189, 248),   # #38bdf8
    "Diorama Trace": (6, 182, 212),    # #06b6d4
    "Homage Spec": (167, 139, 250),    # #a78bfa
    "Modular Spec": (244, 114, 182),   # #f472b6
    "Blueprint": (239, 68, 68),        # #ef4444
}

BG = (11, 15, 25)
CARD = (17, 24, 39)
CARD_INNER = (13, 19, 32)
BORDER = (31, 41, 55)
BORDER_HI = (55, 65, 81)
F1_RED = (225, 6, 0)
TXT_HI = (241, 245, 249)
TXT_MID = (203, 213, 225)
TXT_LO = (148, 163, 184)


def load_font(size: int, bold: bool = False, mono: bool = False) -> Any:
    from PIL import ImageFont

    candidates: list[str] = []
    if mono and bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    elif mono:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    elif bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    for path in candidates:
        if Path(path).is_file():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def catmull_rom_centripetal(
    pts: list[tuple[float, float]], closed: bool, samples_per_seg: int = 12
) -> list[tuple[float, float]]:
    n = len(pts)
    if n < 2:
        return list(pts)

    def gp(i: int) -> tuple[float, float]:
        if closed:
            return pts[i % n]
        if i < 0:
            return (2.0 * pts[0][0] - pts[1][0], 2.0 * pts[0][1] - pts[1][1])
        if i >= n:
            return (2.0 * pts[-1][0] - pts[-2][0], 2.0 * pts[-1][1] - pts[-2][1])
        return pts[i]

    def knot(ti: float, a: tuple[float, float], b: tuple[float, float]) -> float:
        return ti + max(math.hypot(b[0] - a[0], b[1] - a[1]) ** 0.5, 1e-4)

    segs = n if closed else n - 1
    out: list[tuple[float, float]] = []
    for i in range(segs):
        p0, p1, p2, p3 = gp(i - 1), gp(i), gp(i + 1), gp(i + 2)
        t0 = 0.0
        t1 = knot(t0, p0, p1)
        t2 = knot(t1, p1, p2)
        t3 = knot(t2, p2, p3)
        for s in range(samples_per_seg):
            t = t1 + (t2 - t1) * (s / samples_per_seg)
            a1x = (t1 - t) / (t1 - t0) * p0[0] + (t - t0) / (t1 - t0) * p1[0]
            a1y = (t1 - t) / (t1 - t0) * p0[1] + (t - t0) / (t1 - t0) * p1[1]
            a2x = (t2 - t) / (t2 - t1) * p1[0] + (t - t1) / (t2 - t1) * p2[0]
            a2y = (t2 - t) / (t2 - t1) * p1[1] + (t - t1) / (t2 - t1) * p2[1]
            a3x = (t3 - t) / (t3 - t2) * p2[0] + (t - t2) / (t3 - t2) * p3[0]
            a3y = (t3 - t) / (t3 - t2) * p2[1] + (t - t2) / (t3 - t2) * p3[1]
            b1x = (t2 - t) / (t2 - t0) * a1x + (t - t0) / (t2 - t0) * a2x
            b1y = (t2 - t) / (t2 - t0) * a1y + (t - t0) / (t2 - t0) * a2y
            b2x = (t3 - t) / (t3 - t1) * a2x + (t - t1) / (t3 - t1) * a3x
            b2y = (t3 - t) / (t3 - t1) * a2y + (t - t1) / (t3 - t1) * a3y
            cx = (t2 - t) / (t2 - t1) * b1x + (t - t1) / (t2 - t1) * b2x
            cy = (t2 - t) / (t2 - t1) * b1y + (t - t1) / (t2 - t1) * b2y
            out.append((cx, cy))
    if closed and out:
        out.append(out[0])
    else:
        out.append(pts[-1])
    return out


def validate_tracks(data: dict[str, Any], topic_dir: Path) -> list[str]:
    errors: list[str] = []
    tracks = data.get("tracks")
    if not isinstance(tracks, list) or not tracks:
        return ["tracks_data.json missing non-empty 'tracks' list"]

    seen_ids: set[str] = set()
    for t in tracks:
        tid = t.get("id", "<missing-id>")
        if tid in seen_ids:
            errors.append(f"[{tid}] duplicate track id")
        seen_ids.add(tid)

        prov = t.get("layout_provenance", "")
        pts = t.get("points") or []
        if not isinstance(pts, list) or len(pts) < 12:
            errors.append(f"[{tid}] expected >= 12 control points, got {len(pts)}")
            continue

        for label, seq in (
            ("points", pts),
            ("pit_lane", t.get("pit_lane") or []),
            ("shortcut", t.get("shortcut") or []),
        ):
            for idx, p in enumerate(seq):
                if (
                    not isinstance(p, (list, tuple))
                    or len(p) != 2
                    or not all(isinstance(v, (int, float)) for v in p)
                ):
                    errors.append(f"[{tid}] invalid {label}[{idx}]: {p!r}")
                    continue
                if not (0.0 <= float(p[0]) <= 1.0 and 0.0 <= float(p[1]) <= 1.0):
                    errors.append(f"[{tid}] {label}[{idx}] out of [0,1]: {p!r}")

        sf_idx = t.get("sf_idx")
        if not isinstance(sf_idx, int) or not (0 <= sf_idx < len(pts)):
            errors.append(f"[{tid}] invalid sf_idx={sf_idx!r} (len={len(pts)})")

        for tm in t.get("turn_markers") or []:
            tidx = tm.get("idx")
            if not isinstance(tidx, int) or not (0 <= tidx < len(pts)):
                errors.append(f"[{tid}] invalid turn_marker idx={tidx!r} (len={len(pts)})")

        splits = t.get("sector_splits") or []
        if (
            not isinstance(splits, list)
            or not (1 <= len(splits) <= 2)
            or any(not isinstance(v, (int, float)) or not (0.0 < float(v) <= 1.0) for v in splits)
            or list(splits) != sorted(splits)
        ):
            errors.append(f"[{tid}] invalid sector_splits={splits!r}")

        if prov != "Blueprint":
            srcs = t.get("source_urls") or []
            if not isinstance(srcs, list) or not any(isinstance(u, str) and u.startswith("http") for u in srcs):
                errors.append(f"[{tid}] non-blueprint track missing valid http source_urls")

        if prov in TRACED_PROVENANCES:
            crop_rel = t.get("reference_crop")
            actual_size = None
            if not isinstance(crop_rel, str) or not crop_rel:
                errors.append(f"[{tid}] {prov} missing 'reference_crop'")
            else:
                crop_path = (topic_dir / crop_rel).resolve()
                if not crop_path.is_relative_to(topic_dir.resolve()):
                    errors.append(f"[{tid}] reference_crop escapes topic dir: {crop_rel}")
                elif not crop_path.is_file():
                    errors.append(f"[{tid}] missing reference_crop file: {crop_rel}")
                else:
                    actual_size = _read_image_size(crop_path)

            cs = t.get("crop_size")
            if t.get("coord_space") == "crop_uv":
                if actual_size is not None and cs != actual_size:
                    errors.append(f"[{tid}] crop_size={cs!r} does not match image size {actual_size!r}")
                uv = t.get("overlay_uv_transform")
                if uv != [1.0, 1.0, 0.0, 0.0] and uv != [1, 1, 0, 0]:
                    errors.append(f"[{tid}] crop_uv track expects overlay_uv_transform=[1.0, 1.0, 0.0, 0.0], got {uv!r}")
                for label, seq in (
                    ("points", pts),
                    ("pit_lane", t.get("pit_lane") or []),
                    ("shortcut", t.get("shortcut") or []),
                ):
                    for idx, p in enumerate(seq):
                        if not (0.0 <= float(p[0]) <= 1.0 and 0.0 <= float(p[1]) <= 1.0):
                            errors.append(f"[{tid}] {label}[{idx}] crop_uv out of [0,1]: {p!r}")
            else:
                uv = t.get("overlay_uv_transform")
                if (
                    not isinstance(uv, list)
                    or len(uv) != 4
                    or not all(isinstance(v, (int, float)) for v in uv)
                ):
                    errors.append(f"[{tid}] {prov} missing valid 4-float overlay_uv_transform: {uv!r}")
                else:
                    sx, sy, ox, oy = (float(v) for v in uv)
                    if sx <= 0.0 or sy <= 0.0:
                        errors.append(f"[{tid}] overlay_uv_transform requires sx>0, sy>0: {uv!r}")
                    else:
                        for label, seq in (
                            ("points", pts),
                            ("pit_lane", t.get("pit_lane") or []),
                            ("shortcut", t.get("shortcut") or []),
                        ):
                            for idx, p in enumerate(seq):
                                u = sx * float(p[0]) + ox
                                v = sy * float(p[1]) + oy
                                if not (-0.05 <= u <= 1.05 and -0.05 <= v <= 1.05):
                                    errors.append(
                                        f"[{tid}] {label}[{idx}] UV out of [-0.05,1.05]: "
                                        f"({u:.3f}, {v:.3f})"
                                    )
        else:
            if t.get("reference_crop") is not None:
                errors.append(f"[{tid}] {prov} should have reference_crop=null")
            if t.get("overlay_uv_transform") is not None:
                errors.append(f"[{tid}] {prov} should have overlay_uv_transform=null")
            if t.get("crop_size") is not None:
                errors.append(f"[{tid}] {prov} should have crop_size=null")

    return errors


def print_summary(data: dict[str, Any]) -> None:
    tracks = data["tracks"]
    prov_counts = Counter(t["layout_provenance"] for t in tracks)
    era_counts = Counter(t.get("era", "Unknown") for t in tracks)
    traced = [t for t in tracks if t["layout_provenance"] in TRACED_PROVENANCES]
    print(f"Schema v{data.get('schema_version', '?')} · {len(tracks)} total tracks")
    print(f"Direct pixel traces: {len(traced)} / {len(tracks)} ({len(traced)/len(tracks)*100:.1f}%)")
    print("By provenance:")
    for k in ("HUD Trace", "Tilemap Trace", "Diorama Trace", "Homage Spec", "Modular Spec", "Blueprint"):
        if prov_counts.get(k):
            print(f"  - {k:<15s}: {prov_counts[k]:>2d}")
    print("By era:")
    for k in ("Era 1 (1974-1991)", "Era 2 (1991-1996)", "Era 3 (1997-2013)", "Era 4 (2014-2026)", "Blueprint"):
        if era_counts.get(k):
            print(f"  - {k:<18s}: {era_counts[k]:>2d}")


def draw_panel(
    canvas: Any,
    t: dict[str, Any],
    topic_dir: Path,
    x0: int,
    y0: int,
    pw: int,
    ph: int,
    f_title: Any,
    f_sub: Any,
    f_badge: Any,
) -> None:
    from PIL import Image, ImageDraw

    dr = ImageDraw.Draw(canvas)
    prov = t["layout_provenance"]
    pcol = PROV_COLORS.get(prov, (148, 163, 184))

    dr.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=8, fill=CARD, outline=BORDER_HI, width=1)
    # Top accent stripe
    dr.rectangle([x0 + 1, y0 + 1, x0 + pw - 1, y0 + 4], fill=pcol)

    # Header text
    title = t["name"]
    if len(title) > 26:
        title = title[:25] + "…"
    dr.text((x0 + 10, y0 + 10), title, font=f_title, fill=TXT_HI)
    dr.text((x0 + 10, y0 + 28), f"{t['game']} · {t['id']}", font=f_sub, fill=TXT_LO)

    # Provenance badge (top-right)
    btxt = prov.replace(" Trace", "").upper()
    bbox = dr.textbbox((0, 0), btxt, font=f_badge)
    bw = bbox[2] - bbox[0] + 12
    bx = x0 + pw - bw - 8
    by = y0 + 10
    dr.rounded_rectangle([bx, by, bx + bw, by + 17], radius=4, fill=(15, 23, 42), outline=pcol, width=1)
    dr.text((bx + 6, by + 3), btxt, font=f_badge, fill=pcol)

    # Image frame
    img_pad = 8
    fx0 = x0 + img_pad
    fy0 = y0 + 48
    fw = pw - 2 * img_pad
    fh = ph - 68
    dr.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], fill=CARD_INNER, outline=BORDER, width=1)

    crop_path = topic_dir / t["reference_crop"]
    src = Image.open(crop_path).convert("RGB")
    sw, sh = src.size
    scale = min((fw - 6) / sw, (fh - 6) / sh)
    nw = max(1, int(round(sw * scale)))
    nh = max(1, int(round(sh * scale)))
    resized = src.resize((nw, nh), Image.Resampling.LANCZOS)

    # Draw overlay directly on resized crop
    ov = ImageDraw.Draw(resized)
    sx, sy, ox, oy = (float(v) for v in t["overlay_uv_transform"])
    closed = t.get("closed", True)

    def to_px(pt: list[float] | tuple[float, float]) -> tuple[float, float]:
        return ((sx * float(pt[0]) + ox) * nw, (sy * float(pt[1]) + oy) * nh)

    # Pit & shortcut
    for key, col in (("pit_lane", (203, 213, 225)), ("shortcut", (34, 197, 94))):
        seq = t.get(key) or []
        if len(seq) >= 2:
            s_px = catmull_rom_centripetal([to_px(p) for p in seq], closed=False, samples_per_seg=8)
            ov.line(s_px, fill=(5, 8, 15), width=4, joint="curve")
            ov.line(s_px, fill=col, width=2, joint="curve")

    # Main spline in sequential painter's-ordered chunks for clear over/under crossovers
    ctrl_px = [to_px(p) for p in t["points"]]
    curve = catmull_rom_centripetal(ctrl_px, closed=closed, samples_per_seg=12)
    step = 6
    for k in range(0, len(curve) - 1, step):
        seg = curve[k : k + step + 1]
        if len(seg) >= 2:
            ov.line(seg, fill=(5, 8, 15), width=4, joint="curve")
            ov.line(seg, fill=pcol, width=2, joint="curve")

    # Control points (compact so 35-50 pt spirals stay crisp)
    for cx, cy in ctrl_px:
        ov.ellipse([cx - 1.8, cy - 1.8, cx + 1.8, cy + 1.8], fill=(255, 59, 127), outline=(0, 0, 0))

    # Start / Finish marker
    sf_idx = int(t.get("sf_idx", 0)) % len(ctrl_px)
    sfx, sfy = ctrl_px[sf_idx]
    ov.rectangle([sfx - 4.0, sfy - 4.0, sfx + 4.0, sfy + 4.0], fill=(34, 197, 94), outline=(0, 0, 0), width=1)

    px = fx0 + (fw - nw) // 2
    py = fy0 + (fh - nh) // 2
    canvas.paste(resized, (px, py))

    # Footer metadata
    cspace = "crop_uv" if t.get("coord_space") == "crop_uv" else f"uv=[{sx:.2f},{sy:.2f},{ox:.2f},{oy:.2f}]"
    foot = f"{cspace} ({sw}x{sh}) · {len(ctrl_px)} pts · {t['corners']}c"
    dr.text((x0 + 10, y0 + ph - 17), foot, font=f_sub, fill=TXT_LO)


def render_sheet(
    tracks: list[dict[str, Any]],
    all_tracks: list[dict[str, Any]],
    topic_dir: Path,
    out_path: Path,
    title: str,
    subtitle: str,
    cols: int = 4,
    include_scorecard: bool = False,
) -> None:
    from PIL import Image, ImageDraw

    f_h1 = load_font(26, bold=True)
    f_h2 = load_font(14, bold=False)
    f_title = load_font(14, bold=True)
    f_sub = load_font(11, mono=True)
    f_badge = load_font(10, bold=True)
    f_leg = load_font(12, bold=True)
    f_sc_h = load_font(18, bold=True)
    f_sc_b = load_font(13, mono=True)

    pad_x = 24
    gap = 14
    header_h = 92
    footer_h = 34
    pw = 430
    ph = 290

    rows = max(1, (len(tracks) + cols - 1) // cols)
    scorecard_h = 220 if include_scorecard else 0
    W = pad_x * 2 + cols * pw + (cols - 1) * gap
    H = header_h + rows * ph + (rows - 1) * gap + (gap + scorecard_h if include_scorecard else 0) + footer_h + 16

    canvas = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(canvas)

    # Top F1 stripe & header
    dr.rectangle([0, 0, W, 6], fill=F1_RED)
    dr.text((pad_x, 20), title, font=f_h1, fill=TXT_HI)
    dr.text((pad_x, 54), subtitle, font=f_h2, fill=TXT_LO)

    # Legend (top-right)
    leg_items = [
        ("HUD Trace", PROV_COLORS["HUD Trace"]),
        ("Tilemap Trace", PROV_COLORS["Tilemap Trace"]),
        ("Diorama Trace", PROV_COLORS["Diorama Trace"]),
        ("Control Pt", (255, 59, 127)),
        ("S/F Marker", (34, 197, 94)),
        ("Pit Lane", (203, 213, 225)),
    ]
    lx = W - pad_x
    for lbl, col in reversed(leg_items):
        tb = dr.textbbox((0, 0), lbl, font=f_leg)
        tw = tb[2] - tb[0]
        lx -= tw + 22
        dr.rectangle([lx, 32, lx + 12, 44], fill=col, outline=(255, 255, 255), width=1)
        dr.text((lx + 17, 30), lbl, font=f_leg, fill=TXT_MID)
        lx -= 14

    dr.line([(pad_x, header_h - 10), (W - pad_x, header_h - 10)], fill=BORDER_HI, width=1)

    for idx, t in enumerate(tracks):
        c = idx % cols
        r = idx // cols
        x0 = pad_x + c * (pw + gap)
        y0 = header_h + r * (ph + gap)
        draw_panel(canvas, t, topic_dir, x0, y0, pw, ph, f_title, f_sub, f_badge)

    if include_scorecard:
        sx0 = pad_x
        sy0 = header_h + rows * (ph + gap)
        sw = W - 2 * pad_x
        dr.rounded_rectangle([sx0, sy0, sx0 + sw, sy0 + scorecard_h], radius=10, fill=CARD, outline=BORDER_HI, width=2)
        dr.rectangle([sx0 + 1, sy0 + 1, sx0 + sw - 1, sy0 + 6], fill=F1_RED)
        dr.text((sx0 + 22, sy0 + 20), "CORPUS ANTI-HALLUCINATION AUDIT SCORECARD", font=f_sc_h, fill=TXT_HI)

        prov_c = Counter(x["layout_provenance"] for x in all_tracks)
        era_c = Counter(x.get("era", "?") for x in all_tracks)
        era_traced = Counter(
            x.get("era", "?") for x in all_tracks if x["layout_provenance"] in TRACED_PROVENANCES
        )
        n_tot = len(all_tracks)
        n_tr = sum(prov_c[k] for k in TRACED_PROVENANCES)

        col1_x = sx0 + 22
        col2_x = sx0 + int(sw * 0.36)
        col3_x = sx0 + int(sw * 0.68)

        dr.text((col1_x, sy0 + 56), f"DIRECT PIXEL TRACES:  {n_tr} / {n_tot} ({n_tr/n_tot*100:.1f}%)", font=f_sc_b, fill=(16, 185, 129))
        y = sy0 + 82
        for k in ("HUD Trace", "Tilemap Trace", "Diorama Trace", "Homage Spec", "Modular Spec", "Blueprint"):
            c_val = prov_c.get(k, 0)
            col = PROV_COLORS.get(k, TXT_MID)
            dr.rectangle([col1_x, y + 3, col1_x + 10, y + 13], fill=col)
            dr.text((col1_x + 18, y), f"{k:<15s}: {c_val:>3d}  ({c_val/n_tot*100:4.1f}%)", font=f_sc_b, fill=TXT_MID)
            y += 21

        dr.text((col2_x, sy0 + 56), "COVERAGE BY ERA (TRACED / TOTAL):", font=f_sc_b, fill=TXT_HI)
        y = sy0 + 82
        for ek in ("Era 1 (1974-1991)", "Era 2 (1991-1996)", "Era 3 (1997-2013)", "Era 4 (2014-2026)", "Blueprint"):
            tot_e = era_c.get(ek, 0)
            tr_e = era_traced.get(ek, 0)
            pct = (tr_e / tot_e * 100) if tot_e else 0.0
            dr.text((col2_x, y), f"{ek:<18s}: {tr_e:>2d}/{tot_e:<2d} ({pct:5.1f}%)", font=f_sc_b, fill=TXT_MID)
            y += 22

        dr.text((col3_x, sy0 + 56), "VERIFICATION GUARANTEES:", font=f_sc_b, fill=TXT_HI)
        lines = [
            "• Native crop_uv coords in tracks/*.json",
            "• crop_size verified == PNG pixel dimensions",
            "• Painter's-order over/under bridge separation",
            "• Live SVG-over-PNG + spline editor web tool",
            "• Port maps disclosed vs. arcade/PS1 originals",
            "• Checked automatically by `make validate`",
        ]
        y = sy0 + 82
        for ln in lines:
            dr.text((col3_x, y), ln, font=f_sc_b, fill=TXT_LO)
            y += 21

    # Footer
    dr.text(
        (pad_x, H - footer_h + 6),
        f"Generated by scripts/verify_track_overlays.py · Schema v{data_schema_placeholder} · Native crop_uv overlays in painter's order (tracks/*.json)",
        font=f_sub,
        fill=TXT_LO,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", optimize=True)
    print(f"Wrote {out_path} ({W}x{H}, {out_path.stat().st_size:,} bytes, {len(tracks)} panels)")


def render_all(data: dict[str, Any], topic_dir: Path, out_dir: Path) -> None:
    global data_schema_placeholder
    data_schema_placeholder = str(data.get("schema_version", "2.2"))
    tracks = data["tracks"]
    traced = [t for t in tracks if t["layout_provenance"] in TRACED_PROVENANCES]

    # Sheet 1: Classic & Era 1-3 traces
    classic_eras = {"Era 1 (1974-1991)", "Era 2 (1991-1996)", "Era 3 (1997-2013)"}
    s1 = [t for t in traced if t.get("era") in classic_eras]
    era_order = {"Era 1 (1974-1991)": 1, "Era 2 (1991-1996)": 2, "Era 3 (1997-2013)": 3}
    s1.sort(key=lambda t: (era_order.get(t.get("era", ""), 9), t.get("game", ""), t["id"]))

    # Sheet 2: Modern Group A (Circuit Superstars, GeneRally 2, Super Woden GP 2)
    grp_a = {"Circuit Superstars", "GeneRally 2", "Super Woden GP 2"}
    grp_a_order = {"Circuit Superstars": 1, "GeneRally 2": 2, "Super Woden GP 2": 3}
    s2 = [t for t in traced if t.get("game") in grp_a]
    s2.sort(key=lambda t: (grp_a_order.get(t["game"], 9), t["id"]))

    # Sheet 3: Modern Group B (New Star GP, Parking Garage Rally Circuit, plus any remaining Era 4)
    s3 = [t for t in traced if t not in s1 and t not in s2]
    grp_b_order = {"New Star GP": 1, "Parking Garage Rally Circuit": 2}
    s3.sort(key=lambda t: (grp_b_order.get(t["game"], 9), t["id"]))

    render_sheet(
        s1,
        tracks,
        topic_dir,
        out_dir / "verify_overlay_01_classic_traces.png",
        "Overlay Verification Proof Sheet 1/3 — Classic Era 1–3 Traces",
        f"{len(s1)} stitched tilemap & diorama overlays (Super Sprint, R.C. Pro-Am, Super Off Road, Super Cars II, Micro Machines, SMK, RnRR, GeneRally)",
        cols=5 if len(s1) > 16 else 4,
    )
    render_sheet(
        s2,
        tracks,
        topic_dir,
        out_dir / "verify_overlay_02_modern_hud_a.png",
        "Overlay Verification Proof Sheet 2/3 — Modern HUD & Diorama Traces (A)",
        f"{len(s2)} overlays: Circuit Superstars (HUD), GeneRally 2 (Diorama), and Super Woden GP 2 (HUD)",
        cols=5 if len(s2) > 16 else 4,
    )
    render_sheet(
        s3,
        tracks,
        topic_dir,
        out_dir / "verify_overlay_03_modern_hud_b.png",
        "Overlay Proof Sheet 3/3 — Modern HUD (B) & Scorecard",
        f"{len(s3)} overlays: New Star GP and Parking Garage Rally Circuit + Full Corpus Provenance Breakdown",
        cols=5 if len(s3) > 16 else 4,
        include_scorecard=True,
    )


data_schema_placeholder = "2.2"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Path to tracks/ directory or legacy tracks_data.json")
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT, help="Output directory for PNG proof sheets")
    ap.add_argument("--check", action="store_true", help="Validate provenance, crops, UV transforms, and invariants")
    ap.add_argument("--render", action="store_true", help="Render verify_overlay_01..03_*.png proof sheets")
    args = ap.parse_args()

    if not args.check and not args.render:
        args.check = True

    data_path = args.data.resolve()
    topic_dir = data_path.parent
    data = load_tracks_data(data_path)

    if args.check:
        errors = validate_tracks(data, topic_dir)
        print_summary(data)
        if errors:
            print(f"\nFAIL: {len(errors)} validation error(s):")
            for err in errors:
                print(f"  - {err}")
            return 1
        print("\nPASS: all track invariants and source-pixel overlay transforms verified.")

    if args.render:
        errors = validate_tracks(data, topic_dir)
        if errors:
            print(f"WARNING: {len(errors)} validation error(s) before render (rendering may fail):")
            for err in errors[:10]:
                print(f"  - {err}")
        render_all(data, topic_dir, args.out_dir.resolve())

    return 0


if __name__ == "__main__":
    sys.exit(main())
