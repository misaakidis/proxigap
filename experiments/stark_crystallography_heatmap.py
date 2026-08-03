#!/usr/bin/env python3
"""Render the crystallography heatmaps of a Crystalline (FRI) STARK's layers.

Input: the CSVs written by the Rust driver

    cd rust && cargo run --release -p crystalline --bin heatmap

Output (in this directory):

    stark_heatmap_<field>_main.png/.svg       x = frequency r/m, y = FRI layer,
                                              colour = log10 mean |f_hat(r)|^2;
                                              three panels: honest | corrupted | condensate coset
    stark_heatmap_<field>_tomogram.png/.svg   x = v_2(r) shell j (plus a DC column),
                                              y = FRI layer, colour = log10 shell energy

Pure standard library: the PNG is emitted by hand (zlib + struct) and the SVG wrapper
embeds it as a data URI, so the figures carry their own axis labels without matplotlib.
"""

import base64
import math
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ("babybear", "goldilocks")
VARIANTS = ("honest", "corrupt", "coset")
VARIANT_TITLE = {
    "honest": "HONEST  (rate-1/8 codeword)",
    "corrupt": "CORRUPTED  (n/16 positions)",
    "coset": "CONDENSATE COSET  (honest + full block)",
}

# ---------------------------------------------------------------- raster + PNG


class Raster:
    """A tiny RGB raster with rectangle fills."""

    def __init__(self, w, h, bg=(10, 10, 14)):
        self.w, self.h = w, h
        self.buf = bytearray(bytes(bg) * (w * h))

    def fill(self, x0, y0, x1, y1, rgb):
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(self.w, x1), min(self.h, y1)
        row = bytes(rgb) * max(0, x1 - x0)
        for y in range(y0, y1):
            off = (y * self.w + x0) * 3
            self.buf[off : off + len(row)] = row

    def png(self):
        raw = bytearray()
        stride = self.w * 3
        for y in range(self.h):
            raw.append(0)
            raw += self.buf[y * stride : (y + 1) * stride]

        def chunk(tag, data):
            return (
                struct.pack(">I", len(data))
                + tag
                + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
            )

        head = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", head)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b"")
        )


# "inferno"-like ramp: black -> violet -> red -> orange -> yellow -> white.
ANCHORS = [
    (0.00, (0, 0, 4)),
    (0.15, (40, 11, 84)),
    (0.30, (101, 21, 110)),
    (0.45, (159, 42, 99)),
    (0.60, (212, 72, 66)),
    (0.75, (245, 125, 21)),
    (0.90, (250, 193, 39)),
    (1.00, (252, 255, 164)),
]
ABSENT = (18, 18, 24)  # exactly zero amplitude: a systematic absence
MISSING = (44, 44, 52)  # cell does not exist at this layer


def colour(t):
    t = min(1.0, max(0.0, t))
    for (a, ca), (b, cb) in zip(ANCHORS, ANCHORS[1:]):
        if t <= b:
            u = 0.0 if b == a else (t - a) / (b - a)
            return tuple(int(round(ca[i] + u * (cb[i] - ca[i]))) for i in range(3))
    return ANCHORS[-1][1]


# ---------------------------------------------------------------- CSV loading


def read_csv(path):
    """Read one of the driver's CSVs: '#' comment lines, then a header row."""
    rows, header, meta = [], None, ""
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("#"):
                if not meta:
                    meta = line.lstrip("# ")
                continue
            if header is None:
                header = line.split(",")
                continue
            if line:
                rows.append(dict(zip(header, line.split(","))))
    return meta, rows


def load_binned(field, variant):
    """-> (meta, {layer: {'m': m, 'mean': [...]}}) in fold order."""
    meta, rows = read_csv(
        os.path.join(HERE, f"stark_heatmap_{field}_{variant}_binned.csv")
    )
    layers = {}
    for r in rows:
        li = int(r["layer"])
        layers.setdefault(li, {"m": int(r["m"]), "mean": []})
        layers[li]["mean"].append(float(r["mean_intensity"]))
    return meta, [layers[i] for i in sorted(layers)]


def load_tomogram(field, variant):
    """-> (meta, [{'m': m, 'energy': [...]}]) with energy indexed by shell j."""
    meta, rows = read_csv(
        os.path.join(HERE, f"stark_heatmap_{field}_{variant}_tomogram.csv")
    )
    layers = {}
    for r in rows:
        li = int(r["layer"])
        layers.setdefault(li, {"m": int(r["m"]), "energy": []})
        layers[li]["energy"].append(float(r["energy"]))
    return meta, [layers[i] for i in sorted(layers)]


def load_runs():
    _, rows = read_csv(os.path.join(HERE, "stark_heatmap_runs.csv"))
    return {(r["field"], r["variant"]): r for r in rows}


# ---------------------------------------------------------------- SVG wrapper


def svg_text(x, y, s, size=13, fill="#e8e8ef", anchor="start", weight="normal"):
    esc = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (
        f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Helvetica,Arial,sans-serif" '
        f'font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
        f'font-weight="{weight}">{esc}</text>'
    )


def svg_document(width, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
        f'<rect width="{width}" height="{height}" fill="#0b0b10"/>' + body + "</svg>"
    )


def embed(raster, x, y, w, h):
    b64 = base64.b64encode(raster.png()).decode("ascii")
    return (
        f'<image x="{x}" y="{y}" width="{w}" height="{h}" image-rendering="pixelated" '
        f'xlink:href="data:image/png;base64,{b64}"/>'
    )


def colourbar(x, y, w, h, lo, hi, label):
    stops = "".join(
        '<stop offset="%.3f" stop-color="rgb(%d,%d,%d)"/>' % ((i / 16.0,) + colour(i / 16.0))
        for i in range(17)
    )
    out = [
        f'<defs><linearGradient id="cb" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#cb)" stroke="#555"/>',
        svg_text(x, y - 8, label, size=12, fill="#b9b9c6"),
        svg_text(x, y + h + 16, "%.1f" % lo, size=11, fill="#b9b9c6"),
        svg_text(x + w, y + h + 16, "%.1f" % hi, size=11, fill="#b9b9c6", anchor="end"),
        f'<rect x="{x + w + 26}" y="{y}" width="{h}" height="{h}" fill="rgb(%d,%d,%d)" stroke="#555"/>'
        % ABSENT,
        svg_text(x + w + 32 + h, y + h - 3, "exactly zero (systematic absence)", size=11, fill="#b9b9c6"),
    ]
    return "".join(out)


# ---------------------------------------------------------------- the figures

ROW_H = 24  # pixels per FRI layer in the raster
PANEL_W = 512  # raster columns of the main heatmap (normalized frequency axis)


def log_scale(values, decades=4.0):
    """Colour scale over the positive values: [max - decades, max] in log10."""
    pos = [v for v in values if v > 0.0]
    if not pos:
        return -1.0, 0.0
    hi = math.log10(max(pos))
    lo = max(math.log10(min(pos)), hi - decades)
    if hi - lo < 1e-9:
        lo, hi = hi - 1.0, hi
    return lo, hi


def main_figure(field, runs):
    panels = [(v,) + load_binned(field, v) for v in VARIANTS]
    nlayers = len(panels[0][2])
    allvals = [v for _, _, layers in panels for L in layers for v in L["mean"]]
    lo, hi = log_scale(allvals)

    rasters = []
    for _, _, layers in panels:
        r = Raster(PANEL_W, nlayers * ROW_H)
        for li, L in enumerate(layers):
            means = L["mean"]
            nb = len(means)
            for x in range(PANEL_W):
                v = means[x * nb // PANEL_W]
                c = ABSENT if v <= 0.0 else colour((math.log10(v) - lo) / (hi - lo))
                r.fill(x, li * ROW_H, x + 1, (li + 1) * ROW_H, c)
        rasters.append(r)

    left, top, gap = 118, 96, 46
    width = left + 3 * PANEL_W + 2 * gap + 40
    height = top + nlayers * ROW_H + 132
    body = [
        svg_text(
            left - 46,
            40,
            f"CRYSTALLOGRAPHY OF A CRYSTALLINE STARK — {field.upper()}  "
            f"(log n = {runs[(field, 'honest')]['log_n']}, rate 1/8, "
            f"{len(VARIANTS)} codewords, every FRI layer)",
            size=19,
            weight="bold",
        ),
        svg_text(
            left - 46,
            62,
            "x = frequency r/m (normalized per layer)   y = FRI layer, folding downward   "
            "colour = log10 mean |f_hat(r)|^2",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    for p, (variant, _, layers) in enumerate(panels):
        x0 = left + p * (PANEL_W + gap)
        y0 = top
        body.append(embed(rasters[p], x0, y0, PANEL_W, nlayers * ROW_H))
        run = runs[(field, variant)]
        verdict = "verifier ACCEPTS" if run["verified"] == "true" else "verifier REJECTS"
        body.append(svg_text(x0, y0 - 26, VARIANT_TITLE[variant], size=14, weight="bold"))
        body.append(svg_text(x0, y0 - 10, verdict, size=11, fill="#9a9aa8"))
        # band edge marker at r/m = 1/8 and axis ticks
        xb = x0 + PANEL_W // 8
        body.append(
            f'<line x1="{xb}" y1="{y0}" x2="{xb}" y2="{y0 + nlayers * ROW_H}" '
            f'stroke="#66e0ff" stroke-width="1" stroke-dasharray="4,4" opacity="0.85"/>'
        )
        body.append(svg_text(xb + 5, y0 + nlayers * ROW_H + 30, "1/8", size=11, fill="#66e0ff"))
        for frac, lab in ((0.0, "0"), (0.25, "1/4"), (0.5, "1/2"), (1.0, "1")):
            xt = x0 + int(frac * PANEL_W)
            body.append(
                f'<line x1="{xt}" y1="{y0 + nlayers * ROW_H}" x2="{xt}" '
                f'y2="{y0 + nlayers * ROW_H + 5}" stroke="#8a8a98"/>'
            )
            anchor = "end" if frac == 1.0 else ("start" if frac == 0.0 else "middle")
            body.append(
                svg_text(xt, y0 + nlayers * ROW_H + 18, lab, size=11, fill="#b9b9c6", anchor=anchor)
            )
        body.append(
            svg_text(
                x0 + PANEL_W // 2,
                y0 + nlayers * ROW_H + 48,
                "frequency  r / m",
                size=12,
                fill="#b9b9c6",
                anchor="middle",
            )
        )
    # layer axis (left-most panel only)
    for li, L in enumerate(panels[0][2]):
        yc = top + li * ROW_H + ROW_H // 2 + 4
        body.append(
            svg_text(left - 10, yc, f"layer {li}  m={L['m']}", size=10, fill="#b9b9c6", anchor="end")
        )
    body.append(
        colourbar(left, top + nlayers * ROW_H + 66, 260, 14, lo, hi, "log10 mean intensity")
    )
    path = os.path.join(HERE, f"stark_heatmap_{field}_main")
    with open(path + ".png", "wb") as fh:
        fh.write(stack_rasters(rasters, gap=8).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path, lo, hi


def stack_rasters(rasters, gap=8):
    """Glue the panels side by side into one standalone PNG (no labels)."""
    h = max(r.h for r in rasters)
    w = sum(r.w for r in rasters) + gap * (len(rasters) - 1)
    out = Raster(w, h, bg=(11, 11, 16))
    x = 0
    for r in rasters:
        for y in range(r.h):
            src = r.buf[y * r.w * 3 : (y + 1) * r.w * 3]
            off = (y * out.w + x) * 3
            out.buf[off : off + len(src)] = src
        x += r.w + gap
    return out


def tomogram_figure(field, runs):
    panels = [(v,) + load_tomogram(field, v) for v in VARIANTS]
    nlayers = len(panels[0][2])
    top_shell = panels[0][2][0]["m"].bit_length() - 1  # log2(n)
    cell = 30
    ncols = top_shell + 1  # shells 0..log2(n)-1 plus one DC column
    allvals = [v for _, _, layers in panels for L in layers for v in L["energy"]]
    lo, hi = log_scale(allvals, decades=5.0)

    rasters = []
    for _, _, layers in panels:
        r = Raster(ncols * cell, nlayers * ROW_H, bg=(11, 11, 16))
        for li, L in enumerate(layers):
            k = L["m"].bit_length() - 1  # log2(m); shells 0..k-1 plus DC at index k
            for j in range(ncols):
                if j == ncols - 1:  # DC column
                    v = L["energy"][k]
                elif j < k:
                    v = L["energy"][j]
                else:
                    r.fill(j * cell, li * ROW_H, (j + 1) * cell - 1, (li + 1) * ROW_H - 1, MISSING)
                    continue
                c = ABSENT if v <= 0.0 else colour((math.log10(v) - lo) / (hi - lo))
                r.fill(j * cell, li * ROW_H, (j + 1) * cell - 1, (li + 1) * ROW_H - 1, c)
        rasters.append(r)

    pw = ncols * cell
    left, top, gap = 118, 96, 46
    width = left + 3 * pw + 2 * gap + 40
    height = top + nlayers * ROW_H + 132
    body = [
        svg_text(
            left - 46,
            40,
            f"LAYER TOMOGRAM — {field.upper()}  (energy per v2(r) shell, every FRI layer)",
            size=19,
            weight="bold",
        ),
        svg_text(
            left - 46,
            62,
            "x = 2-adic shell j = v2(r)   y = FRI layer   colour = log10 of the shell's summed "
            "intensity   grey = shell absent at that layer",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    for p, (variant, _, _layers) in enumerate(panels):
        x0 = left + p * (pw + gap)
        y0 = top
        body.append(embed(rasters[p], x0, y0, pw, nlayers * ROW_H))
        run = runs[(field, variant)]
        verdict = "verifier ACCEPTS" if run["verified"] == "true" else "verifier REJECTS"
        body.append(svg_text(x0, y0 - 26, VARIANT_TITLE[variant], size=14, weight="bold"))
        body.append(svg_text(x0, y0 - 10, verdict, size=11, fill="#9a9aa8"))
        for j in range(ncols):
            lab = "DC" if j == ncols - 1 else str(j)
            body.append(
                svg_text(
                    x0 + j * cell + cell // 2,
                    y0 + nlayers * ROW_H + 16,
                    lab,
                    size=10,
                    fill="#b9b9c6",
                    anchor="middle",
                )
            )
        body.append(
            svg_text(
                x0 + pw // 2,
                y0 + nlayers * ROW_H + 40,
                "shell  j = v2(r)",
                size=12,
                fill="#b9b9c6",
                anchor="middle",
            )
        )
    for li, L in enumerate(panels[0][2]):
        yc = top + li * ROW_H + ROW_H // 2 + 4
        body.append(
            svg_text(left - 10, yc, f"layer {li}  m={L['m']}", size=10, fill="#b9b9c6", anchor="end")
        )
    body.append(colourbar(left, top + nlayers * ROW_H + 66, 260, 14, lo, hi, "log10 shell energy"))
    path = os.path.join(HERE, f"stark_heatmap_{field}_tomogram")
    with open(path + ".png", "wb") as fh:
        fh.write(stack_rasters(rasters, gap=8).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path, lo, hi


def main():
    fields = sys.argv[1:] or list(FIELDS)
    runs = load_runs()
    for field in fields:
        p, lo, hi = main_figure(field, runs)
        print(f"{os.path.basename(p)}.png/.svg   log10 intensity in [{lo:.2f}, {hi:.2f}]")
        p, lo, hi = tomogram_figure(field, runs)
        print(f"{os.path.basename(p)}.png/.svg   log10 shell energy in [{lo:.2f}, {hi:.2f}]")


if __name__ == "__main__":
    main()
