"""Calibrate rigidity inputs of Lemma A.5.3.8.

(1) sigma_min of the Bass log-lattice M = (log|eta_a|_w) vs s
    -- empirically ~0.89-0.98, essentially constant (no Siegel zeros for
    2-power conductors: real characters have conductor <= 8).
(2) Weight-4 Myerson/Barber check: min |alpha|_w over non-forced weight-4
    tuples and embeddings should equal f(4,s) = 4 sin^2(pi/s)
    = 4 pi^2 / s^2 (1+O(1/s^2))  [FACT-L: Myerson Monthly 1986;
    Barber arXiv:2104.15057 Prop. 3(c)] — calibration, not a conjecture.

Usage: python3 verify_rigidity.py  (defaults s = 16..256)
"""
import numpy as np
from itertools import combinations_with_replacement


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def calibrate(s, samples=300000):
    places = np.arange(1, s // 2, 2)

    def f(x):
        return np.log(np.abs(2 * np.sin(np.pi * ((x * places) % s) / s)))

    M = np.array([f(a) - f(1) for a in range(3, s // 2, 2)]).T
    smin = np.linalg.svd(M, compute_uv=False)[-1]

    z = np.exp(2j * np.pi * np.arange(s) / s)
    best = 9e9
    arg = None
    if s <= 64:
        it = combinations_with_replacement(range(s), 4)
    else:
        rng = np.random.default_rng(1)
        it = (tuple(sorted(rng.integers(0, s, 4))) for _ in range(samples))
    seen = set()
    for e in it:
        if e in seen or is_forced(e, s):
            continue
        seen.add(e)
        for b in places:
            v = abs(sum(z[(ei * b) % s] for ei in e))
            if 1e-12 < v < best:
                best, arg = v, (e, int(b))
    print(f"s={s}: sigma_min(Bass)={smin:.4f}  min|alpha|={best:.3e}  "
          f"min*s^2={best*s*s:.3f} (4pi^2={4*np.pi**2:.3f})  arg={arg}")


if __name__ == "__main__":
    import sys
    for s in [int(a) for a in sys.argv[1:]] or [16, 32, 64, 128, 256]:
        calibrate(s)
