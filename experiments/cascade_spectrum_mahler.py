#!/usr/bin/env python3
"""The cascade spectrum of a collision, and the depletion test.

Setup (resultant_reformulation_and_strata.md): a collision pair (A,B) is the sparse polynomial
f(T) = sum_A T^a - sum_B T^b, and since T^n - 1 = prod_{d|n} Phi_d, the tower carries an exact
conservation law -- for n = 2^v the "shell energies"

    E_j(f) = log |Res(Phi_{2^j}, f)| ,   Phi_{2^j} = T^{2^{j-1}} + 1 ,   j = 1..v

sum to log |Res((T^n-1)/(T-1), f)|.  (Note f(1) = 0 always: three +1s and three -1s.  So the
j = 0 shell is identically zero and carries no information -- the cascade starts at j = 1.)

Boyd-Lawton:  E_j / phi(2^j) = E_j / 2^{j-1}  ->  m(f), the MAHLER MEASURE
                                                  m(f) = (1/2pi) int log|f(e^{i theta})| d theta.

The Navier-Stokes reading (Constantin-Fefferman depletion): blowup needs ALIGNMENT, and the
alignment energy of f is exactly m(f).  Lehmer's conjecture (m(f) >= c > 0 for non-cyclotomic f)
is the no-total-depletion statement.

DECISIVE TEST: do collision pairs have systematically SMALLER m(f) than random sparse f?
  - YES -> collisions are a depletion phenomenon; the Kraft/Mahler/Lehmer route is live.
  - NO  -> m(f) is not the mechanism and that route should be dropped.

Usage: python3 experiments/cascade_spectrum_mahler.py [n ...]
"""
import sys, os, math, random
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu
from resultant_gcd_probe import negacyclic_det, collision_pairs, poly_of


def res_shell(f, m):
    """Res(Phi_{2m}, f) with Phi_{2m} = T^m + 1."""
    c = [0] * m
    for e, s in f.items():
        c[e % m] += s if (e // m) % 2 == 0 else -s
    return negacyclic_det(c, m)


def spectrum(f, n):
    """[E_1, ..., E_v] with E_j = log|Res(Phi_{2^j},f)|; None where the resultant vanishes."""
    out = []
    m = 1
    while m <= n // 2:
        R = res_shell(f, m)
        out.append(None if R == 0 else math.log(abs(R)))
        m *= 2
    return out


def mahler_numeric(f, n, N=1 << 14):
    """m(f) by direct quadrature of (1/2pi) int log|f(e^{i theta})| d theta."""
    tot = 0.0
    for t in range(N):
        th = 2 * math.pi * t / N
        re = sum(s * math.cos(e * th) for e, s in f.items())
        im = sum(s * math.sin(e * th) for e, s in f.items())
        r = math.hypot(re, im)
        tot += math.log(r) if r > 1e-12 else -27.6
    return tot / N


def random_f(n, rng):
    """random 6-term +-1 sparse poly of the same shape: 3 positive, 3 negative exponents."""
    while True:
        A = rng.sample(range(n), 3)
        B = rng.sample(range(n), 3)
        f = defaultdict(int)
        for a in A:
            f[a] += 1
        for b in B:
            f[b] -= 1
        f = {e: s for e, s in f.items() if s}
        if len(f) == 6:
            return f


def stats(v):
    v = sorted(v)
    q = lambda t: v[min(len(v) - 1, int(t * len(v)))]
    return f"n={len(v):5d}  mean={sum(v)/len(v):.4f}  min={v[0]:.4f}  " \
           f"q10={q(.10):.4f}  med={q(.50):.4f}  q90={q(.90):.4f}  max={v[-1]:.4f}"


def main(ns):
    rng = random.Random(7)
    for n in ns:
        W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
        phi = n // 2
        coll_m, coll_spec, seen = [], [], set()
        for p in W:
            for v in collision_pairs(n, p):
                for a in range(len(v)):
                    for b in range(a + 1, len(v)):
                        f = poly_of(v[a], v[b])
                        key = tuple(sorted(f.items()))
                        if key in seen:
                            continue
                        seen.add(key)
                        R = res_shell(f, phi)
                        if R == 0:
                            continue
                        coll_m.append(math.log(abs(R)) / phi)
                        coll_spec.append(spectrum(f, n))
        ctrl = []
        for _ in range(4000):
            f = random_f(n, rng)
            R = res_shell(f, phi)
            if R:
                ctrl.append(math.log(abs(R)) / phi)

        print(f"\n=== n={n} ({len(W)} window primes) ===")
        print(f"  Mahler proxy  log|Res(Phi_n,f)|/phi(n)")
        print(f"    collisions : {stats(coll_m)}")
        print(f"    random     : {stats(ctrl)}")
        d = sum(coll_m)/len(coll_m) - sum(ctrl)/len(ctrl)
        sd = (sum((x-sum(ctrl)/len(ctrl))**2 for x in ctrl)/len(ctrl))**.5
        print(f"    difference : {d:+.4f}   (control sd {sd:.4f}, i.e. {d/sd:+.2f} sd)"
              f"  -> {'DEPLETED' if d < -0.05 else 'ENHANCED' if d > 0.05 else 'NO DIFFERENCE'}")

        # Boyd-Lawton check + cascade spectrum, on one representative
        f = None
        for v in collision_pairs(n, W[0]) or []:
            f = poly_of(v[0], v[1]); break
        if f is None:
            for p in W[1:]:
                c = collision_pairs(n, p)
                if c:
                    f = poly_of(c[0][0], c[0][1]); break
        if f:
            sp = spectrum(f, n)
            print(f"  cascade spectrum of one collision f (exponents {sorted(f)}):")
            print("    j :   " + "  ".join(f"{j+1:>9d}" for j in range(len(sp))))
            print("    E_j : " + "  ".join("     ZERO" if e is None else f"{e:9.3f}" for e in sp))
            # sp[j] is the shell 2^(j+1), whose phi is 2^j -- normalise by 2^j (Boyd-Lawton)
            print("    E_j/phi   : " + "  ".join("      -  " if e is None else f"{e/2**j:9.4f}"
                                                 for j, e in enumerate(sp)))
            print(f"    numeric m(f) = {mahler_numeric(f, n):.4f}   "
                  f"(Boyd-Lawton target for the top shell)")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [32, 64])
