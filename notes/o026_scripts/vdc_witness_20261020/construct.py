#!/usr/bin/env python3
"""Lane G scratch: for R = [0, t+a) minus {c1, c2} with no balanced t-subset, build a bad error set T recursively on the
2-adic tree (Bloch-sector blocks: T a union of antipodal pairs splits F_{R,T} into the even-row and odd-row blocks over
T^2), and verify rank F_{R,T} < t exactly (rank mod a prime q = 1 mod N; deficiency is structural, full rank is checked).

build(R, n, Nv): an n-subset of Z/Nv (exponents) with rank [z^{r e}]_{r in R, e in T} < n, or None.
  (0) n > |R|: any n-set.
  (1) a child row set R_j' is infeasible at p = floor(n/2): T = pairs over build(R_j', p, Nv/2) + (n - 2p) singles.
  (2) n odd, child j infeasible at p = ceil(n/2) and |R_{1-j}'| < p: T = (pairs over build(R_j', p)) minus one point.
  (3) n odd, both children infeasible at p = ceil(n/2): T = (pairs over a COMMON bad p-set S of both children) minus one point;
      S searched by brute force (the open step of the induction).
Also: is feasibility monotone in n (needed by the induction)?"""
import sys, itertools, random
from functools import lru_cache

Q = 7340033   # = 7*2^20 + 1

def root(order):
    for x in range(2, Q):
        g = pow(x, (Q - 1) // order, Q)
        if pow(g, order // 2, Q) == Q - 1: return g

def rank_mod(rows):
    M = [r[:] for r in rows]; rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], Q - 2, Q); M[rk] = [x * inv % Q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(x - f * y) % Q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def rankRT(R, T, Nv):
    g = root(Nv)
    return rank_mod([[pow(g, (r * e) % Nv, Q) for e in T] for r in R])

def feasible(R, n, Nv):
    R = frozenset(r % Nv for r in R)
    @lru_cache(None)
    def f(Rs, n, Nv):
        if n > len(Rs): return False
        if Nv == 1 or n <= 1: return n <= len(Rs)
        R0 = frozenset(r // 2 for r in Rs if r % 2 == 0); R1 = frozenset((r - 1) // 2 for r in Rs if r % 2 == 1)
        lo, hi = n // 2, n - n // 2
        return (f(R0, lo, Nv // 2) and f(R1, hi, Nv // 2)) or (f(R0, hi, Nv // 2) and f(R1, lo, Nv // 2))
    return f(R, n, Nv)

STATS = {"case0": 0, "case1": 0, "case2": 0, "case3": 0, "case3_fail": 0}

def pairs_over(S, Nv):  # exponents e in Z/Nv with e mod Nv/2 in S
    h = Nv // 2
    return sorted(set([s for s in S] + [s + h for s in S]))

def fill(T, n, Nv):
    T = list(T)
    for e in range(Nv):
        if len(T) >= n: break
        if e not in T and (e + Nv // 2) % Nv not in T: T.append(e)
    for e in range(Nv):
        if len(T) >= n: break
        if e not in T: T.append(e)
    return sorted(T[:n])

def build(R, n, Nv):
    R = sorted(set(r % Nv for r in R))
    if n > Nv: return None
    if n > len(R): STATS["case0"] += 1; return list(range(n))
    if Nv == 1: return None
    R0 = [r // 2 for r in R if r % 2 == 0]; R1 = [(r - 1) // 2 for r in R if r % 2 == 1]
    lo, hi = n // 2, n - n // 2
    for Rj in (R0, R1):
        if lo >= 1 and not feasible(Rj, lo, Nv // 2):
            S = build(Rj, lo, Nv // 2)
            if S is not None:
                STATS["case1"] += 1; return fill(pairs_over(S, Nv), n, Nv)
    if n % 2 == 1:
        for Rj, Rk in ((R0, R1), (R1, R0)):
            if not feasible(Rj, hi, Nv // 2) and len(Rk) < hi:
                S = build(Rj, hi, Nv // 2)
                if S is not None:
                    STATS["case2"] += 1; return pairs_over(S, Nv)[:-1] if True else None
        if not feasible(R0, hi, Nv // 2) and not feasible(R1, hi, Nv // 2):
            h = Nv // 2
            for S in itertools.combinations(range(h), hi):
                if rankRT(R0, S, h) < hi and rankRT(R1, S, h) < hi:
                    STATS["case3"] += 1
                    T = pairs_over(S, Nv); return T[:-1]
            STATS["case3_fail"] += 1
    return None

def monotone_check(N, a_list):
    bad = 0
    for a in a_list:
        for t in range(1, N - a):
            L = t + a
            if L > N: continue
            for c1 in range(L):
                for c2 in range(c1 + 1, L):
                    R = [r for r in range(L) if r not in (c1, c2)]
                    fs = [feasible(R, n, N) for n in range(0, len(R) + 1)]
                    if any((not fs[n]) and fs[n + 1] for n in range(len(fs) - 1)): bad += 1
    return bad

if __name__ == "__main__":
    random.seed(1)
    for N in (16, 32):
        print("monotonicity of feasibility in n, N=%d: %d violations" % (N, monotone_check(N, (3, 4, 5, 6))))
    for N, a_list, verify in ((16, (3, 4, 5, 6), 1.0), (32, (3, 4, 5, 6, 8), 0.15)):
        for a in a_list:
            for k in STATS: STATS[k] = 0
            nob = ok = fail = ver = verfail = 0; fails = []
            for t in range(1, N - a):
                L = t + a
                if L > N: continue
                for c1 in range(L):
                    for c2 in range(c1 + 1, L):
                        R = [r for r in range(L) if r not in (c1, c2)]
                        if feasible(R, t, N): continue
                        nob += 1
                        T = build(R, t, N)
                        if T is None: fail += 1; fails.append((t, c1, c2)); continue
                        assert len(set(T)) == t
                        ok += 1
                        if random.random() < verify:
                            ver += 1
                            if rankRT(R, T, N) >= t: verfail += 1; fails.append(("verify", t, c1, c2, T))
            print("N=%d a=%d: %d lines without balanced t-subset; recursive T built for %d, failed %d; rank verified on %d, %d not deficient; cases %s; fails %s" % (
                N, a, nob, ok, fail, ver, verfail, dict(STATS), fails[:4]))
    print("done; the prize is not proved")
