"""O026au -- THE PAIR + QUARTER FAMILY IN CLOSED FORM [P]: the linear operator, its kernel, and the skeleton identity.

Ansatz (§48): pbar = x^t (1 + W' delta), delta a sigma3-invariant of R_{n/2} lifted to [0, n/2), core C = {0, d} u {s, s + n/2}
in Z/h (h = 2n), member S = fibres over Pbar = {t} triangle (t + D u (D + n/2)) u C.  Write z = x^t, y = x^{n/4}, V = 1 + x^{n/2},
W = 1 + x^n = V^2 in R_2n.  Then EXACTLY (c(pbar) = 0, e2(P) = (1+W)F(p~), F(p~) = z^2 (1 + W F(delta))):
   e3(S) = e3(S0) + W . L(delta),   S0 = {t, t+n} u C the six-point SKELETON,   L(delta) = z^2 c1-bar F(delta) + z W' c2-bar delta,
and for s = t +- n/4 (mod n) the second term vanishes (c2-bar in (W')), so  L(delta) = z^2 c1-bar F(delta),  c1-bar = (1 + x^d) + x^s W'.
KERNEL [P].  L(delta) = 0  <=>  w^v F(delta) = 0  <=>  v_n(delta) >= n/2 - v/2  <=>  delta is a union of residue classes mod 2^{J-1}
of [0, n/2): among the invariants these are the single circles at levels k <= J-4, the level PAIRS at k = J-3, J-2, and the top
class (0 mod 2^{J-1}), which contains the core's residues and is excluded by disjointness -- §48's measured structure.
SKELETON IDENTITY [P].  For d = 2t + n and s = t + n/4 (either lift of s):  e3(S0) = z^2 y V^3 (1 + z^2),
so the fold equation holds and R0 = z^2 y W' (1 + x^d) = L(1_{O'}),  O' = {n/8, 3n/8}  (F(1_{O'}) = y W'):
   the member with delta = 1_{O'} is phase for EVERY n >= 16 and every t (the base member of level J = 1 + v2(t)),
and the family over that core is 1_{O'} + ker L.  (For d = 2t or s = t - n/4 the skeleton carries an extra z^2(1+z^2)-type term
and the base delta does not solve the equation: those lifts of the core are not admissible, matching the solver.)
Run: python3 experiments/o026au_pair_quarter_closed_form.py   (~2 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, c, dig, wpow
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o026as_pair_quarter_affine.py')).read()
exec(_src.split('def predicted')[0].split('from collections import Counter, defaultdict')[-1])   # orbits_of, ek, comps, residual, solve_affine
from collections import Counter
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def esym(S, R):
    E = [1, 0, 0, 0]
    for t in S:
        xt = 1 << (t % R)
        E = [E[0], E[1] ^ pmul(xt, E[0], R), E[2] ^ pmul(xt, E[1], R), E[3] ^ pmul(xt, E[2], R)]
    return E[1], E[2], E[3]
for n in (16, 32, 64, 128):
    h = 2 * n; half = n // 2; orbs = orbits_of(half); m = n.bit_length() - 1; t0 = time.time()
    O_top = (n // 8, 3 * n // 8); lin_ok = 0; skel = Counter(); ker_ok = 0; members = 0
    V = 1 ^ (1 << half); V3 = pmul(pmul(V, V, h), V, h); Wp = 1 ^ (1 << half)
    for t in range(n):
        z = 1 << t
        for ed in (0, 1):
            d = (2 * t + ed * n) % h
            if d == 0: continue
            J = (d & -d).bit_length() - 1
            for sgn in (1, -1):
                for es in (0, 1):
                    s = (t + sgn * n // 4 + es * n) % h
                    C = sorted({0, d, s, (s + half) % h})
                    if len(C) < 4 or any((a + n) % h in C for a in C): continue
                    c1b = ek(C, 1, n); f0, R0 = residual([t], C, n)
                    # (i) exact linearity on every invariant delta (sampled: all single orbits and their sums pairwise)
                    if n <= 64:
                        for a in range(1, 1 << len(orbs)):
                            delta = sum(1 << j for i, O in enumerate(orbs) if a >> i & 1 for j in O)
                            Dt = {(j + t) % n for j in range(half) if delta >> j & 1} | {(j + t + half) % n for j in range(half) if delta >> j & 1}
                            _, r = residual(sorted({t} ^ Dt), C, n)
                            assert r ^ R0 == pmul(pmul(1 << (2 * t % n), c1b, n), sig(delta, 2, n), n), (n, t, d, s, a)
                            lin_ok += 1
                    # (ii) skeleton identity for d = 2t + n, s = t + n/4
                    S0 = [t, t + n, 0, d, s, (s + half) % h]
                    e3 = ek(S0, 3, h)
                    if ed == 1 and sgn == 1:
                        pred = pmul(pmul(pmul(z, z, h), 1 << (n // 4), h), pmul(V3, 1 ^ pmul(z, z, h), h), h)
                        assert e3 == pred and f0 == 0, (n, t, es)
                        Dt = {(j + t) % n for j in O_top} | {(j + t + half) % n for j in O_top}
                        assert residual(sorted({t} ^ Dt), C, n)[1] == 0
                        skel[J] += 1
                    else:
                        Dt = {(j + t) % n for j in O_top} | {(j + t + half) % n for j in O_top}
                        assert residual(sorted({t} ^ Dt), C, n)[1] != 0     # the other lifts are not admissible with the base delta
                    # (iii) the kernel law on invariants
                    if n <= 64:
                        for a in range(1 << len(orbs)):
                            delta = sum(1 << j for i, O in enumerate(orbs) if a >> i & 1 for j in O)
                            L = pmul(pmul(1 << (2 * t % n), c1b, n), sig(delta, 2, n), n)
                            classes = all(((delta >> j & 1) == (delta >> (j % (1 << (J - 1))) & 1)) for j in range(half))
                            assert (L == 0) == (delta == 0 or vw(delta, n) >= half - (1 << (J - 1))) == classes, (n, t, J, a)
                            ker_ok += 1
    print(f"n={n} (h={h}): linearity L = z^2 c1 F(delta) on {lin_ok} cases; skeleton identity e3(S0) = z^2 y V^3 (1 + z^2) and base member delta = 1_(n/8,3n/8) phase "
          f"for d = 2t+n, s = t+n/4, all t, by J {dict(sorted(skel.items()))}; kernel = invariant class-unions mod 2^(J-1) on {ker_ok} cases;  {time.time()-t0:.0f}s")
print("all assertions passed")
