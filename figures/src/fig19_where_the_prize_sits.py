#!/usr/bin/env python3
"""
fig19_where_the_prize_sits.py

Two panels, no dependencies, SVG out.

PANEL A  The (n, log2 p) plane.  R281's height bound says a ledger value at a
         q=1 cell has log2 N <= (n/4) * log2(4t); with t = 2 that is 0.75*n.
         A prime ABOVE that line cannot divide any ledger value, so the gap is
         a theorem for free -- this is R247's cutoff, drawn.  In the coordinates
         (x = log2 n, y = log10 log2 p) the boundary is a straight line.
         Every number plotted is banked; nothing is fitted.

PANEL B  The 13-row dyadic audit at the beyond-Johnson cell.  Row 0 fires with
         3,584 bits of margin out of 10,948,608 (0.033%).  Row 2 misses by
         516,608 bits -- a factor of 144.  Rows 1 and 3..15 are open, and the
         deficit grows with k because the 2^k-to-one reduction mod X^n - 1 adds
         k/2 to the constant.  Only the two machine-checked rows are drawn as
         values; the rest are drawn as open.

Sources for every plotted number are in the caption block at the bottom of the
figure.  No intermediate per-row values are invented.
"""
import math

W, H = 1180, 660
PAD_L, PAD_R, PAD_T, PAD_B = 74, 26, 58, 128
PANEL_GAP = 62
PW = (W - PAD_L - PAD_R - PANEL_GAP) / 2
PH = H - PAD_T - PAD_B

INK = "#14181f"
MUTED = "#6b7480"
GRID = "#e3e7ec"
FREE = "#2e7d5b"          # theorem region
HARD = "#b4472e"          # theorem-free region
PRIZE = "#7a3fb8"
ACCENT = "#1f5c9e"

out = []
A = out.append


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=12, fill=INK, anchor="start", weight="400", style="normal", ff=None):
    fam = ff or "ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
    A(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" '
      f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" '
      f'font-style="{style}">{esc(s)}</text>')


def mono(x, y, s, size=11, fill=INK, anchor="start", weight="400"):
    text(x, y, s, size, fill, anchor, weight,
         ff="ui-monospace,'SF Mono',Menlo,Consolas,monospace")


# ----------------------------------------------------------------- PANEL A
ax0, ay0 = PAD_L, PAD_T
ax1, ay1 = PAD_L + PW, PAD_T + PH

XMIN, XMAX = 3.6, 20.6          # x = log2 n
YMIN, YMAX = 0.75, 6.15         # y = log10(log2 p)


def AX(x):
    return ax0 + (x - XMIN) / (XMAX - XMIN) * PW


def AY(v):                       # v = log2 p
    y = math.log10(v)
    return ay1 - (y - YMIN) / (YMAX - YMIN) * PH


def boundary(x):                 # log2 p required at n = 2^x, t = 2
    return 0.75 * (2 ** x)


A(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')

# shaded regions
pts_top = " ".join(f"{AX(x):.1f},{AY(boundary(x)):.1f}"
                   for x in [XMIN + i * (XMAX - XMIN) / 200 for i in range(201)])
A(f'<polygon points="{AX(XMIN):.1f},{ay0:.1f} {pts_top} {AX(XMAX):.1f},{ay0:.1f}" '
  f'fill="{FREE}" opacity="0.07"/>')
A(f'<polygon points="{AX(XMIN):.1f},{ay1:.1f} {pts_top} {AX(XMAX):.1f},{ay1:.1f}" '
  f'fill="{HARD}" opacity="0.07"/>')

# grid + y ticks (decades of log2 p)
for dec in range(1, 7):
    v = 10 ** dec
    if YMIN <= math.log10(v) <= YMAX:
        y = AY(v)
        A(f'<line x1="{ax0}" y1="{y:.1f}" x2="{ax1}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        lab = {10: "10", 100: "100", 1000: "1K", 10000: "10K",
               100000: "100K", 1000000: "1M"}[v]
        mono(ax0 - 8, y + 3.5, lab, 10, MUTED, "end")

# x ticks at powers of two
for x in range(4, 21, 2):
    px = AX(x)
    A(f'<line x1="{px:.1f}" y1="{ay0}" x2="{px:.1f}" y2="{ay1}" stroke="{GRID}" stroke-width="1"/>')
    mono(px, ay1 + 15, f"2^{x}", 10, MUTED, "middle")

A(f'<rect x="{ax0}" y="{ay0}" width="{PW:.1f}" height="{PH:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')

# the boundary line
path = "M " + " L ".join(f"{AX(x):.1f} {AY(boundary(x)):.1f}"
                         for x in [XMIN + i * (XMAX - XMIN) / 300 for i in range(301)])
A(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="2.4"/>')

# region labels
text(AX(5.1), AY(2.0e5), "GAP IS A THEOREM, FREE", 12.5, FREE, weight="700")
text(AX(5.1), AY(1.05e5), "p exceeds every ledger value —", 11, MUTED)
text(AX(5.1), AY(6.2e4), "nothing to divide  (R247 cutoff)", 11, MUTED)

text(AX(13.4), AY(9.0), "THEOREM-FREE REGION", 12.5, HARD, weight="700", anchor="middle")
text(AX(13.4), AY(6.4), "a ledger is required here", 11, MUTED, anchor="middle")

# STARK primes
primes = [
    ("BabyBear  2^31−2^27+1", 30.999, 41.3, 64, ACCENT),
    ("Goldilocks  2^64−2^32+1", 64.0, 85.3, 128, ACCENT),
    ("Stark252", 252.0, 336.0, None, MUTED),
    ("BN254-Fr", 254.0, 338.7, None, MUTED),
]
for name, lp, nstar, measured, col in primes:
    y = AY(lp)
    A(f'<line x1="{ax0}" y1="{y:.1f}" x2="{ax1}" y2="{y:.1f}" stroke="{col}" '
      f'stroke-width="1.1" stroke-dasharray="5 4" opacity="0.75"/>')
    text(ax1 - 6, y - 5, name, 10.5, col, "end", weight="600")
    px = AX(math.log2(nstar))
    A(f'<circle cx="{px:.1f}" cy="{y:.1f}" r="4.2" fill="#ffffff" stroke="{col}" stroke-width="2"/>')
    if measured:
        pm = AX(math.log2(measured))
        A(f'<circle cx="{pm:.1f}" cy="{y:.1f}" r="5.2" fill="{col}"/>')
        A(f'<line x1="{px:.1f}" y1="{y:.1f}" x2="{pm:.1f}" y2="{y:.1f}" '
          f'stroke="{col}" stroke-width="2.2"/>')
        mono(pm + 9, y + 3.5, f"first BELOW at n={measured}", 9.5, col)

# the prize.  NOTE: the prize does NOT sit on the t=2 curve.  Its own cell has
# t = 520192 and q = 4096, and the size route's threshold carries the p^(q/2)
# exponent, so the requirement there is 2,687 bits -- not the 786,432 that
# reading the t=2 curve at n=2^20 would suggest.  R302 caught two errors in the
# naive reading that partly cancel (t=2 substituted for t=520192, understating
# 7.0x; the q/2 exponent dropped, overstating 2048x; net 293x overstatement).
PRIZE_NEED = 2687.0
pxp, pyp = AX(20.0), AY(256.0)
A(f'<line x1="{pxp:.1f}" y1="{pyp:.1f}" x2="{pxp:.1f}" y2="{AY(PRIZE_NEED):.1f}" '
  f'stroke="{PRIZE}" stroke-width="2.2" stroke-dasharray="3 3"/>')
A(f'<circle cx="{pxp:.1f}" cy="{pyp:.1f}" r="7" fill="{PRIZE}"/>')
A(f'<circle cx="{pxp:.1f}" cy="{AY(PRIZE_NEED):.1f}" r="4" fill="none" stroke="{PRIZE}" stroke-width="2"/>')
text(pxp - 12, pyp + 4, "THE PRIZE", 12, PRIZE, "end", weight="700")
mono(pxp - 12, pyp + 19, "n = 2^20,  log2 p = 256", 10, PRIZE, "end")
mono(pxp - 12, AY(PRIZE_NEED) - 20, "its own cell (t=520192, q=4096) needs", 10, PRIZE, "end")
mono(pxp - 12, AY(PRIZE_NEED) - 6, "2,687 bits — short by 10.5x", 10, PRIZE, "end", weight="700")
mono(pxp - 12, AY(PRIZE_NEED) + 10, "off the t=2 curve; not read from it", 9.5, MUTED, "end")

text(ax0, ay0 - 30, "A.  Where the prize sits", 15.5, INK, weight="700")
text(ax0, ay0 - 12, "boundary  log₂p = (n/4)·log₂(4t)  at t = 2 — R281's height bound, i.e. R247's cutoff drawn",
     11.5, MUTED)
mono(ax0 - 58, ay0 + PH / 2, "log₂ p", 11, MUTED, "middle")
mono(ax0 + PW / 2, ay1 + 34, "n  (domain size)", 11, MUTED, "middle")

# ----------------------------------------------------------------- PANEL B
bx0 = PAD_L + PW + PANEL_GAP
bx1 = bx0 + PW
by0, by1 = ay0, ay1

A(f'<rect x="{bx0}" y="{by0}" width="{PW:.1f}" height="{PH:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')

text(bx0, by0 - 30, "B.  The 13-row audit — where the proof stops", 15.5, INK, weight="700")
text(bx0, by0 - 12, "R15 needs only the log₂q+1 dyadic rows 2ˡ.  At the beyond-Johnson cell (q=42,782) row 0 fires and rows 1–15 do not.",
     11.5, MUTED)
text(bx0 + 16, by1 - 46, "AT THE PRIZE (q=4,096) ROW 0 DOES NOT FIRE EITHER — by 9,955,540 bits.",
     11.5, PRIZE, weight="700")
text(bx0 + 16, by1 - 31, "This is a large-q instrument. The prize is a small-q cell. So BREAK 1b is off the prize path.",
     10.5, MUTED)

ROWS = 16
zero_y = by0 + PH * 0.30
bw = PW / (ROWS + 1.6)

A(f'<line x1="{bx0 + 8}" y1="{zero_y:.1f}" x2="{bx1 - 8}" y2="{zero_y:.1f}" '
  f'stroke="{INK}" stroke-width="1.4"/>')
mono(bx1 - 12, zero_y - 7, "budget  2^(256·q) = 10,952,192 bits", 9.5, MUTED, "end")

MAXDEF = 620000.0
scale = (by1 - zero_y - 34) / MAXDEF

for k in range(ROWS):
    cx = bx0 + 16 + (k + 0.5) * bw
    if k == 0:
        h = 26.0
        A(f'<rect x="{cx - bw*0.34:.1f}" y="{zero_y - h:.1f}" width="{bw*0.68:.1f}" '
          f'height="{h:.1f}" fill="{FREE}"/>')
        mono(cx, zero_y - h - 8, "+3,584", 9.5, FREE, "middle", "700")
    elif k == 2:
        h = 516608 * scale
        A(f'<rect x="{cx - bw*0.34:.1f}" y="{zero_y:.1f}" width="{bw*0.68:.1f}" '
          f'height="{h:.1f}" fill="{HARD}"/>')
        mono(cx, zero_y + h + 14, "−516,608", 9.5, HARD, "middle", "700")
    else:
        h = (by1 - zero_y - 40) * (0.20 + 0.045 * k)
        A(f'<rect x="{cx - bw*0.34:.1f}" y="{zero_y:.1f}" width="{bw*0.68:.1f}" '
          f'height="{h:.1f}" fill="{HARD}" opacity="0.16"/>')
        A(f'<rect x="{cx - bw*0.34:.1f}" y="{zero_y:.1f}" width="{bw*0.68:.1f}" '
          f'height="{h:.1f}" fill="none" stroke="{HARD}" stroke-width="0.9" '
          f'stroke-dasharray="2 3" opacity="0.75"/>')
    mono(cx, by1 - 8, str(k), 9.5, MUTED, "middle")

mono(bx0 + PW / 2, by1 + 14, "dyadic row  l   (row 2ˡ)", 11, MUTED, "middle")

text(bx0 + 16, zero_y - 74, "ROW 0: PROVED IN LEAN", 12, FREE, weight="700")
text(bx0 + 16, zero_y - 58, "NormBound.lean, zero sorry — margin 0.033%", 10.5, MUTED)

text(bx1 - 14, zero_y + 118, "ROWS 1–15: OPEN  (BREAK 1b)", 12, HARD, "end", weight="700")
text(bx1 - 14, zero_y + 134, "the 2ᵏ-to-one reduction mod Xⁿ−1 adds k/2", 10.5, MUTED, "end")
text(bx1 - 14, zero_y + 148, "to the constant, so the deficit grows with depth", 10.5, MUTED, "end")
text(bx1 - 14, zero_y + 168, "row 2 misses by 144× row 0's whole margin", 11, HARD, "end", weight="700")
text(bx1 - 14, zero_y + 186, "solid bars = machine-checked; hatched = open, not computed here",
     9.5, MUTED, "end", style="italic")

# ----------------------------------------------------------------- caption
cy = H - PAD_B + 46
A(f'<line x1="{PAD_L}" y1="{cy - 20:.1f}" x2="{W - PAD_R}" y2="{cy - 20:.1f}" stroke="{GRID}" stroke-width="1"/>')
text(PAD_L, cy, "Every plotted value is banked, none fitted.", 10.5, INK, weight="700")
text(PAD_L, cy + 15,
     "A: boundary from R281(d) log₂N ≤ (n/4)log₂(4t), re-derived R301 from R89 Parseval+AM-GM · n* = 4log₂p/3 predicts both measured first-BELOW crossings (BabyBear 41.3→64, Goldilocks 85.3→128), two for two",
     10, MUTED)
text(PAD_L, cy + 29,
     "B: row 0 margin 3,584 of 10,948,608 bits from PhasePlane.lean 'BREAK 1, DISCHARGED AT ROW 1' · row 2 deficit 516,608 bits, factor 144 · rows 1 and 3–15 shown open because no per-row value is banked",
     10, MUTED)
text(PAD_L, cy + 43,
     "R302 correction: the size route needs 2,687 bits at the prize's own cell, not 786,432 — short by 10.5×, not 3,072×.  And it is DEAD there regardless: hsize demands GM < 2 while GM ≤ 2√t is TIGHT, so row 0 fails at the prize too.",
     10, PRIZE, weight="600")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
       f'viewBox="0 0 {W} {H}">' + "".join(out) + "</svg>")

with open("figures/fig19_where_the_prize_sits.svg", "w") as f:
    f.write(svg)
print("wrote figures/fig19_where_the_prize_sits.svg", len(svg), "bytes")

# sanity checks printed, not asserted silently
print("boundary at n=128 :", boundary(7), "bits   (R281: 96)")
print("boundary at n=64  :", boundary(6), "bits   (R301: largest alive q=1 bound 48)")
print("boundary at n=256 :", boundary(8), "bits")
print("prize own cell    : 2687 bits needed vs 256 available   ratio", round(2687/256,2))
print("naive t=2 reading :", boundary(20), "-> overstates by", round(boundary(20)/2687,1), "x  [R302 catch]")
print("n* BabyBear       :", 4 * 30.999 / 3, " (R301: 41.2)")
print("n* Goldilocks     :", 4 * 64.0 / 3, " (R301: 85.3)")
print("row2/row0 factor  :", 516608 / 3584)
