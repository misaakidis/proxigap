#!/usr/bin/env python3
"""fig17_two_spaces_one_matter.{svg,png} -- TWO SPACES, ONE MATTER.

The same sixteen rendered points of mu_16, drawn in the two metrics the
Connes construction returns when it is fed two different operators:

  * THE ARC FACE (control).  D1 = S - I, the cycle difference operator.
    The Connes distance is the n-cycle path metric EXACTLY:
    d_1(x,y) = min(|x-y|, n-|x-y|), at all 8 pairs.
  * THE 2-ADIC FACE.  D2 = the shell operator, diagonal in the frequency
    basis with lambda(r) = 2^{-v_2(r)} = 1/gcd(r,n).  The Connes distance
    is a function of v_2(x-y) ALONE, certified strictly decreasing:
    33.7221 > 13.4691 > 6.2781 > 2.9136 -- an ultrametric, hence exactly
    a dendrogram, which is how the right panel draws it.

FAITHFULNESS, NOT DISCOVERY.  v_2 is an INPUT to D2's spectrum -- the
tower was placed there by hand (lambda(r) = 1/gcd(r,n)).  What is drawn
is that the Connes machinery transports that grading into a metric
WITHOUT DISTORTION.  The D1 panel is the control and is part of the
result: fed a local operator the same pipeline returns the arc metric,
so the transport is not automatic.  (R272 items a, a2, a5.)

RENDERED-SIDE THROUGHOUT.  Every distance here is an archimedean object:
C supplies the norm (the Connes supremum and the operator norm are norms
over C).  A tree-compatible outcome does not remove an archimedean
input, so no in-model (field-side) consequence is drawn from any number
on this plate.

DATA PROVENANCE.  Every number is parsed from the committed transcript
experiments/ncg_wick_comb_out.txt (builder 3708b2f, adjudicated R272).
NOTHING IS RE-CERTIFIED HERE: the certified two-sided bounds, the
ultrametric audit, the arc audit and the robustness run are quoted as
measured.  The only computation this script performs is (i) layout and
(ii) two VALIDATION GATES that re-derive, from the definitions alone,
quantities the transcript also reports -- the exact rational kernel c(u)
from lambda(r) = 1/gcd(r,n) by exact Fraction DFT (matched at all nine
values), and d_1 = min(|u|, n-|u|) from the operator identity
||[D1,f]|| = max_x |f(x+1)-f(x)| (matched at all eight pairs) -- plus
the arc-inversion count recomputed from the parsed class table (14 of 28
comparable pairs).
"""
import os
import re
import textwrap
from fractions import Fraction

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import style

style.apply()

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.dirname(HERE)
REPO = os.path.dirname(FIGDIR)
SRC = os.path.join(REPO, "experiments", "ncg_wick_comb_out.txt")
OUT_SVG = os.path.join(FIGDIR, "fig17_two_spaces_one_matter.svg")
OUT_PNG = os.path.join(FIGDIR, "fig17_two_spaces_one_matter.png")

N = 16
# v_2 class colours; key 4 is the DIAGONAL u = 0, which the transcript's fixed
# convention gives v_2(0) := v_2(n) = 4 (lambda(0) = 1/n), so it is not a
# distance class and is drawn muted.
V2COL = {0: style.BLUE, 1: style.ORANGE, 2: style.AQUA, 3: style.YELLOW,
         4: style.MUTED}


# --------------------------------------------------------------- provenance
def v2(u):
    k = 0
    while u % 2 == 0:
        u //= 2
        k += 1
    return k


def parse_transcript(path):
    """Pull the six tables this figure draws out of the committed transcript.

    Parsed (and nothing else): the D1 control table, the exact rational
    kernel table, the D2 certified-bounds table, the arc audit counts, the
    ultrametric audit counts, and the A.6 robustness table.
    """
    txt = open(path, encoding="utf-8").read()
    d = {}

    # --- A.1 the D1 control table: u, arc, LP optimum, cert lower/upper
    blk = txt.split("D1 TABLE")[1].split("CONTROL VERDICT")[0]
    d1 = {}
    for m in re.finditer(r"^\s+(\d+)\s+(\d+)\s+([\d.]+)\s+(\d+)\s+(\d+)\s+yes\s*$",
                         blk, re.M):
        u = int(m.group(1))
        d1[u] = dict(arc=int(m.group(2)), lp=float(m.group(3)),
                     lo=int(m.group(4)), hi=int(m.group(5)))
    d["d1"] = d1

    # --- A.2 the exact rational kernel: u, v_2(u), c(u)*256
    blk = txt.split("c(u)*256")[1].split("So |c(u)| depends")[0]
    ker = {}
    for m in re.finditer(r"^\s+(\d+)\s+(\d+)\s+(-?\d+)\s+(-?[\d.]+)", blk, re.M):
        ker[int(m.group(1))] = dict(v2=int(m.group(2)),
                                    num=int(m.group(3)),      # c(u) * 256
                                    val=float(m.group(4)))
    d["kernel"] = ker

    # --- A.3 the D2 table: u, v_2, arc, certified LOWER, numeric, UPPER, gap
    blk = txt.split("D2 TABLE")[1].split("--- A.4")[0]
    d2 = {}
    for m in re.finditer(
            r"^\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\de.+-]+)\s*$",
            blk, re.M):
        u = int(m.group(1))
        d2[u] = dict(v2=int(m.group(2)), arc=int(m.group(3)),
                     lo=float(m.group(4)), num=float(m.group(5)),
                     hi=float(m.group(6)), gap=float(m.group(7)))
    d["d2"] = d2

    # --- A.5 the two audits
    d["tri_total"] = int(re.search(r"over all (\d[\d,]*) ordered triples",
                                   txt).group(1).replace(",", ""))
    d["tri_sat"] = int(re.search(r"certified SATISFIED[^:]*:\s*(\d+)", txt).group(1))
    d["tri_vio"] = int(re.search(r"certified VIOLATED\s*:\s*(\d+)", txt).group(1))
    d["tri_und"] = int(re.search(r"undecided by the intervals alone\s*:\s*(\d+)",
                                 txt).group(1))
    d["class_sat"] = int(re.search(r"SATISFIED :\s*(\d+)", txt).group(1))
    d["class_vio"] = int(re.search(r"VIOLATED  :\s*(\d+)", txt).group(1))
    d["arc_cmp"] = int(re.search(r"comparable pairs\s*:\s*(\d+)", txt).group(1))
    d["arc_inv"] = int(re.search(
        r"CERTIFIED arc-order INVERSIONS \(smaller arc, larger d\):\s*(\d+)",
        txt).group(1))

    # --- A.6 robustness (lambda(0) = 0)
    blk = txt.split("--- A.6")[1].split("monotone decreasing")[0]
    rob = {}
    for m in re.finditer(r"^\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s*$", blk, re.M):
        rob[int(m.group(1))] = dict(v2=int(m.group(2)), lo=float(m.group(3)),
                                    hi=float(m.group(4)))
    d["robust"] = rob

    # --- the D1 norm-identity residual, quoted as measured
    d["d1_resid"] = re.search(r"max \| \|\|\[D1,f\]\|\|_2.*=\s*([\de.+-]+)",
                              txt).group(1)
    return d


T = parse_transcript(SRC)


# ---------------------------------------------------------- validation gates
# GATE 1: re-derive the exact rational kernel from lambda(r) = 1/gcd(r,n).
#   c(u) = (1/n) sum_r lambda(r) omega^{ru}.  Grouping r by v_2(r) turns each
#   inner sum into a Ramanujan sum of 2-power modulus, an integer, so c(u) is
#   exactly rational.  Computed here with Fractions and integer Ramanujan
#   sums -- no floating point enters the gate.
def ramanujan(q, u):
    """c_q(u) = sum over primitive q-th roots of unity of omega^{u} -- integer."""
    from math import gcd
    g = gcd(q, u) if u % q else q
    # c_q(u) = mu(q/g) * phi(q) / phi(q/g); for q a 2-power this is:
    #   q = 1            -> 1
    #   q/g = 1          -> phi(q)
    #   q/g = 2          -> -phi(q)
    #   q/g >= 4         -> 0
    if q == 1:
        return 1
    phi_q = q // 2
    r = q // g
    if r == 1:
        return phi_q
    if r == 2:
        return -phi_q
    return 0


def kernel_exact(n):
    """c(u) for u = 0..n/2, exactly, as Fractions."""
    out = {}
    v = int(np.log2(n))
    for u in range(0, n // 2 + 1):
        tot = Fraction(0)
        # r = 0 handled by the transcript's fixed convention lambda(0) = 1/n
        tot += Fraction(1, n)
        for k in range(0, v):           # v_2(r) = k  <=>  r in 2^k * (odd)
            q = n // (2 ** k)           # those r are the primitive q-th roots
            tot += Fraction(1, 2 ** k) * ramanujan(q, u)
        out[u] = tot / n
    return out


CK = kernel_exact(N)
for u, row in T["kernel"].items():
    assert CK[u] == Fraction(row["num"], 256), (u, CK[u], row["num"])
    assert v2(u if u else N) == row["v2"], u
# and the closed form |c(u)| = (4^{v2+1} - 1) / (3 n^2) off the diagonal
for u in range(1, N // 2 + 1):
    assert abs(CK[u]) == Fraction(4 ** (v2(u) + 1) - 1, 3 * N * N), u

# GATE 2: re-derive d_1 from the operator identity ||[D1,f]|| = max_x |f(x+1)-f(x)|
#   (each row of [S,f] is supported on a distinct column), whence the path
#   metric by the arc/complement bound.  Matched against the parsed table.
for u, row in T["d1"].items():
    assert min(u, N - u) == row["arc"] == row["lo"] == row["hi"], row

# GATE 3: recompute the arc-order inversion count from the parsed class table.
inv = [(a, b) for a in range(1, 9) for b in range(a + 1, 9)
       if T["d2"][a]["lo"] > T["d2"][b]["hi"]]
assert len(inv) == T["arc_inv"] == 14, len(inv)
assert T["arc_cmp"] == 28
assert T["tri_vio"] == 0 and T["class_vio"] == 0
assert T["tri_sat"] + T["tri_vio"] + T["tri_und"] == T["tri_total"]
assert T["class_sat"] == T["tri_total"]        # the class audit decides every triple

CLASS = {k: T["d2"][2 ** k] for k in range(4)}                # v_2 -> row
for k in range(3):                                            # certified strict
    assert CLASS[k]["lo"] > CLASS[k + 1]["hi"], k


# ---------------------------------------------------------------- the figure
fig = plt.figure(figsize=(15.6, 13.0))
gs = fig.add_gridspec(
    3, 3, height_ratios=[1.42, 0.82, 0.56], width_ratios=[1.06, 0.76, 1.24],
    left=0.052, right=0.972, top=0.878, bottom=0.300, hspace=0.62, wspace=0.28)

fig.suptitle(
    "two spaces, one matter — the same sixteen rendered points of μ₁₆ in the "
    "metric each operator returns",
    fontsize=14.5, y=0.975)
fig.text(0.5, 0.947,
         "left: fed a LOCAL operator the Connes construction returns the arc "
         "metric (control).   right: fed the SHELL operator it returns an "
         "ultrametric.   centre: where the two orders disagree.",
         ha="center", fontsize=10.2, color=style.INK2)

# ============================================================ (a) the arc face
axA = fig.add_subplot(gs[0, 0])
th = 2 * np.pi * np.arange(N) / N
px, py = np.cos(th), np.sin(th)

for u in range(1, N // 2 + 1):
    c = V2COL[v2(u)]
    axA.plot([px[0], px[u]], [py[0], py[u]], color=c, lw=1.0 + 0.42 * u,
             alpha=0.80, solid_capstyle="round", zorder=2)
axA.scatter(px, py, s=52, color=style.SEQ_400, edgecolor=style.INK,
            linewidth=0.7, zorder=4)
axA.scatter([px[0]], [py[0]], s=104, color=style.SURFACE,
            edgecolor=style.INK, linewidth=1.5, zorder=5)
for x in range(N):
    axA.annotate(str(x), (px[x] * 1.155, py[x] * 1.155), ha="center",
                 va="center", fontsize=8.0, color=style.INK2)
axA.annotate("0", (px[0] * 1.155, py[0] * 1.155), ha="center", va="center",
             fontsize=9.0, color=style.INK, weight="bold")
axA.text(0, -1.44,
         "d₁(0,u) = min(u, 16−u)  —  EXACT at all 8 pairs\n"
         "chord width ∝ d₁;  colour = the v₂ class it lands in",
         ha="center", va="top", fontsize=8.8, color=style.INK2)
axA.text(0, 1.44,
         "D1 = S − I  (the CONTROL)",
         ha="center", va="bottom", fontsize=10, color=style.INK)
axA.set_aspect("equal")
axA.set_xlim(-1.62, 1.62)
axA.set_ylim(-1.78, 1.62)
axA.axis("off")

# ====================================================== (b) the inversion bridge
axB = fig.add_subplot(gs[0, 1])
us = list(range(1, N // 2 + 1))
lo_d2 = min(T["d2"][u]["lo"] for u in us)
hi_d2 = max(T["d2"][u]["hi"] for u in us)


def yleft(u):                       # arc coordinate, normalised to [0,1]
    return (T["d1"][u]["arc"] - 1) / 7.0


def yright(u):                      # d2 coordinate, log-normalised to [0,1]
    a, b = np.log(lo_d2), np.log(hi_d2)
    return (np.log(T["d2"][u]["num"]) - a) / (b - a)


invset = set(inv)
for u in us:
    c = V2COL[v2(u)]
    axB.plot([0, 1], [yleft(u), yright(u)], color=c, lw=2.0, alpha=0.85,
             solid_capstyle="round", zorder=3)
    axB.scatter([0], [yleft(u)], s=44, color=c, zorder=4)
    axB.scatter([1], [yright(u)], s=44, color=c, zorder=4)
    axB.annotate(f"arc {T['d1'][u]['arc']}", (-0.045, yleft(u)), ha="right",
                 va="center", fontsize=8.4, color=style.INK2)
for k in range(4):
    u = 2 ** k
    axB.annotate(f"{T['d2'][u]['num']:.4f}", (1.045, yright(u)), ha="left",
                 va="center", fontsize=8.4, color=style.INK2)
axB.annotate("d₂(0,1) = d₂(0,7)\nat arcs 1 ≠ 7", (1.045, yright(1) - 0.085),
             ha="left", va="top", fontsize=8.2, color=style.ORANGE)

axB.set_title(f"{T['arc_inv']} of {T['arc_cmp']} comparable pairs are\n"
              "CERTIFIED arc-order inversions", fontsize=9.8, pad=14)
axB.text(0.5, -0.115,
         "every crossing is an inversion:\n"
         "arc(0,8) = 8 is MAXIMAL while d₂(0,8) is MINIMAL;\n"
         "arc(0,1) = 1 is MINIMAL while d₂(0,1) is MAXIMAL",
         transform=axB.transAxes, ha="center", va="top", fontsize=8.6,
         color=style.INK2)
axB.set_xlim(-0.30, 1.34)
axB.set_ylim(-0.06, 1.06)
axB.set_xticks([0, 1])
axB.set_xticklabels(["arc order", "d₂ order"], fontsize=9)
axB.set_yticks([])
axB.grid(False)
for sp in axB.spines.values():
    sp.set_visible(False)

# ======================================================= (c) the 2-adic face
axC = fig.add_subplot(gs[0, 2])
# leaves ordered by bit-reversal, so every 2-adic ball is contiguous
order = sorted(range(N), key=lambda x: int(format(x, "04b")[::-1], 2))
pos = {x: i for i, x in enumerate(order)}


def merge(nodes, level):
    """dendrogram at the certified height of class v_2 = 3-level."""
    return nodes


heights = {k: CLASS[k]["num"] for k in range(4)}
axC.set_yscale("log")
# the four certified interval bands
for k in range(4):
    row = CLASS[k]
    axC.axhspan(row["lo"], max(row["hi"], row["lo"] * 1.0035),
                color=V2COL[k], alpha=0.16, zorder=1)
    axC.annotate(
        f"v₂ = {k}:  [{row['lo']:.9f}, {row['hi']:.9f}]   (width {row['gap']:.2e})",
        (0.012, row["num"]), xycoords=("axes fraction", "data"),
        ha="left", va="bottom", fontsize=8.0, color=style.INK2)

# the dendrogram: at step k the surviving nodes merge in pairs at height
# of class v_2 = 3-k (finest first)
clusters = [([x], pos[x]) for x in order]
for step in range(4):
    k = 3 - step
    h = heights[k]
    nxt = []
    for i in range(0, len(clusters), 2):
        (m1, x1), (m2, x2) = clusters[i], clusters[i + 1]
        axC.plot([x1, x1, x2, x2], [h / 1.55, h, h, h / 1.55],
                 color=V2COL[k], lw=1.7, solid_capstyle="butt", zorder=3)
        nxt.append((m1 + m2, 0.5 * (x1 + x2)))
    clusters = nxt
axC.scatter(range(N), [heights[3] / 1.55] * N, s=52, color=style.SEQ_400,
            edgecolor=style.INK, linewidth=0.7, zorder=4, clip_on=False)
axC.set_xticks(range(N))
axC.set_xticklabels([str(x) for x in order], fontsize=8.0)
axC.set_xlim(-0.7, N - 0.3)
axC.set_ylim(heights[3] / 4.6, heights[0] * 2.5)
axC.set_ylabel("d₂  (Connes distance, log scale)")
axC.set_xlabel("the same sixteen points, ordered so each 2-adic ball is contiguous")
axC.set_title(
    "D2 = the shell operator, λ(r) = 2^(−v₂(r)) = 1/gcd(r,16)\n"
    "an ultrametric IS a dendrogram, so this is the whole metric:\n"
    "d₂ = φ(v₂(x−y)), φ certified STRICTLY DECREASING\n"
    f"ultrametric audit {T['class_sat']}/{T['tri_total']} satisfied, "
    f"{T['class_vio']} violated",
    fontsize=9.0, pad=8)
axC.text(0.5, -0.155,
         "interval bands drawn at minimum visible thickness "
         "(true widths 1.7e−04 … 9.2e−07, printed above)",
         transform=axC.transAxes, ha="center", va="top", fontsize=7.8,
         color=style.MUTED)
axC.grid(axis="y", which="major")

# ================================================ (d) the kernel: why not an LP
axD = fig.add_subplot(gs[1, 0])
M1 = np.zeros((N, N))
for x in range(N):
    M1[x, x] = 1.0
    M1[x, (x + 1) % N] = 1.0
axD.imshow(M1, cmap="Blues", vmin=0, vmax=1.35, interpolation="nearest")
axD.set_title("|D1| — two diagonals (sparse ⇒ the sup is an LP)", fontsize=9.4)
axD.set_xticks([0, 4, 8, 12])
axD.set_yticks([0, 4, 8, 12])
axD.grid(False)
axD.tick_params(labelsize=8)

axE = fig.add_subplot(gs[1, 1])
M2 = np.zeros((N, N))
for x in range(N):
    for y in range(N):
        u = (x - y) % N
        u = min(u, N - u)
        M2[x, y] = abs(float(CK[u]))
axE.imshow(M2, cmap="Blues", vmin=0, vmax=float(CK[0]) * 1.05,
           interpolation="nearest")
axE.set_title("|D2| — dense circulant (⇒ the sup is NOT an LP)", fontsize=9.4)
axE.set_xticks([0, 4, 8, 12])
axE.set_yticks([0, 4, 8, 12])
axE.grid(False)
axE.tick_params(labelsize=8)

axF = fig.add_subplot(gs[1, 2])
uu = list(range(0, N // 2 + 1))
axF.bar(uu, [abs(float(CK[u])) for u in uu], width=0.62,
        color=[V2COL[v2(u if u else N)] for u in uu])
for u in uu:
    axF.annotate(f"{T['kernel'][u]['num']}", (u, abs(float(CK[u]))),
                 ha="center", va="bottom", fontsize=7.8, color=style.INK2)
axF.set_yscale("log")
axF.set_xticks(uu)
axF.set_xlabel("u = x − y")
axF.set_ylabel("|c(u)|")
axF.set_title("the exact rational kernel — c(u)·256 printed on each bar;\n"
              "|c(u)| = (4^(v₂+1) − 1)/(3n²) off the diagonal", fontsize=9.4)
axF.set_ylim(2e-3, 4.5)

# ==================================================== (e) the robustness strip
axG = fig.add_subplot(gs[2, :])
ks = list(range(4))
prim = [CLASS[k]["num"] for k in ks]
alt = [T["robust"][2 ** k]["lo"] for k in ks]
axG.plot(ks, prim, "o-", color=style.BLUE, lw=1.8, ms=7,
         label="primary convention  λ(0) = 1/n  (A.2)")
axG.plot(ks, alt, "s--", color=style.MAGENTA, lw=1.6, ms=6,
         label="alternative convention  λ(0) = 0  (A.6, robustness only)")
for k in ks:
    axG.annotate(f"{prim[k]:.4f}", (k, prim[k]), textcoords="offset points",
                 xytext=(11, 4), ha="left", fontsize=8.2, color=style.BLUE)
    axG.annotate(f"{alt[k]:.4f}", (k, alt[k]), textcoords="offset points",
                 xytext=(-11, -4), ha="right", va="top", fontsize=8.2,
                 color=style.MAGENTA)
axG.set_xticks(ks)
axG.set_xticklabels([f"v₂ = {k}" for k in ks])
axG.set_ylabel("d₂")
axG.set_xlim(-0.42, 3.42)
axG.set_ylim(0, 40)
axG.set_title("robustness: the verdict is unchanged under the alternative r = 0 "
              "convention — monotone decreasing in v₂ either way", fontsize=9.6)
axG.legend(loc="upper right", fontsize=8.6)

# ---------------------------------------------------------------- the caption
CAPTION = (
    "WHAT IS LITERALLY DRAWN.  n = 16.  Left: the Connes distance of "
    "D1 = S − I on the diagonal algebra of functions on the rendered μ₁₆, which is the "
    "n-cycle path metric d₁(x,y) = min(|x−y|, n−|x−y|) exactly, at all 8 pairs "
    "(derived from the operator identity ‖[D1,f]‖ = maxₓ|f(x+1)−f(x)|, re-derived as this "
    f"figure's gate; the transcript's numeric identity check residual is {T['d1_resid']}).  "
    "Right: the Connes distance of the shell operator D2 (diagonal in frequency, "
    "λ(r) = 2^(−v₂(r)) = 1/gcd(r,16)), which is a function of v₂(x−y) alone, certified "
    f"strictly decreasing {CLASS[0]['num']:.4f} > {CLASS[1]['num']:.4f} > "
    f"{CLASS[2]['num']:.4f} > {CLASS[3]['num']:.4f}, hence an ultrametric and hence exactly "
    f"a dendrogram; {T['class_vio']} ultrametric-inequality violations of {T['tri_total']} "
    f"triples (interval-only audit: {T['tri_sat']} certified satisfied, {T['tri_vio']} "
    f"certified violated, {T['tri_und']} undecided by the intervals alone and ALL of those "
    "exact ties, decided by the proved unit-symmetry, not by the bounds).  Centre: the "
    f"{T['arc_inv']} certified arc-order inversions of {T['arc_cmp']} comparable pairs; "
    "arc-sorting is certifiably refuted.  Middle row: the exact rational kernel and the "
    "sparsity contrast.  Bottom: the robustness run.  Every number is quoted from "
    "experiments/ncg_wick_comb_out.txt (builder 3708b2f, adjudicated R272); nothing is "
    "re-certified here.\n"
    "FAITHFULNESS, NOT DISCOVERY.  v₂ is an INPUT to D2's spectrum — the tower was placed "
    "there by hand — so this plate does NOT show that the rendered algebra sees the bulk's "
    "ultrametric.  What it shows is that the Connes construction transports the shell "
    "grading into a metric WITHOUT DISTORTION, and the D1 panel is the control that makes "
    "that falsifiable: fed a local difference operator the same pipeline returns the arc "
    "metric.  The quotable form is: d₂ is a function of v₂ alone, certified strictly "
    "decreasing.  RENDERED-SIDE THROUGHOUT — ℂ supplies the norm (the Connes supremum and "
    "the operator norm are archimedean structure), and a tree-compatible outcome does not "
    "remove an archimedean input; no in-model (field-side) consequence is drawn from any "
    "number here.\n"
    "THE NEGATIVE BLOCK.  A tree drawn beside a circle is not holography.  R116's headline "
    "is a KILL — the p-adic AdS/CFT propagator import FAILS on the whole boundary — and may "
    "not be cited as revived by this plate; the adjacency is to R116's phenomenon 2 only "
    "(the radial direction as tower grading, banked as VOCABULARY, not content).  This is "
    "NOT an area law, and capacity saturation is not one either.  The result is at n = 16; "
    "the certificates are the expensive part of the builder's run and are not extended here.  "
    "STANDING CAPTION LAW: the four-debts disclaimer of README §\"The smallest universe\" "
    "applies — 3D (R267: closed by criterion (ii), scoped, NOT-POSABLE in-model; 3 is a "
    "STAGE-2 INPUT per R265b, never a derivation), the interaction layer, the spectrum map, "
    "and THE RENDERING MAP, which is the debt this plate stands closest to and does not pay.  "
    "Dictionary lane; claims at their banked grades; BIT-GAIN 0.0000."
)
# wrapped explicitly (matplotlib's wrap= does not respect a bbox's width)
CAPTION_WRAPPED = "\n".join(
    textwrap.fill(para, width=196) for para in CAPTION.split("\n"))
fig.text(0.052, 0.277, CAPTION_WRAPPED, ha="left", va="top", fontsize=8.3,
         color=style.INK2, linespacing=1.50,
         bbox=dict(boxstyle="round,pad=0.9", facecolor=style.PAGE,
                   edgecolor=style.GRID, linewidth=0.9))

fig.savefig(OUT_SVG, format="svg")
fig.savefig(OUT_PNG, dpi=160)
print("wrote", OUT_SVG)
print("wrote", OUT_PNG)
print(f"gates: kernel matched at {len(T['kernel'])}/9 values (exact Fractions); "
      f"d_1 matched at {len(T['d1'])}/8 pairs; "
      f"arc inversions recomputed {len(inv)} = {T['arc_inv']}; "
      f"certified strict separations 3/3")
