#!/usr/bin/env python3
"""o026ym_crystal_frontier.py -- crystal strata of the MCA landscape (round note §227;
working note notes/ROUTE_B_QUENCHED_FIELDS_20261026.md, sections B.11, B.15-B.19).

Runtime: about 10 s, stdlib only.

CLAIMS (each an assert):
 (a) [P]+[T] MDS universality of the first two replica moments (B.11.1). For the syndrome geometry of B.1
     (bad gamma of a line <-> points where the projective line P(Pi) meets the planes P(K_E), K_E spanned by e
     parity-check columns), the number of 2-planes Pi meeting K_E in exactly a point is N_1 = [e]([r-1]-[e-1]),
     and for two e-sets with |E cap E'| = j, d = max(2e-r, j):
        N_2^dist = ([e]-[d])^2 (two distinct meeting points),  N_2^same = [d]([r-1]-2[e-1]+[d-1]) (one shared point),
     [x] = (p^x-1)/(p-1). Checked by brute force over all 2-planes of F_7^4 for RS[F_7, D, 2] (r = 4) at e = 2 and
     e = 3, on two evaluation sets D (mu_6 = F_7^*, and {0,..,5}); the totals Z_1, Z_2 agree between the two sets.
 (b) [T] The clique crystal (B.15): log2 C(128,63) = 124.15, log2 C(256,127) = 251.7; the largest folded size n'
     (even, as folded sizes are) with log2 C(n', n'/2 - 1) <= log2 q - 128 is 130 at log2 q = 254.857 (BLS12-381) and 128
     at 253.6 (BN254; the working note's 129 was a continuous reading);
     rounding n/n'_max up to a power of two gives M = 8192 for both, i.e. a* = M + 1 = 8193.
 (c) [T] The rotation (comb) stratum (B.17a): census log2(V_rot/N), V_rot = sum_{z>=d, z=d mod 2} C(h,z) 2^(h-z),
     h = N/2, d = |N(1-rho) - 2 - h|: 193.88 / 93.44 (rho 1/2, N 256/128), 182.51 / 87.93 (1/4), 129.29 / 62.73
     (1/8), 81.69 / 165.90 (1/16, N 256/512); against the budget 126.857 the last attacked rung is 8192, 8192,
     8192, 4096. The rho = 1/8 row is attacked iff log2 q < 257.29 at lambda = 128 (B.19.1).
 (d) [T] Cross-skeleton sharing (B.19.2), from the committed summaries of round note §181
     (notes/o026_scripts/klein_census_20261020/buckets64.txt, (64,32,3)): 3 865 732 032 certificates,
     1 686 268 908 distinct gamma; 93.62 % of gamma come from one skeleton; mean skeletons per gamma >= 1.1099
     (">64" counted as 65); certificate multiplicities 1, 2, 4, 8 cover 0.943 of gamma. At (32,16,3), o026gb G6:
     1144 skeleton incidences on 1030 gamma, 1.1107.
 (e) [D] The random-plane (REM) frontier (B.3, B.6): the smallest a with log2 C(2^20, 2^19 - a) + 128 <= a log2 q is
     4115 at log2 q = 254.857; log2 q/(log2 q - 128) = 2.009.
 (f) [T] Constants of the prime-averaged transfer (B.16.3; prior result: round note §178(c)/§180): 71*128 = 9088,
     floor(9088/254) = 35, log2(2^254/(2^19 ln 2^254)) = 227.5.
The prize is not proved.
"""
import itertools
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BUCKETS = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'klein_census_20261020', 'buckets64.txt')


# ---------------------------------------------------------------- (a) brute force over F_p
def rank_mod(rows, p):
    M = [list(r) for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def parity_check(points, k, p):
    # H with H G^T = 0, G the k x n Vandermonde generator: kernel of G, as rows
    n = len(points); G = [[pow(x, i, p) for x in points] for i in range(k)]
    # row-reduce G and read off a kernel basis
    M = [row[:] for row in G]; piv = []; rk = 0
    for c in range(n):
        pr = next((i for i in range(rk, k) if M[i][c] % p), None)
        if pr is None: continue
        M[rk], M[pr] = M[pr], M[rk]; inv = pow(M[rk][c], p - 2, p); M[rk] = [x * inv % p for x in M[rk]]
        for i in range(k):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; H = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-M[i][fc]) % p
        H.append(v)
    return H  # r x n

def proj_points(r, p):
    pts = []
    for v in itertools.product(range(p), repeat=r):
        nz = next((x for x in v if x), 0)
        if nz == 1: pts.append(v)
    return pts

def two_planes(r, p):
    # all 2-dim subspaces of F_p^r, each as the list of its p+1 normalized projective points
    pts = proj_points(r, p); idx = {v: i for i, v in enumerate(pts)}; seen = set(); planes = []
    def norm(v):
        nz = next(x for x in v if x); inv = pow(nz, p - 2, p); return tuple(x * inv % p for x in v)
    for i, u in enumerate(pts):
        for v in pts[i + 1:]:
            S = frozenset([idx[u]] + [idx[norm(tuple((a * u[t] + v[t]) % p for t in range(r)))] for a in range(p)])
            if S not in seen: seen.add(S); planes.append(S)
    return pts, planes

def qint(x, p):
    return (p ** x - 1) // (p - 1) if x > 0 else 0

def check_moments(points, k, e, p, pts, planes):
    n = len(points); H = parity_check(points, k, p); r = len(H)
    cols = [[H[i][c] for i in range(r)] for c in range(n)]
    Es = list(itertools.combinations(range(n), e))
    inK = []
    for E in Es:
        base = [cols[c] for c in E]; rb = rank_mod(base, p)
        inK.append(frozenset(i for i, v in enumerate(pts) if rank_mod(base + [list(v)], p) == rb))
    meet = [[(len(P & K)) for K in inK] for P in planes]          # 1 = meets in a point, p+1 = contained
    N1f = qint(e, p) * (qint(r - 1, p) - qint(e - 1, p))
    Z1 = 0; Z2w = 0; Z2pt = 0
    for a, E in enumerate(Es):
        assert sum(1 for P in range(len(planes)) if meet[P][a] == 1) == N1f
        Z1 += N1f
        for b, F in enumerate(Es):
            if a == b: continue
            j = len(set(E) & set(F)); d = max(2 * e - r, j)
            dist = qint(e, p) - qint(d, p); same = qint(d, p) * (qint(r - 1, p) - 2 * qint(e - 1, p) + qint(d - 1, p))
            both = [P for P in range(len(planes)) if meet[P][a] == 1 and meet[P][b] == 1]
            nsame = sum(1 for P in both if planes[P] & inK[a] == planes[P] & inK[b])
            assert nsame == same and len(both) - nsame == dist * dist, (E, F, nsame, same, len(both))
            Z2w += dist * dist + same; Z2pt += dist * dist
    return Z1, Z2w, Z2pt

def claim_a():
    p, r, k = 7, 4, 2
    pts, planes = two_planes(r, p)
    assert len(planes) == (p ** 4 - 1) * (p ** 4 - p) // ((p ** 2 - 1) * (p ** 2 - p)) == 2850
    out = {}
    for e in (2, 3):
        res = [check_moments(D, k, e, p, pts, planes) for D in ([pow(3, i, 7) for i in range(6)], list(range(6)))]
        assert res[0] == res[1], res
        out[e] = res[0]
    print("(a) PASS  N_1, N_2^dist, N_2^same closed forms exact over all 2850 planes of F_7^4; (Z_1, Z_2, Z_2^pt) =", out,
          "on both evaluation sets")


# ---------------------------------------------------------------- (b)-(f)
def lc(n, k):
    return math.log2(math.comb(n, k))

def claim_b():
    assert round(lc(128, 63), 2) == 124.15 and round(lc(256, 127), 1) == 251.7
    res = []
    for lq in (254.857, 253.6):
        budget = lq - 128
        nmax = max(m for m in range(8, 400, 2) if lc(m, m // 2 - 1) <= budget)
        M = 1 << math.ceil(math.log2(2 ** 20 / nmax)); res.append((nmax, M))
    assert res == [(130, 8192), (128, 8192)], res
    print("(b) PASS  log2 C(128,63) = %.2f, log2 C(256,127) = %.1f; n'_max, M = %s" % (lc(128, 63), lc(256, 127), res))
    return res

def vrot(N, rho):
    h = N // 2; Y = int(N * (1 - rho)) - 2; d = abs(Y - h)
    return sum(math.comb(h, z) * 2 ** (h - z) for z in range(d, h + 1) if (z - d) % 2 == 0)

def claim_c():
    tab = {(0.5, 256): 193.88, (0.5, 128): 93.44, (0.25, 256): 182.51, (0.25, 128): 87.93,
           (0.125, 256): 129.29, (0.125, 128): 62.73, (0.0625, 256): 81.69, (0.0625, 512): 165.90}
    for (rho, N), want in tab.items():
        got = math.log2(vrot(N, rho) / N); assert abs(got - want) < 0.006, (rho, N, got)
    budget = 254.857 - 128; last = []
    for rho in (0.5, 0.25, 0.125, 0.0625):
        Ms = [M for M in (8192, 4096, 2048) if math.log2(vrot(2 ** 20 // M, rho) / (2 ** 20 // M)) > budget]
        last.append(2 * max(Ms))
    assert last == [8192, 8192, 8192, 4096], last
    thr = math.log2(vrot(256, 0.125) / 256) + 128; assert abs(thr - 257.29) < 0.006
    print("(c) PASS  rotation census table reproduced; last attacked rungs", last, "; rho=1/8 attacked iff log2 q < %.2f" % thr)

def claim_d():
    R = D = 0; sh = {}; ch = {}
    for line in open(BUCKETS):
        a, b, c = line.split('|'); r, d = map(int, a.split()); R += r; D += d
        for k, v in re.findall(r'(>?\d+):(\d+)', b): ch[k] = ch.get(k, 0) + int(v)
        for k, v in re.findall(r'(>?\d+):(\d+)', c):
            kk = 65 if k.startswith('>') else int(k); sh[kk] = sh.get(kk, 0) + int(v)
    assert (R, D) == (3865732032, 1686268908)
    single = sh[1] / D; mean = sum(k * v for k, v in sh.items()) / D
    pow2 = sum(ch[k] for k in ('1', '2', '4', '8')) / D
    assert round(single, 4) == 0.9362 and mean >= 1.1099 and round(pow2, 3) == 0.943, (single, mean, pow2)
    assert round(1144 / 1030, 4) == 1.1107
    print("(d) PASS  (64,32,3): single-skeleton %.4f, mean skeletons/gamma >= %.4f, multiplicities 1,2,4,8 cover %.3f; "
          "(32,16,3): 1144/1030 = %.4f" % (single, mean, pow2, 1144 / 1030))

def claim_e():
    n = 2 ** 20; lq = 254.857
    lcb = lambda a: (math.lgamma(n + 1) - math.lgamma(n // 2 - a + 1) - math.lgamma(n // 2 + a + 1)) / math.log(2)
    a = next(a for a in range(1, 10000) if lcb(a) + 128 <= a * lq)
    assert a == 4115, a
    assert round(lq / (lq - 128), 3) == 2.009
    print("(e) PASS  a_REM = %d, log2 q/(log2 q - 128) = %.3f" % (a, lq / (lq - 128)))

def claim_f():
    assert 71 * 128 == 9088 and 9088 // 254 == 35
    lpi = 254 - 19 - math.log2(254 * math.log(2)); assert round(lpi, 1) == 227.5
    print("(f) PASS  9088 = 71*128, floor(9088/254) = 35, log2 Pi_X = %.2f" % lpi)


if __name__ == '__main__':
    claim_a(); claim_b(); claim_c(); claim_d(); claim_e(); claim_f()
    print("ALL PASS. The prize is not proved.")
