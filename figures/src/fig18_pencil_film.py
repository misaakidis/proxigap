#!/usr/bin/env python3
"""fig18_pencil_film.{svg,png} -- THE PENCIL FILM: gamma = 0, the unique
forgetful fold ON CONFIGURATIONS.

THE SUBJECT.  fold_gamma = P_e + gamma * P_o is a LINE of round maps
(R253's pencil, the family FRI draws from).  R266's theorem -- machine-
checked in Proxigap/Domain/FoldGammaInjective.lean, zero sorry, no new
axioms -- says every gamma != 0 is INJECTIVE ON CONFIGURATIONS, so the
crystal's erasure (R142's erased register, R140's 2^B classes, R152's
branching, the Landauer price) belongs to ONE POINT of that line and to
no other.  The film runs the line and shows the collapse appearing at
exactly one frame.

SCOPE, MANDATORY AND THE REASON THE CAPTION EXISTS (R295 item b).
"The unique member of its pencil that forgets anything" is TRUE ON
CONFIGURATIONS and FALSE ON WORDS: on the ambient word space
dim ker(fold_gamma) = n/2 at EVERY gamma, gamma = 0 INCLUDED (R291 D1),
so nothing distinguishes zero there at all.  Both domains are on the
plate; the ambient panel's FLATNESS is half the point.

WHY ZERO IS THE SPECIAL MEMBER, made literal.  R291 proved the C1
equivariance on ARBITRARY WORDS: fold_gamma . tau_c = sigma_c .
fold_{zeta^c gamma}.  So the units ACT on the pencil by gamma ->
zeta^c gamma, and gamma = 0 is the UNIQUE FIXED POINT of that action
(elementary, computed here; not itself a banked row) -- which is what
R266's "the symmetry-fixed member" means, exhibited rather than asserted.

TWO TALLIES, NEVER ONE NUMBER.  R266 counts UNORDERED COLLIDING PAIRS
(9,408 at (16,4)); R291 counts EXCESS CONFIGURATIONS, #cfg - #classes
(1,554 at the same cell).  Both are correct measurements OF DIFFERENT
QUANTITIES over the same collapse, and this figure prints both, labelled,
and never adds or conflates them.

DATA.  Nothing is hard-coded: every number on the plate is recomputed
from the definitions in this file and then asserted against the banked
figure that owns it (see the gates below).  Cross-checked against
experiments/r266_gamma_census_typing_out.txt and
experiments/r291_gamma_dial_fri_security_out.txt.
"""
import os
from itertools import combinations

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import style

style.apply()

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.dirname(HERE)
OUT_SVG = os.path.join(FIGDIR, "fig18_pencil_film.svg")
OUT_PNG = os.path.join(FIGDIR, "fig18_pencil_film.png")

N, P = 16, 97                      # the checking cell, R266's own
HALF = N // 2


# --------------------------------------------------------------- the crystal
def inv(a, p=P):
    return pow(a % p, p - 2, p)


def primitive_root_of_unity(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, d, p) != 1 for d in range(1, n)):
            return w
    raise RuntimeError("no primitive n-th root")


W = primitive_root_of_unity(N, P)          # zeta, a generator of mu_n
MU = [pow(W, j, P) for j in range(N)]
TWO_INV = inv(2)
XINV = [inv(MU[j]) for j in range(HALF)]   # 1/x for x = zeta^j, j < n/2


def fold_gamma(fvals, gamma):
    """R253's pencil, verbatim as R266/R291 implement it:
         P_e(y) = (f(x) + f(-x))/2 ,  P_o(y) = (f(x) - f(-x))/(2x)
         fold_gamma(f)(y) = P_e(y) + gamma * P_o(y),   y = x^2.
    Values on mu_n indexed by exponent; result on mu_{n/2}."""
    out = []
    for j in range(HALF):
        fx, fmx = fvals[j] % P, fvals[j + HALF] % P
        pe = (fx + fmx) * TWO_INV % P
        po = (fx - fmx) * TWO_INV % P * XINV[j] % P
        out.append((pe + gamma * po) % P)
    return tuple(out)


def indicator(cfg, n=N):
    v = [0] * n
    for a in cfg:
        v[a] = 1
    return v


# ============================================================ VALIDATION GATES
GATES = []


def gate(name, got, want, note=""):
    ok = got == want
    GATES.append((name, got, want, ok, note))
    assert ok, f"GATE FAILED: {name}: got {got!r}, want {want!r}"


# --- GATE 1: the pencil's arithmetic -- R266 item a2's banked branch fact.
#     T = 2*fold_0 and an indicator's image under it lands in {0,1,2}.
img = set()
for cfg in combinations(range(N), 4):
    for val in fold_gamma(indicator(cfg), 0):
        img.add(val * 2 % P)
gate("2*fold_0 of an indicator has image in {0,1,2}  (R266 a2)",
     sorted(img), [0, 1, 2])

# --- GATE 2: the sweep over the WHOLE pencil at (16,4).  Recomputed here;
#     asserted against R266's 9,408 unordered pairs and R291's 1,554 excess.
CFGS4 = list(combinations(range(N), 4))
pairs_by_gamma, excess_by_gamma, classes_by_gamma = {}, {}, {}
sizes_at_zero = None
for gamma in range(P):
    buckets = {}
    for c in CFGS4:
        buckets.setdefault(fold_gamma(indicator(c), gamma), []).append(c)
    sizes = [len(v) for v in buckets.values()]
    pairs_by_gamma[gamma] = sum(s * (s - 1) // 2 for s in sizes)
    excess_by_gamma[gamma] = len(CFGS4) - len(buckets)
    classes_by_gamma[gamma] = len(buckets)
    if gamma == 0:
        sizes_at_zero = sizes

gate("(16,4) configurations", len(CFGS4), 1820)
gate("unordered colliding pairs at gamma = 0  (R266)", pairs_by_gamma[0], 9408)
gate("fold classes at gamma = 0", classes_by_gamma[0], 266)
gate("excess configurations at gamma = 0, #cfg - #classes  (R291 D2)",
     excess_by_gamma[0], 1554)
gate("colliding pairs at EVERY nonzero gamma  (R266 b, the theorem)",
     sorted({pairs_by_gamma[g] for g in range(1, P)}), [0],
     f"all {P - 1} nonzero gamma")
gate("classes at every nonzero gamma = injective",
     sorted({classes_by_gamma[g] for g in range(1, P)}), [1820])

# --- GATE 3: the second cell, (16,6): 92,568 pairs at zero, none elsewhere.
CFGS6 = list(combinations(range(N), 6))
buckets6 = {}
for c in CFGS6:
    buckets6.setdefault(fold_gamma(indicator(c), 0), []).append(c)
pairs6 = sum(len(v) * (len(v) - 1) // 2 for v in buckets6.values())
gate("(16,6) unordered colliding pairs at gamma = 0  (R266)", pairs6, 92568)
spot6 = {g: len({fold_gamma(indicator(c), g) for c in CFGS6})
         for g in (1, 5, 50, 96)}
gate("(16,6) injective at four spot-checked nonzero gamma",
     sorted(set(spot6.values())), [len(CFGS6)])

# --- GATE 3b: the SHAPE of the collapse at zero -- the fibres are of size
#     1, 4 and 16 exactly, and the two tallies fall out of that profile.
prof = {s: sizes_at_zero.count(s) for s in sorted(set(sizes_at_zero))}
gate("fold-class sizes at gamma = 0 are exactly {1, 4, 16}",
     sorted(prof), [1, 4, 16], f"profile {prof}")
gate("the profile reproduces both tallies",
     (sum(s * c for s, c in prof.items()),
      sum(c * s * (s - 1) // 2 for s, c in prof.items())),
     (len(CFGS4), pairs_by_gamma[0]))


# --- GATE 4: the AMBIENT contrast -- dim ker = n/2 at every gamma, zero
#     included (R266 d / R291 D1).  Rank over F_p by Gaussian elimination.
def rank_mod_p(rows, ncols, p=P):
    rows = [r[:] for r in rows]
    rank, col = 0, 0
    while col < ncols and rank < len(rows):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] % p), None)
        if piv is None:
            col += 1
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        iv = inv(rows[rank][col], p)
        rows[rank] = [x * iv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rank])]
        rank, col = rank + 1, col + 1
    return rank


BASIS = []
for i in range(N):
    e = [0] * N
    e[i] = 1
    BASIS.append(e)
dimker = {}
for gamma in range(P):
    rows = [list(fold_gamma(e, gamma)) for e in BASIS]     # n rows x n/2 cols
    dimker[gamma] = N - rank_mod_p(rows, HALF)
gate("dim ker(fold_gamma) on WORDS, at every gamma including 0  (R291 D1)",
     sorted(set(dimker.values())), [HALF], f"all {P} gamma")

# --- GATE 5: R291's pairwise-trivial intersection -- every nonzero kernel
#     BASIS vector lies in exactly one kernel (776 = 97 gamma x 8 vectors).
def kernel_basis(gamma):
    """a basis of ker(fold_gamma) inside F_p^n, by nullspace elimination."""
    rows = [list(fold_gamma(e, gamma)) for e in BASIS]      # columns = outputs
    m = [[rows[i][j] for i in range(N)] for j in range(HALF)]   # HALF x N
    piv, where = [], {}
    r = 0
    for col in range(N):
        sel = next((i for i in range(r, HALF) if m[i][col] % P), None)
        if sel is None:
            continue
        m[r], m[sel] = m[sel], m[r]
        iv = inv(m[r][col])
        m[r] = [x * iv % P for x in m[r]]
        for i in range(HALF):
            if i != r and m[i][col] % P:
                f = m[i][col]
                m[i] = [(a - f * b) % P for a, b in zip(m[i], m[r])]
        where[col] = r
        piv.append(col)
        r += 1
    free = [c for c in range(N) if c not in where]
    out = []
    for fc in free:
        v = [0] * N
        v[fc] = 1
        for col in piv:
            v[col] = (-m[where[col]][fc]) % P
        out.append(v)
    return out


multi, checked = 0, 0
for gamma in range(P):
    for v in kernel_basis(gamma):
        if not any(v):
            continue
        hits = sum(1 for g2 in range(P) if not any(fold_gamma(v, g2)))
        checked += 1
        if hits != 1:
            multi += 1
gate("every nonzero kernel basis vector lies in EXACTLY ONE kernel  (R291 D2)",
     (multi, checked), (0, 776), "776 = 97 gamma x 8 basis vectors")

# --- GATE 6: R291's C1 equivariance ON ARBITRARY WORDS,
#     fold_gamma . tau_c = sigma_c . fold_{zeta^c gamma}.
rng = np.random.default_rng(266291)
mismatch, triples = 0, 0
for _ in range(40):
    f = [int(v) for v in rng.integers(0, P, N)]            # an ARBITRARY word
    for c in range(N):
        tau = [f[(j + c) % N] for j in range(N)]           # (tau_c f)(x)=f(zeta^c x)
        for gamma in (0, 1, 5, 41, 96):
            lhs = fold_gamma(tau, gamma)
            rhs_pre = fold_gamma(f, pow(W, c, P) * gamma % P)
            # sigma_c: y -> zeta^{2c} y.  The OUTPUT index j already means
            # y = zeta^{2j}, so multiplying y by zeta^{2c} shifts the index
            # by c, not by 2c.
            rhs = tuple(rhs_pre[(j + c) % HALF] for j in range(HALF))
            triples += 1
            if lhs != rhs:
                mismatch += 1
gate("C1 equivariance on ARBITRARY words  (R291 b)", mismatch, 0,
     f"{triples} (word, c, gamma) triples")

# --- GATE 7: the unit action on the pencil -- gamma = 0 is its UNIQUE fixed
#     point, and the 96 nonzero gamma fall into free orbits of size n.
orbits, seen = [], set()
for gamma in range(P):
    if gamma in seen:
        continue
    orb = {gamma * pow(W, c, P) % P for c in range(N)}
    seen |= orb
    orbits.append(sorted(orb))
fixed = [o for o in orbits if len(o) == 1]
gate("unit action gamma -> zeta^c gamma: unique fixed point",
     [o[0] for o in fixed], [0])
gate("the 96 nonzero gamma form free orbits of size n",
     sorted({len(o) for o in orbits if len(o) > 1}), [N],
     f"{len(orbits) - 1} orbits of {N}")

# --- GATE 8: the which-member bit, R266 b3's 1/2 +- gamma/(2x).
#     At a half-occupied antipodal pair the two branch images differ by
#     gamma/x, which vanishes at gamma = 0 and NOWHERE else.
J = 3                                   # any x = zeta^J with J < n/2
fA, fB = [0] * N, [0] * N
fA[J], fB[J + HALF] = 1, 1
bit_retained = {}
for gamma in range(P):
    a = fold_gamma(fA, gamma)[J]
    b = fold_gamma(fB, gamma)[J]
    pred = (gamma * XINV[J]) % P        # the closed form gamma/x
    assert (a - b) % P == pred, (gamma, a, b, pred)
    bit_retained[gamma] = (a != b)
gate("which-member bit ERASED at exactly one gamma  (R266 b3)",
     [g for g, r in bit_retained.items() if not r], [0])
gate("the two branch values coincide at gamma = 0 at the half-integer 1/2",
     fold_gamma(fA, 0)[J], TWO_INV)

print("VALIDATION GATES")
for name, got, want, ok, note in GATES:
    print(f"  [{'OK' if ok else 'FAIL':>4}] {name:<62} "
          f"got={got} want={want} {note}")


# ================================================================= the figure
GAMMA_FRAMES = [0, 1, 2, 5, 50, 96]
fig = plt.figure(figsize=(16.0, 17.2))
outer = fig.add_gridspec(4, 1, height_ratios=[1.00, 0.17, 0.82, 0.90],
                         left=0.048, right=0.975, top=0.910, bottom=0.348,
                         hspace=0.52)

fig.suptitle("the pencil film — γ = 0, the unique forgetful fold "
             "ON CONFIGURATIONS", fontsize=15, y=0.972)
fig.text(0.5, 0.936,
         "fold_γ = P_e + γ·P_o is a LINE of round maps.  Every γ ≠ 0 is "
         "injective on configurations (machine-checked, FoldGammaInjective.lean); "
         "γ = 0 alone collapses.  On WORDS nothing distinguishes zero at all.",
         ha="center", fontsize=10.4, color=style.INK2)

# ------------------------------------------------- ROW 1: the filmstrip
strip = outer[0].subgridspec(1, len(GAMMA_FRAMES), wspace=0.13)
GRID_R, GRID_C = 35, 52                      # 35 * 52 = 1820
# the measured fibre sizes at gamma = 0 are exactly 1, 4 and 16 (gate 3b),
# so the colour key has exactly three entries and no binning is invented.
cmap = ListedColormap(["#e8e7e0", style.SEQ_400, style.ORANGE])
norm = BoundaryNorm([1, 2, 5, 17], cmap.N)

for i, gamma in enumerate(GAMMA_FRAMES):
    ax = fig.add_subplot(strip[0, i])
    buckets = {}
    for c in CFGS4:
        buckets.setdefault(fold_gamma(indicator(c), gamma), []).append(c)
    size_of = {}
    for k, v in buckets.items():
        for c in v:
            size_of[c] = len(v)
    grid = np.array([size_of[c] for c in CFGS4]).reshape(GRID_R, GRID_C)
    ax.imshow(grid, cmap=cmap, norm=norm, interpolation="nearest",
              aspect="auto")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    lit = style.ORANGE if gamma == 0 else style.INK2
    ax.set_title(f"γ = {gamma}" + ("   ← the fold" if gamma == 0 else ""),
                 fontsize=10.5, color=lit,
                 weight="bold" if gamma == 0 else "normal")
    ax.set_xlabel(
        f"classes {classes_by_gamma[gamma]:,}\n"
        f"pairs {pairs_by_gamma[gamma]:,}   excess {excess_by_gamma[gamma]:,}",
        fontsize=8.4, color=lit)
    for sp in ax.spines.values():
        sp.set_edgecolor(style.BASELINE)

# ---------------------------------------- ROW 2 (text only): the frame key
axN = fig.add_subplot(outer[1])
axN.axis("off")
from matplotlib.patches import Patch                                # noqa: E402
axN.legend(handles=[Patch(facecolor="#e8e7e0", edgecolor=style.BASELINE,
                          label="class size 1 — a singleton, nothing forgotten"),
                    Patch(facecolor=style.SEQ_400, label="class size 4"),
                    Patch(facecolor=style.ORANGE, label="class size 16")],
           loc="upper right", ncol=1, fontsize=8.8, frameon=False,
           bbox_to_anchor=(1.0, 1.02))
axN.text(0.0, 0.98,
         "THE FRAMES.  All 1,820 weight-4 configurations of μ₁₆ in ONE FIXED\n"
         "ORDER — the same order in every frame, so the frames are\n"
         "comparable — each cell shaded by the size of its fold class at that γ.\n"
         "Six of the 97 members are shown; the sweep below is exhaustive over\n"
         "all 97.  The class sizes at γ = 0 are measured to be exactly 1, 4\n"
         "and 16, so the key has three entries and no binning is invented.",
         transform=axN.transAxes, ha="left", va="top", fontsize=8.9,
         color=style.INK2)

# ------------------------------------------- ROW 3: the tally + the ambient
mid = outer[2].subgridspec(1, 2, wspace=0.20, width_ratios=[1.28, 1.0])

axT = fig.add_subplot(mid[0, 0])
gs_all = np.arange(P)
axT.vlines(gs_all, 0, [pairs_by_gamma[g] for g in gs_all],
           color=style.BLUE, lw=1.6)
axT.scatter(gs_all, [pairs_by_gamma[g] for g in gs_all], s=13,
            color=style.BLUE, zorder=3, label="unordered colliding pairs (R266)")
axT.vlines(gs_all + 0.34, 0, [excess_by_gamma[g] for g in gs_all],
           color=style.ORANGE, lw=1.6)
axT.scatter(gs_all + 0.34, [excess_by_gamma[g] for g in gs_all], s=13,
            color=style.ORANGE, zorder=3,
            label="excess configurations, #cfg − #classes (R291)")
axT.annotate(f"{pairs_by_gamma[0]:,}", (0, pairs_by_gamma[0]),
             textcoords="offset points", xytext=(9, -2), fontsize=9,
             color=style.BLUE, weight="bold")
axT.annotate(f"{excess_by_gamma[0]:,}", (0, excess_by_gamma[0]),
             textcoords="offset points", xytext=(9, 6), fontsize=9,
             color=style.ORANGE, weight="bold")
axT.annotate("0 at every one of the 96 nonzero γ — a POINT MASS, not a curve.\n"
             "No line is drawn through these stems: a point mass has no "
             "derivative to take.",
             (50, 3400), fontsize=9, color=style.INK2, ha="center")
axT.set_xlabel("γ  (all 97 members of the pencil over F₉₇)")
axT.set_ylabel("collisions among configurations")
axT.set_xlim(-2.2, P + 1)
axT.set_ylim(-260, 11600)
axT.legend(loc="upper right", fontsize=8.6)
axT.set_title("THE TALLY — exhaustive over the whole pencil, at (16,4).  "
              "Two tallies of one collapse; they are NOT one number.",
              fontsize=9.8)

axK = fig.add_subplot(mid[0, 1])
axK.vlines(gs_all, 0, [dimker[g] for g in gs_all], color=style.AQUA, lw=1.6)
axK.scatter(gs_all, [dimker[g] for g in gs_all], s=13, color=style.AQUA,
            zorder=3)
axK.scatter([0], [dimker[0]], s=64, facecolor=style.SURFACE,
            edgecolor=style.ORANGE, linewidth=1.8, zorder=4)
axK.annotate("γ = 0 sits here, indistinguishable", (0, dimker[0]),
             textcoords="offset points", xytext=(12, 10), fontsize=8.8,
             color=style.ORANGE)
axK.axhline(HALF, color=style.BASELINE, ls="--", lw=1.0)
axK.set_ylim(0, 11)
axK.set_xlim(-2.2, P + 1)
axK.set_xlabel("γ")
axK.set_ylabel("dim ker(fold_γ) on WORDS")
axK.set_title("THE AMBIENT PANEL — and its FLATNESS is half the point:\n"
              f"dim ker = n/2 = {HALF} at all {P} γ, zero included (R291 D1).  "
              "Every nonzero\nkernel basis vector lies in EXACTLY ONE kernel "
              f"({checked} vectors, 0 exceptions).",
              fontsize=9.4)

# ------------------------------ ROW 3: the mechanism, the orbits, the fibres
bot = outer[3].subgridspec(1, 3, wspace=0.26, width_ratios=[1.15, 1.0, 1.0])

# the mechanism is a BARCODE, so it gets a strip-shaped cell, not a square one
mcell = bot[0, 0].subgridspec(3, 1, height_ratios=[0.44, 0.13, 0.43],
                              hspace=0.05)
axM = fig.add_subplot(mcell[1])
strip_vals = np.array([[0 if not bit_retained[g] else 1 for g in range(P)]])
axM.imshow(strip_vals, cmap=ListedColormap([style.ORANGE, style.SEQ_250]),
           aspect="auto", interpolation="nearest", extent=(-0.5, P - 0.5, 0, 1))
axM.set_yticks([])
axM.set_xticks([0, 20, 40, 60, 80, 96])
axM.tick_params(labelsize=8.4)
axM.grid(False)
axM.annotate("γ = 0: ERASED", (0, 1.06), fontsize=9, color=style.ORANGE,
             ha="left", va="bottom", weight="bold")
axM.annotate("the other 96: RETAINED", (P - 1, 1.06), fontsize=9,
             color=style.SEQ_550, ha="right", va="bottom")
axM.set_title("THE MECHANISM — the which-member bit.\n"
              "At a half-occupied antipodal pair the image is 1/2 ± γ/(2x):\n"
              "the two branches differ by γ/x, zero at γ = 0 and nowhere else.",
              fontsize=9.4, pad=12)
axMt = fig.add_subplot(mcell[2])
axMt.axis("off")
axMt.text(0.5, 0.60,
          "Drawn as a SUPPORT statement — zero versus nonzero — which is the "
          "only\ninvariant kind over F_p.  At γ = 0 the two branches coincide "
          f"at 1/2 = {TWO_INV};\nthe vertical position of a field element "
          "would carry no meaning, so none\nis drawn, and no magnitude is "
          "imputed anywhere on this plate.",
          transform=axMt.transAxes, ha="center", va="top", fontsize=8.3,
          color=style.MUTED)

axO = fig.add_subplot(bot[0, 1])
free = [o for o in orbits if len(o) > 1]
for oi, orb in enumerate(free):
    ang = 2 * np.pi * np.arange(len(orb)) / len(orb)
    rr = 1.0 + 0.30 * oi
    axO.plot(rr * np.cos(ang), rr * np.sin(ang), "o", ms=3.4,
             color=style.SERIES[oi % len(style.SERIES)], alpha=0.9)
axO.plot([0], [0], "o", ms=13, color=style.ORANGE, zorder=5)
axO.annotate("γ = 0 — the UNIQUE fixed point", (0, 0),
             xytext=(0.5, 0.13), textcoords=axO.transAxes, ha="center",
             va="bottom", fontsize=9.0, color=style.ORANGE,
             arrowprops=dict(arrowstyle="-", color=style.ORANGE, lw=0.9,
                             shrinkA=2, shrinkB=8))
axO.set_aspect("equal")
axO.axis("off")
axO.set_title("WHY ZERO — the units ACT on the pencil.\n"
              "R291's equivariance fold_γ∘τ_c = σ_c∘fold_{ζ^c γ} makes γ ↦ ζ^c γ,\n"
              f"so the 96 nonzero γ fall into {len(free)} free orbits of {N} "
              "and 0 is fixed.", fontsize=9.4)
axO.text(0.5, 0.03,
         "elementary, computed here from R291's banked equivariance;\n"
         "an annotation on that row, not a banked row of its own",
         transform=axO.transAxes, ha="center", va="top", fontsize=8.3,
         color=style.MUTED)

axS = fig.add_subplot(bot[0, 2])
vals, cnts = np.unique(np.array(sizes_at_zero), return_counts=True)
axS.bar(vals, cnts, width=0.62, color=style.SEQ_400)
for v, c in zip(vals, cnts):
    axS.annotate(f"{c}", (v, c), textcoords="offset points", xytext=(0, 3),
                 ha="center", fontsize=8.0, color=style.INK2)
# x tick values 1/4/16 and the annotation carry the axis meaning; an xlabel
# here would run under the caption box
axS.set_ylabel("number of classes")
axS.set_title("WHAT THE COLLAPSE ACTUALLY LOOKS LIKE.\n"
              f"At γ = 0: {classes_by_gamma[0]} classes over "
              f"{len(CFGS4):,} configurations — NOT a\nuniform 2-to-1 merge.  "
              "At every γ ≠ 0 this histogram is one bar at size 1.",
              fontsize=9.4)
axS.set_xticks(list(vals))
axS.set_xlim(-1.5, 18.5)
axS.set_ylim(0, 205)
axS.text(0.97, 0.62,
         "the sizes are exactly 1, 4 and 16:\n"
         f"{prof[1]}·1 + {prof[4]}·4 + {prof[16]}·16 = {len(CFGS4):,}\n"
         f"{prof[4]}·C(4,2) + {prof[16]}·C(16,2) = {pairs_by_gamma[0]:,} pairs",
         transform=axS.transAxes, ha="right", va="top", fontsize=8.4,
         color=style.INK2)

# ------------------------------------------------------------------ caption
CAPTION = (
    "WHAT IS LITERALLY DRAWN.  n = 16, p = 97, the checking cell of R266.  "
    "fold_γ(f)(y) = P_e(y) + γ·P_o(y) at y = x², with P_e = (f(x)+f(−x))/2 and "
    "P_o = (f(x)−f(−x))/(2x) — R253's pencil as R266 and R291 implement it, re-implemented "
    "here from the definition and re-swept exhaustively; no number on this plate is copied "
    f"from a transcript.  Over all {P} members of the pencil, the fold collapses "
    f"configurations at γ = 0 and at no other γ: {pairs_by_gamma[0]:,} unordered colliding "
    f"pairs and {classes_by_gamma[0]} classes at zero, against 0 pairs and {len(CFGS4):,} "
    f"classes at every one of the 96 nonzero members; the second cell (16,6) gives "
    f"{pairs6:,} pairs at zero and injectivity at the spot-checked nonzero γ.  This is R266's "
    "theorem, machine-checked in Proxigap/Domain/FoldGammaInjective.lean (zero sorry, no new "
    "axioms), drawn rather than asserted.\n"
    "TWO TALLIES, NEVER ONE NUMBER.  The blue stems count UNORDERED COLLIDING PAIRS "
    f"({pairs_by_gamma[0]:,}, R266's figure); the orange stems count EXCESS CONFIGURATIONS, "
    f"#cfg − #classes ({excess_by_gamma[0]:,}, R291's figure).  Both are exact counts of the "
    "same collapse and they are different quantities; they may not be added, averaged or "
    "quoted as one.  And no line joins any stem: the collision structure across the pencil "
    "is a POINT MASS, so it has no derivative and no γ-trend to read.\n"
    "SCOPE — THE UNIQUENESS IS A STATEMENT ABOUT CONFIGURATIONS.  On the ambient WORD space "
    f"dim ker(fold_γ) = n/2 = {HALF} at every one of the {P} γ, ZERO INCLUDED, and every "
    f"nonzero kernel basis vector lies in exactly one kernel ({checked} vectors, 0 exceptions) "
    "— so in the space FRI quantifies over, γ = 0 is not distinguished at all (R291 D1/D2), "
    "and R295 records that the corpus's own phrase \"the unique member of its pencil that "
    "forgets anything\" is TRUE ON CONFIGURATIONS AND FALSE ON WORDS.  The ambient panel is "
    "drawn flat because it is flat.  The erasure this film shows — R142's erased register, "
    "R140's 2^B classes, R152's branching and their Landauer price — is a property of the "
    "SYMMETRY-FIXED MEMBER, and R266's scope sharpening of R253 travels with it.\n"
    "WHAT THIS FILM IS NOT ABOUT.  Not irreducibility: R295 banks that THE CRYSTAL INVERTS "
    "THE WOLFRAM PICTURE — fold^k(x) = x^(2^k), so the forward run is maximally reducible "
    "(O(log k) multiplications) and irreducibility lives ONLY in the inverse and ensemble "
    "problems, never in the forward dynamics.  The pencil's degeneracy is banked as the "
    "origin of ERASURE (R266) and of nothing else; composing it with irreducibility crosses "
    "two different relations, which is the error R295 caught three times, and the separating "
    "object is the crystal itself.  So that fact appears here ONLY as this fence.  Not a "
    "forced map either: μ_n has a unique order-2 subgroup by cyclicity, but four degree-2 "
    "endomorphisms at n = 16, so the map is unique only up to a unit twist (R295 b).\n"
    "GRADES AND LANE.  The injectivity theorem is [THM] and machine-checked; the sweeps, the "
    "kernel dimensions and the equivariance are [MEAS], re-derived here and asserted against "
    "the rows that own them; the unit-action orbit count is an elementary annotation computed "
    "in this figure on R291's banked equivariance, not a banked row.  Every quantity is an "
    "IN-MODEL, field-side object over F₉₇ — no ℂ, no norm, no distance appears on this plate, "
    "and the one place a magnitude could have been imputed (the which-member bit) is drawn as "
    "a support statement instead.  The four-debts disclaimer of README §\"The smallest "
    "universe\" applies unchanged.  Prize-object lane: a degeneracy theorem about a pencil "
    "supplies no constraint, bound or computation on harith.  BIT-GAIN 0.0000."
)
import textwrap                                                     # noqa: E402
fig.text(0.048, 0.325,
         "\n".join(textwrap.fill(p, width=204) for p in CAPTION.split("\n")),
         ha="left", va="top", fontsize=8.3, color=style.INK2, linespacing=1.50,
         bbox=dict(boxstyle="round,pad=0.9", facecolor=style.PAGE,
                   edgecolor=style.GRID, linewidth=0.9))

fig.savefig(OUT_SVG, format="svg")
fig.savefig(OUT_PNG, dpi=160)
print("wrote", OUT_SVG)
print("wrote", OUT_PNG)
print(f"{len(GATES)} gates, all passed")
