"""o026ip -- the prize, the two primes, the powers of two, the rate: the sampling/budget dictionary (framework note section 100).
Runtime about 60 s.

(1) [P] The two primes are linked by 2-adicity: the smooth domain of 2^M points exists in F_p iff M <= v2(p - 1) (multiplicative) or
    M <= v2(p + 1) (circle, the norm-one torus).  Menu: Goldilocks v2(p-1) = 32, BabyBear 27, KoalaBear 24, BLS12-381 r 32, Mersenne31
    v2(p+1) = 31 with p = 7 mod 8 (so -1 is a non-square and the circle has p + 1 = 2^31 points).
(2) [P] Rates in octaves: rho = 2^-r puts r folds between k and n; the Johnson radius 1 - sqrt(rho) is agreement 2^-(r/2), half the octaves;
    capacity 1 - rho is agreement 2^-r, all of them.  The prize is the second half of the octaves, for r = 1, 2, 3, 4.
(3) [T] Budget: the linter's pigeonhole floor log2 C(n, m) + budget > (w + ext) log2 p gives the unsafe agreement a0 = 8650567 (Goldilocks,
    n = 2^24, rho = 1/2, p^2, 2^-128), 1142637 (Goldilocks, rho = 1/16), 291051 (BabyBear, 2^20, 1/4, p^6), 302418 (KoalaBear, 2^21, 1/8, p^6):
    each excess sample w = m - k pays log2 p bits against the entropy of the agreement pattern; the certified reserve below capacity is
    H2(1 - delta)/log2 q, between 2^-5 and 2^-7.5 at the menu.
(4) [T] One budget, three norms, for the certificate over Z[zeta_2n]: log2|Norm G| = v(G) + log2(odd part), and v(G) in ticks is exactly the
    number of 2-adic bits of the norm (v_L(2) = n = [L : Q_2]).  Twelve seven-point certificates at level 64 (seed 11): total 337..581 bits,
    2-adic part 172 = n + 4N + E_min + 16 in every case, odd part 165..409 bits (room for 5..13 accidents at 31-bit primes); none of the five
    menu primes divides any of the twelve norms.  One turn of 2-adic excess costs the odd part n bits: at level 64, one Goldilocks prime.
"""
import itertools
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/linter")
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402
from stark_lint import FIELDS, unsafe_floor_agreement  # noqa: E402

v2 = lambda a: (a & -a).bit_length() - 1
MENU = {"goldilocks": 2 ** 64 - 2 ** 32 + 1, "babybear": 2 ** 31 - 2 ** 27 + 1, "koalabear": 2 ** 31 - 2 ** 24 + 1,
        "m31": 2 ** 31 - 1, "bls12_381_r": 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001}
# (1)
assert {k: v2(p - 1) for k, p in MENU.items()} == {"goldilocks": 32, "babybear": 27, "koalabear": 24, "m31": 1, "bls12_381_r": 32}
assert v2(MENU["m31"] + 1) == 31 and MENU["m31"] % 8 == 7 and MENU["m31"] + 1 == 2 ** 31
assert all(p % 8 == 1 for k, p in MENU.items() if k != "m31")
print("(1) 2-adicities of the menu primes: 32, 27, 24, 32; Mersenne31 circle 2^31")
# (2)
for r in (1, 2, 3, 4):
    rho = 2.0 ** -r
    assert abs(math.log2(1 / (1 - (1 - math.sqrt(rho)))) - r / 2) < 1e-12      # Johnson agreement = 2^(-r/2)
    assert abs(math.log2(1 / (1 - (1 - rho))) - r) < 1e-12                      # capacity agreement = 2^-r
print("(2) Johnson = half the rate's octaves, capacity = all of them")
# (3)
floors = {("goldilocks", 24, 2): 8650567, ("goldilocks", 24, 16): 1142637, ("babybear", 20, 4): 291051, ("koalabear", 21, 8): 302418}
for (f, log2n, inv_rho), a0 in floors.items():
    p, ext = FIELDS[f]
    n = 2 ** log2n
    assert unsafe_floor_agreement(n, n // inv_rho, p, ext, 128) == a0, (f, log2n, inv_rho)
    reserve = 1 - 1 / inv_rho - (1 - a0 / n)
    assert 2 ** -7.5 < reserve < 2 ** -5, reserve
print("(3) linter floors reproduced; reserve below capacity between 2^-7.5 and 2^-5")


# (4)
def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


n, N = 64, 7
C = Cyc(n)
chir = list(range(1, 2 * n, 4))
classes = sorted(set(klein(k, n) for k in chir))
rng = random.Random(11)
totals, odds = [], []
for _ in range(12):
    cls = rng.sample(classes, N)
    ks = [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]
    G = C.G(ks)
    Nm, v = abs(norm(C, G)), C.val(G)
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    assert v2(Nm) == v == n + 4 * N + Emin + 16, (ks, v, Emin)
    odd = Nm >> v
    assert all(odd % p for p in MENU.values())
    totals.append(math.log2(Nm))
    odds.append(math.log2(odd))
assert 337 < min(totals) and max(totals) < 581 and 165 < min(odds) and max(odds) < 409
assert 5 <= min(odds) / 31 and max(odds) / 31 <= 13.2
print("(4) one budget: total %.0f..%.0f bits = 172 two-adic + %.0f..%.0f odd; no menu prime divides any norm" % (min(totals), max(totals), min(odds), max(odds)))
print("o026ip OK")
