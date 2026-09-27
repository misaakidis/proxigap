#!/usr/bin/env python3
r"""O026eo -- MOMENTS, NOT COEFFICIENTS: the ends polynomial of S is its moment polynomial
    L_S(z) = omega(S) conj(Q_{M-1})(z) + zeta^j z^{M-2} Q_{M-2}(1/z),    Q_k(w) = sum_{i<=k} (-1)^i e_i(S) w^i,
the level-M certificate is the one divisibility (z^M - x) | P_S + gamma L_S, and at M = 2 it is two real equations in the direction
and length of the centroid and the tangent product from the deep hole   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 80.  Runtime ~2 min (engine runs: (32,16,3) M = 2 j = 7;
(32,16,5) M = 4 j = 6; (32,16,9) M = 8 j = 1).  S is the hole-completed set, |S| = n/2 - 2, conj is s -> s^{-1}.

 (a) [P]+[T] The moment form of L = P_low + zeta^j P_top (self-inversive locator, P_k = omega conj(P_{|S|-k}), |S| even) and the
     divisibility with the engine's own gamma, on every certificate: 55310 (M = 2), 82871 (M = 4), 79 (M = 8).
 (b) [P]+[T] Periodic sets S = cosets of mu_M + K with |K| < M: L is proportional to P_K (the cosets have e_i = 0 for 0 < i < M):
     5005 (M = 2, K empty, L constant), 613 (M = 4), 79 (M = 8).  The pinned stratum of M = 2 has |K| = M = 2 and is NOT of this form:
     there the fibre sees K (section 78.2), while the one moment point is z0.
 (c) [P]+[T] M = 2 over C, psi = pi/32 the deep-hole angle, Delta = theta_j - theta_omega, T(S) = prod_s tan((psi - theta_s)/2):
       (i)  arg p1 = psi - Delta/2 (mod pi);   (ii) T(S) = (1 - lambda)/(1 + lambda), lambda = 2 cos(Delta/2)/l,
     l the signed length of p1 along e^{i(psi - Delta/2)}, on all 50305 certificates with p1 != 0 (lambda = z0/u does not depend on
     the branch of Delta/2; the sign of l alone does).  T = -1 on the 5005 free ones, T = 1 on the 7981 with omega = -zeta^j.
     Branch-free census of lambda: lambda > 0 on 25887, = 0 on 7981, < 0 on 16437; |lambda| < 1 (T > 0, the moment point inside the
     circle) on 28570, |lambda| > 1 on 21735.  With Delta = theta_j - theta_omega unreduced, theta_omega in [0, 2 pi): l > 0 on 27103,
     l < 0 on 23202.
 (d) [P]+[T] The butterfly on moments: p_{2k}(S) = p_k(S^2), the even moments are the moments of the horizon set; in records,
     e(S)(z) e(S)(-z) = e(S^2)(-z^2) with e(S)(z) = prod (1 + s z), checked on 2000 certificates.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q)
    def esym(vals, kmax):
        e = [1] + [0] * kmax
        for v in vals:
            for k in range(kmax, 0, -1): e[k] = (e[k] + v * e[k - 1]) % q
        return e
    # (a), (b)
    want = {2: (7, 3, 55310, 5005), 4: (6, 5, 82871, 613), 8: (1, 9, 79, 79)}; C2 = None
    for M, (j, a, ncw, perw) in want.items():
        roots = list(range(M - 1)); gl, red = line(n, h, M, roots, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl)
        zj = z(j); x = z(M // 2); assert nc == ncw; per = 0
        if M == 2: C2 = C
        for T, gm in C.items():
            S = sorted(T) + roots; assert len(S) == h - 2
            P = poly_from_roots(S, g, q); P = P + [0] * (h - len(P)); L = [(P[k] + zj * P[h - M + k]) % q for k in range(M)]
            e = esym([z(s) for s in S], M); eb = esym([z(-s) for s in S], M); om = P[0]; Lm = [om * (-1) ** k * eb[k] % q for k in range(M)]
            for i in range(M - 1): Lm[M - 2 - i] = (Lm[M - 2 - i] + zj * (-1) ** i * e[i]) % q
            assert L == Lm
            R = [0] * M
            for k, c in enumerate(P): R[k % M] = (R[k % M] + c * pow(x, k // M, q)) % q
            assert all((R[k] + gm * L[k]) % q == 0 for k in range(M))
            Sc = Counter(S); K = Counter(Sc)
            for s in range(n // M):
                m = min(Sc[(s + t * (n // M)) % n] for t in range(M))
                for t in range(M): K[(s + t * (n // M)) % n] -= m
            Kl = list((+K).elements())
            if len(Kl) < M:
                per += 1; PK = poly_from_roots(Kl, g, q); PK = PK + [0] * (M - len(PK))
                assert all((L[b] * PK[c] - L[c] * PK[b]) % q == 0 for b in range(M) for c in range(M))
        assert per == perw, (M, per)
        print(f"(a,b) M = {M}: moment form and (z^M - x) | P + gamma L on all {nc} certificates; {per} periodic with |K| < M, L prop. to P_K  [{time.time()-t0:.0f}s]")
    # (c)
    wc = lambda k: cmath.exp(2j * math.pi * k / n); psi = 2 * math.pi / 64; uc = cmath.exp(1j * psi); tj = 2 * math.pi * 7 / n
    n1 = free = dih = 0; lam_sign = Counter(); inside = Counter(); ori = Counter()
    for T in C2:
        S = sorted(T) + [0]; p1 = sum(wc(s) for s in S); om = wc(sum(S)); Tt = 1.0
        for s in S: Tt *= math.tan((psi - 2 * math.pi * s / n) / 2)
        if abs(p1) < 1e-9: free += 1; assert abs(Tt + 1) < 1e-7; continue
        Dl = tj - 2 * math.pi * (sum(S) % n) / n; ell = p1 / cmath.exp(1j * (psi - Dl / 2)); assert abs(ell.imag) < 1e-9; ell = ell.real
        lam = 2 * math.cos(Dl / 2) / ell; assert abs(Tt * (1 + lam) - (1 - lam)) < 1e-7; n1 += 1
        assert abs(lam - ((1 + wc(7) * om.conjugate()) / p1.conjugate() / uc).real) < 1e-9
        if abs(lam) < 1e-9: dih += 1; assert abs(Tt - 1) < 1e-7
        lam_sign[0 if abs(lam) < 1e-9 else (1 if lam > 0 else -1)] += 1; inside[abs(lam) < 1] += 1; ori[ell > 0] += 1
    assert (n1, free, dih) == (50305, 5005, 7981) and dict(lam_sign) == {1: 25887, 0: 7981, -1: 16437}, (n1, free, dih, lam_sign)
    assert dict(inside) == {True: 28570, False: 21735} and dict(ori) == {True: 27103, False: 23202}, (inside, ori)
    print(f"(c) the two real equations on {n1}; T = -1 on {free} free, T = 1 on {dih}; lambda >0/=0/<0: 25887/7981/16437; inside {inside[True]}; l > 0 on {ori[True]}  [{time.time()-t0:.0f}s]")
    # (d)
    for T in list(C2)[:2000]:
        S = sorted(T) + [0]; E = esym([z(s) for s in S], len(S)); E2 = esym([z(2 * s) for s in S], len(S)); prod = [0] * (2 * len(S) + 1)
        for a_, ea in enumerate(E):
            for b_, eb_ in enumerate(E): prod[a_ + b_] = (prod[a_ + b_] + ea * eb_ * (-1) ** b_) % q
        assert all(prod[2 * k + 1] == 0 and prod[2 * k] == (-1) ** k * E2[k] % q for k in range(len(S))) and prod[2 * len(S)] == (-1) ** len(S) * E2[len(S)] % q
    print(f"(d) e(S)(z) e(S)(-z) = e(S^2)(-z^2) on 2000 certificates  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
