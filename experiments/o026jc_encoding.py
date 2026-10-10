"""o026jc -- the problem as a variable-length encoding truncated at a code-unit boundary (framework note section 113).  Runtime about 3 min.
Conventions of o026ig (classes range(1, n, 4), lifts k + n); skeleton := (v(D_5) - 40 - 2 E_min)/2, excess := v(G) - 4N - n - E_min, u := excess - skeleton.

(1) [P] Anchors of the dictionary: UTF-8 lead bytes announce the length in unary (0, 110, 1110, 11110), as the 2-adic ruler v_2 announces a
    pair's codeword length 2 + 2^v_2 in trailing zeros; re-encoding UTF-16 -> UTF-8 leaves ASCII at one byte and expands everything else,
    as the dilation k -> 2k - 1 doubles every pair energy and v(G) except 4 per point: v(G_dil) = 2 v(G) - 4N (section 107; rechecked on 6
    five-point and 6 nine-point configurations, exact).
(2) [T] Byte alignment: the code unit is 8 ticks.  v(G) = 4 mod 8 on every configuration (the fixed half-byte marker), the excess is 0 mod 8,
    the skeleton is 0 or 4 mod 8, and u = 0 exactly when the skeleton is 0 mod 8 while u = 4 mod 8 (>= 4) exactly when it is 4 mod 8: on a fresh
    sample of 600 seven-point configurations at level 64 and 300 at level 128 (and on the 4,500 of the section-98 census in the scratch run).
    The unit part is the padding to the byte boundary plus a fair dart (section 98).
(3) [T] Truncation damage is local to the boundary: the deep shape [1, 9, 17, 49, 69, 97, 101] has u up to 68 over its 128 lifts at its native
    level 64 and u <= 4 one octave up with the same residues (u <= 12 for its dilation, section 104): an unpaired surrogate at the cut,
    resolved by re-encoding.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

# (1)
assert [len(chr(c).encode("utf-8")) for c in (0x41, 0xE9, 0x20AC, 0x1F600)] == [1, 2, 3, 4]
assert [len(chr(c).encode("utf-16-le")) for c in (0x41, 0xE9, 0x20AC, 0x1F600)] == [2, 2, 2, 4]
lead = lambda c: chr(c).encode("utf-8")[0]
assert lead(0x41) >> 7 == 0 and lead(0xE9) >> 5 == 0b110 and lead(0x20AC) >> 4 == 0b1110 and lead(0x1F600) >> 3 == 0b11110
v2 = lambda a: (a & -a).bit_length() - 1
assert [v2(k) for k in (1, 2, 4, 8, 12)] == [0, 1, 2, 3, 2]
n = 64
C, C2 = Cyc(n), Cyc(2 * n)
rng = random.Random(112)
for N in (5, 9):
    for _ in range(6):
        ks = sorted(rng.sample(range(1, n, 4), N))
        assert C2.val(C2.G([2 * k - 1 for k in ks])) == 2 * C.val(C.G(ks)) - 4 * N
print("(1) unary lead bytes / unary ruler; ASCII does not expand / v(G_dil) = 2 v(G) - 4N")


# (2)
def stats(Cn, ks):
    nn = Cn.n
    Emin = min(energy(S, nn) for S in itertools.combinations(ks, 5))
    vG = Cn.val(Cn.G(ks))
    skel = (Cn.val(D5(Cn, ks)) - 40 - 2 * Emin) // 2
    return vG, vG - 4 * len(ks) - nn - Emin, skel


tab = Counter()
for Cn, count in ((C, 600), (Cyc(128), 300)):
    nn = Cn.n
    for _ in range(count):
        ks = sorted(k + nn * rng.randint(0, 1) for k in rng.sample(range(1, nn, 4), 7))
        vG, exc, skel = stats(Cn, ks)
        assert vG % 8 == 4 and exc % 8 == 0 and skel % 4 == 0
        u = exc - skel
        assert u >= 0 and (u == 0) == (skel % 8 == 0) and (u == 0 or u % 8 == 4), (ks, exc, skel)
        tab[(nn, skel % 8, u > 0)] += 1
print("(2) alignment law on 900 configurations:", sorted(tab.items()))

# (3)
base = [1, 9, 17, 49, 5, 33, 37]
umax = {}
for Cn in (C, Cyc(128)):
    nn = Cn.n
    Emin = min(energy(S, nn) for S in itertools.combinations(base, 5))
    skel = (Cn.val(D5(Cn, base)) - 40 - 2 * Emin) // 2
    umax[nn] = max(Cn.val(Cn.G([k + nn * b for k, b in zip(base, bits)])) - 28 - nn - Emin - skel for bits in itertools.product((0, 1), repeat=7))
assert umax == {64: 68, 128: 4}, umax
print("(3) truncation damage u_max: 68 at the native level 64, 4 one octave up (same residues)")
print("o026jc OK")
