"""The product-over-levels form: does the tower product stay bounded?

tower_induction_lemma.md Sec 8.4 proposed replacing the uniform bound ENH2 <= C
(not supported: max 10.25 at s=64, and no max is established) by a bound on the
PRODUCT down the tower, on the grounds that levels look largely independent.

That proposal has an assumption inside it, and the assumption is testable.  For a
FIXED prime p and the tower s, s/2, s/4, ... (all available at once, since
s | p-1 implies s/2 | p-1):

  (1) PRODUCT.  Compute ENH2(p, s_v) at each level and take the product.  The
      induction needs this to stay small, since it is exactly what compounds.

  (2) INDEPENDENCE.  Correlate ENH2 across consecutive levels for the same p.
      - near zero correlation  -> the product concentrates, Sec 8.4's shape works;
      - strong POSITIVE correlation -> a bad prime is bad at every level, the
        product blows up multiplicatively, and Sec 8.4 fails for the same reason
        the uniform form did.

  The evidence to date is contradictory, which is why this needs measuring rather
  than assuming: targetEprime.md Sec 7.2 found the spike prime 7937 anomalous at
  BOTH level 6 and level 5 (r1 = 3.04 and 3.29 -- positive correlation), while
  findings Sec 13.1 found only 8.8% of the lower level's excess is inherited
  (independence).  Those are different quantities; this measures the one that
  matters for the product.

Note the regime change is deliberate here: p is fixed while s halves, so lower
levels sit at larger p/s^2 -- by the two-component law, in the algebraic regime.
"""

import numpy as np

from experiments.targetE_growth import excess_and_types
from experiments.targetEprime_decomposition import E_first, primes_mod

_EC = {}


def EC(s):
    if s not in _EC:
        _EC[s] = min(E_first(q, s) for q in primes_mod(s, 60 * s * s, 400 * s * s, cap=5))
    return _EC[s]


def enh2(p, s):
    """ENH2 at level s for prime p (requires s | p-1)."""
    half = s // 2
    ev, _ = excess_and_types(p, s)
    e1 = max(0, E_first(p, half) - EC(half))
    return ev * p / (64.0 * (e1 + EC(half)))


if __name__ == "__main__":
    for top, levels, cap in [(64, [64, 32, 16], 24), (128, [128, 64, 32], 18)]:
        ps = primes_mod(top, int(0.5 * top * top), int(2.0 * top * top))[:cap]
        rows = []
        for p in ps:
            rows.append([enh2(p, s) for s in levels])
        M = np.array(rows)
        prod = M.prod(axis=1)
        print(f"=== tower top s={top}, levels {levels}, {len(ps)} primes ===")
        for i, s in enumerate(levels):
            c = M[:, i]
            print(f"    ENH2 at s={s:>4}: mean={c.mean():>7.3f}  q90={np.quantile(c,0.9):>7.3f}"
                  f"  max={c.max():>8.3f}  zeros={int((c == 0).sum())}")
        print(f"    PRODUCT        : mean={prod.mean():>7.3f}  q90={np.quantile(prod,0.9):>7.3f}"
              f"  max={prod.max():>8.3f}  zeros={int((prod == 0).sum())}")
        # correlations between consecutive levels (on log1p to tame the tail)
        L = np.log1p(M)
        for i in range(len(levels) - 1):
            a, b = L[:, i], L[:, i + 1]
            if a.std() > 0 and b.std() > 0:
                r = float(np.corrcoef(a, b)[0, 1])
                print(f"    corr(log1p) s={levels[i]} vs s={levels[i+1]}: r = {r:+.3f}")
        # running max of the product -- plateau discipline
        rm, m = [], 0.0
        for x in prod:
            m = max(m, x)
            rm.append(m)
        pts = [1, 5, 10, 15, len(prod)]
        print("    running max of product: " +
              ", ".join(f"n={k}:{rm[min(k,len(rm))-1]:.2f}" for k in pts if k <= len(rm)))
        print(flush=True)
