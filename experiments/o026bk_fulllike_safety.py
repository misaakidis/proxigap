"""O026 §73 -- SAFETY(3) ON THE FULL-LIKE STRATUM, PROVED: the Frobenius eigenvector is a root of unity.

A configuration U (pair-free, in Z/2h) is FULL-LIKE if p2(U) = sum zeta^{2t} = 0, equivalently
(§70(a)) its support is antipodally symmetric in Z/h, so U is a signed lift of pi^{-1}(S-bar),
S-bar subset Z/(h/2), and e1(U) = (1+i) G with G = sum_{s in S-bar} zeta^{t(s)} a QUARTER-LIFT
(one lift of each s; the exponents are pairwise distinct mod h/2).

THE IDENTITY.  p2 = 0 makes e2 = e1^2/2, and Newton (p3 = e1 p2 - e2 p1 + 3 e3, p3 = sigma3(e1))
gives 3 e3(U) = sigma3(e1 U) + e1(U)^3 / 2.  With e1(U) = (1+i)G and (1+i)^3 = -2(1-i):

        e3(U) = 0   <=>   sigma3(G) = G^3   <=>   w(G) = 0   OVER Z.

THE THEOREM.  {zeta^u}_{u<h} is a Z-basis and zeta^{u+h} = -zeta^u, so each summand of G puts a +-1
in coordinate t_j mod h; distinct residues mod h/2 give distinct residues mod h, so G has EXACTLY n
non-zero coordinates.  Hence G != 0, and for n >= 2 G is not +- zeta^a -- G is not a root of unity
(the roots of unity of Q(zeta_{2h}) are exactly mu_{2h}).  But sigma3(G) = G^3 forces
sigma3^k(G) = G^{3^k}, and ord_{2h}(3) = h/2, so G = G^{3^{h/2}}, i.e. G^{3^{h/2}-1} = 1: G IS a
root of unity.  Contradiction.  So for n >= 2 no such G exists, and EVERY full-like configuration
has e3 != 0.

    SAFETY(3) HOLDS ON THE FULL-LIKE STRATUM, AT EVERY CONDUCTOR h = 2^m >= 8.

That stratum is the deepest one: S = S + h/2 makes e1(S) divisible by 1 + x^{h/2} = w^{h/2} in R_h,
so v(e1) >= h/2 -- the top of §20's spectrum {2, 4, 8, 16} at h = 32.  §§46-47 close it at the
prime 2 by a born-bound computation; this is a three-line proof at the prime 3, unconditional in h,
and it covers every full-like configuration, phase or not.

WHAT THIS HARNESS ASSERTS
 (1) the Newton identity 3 e3(U) = sigma3(e1 U) + e1(U)^3/2 on full-like U, exactly over Z (h <= 128).
 (2) e3(U) = 0 <=> w(G) = 0, and sigma3(G) = G^3 <=> w(G) = 0, exactly (h <= 128).
 (3) ord_{2h}(3) = h/2; G has exactly n non-zero coordinates, so G != 0 and (n >= 2) G is not a
     root of unity; and e3(U) != 0 on every full-like configuration tested, h <= 128.
 (4) v(e1(U)) >= h/2 for full-like U -- the stratum is the deepest.
 (5) COROLLARY (from §60(a)): an exact zero has e1 outside P3.  f^2 = 3 p2 - 2u with u = f^2 - 3e2
     a unit, so f^2 = u = unit mod 3.
Run: python3 experiments/o026bk_fulllike_safety.py     (~1 minute)
"""
import os, sys, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026az_reverse_direction import negmul, mono, esym
rng = random.Random(73)
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def inP3(v, h):
    q = h // 4; Q = [np.array(v[i * q:(i + 1) * q]) for i in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
def fulllike(G, h):
    U = []
    for t in G:
        s = t % (h // 2); k = ((t - s) // (h // 2)) % 4
        eps, epsp = {0: (1, 1), 1: (-1, 1), 2: (-1, -1), 3: (1, -1)}[k]
        U.append(s if eps > 0 else s + h)
        U.append((s + h // 2) if epsp > 0 else (s + h // 2) + h)
    return sorted(U)
def vw(vec, h):
    """valuation of vec mod 2 at w = 1 + x in R_h = F2[x]/(x^h+1) = F2[w]/w^h."""
    f = [int(c) % 2 for c in vec]
    if not any(f): return h
    v = 0; cur = f[:]
    while True:
        # divide by (1+x) in F2[x]/(x^h-1)-style: cur = (1+x) q  <=>  q_i = cur_i + q_{i-1}
        q = [0] * h; acc = 0; ok = True
        for i in range(h):
            acc ^= cur[i]; q[i] = acc
        # (1+x) q in R_h (x^h = -1 = 1 mod 2):  r_i = q_i + q_{i-1 mod h}
        r = [(q[i] ^ q[(i - 1) % h]) for i in range(h)]
        if r != cur: ok = False
        if not ok: return v
        cur = q; v += 1
        if not any(cur): return h
for h in (8, 16, 32, 64, 128):
    n_ok = 0; maxU = 0
    for _ in range(120):
        Sb = [s for s in range(h // 2) if rng.random() < .5]
        if len(Sb) < 2: continue
        G = [s + (h // 2) * rng.randrange(4) for s in Sb]
        assert len({t % (h // 2) for t in G}) == len(G)
        U = fulllike(G, h)
        assert not p2(U, h).any()                                     # full-like
        assert len({u % h for u in U}) == len(U)                      # pair-free
        F = e1(U, h); F3 = negmul(negmul(F, F, h), F, h)
        assert not (F3 % 2).any()
        e3 = esym(U, 3, h)
        assert np.array_equal(3 * e3, sig3(U, h) + F3 // 2)           # (1) the Newton identity
        Gv = e1(G, h); G3 = negmul(negmul(Gv, Gv, h), Gv, h)
        w = G3 - sig3(G, h); assert not (w % 3).any(); w //= 3
        assert np.array_equal(w, negmul(Gv, esym(G, 2, h), h) - esym(G, 3, h))
        assert (not e3.any()) == (not w.any())                        # (2) e3 = 0 <=> w(G) = 0
        assert (not w.any()) == np.array_equal(G3, sig3(G, h))        #     <=> sigma3 G = G^3
        assert Gv.any()                                               # (3) G != 0
        assert sum(1 for c in Gv if c) > 1                            #     G is not a root of unity
        assert e3.any()                                               #     THE THEOREM
        assert vw(F, h) >= h // 2                                     # (4) the deepest stratum
        n_ok += 1; maxU = max(maxU, len(U))
    assert pow(3, h // 2, 2 * h) == 1 and pow(3, h // 4, 2 * h) != 1   # ord_{2h}(3) = h/2
    print("(1)-(4) h = %3d: %d random full-like configurations (max |U| = %d): the Newton identity, "
          "e3 = 0 <=> w(G) = 0 <=> sigma3 G = G^3, G a non-monomial (so never a root of unity), "
          "v(e1) >= h/2, and e3 != 0 throughout" % (h, n_ok, maxU))
print("(1)-(4) => SAFETY(3) HOLDS ON THE FULL-LIKE STRATUM, AT EVERY CONDUCTOR  [P]")
# (5) the corollary at the prime 3
for h in (16, 32, 64):
    n_ok = 0
    for _ in range(60):
        T = [s + h * rng.randrange(2) for s in range(h) if rng.random() < .4]
        if len(T) < 3: continue
        f = e1(T, h); u = negmul(f, f, h) - 3 * esym(T, 2, h)
        assert np.array_equal(u, p2(T, h) - esym(T, 2, h))            # u = p2 - e2
        assert np.array_equal(negmul(f, f, h), 3 * p2(T, h) - 2 * u)  # f^2 = 3 p2 - 2u
        assert inP3(f, h) == inP3(u, h)                               # so f in P3 iff u in P3
        n_ok += 1
    print("(5) h = %2d: f^2 = 3 p2 - 2u with u = f^2 - 3e2, so e1 in P3 iff u in P3 on %d random "
          "configurations; an exact zero has u a unit (§60(a)), hence e1 outside P3" % (h, n_ok))
print("Safety(3) is not proved; the prize is not proved.")
