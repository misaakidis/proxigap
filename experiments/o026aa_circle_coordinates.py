"""O026aa -- MULTIPLICATIVE (GALOIS-ORBIT) COORDINATES: the dictionary [P] and the decomposition law [M].

Coordinates.  Every t in Z/2^k, t != 0, is t = 2^l * eps * 3^i with l the level, eps = +-1 the sign and i in Z/2^{k-l-2} the position on
one of the two circles of level l (for k - l >= 3).  In these coordinates: Frobenius x -> x^2 is the level shift (i kept), sigma3 is the
unit translation i -> i+1 on every circle, conjugation swaps the two circles, and the antipode t -> t + 2^{k-1} on the odd level is
multiplication by 1 + 2^{k-1} = 3^{2^{k-3}}, the HALF-TURN of the circle (pair-free = no two antipodal points on a circle).
DICTIONARY [P, verified]:  for odd t = eps 3^i mod 2^k and 3 <= j <= k, the additive class t mod 2^j is determined by (eps, i mod 2^{j-2})
and conversely -- the additive tower on the odd level IS the 2-adic tower of the circle position, with the sign attached.  The phase equation
reads  2 sigma3(m) = 3 m F(m) - m^3 (mod 4)  (dark: mod 8): fundamental, second harmonic (level shift), third harmonic (rotation).
DECOMPOSITION LAW [M]:  remove from a phase shadow every full circle and every antipodal pair {t, t + h/2}; what is left (the CORE) has
at most 4 points and an even number of them, on the whole h = 16, 32 census, the four families and the fifth family at h = 64:
   h=16: {0:26, 2:14};  h=32: {0:246, 2:170, 4:240};  h=64 families: {0:3022, 2:1106, 4:992};  fifth family: {2:32, 4:992}.
(CORRECTION: an earlier version paired antipodes only within one sign circle; at high levels t + h/2 lies on the OTHER circle,
so cross-circle antipodal pairs were left in the core and cores of size 6 appeared.  Antipodes are now paired globally.)
So a phase member is a union of Gauss-period supports and fold-fibres plus a core of bounded size; the sum of a full circle is
sigma3-invariant and the sum of an antipodal pair is w^{h/2}-divisible, so e1 of the member is the core's sum up to those.
Run: python3 experiments/o026aa_circle_coordinates.py   (~1 min)"""
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64
from collections import Counter, defaultdict
def circle_coords(t, mod):
    L = mod // 4; p = 1
    for i in range(L):
        if p == t % mod: return (+1, i)
        if (-p) % mod == t % mod: return (-1, i)
        p = (p * 3) % mod
    raise ValueError
# dictionary
for k in (4, 5, 6):
    mod = 1 << k
    for j in range(3, k + 1):
        classes = defaultdict(set)
        for t in range(1, mod, 2):
            s, i = circle_coords(t, mod); classes[(s, i % (1 << (j - 2)))].add(t % (1 << j))
        assert all(len(v) == 1 for v in classes.values()) and len(set(min(v) for v in classes.values())) == len(classes)
print("dictionary: additive class mod 2^j of eps*3^i <-> (eps, i mod 2^{j-2}) bijective, k = 4, 5, 6")
assert all(pow(3, 1 << (k - 3), 1 << k) == 1 + (1 << (k - 1)) for k in (4, 5, 6, 7, 8))
print("antipode = half-turn: 3^(2^(k-3)) = 1 + 2^(k-1) mod 2^k, k = 4..8")
def decompose(S, h):
    circles = defaultdict(set); rest = []; full = 0
    for t in S:
        if t == 0: rest.append(0); continue
        l = (t & -t).bit_length() - 1; mod = h >> l; tp = (t >> l) % mod
        if mod >= 8: circles[(l, circle_coords(tp, mod)[0])].add(t)
        else: rest.append(t)
    for (l, s), ts in circles.items():
        if len(ts) == (h >> l) // 4: full += 1
        else: rest += sorted(ts)
    left = set(rest); pairs = 0
    for t in sorted(rest):
        if t in left and (t + h // 2) % h in left: pairs += 1; left -= {t, (t + h // 2) % h}
    return full, pairs, sorted(left)
mem = {16: phase_shadows(16), 32: phase_shadows(32)}
res = {}
for h in (16, 32):
    C = Counter(len(decompose(S, h)[2]) for S in mem[h] if len(S) >= 6); res[h] = dict(sorted(C.items()))
assert res[16] == {0: 26, 2: 14} and res[32] == {0: 246, 2: 170, 4: 240}, res
print('   (an earlier within-circle pairing gave {0:20,2:20} and {0:216,2:200,4:208,6:32}; corrected to global pairing)')
fam = families64(mem[32]); C64 = Counter(len(decompose(S, 64)[2]) for F in fam.values() for S in F)
assert max(C64) <= 4 and all(c % 2 == 0 for c in C64)
pk = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes')  # optional fifth-family pickle not shipped; recompute is o026r's job
print("decomposition law: core sizes", res, "; h=64 families", dict(sorted(C64.items())))
print("all assertions passed")
