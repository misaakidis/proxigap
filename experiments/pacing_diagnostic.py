#!/usr/bin/env python3
"""THE PACING DIAGNOSTIC (notes/rendering_map_brainstorm.md section 4A, commit 74d20a0).

THE SETUP, from banked rows only.

  * The substrate expands at EXACTLY ln 2 per tick: a(k) = 2^k, so
    Delta ln a = ln 2 per tick, constant, dimensionless, with NO step
    duration anywhere in the model (R153/R165b; redisplayed R259 block C).
  * The measured expansion history H(z) is NOT constant.
  * R240 ran the naive reconciliation -- ONE CONSTANT tick duration
    tau_step = ln2/H0 -- and it self-contradicts by 142x.  CONSTANT
    t_step IS DEAD.  The surviving family is k-DEPENDENT pacing.

THE DIAGNOSTIC.  If a(k) = 2^k is to be reconciled with a measured H(z),
the tick duration is not free: it is DERIVED.  Writing tau for cosmic
time and k for the tick index,

      d(ln a)/d tau = H(tau)        [definition of H]
      d(ln a)/dk    = ln 2          [the substrate's rate, R165b]
  =>  dk/d tau      = H(tau) / ln 2                       (the pacing law)
  =>  t_step(k) == d tau/dk = ln 2 / H(tau(k))            (the tick duration)

and integrating,  k(tau) = (1/ln2) * integral H d tau = log2 a(tau) + const,
so the anchor is a single additive constant on k.  THIS ROUND COMPUTES
t_step(k) OVER THE HISTORY AND COMPARES ITS SHAPE -- as a growth exponent
d log2 t_step / dk -- AGAINST THE TWO BANKED BOOKS.

  BOOK 1, THE LANDAUER SCHEDULE (R228g, verbatim): "the fold halves the
    dimension every tick, so tick k erases n/2^k bits and THE PER-TICK
    LANDAUER COST HALVES EVERY TICK".  If rendered duration is
    proportional to per-tick cost, t_step ~ 2^(-k): SHRINKING,
    exponent exactly -1.
  BOOK 2, THE LEDGER INCREMENTS (R248 block D): LEDGER(k) = log2 C(n,t)
    - log2(level size at k); its per-tick increments are NEAR-UNIFORM
    (max/min ~ 1.2-1.6).  If rendered duration is proportional to the
    ledger increment, t_step is approximately CONSTANT, exponent ~ 0.
    Book 2's own exponent is measured here from the smallest-universe
    run's level sizes (figures/src/cache/universe64.json, cell (64,4)).
  BOOK 1 INVERTED (pre-registered as a near-miss to WATCH FOR, not to
    claim): t_step ~ 1/(per-tick cost) = 2^(+k), exponent exactly +1.

PRE-REGISTERED OUTCOMES (section 4A, verbatim): "matches NEITHER book ->
a clean negative (the reconciliation needs an unbanked third book -- the
wall hardens); matches ONE book in shape -> the first map-fragment
candidate with substrate support".

FENCE (R240's, inherited).  EVERY physical number below is
CALIBRATION-GRADE: H0, Omega_m, Omega_Lambda and the resulting ages are
INPUTS taken from measurement, not model outputs.  An agreement or a
disagreement between an input and a banked in-model schedule kills or
supports a MAPPING; it neither confirms nor refutes the model, and no
number here may be quoted as a prediction.  The rendering gate does not
move.  Deterministic: no RNG, closed-form + fixed quadrature only.
"""

import json
import math
import os

from scipy.integrate import quad

OUT = []


def emit(s=""):
    print(s)
    OUT.append(s)


def rule(title):
    emit()
    emit("=" * 78)
    emit(title)
    emit("=" * 78)


# ---------------------------------------------------------------------------
# CALIBRATION INPUTS -- stated before any arithmetic
# ---------------------------------------------------------------------------
KM_PER_MPC = 3.0856775814913673e19      # exact IAU definition of the parsec
S_PER_GYR = 3.1557e16                   # Julian year 3.1557e7 s x 1e9

H0_BASE = 67.4      # km/s/Mpc  -- Planck-like, the round's primary calibration
H0_ALT = 73.0       # km/s/Mpc  -- the sensitivity row (local-distance-ladder)
OMEGA_M = 0.315
OMEGA_L = 0.685

LN2 = math.log(2.0)


def hubble_time_gyr(h0_kms_mpc):
    """1/H0 in Gyr."""
    return (KM_PER_MPC / h0_kms_mpc) / S_PER_GYR


def E(z):
    """H(z)/H0 for flat LCDM."""
    return math.sqrt(OMEGA_M * (1.0 + z) ** 3 + OMEGA_L)


def H_gyr_inv(z, h0):
    """H(z) in 1/Gyr."""
    return E(z) / hubble_time_gyr(h0)


def t_step_gyr(z, h0):
    """t_step = ln2 / H(z), in Gyr -- THE REQUIRED TICK DURATION."""
    return LN2 / H_gyr_inv(z, h0)


def age_gyr(z, h0):
    """tau(z) = integral_z^infinity dz' / [(1+z') H(z')], in Gyr."""
    tH = hubble_time_gyr(h0)
    # substitute z' = z + x/(1-x) to map [z, inf) -> [0,1); quad handles inf
    # directly and is used with a tight tolerance for determinism.
    val, _ = quad(lambda zp: 1.0 / ((1.0 + zp) * E(zp)), z, math.inf,
                  limit=400, epsabs=1e-13, epsrel=1e-13)
    return tH * val


def exponent_analytic(z):
    """d log2 t_step / dk, in closed form.

    t_step = ln2/H and a = 2^k, so d log2 t_step/dk = d ln t_step/d ln a
           = -d ln H/d ln a = (3/2) * Omega_m(1+z)^3 / (Omega_m(1+z)^3 + Omega_L).
    Note it is INDEPENDENT of H0 and of the k-anchor.
    """
    m = OMEGA_M * (1.0 + z) ** 3
    return 1.5 * m / (m + OMEGA_L)


# ---------------------------------------------------------------------------
rule("0. CALIBRATION INPUTS (stated first; all CALIBRATION-GRADE)")
emit(f"  flat LCDM  H(z) = H0 * sqrt(Omega_m (1+z)^3 + Omega_Lambda)")
emit(f"  H0 (primary)   = {H0_BASE} km/s/Mpc   ->  1/H0 = "
     f"{hubble_time_gyr(H0_BASE):.4f} Gyr")
emit(f"  H0 (sensitivity)= {H0_ALT} km/s/Mpc   ->  1/H0 = "
     f"{hubble_time_gyr(H0_ALT):.4f} Gyr")
emit(f"  Omega_m = {OMEGA_M}   Omega_Lambda = {OMEGA_L}   "
     f"(flat: sum = {OMEGA_M + OMEGA_L})")
emit(f"  ln 2 = {LN2:.6f}    1 Mpc = {KM_PER_MPC:.6e} km    "
     f"1 Gyr = {S_PER_GYR:.4e} s")
emit()
emit("  IN-MODEL INPUT (banked, dimensionless): ln a = k * ln 2, i.e. a(k) = 2^k,")
emit("  constant rate, no step duration in the model (R153/R165b; R259 block C).")
emit()
emit(f"  age today, tau(z=0), H0={H0_BASE}: {age_gyr(0.0, H0_BASE):.4f} Gyr"
     f"    [standard-cosmology consistency: ~13.8]")
emit(f"  age today, tau(z=0), H0={H0_ALT}: {age_gyr(0.0, H0_ALT):.4f} Gyr")

# hand-quadrature cross-check of the age integral (Simpson on a substituted
# variable), so the table does not rest on a single quadrature routine.
def age_simpson(z, h0, n=200001):
    """Same integral, Simpson's rule in u = 1/(1+z') on (0, 1/(1+z)]."""
    tH = hubble_time_gyr(h0)
    # dz'/( (1+z')E ) with u = 1/(1+z'):  du = -dz'/(1+z')^2, dz' = -du/u^2,
    # 1/(1+z') = u  =>  integrand dz'/((1+z')E) = du/(u E).
    ulo, uhi = 0.0, 1.0 / (1.0 + z)
    h = (uhi - ulo) / n
    tot = 0.0
    for i in range(n + 1):
        u = ulo + i * h
        if u == 0.0:
            f = 0.0  # u/ (u sqrt(Om/u^3)) -> u^{1/2}/sqrt(Om) -> 0
        else:
            zp = 1.0 / u - 1.0
            f = 1.0 / (u * E(zp))
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        tot += w * f
    return tH * tot * h / 3.0


a_quad = age_gyr(0.0, H0_BASE)
a_simp = age_simpson(0.0, H0_BASE)
emit(f"  quadrature cross-check at z=0: scipy.quad {a_quad:.6f} Gyr vs "
     f"Simpson {a_simp:.6f} Gyr  |diff| = {abs(a_quad - a_simp):.2e} Gyr")

# ---------------------------------------------------------------------------
rule("1. THE PACING LAW AND THE ANCHOR CONVENTION")
emit("  dk/d tau = H(tau)/ln 2      t_step(k) = d tau/dk = ln 2 / H")
emit("  k(tau) = (1/ln2) * int H d tau = log2 a(tau) + const = -log2(1+z) + const")
emit()
emit("  ANCHOR A (primary):  k = 0 at z = 1000 (deep matter era).")
emit("      k_A(z) = log2( (1+1000) / (1+z) )   ->  k_A(0) = log2(1001) = "
     f"{math.log2(1001.0):.4f}")
emit("  ANCHOR B (sensitivity):  k = 0 TODAY (z = 0).")
emit("      k_B(z) = -log2(1+z)                 ->  k_B(1000) = "
     f"{-math.log2(1001.0):.4f}")
emit("  THE TWO ANCHORS DIFFER BY THE ADDITIVE CONSTANT log2(1001) = "
     f"{math.log2(1001.0):.4f} ONLY.")
emit("  t_step is a function of z; re-anchoring TRANSLATES the k-axis and")
emit("  leaves d log2 t_step / dk -- the shape -- POINTWISE UNCHANGED.")
emit("  (Verified numerically in block 4.)")

Z_ANCHOR = 1000.0


def k_of_z(z, anchor="A"):
    if anchor == "A":
        return math.log2((1.0 + Z_ANCHOR) / (1.0 + z))
    return -math.log2(1.0 + z)


def z_of_k(k, anchor="A"):
    if anchor == "A":
        return (1.0 + Z_ANCHOR) / 2.0 ** k - 1.0
    return 2.0 ** (-k) - 1.0


# ---------------------------------------------------------------------------
rule("2. THE t_step TABLE -- INTEGER TICKS FROM z ~ 1000 TO NOW "
     f"(H0 = {H0_BASE})")
emit("  rows at integer k under ANCHOR A; a = 2^k / 1001 (a=1 today).")
emit()
emit(f"  {'k_A':>6} {'k_B':>8} {'z':>10} {'a':>9} {'tau [Gyr]':>12} "
     f"{'t_step [Gyr]':>13} {'d log2 t_step/dk':>18}")
emit("  " + "-" * 74)

K_MAX_PAST = math.log2(1001.0)
k_rows = [float(i) for i in range(0, int(math.floor(K_MAX_PAST)) + 1)]
k_rows.append(K_MAX_PAST)   # z = 0 exactly

table = []
for k in k_rows:
    z = z_of_k(k, "A")
    row = dict(k=k, kB=k_of_z(z, "B"), z=z, a=1.0 / (1.0 + z),
               tau=age_gyr(z, H0_BASE), ts=t_step_gyr(z, H0_BASE),
               ex=exponent_analytic(z))
    table.append(row)
    tag = "  <- today" if abs(z) < 1e-12 else ""
    emit(f"  {row['k']:6.3f} {row['kB']:8.3f} {row['z']:10.3f} "
         f"{row['a']:9.5f} {row['tau']:12.5f} {row['ts']:13.4f} "
         f"{row['ex']:18.4f}{tag}")

emit()
emit("  READING: t_step GROWS monotonically by a factor of "
     f"{table[-1]['ts'] / table[0]['ts']:.1f}x across the history "
     f"({table[0]['ts']:.4f} -> {table[-1]['ts']:.4f} Gyr).")

# future extrapolation, to exhibit the Lambda saturation
emit()
emit("  FUTURE EXTRAPOLATION (same LCDM, z < 0; shown only to exhibit the")
emit("  Lambda-era saturation t_step -> ln2/H_Lambda, NOT a measurement):")
H_LAM = math.sqrt(OMEGA_L) / hubble_time_gyr(H0_BASE)
emit(f"  {'k_A':>6} {'z':>10} {'a':>10} {'t_step [Gyr]':>13} "
     f"{'d log2 t_step/dk':>18}")
emit("  " + "-" * 62)
for k in [K_MAX_PAST + d for d in (1, 2, 3, 5, 8)]:
    z = z_of_k(k, "A")
    emit(f"  {k:6.3f} {z:10.5f} {1.0 / (1.0 + z):10.4f} "
         f"{t_step_gyr(z, H0_BASE):13.4f} {exponent_analytic(z):18.4f}")
emit(f"  asymptote: ln2/H_Lambda = ln2/(H0 sqrt(Omega_L)) = "
     f"{LN2 / H_LAM:.4f} Gyr, exponent -> 0")

# ---------------------------------------------------------------------------
rule("3. THE GROWTH EXPONENT PER ERA -- d log2 t_step / dk")
emit("  Two independent estimates per era: (i) a least-squares slope of")
emit("  log2 t_step against k over the era's table rows; (ii) the closed form")
emit("  (3/2) Omega_m(1+z)^3 / (Omega_m(1+z)^3 + Omega_L) at the era midpoint.")
emit()


def fit_slope(zs, h0):
    ks = [k_of_z(z, "A") for z in zs]
    ys = [math.log2(t_step_gyr(z, h0)) for z in zs]
    n = len(ks)
    mk = sum(ks) / n
    my = sum(ys) / n
    num = sum((a - mk) * (b - my) for a, b in zip(ks, ys))
    den = sum((a - mk) ** 2 for a in ks)
    return num / den


def zgrid(zhi, zlo, n=25):
    """n log-spaced (in 1+z) points from zhi down to zlo."""
    lhi, llo = math.log(1 + zhi), math.log(1 + zlo)
    return [math.exp(llo + (lhi - llo) * i / (n - 1)) - 1.0 for i in range(n)]


ERAS = [
    ("deep matter era      z = 1000 -> 100", 1000.0, 100.0),
    ("matter era           z = 100  -> 10", 100.0, 10.0),
    ("matter era, late     z = 10   -> 1", 10.0, 1.0),
    ("matter/Lambda cross  z = 1    -> 0.3", 1.0, 0.3),
    ("Lambda era           z = 0.3  -> 0", 0.3, 0.0),
]
emit(f"  {'era':<38} {'fit slope':>10} {'closed form (mid)':>19}")
emit("  " + "-" * 70)
era_slopes = {}
for name, zhi, zlo in ERAS:
    s = fit_slope(zgrid(zhi, zlo), H0_BASE)
    zmid = math.sqrt((1 + zhi) * (1 + zlo)) - 1.0
    era_slopes[name] = s
    emit(f"  {name:<38} {s:10.4f} {exponent_analytic(zmid):19.4f}")

emit()
emit("  POINTWISE closed form at the ends of the history:")
for z in (1000.0, 100.0, 10.0, 1.0, 0.5, 0.0):
    emit(f"    z = {z:8.1f}   d log2 t_step/dk = {exponent_analytic(z):.4f}")
emit(f"    z -> -1 (a -> inf)          -> 0.0000  (pure de Sitter, "
     f"t_step -> {LN2 / H_LAM:.4f} Gyr)")
emit()
emit("  SO THE REQUIRED PACING'S SHAPE IS: exponent = +3/2 in the matter era")
emit("  (exact limit: at z = 1000 it is "
     f"{exponent_analytic(1000.0):.6f}), falling monotonically through the")
emit(f"  Lambda transition to {exponent_analytic(0.0):.4f} TODAY and to 0 in the")
emit("  far future.  GROWS AS ~2^(3k/2), THEN SATURATES.  It is NOWHERE")
emit("  NEGATIVE, and it is nowhere zero within the observed history.")

# ---------------------------------------------------------------------------
rule("4. INVARIANCE OF THE SHAPE (anchor and H0)")
s_A = fit_slope(zgrid(1000.0, 10.0), H0_BASE)
ks_B = [k_of_z(z, "B") for z in zgrid(1000.0, 10.0)]
ys_B = [math.log2(t_step_gyr(z, H0_BASE)) for z in zgrid(1000.0, 10.0)]
nB = len(ks_B)
mkB, myB = sum(ks_B) / nB, sum(ys_B) / nB
s_B = (sum((a - mkB) * (b - myB) for a, b in zip(ks_B, ys_B))
       / sum((a - mkB) ** 2 for a in ks_B))
emit(f"  ANCHOR A slope (z 1000->10) = {s_A:.6f}")
emit(f"  ANCHOR B slope (z 1000->10) = {s_B:.6f}   "
     f"|difference| = {abs(s_A - s_B):.2e}")
emit("  -> the k-anchor is an additive constant; the SHAPE is anchor-free.")
emit()
s_h73 = fit_slope(zgrid(1000.0, 10.0), H0_ALT)
emit(f"  H0 = {H0_BASE} slope = {s_A:.6f}")
emit(f"  H0 = {H0_ALT} slope = {s_h73:.6f}   "
     f"|difference| = {abs(s_A - s_h73):.2e}")
emit("  -> H0 is an overall multiplicative constant on t_step; the SHAPE is")
emit("     H0-free.  H0 sets the AMPLITUDE only:")
emit(f"     t_step today = {t_step_gyr(0.0, H0_BASE):.4f} Gyr at H0={H0_BASE} "
     f"vs {t_step_gyr(0.0, H0_ALT):.4f} Gyr at H0={H0_ALT} "
     f"(ratio {t_step_gyr(0.0, H0_ALT) / t_step_gyr(0.0, H0_BASE):.4f} "
     f"= {H0_BASE}/{H0_ALT} = {H0_BASE / H0_ALT:.4f})")

# ---------------------------------------------------------------------------
rule("5. THE TWO BOOKS, THEIR OWN EXPONENTS (measured, not asserted)")

# BOOK 1 -- R228g's Landauer schedule.
emit("  BOOK 1, R228g's Landauer schedule: tick k erases n/2^k bits.")
for v in (4, 6, 8, 20):
    n = 2 ** v
    costs = [n // 2 ** (i + 1) for i in range(v)]     # v ticks, sum = n-1
    lg = [math.log2(c) for c in costs]
    kk = list(range(len(costs)))
    nn = len(kk)
    mk, my = sum(kk) / nn, sum(lg) / nn
    slope1 = (sum((a - mk) * (b - my) for a, b in zip(kk, lg))
              / sum((a - mk) ** 2 for a in kk))
    emit(f"    v={v:2d} n={n:8d} per-tick cost {costs[:5]}{'...' if v > 5 else ''}"
         f"  sum={sum(costs)}=n-1 ({sum(costs) == n - 1})  "
         f"d log2 cost/dk = {slope1:+.4f}")
BOOK1 = -1.0
emit(f"  BOOK 1 EXPONENT (exact, every v): {BOOK1:+.4f}   -- t_step ~ 2^(-k), SHRINKING")
emit(f"  BOOK 1 INVERTED (t_step ~ 1/cost): {-BOOK1:+.4f}  -- t_step ~ 2^(+k), GROWING")

# BOOK 2 -- R248's ledger increments, at the smallest-universe cell (64,4).
emit()
cache = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "figures", "src", "cache", "universe64.json")
with open(cache) as fh:
    uni = json.load(fh)
cell, levels = uni["cell"], uni["level_sizes"]
emit(f"  BOOK 2, R248's ledger increments, at the smallest-universe cell "
     f"{tuple(cell)}:")
emit(f"    level sizes (figures/src/cache/universe64.json): {levels}")
incs = [math.log2(levels[i] / levels[i + 1]) for i in range(len(levels) - 1)]
emit(f"    LEDGER increments (bits/tick): "
     f"{[round(x, 2) for x in incs]}")
emit(f"    banked read (brief): [3.63, 3.73, 3.55, 3.24, 2.81, 2.32]   MATCH="
     f"{all(abs(a - b) < 5e-3 for a, b in zip(incs, [3.63, 3.73, 3.55, 3.24, 2.81, 2.32]))}")
emit(f"    max/min = {max(incs) / min(incs):.3f}  (R248: 'NEAR-UNIFORM', "
     f"max/min ~1.2-1.6 at every cell)")
kk = list(range(len(incs)))
lg = [math.log2(x) for x in incs]
nn = len(kk)
mk, my = sum(kk) / nn, sum(lg) / nn
BOOK2 = (sum((a - mk) * (b - my) for a, b in zip(kk, lg))
         / sum((a - mk) ** 2 for a in kk))
emit(f"  BOOK 2 EXPONENT (fitted, cell {tuple(cell)}): {BOOK2:+.4f}  "
     f"-- t_step ~ FLAT (slightly shrinking)")

# The same fit at R248's other banked cells, for robustness.  Level sizes are
# R248's own (block A/D); the (32,6) row quotes R248's INCREMENTS directly
# because that round printed the increments, not the level sizes, for it.
emit("    same fit at R248's other banked cells (level sizes from R248 block D;")
emit("    the (32,6) row quotes R248's printed increments directly):")


def fit_incs(ii):
    k2 = list(range(len(ii)))
    l2 = [math.log2(x) for x in ii]
    m1, m2 = sum(k2) / len(k2), sum(l2) / len(l2)
    return (sum((a - m1) * (b - m2) for a, b in zip(k2, l2))
            / sum((a - m1) ** 2 for a in k2))


book2_all = [(f"{tuple(cell)}", incs, BOOK2)]
for lv, nm in [([70, 19, 5, 1], "(8,4)"), ([1820, 266, 35, 5, 1], "(16,4)"),
               ([8008, 784, 68, 7, 1], "(16,6)"),
               ([12870, 1107, 85, 9, 1], "(16,8)")]:
    ii = [math.log2(lv[j] / lv[j + 1]) for j in range(len(lv) - 1)]
    sl = fit_incs(ii)
    book2_all.append((nm, ii, sl))
    emit(f"      {nm:>10}  increments {[round(x, 3) for x in ii]}  "
         f"max/min {max(ii) / min(ii):.2f}  exponent {sl:+.4f}")
R248_32_6 = [4.455, 4.645, 4.298, 3.585, 2.807]      # R248 block D, verbatim
sl = fit_incs(R248_32_6)
book2_all.append(("(32,6)", R248_32_6, sl))
emit(f"      {'(32,6)':>10}  increments {R248_32_6}  "
     f"max/min {max(R248_32_6) / min(R248_32_6):.2f}  exponent {sl:+.4f}")
b2lo = min(s for _, _, s in book2_all)
b2hi = max(s for _, _, s in book2_all)
emit(f"  BOOK 2's EXPONENT ACROSS ALL SIX BANKED CELLS: [{b2lo:+.4f}, "
     f"{b2hi:+.4f}]  -- a narrow band about 0,")
emit(f"  |exponent| <= {max(abs(b2lo), abs(b2hi)):.4f} everywhere.  "
     "FLAT is the whole of book 2's shape;")
emit("  it has no era structure and no cell gives it a positive plateau.")

# ---------------------------------------------------------------------------
rule("6. THE SHAPE COMPARISON -- the round's deliverable")
req_matter = era_slopes["deep matter era      z = 1000 -> 100"]
req_today = exponent_analytic(0.0)
emit(f"  {'schedule':<44} {'d log2 t_step / dk':>20}")
emit("  " + "-" * 68)
emit(f"  {'REQUIRED pacing, matter era (z 1000->100)':<44} {req_matter:+20.4f}")
emit(f"  {'REQUIRED pacing, today (z = 0)':<44} {req_today:+20.4f}")
emit(f"  {'REQUIRED pacing, far future (a -> inf)':<44} {0.0:+20.4f}")
emit(f"  {'BOOK 1 -- Landauer halving (R228g)':<44} {BOOK1:+20.4f}")
emit(f"  {'BOOK 2 -- ledger increments (R248, (64,4))':<44} {BOOK2:+20.4f}")
emit(f"  {'BOOK 1 INVERTED -- t_step ~ 1/cost':<44} {-BOOK1:+20.4f}")
emit()
emit("  GAPS, in exponent units (required minus book), over the matter era")
emit("  where the required pacing is at its plateau of +3/2:")
emit(f"    vs BOOK 1        : {req_matter - BOOK1:+.4f}   "
     f"(SIGNS OPPOSITE: required GROWS, book 1 SHRINKS)")
emit(f"    vs BOOK 2        : {req_matter - BOOK2:+.4f}   "
     f"(book 2 is FLAT; required grows by 2^1.5 = "
     f"{2 ** 1.5:.3f}x per tick)")
emit(f"    vs BOOK 1 INVERTED: {req_matter + BOOK1:+.4f}   "
     f"(same SIGN; magnitude off by "
     f"{req_matter / (-BOOK1):.2f}x)")
emit()
emit("  AND THE SAME COMPARISON AS A PER-TICK FACTOR (multiplicative):")
emit(f"    required, matter era : x{2 ** req_matter:.4f} per tick")
emit(f"    required, today      : x{2 ** req_today:.4f} per tick")
emit(f"    BOOK 1               : x{2 ** BOOK1:.4f} per tick")
emit(f"    BOOK 2               : x{2 ** BOOK2:.4f} per tick")
emit(f"    BOOK 1 INVERTED      : x{2 ** (-BOOK1):.4f} per tick")
emit()
emit("  CUMULATIVE OVER THE OBSERVED HISTORY (k = 0 -> "
     f"{K_MAX_PAST:.3f}, i.e. z = 1000 -> 0):")
emit(f"    required   : t_step x{table[-1]['ts'] / table[0]['ts']:.4g} "
     f"({table[0]['ts']:.4f} -> {table[-1]['ts']:.4f} Gyr)")
emit(f"    BOOK 1     : t_step x{2 ** (BOOK1 * K_MAX_PAST):.4g}")
emit(f"    BOOK 2     : t_step x{2 ** (BOOK2 * K_MAX_PAST):.4g}")
emit(f"    BOOK 1 INV : t_step x{2 ** (-BOOK1 * K_MAX_PAST):.4g}")
emit("    -- required and BOOK 1 differ by a factor of "
     f"{(table[-1]['ts'] / table[0]['ts']) / 2 ** (BOOK1 * K_MAX_PAST):.4g} "
     "over the history;")
emit("    -- required and BOOK 2 differ by a factor of "
     f"{(table[-1]['ts'] / table[0]['ts']) / 2 ** (BOOK2 * K_MAX_PAST):.4g}.")

# ---------------------------------------------------------------------------
rule("7. R240 CONSISTENCY -- the machinery reproduces the banked 142x")
tau70 = LN2 * hubble_time_gyr(70.0)
emit(f"  at R240's H0 = 70.0: 1/H0 = {hubble_time_gyr(70.0):.3f} Gyr "
     f"(banked 13.969), tau_step = ln2/H0 = {tau70:.4f} Gyr (banked 9.6824)")
emit(f"  202 folds x tau_step = {202 * tau70:.1f} Gyr (banked 1955.8) vs 13.8 "
     f"-> ratio {202 * tau70 / 13.8:.1f} (banked 141.7)")
emit(f"  doublings from H0 over the measured age = {13.8 / tau70:.3f} "
     f"(banked 1.425) vs 202 from the history")
emit(f"  same at THIS round's H0 = {H0_BASE}: tau_step = "
     f"{LN2 * hubble_time_gyr(H0_BASE):.4f} Gyr, ratio "
     f"{202 * LN2 * hubble_time_gyr(H0_BASE) / age_gyr(0.0, H0_BASE):.1f}")
emit(f"  same at the sensitivity H0 = {H0_ALT}:  tau_step = "
     f"{LN2 * hubble_time_gyr(H0_ALT):.4f} Gyr, ratio "
     f"{202 * LN2 * hubble_time_gyr(H0_ALT) / age_gyr(0.0, H0_ALT):.1f}")
emit("  -> the constant-t_step mapping is dead at both calibrations; this")
emit("     round replaces the constant by the DERIVED t_step(k) above.")

# ---------------------------------------------------------------------------
rule("8. VERDICT (pre-registered categories only)")
TOL = 0.25   # exponent units; a shape 'match' must land within this of a book
match1 = abs(req_matter - BOOK1) <= TOL
match2 = abs(req_matter - BOOK2) <= TOL
match1i = abs(req_matter + BOOK1) <= TOL
emit(f"  match tolerance on the exponent: +/- {TOL} (declared before the test)")
emit(f"    required matter-era exponent {req_matter:+.4f}")
emit(f"    BOOK 1  {BOOK1:+.4f}  -> match: {match1}")
emit(f"    BOOK 2  {BOOK2:+.4f}  -> match: {match2}")
emit(f"      (robustness: book 2's MOST FAVOURABLE cell, exponent {b2hi:+.4f},")
emit(f"       is still {req_matter - b2hi:.4f} exponent units short -> match: "
     f"{abs(req_matter - b2hi) <= TOL})")
emit(f"    BOOK 1 INVERTED {-BOOK1:+.4f} -> match: {match1i}")
emit()
nmatch = sum([match1, match2])
if nmatch == 0:
    verdict = ("MATCHES NEITHER BOOK -> CLEAN NEGATIVE.  The required pacing "
               "GROWS as ~2^(3k/2) through the matter era and then saturates "
               "to a constant in the Lambda era; BOOK 1 SHRINKS as 2^(-k); "
               "BOOK 2 is FLAT.  No banked schedule has the required shape, "
               "so the reconciliation needs an UNBANKED THIRD BOOK -- the "
               "wall hardens.")
elif nmatch == 1:
    verdict = ("MATCHES ONE BOOK IN SHAPE -> first map-fragment candidate "
               "with substrate support (still calibration-grade).")
else:
    verdict = ("MATCHES BOTH BOOKS -- the test does not discriminate; the "
               "tolerance is too loose to be informative.")
emit("  VERDICT: " + verdict)
emit()
emit("  NEAR-MISS OBSERVATIONS, REPORTED AS NUMBERS FACTS ONLY (no claim):")
emit(f"   (i) THE INVERTED BOOK.  t_step ~ 1/(per-tick Landauer cost) = 2^(+k) "
     f"has exponent {-BOOK1:+.4f}: it is the ONLY one of the three candidate")
emit(f"       shapes whose SIGN agrees with the required pacing.  It is still")
emit(f"       {abs(req_matter + BOOK1):.4f} exponent units short of the required "
     f"{req_matter:+.4f}")
emit(f"       (per-tick factor 2.000 vs {2 ** req_matter:.3f}); over the "
     f"{K_MAX_PAST:.2f} ticks of the observed")
emit(f"       history that compounds to a factor "
     f"{(table[-1]['ts'] / table[0]['ts']) / 2 ** (-BOOK1 * K_MAX_PAST):.1f}. "
     f"NOT a match at the declared tolerance;")
emit("       recorded because the sign agreement is a fact of the numbers.")
emit(f"  (ii) THE LAMBDA TAIL.  The required exponent falls to "
     f"{req_today:.4f} today and")
emit(f"       to 0 in the far future, where BOOK 2's {BOOK2:+.4f} is within "
     f"{abs(BOOK2):.4f}.")
emit("       So BOOK 2's flat shape agrees with the required pacing's")
emit("       ASYMPTOTE but not with the history: the required exponent is")
emit(f"       above BOOK 2 by {req_matter - BOOK2:+.4f} for all z >~ 1 "
     f"(z=1: {exponent_analytic(1.0) - BOOK2:+.4f};")
emit(f"       z=0: {req_today - BOOK2:+.4f}).  A schedule that is flat "
     "everywhere cannot")
emit("       reproduce a 3/2 plateau, so the tail agreement is not a match.")
emit(" (iii) NO BANKED BOOK CARRIES THE EXPONENT +3/2, nor a schedule that "
      "turns")
emit("       over from +3/2 to 0.  The turnover itself (matter -> Lambda) is a")
emit("       SECOND shape requirement neither book has: both books are single")
emit("       exponents with no era structure.")

# ---------------------------------------------------------------------------
rule("FENCE (R240's, inherited) -- read before quoting any number above")
emit("  * H0, Omega_m, Omega_Lambda, and every age/duration derived from them")
emit("    are CALIBRATION INPUTS taken from measurement.  They are NOT model")
emit("    outputs and NOTHING above is a prediction.")
emit("  * t_step(k) is the pacing that WOULD BE REQUIRED to reconcile the")
emit("    substrate's ln-2-per-tick expansion with a measured H(z).  Its")
emit("    disagreement with the banked schedules kills a MAPPING, not a model.")
emit("  * The rendering gate does not move: the map is still not supplied.")
emit("  * BIT-GAIN 0.0000 -- a derived pacing curve and a shape mismatch.")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "pacing_diagnostic_out.txt"), "w") as fh:
    fh.write("\n".join(OUT) + "\n")
