"""Is the per-level tower constant C <= 1 tenable?  A distributional measurement.

THE STAKE.  Proxigap/TowerInduction.lean proves `tower_excess_affine_log`: if the
per-level rate satisfies C <= 1, the accumulated excess is only B + A*log2(s) --
logarithmic, far inside budget.  If C must exceed 1 we fall back to
`tower_excess_affine`'s geometric sum C^v and the conclusion weakens badly.

THE STATISTIC (notes/tower_induction_lemma.md Sec 4, Sec 8):

    ENH2(p,s) := excess_v(p,s) * p / ( 64 * [ excess_1(p, s/2) + E_C(s/2) ] )

the two-channel form (excess channel + characteristic-zero channel), which has no
infinities because E_C > 0 always.

DISCIPLINE, all of it hard-won in this project:

  * MATCHED p-window.  The same [lo*s^2, hi*s^2] at every level.  The first wide
    run used widths 24/16/8/3 * s^2 per level, which made the cross-s comparison
    meaningless and had to be withdrawn (Sec 8.2).  Here every level sees the
    identical range of p/s^2, and when a level has more primes than the budget
    allows the sample is STRIDED across the whole band, never truncated to its
    low end -- truncation would silently un-match the window.

  * TWO matched bands.  [0.5, 2] s^2 is the prize band but contains only ~22
    primes at s=64, which cannot support a uniform claim.  [0.5, 8] s^2 is also
    matched, holds 100-300 primes per level, and is reported alongside so the
    band-widening effect is visible rather than assumed away.

  * QUANTILES, not the max alone.  median/q75/q90/q99/mean, plus the fraction
    with ENH2 <= 1 and the fraction with excess_v = 0 (where ENH2 is trivially 0
    and the statistic says nothing).

  * RUNNING MAX vs sample size, in RANDOM order (seeded).  In this project a
    heavy-tailed max has repeatedly plateaued and then jumped -- at s=64 the
    running max sat at 1.54 through n=20 and hit 10.25 on the last two primes.
    A plateau is NOT evidence of a ceiling.  Random order is used rather than
    ascending p so that the running max measures sampling depth and not a slow
    drift in p/s^2 across the band.
"""

import random

import numpy as np

from experiments.targetE_growth import excess_and_types
from experiments.targetEprime_decomposition import E_first, primes_mod
from experiments.tower_lifting_enhancement import char0_E

RUNPTS = [1, 2, 5, 10, 20, 40, 80, 160, 320]


def band_primes(s, lo, hi, cap):
    """All primes = 1 mod s in the matched band, strided down to `cap` if needed.

    Striding (not truncating) is what keeps the window matched: the retained
    sample still spans the full [lo, hi] * s^2 range at every level.
    """
    ps = primes_mod(s, int(lo * s * s), int(hi * s * s))
    if cap is not None and len(ps) > cap:
        step = len(ps) / cap
        ps = [ps[int(i * step)] for i in range(cap)]
    return ps


def measure(s, lo, hi, cap):
    half = s // 2
    EC = char0_E(half)
    ps = band_primes(s, lo, hi, cap)
    vals, nzero = [], 0
    for p in ps:
        ev, _ = excess_and_types(p, s)
        if ev == 0:
            nzero += 1
        e1 = max(0, E_first(p, half) - EC)
        vals.append(ev * p / (64.0 * (e1 + EC)))
    return np.array(vals), nzero, ps


HDR = (f"{'s':>5}{'#p':>6}{'exc=0':>7}{'<=1':>7}{'median':>9}{'q75':>9}"
       f"{'q90':>9}{'q99':>9}{'mean':>9}{'max':>9}{'med|>0':>9}{'q90|>0':>9}")


def row(label, v):
    if len(v) == 0:
        print(f"{label:>5}{0:>6}")
        return
    nz = v[v > 0]
    med_nz = f"{np.median(nz):.3f}" if len(nz) else "-"
    q90_nz = f"{np.quantile(nz, 0.90):.3f}" if len(nz) else "-"
    print(f"{label:>5}{len(v):>6}{float(np.mean(v == 0)):>7.2f}"
          f"{float(np.mean(v <= 1.0)):>7.2f}"
          f"{np.median(v):>9.3f}{np.quantile(v,0.75):>9.3f}"
          f"{np.quantile(v,0.90):>9.3f}{np.quantile(v,0.99):>9.3f}"
          f"{v.mean():>9.3f}{v.max():>9.3f}{med_nz:>9}{q90_nz:>9}", flush=True)


def report(tag, lo, hi, levels, slices=()):
    print(f"\n=== matched band p in [{lo}, {hi}] * s^2   ({tag}) ===")
    print("  'exc=0' = fraction with excess_v = 0, where ENH2 is trivially 0 and the")
    print("  statistic is uninformative;  '|>0' columns condition that fraction away.")
    print(HDR)
    store = {}
    for s, cap in levels:
        v, nzero, ps = measure(s, lo, hi, cap)
        store[s] = (v, np.array(ps, dtype=float) / (s * s))
        row(str(s), v)

    if slices:
        for a, b in slices:
            print(f"\n  -- restricted to p/s^2 in [{a}, {b}) --")
            print(HDR)
            for s, (v, r) in store.items():
                row(str(s), v[(r >= a) & (r < b)])

    print("\n  running max vs sample size, random order (a plateau is NOT a ceiling):")
    for s, (v, _) in store.items():
        rnd = list(v)
        random.Random(20260719 + s).shuffle(rnd)
        m, rm = 0.0, []
        for x in rnd:
            m = max(m, x)
            rm.append(m)
        cells = ", ".join(f"n={k}:{rm[k-1]:.2f}" for k in RUNPTS if k <= len(rm))
        print(f"    s={s:>4}: {cells}, n={len(rm)}:{rm[-1]:.2f}")
    return store


def tail_channels(levels, lo=0.5, hi=2.0, top=6):
    """Which channel carries the tail?

    ENH2 <= 1 lumps both channels with coefficient 1.  But tower_excess_affine
    reads  E(v+1) <= C*E(v) + A, so the char-0 channel is legitimately part of
    the INHOMOGENEOUS term A, and may carry a constant K > 1 without touching C.
    If the ENH2 tail sits on primes with excess_1 = 0, then C <= 1 survives and
    only A needs enlarging -- a materially weaker ask.  So: for the worst primes,
    print excess_1 and the two ratios separately.

        Cexc := excess_v * p / (64 * excess_1)     [homogeneous coefficient]
        K    := excess_v * p / (64 * E_C)          [inhomogeneous multiplier]
    """
    print("\n=== which channel carries the tail?  (prize band, worst primes) ===")
    print("  Cexc = ev*p/(64*excess_1)  [the C the induction needs]")
    print("  K    = ev*p/(64*E_C)       [absorbed by the affine term A]")
    for s in levels:
        half = s // 2
        EC = char0_E(half)
        rows = []
        for p in band_primes(s, lo, hi, None):
            ev, _ = excess_and_types(p, s)
            e1 = max(0, E_first(p, half) - EC)
            rows.append((ev * p / (64.0 * (e1 + EC)), p, ev, e1))
        rows.sort(reverse=True)
        nz1 = sum(1 for _, _, ev, e1 in rows if ev > 0 and e1 == 0)
        print(f"\n  s={s}  E_C({half})={EC}   primes with excess_v>0 but excess_1=0: "
              f"{nz1}/{sum(1 for r in rows if r[2] > 0)}")
        print(f"    {'p':>8}{'p/s^2':>7}{'excess_v':>10}{'excess_1':>11}"
              f"{'ENH2':>8}{'Cexc':>9}{'K':>8}")
        for enh2, p, ev, e1 in rows[:top]:
            cexc = f"{ev*p/(64.0*e1):.2f}" if e1 > 0 else "inf"
            print(f"    {p:>8}{p/(s*s):>7.2f}{ev:>10}{e1:>11}"
                  f"{enh2:>8.2f}{cexc:>9}{ev*p/(64.0*EC):>8.2f}", flush=True)


if __name__ == "__main__":
    print("ENH2 = excess_v * p / (64 * [excess_1(s/2) + E_C(s/2)])")
    print("C <= 1 is the hypothesis of tower_excess_affine_log (logarithmic accumulation).")

    report("wide", 0.5, 16.0,
           [(16, None), (32, None), (64, None), (128, 140), (256, 60)],
           slices=[(0.5, 2.0), (2.0, 4.0), (4.0, 8.0), (8.0, 16.0)])
    report("prize band, every prime", 0.5, 2.0,
           [(16, None), (32, None), (64, None), (128, None), (256, 60)])
    tail_channels([32, 64, 128, 256])
