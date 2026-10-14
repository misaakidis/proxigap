"""o026sj -- resonance across odd mods, and the order of the second Witt coordinate.  The certificate of a chiral seven-point configuration at
level 64 vanishes exactly at a primitive 4m-th root of unity for odd m (the m-gon's cosine is a zero of Q) exactly when the configuration,
read modulo 4m, has a collision: two exponents coincident, conjugate (a + b = 0) or antipodal (a - b = 2m) modulo 4m.  On the orbit, the two
accidents, the loss set, the third accident and four random live sets (nine sets, odd m from 3 to 39) every such zero is explained by a
collision and none is unexplained: the odd-torsion factors of section 245 are the configuration aliased onto a smaller polygon and dying
there, neutral at every place.  The second Witt coordinate delta(Psi) = (Psi(t^2) - Psi(t)^2)/2 has (t + 1)-adic order modulo 2 equal to
264 = 4 turns + 8 on the orbit, the accident d = 28 and the loss d = 24 alike, so its order does not decide the third-turn deviation, and its
two parts modulo 2 (the second bits of the coefficients at even positions, and e_2 of the odd support) always have the same order (places
note section 14, framework section 248).

Claims.
  (1) [T] odd-torsion zeros of Psi: orbit {3, 13}, acc4 {}, acc2 {3, 5}, loss {}, acc3 {3}, rnd0 {5}, rnd1 {3, 5, 9, 11, 33}, rnd2 {3, 5},
          rnd3 {}; each is explained by a collision modulo 4m and none is unexplained.
  (2) [T] delta(Psi): order 264 at t = 1 mod 2 on the orbit (parts 8, 8), on [1, 17, 49, 97, 5, 37, 9] (d = 28; parts 40, 40) and on the loss set
          (d = 24; parts 24, 24); the two parts have equal order on all three.  [X] for the chat hypothesis that the order of the second Witt
          coordinate decides the third-turn accident.
Requires sympy.  Runtime: about 2 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from sympy import Poly, ZZ, cyclotomic_poly, rem, symbols  # noqa: E402

from o026ns_chebyshev_line import psi_poly  # noqa: E402
from o026rn_octave_ring import pmul  # noqa: E402
from o026sb_orbit_formula import live  # noqa: E402

X = symbols("x")


def ord1(b):
    b = [v % 2 for v in b]
    while b and b[-1] == 0:
        b.pop()
    if not b:
        return None
    m = 0
    while True:
        if sum(b) % 2:
            return m
        q, r = [0] * (len(b) - 1), 0
        for i in range(len(b) - 1, 0, -1):
            q[i - 1] = b[i] ^ r
            r = q[i - 1]
        b, m = q, m + 1
        while b and b[-1] == 0:
            b.pop()
        if not b:
            return None


def witt_orders(coeffs):
    a = list(coeffs)
    sq = pmul(a, a)
    fro = [0] * (2 * len(a))
    for i, c in enumerate(a):
        fro[2 * i] = c
    delta = [(f - s) // 2 for f, s in zip(fro, sq + [0] * (len(fro) - len(sq)))]
    bits = [0] * len(delta)
    for i, c in enumerate(a):
        if c % 4 in (2, 3):
            bits[2 * i] ^= 1
    supp = [i for i, c in enumerate(a) if c % 2]
    e2 = [0] * len(delta)
    for i, j in itertools.combinations(supp, 2):
        e2[i + j] ^= 1
    return ord1(delta), ord1(bits), ord1(e2)


def run():
    t0 = time.time()
    sets = {"orbit": [1, 5, 9, 17, 33, 37, 49], "acc4": [1, 17, 49, 97, 5, 37, 9], "acc2": [1, 17, 33, 113, 5, 37, 9],
            "loss": [5, 9, 17, 37, 65, 97, 113], "acc3": [1, 33, 49, 81, 5, 37, 41]}
    rng = random.Random(2026)
    i = 0
    while len(sets) < 9:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, 64):
            sets[f"rnd{i}"] = ks
            i += 1
    expect = {"orbit": [3, 13], "acc4": [], "acc2": [3, 5], "loss": [], "acc3": [3], "rnd0": [5], "rnd1": [3, 5, 9, 11, 33], "rnd2": [3, 5], "rnd3": []}
    for name, ks in sets.items():
        coeffs, _ = psi_poly(ks)
        P = Poly(list(reversed(coeffs)), X, domain=ZZ)
        zeros, unexpl = [], []
        for m in range(3, 40, 2):
            if rem(P, Poly(cyclotomic_poly(4 * m, X), X, domain=ZZ)).is_zero:
                zeros.append(m)
                M = 4 * m
                if not any((a - b) % M == 0 or (a + b) % M == 0 or (a - b) % M == 2 * m or (a + b) % M == 2 * m for a, b in itertools.combinations(ks, 2)):
                    unexpl.append(m)
        assert zeros == expect[name] and not unexpl, (name, zeros, unexpl)  # (1)
    w = {name: witt_orders(psi_poly(sets[name])[0]) for name in ("orbit", "acc4", "loss")}
    assert w == {"orbit": (264, 8, 8), "acc4": (264, 40, 40), "loss": (264, 24, 24)}, w  # (2)
    print(f"odd-torsion zeros all explained by collisions mod 4m on 9 sets: {expect}; second Witt coordinate orders {w}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
