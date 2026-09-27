#!/usr/bin/env python3
r"""O026fa -- ONE GROUP, TWO ACTIONS: G_M = {k = 1 mod 2n/M} in (Z/2n)^x is the Galois group of Q(zeta_2n) over the horizon
field Q(zeta_{2n/M}); on the deep-hole fibre it is the deck group of the fold, on the polygon it is the twist s -> s^k; it
transports certificates between the lines over one folded point, the deck rotation with the same gamma and the twist with the
conjugate gamma; on the twist-stable lines (j = 0 mod M/2) at M >= 4 every bad gamma is twist-fixed, i.e. lies in the horizon
field; the locator at a deep hole is a unit times pi^{|S|}, so 1/gamma is integral away from 2   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 86.  Runtime ~1.5 min (engine runs at n = 32, exact Z[zeta_32]
arithmetic on samples).  omega = zeta^{n/M}; a polygon point zeta^a has degree a mod M/2 (the Kummer grading of Z[zeta_n] over
Z[zeta_{2n/M}]); tau_k is s -> s^k on the polygon; Cert(x, j) is the set of hole-completed certificates, a line with holes R
selects those containing R.

 (a) [P]+[T] The group, n = 32, M = 2, 4, 8: |G_M| = M; the orbit of one deep hole is the fibre; x is fixed; on the polygon G_M
     acts through a quotient of order M/2 (trivially at M = 2).
 (b) [P]+[T] Deck transport: rotating by omega maps the certificates of (x, j, R) onto those of (x, j, omega R) with the SAME
     gamma (M = 4, j = 6 and j = 3, rung 5).
 (c) [P]+[T] Twist transport: tau_k maps the certificates of (x, j, R) onto those of (x, kj, kR) (every line below).  On the
     twist-stable lines, M = 4 with j = 2, 4, 6 at rung 5, j = 6 at rungs 4 and 6, and M = 8 with j = 0 at rung 9, the image
     has the same gamma modulo q on EVERY certificate (27838, 567, 82871, 309181, 17818, 53): gamma is fixed by the twist.  On
     the lines with j != 0 mod M/2 (M = 4, j = 3; M = 8, j = 1) the twist phase moves and no gamma is kept (0 of 613, 0 of 79).
 (d) [P]+[T] prod_t P_S(u_t) has norm 2^{|S| M/2} exactly (every sampled certificate); prod_t L_S(u_t) has norm a power of 2 on
     every sampled certificate of a rotation stratum of period M (defect <= 2M - 2), and an odd part on some certificates of the
     reflection stratum of M = 2 (one sub-period certificate of M = 4 with an odd part was seen in a scratch sample).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; rng = random.Random(9)
    # (a)
    for M in (2, 4, 8):
        GM = [k for k in range(1, 2 * n, 2) if k % (2 * n // M) == 1]; e2 = M // 2
        holes = [d for d in range(2 * n) if (M * d) % (2 * n) == (2 * e2) % (2 * n)]
        assert len(GM) == M == len(holes) and sorted({(k * holes[0]) % (2 * n) for k in GM}) == holes and all((k * e2) % n == e2 for k in GM)
        assert len({tuple((k * s) % n for s in range(n)) for k in GM}) == M // 2
    print(f"(a) |G_M| = M, transitive on the deep holes, fixes x, acts on the polygon through order M/2  [{time.time()-t0:.0f}s]")
    # (b), (c)
    def census(M, R, j, a):
        gl, red = line(n, h, M, R, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl); assert len(C) == nc; return nb, C
    for j in (6, 3):
        nb, C = census(4, [0, 1, 2], j, 5); nb2, C2 = census(4, [8, 9, 10], j, 5)
        assert {frozenset((s + 8) % n for s in T): gm for T, gm in C.items()} == C2 and nb == nb2
    print(f"(b) deck rotation: certificates onto certificates with the same gamma (M = 4, j = 6, 3)  [{time.time()-t0:.0f}s]")
    for M, j, a, ncw, keepw in ((4, 6, 5, 82871, 82871), (4, 2, 5, 27838, 27838), (4, 4, 5, 567, 567), (4, 6, 4, 309181, 309181), (4, 6, 6, 17818, 17818),
                                (8, 0, 9, 53, 53), (4, 3, 5, 613, 0), (8, 1, 9, 79, 0)):
        R = list(range(M - 1)); nb, C = census(M, R, j, a); assert len(C) == ncw
        for k in sorted({kk % n for kk in range(1, 2 * n, 2) if kk % (2 * n // M) == 1} - {1}):
            nb2, C2 = census(M, [(k * r) % n for r in R], (k * j) % n, a); img = {frozenset((k * s) % n for s in T): gm for T, gm in C.items()}
            assert set(img) == set(C2) and nb == nb2 and sum(C2[T] == gm for T, gm in img.items()) == keepw, (M, j, a, k)
            assert ((k * j) % n == j) == (j % (M // 2) == 0)
        print(f"(c) M = {M}, j = {j}, rung {a}: every twist maps the {ncw} certificates onto certificates; same gamma on {keepw}  [{time.time()-t0:.0f}s]", flush=True)
    # (d)
    Z = lambda: [0] * h
    def norm(a_):
        Mx = [ns.mulmono(n, a_, i) for i in range(h)]; prev = 1; sign = 1
        for k in range(h - 1):
            if Mx[k][k] == 0:
                p = next((i for i in range(k + 1, h) if Mx[i][k]), None)
                if p is None: return 0
                Mx[k], Mx[p] = Mx[p], Mx[k]; sign = -sign
            for i in range(k + 1, h):
                for c in range(k + 1, h): Mx[i][c] = (Mx[i][c] * Mx[k][k] - Mx[i][k] * Mx[k][c]) // prev
            prev = Mx[k][k]
        return sign * Mx[h - 1][h - 1]
    def locator(S):
        P = [ns.mono(n, 0)]
        for s in S:
            new = [Z() for _ in range(len(P) + 1)]
            for k, c in enumerate(P): new[k + 1] = ns.add(new[k + 1], c); new[k] = ns.sub(new[k], ns.mulmono(n, c, s))
            P = new
        return P + [Z()] * (h + 8 - len(P))
    def det(Mat):
        if len(Mat) == 1: return Mat[0][0]
        out = Z()
        for c in range(len(Mat)):
            if any(Mat[0][c]):
                t = ns.mul(Mat[0][c], det([[Mat[r][cc] for cc in range(len(Mat)) if cc != c] for r in range(1, len(Mat))]))
                out = ns.add(out, t) if c % 2 == 0 else ns.sub(out, t)
        return out
    def fibre_norm(v, M, e2):
        Mat = [[Z() for _ in range(M)] for _ in range(M)]
        for c in range(M):
            for qq in range(M):
                Mat[(qq + c) % M][c] = ns.add(Mat[(qq + c) % M][c], v[qq] if qq + c < M else ns.mulmono(n, v[qq], e2))
        return det(Mat)
    def two_part(N):
        N = abs(N); v = 0
        while N and N % 2 == 0: N //= 2; v += 1
        return v, N
    for M, j, a, m_ in ((2, 7, 3, 300), (4, 6, 5, 300), (4, 3, 5, 100), (8, 1, 9, 12)):
        R = list(range(M - 1)); nb, C = census(M, R, j, a); mp = h // M - 1; e2 = M // 2; tab = Counter()
        for T in rng.sample(sorted(C, key=sorted), m_):
            S = sorted(T) + R; P = locator(S); Sc = Counter(S); K = Counter(Sc)
            for s in range(n // M):
                m = min(Sc[(s + t * (n // M)) % n] for t in range(M))
                for t in range(M): K[(s + t * (n // M)) % n] -= m
            Rm = [Z() for _ in range(M)]
            for k in range(len(S) + 1): Rm[k % M] = ns.add(Rm[k % M], ns.mulmono(n, P[k], e2 * (k // M)))
            L = [ns.add(P[k], ns.mulmono(n, P[k + M * mp], j)) for k in range(M)]
            assert two_part(norm(fibre_norm(Rm, M, e2))) == (len(S) * M // 2, 1)
            rot = sum((+K).values()) <= 2 * M - 2; pure = two_part(norm(fibre_norm(L, M, e2)))[1] == 1; assert pure or not rot; tab[(rot, pure)] += 1
        assert tab[(True, True)] > 0 and (M != 2 or tab[(False, False)] > 0)
        print(f"(d) M = {M}, j = {j}, rung {a}: locator norm 2^(|S| M/2) on {m_} sampled; ends norm a power of 2 on all {tab[(True, True)]} of period M; other strata: {tab[(False, True)]} pure, {tab[(False, False)]} with an odd part  [{time.time()-t0:.0f}s]", flush=True)
    print("OK -- the prize is not proved")
