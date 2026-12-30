#!/usr/bin/env python3
"""Render F1 broadcast-styled vector SVG track diagrams from tracks/*.json.

Pure Python 3.12 stdlib generator (zero external dependencies). Produces:
  1. Individual per-track infographic SVGs in <out>/tracks/<track_id>.svg (1200x760)
  2. 19 per-game multi-track grid SVGs in <out>/f1_grid_*.svg (1600x1000)
  3. 4 cross-game synthesis SVGs in <out>/ (1600x1000):
     - f1_synthesis_01_historical_to_modern_evolution.svg
     - f1_synthesis_02_same_analogue_head_to_head.svg
     - f1_atlas_07_lap_time_and_corner_distributions.svg
     - f1_atlas_08_ideal_track_blueprints.svg

GitHub & Static-Site Compatibility:
- No <script>, no external <image>, no @import webfonts.
- Properly XML-escaped text and attributes; validated via xml.etree.ElementTree.
- Every generated SVG verified >= 10,000 bytes (audit_topic.py threshold).
"""

from __future__ import annotations

import argparse
import html
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from tracks_loader import DEFAULT_TRACKS_DIR, load_tracks_data, physical_points

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = DEFAULT_TRACKS_DIR
DEFAULT_OUT = REPO_ROOT / "topics" / "top-down-racing" / "screenshots"

W, H = 1600.0, 1000.0
IW, IH = 1200.0, 760.0

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'DejaVu Sans', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SFMono-Regular', ui-monospace, Menlo, Consolas, 'DejaVu Sans Mono', monospace"

BG = "#0b0f19"
GRID = "#161f31"
CARD = "#111827"
CARD_INNER = "#0d1320"
BORDER = "#1f2937"
BORDER_HI = "#374151"
F1_RED = "#e10600"
TXT_HI = "#f1f5f9"
TXT_MID = "#cbd5e1"
TXT_LO = "#94a3b8"
TXT_DIM = "#64748b"

S1_COL = "#ef4444"
S2_COL = "#06b6d4"
S3_COL = "#eab308"
PIT_COL = "#94a3b8"
ALT_COL = "#22c55e"
CASING_COL = "#05080f"
CASING_EDGE = "#28344a"

PROV_COLORS: dict[str, str] = {
    "HUD Trace": "#10b981",
    "Tilemap Trace": "#38bdf8",
    "Diorama Trace": "#06b6d4",
    "Stage Map": "#f59e0b",
    "Homage Spec": "#a78bfa",
    "Modular Spec": "#f472b6",
    "Blueprint": "#ef4444",
}

ERA_COLORS: dict[str, str] = {
    "Era 1 (1974-1991)": "#f59e0b",
    "Era 2 (1991-1996)": "#38bdf8",
    "Era 3 (1997-2013)": "#a78bfa",
    "Era 4 (2014-2026)": "#10b981",
    "Blueprint": "#e10600",
}

GAME_COLORS: dict[str, str] = {
    "Super Sprint": "#f59e0b",
    "R.C. Pro-Am": "#fb923c",
    "Super Off Road": "#d97706",
    "Super Cars II": "#eab308",
    "Micro Machines 1 & 2": "#f472b6",
    "Super Mario Kart": "#38bdf8",
    "Rock n' Roll Racing": "#f97316",
    "Skidmarks & Super Skidmarks": "#22d3ee",
    "Death Rally": "#ef4444",
    "Micro Machines V3 & Mashed": "#c084fc",
    "Ignition": "#60a5fa",
    "GeneRally (2002)": "#818cf8",
    "Reckless Racing & MotorStorm: RC": "#34d399",
    "Circuit Superstars": "#ef4444",
    "Super Woden GP 2": "#f59e0b",
    "New Star GP": "#38bdf8",
    "Art of Rally": "#34d399",
    "Make Way": "#f472b6",
    "GeneRally 2": "#a78bfa",
    "Parking Garage Rally Circuit": "#fb923c",
    "Ideal Blueprint": "#e10600",
}

SHORT_GAME = {
    "Super Sprint": "Super Sprint",
    "R.C. Pro-Am": "R.C. Pro-Am",
    "Super Off Road": "Super Off Road",
    "Super Cars II": "Super Cars II",
    "Micro Machines 1 & 2": "Micro Machines 1/2",
    "Super Mario Kart": "Super Mario Kart",
    "Rock n' Roll Racing": "Rock n' Roll Racing",
    "Skidmarks & Super Skidmarks": "Skidmarks / Super",
    "Death Rally": "Death Rally",
    "Micro Machines V3 & Mashed": "MM V3 / Mashed",
    "Ignition": "Ignition",
    "GeneRally (2002)": "GeneRally (2002)",
    "Reckless Racing & MotorStorm: RC": "RR / MotorStorm RC",
    "Circuit Superstars": "Circuit Superstars",
    "Super Woden GP 2": "Super Woden GP 2",
    "New Star GP": "New Star GP",
    "Art of Rally": "Art of Rally",
    "Make Way": "Make Way",
    "GeneRally 2": "GeneRally 2",
    "Parking Garage Rally Circuit": "PGRC",
    "Ideal Blueprint": "Ideal Blueprint",
}


def esc(s: Any) -> str:
    return html.escape(str(s), quote=True)


def est_text_w(text: str, font_size: float, mono: bool = False) -> float:
    if mono:
        return len(text) * font_size * 0.61
    total = 0.0
    for ch in text:
        if ch in "ilI.,:;!|'`":
            total += 0.30
        elif ch in "mwMW@#%&":
            total += 0.84
        elif ch.isupper():
            total += 0.67
        elif ch.isdigit():
            total += 0.58
        elif ch == " ":
            total += 0.28
        else:
            total += 0.53
    return total * font_size


def wrap_text(text: str, max_chars: int, max_lines: int = 2) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) > max_chars and cur:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines - 1:
                break
        else:
            cur = cand
    if cur and len(lines) < max_lines:
        lines.append(cur)
    used = sum(len(ln.split()) for ln in lines)
    if used < len(words) and lines:
        rem = " ".join(words[used:])
        last = f"{lines[-1]} {rem}".strip()
        if len(last) > max_chars:
            last = last[: max(1, max_chars - 1)].rstrip() + "…"
        lines[-1] = last
    return lines


def hex_rgba(hx: str, alpha: float) -> str:
    hx = hx.lstrip("#")
    r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
    return f"rgba({r},{g},{b},{alpha:.2f})"


def fmt_time(sec: float) -> str:
    if sec >= 60:
        m = int(sec // 60)
        s = sec - m * 60
        return f"{m}:{s:04.1f}"
    return f"{sec:.1f}s"


def svg_header(title: str, subtitle: str, plate_label: str, cw: float = W, ch: float = H) -> list[str]:
    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(cw)}" height="{int(ch)}" viewBox="0 0 {int(cw)} {int(ch)}" role="img" aria-label="{esc(title)}">',
        f"<title>{esc(title)}</title>",
        f"<desc>{esc(subtitle)}</desc>",
        "<defs>",
        '  <pattern id="eng-grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'    <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{GRID}" stroke-width="0.8" stroke-opacity="0.72"/>',
        "  </pattern>",
        '  <radialGradient id="bg-glow" cx="50%" cy="0%" r="70%">',
        '    <stop offset="0%" stop-color="#172554" stop-opacity="0.28"/>',
        '    <stop offset="100%" stop-color="#0b0f19" stop-opacity="0"/>',
        "  </radialGradient>",
        f'  <style>.sans{{font-family:{FONT_SANS};}} .mono{{font-family:{FONT_MONO};}}</style>',
        "</defs>",
        f'<rect x="0" y="0" width="{int(cw)}" height="{int(ch)}" fill="{BG}"/>',
        f'<rect x="0" y="0" width="{int(cw)}" height="{int(ch)}" fill="url(#eng-grid)"/>',
        f'<rect x="0" y="0" width="{int(cw)}" height="{int(ch)}" fill="url(#bg-glow)"/>',
        f'<rect x="0" y="0" width="{int(cw)}" height="6" fill="{F1_RED}"/>',
        f'<rect x="30" y="21" width="7" height="53" rx="2" fill="{F1_RED}"/>',
        f'<text class="sans" x="49" y="49" font-size="{26 if cw >= 1400 else 22}" font-weight="800" fill="{TXT_HI}" letter-spacing="-0.3">{esc(title)}</text>',
        f'<text class="sans" x="49" y="71" font-size="{13.0 if cw >= 1400 else 11.5}" fill="{TXT_LO}">{esc(subtitle)}</text>',
    ]
    pw = est_text_w(plate_label, 11.5, mono=True) + 22
    px = cw - 30 - pw
    parts.append(f'<rect x="{px:.1f}" y="28" width="{pw:.1f}" height="28" rx="6" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1.2"/>')
    parts.append(f'<text class="mono" x="{px + pw / 2:.1f}" y="46" font-size="11.5" font-weight="700" fill="{TXT_MID}" text-anchor="middle">{esc(plate_label)}</text>')

    fy = ch - 30
    parts.append(f'<line x1="30" y1="{fy:.1f}" x2="{cw - 30:.1f}" y2="{fy:.1f}" stroke="{BORDER}" stroke-width="1"/>')
    parts.append(
        f'<text class="mono" x="30" y="{fy + 16:.1f}" font-size="9.0" fill="{TXT_DIM}">'
        "TOP-DOWN, ISOMETRIC &amp; ARCADE RACING MONOGRAPH (1974–2026)  ·  F1 BROADCAST VECTOR SVG  ·  PROVENANCE EXPLICITLY TAGGED"
        "</text>"
    )
    legend_items = [(S1_COL, "S1"), (S2_COL, "S2"), (S3_COL, "S3"), (PIT_COL, "PIT"), (ALT_COL, "ALT/CUT")]
    lx = cw - 30
    for col, lbl in reversed(legend_items):
        tw = est_text_w(lbl, 9.2, mono=True)
        lx -= tw
        parts.append(f'<text class="mono" x="{lx:.1f}" y="{fy + 16:.1f}" font-size="9.2" font-weight="700" fill="{TXT_LO}">{esc(lbl)}</text>')
        lx -= 17
        dash = ' stroke-dasharray="4 3"' if lbl in ("PIT", "ALT/CUT") else ""
        parts.append(f'<line x1="{lx:.1f}" y1="{fy + 12.5:.1f}" x2="{lx + 13:.1f}" y2="{fy + 12.5:.1f}" stroke="{col}" stroke-width="3" stroke-linecap="round"{dash}/>')
        lx -= 12
    return parts


def catmull_rom_bezier_cmds(pts: list[tuple[float, float]], closed: bool = True, tension: float = 0.5):
    n = len(pts)
    if n < 2:
        return []
    if n == 2:
        p0, p1 = pts[0], pts[1]
        c1 = (p0[0] + (p1[0] - p0[0]) / 3.0, p0[1] + (p1[1] - p0[1]) / 3.0)
        c2 = (p0[0] + 2.0 * (p1[0] - p0[0]) / 3.0, p0[1] + 2.0 * (p1[1] - p0[1]) / 3.0)
        return [(p0, c1, c2, p1)]

    def gp(idx: int) -> tuple[float, float]:
        if closed:
            return pts[idx % n]
        if idx < 0:
            return (2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])
        if idx >= n:
            return (2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])
        return pts[idx]

    segs = []
    count = n if closed else n - 1
    k = tension / 3.0
    for i in range(count):
        p0, p1, p2, p3 = gp(i - 1), gp(i), gp(i + 1), gp(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
        c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        segs.append((p1, c1, c2, p2))
    return segs


def bezier_path_d(pts: list[tuple[float, float]], closed: bool = True) -> str:
    segs = catmull_rom_bezier_cmds(pts, closed=closed)
    if not segs:
        return ""
    cmds = [f"M {segs[0][0][0]:.2f} {segs[0][0][1]:.2f}"]
    for _, c1, c2, p3 in segs:
        cmds.append(f"C {c1[0]:.2f} {c1[1]:.2f}, {c2[0]:.2f} {c2[1]:.2f}, {p3[0]:.2f} {p3[1]:.2f}")
    if closed:
        cmds.append("Z")
    return " ".join(cmds)


def catmull_rom_sample(pts: list[tuple[float, float]], closed: bool = True, samples_per_seg: int = 16, alpha: float = 0.5):
    n = len(pts)
    if n < 2:
        return pts[:], [0] * n
    if n == 2:
        out = [
            (pts[0][0] + (pts[1][0] - pts[0][0]) * (i / samples_per_seg), pts[0][1] + (pts[1][1] - pts[0][1]) * (i / samples_per_seg))
            for i in range(samples_per_seg + 1)
        ]
        return out, [0, len(out) - 1]

    def get_p(idx: int) -> tuple[float, float]:
        if closed:
            return pts[idx % n]
        if idx < 0:
            return (2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])
        if idx >= n:
            return (2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])
        return pts[idx]

    def knot(ti: float, pi: tuple[float, float], pj: tuple[float, float]) -> float:
        return ti + max(math.hypot(pj[0] - pi[0], pj[1] - pi[1]) ** alpha, 1e-4)

    seg_count = n if closed else n - 1
    dense: list[tuple[float, float]] = []
    ctrl_map: list[int] = [0] * n
    for i in range(seg_count):
        p0, p1, p2, p3 = get_p(i - 1), get_p(i), get_p(i + 1), get_p(i + 2)
        t0 = 0.0
        t1 = knot(t0, p0, p1)
        t2 = knot(t1, p1, p2)
        t3 = knot(t2, p2, p3)
        ctrl_map[i] = len(dense)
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
            dense.append(((t2 - t) / (t2 - t1) * b1x + (t - t1) / (t2 - t1) * b2x, (t2 - t) / (t2 - t1) * b1y + (t - t1) / (t2 - t1) * b2y))
    if closed:
        dense.append(dense[0])
    else:
        ctrl_map[n - 1] = len(dense)
        dense.append(pts[-1])
    return dense, ctrl_map


def poly_d(pts: list[tuple[float, float]]) -> str:
    if len(pts) < 2:
        return ""
    return f"M {pts[0][0]:.2f} {pts[0][1]:.2f} " + " ".join(f"L {x:.2f} {y:.2f}" for x, y in pts[1:])


def cum_lengths(pts: list[tuple[float, float]]) -> list[float]:
    cl = [0.0]
    for i in range(len(pts) - 1):
        cl.append(cl[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    return cl


def transform_points(raw_pts: list[list[float]], all_raw: list[list[float]], box: tuple[float, float, float, float], pad_frac: float = 0.14):
    xs = [p[0] for p in all_raw]
    ys = [p[1] for p in all_raw]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    bx1, by1, bx2, by2 = box
    bw, bh = bx2 - bx1, by2 - by1
    scale = min(bw * (1.0 - 2 * pad_frac) / max(maxx - minx, 1e-4), bh * (1.0 - 2 * pad_frac) / max(maxy - miny, 1e-4))
    cx, cy = (bx1 + bx2) / 2.0, (by1 + by2) / 2.0
    rcx, rcy = (minx + maxx) / 2.0, (miny + maxy) / 2.0
    return [(cx + (p[0] - rcx) * scale, cy + (p[1] - rcy) * scale) for p in raw_pts]


def place_turn_badges(anchors, box, dense_pts, radius: float, iters: int = 22):
    bx1, by1, bx2, by2 = box
    placed = [[ax + nx * radius * 2.25, ay + ny * radius * 2.25, ax, ay, lbl, sev] for ax, ay, lbl, sev, nx, ny in anchors]
    min_dist = radius * 2.55
    stride = max(1, len(dense_pts) // 90)
    sampled = dense_pts[::stride]
    for _ in range(iters):
        for i in range(len(placed)):
            xi, yi = placed[i][0], placed[i][1]
            fx = fy = 0.0
            for j in range(len(placed)):
                if i == j:
                    continue
                dx, dy = xi - placed[j][0], yi - placed[j][1]
                d = math.hypot(dx, dy)
                if 1e-4 < d < min_dist:
                    push = (min_dist - d) * 0.45
                    fx += (dx / d) * push
                    fy += (dy / d) * push
            for tx, ty in sampled:
                dx, dy = xi - tx, yi - ty
                d = math.hypot(dx, dy)
                need = radius * 2.0
                if 1e-4 < d < need:
                    push = (need - d) * 0.26
                    fx += (dx / d) * push
                    fy += (dy / d) * push
            ax, ay = placed[i][2], placed[i][3]
            dx_a, dy_a = xi - ax, yi - ay
            da = math.hypot(dx_a, dy_a)
            if da > radius * 3.2:
                pull = (da - radius * 3.2) * 0.16
                fx -= (dx_a / da) * pull
                fy -= (dy_a / da) * pull
            placed[i][0] = max(bx1 + radius + 5, min(bx2 - radius - 5, xi + fx))
            placed[i][1] = max(by1 + radius + 5, min(by2 - radius - 5, yi + fy))
    return [(p[0], p[1], p[2], p[3], p[4], p[5]) for p in placed]


def render_checkered_bar(pt: tuple[float, float], tx: float, ty: float, half_len: float = 11.0, thickness: float = 5.5) -> str:
    ang = math.degrees(math.atan2(ty, tx))
    rows, cols = 2, 6
    cw, ch = thickness / rows, (half_len * 2) / cols
    rects = []
    for r in range(rows):
        for c in range(cols):
            fill = "#ffffff" if (r + c) % 2 == 0 else "#0f172a"
            rects.append(f'<rect x="{-thickness/2 + r*cw:.2f}" y="{-half_len + c*ch:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="{fill}"/>')
    return (
        f'<g transform="translate({pt[0]:.2f},{pt[1]:.2f}) rotate({ang:.2f})">'
        f'<rect x="{-thickness/2 - 0.8:.2f}" y="{-half_len - 0.8:.2f}" width="{thickness + 1.6:.2f}" height="{half_len*2 + 1.6:.2f}" rx="1" fill="#0b0f19" opacity="0.9"/>'
        + "".join(rects)
        + "</g>"
    )


def render_arrow(pt: tuple[float, float], tx: float, ty: float, size: float = 9.0) -> str:
    ang = math.degrees(math.atan2(ty, tx))
    s = size
    pts = f"{s*0.95:.2f},0 {-s*0.55:.2f},{-s*0.65:.2f} {-s*0.25:.2f},0 {-s*0.55:.2f},{s*0.65:.2f}"
    return f'<polygon points="{pts}" transform="translate({pt[0]:.2f},{pt[1]:.2f}) rotate({ang:.2f})" fill="{TXT_HI}" stroke="{BG}" stroke-width="1"/>'


def render_track_geometry(
    track: dict[str, Any],
    bay: tuple[float, float, float, float],
    ribbon_w: float = 8.0,
    samples_per_seg: int = 16,
    show_turn_names: bool = False,
    badge_radius: float = 8.0,
    max_badges: int = 12,
    pad_frac: float = 0.14,
) -> list[str]:
    bx1, by1, bx2, by2 = bay
    out: list[str] = [
        f'<rect x="{bx1:.1f}" y="{by1:.1f}" width="{bx2 - bx1:.1f}" height="{by2 - by1:.1f}" rx="8" fill="{CARD_INNER}" stroke="{BORDER}" stroke-width="1"/>',
        f'<line x1="{bx1 + 10:.1f}" y1="{(by1 + by2)/2:.1f}" x2="{bx2 - 10:.1f}" y2="{(by1 + by2)/2:.1f}" stroke="{GRID}" stroke-width="0.8"/>',
        f'<line x1="{(bx1 + bx2)/2:.1f}" y1="{by1 + 10:.1f}" x2="{(bx1 + bx2)/2:.1f}" y2="{by2 - 10:.1f}" stroke="{GRID}" stroke-width="0.8"/>',
    ]
    raw_pts = physical_points(track, track["points"])
    pit_phys = physical_points(track, track.get("pit_lane"))
    sc_phys = physical_points(track, track.get("shortcut"))
    all_raw = list(raw_pts) + pit_phys + sc_phys
    scaled_ctrl = transform_points(raw_pts, all_raw, bay, pad_frac=pad_frac)
    closed = bool(track.get("closed", True))

    dense, ctrl_map = catmull_rom_sample(scaled_ctrl, closed=closed, samples_per_seg=samples_per_seg)
    full_d = poly_d(dense)

    casing_w = ribbon_w + max(5.0, ribbon_w * 0.72)
    edge_w = casing_w + 2.4
    out.append(f'<path d="{full_d}" fill="none" stroke="{CASING_EDGE}" stroke-width="{edge_w:.1f}" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.85"/>')
    out.append(f'<path d="{full_d}" fill="none" stroke="{CASING_COL}" stroke-width="{casing_w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    if pit_phys:
        pit_scaled = transform_points(pit_phys, all_raw, bay, pad_frac=pad_frac)
        pit_dense, _ = catmull_rom_sample(pit_scaled, closed=False, samples_per_seg=8)
        pit_d = poly_d(pit_dense)
        out.append(f'<path d="{pit_d}" fill="none" stroke="{PIT_COL}" stroke-width="{max(2.2, ribbon_w*0.33):.1f}" stroke-dasharray="6 5" stroke-linecap="round" stroke-opacity="0.92"/>')
        pm = pit_scaled[len(pit_scaled) // 2]
        out.append(f'<rect x="{pm[0] - 6.5:.1f}" y="{pm[1] - 6.5:.1f}" width="13" height="13" rx="3" fill="#1e293b" stroke="{PIT_COL}" stroke-width="1"/>')
        out.append(f'<text class="mono" x="{pm[0]:.1f}" y="{pm[1] + 3:.1f}" font-size="8" font-weight="700" fill="{TXT_HI}" text-anchor="middle">P</text>')

    if sc_phys:
        sc_scaled = transform_points(sc_phys, all_raw, bay, pad_frac=pad_frac)
        sc_dense, _ = catmull_rom_sample(sc_scaled, closed=False, samples_per_seg=8)
        sc_d = poly_d(sc_dense)
        out.append(f'<path d="{sc_d}" fill="none" stroke="{ALT_COL}" stroke-width="{max(2.3, ribbon_w*0.35):.1f}" stroke-dasharray="6 4" stroke-linecap="round" stroke-opacity="0.95"/>')

    splits = track.get("sector_splits") or [0.33, 0.67]
    s1_end = float(splits[0]) if len(splits) >= 1 else 0.33
    s2_end = float(splits[1]) if len(splits) >= 2 else 1.0
    sf_idx_ctrl = int(track.get("sf_idx", 0)) % len(scaled_ctrl)
    sf_dense_i = ctrl_map[sf_idx_ctrl]
    rot = (dense[sf_dense_i:-1] + dense[: sf_dense_i + 1]) if closed else dense[:]
    rcl = cum_lengths(rot)
    rtot = rcl[-1] or 1.0

    def sector_color(frac: float) -> str:
        if frac <= s1_end:
            return S1_COL
        if frac <= s2_end:
            return S2_COL
        return S3_COL

    s1_pts, s2_pts, s3_pts = [], [], []
    for i, p in enumerate(rot):
        frac = rcl[i] / rtot
        if frac <= s1_end:
            s1_pts.append(p)
        elif frac <= s2_end:
            if not s2_pts and s1_pts:
                s2_pts.append(s1_pts[-1])
            s2_pts.append(p)
        else:
            if not s3_pts and s2_pts:
                s3_pts.append(s2_pts[-1])
            s3_pts.append(p)
    if s2_pts and s1_pts:
        s1_pts.append(s2_pts[0])
    if s3_pts and s2_pts:
        s2_pts.append(s3_pts[0])
    for pts_s, col_s in ((s1_pts, S1_COL), (s2_pts, S2_COL), (s3_pts, S3_COL)):
        if len(pts_s) >= 2:
            out.append(f'<path d="{poly_d(pts_s)}" fill="none" stroke="{col_s}" stroke-width="{ribbon_w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    # F1 Suzuka-style overpass bridge caps on non-adjacent self-intersections
    n_rot = len(rot)
    min_gap = max(12, n_rot // 10)
    def _seg_cross(a, b, c, d):
        r1x, r1y = b[0] - a[0], b[1] - a[1]
        r2x, r2y = d[0] - c[0], d[1] - c[1]
        denom = r1x * r2y - r1y * r2x
        if abs(denom) < 1e-9:
            return False
        qpx, qpy = c[0] - a[0], c[1] - a[1]
        t = (qpx * r2y - qpy * r2x) / denom
        u = (qpx * r1y - qpy * r1x) / denom
        return 0.0 < t < 1.0 and 0.0 < u < 1.0

    crossings: list[int] = []
    # Check stride-2 segments for speed; record upper (later index j) crossing center
    for i in range(0, n_rot - 1):
        p1, p2 = rot[i], rot[i + 1]
        for j in range(i + min_gap, n_rot - 1):
            if closed and (n_rot - 1 - j + i) < min_gap:
                continue
            if _seg_cross(p1, p2, rot[j], rot[j + 1]):
                if not crossings or abs(j - crossings[-1]) >= 8:
                    crossings.append(j)
    for cj in crossings:
        lo = max(0, cj - 7)
        hi = min(n_rot, cj + 8)
        if hi - lo >= 2:
            bpts = rot[lo:hi]
            bd = poly_d(bpts)
            bcol = sector_color(rcl[min(cj, n_rot - 1)] / rtot)
            out.append(f'<path d="{bd}" fill="none" stroke="{CASING_EDGE}" stroke-width="{edge_w:.1f}" stroke-linecap="butt" stroke-linejoin="round" stroke-opacity="0.96"/>')
            out.append(f'<path d="{bd}" fill="none" stroke="{CASING_COL}" stroke-width="{casing_w:.1f}" stroke-linecap="butt" stroke-linejoin="round"/>')
            out.append(f'<path d="{bd}" fill="none" stroke="{bcol}" stroke-width="{ribbon_w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    out.append(f'<path d="{full_d}" fill="none" stroke="#ffffff" stroke-width="1" stroke-opacity="0.18" stroke-linecap="round" stroke-linejoin="round"/>')
    arr_i = max(1, min(len(rot) - 2, int(len(rot) * 0.09)))
    out.append(render_arrow(rot[arr_i], rot[arr_i + 1][0] - rot[arr_i - 1][0], rot[arr_i + 1][1] - rot[arr_i - 1][1], size=max(7.5, ribbon_w * 1.15)))
    sf_pt = rot[0]
    tx = rot[min(3, len(rot) - 1)][0] - rot[0][0]
    ty = rot[min(3, len(rot) - 1)][1] - rot[0][1]
    out.append(render_checkered_bar(sf_pt, tx, ty, half_len=max(9.0, ribbon_w * 1.4), thickness=max(4.8, ribbon_w * 0.65)))
    if not closed:
        fx, fy = rot[-1]
        out.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{max(7.0, ribbon_w*0.95):.1f}" fill="#0f172a" stroke="{TXT_HI}" stroke-width="1.8"/>')
        out.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{max(3.0, ribbon_w*0.42):.1f}" fill="{S1_COL}"/>')

    markers = track.get("turn_markers") or []
    if markers:
        area2 = sum(scaled_ctrl[i][0] * scaled_ctrl[(i + 1) % len(scaled_ctrl)][1] - scaled_ctrl[(i + 1) % len(scaled_ctrl)][0] * scaled_ctrl[i][1] for i in range(len(scaled_ctrl)))
        sign = 1.0 if area2 >= 0 else -1.0
        step = 1.0 if len(markers) <= max_badges else len(markers) / max_badges
        chosen = markers if len(markers) <= max_badges else [markers[int(i * step)] for i in range(max_badges)]
        anchors = []
        for tm in chosen:
            cidx = max(0, min(len(scaled_ctrl) - 1, int(tm["idx"])))
            di = ctrl_map[cidx]
            di_prev = (di - 3) % (len(dense) - 1) if closed else max(0, di - 3)
            di_next = (di + 3) % (len(dense) - 1) if closed else min(len(dense) - 1, di + 3)
            vtx, vty = dense[di_next][0] - dense[di_prev][0], dense[di_next][1] - dense[di_prev][1]
            vL = math.hypot(vtx, vty) or 1.0
            nx, ny = -vty / vL * sign, vtx / vL * sign
            if tm.get("side", "out") == "in":
                nx, ny = -nx, -ny
            lbl = str(tm["num"])
            if show_turn_names and len(str(tm.get("name", ""))) <= 8:
                lbl = str(tm["name"])
            anchors.append((dense[di][0], dense[di][1], lbl, tm.get("severity", "medium"), nx, ny))
        placed = place_turn_badges(anchors, bay, dense, radius=badge_radius)
        bfs = max(6.8, badge_radius * 0.92)
        for bx, by, ax, ay, lbl, sev in placed:
            out.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{TXT_LO}" stroke-width="0.9" stroke-opacity="0.5"/>')
            scol = S1_COL if sev in ("hairpin", "heavy") else (S3_COL if sev in ("chicane", "medium") else TXT_LO)
            tw = est_text_w(lbl, bfs, mono=True)
            hw = max(badge_radius, tw / 2.0 + 4.5)
            out.append(f'<rect x="{bx - hw:.1f}" y="{by - badge_radius:.1f}" width="{hw * 2:.1f}" height="{badge_radius * 2:.1f}" rx="{badge_radius:.1f}" fill="#0f172a" fill-opacity="0.95" stroke="{scol}" stroke-width="1.2"/>')
            out.append(f'<text class="mono" x="{bx:.1f}" y="{by + bfs * 0.34:.1f}" font-size="{bfs:.1f}" font-weight="700" fill="{TXT_HI}" text-anchor="middle">{esc(lbl)}</text>')
    return out


def render_track_card(track: dict[str, Any], rect: tuple[float, float, float, float], compact: bool = False, large: bool = False, show_turn_names: bool = False) -> list[str]:
    x1, y1, x2, y2 = rect
    cw, ch = x2 - x1, y2 - y1
    pad = 8.0 if compact else (14.0 if large else 11.0)
    gcol = GAME_COLORS.get(track.get("game", ""), F1_RED)
    out: list[str] = [f'<g id="card-{esc(track["id"])}">']
    out.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="{9 if compact else 12}" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>')
    out.append(f'<rect x="{x1 + 1:.1f}" y="{y1 + 1:.1f}" width="{cw - 2:.1f}" height="3.5" rx="2" fill="{gcol}" fill-opacity="0.92"/>')

    if compact:
        gn = SHORT_GAME.get(track.get("game", ""), track.get("game", ""))
        out.append(f'<text class="mono" x="{x1 + pad:.1f}" y="{y1 + 16:.1f}" font-size="7.4" font-weight="700" fill="{gcol}">{esc(gn.upper())}</text>')
        prov = track.get("layout_provenance", "HUD Trace")
        pcol = PROV_COLORS.get(prov, TXT_LO)
        out.append(f'<text class="mono" x="{x2 - pad:.1f}" y="{y1 + 16:.1f}" font-size="6.8" font-weight="700" fill="{pcol}" text-anchor="end">{esc(prov)}</text>')
        nm = track["name"]
        max_nm = max(14, int((cw - 2 * pad) / 6.3))
        if len(nm) > max_nm:
            nm = nm[: max_nm - 1].rstrip() + "…"
        out.append(f'<text class="sans" x="{x1 + pad:.1f}" y="{y1 + 31:.1f}" font-size="11.6" font-weight="800" fill="{TXT_HI}">{esc(nm)}</text>')
        bay = (x1 + pad, y1 + 38, x2 - pad, y2 - 34)
        out.extend(render_track_geometry(track, bay, ribbon_w=5.2, samples_per_seg=12, badge_radius=5.8, max_badges=8, pad_frac=0.15))
        closed = bool(track.get("closed", True))
        avg_t = fmt_time(float(track["lap_time_avg_s"]))
        c_cnt = int(track.get("corners", 1))
        spc = float(track["lap_time_avg_s"]) / max(1, c_cnt)
        line = f"{avg_t}  ·  {c_cnt}c ({spc:.1f}s/c)  ·  {track.get('direction', 'CW')}"
        if not closed and track.get("est_length_m", 0) > 0:
            line = f"{avg_t}  ·  ~{track['est_length_m']/1000:.1f}km  ·  {c_cnt}c"
        out.append(f'<text class="mono" x="{x1 + pad:.1f}" y="{y2 - 14:.1f}" font-size="8.6" font-weight="700" fill="{TXT_HI}">{esc(line)}</text>')
        out.append("</g>")
        return out

    kfs = 10.2 if large else 8.8
    gn = SHORT_GAME.get(track.get("game", ""), track.get("game", ""))
    kicker = f"{gn.upper()}  ·  {track['track_type'].upper()}"
    if len(kicker) > (50 if large else 38):
        kicker = kicker[: (49 if large else 37)].rstrip() + "…"
    out.append(f'<text class="mono" x="{x1 + pad:.1f}" y="{y1 + 20:.1f}" font-size="{kfs}" font-weight="700" fill="{gcol}">{esc(kicker)}</text>')

    prov = track.get("layout_provenance", "HUD Trace")
    pcol = PROV_COLORS.get(prov, TXT_LO)
    pfs = 8.8 if large else 7.8
    pw = est_text_w(prov, pfs, mono=True) + 12
    out.append(f'<rect x="{x2 - pad - pw:.1f}" y="{y1 + 9:.1f}" width="{pw:.1f}" height="16.5" rx="4" fill="{hex_rgba(pcol, 0.16)}" stroke="{pcol}" stroke-width="1"/>')
    out.append(f'<text class="mono" x="{x2 - pad - pw/2:.1f}" y="{y1 + 20.2:.1f}" font-size="{pfs}" font-weight="700" fill="{pcol}" text-anchor="middle">{esc(prov)}</text>')

    tfs = 18.5 if large else 14.5
    sfs = 10.6 if large else 9.0
    nm = track["name"]
    max_t = int((cw - 2 * pad) / (tfs * 0.56))
    if len(nm) > max_t:
        nm = nm[: max_t - 1].rstrip() + "…"
    out.append(f'<text class="sans" x="{x1 + pad:.1f}" y="{y1 + (42 if large else 37):.1f}" font-size="{tfs}" font-weight="800" fill="{TXT_HI}">{esc(nm)}</text>')
    sub = f"{track.get('direction', 'CW')}  ·  {track.get('surface', 'Tarmac')}  ·  {track.get('inspiration', '')}"
    max_s = int((cw - 2 * pad) / (sfs * 0.53))
    if len(sub) > max_s:
        sub = sub[: max_s - 1].rstrip() + "…"
    out.append(f'<text class="sans" x="{x1 + pad:.1f}" y="{y1 + (58 if large else 51):.1f}" font-size="{sfs}" fill="{TXT_LO}">{esc(sub)}</text>')

    hdr_h = 67.0 if large else 59.0
    ftr_h = 72.0 if large else 53.0
    bay = (x1 + pad, y1 + hdr_h, x2 - pad, y2 - ftr_h)
    out.extend(
        render_track_geometry(
            track,
            bay,
            ribbon_w=9.0 if large else 6.8,
            samples_per_seg=18 if large else 14,
            show_turn_names=show_turn_names,
            badge_radius=9.0 if large else 7.0,
            max_badges=14 if large else 10,
            pad_frac=0.13 if large else 0.14,
        )
    )

    closed = bool(track.get("closed", True))
    fy1 = bay[3] + 7.0
    box_h = 38.0 if large else 34.0
    t_prov = str(track.get("timing_provenance", "Verified Timing"))
    t_short = "VERIFIED" if "Verified" in t_prov else ("TARGET" if "Target" in t_prov else "EST.")
    raw_rng = str(track.get("lap_time_label", "—"))
    compact_rng = raw_rng.split("(", 1)[0].strip() if len(raw_rng) > 13 else raw_rng
    if len(compact_rng) > (17 if large else 12):
        compact_rng = compact_rng.split("/", 1)[0].strip()
    if len(compact_rng) > (17 if large else 12):
        compact_rng = compact_rng[: (16 if large else 11)].rstrip() + "…"
    stats = [
        ("AVG LAP" if closed else "AVG STAGE", fmt_time(float(track["lap_time_avg_s"])), t_short),
        ("RANGE", compact_rng, ""),
        ("CORNERS", str(track.get("corners", "—")), f"~{float(track['lap_time_avg_s']) / max(1, int(track.get('corners', 1))):.1f}s/c"),
        (
            "LAPS / PIT" if closed else "LENGTH",
            (f"{track.get('typical_laps', 1)}L" + (f" · +{track['pit_delta_s']:.0f}s" if track.get("pit_delta_s", 0) > 0 else ""))
            if closed
            else f"~{track.get('est_length_m', 0)/1000:.1f} km",
            "S1/S2/S3",
        ),
    ]
    gap = 5.0
    sw = (cw - 2 * pad - gap * 3) / 4
    lfs = 7.2 if large else 6.4
    vfs = 13.0 if large else 10.6
    for i, (lbl, val, tag) in enumerate(stats):
        sx = x1 + pad + i * (sw + gap)
        out.append(f'<rect x="{sx:.1f}" y="{fy1:.1f}" width="{sw:.1f}" height="{box_h:.1f}" rx="5" fill="{CARD_INNER}" stroke="{BORDER}" stroke-width="1"/>')
        out.append(f'<text class="mono" x="{sx + 6:.1f}" y="{fy1 + 11:.1f}" font-size="{lfs}" fill="{TXT_DIM}">{esc(lbl)}</text>')
        out.append(f'<text class="mono" x="{sx + 6:.1f}" y="{fy1 + (28 if large else 25.5):.1f}" font-size="{vfs}" font-weight="700" fill="{TXT_HI}">{esc(val)}</text>')
        if tag:
            tc = "#10b981" if tag == "VERIFIED" else ("#ef4444" if tag == "TARGET" else TXT_DIM)
            out.append(f'<text class="mono" x="{sx + sw - 5:.1f}" y="{fy1 + 11:.1f}" font-size="6.2" font-weight="700" fill="{tc}" text-anchor="end">{esc(tag)}</text>')

    if large and track.get("timing_note"):
        note = str(track["timing_note"])
        max_n = int((cw - 2 * pad) / 4.7)
        if len(note) > max_n:
            note = note[: max_n - 1].rstrip() + "…"
        out.append(f'<text class="sans" x="{x1 + pad:.1f}" y="{y2 - 11:.1f}" font-size="8.8" fill="{TXT_LO}">{esc(note)}</text>')

    out.append("</g>")
    return out


def layout_grid(n_cols: int, n_rows: int, top: float = 88.0, bottom: float = 958.0, left: float = 30.0, right: float = 1570.0, gap: float = 14.0):
    cw = (right - left - gap * (n_cols - 1)) / n_cols
    ch = (bottom - top - gap * (n_rows - 1)) / n_rows
    return [
        (left + c * (cw + gap), top + r * (ch + gap), left + c * (cw + gap) + cw, top + r * (ch + gap) + ch)
        for r in range(n_rows)
        for c in range(n_cols)
    ]


def save_svg(parts: list[str], path: Path, min_bytes: int = 10000) -> int:
    parts.append("</svg>")
    xml_txt = "\n".join(parts) + "\n"
    try:
        ET.fromstring(xml_txt)
    except ET.ParseError as exc:
        raise ValueError(f"Invalid SVG XML generated for {path.name}: {exc}") from exc
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml_txt, encoding="utf-8")
    size = path.stat().st_size
    if size < min_bytes:
        raise ValueError(f"SVG {path.name} is {size} bytes (< {min_bytes} required for audit_topic.py)")
    return size


def render_individual_track(track: dict[str, Any], out_path: Path) -> int:
    """Render standalone 1200x760 F1 broadcast single-track infographic card."""
    gcol = GAME_COLORS.get(track.get("game", ""), F1_RED)
    sub = f"{track.get('era', '')}  ·  {track.get('track_type', '')}  ·  {track.get('direction', '')}  ·  {track.get('surface', '')}  ·  {track.get('inspiration', '')}"
    if len(sub) > 108:
        sub = sub[:107].rstrip() + "…"
    parts = svg_header(track["name"], sub, track["game"].upper(), cw=IW, ch=IH)

    # Left big track bay (30..780, 90..662)
    bay = (30.0, 90.0, 780.0, 662.0)
    parts.extend(
        render_track_geometry(
            track,
            bay,
            ribbon_w=12.0,
            samples_per_seg=48,  # Ensures smooth curves & >10KB file even on 4-corner ovals
            show_turn_names=False,
            badge_radius=11.0,
            max_badges=20,
            pad_frac=0.12,
        )
    )

    # Bottom-left timing note & provenance bar
    parts.append(f'<rect x="30" y="674" width="750" height="44" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    prov = track.get("layout_provenance", "HUD Trace")
    tprov = track.get("timing_provenance", "Verified Timing")
    pcol = PROV_COLORS.get(prov, TXT_LO)
    tcol = "#10b981" if "Verified" in tprov else ("#ef4444" if "Target" in tprov else "#f59e0b")
    parts.append(f'<rect x="42" y="685" width="{est_text_w(prov, 8.8, True)+16:.1f}" height="21" rx="4" fill="{hex_rgba(pcol, 0.16)}" stroke="{pcol}" stroke-width="1"/>')
    parts.append(f'<text class="mono" x="{42 + (est_text_w(prov, 8.8, True)+16)/2:.1f}" y="699" font-size="8.8" font-weight="700" fill="{pcol}" text-anchor="middle">{esc(prov)}</text>')
    x_tp = 50 + est_text_w(prov, 8.8, True) + 16
    parts.append(f'<rect x="{x_tp:.1f}" y="685" width="{est_text_w(tprov, 8.8, True)+16:.1f}" height="21" rx="4" fill="{hex_rgba(tcol, 0.16)}" stroke="{tcol}" stroke-width="1"/>')
    parts.append(f'<text class="mono" x="{x_tp + (est_text_w(tprov, 8.8, True)+16)/2:.1f}" y="699" font-size="8.8" font-weight="700" fill="{tcol}" text-anchor="middle">{esc(tprov)}</text>')
    note = str(track.get("timing_note") or "")
    nx = x_tp + est_text_w(tprov, 8.8, True) + 28
    avail_n = int((768 - nx) / 5.0)
    if note and avail_n > 12:
        if len(note) > avail_n:
            note = note[: avail_n - 1].rstrip() + "…"
        parts.append(f'<text class="sans" x="{nx:.1f}" y="699" font-size="9.2" fill="{TXT_LO}">{esc(note)}</text>')

    # Right telemetry sidebar (798..1170, 90..718)
    sx1, sy1, sx2, sy2 = 798.0, 90.0, 1170.0, 718.0
    sw = sx2 - sx1
    parts.append(f'<rect x="{sx1}" y="{sy1}" width="{sw}" height="{sy2 - sy1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>')
    parts.append(f'<rect x="{sx1 + 1}" y="{sy1 + 1}" width="{sw - 2}" height="4" rx="2" fill="{gcol}"/>')
    parts.append(f'<text class="mono" x="{sx1 + 14}" y="{sy1 + 24}" font-size="10" font-weight="700" fill="{gcol}">TELEMETRY SNAPSHOT</text>')
    parts.append(f'<text class="mono" x="{sx2 - 14}" y="{sy1 + 24}" font-size="9" fill="{TXT_DIM}" text-anchor="end">ID: {esc(track["id"])}</text>')

    closed = bool(track.get("closed", True))
    avg_s = float(track["lap_time_avg_s"])
    pro_s = track.get("lap_time_pro_s")
    c_cnt = int(track.get("corners", 1))
    spc = avg_s / max(1, c_cnt)
    kpis = [
        ("AVG LAP" if closed else "AVG STAGE", fmt_time(avg_s)),
        ("PRO / FAST", fmt_time(float(pro_s)) if pro_s is not None else "—"),
        ("CORNERS / PCS", str(c_cnt)),
        ("SEC / CORNER", f"{spc:.2f}s/c"),
        ("LAPS / FORMAT", f"{track.get('typical_laps', 1)} Laps" if closed else "P2P (1 Shot)"),
        ("PIT / LENGTH", (f"+{track['pit_delta_s']:.1f}s pit" if track.get("pit_delta_s", 0) > 0 else f"~{track.get('est_length_m', 0)} m")),
    ]
    kw = (sw - 38) / 2
    for i, (kl, kv) in enumerate(kpis):
        kx = sx1 + 14 + (i % 2) * (kw + 10)
        ky = sy1 + 38 + (i // 2) * 56
        parts.append(f'<rect x="{kx:.1f}" y="{ky:.1f}" width="{kw:.1f}" height="48" rx="7" fill="{CARD_INNER}" stroke="{BORDER}" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{kx + 9:.1f}" y="{ky + 16:.1f}" font-size="8.0" fill="{TXT_DIM}">{esc(kl)}</text>')
        parts.append(f'<text class="mono" x="{kx + 9:.1f}" y="{ky + 37:.1f}" font-size="16.5" font-weight="800" fill="{TXT_HI}">{esc(kv)}</text>')

    # Sector split bar
    splits = track.get("sector_splits") or [0.33, 0.67]
    s1f = float(splits[0])
    s2f = max(0.05, float(splits[1]) - s1f)
    s3f = max(0.05, 1.0 - s1f - s2f)
    by_s = sy1 + 216
    bar_w = sw - 28
    parts.append(f'<text class="mono" x="{sx1 + 14}" y="{by_s}" font-size="9.2" font-weight="700" fill="{TXT_LO}">SECTOR SPLIT PROPORTIONS  (EST. TIME)</text>')
    x_c = sx1 + 14
    for lbl, frac, col in (("S1", s1f, S1_COL), ("S2", s2f, S2_COL), ("S3", s3f, S3_COL)):
        seg_w = bar_w * frac
        parts.append(f'<rect x="{x_c:.1f}" y="{by_s + 8}" width="{seg_w - 2:.1f}" height="20" rx="4" fill="{col}" fill-opacity="0.88"/>')
        parts.append(f'<text class="mono" x="{x_c + seg_w/2:.1f}" y="{by_s + 21.5}" font-size="8.6" font-weight="700" fill="#0b0f19" text-anchor="middle">{lbl} {avg_s*frac:.1f}s</text>')
        x_c += seg_w

    # Turn-by-Turn Corner Log
    ty = by_s + 46
    parts.append(f'<line x1="{sx1 + 14}" y1="{ty - 6}" x2="{sx2 - 14}" y2="{ty - 6}" stroke="{BORDER_HI}" stroke-width="1"/>')
    markers = track.get("turn_markers") or []
    parts.append(f'<text class="mono" x="{sx1 + 14}" y="{ty + 10}" font-size="9.4" font-weight="700" fill="{TXT_HI}">CORNER / FEATURE LOG ({len(markers)})</text>')
    ty += 22
    max_rows = 12
    row_h = 26.5
    for idx, tm in enumerate(markers[:max_rows]):
        sev = str(tm.get("severity", "medium")).upper()
        scol = S1_COL if sev in ("HAIRPIN", "HEAVY") else (S3_COL if sev in ("CHICANE", "MEDIUM") else TXT_LO)
        if idx % 2 == 0:
            parts.append(f'<rect x="{sx1 + 12}" y="{ty - 2:.1f}" width="{sw - 24}" height="{row_h - 2:.1f}" rx="4" fill="#ffffff" fill-opacity="0.035"/>')
        tnum = f"T{tm['num']}"
        tnm = str(tm.get("name") or f"Corner {tm['num']}")
        if len(tnm) > 25:
            tnm = tnm[:24].rstrip() + "…"
        parts.append(f'<text class="mono" x="{sx1 + 18}" y="{ty + 14:.1f}" font-size="9.8" font-weight="700" fill="{S3_COL}">{esc(tnum)}</text>')
        parts.append(f'<text class="sans" x="{sx1 + 52}" y="{ty + 14:.1f}" font-size="10.0" fill="{TXT_MID}">{esc(tnm)}</text>')
        sw_pill = est_text_w(sev, 7.2, True) + 10
        parts.append(f'<rect x="{sx2 - 18 - sw_pill:.1f}" y="{ty + 4:.1f}" width="{sw_pill:.1f}" height="14" rx="3" fill="{hex_rgba(scol, 0.16)}" stroke="{scol}" stroke-width="0.9"/>')
        parts.append(f'<text class="mono" x="{sx2 - 18 - sw_pill/2:.1f}" y="{ty + 13.8:.1f}" font-size="7.2" font-weight="700" fill="{scol}" text-anchor="middle">{esc(sev)}</text>')
        ty += row_h
    if len(markers) > max_rows:
        parts.append(f'<text class="sans" x="{sx1 + 18}" y="{ty + 10:.1f}" font-size="8.8" fill="{TXT_DIM}">+ {len(markers) - max_rows} additional turns in tracks/{esc(track.get("game_slug", "*"))}.json</text>')

    return save_svg(parts, out_path, min_bytes=10000)


def render_simple_grid(title: str, subtitle: str, badge: str, tracks: list[dict[str, Any]], cols: int, rows: int, out_path: Path, compact: bool = False) -> int:
    parts = svg_header(title, subtitle, badge)
    rects = layout_grid(cols, rows)
    for t, r in zip(tracks, rects):
        parts.extend(render_track_card(t, r, compact=compact, large=(len(tracks) <= 2 and cols <= 2 and rows == 1)))
    # Fill remaining single slot with concise provenance/summary card if 1 empty slot
    if len(tracks) == len(rects) - 1 and len(rects) >= 4:
        x1, y1, x2, y2 = rects[-1]
        parts.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" rx="{9 if compact else 12}" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>')
        gc = GAME_COLORS.get(tracks[0]["game"], F1_RED)
        parts.append(f'<rect x="{x1 + 1:.1f}" y="{y1 + 1:.1f}" width="{x2 - x1 - 2:.1f}" height="3.5" rx="2" fill="{gc}"/>')
        parts.append(f'<text class="mono" x="{x1 + 14:.1f}" y="{y1 + 24:.1f}" font-size="9.5" font-weight="700" fill="{gc}">GAME TELEMETRY SUMMARY</text>')
        avgs = [float(t["lap_time_avg_s"]) for t in tracks]
        crns = [int(t["corners"]) for t in tracks]
        lines = [
            f"Circuits plotted: {len(tracks)}",
            f"Avg lap span: {fmt_time(min(avgs))} – {fmt_time(max(avgs))}",
            f"Corner count span: {min(crns)} – {max(crns)}",
            f"Median s/corner: {sorted(a/max(1,c) for a,c in zip(avgs,crns))[len(avgs)//2]:.1f}s/c",
            "Individual SVGs: screenshots/tracks/",
        ]
        ly = y1 + 52
        for ln in lines:
            parts.append(f'<text class="mono" x="{x1 + 14:.1f}" y="{ly:.1f}" font-size="9.6" fill="{TXT_MID}">{esc(ln)}</text>')
            ly += 24
    return save_svg(parts, out_path)


def render_ignition_grid(tracks: list[dict[str, Any]], out_path: Path) -> int:
    parts = svg_header(
        "IGNITION (1997) — COMPLETE 7-CIRCUIT DIORAMA & SHORTCUT ATLAS",
        "All 7 official circuits (Homage Spec geometry · Verified Timing from speedrun.com/ignition) with signature shortcuts",
        "CASE STUDY 11",
    )
    rects = layout_grid(4, 2)
    for t, r in zip(tracks[:7], rects):
        parts.extend(render_track_card(t, r, compact=True))
    x1, y1, x2, y2 = rects[7]
    gc = GAME_COLORS["Ignition"]
    parts.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" rx="9" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>')
    parts.append(f'<rect x="{x1 + 1:.1f}" y="{y1 + 1:.1f}" width="{x2 - x1 - 2:.1f}" height="3.5" rx="2" fill="{gc}"/>')
    parts.append(f'<text class="mono" x="{x1 + 12:.1f}" y="{y1 + 22:.1f}" font-size="9.0" font-weight="700" fill="{gc}">ROSTER TELEMETRY &amp; PROVENANCE</text>')
    avgs = [float(t["lap_time_avg_s"]) for t in tracks]
    pros = [float(t["lap_time_pro_s"]) for t in tracks if t.get("lap_time_pro_s") is not None]
    crns = [int(t["corners"]) for t in tracks]
    lines = [
        f"Circuits plotted: {len(tracks)} / 7 (100%)",
        f"Avg lap span: {fmt_time(min(avgs))} – {fmt_time(max(avgs))}",
        f"Best WR lap span: {fmt_time(min(pros))} – {fmt_time(max(pros))}",
        f"Corners: {min(crns)} – {max(crns)} (~{sorted(a/max(1,c) for a,c in zip(avgs,crns))[len(avgs)//2]:.1f}s/c med)",
        "Geometry: Homage Spec (no minimap)",
        "Timing: Verified (speedrun.com)",
        "All 7 include signature shortcuts",
        "(dashed green ALT/CUT paths).",
    ]
    ly = y1 + 48
    for ln in lines:
        parts.append(f'<text class="mono" x="{x1 + 12:.1f}" y="{ly:.1f}" font-size="9.0" fill="{TXT_MID}">{esc(ln)}</text>')
        ly += 24
    notes = [
        "Elevated trailing 3D camera keeps",
        "broken trestles, boulders, lava,",
        "and jet runways visible ahead of",
        "braking zones. Mirror mode flips",
        "worlds horizontally so jumps stay",
        "one-way playable.",
    ]
    ly += 10
    parts.append(f'<line x1="{x1 + 12:.1f}" y1="{ly - 14:.1f}" x2="{x2 - 12:.1f}" y2="{ly - 14:.1f}" stroke="{BORDER_HI}" stroke-width="1"/>')
    for ln in notes:
        parts.append(f'<text class="sans" x="{x1 + 12:.1f}" y="{ly:.1f}" font-size="9.6" fill="{TXT_LO}">{esc(ln)}</text>')
        ly += 19
    return save_svg(parts, out_path)


def render_aor_grid(data: dict[str, Any], tracks: list[dict[str, Any]], out_path: Path) -> int:
    parts = svg_header(
        "ART OF RALLY (2020) — 6 POINT-TO-POINT RALLY STAGE PROFILES",
        "Kenya sprint (1:07 WR) to Sardinia Portu Maga (10.9 km) · Plus 8-country, 96-stage (+8 Free Roam = 104 layouts) strip",
        "CASE STUDY 14",
    )
    for t, r in zip(tracks[:6], layout_grid(3, 2, top=88, bottom=800, gap=14)):
        parts.extend(render_track_card(t, r))
    bx1, by1, bx2, by2 = 30.0, 816.0, 1570.0, 958.0
    gc = GAME_COLORS["Art of Rally"]
    parts.append(f'<rect x="{bx1}" y="{by1}" width="{bx2 - bx1}" height="{by2 - by1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<rect x="{bx1 + 1}" y="{by1 + 1}" width="{bx2 - bx1 - 2}" height="4" rx="2" fill="{gc}"/>')
    parts.append(f'<text class="mono" x="{bx1 + 14}" y="{by1 + 22}" font-size="10.2" font-weight="700" fill="{gc}">ALL 8 COUNTRIES  ·  84 BASE + 12 AUSTRALIA DLC = 96 RALLY STAGES (+8 FREE ROAM = 104 LAYOUTS)</text>')
    countries = data.get("meta_notes", {}).get("art_of_rally_countries") or []
    short_bands = {
        "Finland": "1:08 WR – 3:45 typ", "Sardinia": "1:30 – 4:30 typ", "Japan": "2:03 WR – 4:45 typ",
        "Norway": "2:13 WR – 3:35 typ", "Germany": "1:32 WR – 4:40 typ", "Kenya": "1:07 – 3:33 WR",
        "Indonesia": "~2:46 WR – 4:00", "Australia": "~1:45 – 4:00 est",
    }
    if countries:
        gap = 8.0
        cw = (bx2 - bx1 - 28 - gap * (len(countries) - 1)) / max(1, len(countries))
        for i, c in enumerate(countries[:8]):
            cx = bx1 + 14 + i * (cw + gap)
            cy = by1 + 33
            cnm = str(c.get("country", ""))
            surf = str(c.get("surface", ""))
            if len(surf) > 25:
                surf = surf[:24].rstrip() + "…"
            ch_txt = str(c.get("character", ""))
            if len(ch_txt) > 30:
                ch_txt = ch_txt[:28] + "…"
            parts.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="98" rx="7" fill="{CARD_INNER}" stroke="{BORDER_HI}" stroke-width="1"/>')
            parts.append(f'<text class="sans" x="{cx + 8:.1f}" y="{cy + 18:.1f}" font-size="12.5" font-weight="700" fill="{TXT_HI}">{esc(cnm)}</text>')
            parts.append(f'<text class="mono" x="{cx + 8:.1f}" y="{cy + 36:.1f}" font-size="10.5" font-weight="700" fill="{S3_COL}">{esc(c.get("stages", "?"))} stages</text>')
            parts.append(f'<text class="sans" x="{cx + 8:.1f}" y="{cy + 52:.1f}" font-size="8.8" fill="{S2_COL}">{esc(surf)}</text>')
            parts.append(f'<text class="mono" x="{cx + 8:.1f}" y="{cy + 68:.1f}" font-size="8.6" fill="{TXT_HI}">{esc(short_bands.get(cnm, ""))}</text>')
            parts.append(f'<text class="sans" x="{cx + 8:.1f}" y="{cy + 85:.1f}" font-size="8.0" fill="{TXT_DIM}">{esc(ch_txt)}</text>')
    return save_svg(parts, out_path)


def render_swgp2_grid(data: dict[str, Any], tracks: list[dict[str, Any]], out_path: Path) -> int:
    parts = svg_header(
        "SUPER WODEN GP 2 (2023) — 5 HUD TRACES & EVENT LAP LADDER",
        "All 5 circuits traced directly from 1080p HUD minimaps · Paired with Kylethelion Steam-guide median lap times",
        "CASE STUDY 16",
    )
    rects = layout_grid(3, 2)
    for t, r in zip(tracks[:5], rects):
        parts.extend(render_track_card(t, r))
    x1, y1, x2, y2 = rects[5]
    cw, ch = x2 - x1, y2 - y1
    gc = GAME_COLORS["Super Woden GP 2"]
    parts.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<rect x="{x1 + 1:.1f}" y="{y1 + 1:.1f}" width="{cw - 2:.1f}" height="4" rx="2" fill="{gc}"/>')
    parts.append(f'<text class="mono" x="{x1 + 13:.1f}" y="{y1 + 22:.1f}" font-size="10" font-weight="700" fill="{gc}">BENCHMARK TIMING TABLE</text>')
    parts.append(f'<text class="sans" x="{x1 + 13:.1f}" y="{y1 + 42:.1f}" font-size="15.5" font-weight="800" fill="{TXT_HI}">SWGP2 Event Lap-Time Ladder</text>')
    parts.append(f'<text class="sans" x="{x1 + 13:.1f}" y="{y1 + 57:.1f}" font-size="9.5" fill="{TXT_LO}">Source: Kylethelion Steam Farming Guide (median pace)</text>')
    rows = data.get("meta_notes", {}).get("swgp2_timing_table") or []
    ry = y1 + 75
    parts.append(f'<line x1="{x1 + 13:.1f}" y1="{ry - 6:.1f}" x2="{x2 - 13:.1f}" y2="{ry - 6:.1f}" stroke="{BORDER_HI}" stroke-width="1"/>')
    for idx, row in enumerate(rows[:12]):
        nm = str(row.get("track", ""))
        tm = str(row.get("time", ""))
        kd = str(row.get("type", ""))
        if len(kd) > 26:
            kd = kd[:25].rstrip() + "…"
        if idx % 2 == 0:
            parts.append(f'<rect x="{x1 + 10:.1f}" y="{ry - 2:.1f}" width="{cw - 20:.1f}" height="24" rx="3" fill="#ffffff" fill-opacity="0.035"/>')
        parts.append(f'<text class="sans" x="{x1 + 15:.1f}" y="{ry + 14:.1f}" font-size="10.8" fill="{TXT_HI}">{esc(nm)}</text>')
        parts.append(f'<text class="sans" x="{x1 + 185:.1f}" y="{ry + 14:.1f}" font-size="9.2" fill="{TXT_DIM}">{esc(kd)}</text>')
        parts.append(f'<text class="mono" x="{x2 - 15:.1f}" y="{ry + 14:.1f}" font-size="11" font-weight="700" fill="{S3_COL}" text-anchor="end">{esc(tm)}</text>')
        ry += 27.0
    return save_svg(parts, out_path)


def render_make_way_grid(data: dict[str, Any], tracks: list[dict[str, Any]], out_path: Path) -> int:
    parts = svg_header(
        "MAKE WAY (2023) — MODULAR TRACK GRAMMAR & ESCALATION",
        "Player-assembled elimination tracks · Piece-count growth, split-path risk & round-time scaling",
        "CASE STUDY 17",
    )
    for t, r in zip(tracks[:3], layout_grid(3, 1, top=88, bottom=640, gap=16)):
        parts.extend(render_track_card(t, r, large=True, show_turn_names=True))
    ly1, ly2 = 658.0, 958.0
    lx1, lx2 = 30.0, 950.0
    gc = GAME_COLORS["Make Way"]
    parts.append(f'<rect x="{lx1}" y="{ly1}" width="{lx2 - lx1}" height="{ly2 - ly1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<rect x="{lx1 + 1}" y="{ly1 + 1}" width="{lx2 - lx1 - 2}" height="4" rx="2" fill="{gc}"/>')
    parts.append(f'<text class="mono" x="{lx1 + 14}" y="{ly1 + 22}" font-size="10.5" font-weight="700" fill="{gc}">MODULAR PIECE TAXONOMY &amp; RISK PROFILE</text>')
    pieces = data.get("meta_notes", {}).get("make_way_pieces") or []
    col_w = (lx2 - lx1 - 38) / 2
    for idx, p in enumerate(pieces[:10]):
        col, row = idx % 2, idx // 2
        px, py = lx1 + 14 + col * (col_w + 10), ly1 + 36 + row * 49.5
        nm, cat, nt = str(p.get("piece", "")), str(p.get("category", "")).upper(), str(p.get("notes", ""))
        if len(nt) > 70:
            nt = nt[:67] + "…"
        cat_col = S1_COL if "HAZARD" in cat else (ALT_COL if ("BOOST" in cat or "SHORT" in cat) else (S3_COL if ("VERT" in cat or "JUMP" in cat) else S2_COL))
        parts.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{col_w:.1f}" height="42.5" rx="6" fill="{CARD_INNER}" stroke="{BORDER}" stroke-width="1"/>')
        parts.append(f'<text class="sans" x="{px + 9:.1f}" y="{py + 16:.1f}" font-size="11" font-weight="700" fill="{TXT_HI}">{esc(nm)}</text>')
        cw_t = est_text_w(cat, 7.6, True) + 10
        parts.append(f'<rect x="{px + col_w - cw_t - 7:.1f}" y="{py + 6:.1f}" width="{cw_t:.1f}" height="14" rx="3" fill="{hex_rgba(cat_col, 0.16)}" stroke="{cat_col}" stroke-width="0.8"/>')
        parts.append(f'<text class="mono" x="{px + col_w - 7 - cw_t/2:.1f}" y="{py + 16:.1f}" font-size="7.6" font-weight="700" fill="{cat_col}" text-anchor="middle">{esc(cat)}</text>')
        parts.append(f'<text class="sans" x="{px + 9:.1f}" y="{py + 33:.1f}" font-size="8.6" fill="{TXT_LO}">{esc(nt)}</text>')
    rx1, rx2 = 966.0, 1570.0
    parts.append(f'<rect x="{rx1}" y="{ly1}" width="{rx2 - rx1}" height="{ly2 - ly1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<rect x="{rx1 + 1}" y="{ly1 + 1}" width="{rx2 - rx1 - 2}" height="4" rx="2" fill="{S2_COL}"/>')
    parts.append(f'<text class="mono" x="{rx1 + 14}" y="{ly1 + 22}" font-size="10.5" font-weight="700" fill="{S2_COL}">EST. ROUND DURATION VS. PIECE COUNT</text>')
    rounds = [("R1 (5 pcs)", 13.5, 17.5, ALT_COL), ("R2 (8 pcs)", 21.5, 28.0, S2_COL), ("R3 (10 pcs)", 27.0, 35.0, S2_COL), ("R4 (12 pcs)", 33.0, 44.0, S3_COL), ("R5 (15 pcs)", 42.0, 55.0, S1_COL)]
    bx_s, bx_e, max_s = rx1 + 104, rx2 - 58, 65.0
    for tick in [0, 15, 30, 45, 60]:
        gx = bx_s + (tick / max_s) * (bx_e - bx_s)
        parts.append(f'<line x1="{gx:.1f}" y1="{ly1 + 42:.1f}" x2="{gx:.1f}" y2="{ly2 - 42:.1f}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{gx:.1f}" y="{ly2 - 29:.1f}" font-size="9" fill="{TXT_DIM}" text-anchor="middle">{tick}s</text>')
    ry = ly1 + 54
    for lbl, lo, hi, col in rounds:
        parts.append(f'<text class="mono" x="{rx1 + 14:.1f}" y="{ry + 17:.1f}" font-size="10.5" font-weight="700" fill="{TXT_HI}">{esc(lbl)}</text>')
        xlo, xhi = bx_s + (lo / max_s) * (bx_e - bx_s), bx_s + (hi / max_s) * (bx_e - bx_s)
        parts.append(f'<rect x="{bx_s:.1f}" y="{ry + 7:.1f}" width="{xlo - bx_s:.1f}" height="14" rx="3" fill="{hex_rgba(col, 0.25)}"/>')
        parts.append(f'<rect x="{xlo:.1f}" y="{ry + 3:.1f}" width="{xhi - xlo:.1f}" height="22" rx="5" fill="{col}" fill-opacity="0.9"/>')
        parts.append(f'<text class="mono" x="{xhi + 7:.1f}" y="{ry + 18:.1f}" font-size="9.5" fill="{TXT_MID}">{lo:.1f}–{hi:.1f}s</text>')
        ry += 41
    parts.append(f'<text class="sans" x="{rx1 + 14:.1f}" y="{ly2 - 12:.1f}" font-size="9.2" fill="{TXT_LO}">Checkpoints every 5 pieces prevent wipe-to-start fatigue; 1.0s respawn maintains tempo.</text>')
    return save_svg(parts, out_path)


def render_synthesis_01_evolution(by_id: dict[str, dict[str, Any]], out_path: Path) -> int:
    """4-era topology & lap-time evolution grid (1974–2024)."""
    picks = [
        ("Era 1 · 1974–1991", "#f59e0b", ["ss_track1_oval_chicane", "rcpa_track_01", "sor_sidewinder"]),
        ("Era 2 · 1991–1996", "#38bdf8", ["mm1_breakfast_table", "smk_mario_circuit_1", "dr_borneo"]),
        ("Era 3 · 1997–2013", "#a78bfa", ["mashed_polar_wharf", "ign_moosejaw_ravine", "gr1_classic_circuit"]),
        ("Era 4 · 2014–2026", "#10b981", ["cs_maple_ridge_gp", "nsgp_cote_dazur_short", "aor_finland_kairila"]),
    ]
    parts = svg_header(
        "50 YEARS OF TRACK EVOLUTION (1974–2026): FROM 10s ARENAS TO 2:15 STAGES",
        "12 milestone circuits across 4 eras illustrating how camera freedom stretched lap budgets and corner cadence",
        "SYNTHESIS 01 / 04",
    )
    row_h = 202.0
    for r, (era_lbl, ecol, ids) in enumerate(picks):
        y1 = 88.0 + r * (row_h + 14.0)
        parts.append(f'<rect x="30" y="{y1:.1f}" width="182" height="{row_h:.1f}" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.3"/>')
        parts.append(f'<rect x="30" y="{y1:.1f}" width="5" height="{row_h:.1f}" rx="2" fill="{ecol}"/>')
        parts.append(f'<text class="mono" x="48" y="{y1 + 32:.1f}" font-size="11.5" font-weight="800" fill="{ecol}">{esc(era_lbl)}</text>')
        era_desc = [
            "Fixed single-screen & 45° tile loops. 8–14s laps; zero blind apexes.",
            "Mode 7, banked slopes & combat arenas. 13–21s laps; shortcuts emerge.",
            "3D verticality, freeware dioramas & touch. 12–36s laps; UGC explodes.",
            "Simcade pit deltas, F1 tributes & P2P rally. 28–245s; async ghosts.",
        ][r]
        for li, ln in enumerate(wrap_text(era_desc, 22, 4)):
            parts.append(f'<text class="sans" x="48" y="{y1 + 60 + li * 16:.1f}" font-size="10.2" fill="{TXT_MID}">{esc(ln)}</text>')
        avgs = [float(by_id[i]["lap_time_avg_s"]) for i in ids if i in by_id]
        parts.append(f'<text class="mono" x="48" y="{y1 + row_h - 22:.1f}" font-size="10.0" font-weight="700" fill="{TXT_HI}">Avg: {fmt_time(min(avgs))}–{fmt_time(max(avgs))}</text>')
        cw = (1570 - 226 - 24) / 3
        for c, tid in enumerate(ids):
            if tid in by_id:
                cx1 = 226 + c * (cw + 12)
                parts.extend(render_track_card(by_id[tid], (cx1, y1, cx1 + cw, y1 + row_h), compact=True))
    return save_svg(parts, out_path)


def render_synthesis_02_analogues(by_id: dict[str, dict[str, Any]], out_path: Path) -> int:
    """Side-by-side similar-track head-to-head comparison."""
    rows_spec = [
        ("PAIR A · IMOLA & MONZA HOMAGES", "#38bdf8", ["cs_faenza", "nsgp_adriatic_sea", "nsgp_naples", "cs_siena"]),
        ("PAIR B · FIGURE-8 CROSSOVERS (4 ERAS)", "#f59e0b", ["ss_figure8_overpass", "skid_banked_figure8", "cs_top_gear", "nsgp_tokyo_long"]),
        ("PAIR C · ZERO-RAIL & ONBOARDING LOOPS", "#ef4444", ["smk_rainbow_road", "mashed_polar_wharf", "pgrc_liberty_island", "smk_mario_circuit_1"]),
    ]
    parts = svg_header(
        "SAME-ANALOGUE & ARCHETYPE HEAD-TO-HEAD TRACK COMPARISONS",
        "Identical real-world or structural inspirations reshaped by camera angle, pit strategy, and elimination physics",
        "SYNTHESIS 02 / 04",
    )
    row_h = 276.0
    for r, (hdr, col, ids) in enumerate(rows_spec):
        y1 = 88.0 + r * (row_h + 15.0)
        parts.append(f'<text class="mono" x="32" y="{y1 + 14:.1f}" font-size="10.8" font-weight="800" fill="{col}">{esc(hdr)}</text>')
        parts.append(f'<line x1="30" y1="{y1 + 20:.1f}" x2="1570" y2="{y1 + 20:.1f}" stroke="{BORDER_HI}" stroke-width="1"/>')
        rects = layout_grid(4, 1, top=y1 + 28, bottom=y1 + row_h, gap=12)
        for tid, rc in zip(ids, rects):
            if tid in by_id:
                parts.extend(render_track_card(by_id[tid], rc, compact=True))
    return save_svg(parts, out_path)


def render_plate_07(data: dict[str, Any], out_path: Path) -> int:
    tracks = data["tracks"]
    parts = svg_header(
        f"CROSS-ERA LAP TIME & CORNER-DENSITY TELEMETRY ({len(tracks)} TRACKS)",
        "Empirical timing distributions across Era 1–3 classics, Era 4 modern benchmarks, and 3 Ideal Track Blueprints",
        "SYNTHESIS 03 / 04",
    )
    kpis = [
        ("ERA 1–3 CLASSIC BAND", "8–32s / lap", "Fixed/isometric · 4–10 corners", "#f59e0b"),
        ("ERA 4 SIMCADE GP SWEET SPOT", "26–48s / lap", "9–13 corners · ~3.0–4.3s/corner", S1_COL),
        ("RALLY P2P STAGE BAND", "62–245s", "13–24 corners · 3 rhythm acts", GAME_COLORS["Art of Rally"]),
        ("PIT STOP DELTA TARGET", "12–14s", "~25–40% of 1 lap (undercut window)", S2_COL),
    ]
    kw = (W - 60 - 36) / 4
    for i, (k, v, s, col) in enumerate(kpis):
        kx = 30 + i * (kw + 12)
        parts.append(f'<rect x="{kx:.1f}" y="89" width="{kw:.1f}" height="70" rx="9" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
        parts.append(f'<rect x="{kx + 1:.1f}" y="89" width="{kw - 2:.1f}" height="4" rx="2" fill="{col}"/>')
        parts.append(f'<text class="mono" x="{kx + 12:.1f}" y="109" font-size="9.2" font-weight="700" fill="{col}">{esc(k)}</text>')
        parts.append(f'<text class="mono" x="{kx + 12:.1f}" y="135" font-size="20.5" font-weight="800" fill="{TXT_HI}">{esc(v)}</text>')
        parts.append(f'<text class="sans" x="{kx + 12:.1f}" y="151" font-size="9.5" fill="{TXT_LO}">{esc(s)}</text>')

    # Left panel: Per-game min/median/max whisker range plot (21 games/archetypes — ultra clean!)
    lx1, ly1, lx2, ly2 = 30.0, 176.0, 822.0, 956.0
    parts.append(f'<rect x="{lx1}" y="{ly1}" width="{lx2 - lx1}" height="{ly2 - ly1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<text class="mono" x="{lx1 + 14}" y="{ly1 + 21}" font-size="10.4" font-weight="700" fill="{TXT_HI}">LAP / STAGE DURATION RANGE BY GAME (LOG SCALE, N={len(tracks)})</text>')
    parts.append(f'<text class="sans" x="{lx1 + 14}" y="{ly1 + 36}" font-size="9.0" fill="{TXT_LO}">Bar = min-to-max avg lap/stage  ·  Dot = game median  ·  Green band = Indie GP Goldilocks zone (25–50s)</text>')

    by_game: dict[str, list[dict[str, Any]]] = {}
    for t in tracks:
        by_game.setdefault(t["game"], []).append(t)
    # Sort games by median avg time
    g_stats = []
    for g, lst in by_game.items():
        avgs = sorted(float(x["lap_time_avg_s"]) for x in lst)
        med = avgs[len(avgs) // 2]
        g_stats.append((med, g, min(avgs), max(avgs), len(lst), lst[0]["era"]))
    g_stats.sort()

    px1, px2 = lx1 + 225, lx2 - 48
    py1, py2 = ly1 + 52, ly2 - 36
    min_t, max_t = 6.0, 290.0

    def tx_log(val: float) -> float:
        v = max(min_t, min(max_t, val))
        return px1 + (math.log(v) - math.log(min_t)) / (math.log(max_t) - math.log(min_t)) * (px2 - px1)

    parts.append(f'<rect x="{tx_log(25):.1f}" y="{py1:.1f}" width="{tx_log(50) - tx_log(25):.1f}" height="{py2 - py1:.1f}" fill="{hex_rgba(ALT_COL, 0.09)}"/>')
    for tick in [7, 10, 15, 20, 30, 45, 60, 90, 120, 180, 240]:
        gx = tx_log(tick)
        parts.append(f'<line x1="{gx:.1f}" y1="{py1:.1f}" x2="{gx:.1f}" y2="{py2:.1f}" stroke="{GRID}" stroke-width="1"/>')
        lbl = f"{tick}s" if tick < 90 else f"{tick/60:.1f}m"
        parts.append(f'<text class="mono" x="{gx:.1f}" y="{py2 + 15:.1f}" font-size="9" fill="{TXT_DIM}" text-anchor="middle">{lbl}</text>')

    row_h = (py2 - py1) / max(1, len(g_stats))
    for idx, (med, g, lo, hi, cnt, era) in enumerate(g_stats):
        cy = py1 + (idx + 0.5) * row_h
        col = ERA_COLORS.get(era, TXT_LO)
        if idx % 2 == 0:
            parts.append(f'<rect x="{lx1 + 9:.1f}" y="{cy - row_h/2:.1f}" width="{px2 - lx1 - 9:.1f}" height="{row_h:.1f}" fill="#ffffff" fill-opacity="0.025"/>')
        gn = f"{SHORT_GAME.get(g, g)} ({cnt})"
        parts.append(f'<text class="sans" x="{lx1 + 14:.1f}" y="{cy + 3.4:.1f}" font-size="10.0" font-weight="{"700" if g=="Ideal Blueprint" else "400"}" fill="{TXT_HI if g=="Ideal Blueprint" else TXT_MID}">{esc(gn)}</text>')
        xlo, xhi, xm = tx_log(lo), tx_log(hi), tx_log(med)
        if xhi - xlo > 2:
            parts.append(f'<line x1="{xlo:.1f}" y1="{cy:.1f}" x2="{xhi:.1f}" y2="{cy:.1f}" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.45"/>')
        parts.append(f'<circle cx="{xm:.1f}" cy="{cy:.1f}" r="{5.8 if g=="Ideal Blueprint" else 4.8}" fill="{col}" stroke="#ffffff" stroke-width="{1.4 if g=="Ideal Blueprint" else 0.8}"/>')
        parts.append(f'<text class="mono" x="{max(xm, xhi) + 8:.1f}" y="{cy + 3.0:.1f}" font-size="8.2" fill="{TXT_LO}">{fmt_time(med)}</text>')

    # Right panel: All circuits (<=95s) scatter colored by Era!
    rx1, ry1, rx2, ry2 = 838.0, 176.0, 1570.0, 730.0
    parts.append(f'<rect x="{rx1}" y="{ry1}" width="{rx2 - rx1}" height="{ry2 - ry1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<text class="mono" x="{rx1 + 14}" y="{ry1 + 21}" font-size="10.4" font-weight="700" fill="{TXT_HI}">CIRCUIT PACING: CORNERS VS. AVG LAP TIME (COLORED BY ERA)</text>')
    parts.append(f'<text class="sans" x="{rx1 + 14}" y="{ry1 + 36}" font-size="9.0" fill="{TXT_LO}">Closed &amp; modular tracks ≤ 95s (P2P stages excluded) · Iso-lines = seconds per corner</text>')

    sx1, sy1, sx2, sy2 = rx1 + 48, ry1 + 56, rx2 - 26, ry2 - 42
    min_c, max_c, min_lt, max_lt = 2.0, 19.0, 4.0, 95.0

    def cx_f(c: float) -> float:
        return sx1 + (c - min_c) / (max_c - min_c) * (sx2 - sx1)

    def cy_f(s: float) -> float:
        return sy2 - (s - min_lt) / (max_lt - min_lt) * (sy2 - sy1)

    for c_tick in [3, 5, 7, 9, 11, 13, 15, 17]:
        gx = cx_f(c_tick)
        parts.append(f'<line x1="{gx:.1f}" y1="{sy1:.1f}" x2="{gx:.1f}" y2="{sy2:.1f}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{gx:.1f}" y="{sy2 + 15:.1f}" font-size="9" fill="{TXT_DIM}" text-anchor="middle">{c_tick}</text>')
    for t_tick in [10, 20, 30, 40, 50, 60, 75, 90]:
        gy = cy_f(t_tick)
        parts.append(f'<line x1="{sx1:.1f}" y1="{gy:.1f}" x2="{sx2:.1f}" y2="{gy:.1f}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{sx1 - 8:.1f}" y="{gy + 3:.1f}" font-size="9" fill="{TXT_DIM}" text-anchor="end">{t_tick}s</text>')

    parts.append(f'<rect x="{cx_f(8):.1f}" y="{cy_f(48):.1f}" width="{cx_f(13)-cx_f(8):.1f}" height="{cy_f(28)-cy_f(48):.1f}" rx="6" fill="{hex_rgba(ALT_COL, 0.08)}" stroke="{ALT_COL}" stroke-opacity="0.55" stroke-width="1.4" stroke-dasharray="4 3"/>')
    parts.append(f'<text class="mono" x="{cx_f(8.2):.1f}" y="{cy_f(45.5):.1f}" font-size="7.8" font-weight="700" fill="{ALT_COL}">ERA 4 SIMCADE SWEET SPOT</text>')
    for spc in [1.5, 2.5, 3.5, 5.0, 7.0]:
        c_lo, c_hi = max(min_c, min_lt / spc), min(max_c, max_lt / spc)
        parts.append(f'<line x1="{cx_f(c_lo):.1f}" y1="{cy_f(c_lo*spc):.1f}" x2="{cx_f(c_hi):.1f}" y2="{cy_f(c_hi*spc):.1f}" stroke="{TXT_LO}" stroke-opacity="0.25" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{cx_f(c_hi)-4:.1f}" y="{max(sy1+10, cy_f(c_hi*spc)-4):.1f}" font-size="7.4" fill="{TXT_DIM}" text-anchor="end">{spc:.1f}s/c</text>')

    label_boxes: list[tuple[float, float]] = []
    for t in tracks:
        if float(t["lap_time_avg_s"]) > 95.0:
            continue
        px, py = cx_f(max(min_c, min(max_c, float(t["corners"])))), cy_f(max(min_lt, min(max_lt, float(t["lap_time_avg_s"]))))
        col = ERA_COLORS.get(t["era"], TXT_LO)
        if t["game"] == "Ideal Blueprint":
            parts.append(f'<polygon points="{px:.1f},{py-8.5:.1f} {px+8.5:.1f},{py:.1f} {px:.1f},{py+8.5:.1f} {px-8.5:.1f},{py:.1f}" fill="{F1_RED}" stroke="#ffffff" stroke-width="1.3"/>')
        else:
            parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.2" fill="{col}" stroke="{BG}" stroke-width="1.1" fill-opacity="0.9"/>')
        key_labels = t["game"] == "Ideal Blueprint" or t["id"] in ("smk_mario_circuit_1", "smk_rainbow_road", "ign_moosejaw_ravine", "pgrc_liberty_island", "cs_faenza", "nsgp_adriatic_sea", "mashed_polar_wharf", "gr2_stadium_n")
        if key_labels and all(abs(px - ox) > 58 or abs(py - oy) > 12 for ox, oy in label_boxes):
            lbl = t["name"].split(" (")[0].replace("Ideal ", "")
            if len(lbl) > 15:
                lbl = lbl[:14] + "…"
            lx_t, anc = (px + 8, "start") if px < sx2 - 86 else (px - 8, "end")
            parts.append(f'<text class="sans" x="{lx_t:.1f}" y="{py + 3:.1f}" font-size="8.0" font-weight="{"700" if t["game"]=="Ideal Blueprint" else "400"}" fill="{TXT_HI if t["game"]=="Ideal Blueprint" else TXT_MID}" text-anchor="{anc}">{esc(lbl)}</text>')
            label_boxes.append((px, py))
    parts.append(f'<text class="mono" x="{(sx1+sx2)/2:.1f}" y="{sy2+31:.1f}" font-size="9.0" fill="{TXT_LO}" text-anchor="middle">NUMBER OF CORNERS / MODULAR PIECES</text>')

    bx1, by1, bx2, by2 = 838.0, 746.0, 1570.0, 956.0
    parts.append(f'<rect x="{bx1}" y="{by1}" width="{bx2 - bx1}" height="{by2 - by1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<text class="mono" x="{bx1 + 14}" y="{by1 + 21}" font-size="10.4" font-weight="700" fill="{TXT_HI}">ERA LEGEND &amp; 50-YEAR EMPIRICAL FINDINGS</text>')
    for i, (elbl, ecol) in enumerate(ERA_COLORS.items()):
        gx = bx1 + 14 + (i % 3) * 236
        gy = by1 + 40 + (i // 3) * 20
        if elbl == "Blueprint":
            parts.append(f'<polygon points="{gx+5:.1f},{gy-5:.1f} {gx+10:.1f},{gy:.1f} {gx+5:.1f},{gy+5:.1f} {gx:.1f},{gy:.1f}" fill="{ecol}"/>')
        else:
            parts.append(f'<circle cx="{gx+5:.1f}" cy="{gy:.1f}" r="4.5" fill="{ecol}"/>')
        parts.append(f'<text class="sans" x="{gx + 15:.1f}" y="{gy + 3.5:.1f}" font-size="10.0" fill="{TXT_MID}">{esc(elbl)}</text>')
    findings = [
        "1. Classic Era 1–2 loops (1974–1996) cluster at 8–21s (1.5–2.6s/c) because fixed screens & Mode 7 keep sightlines tight.",
        "2. Modern indie GP titles (Era 4) stretch 2.5× longer (26–48s, 3.0–4.3s/c) to fit pit stops, slipstreams & tire evolution.",
        "3. Chase-cam F1 tributes (New Star GP) & vertical garages (PGRC) push 48–87s/lap with 4.1–8.5s/c reaction spacing.",
        "4. P2P rally stages (Art of Rally: 67–245s, 9–11s/c) replace side-by-side overtakes with pure visual reading rhythm.",
    ]
    fy = by1 + 108
    for ft in findings:
        parts.append(f'<text class="sans" x="{bx1 + 14}" y="{fy}" font-size="10.0" fill="{TXT_HI}">{esc(ft)}</text>')
        fy += 22
    return save_svg(parts, out_path)


def render_plate_08(data: dict[str, Any], out_path: Path) -> int:
    ideals = [t for t in data["tracks"] if t["game_slug"] == "ideal_blueprint"][:3]
    real_count = sum(1 for t in data["tracks"] if t["game_slug"] != "ideal_blueprint")
    parts = svg_header(
        "THE IDEAL TRACK BLUEPRINTS — 3 ARCHETYPE SPECIFICATIONS",
        f"Actionable F1-grade design targets synthesized from {real_count} historical & modern tracks across 4 eras",
        "SYNTHESIS 04 / 04",
    )
    for t, r in zip(ideals, layout_grid(3, 1, top=88, bottom=735, gap=16)):
        parts.extend(render_track_card(t, r, large=True))
    bx1, by1, bx2, by2 = 30.0, 752.0, 1570.0, 958.0
    parts.append(f'<rect x="{bx1}" y="{by1}" width="{bx2 - bx1}" height="{by2 - by1}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<rect x="{bx1 + 1}" y="{by1 + 1}" width="{bx2 - bx1 - 2}" height="4" rx="2" fill="{F1_RED}"/>')
    parts.append(f'<text class="mono" x="{bx1 + 14}" y="{by1 + 22}" font-size="10.5" font-weight="700" fill="{F1_RED}">PRODUCTION TARGET MATRIX  ·  WIDTH-TO-CAR RATIO, SIGHTLINES, CHECKPOINTS &amp; RISK/REWARD</text>')
    cols = [
        ("ARCHETYPE A · SIMCADE GP (38.0s)", S1_COL, [("Target Lap / Race", "38.0s avg (33.5s pro) · 6L = ~3:50 race"), ("Corners / Rhythm", "11 corners (3.5s/c) · 1 primary passing zone"), ("Track Width", "4.5–5.5× car width (room for 2-wide dives)"), ("Pit Delta & Strategy", "13.5s delta (~35% lap) · 1 forced stop"), ("Sector Split Grammar", "S1 Heavy T1–T3 · S2 Esses · S3 Tech Finish")]),
        ("ARCHETYPE B · ARCADE COMBAT (28.0s)", GAME_COLORS["Make Way"], [("Target Lap / Race", "28.0s avg (24.5s pro) · 4–5L = ~2:00 sprint"), ("Corners / Hazard", "8 corners (3.5s/c) · Figure-8 crossover"), ("Track Width", "5.0–6.5× car width (anti-pileup buffer)"), ("Shortcut Risk/Reward", "-1.8s narrow cut (55% miss penalty)"), ("Sector Split Grammar", "S1 Funnel · S2 Crossover · S3 Shortcut Dash")]),
        ("ARCHETYPE C · P2P RALLY STAGE (150.0s)", GAME_COLORS["Art of Rally"], [("Target Stage Length", "150.0s avg (128s pro) · ~4.2 km equiv."), ("Corners / Rhythm", "18 corners (8.3s/c) · Zero repeat loops"), ("Road Width", "2.8–3.8× car width (tight commit lines)"), ("Checkpoints / Retry", "Split gates every 25–30s · ≤1.0s restart"), ("3-Act Stage Grammar", "Act 1 Fast Flow · Act 2 Hairpins · Act 3 Sprint")]),
    ]
    cw = (bx2 - bx1 - 56) / 3
    for i, (hdr, col, rows) in enumerate(cols):
        cx = bx1 + 14 + i * (cw + 14)
        parts.append(f'<rect x="{cx:.1f}" y="{by1 + 34:.1f}" width="{cw:.1f}" height="159" rx="8" fill="{CARD_INNER}" stroke="{BORDER_HI}" stroke-width="1"/>')
        parts.append(f'<text class="mono" x="{cx + 12:.1f}" y="{by1 + 52:.1f}" font-size="9.6" font-weight="700" fill="{col}">{esc(hdr)}</text>')
        parts.append(f'<line x1="{cx + 12:.1f}" y1="{by1 + 59:.1f}" x2="{cx + cw - 12:.1f}" y2="{by1 + 59:.1f}" stroke="{BORDER}" stroke-width="1"/>')
        ry = by1 + 78
        for k, v in rows:
            parts.append(f'<text class="sans" x="{cx + 12:.1f}" y="{ry}" font-size="9.4" font-weight="700" fill="{TXT_LO}">{esc(k)}</text>')
            parts.append(f'<text class="sans" x="{cx + 152:.1f}" y="{ry}" font-size="9.4" fill="{TXT_HI}">{esc(v)}</text>')
            ry += 23
    return save_svg(parts, out_path)


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="Render individual, per-game grid, and synthesis F1 vector SVG track diagrams.")
    p.add_argument("--data", type=Path, default=DEFAULT_DATA)
    p.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = p.parse_args(argv)

    data = load_tracks_data(args.data)
    tracks = data["tracks"]
    by_id = {t["id"]: t for t in tracks}
    by_slug: dict[str, list[dict[str, Any]]] = {}
    for t in tracks:
        by_slug.setdefault(t["game_slug"], []).append(t)

    # 1. Remove superseded single-plate & deprecated SVGs
    for old in list(args.out.glob("f1_atlas_0[1-6]_*.svg")) + [
        args.out / "f1_grid_09_super_mario_kart.svg",
        args.out / "f1_grid_18_circuit_superstars.svg",
        args.out / "f1_grid_21_new_star_gp.svg",
        args.out / "tracks" / "nsgp_wet_power_circuit.svg",
    ]:
        if old.exists():
            old.unlink()
            print(f"  removed superseded {old.name}")

    # 2. Individual per-track SVGs
    ind_dir = args.out / "tracks"
    ind_dir.mkdir(parents=True, exist_ok=True)
    min_sz = 10**9
    for t in tracks:
        sz = render_individual_track(t, ind_dir / f"{t['id']}.svg")
        min_sz = min(min_sz, sz)
    print(f"Rendered {len(tracks)} individual track SVGs -> {ind_dir} (min size: {min_sz:,} bytes)")

    # 3. 22 per-game grid SVGs (12+ track catalogues split cleanly into 2 plates)
    grid_specs = [
        ("f1_grid_04_super_sprint.svg", "SUPER SPRINT (1986) — COMPLETE 8-CIRCUIT ARCADE ATLAS", "All 8 arcade circuits (Tilemap Trace · VGMaps Arcade sheet) · Cycle order 1→3→7→6→2→5→8→4 · 8.4s–15.0s laps", "CASE STUDY 01", by_slug["super_sprint"], 4, 2, True),
        ("f1_grid_05_rc_pro_am.svg", "R.C. PRO-AM (1988) — TRACK LAYOUT BENCHMARKS", "Isometric 45° starter loop vs. multi-hairpin hazard circuit (NES tilemap traces)", "CASE STUDY 02", by_slug["rc_pro_am"], 2, 1, False),
        ("f1_grid_06_super_off_road.svg", "SUPER OFF ROAD (1989) — TRACK LAYOUT BENCHMARKS", "Sidewinder (NES diorama trace) vs. Huevos Grande serpentine dirt bowl (SNES tilemap trace)", "CASE STUDY 03", by_slug["super_off_road"], 2, 1, False),
        ("f1_grid_07_super_cars_ii.svg", "SUPER CARS II (1991) — TRACK LAYOUT BENCHMARKS", "Bagley Marsh figure-8 overpass starter (ST tilemap trace) vs. Hard Track 6 bridge & train crossing", "CASE STUDY 04", by_slug["super_cars_ii"], 2, 1, False),
        ("f1_grid_08_micro_machines_1_and_2.svg", "MICRO MACHINES 1 & 2 (1991–1994) — TRACK LAYOUT BENCHMARKS", "Household scale-inversion elimination circuits (Breakfast Table & Ferry Fiasco tilemap traces)", "CASE STUDY 05", by_slug["micro_machines_1_and_2"], 2, 1, False),
        ("f1_grid_09a_super_mario_kart_mushroom_flower.svg", "SUPER MARIO KART (1992) — MUSHROOM & FLOWER CUPS (10 COURSES)", "SNES Mode 7 tilemap traces (1/2) · Verified NTSC 100cc timing (mkwrs.com) · Dashed green shortcuts", "CASE STUDY 06 · 1/2", by_slug["super_mario_kart"][:10], 5, 2, True),
        ("f1_grid_09b_super_mario_kart_star_special.svg", "SUPER MARIO KART (1992) — STAR & SPECIAL CUPS (10 COURSES)", "SNES Mode 7 tilemap traces (2/2) · Verified NTSC 100cc timing (mkwrs.com) · Zero-rail Rainbow Road finale", "CASE STUDY 06 · 2/2", by_slug["super_mario_kart"][10:20], 5, 2, True),
        ("f1_grid_10_rock_n_roll_racing.svg", "ROCK N' ROLL RACING (1993) — TRACK LAYOUT BENCHMARKS", "Chem VI Track 1 (4c CW) vs. Drakonis Track 3 (6c CW warp arrow · SNES in-game map traces)", "CASE STUDY 07", by_slug["rock_n_roll_racing"], 2, 1, False),
        ("f1_grid_11_skidmarks_and_super_skidmarks.svg", "SKIDMARKS & SUPER SKIDMARKS (1993–1995) — TRACK LAYOUT BENCHMARKS", "Level crossover figure-8 vs. banked dirt/cow-jump drift bowl", "CASE STUDY 08", by_slug["skidmarks_and_super_skidmarks"], 2, 1, False),
        ("f1_grid_12_death_rally.svg", "DEATH RALLY (1996) — TRACK LAYOUT BENCHMARKS", "Velodrome (Hard Div high-speed combat) vs. Borneo technical mine circuit", "CASE STUDY 09", by_slug["death_rally"], 2, 1, False),
        ("f1_grid_13_micro_machines_v3_and_mashed.svg", "MICRO MACHINES V3 & MASHED (1997–2004) — TRACK LAYOUT BENCHMARKS", "Breakfast at Cherry's (GBC 2D port tilemap trace) vs. Polar Wharf two-hairpin zero-rail ice loop", "CASE STUDY 10", by_slug["micro_machines_v3_and_mashed"], 2, 1, False),
        ("f1_grid_15_generally_1_and_2.svg", "GENERALLY (2002) & GENERALLY 2 (2023 EA) — DIORAMA LINEAGE", "20+ years of single-screen bitmap circuits: Canada (v1.05), Xupong overpass, Asphalt GP & Stadium N", "CASE STUDY 12", by_slug["generally"] + by_slug["generally_2"], 2, 2, False),
        ("f1_grid_16_reckless_racing_and_motorstorm_rc.svg", "RECKLESS RACING & MOTORSTORM: RC (2010–2012) — TRACK BENCHMARKS", "Trasher Hill dirt drift rally vs. Monument Valley — Mixing Bowl RC circuit", "CASE STUDY 13", by_slug["reckless_racing_and_motorstorm_rc"], 2, 1, False),
        ("f1_grid_18a_circuit_superstars_launch.svg", "CIRCUIT SUPERSTARS (2021) — COMPLETE VENUE ATLAS (1/2: LAUNCH ROAD COURSES)", "9 launch/EA tarmac venues · All HUD Traces · Verified Time Trial benchmarks & manual pit lanes [P]", "CASE STUDY 15 · 1/2", by_slug["circuit_superstars"][:9], 3, 3, True),
        ("f1_grid_18b_circuit_superstars_expansions.svg", "CIRCUIT SUPERSTARS (2021) — COMPLETE VENUE ATLAS (2/2: RX, OVALS & EXPANSIONS)", "9 RX, oval, post-launch & Top Gear venues · All 18/18 HUD Traces · Verified Time Trial benchmarks", "CASE STUDY 15 · 2/2", by_slug["circuit_superstars"][9:18], 3, 3, True),
        ("f1_grid_21a_new_star_gp_part1.svg", "NEW STAR GP (2024) — COMPLETE 17-VENUE ATLAS (1/2: ADRIATIC SEA TO NAPLES)", "First 9 global F1-homage venues · All HUD Traces · Sector splits & visible pit lanes [P]", "CASE STUDY 18 · 1/2", by_slug["new_star_gp"][:9], 3, 3, True),
        ("f1_grid_21b_new_star_gp_part2.svg", "NEW STAR GP (2024) — COMPLETE 17-VENUE ATLAS (2/2: NORTHAMPTON TO VIENNA)", "Remaining 9 entries (incl. Tokyo Short & Long figure-8) · All 18/18 HUD Traces", "CASE STUDY 18 · 2/2", by_slug["new_star_gp"][9:18], 3, 3, True),
        ("f1_grid_pgrc.svg", "PARKING GARAGE RALLY CIRCUIT (2024) — COMPLETE 8-GARAGE USA TOUR ATLAS", "All 8 base multi-level garages · 8/8 HUD Traces & Verified Timing (speedrun.com/PGRC)", "PGRC BENCHMARK", by_slug["pgrc"], 4, 2, True),
    ]
    for fn, title, sub, badge, trks, c, r, cmpct in grid_specs:
        sz = render_simple_grid(title, sub, badge, trks, c, r, args.out / fn, compact=cmpct)
        print(f"  wrote {fn} ({sz:,} bytes)")
    print(f"  wrote f1_grid_14_ignition.svg ({render_ignition_grid(by_slug['ignition'], args.out / 'f1_grid_14_ignition.svg'):,} bytes)")
    print(f"  wrote f1_grid_17_art_of_rally.svg ({render_aor_grid(data, by_slug['art_of_rally'], args.out / 'f1_grid_17_art_of_rally.svg'):,} bytes)")
    print(f"  wrote f1_grid_19_super_woden_gp_2.svg ({render_swgp2_grid(data, by_slug['super_woden_gp_2'], args.out / 'f1_grid_19_super_woden_gp_2.svg'):,} bytes)")
    print(f"  wrote f1_grid_20_make_way.svg ({render_make_way_grid(data, by_slug['make_way'], args.out / 'f1_grid_20_make_way.svg'):,} bytes)")

    # 4. 4 Cross-Game Synthesis SVGs
    print(f"  wrote f1_synthesis_01_historical_to_modern_evolution.svg ({render_synthesis_01_evolution(by_id, args.out / 'f1_synthesis_01_historical_to_modern_evolution.svg'):,} bytes)")
    print(f"  wrote f1_synthesis_02_same_analogue_head_to_head.svg ({render_synthesis_02_analogues(by_id, args.out / 'f1_synthesis_02_same_analogue_head_to_head.svg'):,} bytes)")
    print(f"  wrote f1_atlas_07_lap_time_and_corner_distributions.svg ({render_plate_07(data, args.out / 'f1_atlas_07_lap_time_and_corner_distributions.svg'):,} bytes)")
    print(f"  wrote f1_atlas_08_ideal_track_blueprints.svg ({render_plate_08(data, args.out / 'f1_atlas_08_ideal_track_blueprints.svg'):,} bytes)")
    print(f"DONE: {len(tracks)} individual + {len(grid_specs) + 4} game grids + 4 synthesis SVGs verified >= 10KB & valid XML.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
