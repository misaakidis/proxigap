"""Bass-coordinate structure of resonance units.

For each resonant pair (alpha, alpha', k, t) from the census, compute the
unit u = alpha' / (pi^k sigma_t(alpha)) and solve for its coordinates in
the Bass/circular-unit basis  eta_a = (1 - zeta^a)/(1 - zeta),  a odd,
3 <= a <= s/2 - 1  (rank s/4 - 1; h+ = 1 at these conductors so this is a
full-rank sublattice of full unit group, index 1).

Method: Minkowski log embedding (float), integer least squares by rounding
the lattice solve, then EXACT symbolic verification u = +- zeta^j prod
eta_a^{c_a} in Z[zeta].  Report ||c||_inf distribution.
"""
from __future__ import annotations

import importlib.util
import os
import sys
import time
from collections import defaultdict
from itertools import combinations

import numpy as np
import sympy as sp
from sympy import QQ, Poly, gcdex

x = sp.symbols("x")

# Reuse orbit/Ring helpers from the resonance census script.
_spec = importlib.util.spec_from_file_location(
    "verify_resonance_census",
    os.path.join(os.path.dirname(__file__), "verify_resonance_census.py"),
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
orbits, Ring = _mod.orbits, _mod.Ring


def log_embed(coeffs, s):
    """log |sigma(f)| at embeddings zeta -> exp(2 pi i a/s), a odd, a < s/2."""
    out = []
    for a in range(1, s // 2, 2):
        z = np.exp(2j * np.pi * a / s)
        val = sum(c * z**e for e, c in coeffs)
        out.append(np.log(abs(val)))
    return np.array(out)


def poly_coeffs(p):
    return [(e[0], int(c)) for e, c in p.terms()]


def analyze(s):
    t0 = time.time()
    R = Ring(s)
    by_orb = {}
    for e in orbits(s):
        N = abs(int(sp.resultant(R.Phi.as_expr(), sum(x**k for k in e))))
        if N:
            by_orb[e] = N
    classes = defaultdict(list)
    for e, N in by_orb.items():
        odd = N >> ((N & -N).bit_length() - 1)
        classes[odd].append(e)

    # Bass basis eta_a, exact and log-embedded
    gens = list(range(3, s // 2, 2))
    one_minus = {a: (Poly(1 - x**a, x, domain=QQ) % R.Phi) for a in
                 [1] + gens}
    inv_1mz = R.inv(one_minus[1])
    etas = {a: R.mul(one_minus[a], inv_1mz) for a in gens}
    M = np.array([log_embed(poly_coeffs(etas[a]), s) for a in gens]).T
    Mpinv = np.linalg.pinv(M)

    hist = defaultdict(int)
    fails = 0
    npairs = 0
    maxc_overall = 0
    examples = []
    for odd, v in classes.items():
        if odd == 1 or len(v) < 2:
            continue
        for e1, e2 in combinations(sorted(v), 2):
            N1, N2 = by_orb[e1], by_orb[e2]
            k = ((N2 & -N2).bit_length()) - ((N1 & -N1).bit_length())
            t = R.associate_twist(e1, e2, k)
            if t is None:
                continue
            npairs += 1
            # unit u
            target = R.of(tuple((vv * t) % s for vv in e1))
            piw = R.pi if k >= 0 else R.pi_inv
            for _ in range(abs(k)):
                target = R.mul(target, piw)
            u = R.mul(R.of(e2), R.inv(target))
            # iteratively refined lattice solve with exact verification
            w = u
            ctot = np.zeros(len(gens), dtype=int)
            is_torsion = False
            for _ in range(12):
                wc = {e[0]: cc for e, cc in w.terms()}
                if len(wc) == 1 and abs(list(wc.values())[0]) == 1:
                    is_torsion = True
                    break
                lu = log_embed(poly_coeffs(w), s)
                c = np.rint(Mpinv @ lu).astype(int)
                if not c.any():
                    break
                ctot += c
                for a, ca in zip(gens, c):
                    g = etas[a] if ca < 0 else R.inv(etas[a])
                    for _ in range(abs(int(ca))):
                        w = R.mul(w, g)
            c = ctot
            if is_torsion:
                m = int(np.max(np.abs(c)))
                hist[(m, int(np.sum(np.abs(c))))] += 1
                maxc_overall = max(maxc_overall, m)
                if m >= 3 and len(examples) < 4:
                    examples.append((e1, e2, k, list(c)))
            else:
                fails += 1
    print(f"s={s}: resonant pairs={npairs} verified-in-Bass-basis="
          f"{npairs - fails} fails={fails}")
    linf = defaultdict(int); l1 = defaultdict(int)
    for (m, w1), n in hist.items():
        linf[m] += n; l1[w1] += n
    print(f"  ||c||_inf hist: {dict(sorted(linf.items()))}  "
          f"||c||_1 hist: {dict(sorted(l1.items()))}  [{time.time()-t0:.0f}s]")
    for ex in examples:
        print(f"  large-coord example: {ex}")
    sys.stdout.flush()


if __name__ == "__main__":
    for s in [int(a) for a in sys.argv[1:]] or [16, 32, 64]:
        analyze(s)
