#!/usr/bin/env python3
"""Surface plots for THE ELASTIC-TENSOR SWEEP (experiments/elastic_tensor_sweep.py).

Two figures, each written as both PNG and SVG, no third-party libraries (matplotlib is
not installed in this environment; the PNG encoder here is stdlib zlib + a hand-written
IHDR/IDAT/IEND chunk writer, the SVG is plain text).

  FIG 1  elastic_tensor_surface_one.{png,svg}
         the eps x q surface: N_spor(eps, q) / N_spor(0, q) as a heat grid, at the two
         cells with more than one informative q (n=32,t=5,p=97 and n=24,t=6,p=73), with
         the BLOCK channel's grid beside it.  Columns are k (= eps*n), rows are q.
  FIG 2  elastic_tensor_surface_two.{png,svg}
         the eps x p response curves: normalised excess EXCESS(k)/EXCESS(0) against k,
         one polyline per prime, over the analytic support-survival law (thick grey).
         If the curves collapse onto one another and onto the analytic law, the surfaces
         factor; if they fan out with p, they do not.

The series are RECOMPUTED here with the same machinery and the same seeds as the main
run rather than read back from prose, so the figures cannot drift from the tables.

  python3 experiments/elastic_tensor_sweep_plot.py
"""

import struct
import sys
import zlib

sys.path.insert(0, "/home/user/proxigap")

from experiments.elastic_tensor_sweep import (                        # noqa: E402
    analyse, k_ladder, run_grid)

OUT = "/home/user/proxigap/experiments/"

# ------------------------------------------------------------------ raster primitives

W, H = 1100, 620
BG = (250, 249, 245)
FG = (30, 30, 34)
GRID = (200, 198, 192)
PALETTE = [(15, 32, 84), (32, 84, 140), (60, 140, 170), (120, 186, 176),
           (196, 214, 168), (240, 226, 160), (238, 178, 96), (222, 118, 66),
           (176, 60, 52), (110, 26, 34)]


def ramp(u):
    """u in [0,1] -> colour, low = deep blue (dead), high = deep red (full count)."""
    if u != u:
        return (225, 223, 218)
    u = min(1.0, max(0.0, u))
    x = u * (len(PALETTE) - 1)
    i = int(x)
    if i >= len(PALETTE) - 1:
        return PALETTE[-1]
    f = x - i
    a, b = PALETTE[i], PALETTE[i + 1]
    return tuple(int(a[j] + (b[j] - a[j]) * f) for j in range(3))


FONT_SRC = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001",
    "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111",
    "3": "11111 00010 00100 00010 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00010 01100",
    " ": "00000 00000 00000 00000 00000 00000 00000",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    ",": "00000 00000 00000 00000 01100 00100 01000",
    ":": "00000 01100 01100 00000 01100 01100 00000",
    "=": "00000 00000 11111 00000 11111 00000 00000",
    "-": "00000 00000 00000 11111 00000 00000 00000",
    "_": "00000 00000 00000 00000 00000 00000 11111",
    "/": "00001 00010 00010 00100 01000 01000 10000",
    "(": "00010 00100 01000 01000 01000 00100 00010",
    ")": "01000 00100 00010 00010 00010 00100 01000",
    "<": "00010 00100 01000 10000 01000 00100 00010",
    ">": "01000 00100 00010 00001 00010 00100 01000",
    "+": "00000 00100 00100 11111 00100 00100 00000",
    "*": "00000 10101 01110 11111 01110 10101 00000",
    "%": "11001 11010 00010 00100 01000 01011 10011",
    "|": "00100 00100 00100 00100 00100 00100 00100",
    "[": "01110 01000 01000 01000 01000 01000 01110",
    "]": "01110 00010 00010 00010 00010 00010 01110",
}
FONT = {c: [int(r, 2) for r in s.split()] for c, s in FONT_SRC.items()}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = [bytearray(bg * w) for _ in range(h)]

    def text(self, s, x, y, c=FG, scale=1):
        """5x7 bitmap text with the top-left at (x, y); y matches SVG baseline - 7*scale."""
        cx = x
        for ch in s.upper():
            g = FONT.get(ch, FONT[" "])
            for ry in range(7):
                row = g[ry]
                for rx in range(5):
                    if row & (1 << (4 - rx)):
                        self.rect(cx + rx * scale, y + ry * scale, scale, scale, c)
            cx += 6 * scale

    def rect(self, x, y, w, h, c):
        x, y, w, h = int(x), int(y), int(w), int(h)
        for yy in range(max(0, y), min(self.h, y + h)):
            row = self.px[yy]
            for xx in range(max(0, x), min(self.w, x + w)):
                row[3 * xx:3 * xx + 3] = bytes(c)

    def line(self, x0, y0, x1, y1, c, thick=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            y = y0 + (y1 - y0) * i / n
            self.rect(int(x) - thick // 2, int(y) - thick // 2, thick, thick, c)

    def write_png(self, path):
        raw = b"".join(b"\x00" + bytes(r) for r in self.px)
        comp = zlib.compress(raw, 9)

        def chunk(tag, data):
            return (struct.pack(">I", len(data)) + tag + data
                    + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))
        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0))
               + chunk(b"IDAT", comp) + chunk(b"IEND", b""))
        with open(path, "wb") as f:
            f.write(png)


def svg_open(w, h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="monospace">',
            f'<rect width="{w}" height="{h}" fill="rgb{BG}"/>']


def svg_text(s, x, y, size=13, col=FG, anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="rgb{col}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def svg_write(path, parts):
    with open(path, "w") as f:
        f.write("\n".join(parts) + "\n</svg>\n")


# ==================================================================== FIG 1: eps x q

def both_text(cv, sv, s, x, baseline, size=12, col=FG, bold=False, scale=1):
    """emit the same label into the SVG (baseline y) and the PNG raster."""
    sv.append(svg_text(s, x, baseline, size, col,
                       weight=("bold" if bold else "normal")))
    cv.text(s, x, baseline - 7 * scale, col, scale)


def fig_one():
    panels = []
    for (n, t, p, qs, seeds) in ((32, 5, 97, [2, 3, 4], 8),
                                 (24, 6, 73, [2, 3, 4], 8)):
        data, spec, ks = run_grid(n, t, p, qs, seeds, f"fig1 n{n} t{t} p{p}")
        rows = []
        for q in qs:
            an = analyse(n, data[q], ks, spec[q])
            base_b = data[q][0]["block_mean"]
            lb0, ls0 = an["predicted"][0]
            rows.append(dict(
                q=q,
                block=[(data[q][k]["block_mean"] / base_b) if base_b else float("nan")
                       for k in ks],
                law_s=[(an["predicted"][k][1] / ls0) if ls0 else float("nan")
                       for k in ks],
                n0s=data[q][0]["spor_mean"], n0b=base_b,
                eh_b=an["eps_half_block"], eh_s=an["eps_half_spor"]))
        panels.append(dict(n=n, t=t, p=p, ks=ks, rows=rows))

    cv = Canvas(W, H, BG)
    sv = svg_open(W, H)
    both_text(cv, sv, "THE ELASTIC TENSOR, SURFACE ONE: the eps x q grid",
              24, 30, 17, FG, bold=True, scale=2)
    both_text(cv, sv, "columns k = eps*n (strain), rows q (constraint count). "
                      "left = BLOCK measured/N(0). right = SPORADIC exact survival law.",
              24, 52, 12)
    both_text(cv, sv, "the raw sporadic count relaxes to the matched null, not to 0, "
                      "so its response is shown as the exact k=0-population law.",
              24, 68, 12)

    y0 = 100
    for pan in panels:
        ks = pan["ks"]
        cw, ch = 22, 30
        for ci, chan in enumerate(("block", "law_s")):
            x0 = 118 + ci * (len(ks) * cw + 190)
            lab = "BLOCK measured" if chan == "block" else "SPORADIC law"
            both_text(cv, sv, f"n={pan['n']} t={pan['t']} p={pan['p']}  {lab}",
                      x0, y0 - 8, 12, FG, bold=True)
            for ri, r in enumerate(pan["rows"]):
                yy = y0 + ri * ch
                eh = r["eh_b"] if chan == "block" else r["eh_s"]
                both_text(cv, sv, f"q={r['q']}", x0 - 46, yy + 20, 12)
                for ki, k in enumerate(ks):
                    c = ramp(r[chan][ki])
                    cv.rect(x0 + ki * cw, yy, cw - 2, ch - 2, c)
                    sv.append(f'<rect x="{x0+ki*cw}" y="{yy}" width="{cw-2}" '
                              f'height="{ch-2}" fill="rgb{c}"/>')
                lbl = "epsHalf --" if eh is None else f"epsHalf {eh:.4f}"
                both_text(cv, sv, lbl, x0 + len(ks) * cw + 4, yy + 20, 11)
            yy = y0 + len(pan["rows"]) * ch
            for ki, k in enumerate(ks):
                both_text(cv, sv, str(k), x0 + ki * cw + 4, yy + 14, 10)
            both_text(cv, sv, "k", x0 - 46, yy + 14, 11)
        y0 += len(panels[0]["rows"]) * ch + 96

    ly = H - 86
    both_text(cv, sv, "count / count at eps=0", 130, ly - 8, 12)
    for i in range(101):
        c = ramp(i / 100)
        cv.rect(130 + i * 3, ly, 3, 18, c)
        sv.append(f'<rect x="{130+i*3}" y="{ly}" width="3" height="18" '
                  f'fill="rgb{c}"/>')
    for u, lab in ((0.0, "0"), (0.5, "0.5"), (1.0, "1")):
        both_text(cv, sv, lab, 128 + int(u * 300), ly + 32, 11)
    both_text(cv, sv, "blue = crashed, red = undeformed level. Q1 reads down the rows: "
                      "a q-independent eps_c would make every row identical.",
              130, ly + 52, 11)

    cv.write_png(OUT + "elastic_tensor_surface_one.png")
    svg_write(OUT + "elastic_tensor_surface_one.svg", sv)
    print("wrote elastic_tensor_surface_one.{png,svg}")


# ==================================================================== FIG 2: eps x p

def fig_two():
    n, t, q = 16, 6, 2
    ps = [97, 113, 193, 241, 337, 449, 577, 769, 977, 1153, 1601, 2113]
    seeds = 8
    curves = []
    for p in ps:
        data, spec, ks = run_grid(n, t, p, [q], seeds, f"fig2 p={p}")
        an = analyse(n, data[q], ks, spec[q])
        e0 = an["excess0"]
        sig = an["significant"] and e0 > 0
        ys = [((data[q][k]["spor_mean"] - an["null_mean"]) / e0) if sig else
              float("nan") for k in ks]
        n0 = data[q][0]["spor_mean"]
        l0 = an["predicted"][0][1]
        pred = [an["predicted"][k][1] / l0 if l0 else float("nan") for k in ks]
        curves.append(dict(p=p, ks=ks, ys=ys, pred=pred, e0=e0, n0=n0, sig=sig))

    cv = Canvas(W, H, BG)
    sv = svg_open(W, H)
    both_text(cv, sv, "THE ELASTIC TENSOR, SURFACE TWO: the eps-response per field p",
              24, 30, 17, FG, bold=True, scale=2)
    both_text(cv, sv, "normalised sporadic excess EXCESS(k)/EXCESS(0) against strain "
                      "k = eps*n, at n=16 t=6 q=2.", 24, 54, 12)
    both_text(cv, sv, "thick grey = the exact support-survival law at p=97. "
                      "curves with no significant excess at k=0 are noise about zero.",
              24, 70, 12)

    L, R, T, B = 110, W - 250, 96, H - 70
    ks = curves[0]["ks"]
    kmax = 10

    def X(k):
        return L + (R - L) * min(k, kmax) / kmax

    def Y(v):
        return B - (B - T) * min(1.15, max(-0.15, v)) / 1.15

    for gv in (0.0, 0.25, 0.5, 0.75, 1.0):
        cv.line(L, Y(gv), R, Y(gv), GRID)
        sv.append(f'<line x1="{L}" y1="{Y(gv):.1f}" x2="{R}" y2="{Y(gv):.1f}" '
                  f'stroke="rgb{GRID}" stroke-width="1"/>')
        both_text(cv, sv, f"{gv:.2f}", L - 40, Y(gv) + 4, 11)
    for k in range(0, kmax + 1):
        cv.line(X(k), T, X(k), B, GRID)
        sv.append(f'<line x1="{X(k):.1f}" y1="{T}" x2="{X(k):.1f}" y2="{B}" '
                  f'stroke="rgb{GRID}" stroke-width="1"/>')
        both_text(cv, sv, str(k), X(k) - 3, B + 20, 11)
    both_text(cv, sv, "k  (eps = k/16)", (L + R) // 2 - 40, B + 44, 12)

    # analytic law first, thick
    pr = curves[0]["pred"]
    pts = [(X(k), Y(pr[i])) for i, k in enumerate(ks) if k <= kmax]
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], (150, 148, 142), 7)
    sv.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
              + '" fill="none" stroke="rgb(150,148,142)" stroke-width="7"/>')

    sigc = [c for c in curves if c["sig"]]
    row = 0
    for i, c in enumerate(sigc):
        col = ramp(0.15 + 0.85 * i / max(1, len(sigc) - 1))
        pts = [(X(k), Y(c["ys"][j])) for j, k in enumerate(c["ks"]) if k <= kmax]
        for a, b in zip(pts, pts[1:]):
            cv.line(a[0], a[1], b[0], b[1], col, 3)
        sv.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
                  + f'" fill="none" stroke="rgb{col}" stroke-width="2.5"/>')
        ly = T + row * 20
        cv.rect(R + 30, ly, 22, 6, col)
        sv.append(f'<rect x="{R+30}" y="{ly}" width="22" height="6" fill="rgb{col}"/>')
        both_text(cv, sv, f"p={c['p']} N0={c['n0']:.0f}", R + 58, ly + 8, 11)
        row += 1
    ly = T + row * 20
    both_text(cv, sv, "exact law p=97", R + 58, ly + 8, 11, (110, 108, 104))
    cv.rect(R + 30, ly, 22, 6, (150, 148, 142))
    sv.append(f'<rect x="{R+30}" y="{ly}" width="22" height="6" '
              f'fill="rgb(150,148,142)"/>')
    row += 2
    both_text(cv, sv, "no significant", R + 30, T + row * 20 + 8, 11)
    both_text(cv, sv, "excess at k=0,", R + 30, T + row * 20 + 22, 11)
    both_text(cv, sv, "not plotted:", R + 30, T + row * 20 + 36, 11)
    row += 3
    for c in curves:
        if not c["sig"]:
            both_text(cv, sv, f"p={c['p']} N0={c['n0']:.0f}", R + 30,
                      T + row * 20 + 26, 11)
            row += 0.75

    cv.write_png(OUT + "elastic_tensor_surface_two.png")
    svg_write(OUT + "elastic_tensor_surface_two.svg", sv)
    print("wrote elastic_tensor_surface_two.{png,svg}")


if __name__ == "__main__":
    fig_one()
    fig_two()
