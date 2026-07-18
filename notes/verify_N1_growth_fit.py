#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify_N1_growth_fit.py  --  Fit the ambient-n growth law of the live-atom
count N_1(n) and decide whether ambient-n S-census pricing can be
base-level-uniform (deployable) or dies exponentially at n = 2^21.

CONTEXT (notes/DIRECTION.md North star, notes/s_census_pricing.md).
The almost-all-f pricing reduces E_f[T] ~ N_1 * (p-1)/p^2, where N_1 is the
p-independent count of live-atom config templates ("live pairs" (q0,q1) at
the rate-half E-lemma atom, agr^(2)=m/2-1, s_0=4). The pricing is negligible
iff N_1 << |F|. So the deployability question is: how does N_1 grow with the
domain size n?

DATA (exact where marked; Monte-Carlo estimate at n=64):
  n=16  N_1 = 96      EXACT   (s_census_pricing.md Sec.15/20: 12 antipodal
                               blocks of 4; strata 64 [3-sing] + 32 [pair+sing])
  n=32  N_1 = 6528    EXACT   (Sec.24 N_{1,4}=C:1920 + A4:2304 + B4:2304;
                               frozen for tested p>641, Sec.25/31; the three
                               10-bit exceptions {353,449,641} add a residual
                               A-live2 stratum that vanishes at crypto p)
  n=64  N_1 ~ 2.3e7   ESTIMATE (Sec.33 omit-mate seed: ~3.5e7 at p=193,
                               ~1.5e7 at p=769; central geometric mean ~2.3e7;
                               pre-seed raw ~1.1e9 at Sec.32 is an overcount)

N_cfg (ambient config space, for context):
  C(n/2, agr^(2)) * C(n/2-agr^(2), s_0) * 2^{s_0}, agr^(2)=n/4-1, s_0=4.

HYPOTHESES UNDER TEST:
  H_exp  : log2 N_1 = a*n + b      (exponential in the domain size)
  H_poly : log2 N_1 = d*log2 n + c (polynomial N_1 = C * n^d)

DECISION RULE (leave-one-out on the two EXACT points):
  Fit each model on {n=16, n=32} only, predict n=64, compare to the observed
  estimate. The model whose prediction matches n=64 (within the estimate's
  factor-~2 band) is selected. Then extrapolate the selected model to the
  deployed n = 2^21 and compare log2 N_1 against field thresholds
  {128, 186 (KoalaBear sextic |F|), 256 (challenge max |F|)}.

VERDICT LOGIC:
  H_exp selected AND extrapolated log2 N_1(2^21) >> 256
     => ambient-n pricing is VACUOUS at deployed scale; the per-fold /
        descent route (base-level-uniform S-budget) is mandatory (M2 route),
        or pivot to the reserve cap.
  H_poly selected AND log2 N_1(2^21) < 186
     => ambient-n pricing could survive; keep the ambient lift.

CAVEAT (stated, not hidden): this sequence is at the FIXED toy atom shape
s_0 = 4. The deployed certificate additionally scales the E-lemma floor to
s_0 = g+2 ~ 67473 (s_census_pricing.md Sec.6); this probe measures growth in
n at fixed atom only. It is the direct test of ambient-n *base-level*
uniformity, not a deployed-row certificate.
"""

from math import comb, log2, isclose


# ----------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------

# (n, N_1, is_exact)
DATA = [
    (16, 96,        True),
    (32, 6528,      True),
    (64, 2.3e7,     False),   # central estimate; sensitivity band below
]

# n=64 sensitivity band (Sec.32/33): low seed, central, high seed, raw pre-seed
N1_64_BAND = {
    "seed-low  (p=769)": 1.5e7,
    "seed-cent (gm)   ": 2.3e7,
    "seed-high (p=193)": 3.5e7,
    "raw pre-seed     ": 1.1e9,
}

N_DEPLOYED = 2 ** 21
FIELD_THRESHOLDS = {
    "budget exp 2^128":       128,
    "KoalaBear |F| ~ 2^186":  186,
    "challenge max 2^256":    256,
}


def n_cfg(n):
    """Ambient config-space size at the rate-half s_0=4 atom."""
    h = n // 2                  # mu_{n/2}
    agr2 = n // 4 - 1           # |E| = agr^(2)
    s0 = 4
    rest = h - agr2
    return comb(h, agr2) * comb(rest, s0) * (2 ** s0)


# ----------------------------------------------------------------------
# Least squares (closed form, no numpy dependency)
# ----------------------------------------------------------------------

def linfit(xs, ys):
    """Ordinary least squares y = m*x + b. Returns (m, b, R2)."""
    k = len(xs)
    mx = sum(xs) / k
    my = sum(ys) / k
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    m = sxy / sxx
    b = my - m * mx
    # R^2
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (m * x + b)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
    return m, b, r2


def fit_exp(pts):
    xs = [n for (n, _) in pts]
    ys = [log2(N) for (_, N) in pts]
    return linfit(xs, ys)          # log2 N = a*n + b


def fit_poly(pts):
    xs = [log2(n) for (n, _) in pts]
    ys = [log2(N) for (_, N) in pts]
    return linfit(xs, ys)          # log2 N = d*log2(n) + c


def pred_exp(fit, n):
    a, b, _ = fit
    return a * n + b               # log2 N_1


def pred_poly(fit, n):
    d, c, _ = fit
    return d * log2(n) + c         # log2 N_1


# ----------------------------------------------------------------------
# Report
# ----------------------------------------------------------------------

def main():
    print("=" * 70)
    print("N_1(n) growth fit  --  ambient-n live-atom count")
    print("=" * 70)

    print("\nData (rate-half s_0=4 atom):")
    print(f"  {'n':>6} {'N_1':>14} {'log2 N_1':>10} {'N_cfg':>16} "
          f"{'N_1/N_cfg':>12}  src")
    for n, N1, exact in DATA:
        nc = n_cfg(n)
        print(f"  {n:>6} {N1:>14.4g} {log2(N1):>10.3f} {nc:>16.4g} "
              f"{N1/nc:>12.3g}  {'exact' if exact else 'estimate'}")

    # --- leave-one-out on the two EXACT points ---
    exact_pts = [(n, N1) for (n, N1, ex) in DATA if ex]        # n=16, 32
    obs64 = next(N1 for (n, N1, _) in DATA if n == 64)

    e2 = fit_exp(exact_pts)
    p2 = fit_poly(exact_pts)

    print("\nLeave-one-out: fit on {16,32}, predict n=64")
    print(f"  H_exp : log2 N_1 = {e2[0]:.4f}*n + {e2[1]:.4f}")
    print(f"  H_poly: log2 N_1 = {p2[0]:.4f}*log2(n) + {p2[1]:.4f}   "
          f"(=> N_1 ~ n^{p2[0]:.2f})")
    pe64 = 2 ** pred_exp(e2, 64)
    pp64 = 2 ** pred_poly(p2, 64)
    print(f"\n  observed  N_1(64) ~ {obs64:.3g}   (log2 {log2(obs64):.2f})")
    print(f"  H_exp  predicts    {pe64:.3g}   (log2 {log2(pe64):.2f})  "
          f"ratio pred/obs = {pe64/obs64:.2f}")
    print(f"  H_poly predicts    {pp64:.3g}   (log2 {log2(pp64):.2f})  "
          f"ratio pred/obs = {pp64/obs64:.2f}")

    exp_ok = 0.5 <= pe64 / obs64 <= 2.0
    poly_ok = 0.5 <= pp64 / obs64 <= 2.0
    print(f"\n  H_exp within factor 2 of n=64 : {exp_ok}")
    print(f"  H_poly within factor 2 of n=64: {poly_ok}")
    selected = "H_exp" if (exp_ok and not poly_ok) else \
               "H_poly" if (poly_ok and not exp_ok) else "AMBIGUOUS"
    print(f"  -> selected model: {selected}")

    # --- full 3-point fit (for extrapolation) ---
    all_pts = [(n, N1) for (n, N1, _) in DATA]
    e3 = fit_exp(all_pts)
    p3 = fit_poly(all_pts)
    print("\nFull 3-point fits (for extrapolation):")
    print(f"  H_exp : log2 N_1 = {e3[0]:.4f}*n + {e3[1]:.4f}   R2={e3[2]:.5f}")
    print(f"  H_poly: N_1 ~ n^{p3[0]:.3f}                       R2={p3[2]:.5f}")

    # --- extrapolate to deployed n ---
    print(f"\nExtrapolate to deployed n = 2^21 = {N_DEPLOYED}:")
    le = pred_exp(e3, N_DEPLOYED)
    lp = pred_poly(p3, N_DEPLOYED)
    print(f"  H_exp  : log2 N_1(2^21) = {le:.4g}")
    print(f"  H_poly : log2 N_1(2^21) = {lp:.4g}")
    print("  field thresholds (need log2 N_1 < threshold to stay non-vacuous):")
    for name, thr in FIELD_THRESHOLDS.items():
        print(f"    {name:<24} exp:{'DEAD' if le>thr else 'alive':>5}  "
              f"poly:{'DEAD' if lp>thr else 'alive':>5}")

    # --- sensitivity: does the verdict flip across the n=64 band? ---
    print("\nSensitivity of the exponential extrapolation over the n=64 band:")
    print(f"  {'n=64 source':<20} {'log2 slope a':>14} "
          f"{'log2 N_1(2^21)':>16} {'vs 2^256':>10}")
    for src, val in N1_64_BAND.items():
        pts = [(16, 96), (32, 6528), (64, val)]
        f = fit_exp(pts)
        L = pred_exp(f, N_DEPLOYED)
        print(f"  {src:<20} {f[0]:>14.4f} {L:>16.4g} "
              f"{'DEAD' if L > 256 else 'alive':>10}")

    # --- verdict ---
    print("\n" + "=" * 70)
    dead = le > 256
    print("VERDICT")
    print("=" * 70)
    if selected == "H_exp" and dead:
        print("  EXPONENTIAL, ambient route DEAD.")
        print("  * n=64 decisively favors H_exp: the degree-%.1f polynomial"
              % p2[0])
        print("    forced through {16,32} UNDERSHOOTS n=64 by %.0fx; the"
              % (obs64 / pp64))
        print("    exponential prediction matches within %.2fx." % (pe64/obs64))
        print("  * log2 N_1(2^21) ~ %.3g >> 256, so N_1 >> |F| for every"
              % le)
        print("    field in the challenge range: E_f[T] ~ N_1/|F| is vacuous.")
        print("  * Verdict robust across the full n=64 estimate band above")
        print("    (every source stays DEAD vs 2^256).")
        print("  ACTION: ambient-n pricing cannot be base-level-uniform.")
        print("    Price at the FOLD (per-interleaving S-budget, uniform in")
        print("    base level) or pivot to the reserve cap (M2 / Paper A/D).")
    elif selected == "H_poly" and not dead:
        print("  POLYNOMIAL, ambient route may survive -- keep the lift.")
    else:
        print(f"  model={selected}, exp-dead={dead}: inspect the table above.")

    print("\nCAVEAT: fixed toy atom s_0=4. Deployed s_0=g+2~67473 scales too")
    print("(s_census_pricing.md Sec.6); this probes ambient-n base-level")
    print("uniformity, not a deployed-row certificate.")


if __name__ == "__main__":
    main()
