"""Layer 2: does averaging over COSETS supply the missing sqrt(d)?

The reformulation (experiments/layer2_coset_reformulation.py) turns the 2kappa-th
moment into a sum over the d cosets C_m of ker(rho):

    M(kappa) := Sum_m Sum_t |W_m(t)|^{2 kappa},   W_m(t) = Sum_{a in C_m} psi(a + t a^2).

Layer 1 controls each fixed m (per-twist-class FKM bounds).  Layer 2 asks for a
bound uniform in kappa, and the corpus's accounting says the shortfall is exactly
sqrt(d).  The question this script settles empirically:

    is there cancellation ACROSS m, or does M(kappa) sit at the
    "each coset independently square-root-cancels" baseline?

BASELINE.  If W_m(t) behaved like a complex Gaussian of variance L := |C_m| = (p-1)/d
independently over t, then E|W|^{2 kappa} = kappa! * L^kappa, so

    M_base(kappa) = d * p * kappa! * L^kappa.

RATIO := M(kappa) / M_base(kappa).  Ratio ~ 1 means no gain and no loss beyond the
Gaussian heuristic (coset averaging supplies NOTHING extra -- the sqrt(d) must come
from elsewhere).  Ratio ~ 1/sqrt(d) would mean coset averaging is the missing gain.
Ratio growing with kappa means the kappa-uniformity is genuinely obstructed.

This is a FALSIFICATION TEST for the "average over cosets" route, which the
reformulation makes the natural first candidate.
"""

import cmath
import math


def prim_root_dlog(p):
    for g in range(2, p):
        seen, x = set(), 1
        for _ in range(p - 1):
            x = x * g % p
            seen.add(x)
        if len(seen) == p - 1:
            dlog = [0] * p
            x = 1
            for k in range(p - 1):
                dlog[x] = k
                x = x * g % p
            return g, dlog
    raise ValueError


def moments(p, d, kappas):
    _, dlog = prim_root_dlog(p)
    e = lambda z: cmath.exp(2j * math.pi * z)
    cosets = [[a for a in range(1, p) if dlog[a] % d == (-m) % d] for m in range(d)]
    L = (p - 1) // d
    # precompute psi table
    psi = [e(x / p) for x in range(p)]

    M = {k: 0.0 for k in kappas}
    # also track the per-m spread, to see whether cancellation is across m or within
    per_m = {k: [0.0] * d for k in kappas}
    for t in range(p):
        for m in range(d):
            s = 0j
            for a in cosets[m]:
                s += psi[(a + t * a * a) % p]
            v = abs(s) ** 2
            for k in kappas:
                c = v ** k
                M[k] += c
                per_m[k][m] += c
    return M, per_m, L


if __name__ == "__main__":
    kappas = [1, 2, 3]
    print(f"{'p':>5} {'d':>4} {'L':>5} {'kappa':>6} {'M':>14} {'M_base':>14} {'ratio':>8} {'m-spread':>9}")
    for p, d in [(41, 8), (61, 12), (73, 8), (97, 16), (101, 4), (151, 25)]:
        M, per_m, L = moments(p, d, kappas)
        for k in kappas:
            base = d * p * math.factorial(k) * (L ** k)
            ratio = M[k] / base
            lo, hi = min(per_m[k]), max(per_m[k])
            spread = hi / lo if lo > 0 else float("inf")
            print(f"{p:>5} {d:>4} {L:>5} {k:>6} {M[k]:>14.4e} {base:>14.4e} "
                  f"{ratio:>8.4f} {spread:>9.3f}")
        print()
