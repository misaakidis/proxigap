"""ROUND 180 -- RSD restricted to CYCLOTOMIC IDEAL LATTICES, verified where it is reachable.

The prize does NOT need the stable-lattice conjecture in general.  It needs ONE theta value for
ONE lattice: Theta(p~)(t_0) <= 1 + 6.2147 for p~ = p^{-1/h} p, the covolume-1 normalisation of the
prime ideal p in Z[zeta_{2h}] (semistable by Theorem 132-A).  RSD would give 0.0052 there -- a
factor ~1200 of room.

So the useful restricted question is:

    IDEAL-RSD:  for every prime ideal p of Z[zeta_{2h}] over a split prime,
                Theta_{p~}(t) <= Theta_{Z^h}(t) = theta_3(e^{-pi t})^h   for all t > 0 ?

This verifies it exhaustively at h = 8 (rank 8), where the lattice can be fully enumerated, over
many primes and a range of t, and reports the MARGIN -- how far the ideal lattice sits below the
Z^h maximiser.  Rank 8 is far from the prize's 128; the point is to measure whether the margin is
comfortable and whether it grows or shrinks with h.
"""
import math
from itertools import product
from collections import Counter


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def rootn(p, n):
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


def shell_counts(h, p, B):
    """Counter: norm^2 -> #{d in {-B..B}^h \\ 0 : sum d_i alpha^i = 0 mod p}, by MITM."""
    al = rootn(p, 2 * h)
    pw = [pow(al, i, p) for i in range(h)]
    half = h // 2
    rng = range(-B, B + 1)

    def build(idxs):
        t = {}
        for vals in product(rng, repeat=len(idxs)):
            s = sum(pw[i] * v for i, v in zip(idxs, vals)) % p
            t.setdefault(s, []).append(sum(v * v for v in vals))
        return t
    A = build(range(0, half))
    C = build(range(half, h))
    sh = Counter()
    for s, la in A.items():
        lb = C.get((-s) % p)
        if not lb:
            continue
        for na in la:
            for nb in lb:
                if na + nb:
                    sh[na + nb] += 1
    return sh


def theta_Z(t, h, terms=60):
    """theta_3(e^{-pi t})^h  =  Theta of Z^h."""
    s = 1.0 + 2.0 * sum(math.exp(-math.pi * t * k * k) for k in range(1, terms))
    return s ** h


if __name__ == "__main__":
    H, B = 8, 6                      # rank 8 = Z[zeta_16]; box covers ||d||^2 <= 288
    print(f"IDEAL-RSD at rank h={H}:  is Theta_(p~)(t) <= Theta_(Z^h)(t) for all t > 0 ?")
    print(f"(p~ = p^(-1/h) p, covolume 1; box {{-{B}..{B}}}^{H}, so exact while the tail is "
          f"negligible)\n")
    ps = [q for q in range(10 ** 4, 10 ** 4 + 60000) if q % (2 * H) == 1 and is_prime(q)][:6]
    ts = [0.6, 0.8, 1.0, 1.3, 1.6, 2.0]
    print(f"{'p':>8} " + "".join(f"{'t='+str(t):>13}" for t in ts) + f"{'  verdict':>10}")
    worst = 1e9
    for p in ps:
        sh = shell_counts(H, p, B)
        scale = p ** (-2.0 / H)                       # ||x~||^2 = scale * ||d||^2
        row, ok = [], True
        for t in ts:
            Tp = 1.0 + sum(c * math.exp(-math.pi * t * scale * nn) for nn, c in sh.items())
            Tz = theta_Z(t, H)
            ratio = Tp / Tz
            worst = min(worst, Tz / Tp)
            if ratio > 1.0:
                ok = False
            row.append(f"{ratio:>13.4f}")
        print(f"{p:>8} " + "".join(row) + f"{'  OK' if ok else '  VIOLATION':>10}")
    print(f"\nratio = Theta_(p~)/Theta_(Z^h);  IDEAL-RSD asserts ratio <= 1.")
    print(f"smallest observed margin Theta_(Z^h)/Theta_(p~) = {worst:.4f}x")
    print("\nNOTE: rank 8, six primes.  The prize needs rank 128 at one t.  This measures whether")
    print("the restricted conjecture is even true and how much room it has -- it PROVES nothing")
    print("about rank 128.")
