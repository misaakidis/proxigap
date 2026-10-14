"""o026sd -- the product formula at the torsion point, place by place: the norm N = Res(phi^k, Q) = prod over the level's torsion points tau
of Q(tau) is one integer whose 2-part is the depth, whose odd part is carried only by primes at which the level's polygon exists, and whose
archimedean size is a sum of logarithms of the certificate's values on the polygon, small and concentrated on few vertices; the ceiling
"depth <= Lucas order + half a turn" is the statement that the split primes must carry everything the archimedean size has beyond the Lucas
order and half a turn (framework section 243).

Setting.  Levels 64 (k = 3, 8 torsion points tau_a = 2 cos((2a+1) pi/16)) and 128 (k = 4, 16 points); Q = (c - 2) P~ from o026rn; N from
o026sb.norm (Bareiss determinant of multiplication by Q on Z[c]/(phi^k)); the residue degree of an odd prime p at level n is the order of p in
(Z/(n/2))^x / {+-1}, the degree of the primes above p in the real cyclotomic field Q(zeta_(n/2))^+.  Census at 64: 40 random live chiral
seven-sets (seed 2026), the 64 resonant readings of o026rx (square + pair at phase 4 + point at phase 8), the loss set and the orbit.

Claims.
  (1) [P] N = +-prod_tau Q(tau) exactly (phi^k is monic with these roots); checked in 300-digit arithmetic against the exact integer on every set.
          Hence  v2(N) log 2 + sum_(p odd) v_p(N) log p = sum_tau log|Q(tau)|: the depth at 2 and the collisions at the odd primes are the two
          finite parts of one archimedean budget.
  (2) [T] the archimedean side is small: log2|N| lies in [20, 51] on all 106 readings at level 64 (degrees 100 to 370 evaluated at eight
          points of modulus up to 2), and in [82, 86] on the orbit and its two lifts at 128; on four resonant readings N = 2^d exactly (d = 20, 20,
          26, 27; the last two are accidents whose whole budget is spent at 2).
  (3) [T] the odd divisors are the split primes: every odd prime dividing N enters with exponent a multiple of its residue degree; in the
          census 164 prime factors, 163 of residue degree one (p = +-1 mod 32) and one of residue degree two (p = 17 mod 32) with exponent
          exactly 2; at 128 the six odd primes of the three sets are all +-1 mod 64 with exponent one.  So the odd budget is spent only at
          primes where the level's polygon exists, and almost always at primes where it exists with residue degree one.
  (4) [T] the ceiling d <= j + 4 holds on 106 of 106 readings; the resonant family's d - j takes the values {-7, -4, -3, -2, 0, 2, 3, 4}, the
          maximal accident saturating the half turn exactly; in the product-formula variables the ceiling reads
          odd bits >= log2|N| - j - half turn, a floor on the divisibility of N by split primes.
  (5) [T] the archimedean mass sits on few vertices: on the orbit at 64, 18.4 of 31.6 bits on the vertex nearest the fixed point 2 and under
          six bits on each other vertex; which vertex carries the maximum varies with the set (the nearest-to-2 vertex on 25 of 106).
Requires sympy and mpmath.  Runtime: about 1 min.
"""
import itertools
import math
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import mpmath as mp  # noqa: E402
from sympy import factorint  # noqa: E402

from o026rn_octave_ring import pmul, ptilde, v2  # noqa: E402
from o026sb_orbit_formula import d_tower, live, norm  # noqa: E402

mp.mp.dps = 300


def horner(Q, x):
    s = mp.mpf(0)
    for q in reversed(Q):
        s = s * x + q
    return s


def resdeg(p, half_n):
    """order of p in (Z/half_n)^x modulo +-1."""
    x, f = p % half_n, 1
    while x not in (1, half_n - 1):
        x, f = (x * p) % half_n, f + 1
    return f


def analyse(ks, k):
    n = 8 * 2 ** k
    Q = pmul([-2, 1], ptilde(ks))
    N = norm(Q, k)
    d = v2(abs(N))
    odd = abs(N) >> d
    j = next(e for e, q in enumerate(Q) if q % 2)
    assert d_tower(Q, k) == d
    vals = [horner(Q, 2 * mp.cos((2 * a + 1) * mp.pi / 2 ** (k + 1))) for a in range(2 ** k)]
    prod = mp.mpf(1)
    for v in vals:
        prod *= v
    assert abs(abs(prod) - abs(N)) < mp.mpf(10) ** (-100) * abs(N), ks  # (1), up to the sign of the resultant
    logs = [float(mp.log(abs(v), 2)) for v in vals]
    fac = factorint(odd)
    return dict(ks=ks, j=j, d=d, logN=math.log2(abs(N)), fac=fac, degs={p: resdeg(p, n // 2) for p in fac}, logs=logs)


def run():
    t0 = time.time()
    rng = random.Random(2026)
    rows = []
    while len(rows) < 40:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, 64):
            rows.append(("random", analyse(ks, 3)))
    arc = [1, 17, 33, 49]
    for tp in (0, 1):
        for tq in (0, 2):
            p, q = 5 + 16 * tp, 9 + 16 * tq
            pts = [p, (p + 32) % 128, q]
            if len(set(x % 64 for x in arc + pts)) < 7:
                continue
            for bits in itertools.product((0, 1), repeat=4):
                ks = sorted(((x + 64 * b) if b else x) for x, b in zip(arc, bits)) + pts
                if live(ks, 64):
                    rows.append(("resonant", analyse(ks, 3)))
    rows.append(("loss", analyse([5, 9, 17, 37, 65, 97, 113], 3)))
    rows.append(("orbit", analyse([1, 5, 9, 17, 33, 37, 49], 3)))
    assert len(rows) == 106 and sum(1 for kd, _ in rows if kd == "resonant") == 64
    # (2)
    logs = [r["logN"] for _, r in rows]
    assert 20 <= min(logs) and max(logs) < 51, (min(logs), max(logs))
    pure = [(r["j"], r["d"]) for _, r in rows if not r["fac"]]
    assert sorted(pure) == [(20, 20), (20, 20), (24, 26), (24, 27)], pure  # N = 2^d exactly, two of them accidents
    # (3)
    primes = [(p, e, r["degs"][p]) for _, r in rows for p, e in r["fac"].items()]
    assert len(primes) == 164
    assert all(e % f == 0 for p, e, f in primes)
    assert sum(1 for p, e, f in primes if f == 1) == 163 and [(p % 32, e) for p, e, f in primes if f == 2] == [(17, 2)]
    # (4)
    assert all(r["d"] <= r["j"] + 4 for _, r in rows)
    dev = sorted(set(r["d"] - r["j"] for kd, r in rows if kd == "resonant"))
    assert dev == [-7, -4, -3, -2, 0, 2, 3, 4], dev
    assert sum(1 for kd, r in rows if kd == "resonant" and r["d"] != r["j"]) == 16
    assert all(r["d"] == r["j"] for kd, r in rows if kd == "random")
    # (5)
    orb = rows[-1][1]
    assert orb["j"] == orb["d"] == 20 and abs(orb["logN"] - 31.57) < 0.01 and orb["fac"] == {3041: 1}
    assert orb["logs"][0] > 18 and max(orb["logs"][1:]) < 6
    assert sum(1 for _, r in rows if max(range(len(r["logs"])), key=lambda i: r["logs"][i]) == 0) == 25
    # level 128
    big = [analyse(ks, 4) for ks in ([1, 5, 9, 17, 33, 37, 49], [1, 5, 9, 17, 33, 37, 113], [5, 9, 17, 37, 65, 97, 113])]
    assert [(r["j"], r["d"]) for r in big] == [(20, 20), (24, 24), (31, 31)]
    assert all(82 <= r["logN"] < 86 for r in big)
    p128 = [(p % 64, e, r["degs"][p]) for r in big for p, e in r["fac"].items()]
    assert len(p128) == 6 and all(res in (1, 63) and e == 1 and f == 1 for res, e, f in p128), p128
    print(f"106 readings at 64: log2|N| in [{min(logs):.1f}, {max(logs):.1f}], 164 odd prime factors (163 split, one of residue degree 2 squared), "
          f"ceiling d <= j + 4 on all, resonant d - j in {dev}; level 128: {[(r['j'], round(r['logN'], 1)) for r in big]}, odd primes {p128}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
