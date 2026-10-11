"""o026ky -- the lift law: in binary, a lift is a top-bit flip; the lift term u of the certificate vanishes off equality in the square-wave law,
and at equality it is one parity bit of the top quad times a bounded jump (framework section 162).

Notation (sections 113, 145, 156).  For a seven-point chiral configuration with lifts, excess = v(G) - 28 - n - E_min = skeleton + u, the
skeleton being lift-independent; W is the largest square-wave order on the 2-adic tree (pairs 2^b, complete quads 2^a + 2^b); a top quad has
both pairs at the quarter-turn depth.  A lift k -> k + n multiplies a point by x^n = -1: in the carry-free model it is x^k -> x^k (1 + pi^n),
invisible below one turn, which is why lemma (U) lives one Witt level above lemma (S).

Claims.
  (1) [P] the global flip.  Lifting all points multiplies every point by -1; since G(ix) = -G(x) (section 147), G(-x) = G(x), so only the
          64 lift patterns modulo the global flip matter, and the Galois group (odd multipliers mod 2n) preserves lift patterns.
  (2) [T] off equality there is no lift term: u = 0 for every lift on every class set with skeleton != W - 4.  Exhaustively at level 64 in the
          scratch census adj_census.py (all 11 440 class sets x 128 lifts, file adj_64_7.jsonl); re-checked here on 100 random Galois orbits off
          equality with all 64 relative lift patterns.
  (3) [T] at equality (the 60 Galois orbits of the 960 class sets with skeleton = W - 4 at level 64, all lifts):
          - the {3, 5} quad (W = 40, skeleton 36): u is lift-independent, 4 on 256 class sets and 12 on 256;
          - the octagon with one top quad (W = 48, skeleton 44, 432 class sets): u = 4 + 8t when the parity of the four quad lift bits equals a
            bit eps(A) of the class set, and u = 4 otherwise, with t in {1, 2, 3} (on 96, 192, 144 class sets) and no dependence on the singles;
          - the three-pair orbit a(1, 5, 9, 17, 33, 37, 49) (16 class sets, a third quarter-turn pair beside the octagon): the lifts outside the
            quad enter and u takes 4, 36, 52, 60, 68, with maximum
            68 = n + 4, lemma (U)'s bound.
          So at 64 lemma (U) is: one parity bit of the top quad switches a jump of 8t, t <= 3, except on one orbit, where it reaches one turn.
Runtime: about 4 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def quads(ks, n):
    def d(a, b):
        return v2((a - b) % n)
    out = []
    for Q in itertools.combinations(range(len(ks)), 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            b = d(ks[p], ks[q])
            if d(ks[r], ks[s]) != b:
                continue
            cross = {d(ks[p], ks[r]), d(ks[p], ks[s]), d(ks[q], ks[r]), d(ks[q], ks[s])}
            if len(cross) == 1 and min(cross) < b:
                out.append((2 ** min(cross) + 2 ** b, (p, q), (r, s), min(cross), b))
    return out


def W_tree(ks, n):
    return max([q[0] for q in quads(ks, n)] + [2 ** v2((a - b) % n) for a, b in itertools.combinations(ks, 2)])


def claim_1():
    C = Cyc(64)
    rng = random.Random(1)
    for _ in range(10):
        ks = [k + 64 * rng.randint(0, 1) for k in rng.sample(range(1, 64, 4), 7)]
        assert C.val(C.sub(C.G(ks), C.G([k + 64 for k in ks]))) is None


def lift_table(C, ks, n):
    out = {}
    for bits in itertools.product((0, 1), repeat=len(ks) - 1):
        bits = (0,) + bits
        out[bits] = C.val(C.G([k + n * b for k, b in zip(ks, bits)]))
    return out


def claims_2_3():
    n, C = 64, Cyc(64)
    reps = {}
    for cls in itertools.combinations(range(1, n, 4), 7):
        key = min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4))
        reps[key] = reps.get(key, 0) + 1
    eq, off = [], []
    info = {}
    for ks in reps:
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        sk = (C.val(D5(C, list(ks))) - 40 - 2 * Emin) // 2
        w = W_tree(list(ks), n)
        info[ks] = (sk, Emin, w)
        (eq if sk == w - 4 else off).append(ks)
    assert len(eq) == 60 and sum(reps[k] for k in eq) == 960
    rng = random.Random(162)
    for ks in rng.sample(off, 100):
        sk, Emin, w = info[ks]
        for v in lift_table(C, list(ks), n).values():
            assert v - 28 - n - Emin - sk == 0, ks
    w40 = Counter()
    oct_t = Counter()
    orbit16 = Counter()
    for ks in eq:
        sk, Emin, w = info[ks]
        tab = lift_table(C, list(ks), n)
        us = {b: v - 28 - n - Emin - sk for b, v in tab.items()}
        if w == 40:
            assert len(set(us.values())) == 1 and set(us.values()) <= {4, 12}
            w40[next(iter(us.values()))] += reps[ks]
            continue
        top = [q for q in quads(list(ks), n) if q[4] == 5 and q[3] >= 3]
        assert w == 48 and sk == 44 and len(top) == 1
        _, (p, q), (r, s), _, _ = top[0]
        par = {}
        for b, u in us.items():
            par.setdefault(b[p] ^ b[q] ^ b[r] ^ b[s], set()).add(u)
        vals = sorted(set(us.values()))
        if all(len(x) == 1 for x in par.values()):
            assert len(vals) == 2 and vals[0] == 4 and (vals[1] - 4) % 8 == 0 and 1 <= (vals[1] - 4) // 8 <= 3 and par[0] != par[1], (ks, vals)
            oct_t[(vals[1] - 4) // 8] += reps[ks]
        else:
            orbit = sorted(set(tuple(sorted((a * k) % n for k in (1, 5, 9, 17, 33, 37, 49))) for a in range(1, n, 4)))
            assert tuple(sorted(ks)) in orbit, ks
            for u in us.values():
                orbit16[u] += reps[ks]
    assert dict(w40) == {4: 256, 12: 256}, dict(w40)
    assert dict(oct_t) == {1: 96, 2: 192, 3: 144}, dict(oct_t)
    assert set(orbit16) == {4, 36, 52, 60, 68} and max(orbit16) == n + 4 and sum(orbit16.values()) == 16 * 64, dict(orbit16)
    return dict(w40), dict(oct_t), dict(orbit16)


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) the global flip leaves G unchanged")
    w40, octt, orb = claims_2_3()
    print(f"(2) u = 0 off equality on 100 orbits x 64 lifts; (3) at equality: {{3,5}} quad u (class sets) {w40}; octagon jump t (class sets) {octt}; "
          f"three-pair orbit u (class set x lift) {orb}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
