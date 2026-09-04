"""O026 §69 -- THE DEEP BRANCH AT 3: p2(S) = 0, e3(F) = f^3/2 - w(f) with w the Frobenius carry at 3,
and the law as "the carry avoids a quadratic in the pair".

Objects.  S = F u P, F a full class configuration at conductor 2h' (eta = zeta^g of order 2h',
F = {eps_m eta^m : m in Z/h'} up to a rotation), P = {eps4 zeta^r, eps5 zeta^{r+h/2}}, f = e1(F), p = e1(P).
WHAT THIS HARNESS ASSERTS (exact over Z[zeta_{2h}], h = 16, 32; full words at conductors 8, 16, 32)
 (1) p^2 = 2 e2(P), p2(S) = 0, e2(S) = e1(S)^2/2, and e3(S) = e3(F) + (p f / 2) e1(S)   [P].
 (2) for every full configuration: e3(F) = (2 sigma3(f) + f^3)/6 = f^3/2 - w(f),  w(f) = (f^3 - sigma3 f)/3
     (Newton with e2 = f^2/2); and e4(F) = f e3 - f^4/8   [P].
 (3) all-plus word: e_k(F+) = eta^{C(k,2)} [h' choose k]_eta, so e3(F+) = 2(1+eta^2)/((1-eta)^2(1-eta^3))  [P].
 (4) hence on the deep branch  e3(S) = f^3/2 - w(f) + (p f/2)(f + p), and the 3-adic law there reads
     w(f) != f^3/2 + (p f/2)(f + p) (mod P3); measured to hold on the class u pair members at h = 16, 32.
 (5) the carry is a Witt cocycle: w(x + y) = w(x) + w(y) + x y (x + y), and along the parity split
     f = f_e + eta f_o (y = eta^2):  w(f) = w(f_e) + eta y w(f_o) + eta f_e^2 f_o + y f_e f_o^2  [P].
Run: python3 experiments/o026bg_deep_branch_carry3.py    (~1 minute)
"""
import os, sys, itertools, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows
from o026az_reverse_direction import negmul, mono, esym
from o026ba_prime_choice import ideals, vanishes
rng = random.Random(69)
def divexact(v, d):
    assert not (v % d).any(); return v // d
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))

# (2)+(3) full configurations at conductor 2h' (ring Z[x]/(x^{h'} + 1))
for hp in (4, 8, 16):
    H = hp
    for trial in range(24):
        eps = [1] * hp if trial == 0 else [rng.choice((1, -1)) for _ in range(hp)]
        F = [m + (hp if e < 0 else 0) for m, e in enumerate(eps)]
        f = e1(F, H); e2, e3, e4 = (esym(F, k, H) for k in (2, 3, 4))
        f2 = negmul(f, f, H); f3 = negmul(f2, f, H); f4 = negmul(f3, f, H)
        assert np.array_equal(f2, 2 * e2)
        assert np.array_equal(6 * e3, 2 * sig3(F, H) + f3)
        w = divexact(f3 - sig3(F, H), 3); assert np.array_equal(2 * e3, f3 - 2 * w)
        assert np.array_equal(8 * e4, 8 * negmul(f, e3, H) - f4)
        if trial == 0 and hp >= 4:
            # e3(F+) (1-eta)^2 (1-eta^3) = 2 (1 + eta^2)
            one = mono(0, H); lhs = negmul(negmul(e3, negmul(one - mono(1, H), one - mono(1, H), H), H), one - mono(3, H), H)
            assert np.array_equal(lhs, 2 * (one + mono(2, H)))
    # (5) cocycle and halving law at this conductor
    for _ in range(10):
        eps = [rng.choice((1, -1)) for _ in range(hp)]; F = [m + (hp if e < 0 else 0) for m, e in enumerate(eps)]
        Fe = [t for t in F if (t % hp) % 2 == 0]; Fo = [t for t in F if (t % hp) % 2 == 1]
        def w_of(pts):
            x = e1(pts, H); return divexact(negmul(negmul(x, x, H), x, H) - sig3(pts, H), 3)
        xe, xo = e1(Fe, H), e1(Fo, H); f = e1(F, H)
        assert np.array_equal(w_of(F), w_of(Fe) + w_of(Fo) + negmul(negmul(xe, xo, H), xe + xo, H))
        # halving form: f_o' = f_o / eta (points of the odd half divided by eta), y = eta^2
        Fo_div = [t - 1 for t in Fo]; fo = e1(Fo_div, H); wo = w_of(Fo_div); eta = mono(1, H); y = mono(2, H)
        assert np.array_equal(w_of(F), w_of(Fe) + negmul(negmul(eta, y, H), wo, H) + negmul(negmul(eta, negmul(xe, xe, H), H), fo, H) + negmul(negmul(y, xe, H), negmul(fo, fo, H), H))
print("(5) the carry w is a Witt cocycle and obeys the halving law w(f_e + eta f_o) = w(f_e) + eta y w(f_o) + eta f_e^2 f_o + y f_e f_o^2")
print("(2)+(3) full configurations at conductors 8, 16, 32: e1^2 = 2e2, 6 e3 = 2 sigma3(f) + f^3, 8 e4 = 8 f e3 - f^4, and the q-binomial e3 of the all-plus word")

# (1)+(4) deep-branch members
for h in (16, 32):
    f3_, mats = ideals(h, 3); cnt = 0; zeros = 0
    for S in phase_shadows(h):
        S = list(S)
        for g in (4, 8):
            if g >= h: continue
            for a in range(g):
                cls = [s for s in range(h) if s % g == a]; rest = sorted(set(S) - set(cls))
                if set(cls) <= set(S) and len(rest) == 2 and (rest[1] - rest[0]) % h == h // 2:
                    r = rest[0]
                    for _ in range(12):
                        eps = {s: rng.choice((1, -1)) for s in S}
                        T = [s + h * (eps[s] < 0) for s in S]; Fp = [s + h * (eps[s] < 0) for s in cls]; Pp = [s + h * (eps[s] < 0) for s in rest]
                        f = e1(Fp, h); p = e1(Pp, h); e1S = e1(T, h)
                        assert np.array_equal(negmul(p, p, h), 2 * esym(Pp, 2, h))
                        assert not sum((mono(2 * t, h) for t in T), np.zeros(h, dtype=np.int64)).any()          # p2(S) = 0
                        assert np.array_equal(negmul(e1S, e1S, h), 2 * esym(T, 2, h))
                        e3S = esym(T, 3, h); e3F = esym(Fp, 3, h)
                        pf2 = divexact(negmul(p, f, h), 2)
                        assert np.array_equal(e3S, e3F + negmul(pf2, e1S, h))
                        # (4): e3(S) = f^3/2 - w(f) + (p f/2)(f + p), w computed in Z[zeta_{2h}]
                        f3v = negmul(negmul(f, f, h), f, h); w = divexact(f3v - sig3(Fp, h), 3)
                        assert np.array_equal(e3S, divexact(f3v, 2) - w + negmul(pf2, f + p, h))
                        zeros += int(vanishes(e3S[None, :], 3, mats[:1])[0]); cnt += 1
    assert zeros == 0
    print(f"(1)+(4) h = {h}: identities exact on {cnt} (member, word) pairs of the class u pair branch; e3 never in P3 there")
print("Safety(3) is not proved; the prize is not proved.")
