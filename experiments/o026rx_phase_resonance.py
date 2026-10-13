"""o026rx -- the phase resonance: an accident at level 64 needs a square, an antipodal pair and a point at the octave phases 0, pi/16, pi/8.
With the half-octagon arc {1, 17, 33, 49} (the lifts of a square one fold down) fixed and all sixteen lifts of its vertices, an antipodal
pair (p, p + 32) at phase +4 modulo 16 and a singleton at phase +8 produce deviations from the Lucas order on 16 of 64 readings; the other
eight phase combinations produce none on 416 readings; half-octagons with random extras produce none at levels 32 and 64, and a full
octagon one fold down (the half-16-gon with one extra) produces none on 128 readings in every chirality class (framework section 237).

Setting.  Level 64 (k = 3), exponents modulo 128, a lift adds 64; phases are residues modulo 16, the octagon's cell, relative to the arc's
anchor; Q = Psi / y_2 from o026rn, d the depth, j the Lucas order of Q; deviation = d != j.

Claims.
  (1) [T] phases: for pair phase fp in {4, 8, 12} and singleton phase fq in {4, 8, 12}, with two absolute placements each, the deviation
          counts are 16 at (4, 8) and 0 at the other eight combinations (readings 32 or 64 each as printed): the orbit's pattern (pair at
          pi/16, point at pi/8 from the square) is the only resonant one.
  (2) [T] half-octagons with three random extras (seed 2027), all sixteen lifts of the arc: 112 readings at level 32 and 192 at level 64,
          deviation on none.  In section 235's half-octagon census (seed 2026) the single deviating base is the one whose extras realise
          the phases (4, 8): square at 9, pair at 13, point at 1 modulo 16; the base with the same pole order but phases (8, 12) is silent.
  (3) [T] a full octagon one fold down: the half-16-gon a + 8{0..7} with one extra at level 64 and all 128 sign patterns on its seven
          non-anchor vertices (one base, seed 2028): no deviation in any chirality class of the signed resultant.
  (4) [D] the accident is a resonance of harmonics: the square is the fourth harmonic of the circle, the antipodal pair the second, the point
          the first, and placed at the partial rotations of consecutive octaves they alias onto one phase under the fold and interfere at
          the sampling point; the flip parity of section 236 is the half-turn rotation of the square's resultant that switches the
          interference.  Not proved.
Runtime: about 5 min.
"""
import cmath
import itertools
import math
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402

K, N, M = 3, 64, 128


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def deviates(ks):
    Q = pmul([-2, 1], ptilde(ks))
    d = d_tower(Q, K)
    if d is None:
        return None
    return d != next(e for e, q in enumerate(Q) if q % 2)


def claim_1():
    arc = [1, 17, 33, 49]
    out = {}
    for fp in (4, 8, 12):
        for fq in (4, 8, 12):
            n_read = n_dev = 0
            for tp in (0, 1):
                for tq in (0, 2):
                    p, q = 1 + fp + 16 * tp, 1 + fq + 16 * tq
                    pts = [p, (p + 32) % M, q]
                    if len(set(x % 64 for x in arc + pts)) < 7:
                        continue
                    for bits in itertools.product((0, 1), repeat=4):
                        ks = sorted(((x + 64 * b) if b else x) for x, b in zip(arc, bits)) + pts
                        if not live(ks, N):
                            continue
                        r = deviates(ks)
                        if r is None:
                            continue
                        n_read += 1
                        n_dev += r
            out[(fp, fq)] = (n_read, n_dev)
    assert out[(4, 8)] == (64, 16) and all(v[1] == 0 for key, v in out.items() if key != (4, 8)), out
    assert sum(v[0] for key, v in out.items() if key != (4, 8)) == 416
    return out


def claim_2():
    rng = random.Random(2027)
    out = {}
    for k in (2, 3):
        n = 8 * 2 ** k
        MM = 2 * n
        cls = list(range(1, MM, 4))
        sp = MM // 8
        n_read = n_dev = 0
        for _ in range(12):
            a = rng.choice(cls)
            arc = [(a + sp * i) % MM for i in range(4)]
            ext = rng.sample([c for c in cls if c not in arc and all((c - x) % n != 0 for x in arc)], 3)
            for bits in itertools.product((0, 1), repeat=4):
                ks = sorted(((x + n * b) if b else x) for x, b in zip(arc, bits)) + ext
                if len(set(x % MM for x in ks)) < 7 or not live(ks, n):
                    continue
                Q = pmul([-2, 1], ptilde(ks))
                d = d_tower(Q, k)
                if d is None:
                    continue
                n_read += 1
                n_dev += d != next(e for e, q in enumerate(Q) if q % 2)
        out[n] = (n_read, n_dev)
    assert out == {32: (112, 0), 64: (192, 0)}, out
    return out


def claim_3():
    rng = random.Random(2028)
    cls = list(range(1, M, 4))
    a = rng.choice(cls)
    arc = [(a + 8 * i) % M for i in range(8)]
    ext = rng.choice([c for c in cls if c not in arc and all((c - x) % N != 0 for x in arc)])
    z = cmath.exp(1j * math.pi / 8)
    cl = Counter()
    for bits in itertools.product((0, 1), repeat=7):
        ks = sorted([arc[0]] + [(x + N * b) if b else x for x, b in zip(arc[1:], bits)] + [ext])
        if not live(ks, N):
            continue
        r = deviates(ks)
        if r is None:
            continue
        e = (1,) + tuple(-1 if b else 1 for b in bits)
        s = sum(e[i] * z ** i for i in range(8))
        ang = round(math.degrees(cmath.phase(s)) % 45, 2)
        cl[("even-axis" if ang == 33.75 else "odd-rot" if ang == 11.25 else "other", r)] += 1
    assert sum(cl.values()) == 128 and all(not key[1] for key in cl), dict(cl)
    return dict(cl)


if __name__ == "__main__":
    t0 = time.time()
    c1 = claim_1()
    c2 = claim_2()
    c3 = claim_3()
    print(f"(1) (pair phase, singleton phase) -> (readings, deviations): {c1}; (2) half-octagons with random extras at 32, 64: {c2}; (3) half-16-gon with one extra by chirality class: {c3}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
