#!/usr/bin/env python3
"""Is h_max <= 2 actually TRUE asymptotically?  And a char-p symmetry that survives.

(1) THE RATE MODEL, calibrated at k=2 and extrapolated.
    M = C(n+2,3) multisets into p^2 syndromes.  A k-fold collision needs k-1 independent
    coincidences, each of probability p^-2.  Corrected for the EXACT mu_n dilation symmetry
    R(s,q) = R(s/lam, q/lam^2) (which makes k-fold fibres come in orbits of size n):

        E[# k-fold fibre ORBITS per prime]  =  C(M,k) / p^{2(k-1)} / n
                                            ~  n^{3-k} / (6^k k! c^{2k-2}) ,   c = p/n^2 .

    k=2 gives n/(72c^2) orbits = n^2/(72c^2) colliding fibres = Exc ~ n^2/c^2  -- the measured
    mean.  k=3 gives 1/(1296 c^4), INDEPENDENT of n.  k=4 dies like 1/n.

    So the model says: h_max = 2 is a FINITE-n accident, h_max = 3 appears once the window is
    wide enough, and h_max >= 4 essentially never.  This computes where the crossover is.

(2) THE INVERSION SYMMETRY, which char p does have.
    A -> A^{-1} = {1/x,1/y,1/z} sends (e1,e2,e3) -> (e2/e3, e1/e3, 1/e3).  So k multisets
    sharing (e1,e2) with distinct e3 = a_1..a_k map to k syndromes
        (e2/a_i , e1/a_i)  =  (1/a_i) * (e2, e1) ,
    i.e. k points on ONE LINE THROUGH THE ORIGIN, at parameters 1/a_i in mu_n.  Note this is a
    weight-(1,1) orbit, TRANSVERSE to the weight-(1,2) dilation foliation.  Verified here.

(3) The hot prime p=7937 at n=64 (Exc = 0.28 n^3, 67x the mean model): does its enhancement
    produce triples, or only more pairs?  Decides whether the tail mechanism is a matching.

Usage: python3 experiments/hmax_asymptotics_and_inversion.py
"""
import sys, os, math
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def rates():
    print("=== (1) k-fold rate model (orbit-corrected), and the crossover ===")
    # <c^{-(2k-2)}> for c uniform on [1,4]
    def avg_cpow(e):        # E[c^-e], c ~ U[1,4]
        return (1/3) * (1 - 4**(1-e)) / (e-1) if e != 1 else (1/3)*math.log(4)
    print("   E[# primes in the window carrying a k-fold collision]  =  (3n/ln n) * n^(3-k)/(6^k k!) * <c^-(2k-2)>")
    for k in (2, 3, 4):
        print(f"\n   k = {k}:   coefficient  n^({3-k})/(6^{k}*{k}!) * <c^-{2*k-2}> "
              f"= n^({3-k}) * {avg_cpow(2*k-2)/(6**k*math.factorial(k)):.3e}")
        for v in (5, 9, 12, 15, 16, 20):
            n = 2**v
            W = 3*n/math.log(n)
            e = W * n**(3-k) * avg_cpow(2*k-2)/(6**k*math.factorial(k))
            print(f"       n = 2^{v:<2d} = {n:<8d}  window ~{W:8.0f} primes   E[# primes with a {k}-fold] = {e:12.4g}")


def inversion_check(n, p, maxshow=3):
    print(f"\n=== (2) inversion symmetry, n={n} p={p} ===")
    U = mu(n, p).tolist()
    d = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i]**2 + U[j]**2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k]**2) % p)].append((U[i], U[j], U[k]))
    coll = [(z, v) for z, v in d.items() if len(v) > 1]
    print(f"   {len(coll)} colliding fibres")
    inv = lambda x: pow(x, p-2, p)
    ok = 0
    for z, v in coll[:maxshow]:
        e1 = z[0]
        # e2 from p2 = e1^2 - 2 e2
        e2 = (e1*e1 - z[1]) * inv(2) % p
        print(f"   fibre (e1,e2) = ({e1},{e2}), {len(v)} multisets")
        pts = []
        for (x, y, w) in v:
            e3 = x*y*w % p
            A1 = (e2 * inv(e3)) % p          # e1 of the inverted multiset
            A2 = (e1 * inv(e3)) % p          # e2 of the inverted multiset
            pts.append((A1, A2, e3))
            print(f"      e3={e3:6d} -> inverted syndrome (e1,e2) = ({A1},{A2})")
        # collinear with origin?  cross products all zero
        cross = [ (pts[0][0]*q[1] - pts[0][1]*q[0]) % p for q in pts[1:] ]
        col = all(c == 0 for c in cross)
        ok += col
        print(f"      collinear through origin: {col}   (cross products {cross})")
    return ok


def hot_prime(n=64, p=7937):
    print(f"\n=== (3) the hot prime n={n}, p={p} ===")
    U = mu(n, p).tolist()
    d = defaultdict(int)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i]**2 + U[j]**2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k]**2) % p)] += 1
    hist = defaultdict(int)
    for v in d.values():
        hist[v] += 1
    D3 = 6*n**3 - 9*n**2 + 4*n
    pairs = sum(c for h, c in hist.items() if h == 2)
    print(f"   fibre-size histogram: {dict(sorted(hist.items()))}")
    print(f"   colliding fibres = {pairs} = {pairs/n:.1f} n = 2^{math.log2(pairs):.2f}")
    c = p/n**2
    print(f"   mean model predicts n^2/(72 c^2) = {n**2/(72*c*c):.1f} colliding fibres "
          f"-> enhancement {pairs/(n**2/(72*c*c)):.0f}x")
    print(f"   triples at this prime: {hist.get(3,0)}   -> the enhancement is a MATCHING"
          if hist.get(3, 0) == 0 else f"   triples: {hist.get(3,0)}")


if __name__ == "__main__":
    rates()
    inversion_check(32, 1217)
    hot_prime()
