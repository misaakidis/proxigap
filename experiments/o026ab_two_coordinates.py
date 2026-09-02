"""O026ab -- TWO COORDINATE SYSTEMS TOGETHER: the background is handled multiplicatively, the core additively  [P].

Background.  G subset Z/h a union of full level-0 circles (the sigma3-orbits {1,3}.8Z and {5,7}.8Z, i.e. eps*3^i): sigma3(G) = G, so
sigma3(e_k(G)) = e_k(G).  Closed forms (h >= 32):  g = e1(G) = sum_c x^{r_c} w^{h-6},  E = e2(G) = sum_c x^{2 r_c} w^{h-12},  e3(G) = g.
(Newton: e3 = sigma3(g) + g^3 + g e2 = g + 0 + 0 since the products are too deep.)
Core.  For C disjoint from G with c1 = e1(C):   e3(G u C) = e3(C) + g e2(C) + E c1 + g,   so
   S = G u C is PHASE  <=>  e3(C) + g (e2(C) + 1) + E c1 = 0.
Additive count.  The right-hand terms lie in (w^{h-12}) subset (w^{h-16}) = the 16-periodic functions, whose nonzero elements have >= h/16
monomials, while e3(C) has at most C(|C|,3) monomials.  Hence for h > 16 C(|C|,3):  e3(C) = 0 (the core is itself a phase set of mass |C|)
and g (e2(C) + 1) = E c1 (a finite compatibility between the core and the circles).  For |C| <= 6 this is h >= 512.
The same holds level by level (a level-l background is F^l of a level-0 one at conductor h/2^l) and, with e1 = x^t w^{h/2}, e2 = x^{2t+h/2},
e3 = 0, for antipodal-pair backgrounds.
Run: python3 experiments/o026ab_two_coordinates.py   (~30 s)"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, add, mul, sigma3
random.seed(4)
def wpow(k, n):
    v = [0] * n
    for j in range(k + 1):
        if (j & k) == j: v[j % n] ^= 1
    return v
def mono(r, n): v = [0] * n; v[r % n] = 1; return v
ok = 0
for h in (32, 64, 128):
    cs = {+1: [t for t in range(1, h, 2) if t % 8 in (1, 3)], -1: [t for t in range(1, h, 2) if t % 8 in (5, 7)]}
    for G in ([cs[1]], [cs[-1]], [cs[1], cs[-1]]):
        Gs = sorted(sum(G, [])); g = ek(Gs, 1, h); e2 = ek(Gs, 2, h); e3 = ek(Gs, 3, h)
        assert sigma3(g, h) == g and e3 == g
        pg = [0] * h; pE = [0] * h
        for c in G:
            r = 1 if c[0] % 8 == 1 else 5
            pg = add(pg, mul(mono(r, h), wpow(h - 6, h), h)); pE = add(pE, mul(mono(2 * r, h), wpow(h - 12, h), h))
        assert g == pg and e2 == pE
        rest = [t for t in range(h) if t not in Gs]
        for _ in range(20):
            C = sorted(random.sample(rest, random.randrange(1, 7))); c1 = ek(C, 1, h)
            assert ek(sorted(Gs + C), 3, h) == add(add(ek(C, 3, h), mul(g, ek(C, 2, h), h)), add(mul(e2, c1, h), g)); ok += 1
print(f"background records and the core equation: {ok}/180 (h = 32, 64, 128)")
for h in (64, 128, 256):
    m = min(sum(f) for f in [mul(mono(r, h), wpow(h - 16 + j, h), h) for r in range(16) for j in range(16)] if any(f))
    assert m == h // 16
print("a nonzero element of (w^(h-16)) has >= h/16 monomials (h = 64, 128, 256)")
print("all assertions passed")
