#!/usr/bin/env python3
r"""
arithmetic_restricted_lp.py
===========================
FEED THE ARITHMETIC INTO THE LP.  The Delsarte bound certified in
delsarte_dual_certificates.py uses ONLY the distance constraint |M \ M'| >= w+1.  It
discards everything we know about WHICH differences actually occur -- and that is
information no coding theorist or crystallographer has, because it is arithmetic in p.

THE OBSERVATION.  Let M, M' lie in one fibre with |M \ M'| = i.  Put A = M \ M' and
B = M' \ M.  These are DISJOINT i-subsets, and since M and M' have the same syndrome and
share M cap M',

        E_w(A) = E_w(B).

Conversely, given disjoint i-subsets A, B with E_w(A) = E_w(B) and any common part K of
size m - i disjoint from A u B -- which exists exactly when m + i <= n -- the sets
M = A u K and M' = B u K lie in a common fibre at distance i.  Hence

  RELATION i IS ACHIEVABLE  <=>  m + i <= n  AND  two disjoint i-subsets share a syndrome.

THE RESULTING BOUND IS p-SPECIFIC.  Achievability depends on p, so the bound holds for THAT
p and must be compared against Lambda_max AT THAT p.  Comparing it against a maximum over a
sweep of several primes is a category error and produced apparent violations on the first
run; every cell now recomputes the exact Lambda_max at its own prime and ASSERTS the bound.

Every unachievable i forces a_i = 0 in the Delsarte LP, which STRICTLY STRENGTHENS it.

WHY THIS IS THE RIGHT PLACE TO PUSH.  The LP bound is dominated by the SMALL relations --
short distances are what let a code be large -- and those are exactly the ones the
arithmetic is most likely to forbid, since a short difference vector must be a very sparse
element of an index-p^w condition.

RIGOUR.  An exclusion must be CERTAIN or the bound is invalid, so achievability is decided
by EXHAUSTIVE enumeration of all C(n,i) subsets, grouped by exact syndrome, with a full
disjointness search inside each class.  Where the enumeration is not run to completion the
relation is INCLUDED (the conservative direction: including a relation can only weaken the
bound, never invalidate it).  Every reported bound is then re-certified with an exact
rational dual witness, as before.

BIT-GAIN ON harith: ZERO -- still exponential, still n <= 32.
"""
import itertools, json, math, os, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g
    raise RuntimeError


def eberlein(n, m, k, i):
    return sum((-1) ** j * C(i, j) * C(m - i, k - j) * C(n - m - i, k - j)
               for j in range(k + 1))


# ------------------------------------------------------------------ achievability
def achievable(n, w, p, z, i, budget=40_000_000):
    """Exhaustive: do two DISJOINT i-subsets of Z/n share the E_w syndrome?
    Returns True / False, or None if the enumeration was not attempted (-> caller
    must treat as achievable)."""
    tot = C(n, i)
    if tot * max(1, w) > budget:
        return None
    pw = [np.array([pow(z, (j + 1) * r, p) for r in range(n)], dtype=np.int64)
          for j in range(w)]
    combs = np.array(list(itertools.combinations(range(n), i)), dtype=np.int64)
    key = np.zeros(len(combs), dtype=np.int64)
    for j in range(w):
        key = key * p + pw[j][combs].sum(axis=1) % p
    masks = np.zeros(len(combs), dtype=np.int64)
    for c in range(i):
        masks |= (np.int64(1) << combs[:, c])
    order = np.argsort(key, kind="stable")
    key, masks = key[order], masks[order]
    start = 0
    while start < len(key):
        end = start + 1
        while end < len(key) and key[end] == key[start]:
            end += 1
        cls = masks[start:end]
        if len(cls) > 1:
            for a in range(len(cls)):
                if (cls[a] & cls[a + 1:] == 0).any():
                    return True
        start = end
    return False


def lambda_max_at(n, m, w, p, z, budget=13_000_000):
    """EXACT Lambda_max at THIS prime.  The achievability set is p-dependent, so the
    resulting bound is a statement about THIS p and must be compared against the truth at
    THIS p -- not against a maximum over a sweep of primes, which is a different (larger)
    quantity and produced spurious 'violations' on the first run."""
    tot = C(n, m)
    if tot > budget:
        return None
    pw = [np.array([pow(z, (j + 1) * r, p) for r in range(n)], dtype=np.int64)
          for j in range(w)]
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    key = np.zeros(len(combs), dtype=np.int64)
    for j in range(w):
        key = key * p + pw[j][combs].sum(axis=1) % p
    return int(np.unique(key, return_counts=True)[1].max())


# ------------------------------------------------------------------ LP + certificate
def scheme(n, m):
    imax = min(m, n - m)
    v = [C(m, i) * C(n - m, i) for i in range(imax + 1)]
    mu = [C(n, k) - (C(n, k - 1) if k >= 1 else 0) for k in range(imax + 1)]
    Q = {(k, i): Fr(mu[k] * eberlein(n, m, i, k), v[i])
         for k in range(1, imax + 1) for i in range(imax + 1)}
    return imax, v, mu, Q


def certified_bound(n, m, allowed):
    """Exact-rational-certified Delsarte bound with a_i free only for i in `allowed`."""
    imax, v, mu, Q = scheme(n, m)
    idx = sorted(allowed)
    if not idx:
        return 1, "1"
    ks = list(range(1, imax + 1))
    for eps, den in ((1e-7, 10 ** 7), (1e-6, 10 ** 8), (1e-5, 10 ** 9), (1e-4, 10 ** 9)):
        A_ub = [[float(Q[(k, i)]) for k in ks] for i in idx]
        res = linprog(c=[float(mu[k]) for k in ks], A_ub=np.array(A_ub),
                      b_ub=np.array([-(1.0 + eps)] * len(idx)),
                      bounds=[(0, None)] * len(ks), method="highs")
        if not res.success: continue
        zz = [max(Fr(float(x)).limit_denominator(den), Fr(0)) for x in res.x]
        if all(-sum(zz[j] * Q[(k, i)] for j, k in enumerate(ks)) >= 1 for i in idx):
            b = Fr(1) + sum(zz[j] * mu[k] for j, k in enumerate(ks))
            return math.floor(b), str(b)
    return None, None


def main():
    print(__doc__)
    CELLS = [(8, 97), (16, 97), (32, 1153)]
    prev = {(r["n"], r["m"], r["w"]): r
            for r in json.load(open(os.path.join(HERE, "delsarte_dual_certificates.json")))}
    print("=" * 116)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>6} {'relations [d,imax]':>20} {'ACHIEVABLE':>20} "
          f"{'plain':>9} {'ARITH':>9} {'truth@p':>8} {'gain':>6}")
    print("=" * 116)
    out, wins = [], 0
    for n, p in CELLS:
        assert (p - 1) % n == 0 and isprime(p)
        z = pow(primitive_root(p), (p - 1) // n, p)
        ach_cache = {}
        for m in range(2, n // 2 + 1):
            if C(n, m) > 13_000_000: continue
            for w in (1, 2, 3, 4):
                d = w + 1
                imax = min(m, n - m)
                if d > imax: continue
                if (n, m, w) not in prev: continue
                rel = list(range(d, imax + 1))
                allowed, unknown = [], []
                for i in rel:
                    if m + i > n:
                        continue                       # cannot be realised at this m
                    if (w, i) not in ach_cache:
                        ach_cache[(w, i)] = achievable(n, w, p, z, i)
                    a = ach_cache[(w, i)]
                    if a is None:
                        allowed.append(i); unknown.append(i)   # conservative: include
                    elif a:
                        allowed.append(i)
                cert, exact = certified_bound(n, m, allowed)
                if cert is None: continue
                truth = lambda_max_at(n, m, w, p, z)
                if truth is None: continue
                assert cert >= truth, ("BOUND VIOLATED", n, m, w, p, cert, truth)
                base = prev[(n, m, w)]["certified"]
                gain = base / cert if cert else float("inf")
                if cert < base: wins += 1
                print(f"{n:>4} {m:>4} {w:>3} {p:>6} {str(rel):>20} "
                      f"{str(allowed) + ('?' if unknown else ''):>20} "
                      f"{base:>9} {cert:>9} {truth:>8} {gain:>6.2f}"
                      + ("  <<<" if cert < base else ""))
                out.append(dict(n=n, m=m, w=w, p=p, relations=rel, allowed=allowed,
                                unknown=unknown, plain=base, arith=cert, exact=exact,
                                truth=truth))
                sys.stdout.flush()
    print(f"\n  cells: {len(out)}   arithmetic restriction strictly improves: {wins}")
    kill = [o for o in out if len(o['allowed']) < len(o['relations'])]
    print(f"  cells where the arithmetic KILLED at least one relation: {len(kill)}")
    for o in kill[:20]:
        print(f"    n={o['n']} m={o['m']} w={o['w']}: {o['relations']} -> {o['allowed']}"
              f"   {o['plain']} -> {o['arith']}   truth {o['truth']}")
    with open(os.path.join(HERE, "arithmetic_restricted_lp.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote arithmetic_restricted_lp.json")


if __name__ == "__main__":
    main()
