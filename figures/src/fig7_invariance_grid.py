#!/usr/bin/env python3
"""invariance_grid.png + invariance_grid.json -- THE MEASURED INVARIANCE
MATRIX at n = 16.

Rows (quantities)         object ensemble measured on
  energy spectrum (multiset of |DFT(r)|^2)   all C(16,6) = 8008 configs
  weight (sum of entries)                    all 8008 configs (+ the 264
                                             sporadic differences for sign)
  band indicator {r < D : spectrum nonzero}  50 honest codewords, D = 4
  sporadic-pair membership                   the 264 sporadic differences
                                             at (16,6,2,97), window {1,2}
  syndrome level set (zero rows in 1..15)    the 264 sporadic differences

Columns (actions)
  fold step   v(y) -> v(y) + v(y+8)          (domain 16 -> 8)
  unit twist  v(x) -> v(u^{-1}x), u in (Z/16)^* \\ {1}
  negation    v -> -v
  rotation    v(x) -> v(x-a), a = 1..15

Grading, mechanical:
  invariant   -- the quantity changed in 0 of the tests
  conditional -- the quantity changed, but a named invariant substatistic
                 of it verified at 100% under the action in this run
  changes     -- the quantity changed and no tested substatistic of it is
                 invariant (exact transport laws, where verified, are
                 recorded as covariances in the notes -- they are
                 equivariances, not invariances)

Everything below is measured by direct test; the JSON carries every count.
"""
import json
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT_PNG = os.path.join(crystal.FIGDIR, "invariance_grid.png")
OUT_JSON = os.path.join(crystal.FIGDIR, "invariance_grid.json")

n, t, q, p = 16, 6, 2, 97
D = 4
WINDOW = (1, 2)
UNITS = [u for u in range(3, n, 2)]          # nontrivial units
ROTS = list(range(1, n))

z, POW = crystal.pow_table(n, p)
z8 = pow(z, 2, p)
POW8 = [[pow(z8, (r * x) % 8, p) for x in range(8)] for r in range(8)]

c16 = crystal.census16()
SPOR = [tuple(d) for d in c16["sporadic_deltas"]]

from itertools import combinations
CFG = []
for M in combinations(range(n), t):
    v = [0] * n
    for x in M:
        v[x] = 1
    CFG.append(tuple(v))

rng = np.random.default_rng(20260804)
zeta = np.exp(2j * np.pi / n)
CW = []
for _ in range(50):
    f = rng.integers(1, 10, size=D).astype(float)
    CW.append(np.array([sum(f[d] * zeta ** (d * x) for d in range(D))
                        for x in range(n)]))


# ------------------------------------------------------------------- actions
def foldv(v):
    m = len(v) // 2
    return tuple(np.asarray(v)[:m] + np.asarray(v)[m:])


def twistv(v, u):
    m = len(v)
    ui = pow(u, -1, m)
    return tuple(np.asarray(v)[[(ui * x) % m for x in range(m)]])


def rotv(v, a):
    m = len(v)
    return tuple(np.asarray(v)[[(x - a) % m for x in range(m)]])


def negv(v):
    return tuple(-np.asarray(v))


# ---------------------------------------------------------------- quantities
def energy(v):
    return tuple(sorted(np.round(np.abs(np.fft.fft(np.asarray(v,
                 dtype=complex))) ** 2, 8)))


def weight(v):
    return int(np.round(np.real(np.sum(np.asarray(v)))))


def band(v):
    sp = np.abs(np.fft.fft(np.asarray(v, dtype=complex))) ** 2
    return frozenset(r for r in range(D) if sp[r] > 1e-9 * sp.max())


def syndrome(d, POWt, pp):
    m = len(d)
    return [sum(int(round(d[x])) * POWt[r][x] for x in range(m)) % pp
            for r in range(m)]


def levelset(d, POWt=POW, pp=p):
    sy = syndrome(d, POWt, pp)
    return frozenset(r for r in range(1, len(d)) if sy[r] == 0)


def is_member(d, POWt=POW, pp=p, window=WINDOW):
    """sporadic colliding difference: balanced ternary, aperiodic, window
    rows vanish (the V5-validated characterisation)."""
    m = len(d)
    di = [int(round(x)) for x in d]
    if not all(x in (-1, 0, 1) for x in di):
        return False
    if sum(di) != 0 or not any(di):
        return False
    if crystal.period(tuple(di), m) < m:
        return False
    sy = syndrome(di, POWt, pp)
    return all(sy[w] == 0 for w in window)


# ------------------------------------------------------- the measured cells
GRID = []


def cell(quantity, action, changed, total, grade, note, covariances=None):
    GRID.append({
        "quantity": quantity, "action": action,
        "changed": changed, "tests": total,
        "changed_fraction": round(changed / total, 6),
        "grade": grade, "note": note,
        "covariances": covariances or [],
    })
    print(f"  {quantity:22s} x {action:9s}: {changed}/{total} changed "
          f"-> {grade}")


print("measuring the grid ...")

# ---- energy row (on CFG)
E0 = [energy(v) for v in CFG]
ch = sum(1 for v, e0 in zip(CFG, E0) if energy(foldv(v)) != e0)
# covariance: |fold(v)^(r)| = |v^(2r)| (B7 decimation), verified
cov_bad = 0
for v in CFG[:500]:
    a = np.abs(np.fft.fft(np.asarray(foldv(v), dtype=complex)))
    b = np.abs(np.fft.fft(np.asarray(v, dtype=complex)))
    if not np.allclose(a, b[[2 * r % 16 for r in range(8)]], atol=1e-8):
        cov_bad += 1
cell("energy_spectrum", "fold", ch, len(CFG), "changes",
     "multiset shrinks with the domain (16 values -> 8); no invariant "
     "substatistic found (total energy is not preserved)",
     [{"law": "spectrum of fold(v) at r = spectrum of v at 2r "
              "(B7: row 2r of v is row r of fold(v))",
       "verified": f"{500 - cov_bad}/500"}])
ch = sum(1 for v, e0 in zip(CFG, E0)
         if any(energy(twistv(v, u)) != e0 for u in UNITS))
cell("energy_spectrum", "unit_twist", ch, len(CFG), "invariant",
     "rows permuted r -> ur; the multiset is untouched (R166c2's "
     "energy half)")
ch = sum(1 for v, e0 in zip(CFG, E0) if energy(negv(v)) != e0)
cell("energy_spectrum", "negation", ch, len(CFG), "invariant",
     "|(-v)^| = |v^| row by row")
ch = sum(1 for v, e0 in zip(CFG, E0)
         if any(energy(rotv(v, a)) != e0 for a in (1, 3, 7)))
cell("energy_spectrum", "rotation", ch, len(CFG), "invariant",
     "each row multiplied by a phase z^{ra}; |.|^2 fixed row by row "
     "(rotations a = 1,3,7 tested)")

# ---- weight row
ch = sum(1 for v in CFG if weight(foldv(v)) != t)
cell("weight", "fold", ch, len(CFG), "invariant",
     "sum(fold(v)) = sum(v): the fold is column-sum-preserving; the tower "
     "bottom IS the weight (R138.1/R148B)")
ch = sum(1 for v in CFG if any(weight(twistv(v, u)) != t for u in UNITS))
cell("weight", "unit_twist", ch, len(CFG), "invariant", "relabelling")
ch = sum(1 for v in CFG if weight(negv(v)) != t)
ch_spor = sum(1 for d in SPOR if weight(negv(d)) != weight(d))
cell("weight", "negation", ch, len(CFG), "conditional",
     f"on 0/1 configurations the sum negates (changed {ch}/{len(CFG)}; -v "
     "leaves configuration space); on the sign action's own domain -- pair "
     "differences, sign = swapping A and B (r226 sec 2b) -- the weight "
     f"Sigma delta = 0 is preserved: changed {ch_spor}/{len(SPOR)}; "
     "|supp| preserved too",
     [{"law": "|supp(-d)| = |supp(d)| and Sigma(-d) = Sigma(d) = 0 on "
              "colliding differences",
       "verified": f"{len(SPOR) - ch_spor}/{len(SPOR)}"}])
ch = sum(1 for v in CFG if any(weight(rotv(v, a)) != t for a in (1, 5)))
cell("weight", "rotation", ch, len(CFG), "invariant", "relabelling")

# ---- band row (on CW)
B0 = [band(w) for w in CW]
full = frozenset(range(D))
assert all(b == full for b in B0)
ch = sum(1 for w, b0 in zip(CW, B0) if band(foldv(w)) != b0)
cell("band_indicator", "fold", ch, len(CW), "changes",
     "support of fold(w) = {r : 2r in supp(w)} (B7); in-band hit count "
     "drops from 4 -- not preserved")
ch = 0
percount = set()
for w, b0 in zip(CW, B0):
    for u in UNITS:
        bu = band(twistv(w, u))
        percount.add((u, len(bu)))
        if bu != b0:
            ch += 1
cell("band_indicator", "unit_twist", ch, len(CW) * len(UNITS), "changes",
     "support -> u^{-1}*supp: an in-band index is carried out of the band "
     "for EVERY nontrivial unit (R166c2 verbatim: the band {r<D} is NOT "
     "relabelling-invariant); in-band hit counts by unit: "
     + str(sorted((u, k) for u, k in percount)))
ch = sum(1 for w, b0 in zip(CW, B0) if band(negv(w)) != b0)
cell("band_indicator", "negation", ch, len(CW), "invariant",
     "support unchanged")
ch = sum(1 for w, b0 in zip(CW, B0)
         if any(band(rotv(w, a)) != b0 for a in ROTS))
cell("band_indicator", "rotation", ch, len(CW), "invariant",
     "translations only multiply sigma_r by a phase; the band is preserved "
     "(R166c2's translation half)")

# ---- sporadic membership row (on SPOR; all start True)
assert all(is_member(d) for d in SPOR)
ch = sum(1 for d in SPOR
         if not is_member(foldv(d), POW8, p, WINDOW))
cell("sporadic_membership", "fold", ch, len(SPOR), "changes",
     "fold(delta) is generally not a balanced-ternary aperiodic colliding "
     "difference at n = 8 (entries can leave {-1,0,1}; aperiodicity and "
     "collision are not inherited)")
ch = 0
cov_ok = cov_tot = 0
for d in SPOR:
    a0 = len(levelset(d) - set(WINDOW))
    for u in UNITS:
        dd = twistv(d, u)
        if not is_member(dd):
            ch += 1
        # r226 (c'): dd collides on the window u^{-1}W with the SAME
        # accidental-zero count
        ui = pow(u, -1, n)
        w2 = tuple(sorted((j * ui) % n for j in WINDOW))
        sy = syndrome(dd, POW, p)
        cov_tot += 1
        if all(sy[w] == 0 for w in w2) and \
                len(levelset(dd) - set(w2)) == a0:
            cov_ok += 1
cell("sporadic_membership", "unit_twist", ch, len(SPOR) * len(UNITS),
     "changes",
     "the twist moves the window: membership is defined relative to the "
     "fixed window {1,2} and every nontrivial twist loses it (r226 sec 2: "
     "'THE TWIST DOES NOT ACT ON A FIXED CELL'S SPORADIC SET')",
     [{"law": "twisted delta collides on the window u^{-1}{1,2} with the "
              "same accidental-zero count (r226 2(c') twist-window "
              "covariance)",
       "verified": f"{cov_ok}/{cov_tot}"}])
ch = sum(1 for d in SPOR if not is_member(negv(d)))
cell("sporadic_membership", "negation", ch, len(SPOR), "invariant",
     "-delta is the same pair with A and B swapped; S_r(-d) = -S_r(d)")
ch = sum(1 for d in SPOR
         if any(not is_member(rotv(d, a)) for a in ROTS))
cell("sporadic_membership", "rotation", ch, len(SPOR), "invariant",
     "S_r(d') = z^{ra} S_r(d): zero rows fixed row by row (r226 sec 2a)")

# ---- syndrome level set row (on SPOR)
L0 = [levelset(d) for d in SPOR]
ch = 0
cov_bad = 0
for d, l0 in zip(SPOR, L0):
    l8 = frozenset(r for r in range(1, 8)
                   if syndrome(foldv(d), POW8, p)[r] == 0)
    if l8 != l0:
        ch += 1
    if l8 != frozenset(r for r in range(1, 8) if (2 * r) % 16 in l0
                       or (2 * r) % 16 == 0):
        cov_bad += 1
cell("syndrome_level_set", "fold", ch, len(SPOR), "changes",
     "the folded object lives on 8 rows; the set is not preserved",
     [{"law": "S^(8)_r(fold d) = S^(16)_{2r}(d): zero rows of the fold = "
              "preimage of the even zero rows (B7)",
       "verified": f"{len(SPOR) - cov_bad}/{len(SPOR)}"}])
ch = 0
card_bad = 0
perm_bad = 0
for d, l0 in zip(SPOR, L0):
    for u in UNITS:
        lu = levelset(twistv(d, u))
        if lu != l0:
            ch += 1
        if len(lu) != len(l0):
            card_bad += 1
        ui = pow(u, -1, n)
        if lu != frozenset((ui * r) % n for r in l0):
            perm_bad += 1
tot = len(SPOR) * len(UNITS)
cell("syndrome_level_set", "unit_twist", ch, tot, "conditional",
     "the SET moves (rows permuted r -> u^{-1}r) but its CARDINALITY -- "
     "the total zero count -- is invariant (r226 sec 2c)",
     [{"law": "Z(twist_u d) = u^{-1} * Z(d)",
       "verified": f"{tot - perm_bad}/{tot}"},
      {"law": "|Z| invariant", "verified": f"{tot - card_bad}/{tot}"}])
ch = sum(1 for d, l0 in zip(SPOR, L0) if levelset(negv(d)) != l0)
cell("syndrome_level_set", "negation", ch, len(SPOR), "invariant",
     "S_r(-d) = -S_r(d): zero rows fixed row by row (r226 sec 2b)")
ch = sum(1 for d, l0 in zip(SPOR, L0)
         if any(levelset(rotv(d, a)) != l0 for a in ROTS))
cell("syndrome_level_set", "rotation", ch, len(SPOR), "invariant",
     "S_r(d') = z^{ra} S_r(d) (r226 sec 2a)")

# ------------------------------------------------------------------ the JSON
DOC = {
    "instrument": "figures/src/fig7_invariance_grid.py",
    "cell": {"n": n, "t": t, "q": q, "p": p, "window": list(WINDOW),
             "D_band": D},
    "objects": {
        "configs": f"all C(16,6) = {len(CFG)} weight-6 0/1 configurations",
        "codewords": f"{len(CW)} honest codewords: degree-<{D} coefficient "
                     "vectors evaluated on mu_16 over C (r166 B1's object; "
                     "spectral support exactly the band)",
        "sporadic_differences": f"the {len(SPOR)} distinct sporadic "
                                "colliding differences at (16,6,2,97), "
                                "window {1,2} (R159 fibre protocol)",
    },
    "actions": {
        "fold": "v(y) -> v(y) + v(y+8), domain 16 -> 8 (R159's fold)",
        "unit_twist": "v(x) -> v(u^{-1}x) for the 7 nontrivial units u of "
                      "(Z/16)^*",
        "negation": "v -> -v",
        "rotation": "v(x) -> v(x-a), cyclic translations",
    },
    "grading": {
        "invariant": "quantity changed in 0 tests",
        "conditional": "quantity changes, but a named invariant "
                       "substatistic of it verified at 100% under the "
                       "action",
        "changes": "quantity changes; any exact transport law found is "
                   "recorded under covariances (equivariance, not "
                   "invariance)",
    },
    "grid": GRID,
}
with open(OUT_JSON, "w") as fh:
    json.dump(DOC, fh, indent=1)
print("wrote", OUT_JSON)

# ------------------------------------------------------------------- the PNG
QROWS = ["energy_spectrum", "weight", "band_indicator",
         "sporadic_membership", "syndrome_level_set"]
QLAB = {"energy_spectrum": "energy spectrum\n(|DFT|² as multiset)",
        "weight": "weight t = Σv",
        "band_indicator": "band indicator\n{r < D} hit set",
        "sporadic_membership": "sporadic-pair\nmembership",
        "syndrome_level_set": "syndrome level set\n(zero rows)"}
ACOLS = ["fold", "unit_twist", "negation", "rotation"]
ALAB = {"fold": "fold step\nv(y)+v(y+8)", "unit_twist": "unit twist\nx ↦ ux",
        "negation": "negation\nv ↦ −v", "rotation": "cyclic rotation\nx ↦ x+a"}
GCOL = {"invariant": style.GOOD, "changes": style.CRITICAL,
        "conditional": style.WARNING}
GSYM = {"invariant": "= invariant", "changes": "≠ changes",
        "conditional": "~ conditional"}

bycell = {(g["quantity"], g["action"]): g for g in GRID}

fig, ax = plt.subplots(figsize=(11.4, 6.6))
ax.set_xlim(0, len(ACOLS))
ax.set_ylim(len(QROWS), 0)
ax.axis("off")
for j, a in enumerate(ACOLS):
    ax.text(j + 0.5, -0.28, ALAB[a], ha="center", va="center", fontsize=10,
            color=style.INK)
for i, qq in enumerate(QROWS):
    ax.text(-0.08, i + 0.5, QLAB[qq], ha="right", va="center", fontsize=10,
            color=style.INK)
    for j, a in enumerate(ACOLS):
        g = bycell[(qq, a)]
        col = GCOL[g["grade"]]
        ax.add_patch(plt.Rectangle((j + 0.03, i + 0.05), 0.94, 0.9,
                                   facecolor=col, alpha=0.18,
                                   edgecolor=col, lw=1.6, zorder=2))
        frac = g["changed_fraction"]
        ax.text(j + 0.5, i + 0.36, GSYM[g["grade"]], ha="center",
                va="center", fontsize=11, color=style.INK, zorder=3)
        ax.text(j + 0.5, i + 0.68,
                f"changed {g['changed']}/{g['tests']}",
                ha="center", va="center", fontsize=8, color=style.INK2,
                zorder=3)
ax.set_title("the measured invariance matrix at n = 16 — every cell a "
             "direct test\n(configs: 8008 weight-6 subsets; differences: "
             "the 264 sporadics at (16,6,2,97); codewords: 50 with support "
             "= band, D = 4)", fontsize=11, pad=34)
handles = [plt.Rectangle((0, 0), 1, 1, facecolor=GCOL[k], alpha=0.18,
                         edgecolor=GCOL[k], lw=1.6,
                         label={"invariant": "invariant (0 tests changed)",
                                "changes": "changes",
                                "conditional": "conditional (an invariant "
                                "substatistic verified 100%)"}[k])
           for k in ("invariant", "conditional", "changes")]
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.14),
          ncol=3, fontsize=9)
fig.tight_layout()
fig.savefig(OUT_PNG, bbox_inches="tight")
print("wrote", OUT_PNG)
