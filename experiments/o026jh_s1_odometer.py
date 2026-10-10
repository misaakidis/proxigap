"""o026jh -- the Vandermonde sum is a class-set invariant, its parity parts are shallow, and its depth reads as an odometer
(framework note section 118).  Runtime about 3 minutes.  Conventions of o026ig; S_1 := sum over five-point committees of Vand(eta_S).

(1) [T] Lift invariance: v(S_1) is the same on all 128 lifts of a class set (152 on the orbit class set (1,5,9,17,33,37,49), 100 on the generic
    (1,9,21,29,45,53,61), and constant on 20 random class sets): with the Vandermonde-sum law (section 115) the skeleton is a class-set invariant,
    and the orientation bits of the quarter-turn partners act only on the unit part u.
(2) [T] Orientation decomposition: for the partners (33, 49) of the orbit class set, the four parity parts S_1^T (T subset {x', y'}, Moebius over
    the four orientations, divided by 4) all have depth 44 while every orientation has depth 152: the depth of S_1 is cancellation between the
    parity parts in eta_{x'}, because chords eta_{x'} - eta_j are deep and eta_{x'} + eta_j are not.  (The certificate's parts are 188, 164, 164, 188
    with orientations 228/276/292/228, the peer's section 119.)
(3) [T] Odometer (v = n * content + position, n = 64): orbit class set: committees at (E, content, position) = (88, 1, 44) x4, (104, 1, 60) x10,
    (120, 2, 12) x4, (144, 2, 36) x2, (160, 2, 52) x1; the parity polynomials V_S/2 mod 2 of the 14 content-one committees sum to zero
    identically in F_2[x]/(x^128 + 1) (a content event), the carry S_1/4 mod 2 has order 24 at t = x + 1, and v(S_1) = 152 = (2, 24): skeleton
    44 = (64 - 44) + 24, turn completion plus carry.  Generic class set: committees (64, 1, 20) x4, (80, 1, 36) x5, (96, 1, 52) x5, (104, 1, 60) x4,
    (112, 2, 4) x2, (144, 2, 36) x1; the parity polynomials sum to order 36, no content event, skeleton 16 = 36 - 20.
(4) [T] Pairs (section 115 scratch, banked here): an antipodal pair (x, -x) with five chiral points leaves v(S_1) = v(Vand(rest)) (6/6) while
    v(G) - v(G_5(rest)) = 8; two antipodal pairs with three points give G = 0 exactly and S_1 nonzero (4/4).
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n = 64
C = Cyc(n)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def S1(ks):
    eta, _ = coords(C, ks)
    s = [0] * n
    for S in itertools.combinations(range(len(ks)), 5):
        s = C.add(s, vand(eta, S))
    return s


def div2(x, m):
    assert all(c % (2 ** m) == 0 for c in x)
    return [c // 2 ** m for c in x]


def ord_t(x):
    y = [c % 2 for c in x]
    return None if not any(y) else C.val(y)


orbit, generic = [1, 5, 9, 17, 33, 37, 49], [1, 9, 21, 29, 45, 53, 61]
# (1)
for base, expect in ((orbit, 152), (generic, 100)):
    assert set(C.val(S1([k + n * b for k, b in zip(base, bits)])) for bits in itertools.product((0, 1), repeat=7)) == {expect}
rng = random.Random(118)
for _ in range(20):
    base = sorted(rng.sample(range(1, n, 4), 7))
    vals = set(C.val(S1([k + n * b for k, b in zip(base, bits)])) for bits in [tuple(rng.randint(0, 1) for _ in range(7)) for _ in range(12)])
    assert len(vals) == 1, (base, vals)
print("(1) v(S_1) lift-invariant: 152 and 100 on all 128 lifts of the two named class sets; constant on 20 random class sets")

# (2)
x, y = 33, 49
others = [k for k in orbit if k not in (x, y)]
F = {}
for lx in (0, 1):
    for ly in (0, 1):
        F[(lx, ly)] = S1(sorted(others + [x + n * lx, y + n * ly]))
assert all(C.val(v) == 152 for v in F.values())
for T in ((0, 0), (1, 0), (0, 1), (1, 1)):
    acc = [0] * n
    for l, val in F.items():
        acc = C.add(acc, C.scal((-1) ** (l[0] * T[0] + l[1] * T[1]), val))
    assert C.val([c // 4 for c in acc]) == 44 and all(c % 4 == 0 for c in acc)
print("(2) orientation parts of S_1 all at depth 44, every orientation at 152")

# (3)
for base, expect_tiers, expect_sum, expect_v in ((orbit, {(88, 1, 44): 4, (104, 1, 60): 10, (120, 2, 12): 4, (144, 2, 36): 2, (160, 2, 52): 1}, None, 152),
                                                 (generic, {(64, 1, 20): 4, (80, 1, 36): 5, (96, 1, 52): 5, (104, 1, 60): 4, (112, 2, 4): 2, (144, 2, 36): 1}, 36, 100)):
    eta, _ = coords(C, base)
    Vs = {S: vand(eta, S) for S in itertools.combinations(range(7), 5)}
    tiers = Counter((energy([base[i] for i in S], n), C.val(V) // n, C.val(V) % n) for S, V in Vs.items())
    assert dict(tiers) == expect_tiers, dict(tiers)
    acc = [0] * n
    for V in Vs.values():
        if C.val(V) >= n:
            acc = C.add(acc, div2(V, 1))
    assert ord_t(acc) == expect_sum, ord_t(acc)
    s = S1(base)
    assert C.val(s) == expect_v
    if expect_sum is None:
        assert ord_t(div2(s, 2)) == 24
print("(3) odometer: orbit parity polynomials cancel mod 2 (content event), carry order 24, skeleton 44 = 20 + 24; generic order 36, skeleton 16")

# (4)
rng = random.Random(3)
for _ in range(6):
    rest = sorted(rng.sample(range(1, n, 4), 5))
    xx = rng.choice([k for k in range(1, n, 4) if k not in rest])
    ks = rest + [xx, xx + n]
    assert C.val(S1(ks)) == C.val(vand(coords(C, rest)[0], range(5))) and C.val(C.G(ks)) - C.val(C.G(rest)) == 8
for _ in range(4):
    rest = sorted(rng.sample(range(1, n, 4), 3))
    xs = rng.sample([k for k in range(1, n, 4) if k not in rest], 2)
    ks = rest + [xs[0], xs[0] + n, xs[1], xs[1] + n]
    assert C.val(C.G(ks)) is None and C.val(S1(ks)) is not None
print("(4) antipodal pair invisible to S_1 (G gains 8); two pairs: G = 0, S_1 not")
print("o026jh OK")
