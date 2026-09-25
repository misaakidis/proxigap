#!/usr/bin/env python3
r"""O026dx -- THE VECTOR / VERTEX READING: antipodal pairs are vectors summing to zero (the block is transparent) and enter
through the sum of their angles (the pin); mirror pairs of the odd lift are vectors whose resultants are all collinear along
the odd axis, with signed lengths 2 sin(theta - vartheta/2); the ends functional sees the SUM of the resultants and the
evaluation functional their PRODUCT, so gamma is a product over a sum of collinear vectors; each mirror pair flips the sign of
the chord product between the two deep holes; the Klein-four rectangle's six options have a (sum, product) table that
separates the two lifts; the horizon splits as block-angles + p . axis, and the pin selects the split   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 64.  Runtime ~1 min.

Setting: (32,16,3), hole 0, e = 1: at M = 2, e' = e = 1, x = zeta (angle vartheta = 2 pi/32), deep holes
+-u = +-zeta_64 (angle pi/32), odd axis c = e' + n/2 = 17 (angle 17 pi/32), even axis c = 1 (angle pi/32, through +-u).

 (a) [P] RESULTANTS.  For the odd-lift mirror pair {s, -x/s}:  s + (-x/s) = 2 i e^{i vartheta/2} sin(theta_s - vartheta/2):
     collinear along the odd axis for every pair (checked over C on all 16 pairs); an antipodal pair sums to zero.
 (b) [P] THE SIGN FLIP.  (u - s)(u + x/s) = -(-u - s)(-u + x/s): each mirror pair flips the sign of the chord product between
     u and -u, so P(u) = (-1)^p P(-u) on a residual of p pairs -- hidden phase iff p odd (checked mod q on every dihedral
     certificate, and per pair over C).
 (c) [P] SUM AND PRODUCT.  F = prod_j (z^2 - w_j z - x):  F_1 = -(-x)^{p-1} sum_j w_j  and  F_o(x) = -x^{(p-1)/2} prod_j w_j,
     so the ends see the sum of the resultants and the evaluation their product, and
         gamma = -zeta^{c p - m' - n/2} E(x) prod_j w_j / (x^{(p-1)/2} sum_j w_j)          (section 52.2 in vectors).
     Checked mod q on all 6520 non-periodic certificates.
 (d) [T] THE RECTANGLE TABLE.  For the Klein-four orbit {v, -v, v', -v'} (v' the reflection of v in the odd axis):
     diameter {v,-v}: sum 0, product -v^2;  odd-lift side {v, v'}: sum along the odd axis, product zeta^c;  even-lift side
     {v, -v'}: sum perpendicular to the odd axis, product -zeta^c;  full rectangle: sum 0, product zeta^{2c}.  The two lifts
     are told apart by the direction of the resultant (and by the sign of the product).  Checked over C on all 8 orbits.
 (e) [T] THE HORIZON SPLIT.  omega(S) = omega(block) + p c  with  omega(block) = 2 sum(pair reps) + (#pairs) n/2;  the pin
     omega(S) = m' + n/2 therefore fixes the block's angle sum to m' + n/2 - p c.  Verified on all 5992 dihedral certificates
     (hole outside T), and it explains the empty (0,14) stratum at e = 3: a pure 7-pair mirror set about c = 19 has horizon
     7 . 19 = 5 != 23.
 (f) [T] MAGNETISATION.  The residual's total resultant sum_j w_j must be nonzero (F_1 != 0, else every W vanishes).  Over all
     odd-p residuals about c = 17 (p = 3, 5, 7 from the 16 pairs) the sum of the signed lengths never vanishes: 0 of 11440 +
     4368 + 560.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, itertools, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul, polydiv, ev

if __name__ == "__main__":
    t0 = time.time(); n, N, a, M, r, e = 32, 16, 3, 2, 0, 1; h = 16; c = (e + h) % n
    g, mp, red, (nbad, ncert), C = build(n, N, a, M, [r], e); x = pow(g, e, Q); vt = 2 * math.pi * e / n
    ang = lambda s: 2 * math.pi * s / n; vec = lambda s: cmath.exp(1j * ang(s))
    # (a) resultants collinear along the odd axis; (d) the rectangle table
    axis = cmath.exp(1j * (vt / 2 + math.pi / 2))
    for s in range(n):
        w = vec(s) + vec((c - s) % n); pred = 2j * cmath.exp(1j * vt / 2) * math.sin(ang(s) - vt / 2)
        assert abs(w - pred) < 1e-9 and abs((w / axis).imag) < 1e-9 and abs(vec(s) + vec((s + h) % n)) < 1e-9
    for s in range(n):
        v, mv, vp, mvp = vec(s), vec((s + h) % n), vec((c - s) % n), vec((c - s + h) % n)
        assert abs(v + mv) < 1e-9 and abs(v * mv + v * v) < 1e-9                                  # diameter: sum 0, product -v^2
        assert abs(((v + vp) / axis).imag) < 1e-9 and abs(v * vp - cmath.exp(1j * ang(c))) < 1e-9  # odd side: along axis, product zeta^c
        assert abs(((v + mvp) / axis).real) < 1e-9 and abs(v * mvp + cmath.exp(1j * ang(c))) < 1e-9  # even side: perpendicular, product -zeta^c
        assert abs(v + mv + vp + mvp) < 1e-9 and abs(v * mv * vp * mvp - cmath.exp(2j * ang(c))) < 1e-9
    print("(a),(d) resultants of odd-lift pairs collinear along the odd axis; rectangle table (sum, product) verified on all orbits  [{:.0f}s]".format(time.time() - t0))
    # (b),(c),(e) on the dihedral certificates
    per = lambda S, m: all(((y + n // m) % n) in S for y in S)
    ok_b = ok_c = ok_e = 0; nonper = 0; zeta = lambda k: pow(g, k % n, Q)
    for T, gm in C:
        S = sorted(T) + [r]; cnt = Counter(S); E = [1]; used = Counter(); reps = []
        for b in range(h):
            for _ in range(min(cnt[b], cnt[b + h])):
                E = polymul(E, [(-zeta(2 * b)) % Q, 0, 1]); used[b] += 1; used[b + h] += 1; reps.append(b)
        resid = [s for s, k in cnt.items() for _ in range(k - used[s])]; p = len(resid) // 2
        if p <= 1: continue
        nonper += 1
        P = poly_from_roots(S, g); F = polydiv(P, E)
        pairs = []; left = Counter(resid)
        for s in sorted(left):
            while left[s] and left[(c - s) % n] and (s != (c - s) % n or left[s] >= 2):
                pairs.append(s); left[s] -= 1; left[(c - s) % n] -= 1
        assert len(pairs) == p and not any(left.values())
        w = [(zeta(s) - x * pow(zeta(s), Q - 2, Q)) % Q for s in pairs]
        sw = sum(w) % Q; pw = 1
        for wi in w: pw = pw * wi % Q
        # (c) F_1 = (-x)^{p-1} sum w ; F_o(x) = x^{(p-1)/2} prod w ; gamma
        Fo = [F[2 * i + 1] for i in range(p)]
        ok_c += (F[1] == (-pow((-x) % Q, p - 1, Q) * sw) % Q) and (ev(Fo, x) == (-pow(x, (p - 1) // 2, Q) * pw) % Q) and \
                (gm == (-zeta(c * p - mp - h) * ev([E[2 * i] for i in range(len(E) // 2 + 1)], x) * pw * pow(pow(x, (p - 1) // 2, Q) * sw % Q, Q - 2, Q)) % Q)
        # (b) P(u) = (-1)^p P(-u) on the residual: the sign flip per pair, in F_e(x) = 0 form (p odd => F_e(x) = 0)
        Fe = [F[2 * i] for i in range(p + 1)]; ok_b += (ev(Fe, x) == 0) == (p % 2 == 1)
        # (e) horizon split: omega(S) = 2 sum reps + (#pairs) h + p c  == m' + h
        if r not in T: ok_e += ((2 * sum(reps) + len(reps) * h + p * c) % n == (mp + h) % n) and (sum(S) % n == (mp + h) % n)
    assert nonper == 6520 and ok_c == 6520 and ok_b == 6520 and ok_e == 5992, (nonper, ok_c, ok_b, ok_e)
    print(f"(b),(c),(e) sign flip, sum/product functionals, gamma, and the horizon split hold on all {nonper} non-periodic certificates  [{time.time()-t0:.0f}s]")
    # (f) magnetisation never vanishes over all odd-p residuals about c = 17
    reps_all = [s for s in range(n) if s < (c - s) % n]; assert len(reps_all) == 16
    zeros = 0; total = 0
    for p in (3, 5, 7):
        for ch in itertools.combinations(reps_all, p):
            total += 1; zeros += abs(sum(math.sin(ang(s) - vt / 2) for s in ch)) < 1e-9
    assert zeros == 0 and total == math.comb(16, 3) + math.comb(16, 5) + math.comb(16, 7)
    print(f"(f) the residual's magnetisation sum_j sin(theta_j - vartheta/2) vanishes on 0 of {total} odd-p residuals about c = {c}")
    print("OK -- the prize is not proved")
