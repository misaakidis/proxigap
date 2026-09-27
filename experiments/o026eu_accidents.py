#!/usr/bin/env python3
r"""O026eu -- THE ACCIDENTS OF RUNG 2: on the level-2 line an accident is a pair of distinct points of the unit circle -- the fibre
point z_f = -A(x)/B(x) and the ends point z_e = -L_0/L_1 -- that coincide modulo the prime; its equation is
|alpha| = |B(x)| |L_1| chord(z_f, z_e) in every conjugate picture, alpha = B(x) L_0 - A(x) L_1 in Z[zeta_32] nonzero and in the
prime; alpha is real up to a root of unity, lies in exactly the prime and its mirror, and accidents are prime-specific: the accident
sets at seven primes are pairwise disjoint, the structural set is common to all, the count falls like 1/r   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 83.  Runtime ~3 min (seven engine runs at rung 2 of the line
(32,16), M = 2, hole 0, e = 1, j = 7).  P = A(z^2) + z B(z^2) the locator of the hole-completed set S (15 points),
L = (P_0 + zeta^j P_14) + (P_1 + zeta^j P_15) z.  "Structural" = certificate at both q = 1179649 and q'' = 268435649 (300 sampled
ones are exactly zero in Z[zeta_32]); an accident at q'' that is also a certificate at q would be miscounted.

 (a) [T] At q = 1179649: 543512 certificates = 543321 structural + 191 accidents (151 distinct gamma); each accident has
     alpha != 0 exactly in Z[zeta_32] and alpha = 0 mod q.
 (b) [P]+[T] On all 191: both z_f and z_e are on the unit circle in each of the 16 conjugate pictures (angles multiplied by odd k),
     |alpha| = |B(x)| |L_1| |z_f - z_e| there, and the product over the pictures is |N(alpha)|; alpha = zeta^e conj(alpha); alpha lies
     in exactly the primes k = 1 and k = 31 above q (the prime and its mirror), so q^2 || N(alpha); N(alpha)/q^2 = 2^v * (odd
     square), the odd part 1 on 149; the coefficient mass is >= 132 (gate q^{1/8} = 5.74).
 (c) [T] Prime-specific: at r = 20129, 100129, 400033, 1179649, 1180577, 5000161, 268435649 the accidents number
     19620, 3349, 737, 191, 193, 42, 0; the structural set is contained in the certificates at every r and the accident sets are
     pairwise disjoint (21 pairs); #Bad = 17775, 25121, 25154, 24956, 24950, 24866, 24843.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, random, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import certs_at

q = 1179649; q2 = 268435649

def norm(a, n):
    h = n // 2; Mx = [ns.mulmono(n, a, i) for i in range(h)]; prev = 1; sign = 1
    for k in range(h - 1):
        if Mx[k][k] == 0:
            p = next((i for i in range(k + 1, h) if Mx[i][k]), None)
            if p is None: return 0
            Mx[k], Mx[p] = Mx[p], Mx[k]; sign = -sign
        for i in range(k + 1, h):
            for c in range(k + 1, h): Mx[i][c] = (Mx[i][c] * Mx[k][k] - Mx[i][k] * Mx[k][c]) // prev
        prev = Mx[k][k]
    return sign * Mx[h - 1][h - 1]

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; j = 7
    fW = [ns.add(a, ns.mulmono(n, b, j)) for a, b in zip(ns.E(n, 8, 0), ns.E(n, 8, 7))]; ex = ns.exact_line(n, h, 2, [0], ns.EV(n, 2, 8, 1), fW)
    primes = [20129, 100129, 400033, q, 1180577, 5000161, q2]; certs = {}; bad = {}; gam = {}
    for r in primes:
        assert r % n == 1 and all(r % p for p in range(2, int(r ** .5) + 1))
        g = ns.order_n_elt(n, r); (nb, nc), C = certs_at(n, h, 2, r, ns.reduce_line(ex, g, r), g); certs[r] = set(C); bad[r] = nb
        if r == q: gam = C
        print(f"r = {r}: #Bad {nb}, {nc} certificates  [{time.time()-t0:.0f}s]", flush=True)
    struct = certs[q] & certs[q2]; acc = {r: certs[r] - struct for r in primes}
    assert len(struct) == 543321 and all(struct <= certs[r] for r in primes)
    assert [len(acc[r]) for r in primes] == [19620, 3349, 737, 191, 193, 42, 0] and [bad[r] for r in primes] == [17775, 25121, 25154, 24956, 24950, 24866, 24843]
    assert all(not (acc[r] & acc[s]) for r in primes for s in primes if r < s)
    print(f"(c) structural set {len(struct)} common to all seven primes; accident sets pairwise disjoint; r x accidents = {[round(r * len(acc[r]) / 1e8, 2) for r in primes]} e8")
    # (a), (b)
    def alpha(T):
        U, W = ns.cert_vectors(n, 2, ex[0], ex[1], sum(1 << s for s in T)); return ns.sub(ns.mul(U[0], W[1]), ns.mul(U[1], W[0]))
    rng = random.Random(2); assert all(not any(alpha(T)) for T in rng.sample(sorted(struct, key=sorted), 300))
    g = ns.order_n_elt(n, q); pure = 0; masses = []
    def conj(a):
        r_ = [0] * h
        for e, c in enumerate(a):
            if c:
                k = (-e) % n
                if k >= h: r_[k - h] -= c
                else: r_[k] += c
        return r_
    def picture(T, k):
        w = lambda e: cmath.exp(2j * math.pi * ((e * k) % n) / n); P = [1 + 0j]
        for s in list(T) + [0]: P = [((P[i - 1] if i else 0) - w(s) * (P[i] if i < len(P) else 0)) for i in range(len(P) + 1)]
        P = P + [0] * (h - len(P)); x = w(1); A = sum(P[2 * i] * x ** i for i in range(8)); B = sum(P[2 * i + 1] * x ** i for i in range(8))
        return A, B, P[0] + w(j) * P[14], P[1] + w(j) * P[15]
    for T in sorted(acc[q], key=sorted):
        al = alpha(T); assert any(al) and ns.red(al, g, q) == 0
        assert [k for k in range(1, n, 2) if ns.red(al, pow(g, k, q), q) == 0] == [1, 31]
        assert any(ns.mulmono(n, conj(al), e) == al for e in range(n))
        N = abs(norm(al, n)); assert N % q ** 2 == 0 and (N // q ** 2) % q; c = N // q ** 2
        while c % 2 == 0: c //= 2
        assert math.isqrt(c) ** 2 == c; pure += c == 1; masses.append(ns.mass(al)); pr = 1.0
        for k in range(1, n, 2):
            A, B, L0, L1 = picture(T, k); zf = -A / B; ze = -L0 / L1
            assert abs(abs(zf) - 1) < 1e-9 and abs(abs(ze) - 1) < 1e-9 and abs(zf - ze) > 1e-6
            assert abs(abs(B * L0 - A * L1) - abs(B) * abs(L1) * abs(zf - ze)) < 1e-8; pr *= abs(B) * abs(L1) * abs(zf - ze)
        assert abs(pr / N - 1) < 1e-6
    assert pure == 149 and min(masses) == 132 and len({gam[T] for T in acc[q]}) == 151, (pure, min(masses))
    print(f"(a,b) {len(acc[q])} accidents at q, 151 gammas: two distinct points of the circle in all 16 pictures, |alpha| = |B||L1| chord, alpha real up to a root of unity, in the primes 1 and 31 only, N = 2^v q^2 (odd square), odd part 1 on {pure}; min mass {min(masses)}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
