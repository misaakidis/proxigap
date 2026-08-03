#!/usr/bin/env python3
r"""
uniform_recursion_and_ramsey.py
===============================
TWO FOLLOW-UPS, AND A RETRACTION.

--------------------------------------------------------------------------------------
THE RETRACTION.  The recursion banked as THE.LOCAL.RECURSION.INTO.SMALLER.M... reads

    Lambda_max(n,m,w) <= 1 + sum_{i in Allowed} C(m,i) * Lambda_max(n,i,w)

and its inner values were taken from exact census.  BUT WHEN i = m THE RIGHT-HAND SIDE
CONTAINS THE LEFT-HAND SIDE.  The inequality X <= A + X is vacuous as a derivation: the
reported numbers are true inequalities, but they were computed by feeding in the ANSWER for
the i = m term, so they do not DERIVE a bound on an unknown Lambda_max.  Every cell with
m in Allowed is affected, which includes the whole n = 32, m = 8 working column.

--------------------------------------------------------------------------------------
THE FIX, AND IT IS BETTER THAN THE ORIGINAL.  Sharpen the inner step instead of weakening
it.  Fix M_0 in the fibre F and fix T inside M_0 with |T| = i.  Every M in F with
M_0 \ M = T has the form (M_0 \ T) u S with S inside D := complement(M_0), |S| = i, and
E_w(S) = E_w(T).  For two such, |M \ M'| = |S \ S'|, and fibre members are pairwise at
Johnson distance >= w+1, so

    {S} IS A CONSTANT-WEIGHT CODE IN D:  length n-m,  weight i,  min distance w+1.

Hence #{S for fixed T} <= A(n-m, 2(w+1), i), and

    Lambda_max(n,m,w)  <=  1 + sum_{i=w+1}^{min(m, n-m)} C(m,i) * A(n-m, 2(w+1), i).

THE INNER OBJECT NOW LIVES ON A DOMAIN OF SIZE n-m, SO THERE IS NO SELF-REFERENCE AT ALL,
and A(...) is bounded by the certified Delsarte LP, which depends only on (n-m, i, w).
THE RESULT IS THEREFORE UNIFORM IN p -- the property the entire chain has lacked, and the
only route by which any of it could speak to asymptotics.

Two variants are reported: over the FULL relation range (fully uniform in p) and over the
arithmetic-restricted Allowed set (p-specific but tighter).

--------------------------------------------------------------------------------------
PART 2 -- THE GENERAL DIAGONAL-TRIANGLE CENSUS AND MULTICOLOUR RAMSEY.
For each allowed distance i, decide whether three fibre members can sit pairwise at
distance i.  If the triangle (i,i,i) is forbidden then the colour-i graph on F is
triangle-free.  If EVERY allowed distance is triangle-free, F is a clique whose edges are
t-coloured with every class triangle-free, so |F| < R_t(3) -- the multicolour Ramsey number
for triangles.  Known exactly only for small t: R_1(3) = 3, R_2(3) = 6, R_3(3) = 17, and
R_4(3) is open (>= 51), so the argument is usable for t <= 3 and is reported as
inapplicable beyond.

Everything is asserted against exact Lambda_max at the same prime.

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
RAMSEY3 = {1: 3, 2: 6, 3: 17}          # R_t(3), exact only up to t = 3


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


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


def eberlein(N, M, k, i):
    return sum((-1) ** j * C(i, j) * C(M - i, k - j) * C(N - M - i, k - j)
               for j in range(k + 1))


_cert = {}
def delsarte_certified(N, M, d):
    """Certified Delsarte bound on A(N, 2d, M) -- exact rational dual witness, floored."""
    key = (N, M, d)
    if key in _cert: return _cert[key]
    imax = min(M, N - M)
    if imax < 0 or d > imax:
        _cert[key] = 1; return 1
    idx = list(range(d, imax + 1))
    v = [C(M, i) * C(N - M, i) for i in range(imax + 1)]
    mu = [C(N, k) - (C(N, k - 1) if k >= 1 else 0) for k in range(imax + 1)]
    Q = {(k, i): Fr(mu[k] * eberlein(N, M, i, k), v[i])
         for k in range(1, imax + 1) for i in range(imax + 1)}
    ks = list(range(1, imax + 1))
    for eps, den in ((1e-7, 10 ** 7), (1e-6, 10 ** 8), (1e-5, 10 ** 9), (1e-4, 10 ** 9)):
        A_ub = [[float(Q[(k, i)]) for k in ks] for i in idx]
        res = linprog(c=[float(mu[k]) for k in ks], A_ub=np.array(A_ub),
                      b_ub=np.array([-(1.0 + eps)] * len(idx)),
                      bounds=[(0, None)] * len(ks), method="highs")
        if not res.success: continue
        zz = [max(Fr(float(x)).limit_denominator(den), Fr(0)) for x in res.x]
        if all(-sum(zz[j] * Q[(k, i)] for j, k in enumerate(ks)) >= 1 for i in idx):
            b = math.floor(Fr(1) + sum(zz[j] * mu[k] for j, k in enumerate(ks)))
            _cert[key] = b; return b
    # fall back on the packing bound, which is always valid
    t = M - d + 1
    b = math.floor(C(N, t) / C(M, t)) if 1 <= t <= M else 1
    _cert[key] = b
    return b


def uniform_recursion(n, m, w, allowed=None):
    """1 + sum_i C(m,i) * A(n-m, 2(w+1), i).  No self-reference; uniform in p when
    `allowed` is the full range."""
    imax = min(m, n - m)
    rng = range(w + 1, imax + 1) if allowed is None else [i for i in allowed if i <= imax]
    if not rng: return 1
    return 1 + sum(C(m, i) * delsarte_certified(n - m, i, w + 1) for i in rng)


def syn_keys(n, w, p, z, size):
    combs = np.array(list(itertools.combinations(range(n), size)), dtype=np.int64)
    key = np.zeros(len(combs), dtype=np.int64)
    for j in range(w):
        a = np.array([pow(z, (j + 1) * r, p) for r in range(n)], dtype=np.int64)
        key = key * p + a[combs].sum(axis=1) % p
    return combs, key


def diag_triangle(n, m, w, p, z, i, budget=4_000_000, cap=300):
    """Can three fibre members sit pairwise at distance i?  None = undecided (-> assume
    yes, the conservative direction)."""
    if C(n, i) > budget: return None
    combs, key = syn_keys(n, w, p, z, i)
    o = np.argsort(key, kind="stable"); combs, key = combs[o], key[o]
    groups, s = [], 0
    while s < len(key):
        e = s + 1
        while e < len(key) and key[e] == key[s]: e += 1
        if e - s > 1: groups.append(combs[s:e])
        s = e
    truncated = False
    for g in groups:
        sets = [frozenset(map(int, r)) for r in g]
        L = len(sets)
        if L > cap: L, truncated = cap, True
        for a in range(L):
            for b in range(L):
                if a == b or (sets[a] & sets[b]): continue
                T1, S1 = sets[a], sets[b]
                for c_ in range(L):
                    for d_ in range(L):
                        if c_ == d_ or (sets[c_] & sets[d_]): continue
                        T2, S2 = sets[c_], sets[d_]
                        if (T1 | T2) & (S1 | S2): continue
                        if len((S1 | T2) - (S2 | T1)) != i: continue
                        ni, no = T1 | T2, S1 | S2
                        if len(ni) > m or len(no) > n - m: continue
                        if m - len(ni) <= n - len(ni) - len(no): return True
    return None if truncated else False


def main():
    print(__doc__)
    src = json.load(open(os.path.join(HERE,
        "arithmetic_triples_and_recursion.json")))["recursion"]
    print("=" * 118)
    print("PART 1  -- the UNIFORM recursion (no self-reference), vs the retracted one")
    print("=" * 118)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'circular?':>10} {'old (bad)':>10} "
          f"{'UNIFORM':>9} {'+arith':>9} {'LP arith':>9} {'BEST ok':>9} {'truth':>7}")
    out = []
    for rec in sorted(src, key=lambda r: (r["n"], r["m"], r["w"])):
        n, m, w, p = rec["n"], rec["m"], rec["w"], rec["p"]
        allowed, truth, lp = rec["allowed"], rec["truth"], rec["lp"]
        circ = m in allowed
        uni = uniform_recursion(n, m, w, None)
        ari = uniform_recursion(n, m, w, allowed)
        best = min(lp, uni, ari)
        assert best >= truth, ("VIOLATED", n, m, w, p, best, truth)
        print(f"{n:>4} {m:>4} {w:>3} {'YES' if circ else 'no':>10} "
              f"{str(rec['recursion']):>10} {uni:>9} {ari:>9} {lp:>9} {best:>9} {truth:>7}")
        out.append(dict(n=n, m=m, w=w, p=p, circular=bool(circ), retracted=rec["recursion"],
                        uniform=uni, uniform_arith=ari, lp=lp, best=best, truth=truth))
        sys.stdout.flush()
    nc = sum(1 for o in out if o["circular"])
    print(f"\n  cells {len(out)};  RETRACTED as circular (m in Allowed): {nc}")
    print(f"  uniform recursion beats the arithmetic LP at "
          f"{sum(1 for o in out if o['uniform'] < o['lp'])} cells (fully p-uniform)")
    print(f"  arith-restricted version beats it at "
          f"{sum(1 for o in out if o['uniform_arith'] < o['lp'])} cells (p-specific)")
    print(f"  BEST valid bound is exact at "
          f"{sum(1 for o in out if o['best'] == o['truth'])} of {len(out)}")
    print("\n  working column n=32, m=8:")
    for o in out:
        if o["n"] == 32 and o["m"] == 8:
            print(f"    w={o['w']}: retracted {str(o['retracted']):>7}  UNIFORM {o['uniform']:>8}"
                  f"  +arith {o['uniform_arith']:>8}  LP {o['lp']:>7}  BEST {o['best']:>7}"
                  f"  truth {o['truth']:>5}")

    print()
    print("=" * 118)
    print("PART 2  -- general diagonal-triangle census + multicolour Ramsey")
    print("=" * 118)
    tri = []
    for o in out:
        n, m, w, p = o["n"], o["m"], o["w"], o["p"]
        allowed = [i for i in json.loads(json.dumps(
            next(r["allowed"] for r in src
                 if (r["n"], r["m"], r["w"]) == (n, m, w))))]
        if not allowed: continue
        z = pow(primitive_root(p), (p - 1) // n, p)
        verd = {i: diag_triangle(n, m, w, p, z, i) for i in allowed}
        tf = [i for i, v in verd.items() if v is False]
        t = len(allowed)
        applies = (len(tf) == t and t in RAMSEY3)
        cap = RAMSEY3[t] - 1 if applies else None
        newbest = min([x for x in (o["best"], cap) if x is not None])
        assert newbest >= o["truth"], ("RAMSEY VIOLATED", n, m, w, newbest, o["truth"])
        print(f"  n={n:>2} m={m:>2} w={w} allowed={str(allowed):>18} "
              f"triangle-free at {str(tf):>15}  "
              f"{'Ramsey R_'+str(t)+'(3)-1 = '+str(cap) if applies else 'Ramsey n/a'}"
              f"   bound {o['best']} -> {newbest}   truth {o['truth']}")
        tri.append(dict(n=n, m=m, w=w, allowed=allowed,
                        triangle_free=tf, ramsey_cap=cap,
                        before=o["best"], after=newbest, truth=o["truth"]))
        sys.stdout.flush()
    imp = [t_ for t_ in tri if t_["after"] < t_["before"]]
    print(f"\n  cells examined {len(tri)};  Ramsey applicable at "
          f"{sum(1 for t_ in tri if t_['ramsey_cap'] is not None)};  improves {len(imp)}")
    with open(os.path.join(HERE, "uniform_recursion_and_ramsey.json"), "w") as f:
        json.dump(dict(part1=out, part2=tri), f, indent=1)
    print("\nwrote uniform_recursion_and_ramsey.json")


if __name__ == "__main__":
    main()
