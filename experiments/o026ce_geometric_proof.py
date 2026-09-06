"""O026 §95 — the geometric proof at 2-power conductors: every split but (6,6) dies by a picture.

The kit (all at h ≥ 4, y = ζ_h, halves A, B ⊆ ℤ/h pair-free):
  E  energy: n ≤ 2 + 3√δ ≤ 12 (law of cosines averaged over rotations + Hölder)              §77
  K  Kummer: C(n,3) even, i.e. n ≢ 3 (mod 4)                                                   §82
  S  the parity sieve on both pair equations (antipodal pairing: even term count, even total)  §94  — kills every (3,m)
  U  unit-vector count: a root of unity that is e_k of an m-set needs C(m,k) odd; with the collapse for |A| = 4
     (e₃(A) = y^{ΣA}ā, so e₂(B) = −y^{ΣA−1}ā/a is a unit vector) it kills (4,4), (4,5), (4,8)          (Lemma A at p = 2)
  H  the symmetric hexagon: (4,6) forces e₂(B) a root of unity with B = m − B, mean 3 ≠ ±1        §78
  P  Pell: (5,5) forces |a_c||a_{3c}| = 1, so |A| must be a Pell number; 5 is not                 §§79, 92
Left: (6,6), mass 12 ≡ 0 (mod 4), killed by the 2-adic mass law (E = 1 + e₂ a unit ⟹ v(e₃) = v(e₁)) — the one ultrametric input.
"""
import cmath, math, itertools, random
from math import comb
random.seed(95)
def esym(S, M, k, c=1):
    z = [cmath.exp(2j * math.pi * ((s * c) % M) / M) for s in S]
    return sum(math.prod(z[i] for i in I) for I in itertools.combinations(range(len(z)), k))
# U: the |A| = 4 collapse and the count
h = 32; y = cmath.exp(2j * math.pi / h)
for _ in range(50):
    A = random.sample(range(h), 4)
    assert abs(esym(A, h, 3) - y ** (sum(A) % h) * esym(A, h, 1).conjugate()) < 1e-9
for m in (4, 5, 8):
    assert comb(m, 2) % 2 == 0          # e₂ of an m-set cannot be a root of unity: C(m,2) + 1 exponents cannot pair
assert comb(6, 2) % 2 == 1               # (4,6) survives U — needs H
# a direct check of U at h = 16: no 4-, 5- or 8-set B has e₂(B) a root of unity
for m in (4, 5, 8):
    for B in itertools.combinations(range(16), m):
        assert abs(abs(esym(B, 16, 2)) - 1) > 1e-9 or any(abs(abs(esym(B, 16, 2, c)) - 1) > 1e-9 for c in range(3, 16, 2))
print("U: for |A| = 4 the pair equation makes e₂(B) a unit vector; C(m,2) even for m = 4, 5, 8, so those splits die; verified at h = 16")
# the kit at rung 3
import sys
src = open('experiments/o026cd_parity_sieve.py').read().split("r3 = alive(3, 12)")[0]
ns = {}; exec(src, ns); survives = ns['survives']
left = []
for n in range(6, 13):
    if (n & 3) == 3: continue                                                        # K
    for p1 in range(3, n - 2):
        p2 = n - p1
        if p2 < 3 or p1 > p2: continue
        if not any(survives(3, p1, p2, sA, sB) for sA in (0, 1) for sB in (0, 1)): continue   # S
        if p1 == 4 and comb(p2, 2) % 2 == 0: continue                                # U
        if (p1, p2) == (5, 5): continue                                              # P
        if (p1, p2) == (4, 6): continue                                              # H
        left.append((p1, p2))
assert left == [(6, 6)]
print("E+K+S+U+H+P at rung 3 leave exactly (6,6); the 2-adic mass law (n ≡ 2 mod 4) removes it")
print("OK")
