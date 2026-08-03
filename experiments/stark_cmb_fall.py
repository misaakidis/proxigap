#!/usr/bin/env python3
"""The film of the fall: the crystal's sky frame by frame while falling to the singularity.

Frame k is the sky as seen from depth k — the Poincare disk built from the REMAINING tower
(layers k and below), so the boundary circle carries layer k's evaluation vector, the inner
annuli the deeper layers, and the centre the terminal value. The disk loses one annulus per
frame; the last frame is the singularity itself, a single uniform disk.

Reads the CSVs written by

    cd rust && cargo run --release -p crystalline --bin cmb

Outputs (per field):

    stark_cmb_fall_<field>_film.png/.svg       the filmstrip: frames left to right,
                                               honest row above, corrupted row below
    stark_cmb_fall_<field>_waterfall.png/.svg  per-frame angular power spectrum stacked by
                                               depth (x = scale, y = frame, colour = log
                                               power), with the one-scale-per-frame shift
                                               and the three dark multipoles marked

Pure standard library; the raster/PNG/SVG helpers are shared with the sky and heatmap scripts.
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
    svg_document,
    svg_text,
)
from stark_cmb_sky import load_shells  # noqa: E402

FIELDS = ("babybear", "goldilocks")
ROWS = ("honest", "corrupt")
ROW_TITLE = {"honest": "CRYSTAL (honest)", "corrupt": "MELT (corrupted)"}
FRAME_R = 74      # disk radius per film frame, in pixels
FRAME_PAD = 5
DARK_MULTIPOLE = (34, 74, 138)  # power exactly zero: an extinct multipole
MISSING = (62, 62, 70)          # a scale that does not exist at this depth


def grid_paste(rasters, cols, gap=6, bg=(11, 11, 16)):
    """Paste equally sized rasters into a grid, row-major."""
    w, h = rasters[0].w, rasters[0].h
    rows = (len(rasters) + cols - 1) // cols
    out = Raster(cols * (w + gap) - gap, rows * (h + gap) - gap, bg=bg)
    for i, r in enumerate(rasters):
        ox, oy = (i % cols) * (w + gap), (i // cols) * (h + gap)
        for y in range(h):
            src = r.buf[y * w * 3 : (y + 1) * w * 3]
            off = ((oy + y) * out.w + ox) * 3
            out.buf[off : off + len(src)] = src
    return out


# ------------------------------------------------------------------------ the filmstrip


def film_figure(field):
    from stark_cmb_sky import draw_disk

    shells = {v: load_shells(field, v) for v in ROWS}
    frames = len(shells["honest"])
    metrics_m = {k: r["m"] for k, r in load_fall_metrics(field)["honest"].items()}
    rasters = {}
    for v in ROWS:
        rasters[v] = [
            draw_disk(shells[v][k:], 0.0, 1.0, "linear", radius=FRAME_R, pad=FRAME_PAD)
            for k in range(frames)
        ]

    cell = 2 * (FRAME_R + FRAME_PAD)
    gap = 8
    left, top = 118, 132
    row_h = cell + 62
    width = left + frames * (cell + gap) - gap + 40
    height = top + 2 * row_h + 40

    body = [
        svg_text(
            left - 58,
            42,
            f"THE FALL — {field.upper()}: the sky at each depth, from the boundary to the singularity",
            size=20,
            weight="bold",
        ),
        svg_text(
            left - 58,
            66,
            "frame k is built from the remaining tower (layers k and below): the boundary circle "
            "carries layer k, the inner annuli the deeper layers, the centre the terminal value.",
            size=12,
            fill="#b9b9c6",
        ),
        svg_text(
            left - 58,
            84,
            "The infall is universal and scheduled — one layer per time step, hitting time exactly v. "
            "The disk loses one annulus per frame; the last frame is a single uniform disk.",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    for ri, v in enumerate(ROWS):
        y0 = top + ri * row_h
        body.append(svg_text(left - 12, y0 + cell / 2, ROW_TITLE[v], size=13, weight="bold", anchor="end"))
        for k in range(frames):
            x0 = left + k * (cell + gap)
            body.append(embed(rasters[v][k], x0, y0, cell, cell))
            m_true = int(metrics_m[k])
            body.append(
                svg_text(x0 + cell / 2, y0 + cell + 16, f"k = {k}", size=11, anchor="middle", fill="#e8e8ef")
            )
            body.append(
                svg_text(
                    x0 + cell / 2,
                    y0 + cell + 30,
                    f"m = {m_true}",
                    size=10,
                    anchor="middle",
                    fill="#9a9aa8",
                )
            )
            if k == frames - 1:
                body.append(
                    svg_text(
                        x0 + cell / 2,
                        y0 + cell + 46,
                        "singularity" if v == "honest" else "(not uniform)",
                        size=10,
                        anchor="middle",
                        fill="#66e0ff" if v == "honest" else "#ef476f",
                    )
                )
    body.append(
        svg_text(
            left - 58,
            top + 2 * row_h + 14,
            "colour = the cell's field value / p (injective: a constant shell is one colour). "
            "The crystal's last frame is uniform — the tower bottom is a number, not a configuration; "
            "the melt's is not.",
            size=12,
            fill="#b9b9c6",
        )
    )

    path = os.path.join(HERE, f"stark_cmb_fall_{field}_film")
    with open(path + ".png", "wb") as fh:
        fh.write(grid_paste(rasters["honest"] + rasters["corrupt"], frames).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


# ------------------------------------------------------------------------ the waterfall


def load_fall_power(field, tower="fri"):
    """-> {variant: {frame: {scale: power_per_cell}}} and the frame -> scales map."""
    _, rows = read_csv(os.path.join(HERE, "stark_cmb_fall_haar.csv"))
    out = {}
    for r in rows:
        if r["field"] != field or r["tower"] != tower:
            continue
        out.setdefault(r["variant"], {}).setdefault(int(r["frame"]), {})[int(r["scale"])] = float(
            r["power_per_cell"]
        )
    return out


def load_fall_metrics(field, tower="fri"):
    _, rows = read_csv(os.path.join(HERE, "stark_cmb_fall_metrics.csv"))
    out = {}
    for r in rows:
        if r["field"] != field or r["tower"] != tower:
            continue
        out.setdefault(r["variant"], {})[int(r["frame"])] = r
    return out


def waterfall_figure(field):
    power = load_fall_power(field)
    metrics = load_fall_metrics(field)
    frames = sorted(power["honest"])
    max_scale = max(s for f in power["honest"].values() for s in f)

    cw, ch = 30, 26
    pw, ph = max_scale * cw, len(frames) * ch
    left, top, gap = 120, 150, 96
    width = left + 2 * pw + gap + 190
    height = top + ph + 150

    vals = [v for var in power.values() for f in var.values() for v in f.values() if v > 0]
    hi = math.log10(max(vals))
    lo = hi - 3.0

    body = [
        svg_text(
            left - 60,
            42,
            f"THE WATERFALL — {field.upper()}: the angular power spectrum at every depth of the fall",
            size=20,
            weight="bold",
        ),
        svg_text(
            left - 60,
            66,
            "x = Haar scale of the CURRENT sky (finest at left, redshift 2^s); y = frame k, "
            "falling downward; colour = log10 power per cell.",
            size=12,
            fill="#b9b9c6",
        ),
        svg_text(
            left - 60,
            84,
            "Each frame has one scale fewer than the one above: the ladder shifts by exactly one "
            "scale per fold step (bit-level along the plain fold — B7).",
            size=12,
            fill="#b9b9c6",
        ),
        svg_text(
            left - 60,
            102,
            "Blue = power exactly zero (an extinct multipole); grey = the scale does not exist at "
            "that depth.",
            size=12,
            fill="#b9b9c6",
        ),
    ]

    rasters = []
    for pi, variant in enumerate(ROWS):
        ras = Raster(pw, ph, bg=MISSING)
        for row, k in enumerate(frames):
            scales = power[variant][k]
            for s in range(1, max_scale + 1):
                if s not in scales:
                    continue
                v = scales[s]
                c = DARK_MULTIPOLE if v <= 0.0 else colour((math.log10(v) - lo) / (hi - lo))
                ras.fill((s - 1) * cw, row * ch, s * cw - 1, (row + 1) * ch - 1, c)
        rasters.append(ras)

        x0 = left + pi * (pw + gap)
        body.append(embed(ras, x0, top, pw, ph))
        body.append(
            svg_text(x0 + pw / 2, top - 26, ROW_TITLE[variant], size=14, weight="bold", anchor="middle")
        )
        last = metrics[variant][frames[-1]]
        body.append(
            svg_text(
                x0 + pw / 2,
                top - 10,
                f"dark multipoles at k=0: {metrics[variant][0]['dark_scales']}   |   "
                f"at the bottom: {last['dark_scales']} of {last['scales']}",
                size=11,
                fill="#9a9aa8",
                anchor="middle",
            )
        )
        for s in range(1, max_scale + 1):
            body.append(
                svg_text(
                    x0 + (s - 0.5) * cw,
                    top + ph + 16,
                    str(s),
                    size=9,
                    fill="#b9b9c6",
                    anchor="middle",
                )
            )
        body.append(
            svg_text(
                x0 + pw / 2,
                top + ph + 36,
                "Haar scale s of the current sky",
                size=12,
                fill="#b9b9c6",
                anchor="middle",
            )
        )
        # the shift: the staircase where each frame's spectrum ends
        pts = []
        for row, k in enumerate(frames):
            width_k = max(power[variant][k])
            pts.append((x0 + width_k * cw, top + row * ch))
            pts.append((x0 + width_k * cw, top + (row + 1) * ch))
        poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        body.append(
            f'<polyline points="{poly}" fill="none" stroke="#66e0ff" stroke-width="2" opacity="0.9"/>'
        )

    for row, k in enumerate(frames):
        met = metrics["honest"][k]
        body.append(
            svg_text(
                left - 10,
                top + row * ch + ch / 2 + 4,
                f"k = {k}   m = {met['m']}",
                size=10,
                fill="#b9b9c6",
                anchor="end",
            )
        )
    # the horizon ledger, on the right
    body.append(
        svg_text(left + 2 * pw + gap + 16, top - 10, "erased behind (cells)", size=11, fill="#9a9aa8")
    )
    for row, k in enumerate(frames):
        met = metrics["honest"][k]
        body.append(
            svg_text(
                left + 2 * pw + gap + 16,
                top + row * ch + ch / 2 + 4,
                f"{int(met['erased_cells']):,}",
                size=10,
                fill="#b9b9c6",
            )
        )
    body.append(
        f'<rect x="{left - 60}" y="{top + ph + 52}" width="16" height="12" fill="rgb(34,74,138)" stroke="#555"/>'
    )
    body.append(svg_text(left - 38, top + ph + 62, "extinct multipole (power exactly 0)", size=11, fill="#b9b9c6"))
    body.append(
        f'<rect x="{left + 214}" y="{top + ph + 52}" width="16" height="12" fill="rgb(62,62,70)" stroke="#555"/>'
    )
    body.append(svg_text(left + 236, top + ph + 62, "scale absent at this depth", size=11, fill="#b9b9c6"))
    body.append(
        svg_text(
            left - 60,
            top + ph + 88,
            "The blue staircase is the edge of the spectrum: one scale lost per step. In the crystal "
            "the three coarsest scales are dark at EVERY depth, so the lit region shrinks by one "
            "scale per frame and reaches zero at the bottom; in the melt no scale is ever dark.",
            size=12,
            fill="#b9b9c6",
        )
    )

    path = os.path.join(HERE, f"stark_cmb_fall_{field}_waterfall")
    with open(path + ".png", "wb") as fh:
        fh.write(grid_paste(rasters, 2, gap=10).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


def main():
    for field in sys.argv[1:] or list(FIELDS):
        print(os.path.basename(film_figure(field)) + ".png/.svg")
        print(os.path.basename(waterfall_figure(field)) + ".png/.svg")


if __name__ == "__main__":
    main()
