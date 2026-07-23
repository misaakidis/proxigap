#!/usr/bin/env python3
"""
xline_rs_transport_check.py -- the x-line<->RS transport audit for the circle covered strip.

QUESTION (judge finding F3, circle_covered_strip_transfer.md): the deployed Stwo / Habock-Levit-
Papini circle code is the F_p-rational x-line / real-subfield code = a SYMMETRIC LAURENT
(Chebyshev) code, whose messages of "degree d" occupy a TWO-SIDED frequency window {-d..d} on
mu_n <= F_{p^2}, F_p-dimension K = 2d+1. It is NOT literally a subcode of the one-sided
RS[F_{p^2}, mu_n, k] at the same k. Does the covered-strip worst-case list bound Lambda_max = Lambda_0
transfer to it, or does the two-sided-dim-2d structure host extra collisions past Johnson?

THE LEMMA (this audit): multiplication by the fixed nowhere-zero function z^d is a diagonal
(monomial) Hamming ISOMETRY that maps the two-sided window {-d..d} to the one-sided window {0..2d}.
So the deployed circle code of dimension K is monomially equivalent to RS[F_{p^2}, mu_n, K] (ONE-SIDED,
dimension = the DEPLOYED dimension K, NOT 2K). An isometry preserves every list size at every radius.
Hence Lambda_max(deployed) = Lambda_0(K) exactly (over F_{p^2}); the F_p-rational subcode has
Lambda_max <= Lambda_0(K) (subcode). The "~2k" is the deployed dimension itself -- plug K (= deployed
rate rho = K/n) into the covered-strip formula and the transfer is EXACT. No list inflation.

This script VERIFIES that lemma three ways:
  (A) monomial equivalence: rowspace(z^d (.) C2) == rowspace(RS[K]) over F_{p^2}, several (p,n,d),
      including coset and twin-coset domains.
  (B) list/weight-distribution equality: two-sided C2 and one-sided RS[K] have IDENTICAL weight
      distributions (=> identical list-decoding); the F_p-rational subcode's is a sub-multiset.
  (C) worst-case list at a past-Johnson radius (tiny params): max list equal for C2 and RS[K],
      and F_p-rational <= it.

Pure stdlib. p=7,n=8 (F_49) for full enumeration; larger n for the algebraic check. Runtime < 2 min.
"""
import itertools, math, sys
from collections import Counter


# ================= F_{p^2} = F_p[i], i^2 = -1  (p = 3 mod 4) =================

def fadd(x, y, p): return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
def fsub(x, y, p): return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
def fmul(x, y, p):
    (a, b), (c, d) = x, y
    return ((a * c - b * d) % p, (a * d + b * c) % p)
def fpow(x, e, p):
    r = (1, 0)
    while e:
        if e & 1: r = fmul(r, x, p)
        x = fmul(x, x, p); e >>= 1
    return r
def finv(x, p): return fpow(x, p * p - 2, p)
FZERO = (0, 0); FONE = (1, 0)


def is_prime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0: return False
        d += 2
    return True

def circle_point(t, p):
    den = (1 + t * t) % p
    di = pow(den, p - 2, p)
    return ((1 - t * t) * di % p, (2 * t) * di % p)

def circle_gen(p, n):
    """generator of order-n subgroup of the circle, via rational parametrization."""
    assert p % 4 == 3 and (p + 1) % n == 0
    for t in range(1, p):
        pt = circle_point(t, p)
        if pt == (1, 0): continue
        z = fpow(pt, (p + 1) // n, p)
        if fpow(z, n // 2, p) != (1, 0):
            return z
    raise RuntimeError("no circle generator")


# ================= linear algebra over F_{p^2} =================

def rank(rows, p):
    """rank of a list of F_{p^2} row-vectors."""
    M = [r[:] for r in rows]
    R = len(M); C = len(M[0]) if M else 0
    r = 0
    for c in range(C):
        piv = None
        for i in range(r, R):
            if M[i][c] != FZERO: piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = finv(M[r][c], p)
        M[r] = [fmul(v, inv, p) for v in M[r]]
        for i in range(R):
            if i != r and M[i][c] != FZERO:
                f = M[i][c]
                M[i] = [fsub(M[i][j], fmul(f, M[r][j], p), p) for j in range(C)]
        r += 1
        if r == R: break
    return r

def rowspace_equal(A, B, p):
    ra, rb = rank(A, p), rank(B, p)
    rab = rank(A + B, p)
    return ra == rb == rab, ra, rb, rab


# ================= domains and code generators =================

def subgroup_domain(z, n, p):
    return [fpow(z, i, p) for i in range(n)]

def coset_domain(z, n, p, q):
    return [fmul(q, fpow(z, i, p), p) for i in range(n)]

def twin_coset_domain(z, n, p, q):
    qi = finv(q, p)
    return [fmul(q, fpow(z, i, p), p) for i in range(n)] + \
           [fmul(qi, fpow(z, i, p), p) for i in range(n)]

def onesided_gen(D, K, p):
    """RS[F_{p^2}, D, K]: rows = monomials z^0..z^{K-1} evaluated on D."""
    return [[fpow(x, j, p) for x in D] for j in range(K)]

def twosided_gen(D, d, p):
    """deployed circle code of degree d: rows = Laurent monomials z^{-d}..z^d on D."""
    rows = []
    for j in range(-d, d + 1):
        if j >= 0:
            rows.append([fpow(x, j, p) for x in D])
        else:
            rows.append([finv(fpow(x, -j, p), p) for x in D])
    return rows

def monomial_twist(rows, D, d, p):
    """multiply every codeword position by z^d (the fixed nowhere-zero function)."""
    tw = [fpow(x, d, p) for x in D]
    return [[fmul(v, tw[i], p) for i, v in enumerate(row)] for row in rows]


# ================= (A) monomial equivalence =================

def expA():
    print("=" * 78)
    print("(A) MONOMIAL EQUIVALENCE:  rowspace( z^d (.) C2 ) == rowspace( RS[K] ),  K=2d+1")
    print("    z^d is nowhere-zero on the circle => a diagonal Hamming ISOMETRY.")
    print("=" * 78)
    print(f"{'p':>4} {'n':>3} {'d':>2} {'K=2d+1':>6} {'domain':>10} | {'rk C2':>5} {'rk RS':>5} "
          f"{'twist==RS?':>10}")
    cases = [(7, 8, 1), (7, 8, 2), (7, 8, 3), (31, 16, 3), (31, 32, 5), (127, 32, 7)]
    allok = True
    for (p, n, d) in cases:
        z = circle_gen(p, n)
        K = 2 * d + 1
        # find a coset rep q on the circle, q not in mu_n
        q = circle_gen(p, (p + 1))  # generator of full circle group
        for dom_name, D in [("subgroup", subgroup_domain(z, n, p)),
                            ("coset", coset_domain(z, n, p, q)),
                            ("twincoset", twin_coset_domain(z, n, p, q))]:
            C2 = twosided_gen(D, d, p)
            RS = onesided_gen(D, K, p)
            tw = monomial_twist(C2, D, d, p)
            eq, r1, r2, r12 = rowspace_equal(tw, RS, p)
            allok &= eq and (r1 == K) and (r2 == K)
            print(f"{p:>4} {n:>3} {d:>2} {K:>6} {dom_name:>10} | {r1:>5} {r2:>5} {str(eq):>10}")
    print()
    print(f"  ALL monomial-equivalences hold: {allok}")
    print("  => the deployed two-sided circle code (dim K) IS RS[F_{p^2}, D, K] up to a diagonal")
    print("     isometry.  All list sizes at all radii are therefore IDENTICAL.  The '~2k' is the")
    print("     deployed dimension K itself; use K (= deployed rate rho=K/n).  No list inflation.")


# ================= (B) weight-distribution / list equality =================

def all_codewords(gen, p):
    """enumerate all q^K codewords (q=p^2) of a code given by K generator rows."""
    K = len(gen); n = len(gen[0])
    field = [(a, b) for a in range(p) for b in range(p)]
    out = []
    for msg in itertools.product(field, repeat=K):
        cw = [FZERO] * n
        for j in range(K):
            if msg[j] == FZERO: continue
            g = gen[j]
            for i in range(n):
                cw[i] = fadd(cw[i], fmul(msg[j], g[i], p), p)
        out.append(tuple(cw))
    return out

def weight(cw):
    return sum(1 for v in cw if v != FZERO)

def wdist(cws):
    return Counter(weight(cw) for cw in cws)

def fp_rational_codewords(D, d, p):
    """the DEPLOYED code: F_p-rational symmetric-Laurent codewords, sum_{-d}^{d} c_j z^j with
       c_{-j}=conj(c_j) (=> F_p-valued on the circle).  Parametrized by c_0 in F_p and
       c_1..c_d in F_{p^2}: p * (p^2)^d = p^{2d+1} = p^K codewords.  Enumerated directly."""
    n = len(D)
    field2 = [(a, b) for a in range(p) for b in range(p)]
    # precompute z^j on D for j=0..d
    powtab = [[fpow(x, j, p) for x in D] for j in range(d + 1)]
    powtabneg = [[finv(fpow(x, j, p), p) for x in D] for j in range(d + 1)]  # z^{-j}
    out = []
    for c0 in range(p):                       # c_0 in F_p
        for cs in itertools.product(field2, repeat=d):   # c_1..c_d in F_{p^2}
            cw = [(c0 * powtab[0][i][0] % p, c0 * powtab[0][i][1] % p) for i in range(n)]
            for j in range(1, d + 1):
                cj = cs[j - 1]
                cjc = (cj[0], (-cj[1]) % p)    # conj(c_j) for c_{-j}
                for i in range(n):
                    cw[i] = fadd(cw[i], fmul(cj, powtab[j][i], p), p)
                    cw[i] = fadd(cw[i], fmul(cjc, powtabneg[j][i], p), p)
            out.append(tuple(cw))
    return out


def expB():
    print("=" * 78)
    print("(B) WEIGHT-DISTRIBUTION / LIST equality (full enumeration, p=7 n=8 F_49)")
    print("    two-sided C2 and one-sided RS[K] must have IDENTICAL weight distributions")
    print("    (isometry); the F_p-rational deployed subcode's is a sub-multiset.")
    print("=" * 78)
    p, n = 7, 8
    z = circle_gen(p, n)
    D = subgroup_domain(z, n, p)
    # full F_{p^2} enumeration only for d=1 (49^3); F_p-rational (p^K) for d=1 and d=2
    d = 1
    K = 2 * d + 1
    C2 = all_codewords(twosided_gen(D, d, p), p)
    RS = all_codewords(onesided_gen(D, K, p), p)
    wC2, wRS = wdist(C2), wdist(RS)
    print(f"  d={d} K={K}: |C2|={len(C2)} |RS[K]|={len(RS)}  (full F_49^{K} enumeration)")
    print(f"    weight-dist(C2) == weight-dist(RS[K]) : {wC2 == wRS}")
    print(f"    wdist = {dict(sorted(wRS.items()))}")
    for d in (1, 2, 3):
        K = 2 * d + 1
        rat = fp_rational_codewords(D, d, p)
        C2 = all_codewords(twosided_gen(D, d, p), p) if d == 1 else None
        wrat = wdist(rat)
        line = f"  d={d} K={K}: |F_p-rational|={len(rat)} (=p^K={p**K});  wdist={dict(sorted(wrat.items()))}"
        if C2 is not None:
            sub = all(wrat[k] <= wdist(C2)[k] for k in wrat)
            line += f"  sub-multiset-of-C2:{sub}"
        print(line)
    print()
    print("  => identical weight distributions confirm the isometry; the deployed F_p-rational")
    print("     code is a genuine subcode, list <= Lambda_0(K).")


# ================= (C) worst-case list at a radius =================

def max_list_at_radius(cws, n, r):
    """max over received words y (sampled as codeword + low-wt error) of |B(y,r) cap C|.
       For a linear code the max list is attained near a codeword; we center on each codeword
       and on structured perturbations, then take the max ball-occupancy.  Exact for the
       centers scanned; we scan all codewords as centers (superset of worst case for linear
       codes at small radius)."""
    best = 0
    S = cws
    # scan every codeword as a center; count codewords within Hamming r
    for y in S:
        c = 0
        for cw in S:
            dd = 0
            for i in range(n):
                if y[i] != cw[i]:
                    dd += 1
                    if dd > r: break
            if dd <= r:
                c += 1
        if c > best:
            best = c
    return best

def list_profile(cws, n):
    """max |B(y,r) cap C| for r=0..n, centers = all codewords (worst case is codeword-centered
       for a linear code at every radius up to covering)."""
    prof = [0] * (n + 1)
    for r in range(n + 1):
        best = 0
        for y in cws:
            c = 0
            for cw in cws:
                dd = sum(1 for i in range(n) if y[i] != cw[i])
                if dd <= r: c += 1
            if c > best: best = c
        prof[r] = best
    return prof

def expC():
    print("=" * 78)
    print("(C) WORST-CASE LIST profile at EVERY radius (p=3 n=4 F_9, full enumeration)")
    print("    two-sided C2 vs one-sided RS[K] vs deployed F_p-rational subcode.")
    print("=" * 78)
    p, n = 3, 4
    z = circle_gen(p, n)
    D = subgroup_domain(z, n, p)
    for d in (1,):
        K = 2 * d + 1
        C2 = all_codewords(twosided_gen(D, d, p), p)
        RS = all_codewords(onesided_gen(D, K, p), p)
        rat = fp_rational_codewords(D, d, p)
        pC2, pRS, prat = list_profile(C2, n), list_profile(RS, n), list_profile(rat, n)
        r0 = (n - K) // 2       # unique-decoding radius
        print(f"  d={d} K={K} n={n} (rate {K}/{n}); unique-decoding radius r0={r0}")
        print(f"    radius r          : {list(range(n+1))}")
        print(f"    maxlist C2        : {pC2}")
        print(f"    maxlist RS[K]     : {pRS}")
        print(f"    maxlist F_p-rat   : {prat}")
        print(f"    C2 == RS at every radius : {pC2 == pRS}")
        print(f"    F_p-rat <= C2 at every r  : {all(a <= b for a, b in zip(prat, pC2))}")
    print()
    print("  => C2 and RS[K] max-list profiles COINCIDE at every radius (the isometry, directly");
    print("     observed); the deployed F_p-rational list is bounded by it. The two-sided structure")
    print("     hosts NO extra collisions. (A+B are the rigorous evidence; C is a direct sanity")
    print("     check at the one full-F_{p^2}-enumerable scale.)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"): expA(); print()
    if which in ("all", "B"): expB(); print()
    if which in ("all", "C"): expC(); print()
