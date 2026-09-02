"""O026ad -- THE DENSE END: the complement dual in closed form, and the dense-end law  [P + T].

Horizon = the full set Z/h (the shadow of one point per antipodal pair).  A member is S = Z/h \ M with missing set M, m = e1(M):
   e3(Z/h \ M) = e3(M) + m^3 + m0 w^{h-2} + (1 + m0 + m1 + C(|M|,2)) w^{h-1}         (m0 = |M| mod 2, m1 = |M_odd| mod 2; h >= 8)
(from e2(Z/h) = w^{h-2}, e3(Z/h) = w^{h-1} and inclusion-exclusion; SAFETY.md §10.5's "e3(M) = e1(M)^3 + pi Z" made exact).
Phase of the complement  <=>  e3(M) + m^3 lies in (w^{h-2}) = {0, Ev, Od, All} with the prescribed value.  The left side has at most
C(|M|,3) + |M|^2 monomials and a nonzero 2-periodic function has h/2, so:
DENSE-END LAW.  If C(|M|,3) + |M|^2 < h/2 then S = Z/h \ M is phase  <=>  e3(M) = m F(m)  (equivalently sigma3(m) = m e2(M)),
   |M| even, and |M_odd| + C(|M|,2) = 1 (mod 2).  "The missing set's triple record is its sum times its Frobenius."
Menu at h = 32 (|M| <= 6): an antipodal pair (16), or a 6-set with three antipodal pairs (16) or two antipodal pairs plus a pair of
difference h/4 (32) -- fibres over fibres; at h = 64 (|M| <= 4): the 32 antipodal pairs only.  Every one satisfies e3(M) = m F(m).
This is the mirror of o026ab: at the sparse end the core C must have e3(C) = 0, at the dense end the missing set must have
e3(M) = m F(m); both are one monomial count against one ideal.
Run: python3 experiments/o026ad_dense_end.py   (~3 min)"""
import sys, os, itertools, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, add, mul
from collections import Counter
random.seed(2)
def wpow(k, n):
    v = [0] * n
    for j in range(k + 1):
        if (j & k) == j: v[j % n] ^= 1
    return v
def F(f, n):
    r = [0] * n
    for i, b in enumerate(f):
        if b: r[(2 * i) % n] ^= 1
    return r
def e3_complement(M, h):
    m = ek(M, 1, h); m0 = len(M) % 2; m1 = sum(1 for t in M if t % 2) % 2; c2 = (len(M) * (len(M) - 1) // 2) % 2
    return add(add(ek(M, 3, h), mul(mul(m, m, h), m, h)), add(mul([m0] + [0] * (h - 1), wpow(h - 2, h), h), mul([(1 + m0 + m1 + c2) % 2] + [0] * (h - 1), wpow(h - 1, h), h)))
ok = 0
for h in (16, 32, 64):
    for _ in range(80):
        M = sorted(random.sample(range(h), random.randrange(1, 9)))
        assert ek([t for t in range(h) if t not in M], 3, h) == e3_complement(M, h); ok += 1
print(f"complement dual: {ok}/240")
menu = Counter()
for h, kmax in ((32, 6), (64, 4)):
    for k in range(1, kmax + 1):
        for M in itertools.combinations(range(h), k):
            M = list(M)
            if any(e3_complement(M, h)): continue
            m = ek(M, 1, h); assert ek(M, 3, h) == mul(m, F(m, h), h) and k % 2 == 0     # the dense-end law
            assert (sum(1 for t in M if t % 2) + k * (k - 1) // 2) % 2 == 1
            menu[(h, k, sum(1 for t in M if (t + h // 2) % h in M) // 2)] += 1
assert menu == Counter({(32, 2, 1): 16, (32, 6, 3): 16, (32, 6, 2): 32, (64, 2, 1): 32}), menu
print("dense menu (h, |M|, antipodal pairs in M):", dict(sorted(menu.items())))
print("all assertions passed")
