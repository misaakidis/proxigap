#!/usr/bin/env python3
"""The SPARSE FILM: what the Crystalline verifier actually touched, beside the full state.

Left panel  — the full film: every frequency of every FRI layer of the honest codeword
              (the photograph taken with full access to the prover's state).
Middle/right— the verifier's film: only the positions the s = 32 queries opened, on
              otherwise-dark layers, with the final layer fully lit because it is sent in
              the clear. Honest and corrupted side by side: the marks are indistinguishable,
              which is the point.

Inputs: experiments/stark_heatmap_<field>_honest_binned.csv (from the heatmap driver) and
        experiments/stark_tomograph_<field>_<scenario>_opened.csv (from the tomograph driver).

Output: experiments/stark_tomograph_<field>_film.png / .svg

Pure standard library; the raster/PNG/SVG helpers are shared with the heatmap script.
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stark_crystallography_heatmap import (  # noqa: E402
    ABSENT,
    Raster,
    colour,
    colourbar,
    embed,
    load_binned,
    log_scale,
    read_csv,
    stack_rasters,
    svg_document,
    svg_text,
)

ROW_H = 24
PANEL_W = 512
MARK_W = 3  # minimum width of an opened-position mark, in pixels
UNOBSERVED = (16, 16, 22)  # a layer position the verifier never touched


def load_opened(field, scenario):
    """-> [{'m': m, 'marks': [(position, intensity)], 'cleartext': bool}] in fold order."""
    meta, rows = read_csv(
        os.path.join(HERE, f"stark_tomograph_{field}_{scenario}_opened.csv")
    )
    layers = {}
    for r in rows:
        li = int(r["layer"])
        layers.setdefault(
            li, {"m": int(r["m"]), "marks": [], "cleartext": r["cleartext"] == "true"}
        )
        layers[li]["marks"].append((int(r["position"]), float(r["value_intensity"])))
    return meta, [layers[i] for i in sorted(layers)]


def full_film_raster(field, nlayers, lo, hi):
    _, layers = load_binned(field, "honest")
    r = Raster(PANEL_W, nlayers * ROW_H)
    for li, L in enumerate(layers[:nlayers]):
        means = L["mean"]
        nb = len(means)
        for x in range(PANEL_W):
            v = means[x * nb // PANEL_W]
            c = ABSENT if v <= 0.0 else colour((math.log10(v) - lo) / (hi - lo))
            r.fill(x, li * ROW_H, x + 1, (li + 1) * ROW_H, c)
    return r


def sparse_film_raster(layers, lo, hi):
    r = Raster(PANEL_W, len(layers) * ROW_H, bg=UNOBSERVED)
    for li, L in enumerate(layers):
        m = L["m"]
        for pos, val in L["marks"]:
            x = pos * PANEL_W // m
            w = max(MARK_W, PANEL_W // m)
            c = ABSENT if val <= 0.0 else colour((math.log10(val) - lo) / (hi - lo))
            r.fill(x, li * ROW_H + 1, x + w, (li + 1) * ROW_H - 1, c)
    return r


def figure(field):
    _, honest = load_opened(field, "honest")
    _, corrupt = load_opened(field, "corrupt")
    nlayers = len(honest)

    vals = [v for L in honest + corrupt for _, v in L["marks"] if v > 0]
    lo, hi = log_scale(vals, decades=4.0)

    rasters = [
        full_film_raster(field, nlayers, lo, hi),
        sparse_film_raster(honest, lo, hi),
        sparse_film_raster(corrupt, lo, hi),
    ]
    titles = [
        ("THE FULL FILM", "every frequency of every layer (honest) — x = frequency r/m"),
        ("THE VERIFIER'S FILM — honest", "only what s = 32 queries opened — x = position i/m"),
        ("THE VERIFIER'S FILM — corrupted", "the same measurement on a rejected proof"),
    ]

    left, top, gap = 128, 104, 46
    width = left + 3 * PANEL_W + 2 * gap + 96
    height = top + nlayers * ROW_H + 128
    body = [
        svg_text(
            left - 56,
            40,
            f"INCOMPLETE TOMOGRAPHY OF A CRYSTALLINE STARK — {field.upper()} "
            f"(log n = 16, rate 1/8, s = 32)",
            size=19,
            weight="bold",
        ),
        svg_text(
            left - 56,
            62,
            "left: the state with full access. right: the verifier's measurement record — "
            "dark = never touched. The quorum fills in as the tower folds; the final layer "
            "is complete (sent in the clear).",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    for p, raster in enumerate(rasters):
        x0 = left + p * (PANEL_W + gap)
        body.append(embed(raster, x0, top, PANEL_W, nlayers * ROW_H))
        body.append(svg_text(x0, top - 30, titles[p][0], size=14, weight="bold"))
        body.append(svg_text(x0, top - 14, titles[p][1], size=11, fill="#9a9aa8"))
        for frac, lab in ((0.0, "0"), (0.5, "1/2"), (1.0, "1")):
            xt = x0 + int(frac * PANEL_W)
            anchor = "end" if frac == 1.0 else ("start" if frac == 0.0 else "middle")
            body.append(
                svg_text(
                    xt,
                    top + nlayers * ROW_H + 18,
                    lab,
                    size=11,
                    fill="#b9b9c6",
                    anchor=anchor,
                )
            )
        if p == 0:
            xb = x0 + PANEL_W // 8
            body.append(
                f'<line x1="{xb}" y1="{top}" x2="{xb}" y2="{top + nlayers * ROW_H}" '
                f'stroke="#66e0ff" stroke-width="1" stroke-dasharray="4,4" opacity="0.85"/>'
            )
            body.append(
                svg_text(xb + 5, top + nlayers * ROW_H + 32, "band edge 1/8", size=11, fill="#66e0ff")
            )
    # layer labels on the left, coverage on the right
    for li, L in enumerate(honest):
        yc = top + li * ROW_H + ROW_H // 2 + 4
        body.append(
            svg_text(left - 10, yc, f"layer {li}  m={L['m']}", size=10, fill="#b9b9c6", anchor="end")
        )
        cov = len(L["marks"]) / L["m"]
        tag = "COMPLETE" if L["cleartext"] or cov >= 1.0 else f"{100 * cov:.2f}%"
        body.append(
            svg_text(
                left + 3 * PANEL_W + 2 * gap + 10,
                yc,
                tag,
                size=10,
                fill="#66e0ff" if tag == "COMPLETE" else "#b9b9c6",
            )
        )
    body.append(
        svg_text(
            left + 3 * PANEL_W + 2 * gap + 10,
            top - 14,
            "coverage",
            size=10,
            fill="#9a9aa8",
        )
    )
    body.append(colourbar(left, top + nlayers * ROW_H + 56, 260, 14, lo, hi, "log10 intensity of the value"))

    path = os.path.join(HERE, f"stark_tomograph_{field}_film")
    with open(path + ".png", "wb") as fh:
        fh.write(stack_rasters(rasters, gap=8).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


def main():
    for field in sys.argv[1:] or ["babybear", "goldilocks"]:
        p = figure(field)
        print(f"{os.path.basename(p)}.png/.svg")


if __name__ == "__main__":
    main()
