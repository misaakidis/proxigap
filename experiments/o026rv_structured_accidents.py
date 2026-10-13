"""o026rv -- structured accidents and the asymmetric law: accidents live on arcs of regular sub-polygons.  Half-octagons (four consecutive
octagon vertices) with random extras produce gains and losses of two and three sides, every accident a regular orbit of eight zeros with
approach a <= 3/8; the orbit's shape under odd multipliers and shifts produces gains of two, three and four sides, all regular eight-zero
orbits with approach a <= 1/2, and losses down to seven sides -- one reading loses 7/8 of a turn while keeping its turn count -- so the
two-sided half-turn law of section 231 is retracted on the loss side and replaced by the asymmetric law q0 2^k <= d <= j + 2^(k-1): a turn
floor below (the staircase) and half a turn above (the mass); arcs of three 16-gon vertices and pairs of quarter-turn pairs produce no
accident at all (framework section 235).

Setting.  Level 64 (k = 3, turn = 8 sides); Q = Psi / y_2 from o026rn; j = Lucas order of Q, q0 = floor(j / 8), d = depth, S = least action,
mass = d - S, zeros in the residue disk and the approach a as in o026rt; families generated with random.Random(2026) exactly as in the
scratch census structured.py.

Claims.
  (1) [T] half-octagon family (12 arcs a + 16{0,1,2,3} with 3 extras, 16 lifts of the arc each): 160 live readings, d - j = -3, -2, 0, 2, 3
          with counts 2, 2, 152, 2, 2; masses 2 (twice) and 3 (twice); every accident a regular orbit of 8 zeros; max a = 3/8.
  (2) [T] orbit shapes (base {0, 1, 2, 4, 8, 9, 12}, multipliers 1, 3, 5, 7, 9, 11, shifts 0, 3, 7, 16 lifts of the arc): 288 live readings,
          d - j in {-7, -4, -3, -2, 0, 2, 3, 4} with counts 1, 1, 6, 8, 256, 8, 6, 2; masses 2, 3, 4 with counts 8, 6, 2; every accident a
          regular orbit of 8 zeros; max a = 1/2.  The loss of seven is (5, 9, 17, 37, 65, 97, 113): j = 31, d = S = 24, q0 = 3, staircase
          holds, no mass -- the depth falls from position 7 to position 0 of the same turn.
  (3) [T] arcs of three 16-gon vertices with four extras (32 readings) and two quarter-turn pairs with three extras (96 readings): d = j
          throughout.
  (4) [X] the two-sided half-turn law |d - j| <= 2^(k-1) of section 231 claim (5): refuted on the loss side by (2).
  (5) [C] the asymmetric law: at every live level q0 2^k <= d_n(Q) <= j + 2^(k-1); the lower bound is the staircase (o026rq), the upper
          bound is the per-zero approach a <= 1/2 (o026rt).  Holds on every reading of this census and of o026rr.
Runtime: about 5 min.
"""
import itertools
import random
import sys
import time
from collections import Counter
from fractions import Fraction
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def hasse(Q, m):
    return [comb(e, m) * q for e, q in enumerate(Q)][m:] or [0]


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


K = 3


def read(ks):
    Q = pmul([-2, 1], ptilde(ks))
    d = d_tower(Q, K)
    if d is None:
        return None
    S = min(e + 8 * v2(abs(q)) for e, q in enumerate(Q) if q)
    j = next(e for e, q in enumerate(Q) if q % 2)
    rec = {"d-j": d - j, "mass": d - S, "j": j, "d": d, "S": S}
    assert d >= (j // 8) * 8  # the turn floor
    if d > S:
        tay = [d_tower(hasse(Q, m), K) for m in range(0, 10)]
        mstar = next(m for m, t in enumerate(tay) if t is not None and m + t == S)
        a = Fraction(d - S, mstar)
        reg = all(tay[m] is None or Fraction(tay[m]) >= d - m * (1 + a) for m in range(1, mstar)) and Fraction(tay[mstar]) == d - mstar * (1 + a)
        rec.update({"zeros": mstar, "a": a, "regular": reg})
    return rec


def families(rng):
    cls = list(range(1, 128, 4))

    def famA():
        for _ in range(12):
            a = rng.choice(range(1, 128, 4))
            arc = [(a + 16 * i) % 128 for i in range(4)]
            ext = rng.sample([c for c in cls if c not in arc and all((c - x) % 64 != 0 for x in arc)], 3)
            for bits in itertools.product((0, 1), repeat=4):
                yield sorted(((x + 64 * b) % 256 if b else x) for x, b in zip(arc, bits)) + ext

    def famB():
        for _ in range(12):
            a = rng.choice(range(1, 128, 4))
            arc = [(a + 8 * i) % 128 for i in range(3)]
            ext = rng.sample([c for c in cls if c not in arc], 4)
            for bits in itertools.product((0, 1), repeat=3):
                yield sorted(((x + 64 * b) if b else x) for x, b in zip(arc, bits)) + ext

    def famC():
        for _ in range(12):
            a, b = rng.sample(range(1, 128, 4), 2)
            if (a - b) % 32 == 0:
                continue
            pts = [a, (a + 32) % 128, b, (b + 32) % 128]
            ext = rng.sample([c for c in cls if c not in pts], 3)
            for bits in itertools.product((0, 1), repeat=4):
                yield sorted(((x + 64 * bb) if bb else x) for x, bb in zip(pts, bits)) + ext

    def famD():
        base = [0, 1, 2, 4, 8, 9, 12]
        for u in (1, 3, 5, 7, 9, 11):
            for s in (0, 3, 7):
                ks = sorted((1 + 4 * ((u * (j + s)) % 32)) for j in base)
                arcpts = [x for x in ks if (x - ks[0]) % 16 == 0][:4]
                for bits in itertools.product((0, 1), repeat=4):
                    up = [p for p, b in zip(arcpts, bits) if b]
                    yield sorted((x + 64 if x in up else x) for x in ks)

    return (("A", famA), ("B", famB), ("C", famC), ("D", famD))


def run():
    rng = random.Random(2026)
    out = {}
    for name, gen in families(rng):
        dist, masses, amax, irregular, n = Counter(), Counter(), Fraction(0), 0, 0
        worst = None
        for ks in gen():
            if len(set(x % 128 for x in ks)) < 7 or not live(ks, 64):
                continue
            r = read(ks)
            if r is None:
                continue
            n += 1
            dist[r["d-j"]] += 1
            if r["mass"] > 0:
                masses[r["mass"]] += 1
                irregular += (not r["regular"]) or r["zeros"] != 8
                amax = max(amax, r["a"])
            if r["d-j"] < -4:
                worst = (ks, r["j"], r["d"], r["S"])
        out[name] = (n, dict(sorted(dist.items())), dict(sorted(masses.items())), irregular, amax, worst)
    assert out["A"][:5] == (160, {-3: 2, -2: 2, 0: 152, 2: 2, 3: 2}, {2: 2, 3: 2}, 0, Fraction(3, 8)), out["A"]
    assert out["B"][:5] == (32, {0: 32}, {}, 0, 0) and out["C"][:5] == (96, {0: 96}, {}, 0, 0), (out["B"], out["C"])
    assert out["D"][:5] == (288, {-7: 1, -4: 1, -3: 6, -2: 8, 0: 256, 2: 8, 3: 6, 4: 2}, {2: 8, 3: 6, 4: 2}, 0, Fraction(1, 2)), out["D"]
    assert out["D"][5] == ([5, 9, 17, 37, 65, 97, 113], 31, 24, 24), out["D"][5]
    return out


if __name__ == "__main__":
    t0 = time.time()
    o = run()
    for name, v in o.items():
        print(f"family {name}: readings {v[0]}, d-j {v[1]}, masses {v[2]}, irregular {v[3]}, max a {v[4]}, loss below -4: {v[5]}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
