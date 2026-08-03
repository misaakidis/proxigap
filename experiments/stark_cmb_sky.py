#!/usr/bin/env python3
"""The crystal's sky: the Poincare-disk view of a Crystalline STARK's fold tower.

Reads the CSVs written by

    cd rust && cargo run --release -p crystalline --bin cmb

and renders, per field:

  stark_cmb_<field>_sky.png/.svg       the radial sky map -- observer at the centre, tree
                                       depth as hyperbolic radius, each FRI layer an
                                       annulus, the leaf field on the boundary circle and
                                       the terminal layer at the centre. Honest | corrupted
                                       | condensate coset.
  stark_cmb_<field>_multipole.png/.svg the same disk in the tree's multipole basis: one
                                       annulus per Haar scale (fine scales outside, coarse
                                       inside), which is where the crystal's extinction is
                                       visible.
  stark_cmb_<field>_power.png/.svg     the C_l analogue: per-scale Haar power vs scale,
                                       labelled with each scale's 2^k redshift.

Pure standard library; raster/PNG/SVG helpers are shared with the heatmap script.
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stark_crystallography_heatmap import (  # noqa: E402
    Raster,
    colour,
    embed,
    read_csv,
    stack_rasters,
    svg_document,
    svg_text,
)

FIELDS = ("babybear", "goldilocks")
VARIANTS = ("honest", "corrupt", "coset")
TITLE = {
    "honest": "HONEST  (rate-1/8 crystal)",
    "corrupt": "CORRUPTED  (the melt)",
    "coset": "CONDENSATE COSET",
}
R = 300           # disk radius in pixels
PAD = 14
STEP = 0.2        # hyperbolic distance per tree level (cosmetic)
EXACT_ZERO = (34, 38, 52)   # a cell that is exactly zero: a systematic absence
OUTSIDE = (11, 11, 16)


# ------------------------------------------------------------------ disk geometry


def radii(levels):
    """Euclidean radii of the level boundaries, Poincare convention r = tanh(rho/2).

    Level `i` occupies the annulus [b[i+1], b[i]]; b[0] is the boundary circle and
    b[levels] = 0 is the centre. Equal hyperbolic thickness means the shells crowd against
    the boundary — the boundary circle is at infinity.
    """
    top = math.tanh(levels * STEP / 2)
    return [math.tanh((levels - i) * STEP / 2) / top for i in range(levels + 1)]


def draw_disk(rings, lo, hi, mode="log", radius=None, pad=None):
    """Render one disk. `rings` is a list, outermost first, of (cells, [value per cell]).

    `mode` is "linear" for the sky (the cell holds a field value in [0, 1), which has no
    magnitude structure to compress) or "log" for the multipole sky (the cell holds an
    intensity spanning many decades).
    """
    radius = R if radius is None else radius
    pad = PAD if pad is None else pad
    b = radii(len(rings))
    size = 2 * (radius + pad)
    ras = Raster(size, size, bg=OUTSIDE)
    cx = cy = radius + pad
    for py in range(size):
        dy = py - cy + 0.5
        for px in range(size):
            dx = px - cx + 0.5
            rr = math.hypot(dx, dy) / radius
            if rr > b[0]:
                continue
            level = 0
            while level < len(rings) - 1 and rr < b[level + 1]:
                level += 1
            cells, values = rings[level]
            ang = (math.atan2(dy, dx) / (2 * math.pi)) % 1.0
            v = values[min(int(ang * cells), cells - 1)]
            if v is None or v <= 0.0:
                c = EXACT_ZERO
            elif mode == "linear":
                c = colour((v - lo) / (hi - lo))
            else:
                c = colour((math.log10(v) - lo) / (hi - lo))
            off = (py * size + px) * 3
            ras.buf[off : off + 3] = bytes(c)
    return ras


# ---------------------------------------------------------------------- data loading


def load_shells(field, variant):
    """-> [(cells, [sample VALUE per cell])] for the FRI layers, outermost (layer 0) first.

    The sky is coloured by the field value's canonical representative over p, which is
    injective: a genuinely constant shell renders as exactly one colour, whereas the squared
    centered intensity would merge c with -c.
    """
    _, rows = read_csv(os.path.join(HERE, f"stark_cmb_{field}_{variant}_shells.csv"))
    layers = {}
    for r in rows:
        li = int(r["layer"])
        layers.setdefault(li, (int(r["cells"]), []))[1].append(float(r["sample_value"]))
    return [layers[i] for i in sorted(layers)]


def load_wavelet(field, variant):
    """-> [(cells, [sample intensity per cell])] by Haar scale, finest (scale 1) first."""
    _, rows = read_csv(os.path.join(HERE, f"stark_cmb_{field}_{variant}_wavelet.csv"))
    scales = {}
    for r in rows:
        k = int(r["scale"])
        scales.setdefault(k, (int(r["cells"]), []))[1].append(float(r["sample_intensity"]))
    return [scales[k] for k in sorted(scales)]


def load_power(field):
    """-> {variant: [(scale, cells, redshift, power_per_cell, occupancy)]}"""
    _, rows = read_csv(os.path.join(HERE, "stark_cmb_haar.csv"))
    out = {}
    for r in rows:
        if r["field"] != field:
            continue
        out.setdefault(r["variant"], []).append(
            (
                int(r["scale"]),
                int(r["cells"]),
                int(r["redshift"]),
                float(r["power_per_cell"]),
                float(r["occupancy"]),
            )
        )
    return out


def load_runs():
    _, rows = read_csv(os.path.join(HERE, "stark_cmb_runs.csv"))
    return {(r["field"], r["variant"]): r for r in rows}


def scale_range(values, decades):
    pos = [v for v in values if v and v > 0]
    if not pos:
        return -1.0, 0.0
    hi = math.log10(max(pos))
    lo = max(math.log10(min(pos)), hi - decades)
    return lo, hi


# --------------------------------------------------------------------- the disk figures


def disk_figure(field, runs, kind):
    """kind is 'sky' (FRI layers) or 'multipole' (Haar scales)."""
    loader = load_shells if kind == "sky" else load_wavelet
    panels = [loader(field, v) for v in VARIANTS]
    allv = [v for p in panels for _, vals in p for v in vals if v and v > 0]
    if kind == "sky":
        lo, hi, mode = 0.0, 1.0, "linear"
    else:
        lo, hi = scale_range(allv, 12.0)
        mode = "log"
    rasters = [draw_disk(p, lo, hi, mode) for p in panels]

    size = 2 * (R + PAD)
    left, top, gap = 40, 118, 40
    width = left + 3 * size + 2 * gap + 40
    height = top + size + 132
    if kind == "sky":
        head = (
            f"THE CRYSTAL'S SKY — {field.upper()}  "
            "(Poincare disk: observer at the centre, one annulus per FRI layer)"
        )
        sub = (
            "radius = tree depth (hyperbolic, equal thickness per fold step, so the boundary "
            "circle is at infinity); angle = the tree arc (bit-reversed index), so a layer's "
            "cells are the dyadic arcs of the boundary. Outermost ring = the leaf field; "
            "centre = the terminal layer."
        )
    else:
        head = (
            f"THE MULTIPOLE SKY — {field.upper()}  "
            "(one annulus per Haar scale: the tree's spherical harmonics)"
        )
        sub = (
            "outermost = scale 1 (finest, redshift 2), inward = coarser scales and deeper "
            "lookback; grey-blue = a coefficient that is EXACTLY zero. The crystal's three "
            "innermost rings are extinct; the coset lights exactly those."
        )
    body = [
        svg_text(left, 40, head, size=19, weight="bold"),
        svg_text(left, 62, sub[: len(sub) // 2 + 40], size=12, fill="#b9b9c6"),
        svg_text(left, 80, sub[len(sub) // 2 + 40 :], size=12, fill="#b9b9c6"),
    ]
    for p, variant in enumerate(VARIANTS):
        x0 = left + p * (size + gap)
        body.append(embed(rasters[p], x0, top, size, size))
        run = runs[(field, variant)]
        body.append(svg_text(x0 + size / 2, top - 30, TITLE[variant], size=14, weight="bold", anchor="middle"))
        verdict = "verifier ACCEPTS" if run["accepted"] == "true" else "verifier REJECTS"
        terminal = "terminal layer CONSTANT" if run["terminal_constant"] == "true" else "terminal layer speckled"
        body.append(
            svg_text(
                x0 + size / 2,
                top - 12,
                f"{verdict}   |   {terminal}   |   dT/T = {float(run['sky_contrast']):.2f}",
                size=11,
                fill="#9a9aa8",
                anchor="middle",
            )
        )
        body.append(
            svg_text(
                x0 + size / 2,
                top + size + 22,
                "boundary = the tree's Cantor sky" if kind == "sky" else "outer = fine scales, inner = coarse",
                size=11,
                fill="#b9b9c6",
                anchor="middle",
            )
        )
    body.append(
        svg_text(
            left,
            top + size + 58,
            (
                "colour = the cell's field value / p, 0 .. 1 (an injective colouring: a constant "
                "shell is one colour)"
                if kind == "sky"
                else f"colour = log10 intensity of the cell's coefficient, {lo:.1f} .. {hi:.1f}"
            )
            + "   (grey-blue = exactly zero: a systematic absence)",
            size=12,
            fill="#b9b9c6",
        )
    )
    path = os.path.join(HERE, f"stark_cmb_{field}_{kind}")
    with open(path + ".png", "wb") as fh:
        fh.write(stack_rasters(rasters, gap=10).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


# ------------------------------------------------------------------- the power spectrum

SERIES = {
    "honest": ("#ffd166", "crystal (honest)"),
    "corrupt": ("#ef476f", "melt (corrupted)"),
    "coset": ("#4cc9f0", "condensate coset"),
}
FLOOR = -13.0


def line(ras, x0, y0, x1, y1, rgb, w=2):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        x = int(round(x0 + (x1 - x0) * t))
        y = int(round(y0 + (y1 - y0) * t))
        ras.fill(x - w // 2, y - w // 2, x + (w + 1) // 2, y + (w + 1) // 2, rgb)


def power_figure(field, runs):
    data = load_power(field)
    scales = sorted({s for rows in data.values() for s, *_ in rows})
    plot_w, plot_h = 780, 360
    left, top = 96, 120
    width, height = left + plot_w + 260, top + plot_h + 140

    def sx(scale):
        return left + (scale - scales[0]) * plot_w / (len(scales) - 1)

    def sy(logp):
        return top + plot_h - (logp - FLOOR) * plot_h / (0.0 - FLOOR)

    ras = Raster(width, height, bg=(11, 11, 16))
    # plot frame and ticks, so the PNG reads as a plot on its own (the SVG carries the text)
    frame = (58, 58, 70)
    line(ras, left, top, left + plot_w, top, frame, 1)
    line(ras, left, top + plot_h, left + plot_w, top + plot_h, frame, 1)
    line(ras, left, top, left, top + plot_h, frame, 1)
    line(ras, left + plot_w, top, left + plot_w, top + plot_h, frame, 1)
    body = [
        svg_text(
            left - 56,
            42,
            f"THE TREE'S ANGULAR POWER SPECTRUM — {field.upper()}  (the C_l analogue)",
            size=19,
            weight="bold",
        ),
        svg_text(
            left - 56,
            64,
            "per-scale Haar power per cell against scale k; scale k is the layer peeled at "
            "fold step k, arriving redshifted by 2^k.",
            size=12,
            fill="#b9b9c6",
        ),
        svg_text(
            left - 56,
            82,
            "Large angular scales are to the RIGHT (few, coarse cells) — the crystal's "
            "extinction is a low-multipole cutoff.",
            size=12,
            fill="#b9b9c6",
        ),
        f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#101018" stroke="#3a3a46"/>',
    ]
    # grid + axes
    for dec in range(int(FLOOR), 1):
        y = sy(dec)
        body.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="#2a2a36"/>'
        )
        body.append(svg_text(left - 8, y + 4, f"1e{dec}", size=10, fill="#b9b9c6", anchor="end"))
        line(ras, left, sy(dec), left + plot_w, sy(dec), (36, 36, 48), 1)
    for s in scales:
        x = sx(s)
        line(ras, x, top + plot_h, x, top + plot_h + 6, frame, 1)
        body.append(svg_text(x, top + plot_h + 18, str(s), size=10, fill="#b9b9c6", anchor="middle"))
        body.append(
            svg_text(x, top + plot_h + 34, f"2^{s}", size=9, fill="#7a7a88", anchor="middle")
        )
    body.append(
        svg_text(left + plot_w / 2, top + plot_h + 58, "Haar scale k   (redshift 2^k)", size=12, fill="#b9b9c6", anchor="middle")
    )
    body.append(
        f'<text x="{22}" y="{top + plot_h / 2}" font-family="DejaVu Sans,Helvetica,Arial,sans-serif" '
        f'font-size="12" fill="#b9b9c6" transform="rotate(-90 22 {top + plot_h / 2})" '
        f'text-anchor="middle">power per cell</text>'
    )
    # the thermal level
    thermal = math.log10(1.0 / 12.0)
    for i in range(0, plot_w, 12):
        ras.fill(left + i, int(sy(thermal)), left + i + 6, int(sy(thermal)) + 1, (142, 202, 230))
    body.append(
        f'<line x1="{left}" y1="{sy(thermal):.1f}" x2="{left + plot_w}" y2="{sy(thermal):.1f}" '
        f'stroke="#8ecae6" stroke-width="1" stroke-dasharray="5,5"/>'
    )
    body.append(
        svg_text(left + plot_w - 6, sy(thermal) - 6, "thermal level 1/12", size=10, fill="#8ecae6", anchor="end")
    )

    for variant, rows in data.items():
        col, label = SERIES[variant]
        rgb = tuple(int(col[i : i + 2], 16) for i in (1, 3, 5))
        pts = []
        zeros = []
        for scale, _cells, _z, ppc, _occ in sorted(rows):
            y = sy(math.log10(ppc)) if ppc > 0 else sy(FLOOR + 0.25)
            if ppc <= 0:
                zeros.append((sx(scale), y))
            pts.append((sx(scale), y))
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        body.append(
            f'<polyline points="{poly}" fill="none" stroke="{col}" stroke-width="2.5" '
            f'stroke-linejoin="round"/>'
        )
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            line(ras, x0, y0, x1, y1, rgb, 2)
        for x, y in pts:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{col}"/>')
            ras.fill(int(x) - 2, int(y) - 2, int(x) + 3, int(y) + 3, rgb)
        for x, y in zeros:
            body.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{col}" stroke-width="2"/>'
            )
    # legend
    ly = top + 16
    for variant in VARIANTS:
        col, label = SERIES[variant]
        run = runs[(field, variant)]
        body.append(f'<rect x="{left + plot_w + 24}" y="{ly - 10}" width="18" height="4" fill="{col}"/>')
        body.append(svg_text(left + plot_w + 50, ly - 4, label, size=12))
        body.append(
            svg_text(
                left + plot_w + 50,
                ly + 12,
                "accepted" if run["accepted"] == "true" else "rejected",
                size=10,
                fill="#9a9aa8",
            )
        )
        ly += 44
    body.append(
        svg_text(
            left + plot_w + 24,
            ly + 6,
            "hollow marker = power exactly 0",
            size=11,
            fill="#b9b9c6",
        )
    )
    body.append(
        svg_text(
            left + plot_w + 24,
            ly + 24,
            "(plotted at the floor)",
            size=10,
            fill="#7a7a88",
        )
    )

    path = os.path.join(HERE, f"stark_cmb_{field}_power")
    with open(path + ".png", "wb") as fh:
        fh.write(ras.png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


def main():
    runs = load_runs()
    for field in sys.argv[1:] or list(FIELDS):
        for kind in ("sky", "multipole"):
            print(os.path.basename(disk_figure(field, runs, kind)) + ".png/.svg")
        print(os.path.basename(power_figure(field, runs)) + ".png/.svg")


if __name__ == "__main__":
    main()
