"""o026jz -- synthesis: one mechanism for all accidents (framework note section 136).  Runtime about 60 s, one core.
Re-asserts the anchor facts the synthesis rests on, each banked earlier with its own harness:
(1) residue field F_2: a sum of c units of the fold plane is a unit iff c is odd (tier law, sections 58, 79): 200 random sums;
(2) chords: v(eta_a - eta_b) = v(eta_a + eta_b) = 2^v2(a-b) + 2^v2(a+b) (two trees), folded chord = product (section 133);
(3) exact zeros: two disjoint antipodal pairs and nothing else among the tested patterns (section 132);
(4) depth is a class-set invariant up to the unit part, which is 0 or 4 mod 8 (sections 113, 118): 20 class sets x 16 lifts;
(5) coprime multipliers preserve depth (Galois), the lift flips the sign of eta (sections 96, 133);
(6) a tick of G is a bit of its norm: 2^v(G) divides Norm G exactly (sections 100, 128).
"""
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
rng = random.Random(136)
v2 = lambda a: (a & -a).bit_length() - 1
# (1)
for _ in range(200):
    c = rng.randint(1, 9)
    s = [0] * n
    for _ in range(c):
        u = [rng.randint(-3, 3) for _ in range(n)]
        if sum(u) % 2 == 0:
            u[0] += 1                                   # a unit iff the coefficient sum is odd (zeta = 1 mod pi)
        assert C.val(u) == 0
        s = C.add(s, u)
    assert (C.val(s) == 0) == (c % 2 == 1)
# (2)
for _ in range(100):
    a, b = rng.sample(range(1, M2, 4), 2)
    if (a - b) % 64 == 0:
        continue
    ea, eb = C.add(C.mono(a), C.mono(-a)), C.add(C.mono(b), C.mono(-b))
    assert C.val(C.sub(ea, eb)) == C.val(C.add(ea, eb)) == 2 ** v2((a - b) % M2) + 2 ** v2((a + b) % M2)
    assert C.sub(C.add(C.mono(2 * a), C.mono(-2 * a)), C.add(C.mono(2 * b), C.mono(-2 * b))) == C.mul(C.sub(ea, eb), C.add(ea, eb))
# (3)
for _ in range(10):
    pts = rng.sample(range(1, n, 4), 7)
    x, y = pts[5], pts[6]
    assert C.val(C.G(pts[:3] + [x, x + n, y, y + n])) is None and C.val(C.G(pts[:5] + [x, x + n])) is not None and C.val(C.G(pts[:4] + pts[:1])) is not None
# (4)
for cls in rng.sample(list(itertools.combinations(range(1, n, 4), 7)), 20):
    Emin = min(energy(S, n) for S in itertools.combinations(cls, 5))
    skel = (C.val(D5(C, list(cls))) - 40 - 2 * Emin) // 2
    for _ in range(16):
        ks = [k + n * rng.randint(0, 1) for k in cls]
        u = C.val(C.G(ks)) - (n + 28 + Emin) - skel
        assert u == 0 or u % 8 == 4
        assert (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2 == skel
# (5)
for _ in range(10):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    v0 = C.val(C.G(ks))
    assert all(C.val(C.G([(a * k) % M2 for k in ks])) == v0 for a in (3, 5, 9, 37))
    k = ks[0]
    assert C.add(C.mono(k + n), C.mono(-(k + n))) == C.scal(-1, C.add(C.mono(k), C.mono(-k)))
# (6)
for _ in range(3):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    G = C.G(ks)
    Nm = abs(norm(C, G))
    assert v2(Nm) == C.val(G)
print("anchors (1)-(6) hold; o026jz OK")
