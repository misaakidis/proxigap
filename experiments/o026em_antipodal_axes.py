#!/usr/bin/env python3
r"""O026em -- THE TWO ANTIPODAL AXES: the Fourier transform of each word of the structured line is a pair of points; the deep holes
+-u are antipodal on the polygon's circle, the ends spikes (syndrome indices 0 and n/2 - M) only look antipodal on the frequency
cycle (short by the period M); on the Riemann sphere both pairs are antipodal ({u, -u} on the equator, {0, inf} at the poles), the
Cayley map c(s) = (s - u)/(s + u) is the quarter-turn taking the first axis to the second, and the rung-3 certificate is
prod_{s in S} c(s) = c(z0) with z0 the ends point of section 78; free and dihedral are z0 at the two ends poles   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 79.  Runtime ~1 min (one engine run: (32,16,3), M = 2, j = 7).
chi(y) = y^{n/2} = +-1 is the sheet character, conj is s -> s^{-1} on roots of unity, a(z) = -1/conj(z) the antipodal map.

 (a) [P]+[T] The two words as waves on the polygon, N = n/2, for M = 2, 4, 8 and all 32 twists j: with c the hole polynomial,
         sum_l sw_l y^{-l} = c~(y) (1 + zeta^j chi(y) y^M),      sum_l su_l y^{-l} = c~(y) (1 - x^{D'} chi(y)) / (1 - x y^{-M}),
     c~(y) = sum_{t<M} c_{M-1-t} y^{-t}, x^{D'} = zeta^{n/4}; exact mod q on all 32 points.  The support of sw is the two blocks
     [0, M) and [n/2 - M, n/2): the spike pair (0, n/2 - M) is M short of antipodal on Z/n.
 (b) [P]+[T] c commutes with a (1000 random points over C, error < 1e-12), c(u) = 0, c(-u) = inf, c(0) = -1, c(inf) = 1, and
     conj(c(s)) = -c(s) exactly on the 32 polygon points (the polygon lies on the imaginary great circle).
 (c) [P]+[T] On the 55310 rung-3 certificates: prod c(s) = c(z0) on the 50305 with p1 != 0, and lambda = z0/u is fixed by the
     conjugation EXACTLY mod q on all of them (section 78 had this over C): the extra row is the reality of an even product of
     imaginary numbers.  prod c = 1 (z0 = inf) on the 5005 free ones; prod c = -1 iff z0 = 0 iff omega = -zeta^j, on 7981.
 (d) [P]+[T] c(-s) = 1/c(s), c(x/s) = -c(s), c(-x/s) = -1/c(s) exactly on the polygon; hence for |S| even the three images of S
     have product in {prod, 1/prod}, never -1/prod (checked on every certificate): no symmetry of the polygon exchanges the two
     ends poles.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q)
    r64 = next(pow(w, (q - 1) // 64, q) for w in range(2, q) if pow(pow(w, (q - 1) // 64, q), 32, q) == q - 1)
    u = next(pow(r64, k, q) for k in range(64) if pow(r64, 2 * k, q) == z(1)); ui = inv(u)
    # (a)
    pts = 0
    for M in (2, 4, 8):
        roots = list(range(M - 1)); x = z(M // 2); Dp = h // M; c = [1]
        for r in roots: c = [((c[k - 1] if k else 0) - z(r) * (c[k] if k < len(c) else 0)) % q for k in range(len(c) + 1)]
        assert pow(x, Dp, q) == z(n // 4)
        for j in range(n):
            _, (su, sw) = line(n, h, M, roots, 1, j, q)
            assert {l for l in range(h) if sw[l]} <= set(range(M)) | set(range(h - M, h)) and sw[0] and sw[h - M]
            for s in range(n):
                y = z(s); yi = inv(y); chi = pow(y, h, q); hole = sum(c[M - 1 - t] * pow(yi, t, q) for t in range(M)) % q
                W = sum(sw[l] * pow(yi, l, q) for l in range(h)) % q; U = sum(su[l] * pow(yi, l, q) for l in range(h)) % q
                assert W == hole * (1 + z(j) * chi * pow(y, M, q)) % q
                assert U * ((1 - x * pow(yi, M, q)) % q) % q == hole * (1 - z(n // 4) * chi) % q; pts += 1
    assert pts == 3 * 32 * 32
    print(f"(a) both words in closed form on {pts} (M, j, point) triples; ends spikes at 0 and n/2 - M  [{time.time()-t0:.0f}s]")
    # (b)
    uc = cmath.exp(2j * math.pi / 64); cay = lambda s: (s - uc) / (s + uc); anti = lambda s: -1 / s.conjugate(); rng = random.Random(3)
    assert max(abs(cay(anti(s)) - anti(cay(s))) for s in (complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(1000))) < 1e-12
    assert abs(cay(uc)) < 1e-15 and abs(cay(0j) + 1) < 1e-15 and abs(cay(1e18 + 0j) - 1) < 1e-15
    cq = lambda s: (s - u) * inv((s + u) % q) % q; cqb = lambda s: (inv(s) - ui) * inv((inv(s) + ui) % q) % q
    assert all((cq(z(k)) + cqb(z(k))) % q == 0 for k in range(n))
    print(f"(b) c commutes with the antipodal map; the polygon is on the imaginary great circle (exact)  [{time.time()-t0:.0f}s]")
    # (c), (d)
    gl, red = line(n, h, 2, [0], 1, 7, q); (nb, nc), C = certs_at(n, h, 3, q, red, gl); zj = z(7); x = z(1); assert nc == 55310
    assert all(cq((q - z(k)) % q) == inv(cq(z(k))) and cq(x * z(-k) % q) == (q - cq(z(k))) % q
               and cq((q - x * z(-k)) % q) == (q - inv(cq(z(k)))) % q for k in range(n))
    ok = real = free = pole0 = sym = generic = 0
    for T in C:
        S = sorted(T) + [0]; om = 1; p1 = 0; p1b = 0; pr = 1
        for s in S: om = om * z(s) % q; p1 = (p1 + z(s)) % q; p1b = (p1b + z(-s)) % q; pr = pr * cq(z(s)) % q
        imgs = []
        for f in (lambda s: (s + h) % n, lambda s: (1 - s) % n, lambda s: (1 - s + h) % n):
            pi = 1
            for s in S: pi = pi * cq(z(f(s))) % q
            imgs.append(pi)
        assert imgs[0] == inv(pr) and imgs[1] == pr and imgs[2] == inv(pr); sym += 1
        generic += (q - inv(pr)) % q not in (pr, inv(pr))
        if p1 == 0: free += 1; assert pr == 1; continue
        z0 = (1 + zj * inv(om)) % q * inv(p1b) % q; z0b = (1 + inv(zj) * om) % q * inv(p1) % q
        assert pr * ((z0 + u) % q) % q == (z0 - u) % q; ok += 1
        assert (z0 * ui - z0b * u) % q == 0; real += 1
        assert (z0 == 0) == (om == (q - zj) % q) == (pr == q - 1); pole0 += z0 == 0
    assert (ok, real, free, pole0, sym) == (50305, 50305, 5005, 7981, 55310) and generic == 55310, (ok, real, free, pole0, sym, generic)
    print(f"(c) prod c(s) = c(z0) on {ok}, lambda = z0/u conjugation-fixed mod q on {real}; z0 = inf on {free} (prod = 1), z0 = 0 on {pole0} (prod = -1)")
    print(f"(d) half-turn inverts, axis mirror fixes, perpendicular mirror inverts the product on all {sym}; -1/prod is never reached ({generic})  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
