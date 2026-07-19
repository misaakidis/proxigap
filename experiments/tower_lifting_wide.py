"""Tower induction, wide sampling: does the corrected two-channel bound hold?

tower_induction_lemma.md Sec 4 corrected the lemma to two channels:

    excess_v  <=  C * (64/p) * excess_1(s/2)   +   (64/p) * E_C(s/2)

Lumping them gives a single statistic with no infinities (E_C > 0 always):

    ENH2(p,s) := excess_v(p,s) * p / ( 64 * [ excess_1(p,s/2) + E_C(s/2) ] )

ENH2 <= C uniformly in p and s IS the induction step.  ENH2 = 1 means the total
lifting rate equals its expectation.

WHY WIDE SAMPLING.  tower_induction_lemma.md Sec 7 flagged that the s=32 row rested
on 4 usable primes and the max column on 12-22.  A uniform claim cannot rest on
that, and this session's own lesson (findings Sec 9.4(i)) is that a heavy-tailed
max plateaus between jumps.  So: many more primes, wider p-windows, and the
running max reported against sample size so a plateau cannot be mistaken for a
ceiling.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types
from experiments.targetEprime_decomposition import E_first, primes_mod
from experiments.tower_lifting_enhancement import char0_E


def run(s, nprimes, hi_mult):
    half = s // 2
    EC = char0_E(half)
    ps = primes_mod(s, int(0.5 * s * s), int(hi_mult * s * s))[:nprimes]
    vals, nz = [], 0
    for p in ps:
        ev, _ = excess_and_types(p, s)
        if ev == 0:
            nz += 1
        e1 = max(0, E_first(p, half) - EC)
        vals.append(ev * p / (64.0 * (e1 + EC)))
    return np.array(vals), nz, len(ps)


if __name__ == "__main__":
    print("ENH2 = excess_v * p / (64 * [excess_1(lower) + E_C(lower)])   -- no infinities")
    print(f"{'s':>5}{'#p':>5}{'zero':>6}{'median':>9}{'q75':>8}{'q90':>8}"
          f"{'q99':>8}{'max':>8}{'mean':>8}")
    store = {}
    for s, n, hi in [(16, 120, 24.0), (32, 100, 16.0), (64, 60, 8.0), (128, 25, 3.0)]:
        v, nz, npr = run(s, n, hi)
        store[s] = v
        print(f"{s:>5}{npr:>5}{nz:>6}{np.median(v):>9.3f}{np.quantile(v,0.75):>8.3f}"
              f"{np.quantile(v,0.90):>8.3f}{np.quantile(v,0.99):>8.3f}"
              f"{v.max():>8.3f}{v.mean():>8.3f}", flush=True)

    print("\n  running max vs sample size (a plateau is NOT a ceiling -- findings 9.4):")
    for s, v in store.items():
        run_max, m = [], 0.0
        for x in v:
            m = max(m, x)
            run_max.append(m)
        pts = [1, 2, 5, 10, 20, 40, len(v)]
        cells = ", ".join(f"n={k}:{run_max[min(k, len(run_max)) - 1]:.2f}"
                          for k in pts if k <= len(run_max))
        print(f"    s={s:>4}: {cells}")
