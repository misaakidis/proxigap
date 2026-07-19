"""Test: is B = w*sqrt(p)/s the order parameter for the gas max fiber?

MY CLAIM (from the analytical-intuition pass), stated so it can fail:

  The difficulty of (K) is governed by degree-versus-field-size, i.e. by the
  single dimensionless ratio

      B = w*sqrt(p) / s          (B < 1 is the proved interior, Weil beats trivial)

  not by s and w separately.  PREDICTION: the gas excess ratio

      R = Lambda_gas / max(1, A),   A = C(s,m)/p^w   (annealed mean fiber)

  should COLLAPSE onto a single curve as a function of B, across different
  (s, p, w, m).

FALSIFIERS (any one kills the claim):
  * R at fixed B differs systematically between different s  -> s matters
    independently, B is not the coordinate;
  * R at fixed B differs systematically between w=1 and w=2  -> w matters
    independently;
  * R shows no dependence on B at all over a window where B varies a lot
    -> B is not an order parameter here (test uninformative, claim unsupported).

Lambda_gas = max fiber over z != 0.  The condensate (coset-invariant subsets,
Lam-Leung / Sivek) sits at z = 0, so excluding z = 0 is a crude but honest
condensate removal -- the claim is about the GAS, not the condensate.

SCOPE, stated up front: exact enumeration reaches only s <= 24 and small w.
That is NOT the open corner (w = Theta(s), s ~ sqrt(p)).  So this tests whether
B is the right COORDINATE in an accessible window; it cannot test (K) itself.
A null result here means "the window is uninformative", not "(K) is false".
"""

import itertools
import math
from collections import defaultdict

from sympy import isprime, primitive_root


def mu_subgroup(p, s):
    g = primitive_root(p)
    z = pow(g, (p - 1) // s, p)
    return [pow(z, i, p) for i in range(s)]


def fibers(p, s, m, w):
    """Exact tally of E_w over all m-subsets of mu_s.  Returns (max_all, max_gas)."""
    mu = mu_subgroup(p, s)
    pw = [[pow(a, j, p) for j in range(1, w + 1)] for a in mu]
    tally = defaultdict(int)
    for comb in itertools.combinations(range(s), m):
        key = [0] * w
        for i in comb:
            row = pw[i]
            for j in range(w):
                key[j] += row[j]
        tally[tuple(k % p for k in key)] += 1
    zero = tuple([0] * w)
    mx_all = max(tally.values())
    gas = [v for k, v in tally.items() if k != zero]
    return mx_all, (max(gas) if gas else 0)


def run():
    configs = []
    # prime lists extended so that w=1 ALSO reaches high B (the earlier sweep
    # capped w=1 at B<=1.0, confounding "high B" with "w=2")
    for s, ps in [
        (16, [17, 97, 193, 257, 401, 577, 769, 977, 1153, 1409]),
        (20, [41, 101, 181, 281, 401, 601, 821, 1021, 1301, 1601]),
        (24, [73, 193, 313, 433, 601, 769, 1009, 1201, 1489, 1873]),
    ]:
        for w in (1, 2):
            for m in (8,):
                for p in ps:
                    if p % s != 1 or m > s:
                        continue
                    A = math.comb(s, m) / p ** w
                    if A < 1.0:
                        continue
                    configs.append((s, p, m, w, A))

    print(f"{'s':>4} {'p':>5} {'m':>3} {'w':>2} {'B':>6} {'A':>10} "
          f"{'Lmax':>7} {'Lgas':>7} {'R=Lgas/A':>9}")
    rows = []
    for s, p, m, w, A in sorted(configs, key=lambda c: w * math.sqrt(c[1]) / c[0]):
        B = w * math.sqrt(p) / s
        mx, gas = fibers(p, s, m, w)
        R = gas / max(1.0, A)
        rows.append((s, p, m, w, B, A, mx, gas, R))
        print(f"{s:4d} {p:5d} {m:3d} {w:2d} {B:6.2f} {A:10.2f} "
              f"{mx:7d} {gas:7d} {R:9.3f}", flush=True)

    print("\n--- COLLAPSE CHECK: R grouped by B-band, split by s and by w ---")
    bands = [(0.0, 0.8), (0.8, 1.2), (1.2, 1.8), (1.8, 3.0)]
    for lo, hi in bands:
        sel = [r for r in rows if lo <= r[4] < hi]
        if not sel:
            continue
        print(f"\n  B in [{lo},{hi}):  n={len(sel)}")
        for key, idx, lab in ((s_, 0, "s") for s_ in sorted({r[0] for r in sel})):
            sub = [r for r in sel if r[0] == key]
            Rs = [r[8] for r in sub]
            print(f"    s={key:3d}  n={len(sub):2d}  R: "
                  f"min={min(Rs):.2f} med={sorted(Rs)[len(Rs)//2]:.2f} max={max(Rs):.2f}")
        for w_ in sorted({r[3] for r in sel}):
            sub = [r for r in sel if r[3] == w_]
            Rs = [r[8] for r in sub]
            print(f"    w={w_:3d}  n={len(sub):2d}  R: "
                  f"min={min(Rs):.2f} med={sorted(Rs)[len(Rs)//2]:.2f} max={max(Rs):.2f}")

    print("\nVERDICT RULE: if R is flat across s and across w WITHIN each B-band,")
    print("  and varies ACROSS bands -> B is the order parameter (claim supported).")
    print("  If R splits by s or by w within a band -> claim FALSIFIED.")
    print("  If R is flat across all bands -> window uninformative, claim unsupported.")


if __name__ == "__main__":
    run()
