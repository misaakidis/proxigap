#!/usr/bin/env python3
"""
fig20_phase_diagram.py

Two panels, no dependencies, SVG out.  Every number is measured or derived in
notes/ORCH_minima_profile_result.md and notes/ORCH_escaping_the_fixed_point.md.
Nothing is fitted and nothing is extrapolated.

PANEL A   The phase diagram in rho = q*log2(p)/n.  rho = 1 is covol(L) = vol(B):
          the Gaussian heuristic predicts exactly one lattice point in the box.
          Plotted: measured count / Gaussian prediction, for 66 exhaustively
          enumerated cells at n = 16 (data in notes/data_successive_minima_n16.txt).
          Below rho = 1 the lattice is indistinguishable from random; above it,
          arithmetic takes over.  THE PRIZE SITS EXACTLY ON THE BOUNDARY:
          q*log2|F| = 4096*256 = 1048576 = n, so rho = 1 identically.

PANEL B   The bit ledger at the prize, log2 scale.  What the prize allows,
          against what each route delivers.  The difference-collapse route is
          the one measured dead this session: at rho = 1 the ternary box holds
          3^n points against a lattice index of only 2^n, so the bound is
          (3/2)^n = 2^613378 versus the 2^128 allowed.
"""
import math

W, H = 1200, 690
PAD_L, PAD_R, PAD_T, PAD_B = 78, 28, 60, 150
GAP = 66
PW = (W - PAD_L - PAD_R - GAP) / 2
PH = H - PAD_T - PAD_B

INK, MUTED, GRID = "#14181f", "#6b7480", "#e3e7ec"
RANDOM, ARITH, PRIZE, ACCENT = "#2e7d5b", "#b4472e", "#7a3fb8", "#1f5c9e"

out = []
A = out.append
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def txt(x, y, s, size=12, fill=INK, anchor="start", weight="normal", style="normal"):
    A(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica,Arial,sans-serif" '
      f'font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
      f'font-weight="{weight}" font-style="{style}">{esc(s)}</text>')

# ---- data: (p, q, rho, measured, gaussian) from the exhaustive n=16 sweep
DATA = []
with open("notes/data_successive_minima_n16.txt") as f:
    for line in f:
        t = line.split()
        if len(t) > 9 and t[0].isdigit():
            DATA.append((int(t[0]), int(t[1]), float(t[2]), int(t[3]), float(t[4]), int(t[6])))

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
  f'viewBox="0 0 {W} {H}">')
A(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
txt(PAD_L, 30, "Where the prize sits: the density phase boundary, and the bit ledger",
    17, INK, weight="bold")
txt(PAD_L, 48, "n = 2^20, q = 4096, |F| < 2^256.  Panel A is 66 exhaustively enumerated "
                "cells at n = 16; panel B is the prize cell.", 11.5, MUTED)

# ================================================================= PANEL A
x0, y0 = PAD_L, PAD_T + 12
RHO_LO, RHO_HI = 0.42, 1.80
LOG_LO, LOG_HI = -0.08, 2.65          # log10 of the excess ratio
def ax(r): return x0 + (r - RHO_LO) / (RHO_HI - RHO_LO) * PW
def ay(v): return y0 + PH - (math.log10(v) - LOG_LO) / (LOG_HI - LOG_LO) * PH

# subcritical / supercritical shading
A(f'<rect x="{ax(RHO_LO):.1f}" y="{y0:.1f}" width="{ax(1.0)-ax(RHO_LO):.1f}" '
  f'height="{PH:.1f}" fill="{RANDOM}" opacity="0.055"/>')
A(f'<rect x="{ax(1.0):.1f}" y="{y0:.1f}" width="{ax(RHO_HI)-ax(1.0):.1f}" '
  f'height="{PH:.1f}" fill="{ARITH}" opacity="0.06"/>')
for v in (1, 3, 10, 30, 100, 300):
    A(f'<line x1="{x0:.1f}" y1="{ay(v):.1f}" x2="{x0+PW:.1f}" y2="{ay(v):.1f}" '
      f'stroke="{GRID}" stroke-width="1"/>')
    txt(x0 - 8, ay(v) + 4, f"{v}x", 10.5, MUTED, "end")
for r in (0.5, 0.75, 1.0, 1.25, 1.5, 1.75):
    A(f'<line x1="{ax(r):.1f}" y1="{y0:.1f}" x2="{ax(r):.1f}" y2="{y0+PH:.1f}" '
      f'stroke="{GRID}" stroke-width="1"/>')
    txt(ax(r), y0 + PH + 17, f"{r:g}", 10.5, MUTED, "middle")
A(f'<line x1="{x0:.1f}" y1="{ay(1):.1f}" x2="{x0+PW:.1f}" y2="{ay(1):.1f}" '
  f'stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4,3"/>')

# the critical line
A(f'<line x1="{ax(1.0):.1f}" y1="{y0-6:.1f}" x2="{ax(1.0):.1f}" y2="{y0+PH:.1f}" '
  f'stroke="{PRIZE}" stroke-width="2.4"/>')
txt(ax(1.0) + 7, y0 + 8, "rho = 1  THE PRIZE", 11.5, PRIZE, weight="bold")
txt(ax(1.0) + 7, y0 + 23, "q log2|F| = 4096 x 256 = 1048576 = n", 10, PRIZE)
txt(ax(1.0) + 7, y0 + 36, "covol(L) = vol(B): expected count exactly 1", 10, PRIZE)

for p, q, rho, meas, gauss, r1 in DATA:
    if not (RHO_LO <= rho <= RHO_HI): continue
    v = max(meas / gauss, 10 ** LOG_LO)
    col = RANDOM if rho < 1.0 else ARITH
    mark = 5.0 if r1 == 16 else 3.4
    if r1 == 16:
        A(f'<circle cx="{ax(rho):.1f}" cy="{ay(v):.1f}" r="{mark}" fill="none" '
          f'stroke="{col}" stroke-width="1.5" opacity="0.9"/>')
    else:
        A(f'<circle cx="{ax(rho):.1f}" cy="{ay(v):.1f}" r="{mark}" fill="{col}" '
          f'opacity="0.85"/>')

txt(x0, y0 - 12, "A.  measured count / Gaussian prediction  (66 cells, n = 16, exhaustive)",
    12.5, INK, weight="bold")
txt(x0 + PW/2, y0 + PH + 36, "rho  =  q log2(p) / n", 12, INK, "middle")
txt(x0 + 6, y0 + PH - 12, "mean 1.04 over 29 cells", 10.5, RANDOM, weight="bold")
txt(x0 + 6, y0 + PH - 1, "lattice indistinguishable from random", 9.5, RANDOM)
txt(x0 + PW - 6, y0 + PH - 12, "mean 149.5 over 13 cells", 10.5, ARITH, "end", weight="bold")
txt(x0 + PW - 6, y0 + PH - 1, "arithmetic dominates; count hits a char-0 floor", 9.5, ARITH, "end")
A(f'<circle cx="{x0+13:.1f}" cy="{y0+PH-40:.1f}" r="5" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
txt(x0 + 24, y0 + PH - 36, "R(1) = 16 (profile flat)", 9.5, MUTED)
A(f'<circle cx="{x0+13:.1f}" cy="{y0+PH-26:.1f}" r="3.4" fill="{MUTED}"/>')
txt(x0 + 24, y0 + PH - 22, "R(1) < 16 (profile broken)", 9.5, MUTED)

# ================================================================= PANEL B
bx = PAD_L + PW + GAP
LADDER = [
    ("what the prize allows", 128.0, PRIZE,
     "eps* |F| = 2^-128 x 2^256"),
    ("difference collapse, this session", 613377.6, ARITH,
     "(3/2)^n : ternary box 3^n vs lattice index 2^n"),
    ("trivial volume count 3^n", 1662642.0, MUTED,
     "no band conditions used at all"),
    ("the box itself, 2^n", 1048576.0, MUTED,
     "= q log2|F| exactly, the knife edge"),
]
TOP = 1.75e6
def by(v): return y0 + PH - (v / TOP) * (PH - 26)

txt(bx, y0 - 12, "B.  the bit ledger at the prize cell  (log2 of a count)",
    12.5, INK, weight="bold")
bw = PW / (len(LADDER) * 1.9)
for i, (lab, val, col, sub) in enumerate(LADDER):
    cx = bx + (i + 0.5) * PW / len(LADDER)
    A(f'<rect x="{cx-bw/2:.1f}" y="{by(val):.1f}" width="{bw:.1f}" '
      f'height="{y0+PH-by(val):.1f}" fill="{col}" opacity="0.78"/>')
    A(f'<text x="{cx:.1f}" y="{by(val)-8:.1f}" font-family="Helvetica,Arial,sans-serif" '
      f'font-size="11" fill="{col}" text-anchor="middle" font-weight="bold">'
      f'2^{val:,.0f}</text>')
    for k, part in enumerate(lab.split(", ")):
        txt(cx, y0 + PH + 17 + 12 * k, part, 9.8, INK, "middle")
    txt(cx, y0 + PH + 17 + 12 * len(lab.split(", ")) + 2, sub, 8.3, MUTED, "middle")

A(f'<line x1="{bx:.1f}" y1="{by(128):.1f}" x2="{bx+PW:.1f}" y2="{by(128):.1f}" '
  f'stroke="{PRIZE}" stroke-width="1.6" stroke-dasharray="5,3"/>')
A(f'<line x1="{bx:.1f}" y1="{y0+PH:.1f}" x2="{bx+PW:.1f}" y2="{y0+PH:.1f}" '
  f'stroke="{INK}" stroke-width="1"/>')
txt(bx + PW - 4, by(613377.6) + 22, "deficit 613,250 bits", 11, ARITH, "end", weight="bold")

# ================================================================= caption
cy = H - PAD_B + 46
txt(PAD_L, cy, "Panel A data: notes/data_successive_minima_n16.txt, produced by "
    "experiments/orch_successive_minima.py -- 66 cells, meet-in-the-middle, exhaustive at r = 1.",
    10, MUTED)
txt(PAD_L, cy + 15, "The phase boundary is not a Minkowski threshold. Minkowski's second theorem "
    "gives prod lambda_i in [p^q/n!, p^q], whose lower end is vacuous since log2(n!) >> n;", 10, MUTED)
txt(PAD_L, cy + 29, "the first theorem would need p^q < 1. rho = 1 is the GAUSSIAN heuristic "
    "threshold: vol(B)/covol(L) = 2^n/p^q = 1.", 10, MUTED)
txt(PAD_L, cy + 46, "BIT-GAIN 0.0000.  Panel A is n = 16 only; panel B is arithmetic on the prize "
    "parameters. Neither bounds Lambda_max, and no route here reaches the purple line.",
    10, ARITH, weight="bold")
A('</svg>')

open("figures/fig20_phase_diagram.svg", "w").write("\n".join(out))
print(f"wrote figures/fig20_phase_diagram.svg  ({len(DATA)} cells plotted)")
