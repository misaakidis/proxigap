"""o026sl -- the turn recursion over the sheet cube at conductors 128 and 256, the sections that reach content two, and lifts over one to
three octaves with harmonics and subharmonics.  Sections s of the fold Z/2h -> Z/h over V = [0, h) minus W give T_s = {v + h s(v)}; the
records e_j(T_s) have content r and order J_r (v = h r + J_r).  (K1++) holds throughout (no record reaches a third turn); content two occurs
only on the rigid fold W = {0, h/2} at the middle layer, and there exactly for the sections that are periodic (functions of v modulo 8 or 16):
every such section has r = 2, random sections almost never; the maximal valuation over sections is 5h/2 exactly (J_2 = h/2), two turns and a
half, sharpening NS1003's base-section law 5h/2 - 6.  Lifting a base configuration over a = 1, 2, 3 octaves (sub-sheets c(v) in [0, 2^a))
leaves the records' valuation unchanged in absolute units (the depth is intrinsic to the base conductor), the harmonics p_j(T) have content
at most one with exactly one turn at the octagon frequency h'/8, and the fold covariance p_(2j)(T) = p_j(T^2) is exact (framework section
250, places note section 18).

Claims.
  (1) [T] conductor 128, families W = {0,32}, {0,8}, {0,8,16}, {} with 64 sections each (base, parity, mod-4, half, 60 random, seed 128), every
          layer: content histograms {0: 2944, 1: 956, 2: 4}, {0: 3712, 1: 192}, {0: 3456, 1: 384}, {0: 4032}; the four content-two records are
          the four structured sections of the rigid fold at the middle layer j = 31, each with (r, J) = (2, 26), v = 154; max v on the others
          114, 90, 63.  Conductor 256 with 16 sections (seed 256): rigid fold {0: 1504, 1: 492, 2: 4} with the four structured sections at
          j = 63, (2, 58), v = 314; two-point defect {0: 1888, 1: 112}, max 214; ground state {0: 2032}, max 127.
  (2) [T] rigid fold at 128, middle layer: all 256 sections that are functions of v mod 8 have r = 2 (J in {22: 128, 26: 64, 32: 64}); 600 random
          sections that are functions of v mod 16 (seed 11) all have r = 2 (J in {14, 18, 22, 26, 32}); 1500 random sections: r = 1 on 1497
          (J from 30 to 62 in steps of 4 with halving counts) and r = 2 on 3; single flips of the base: 14 of 62 reach r = 2.  Max v = 160 = 5h/2.
  (3) [T] base h0 = 32, lifts over a = 1, 2, 3 octaves (3 structured + 8 random sections, seed 3): records' max valuation 64 (rigid fold), 31
          (ground state), 56 (two-point defect) at every a; no record of content two; harmonics content at most one, max exactly h' = one
          turn, attained at the octagon frequency h'/8 on the rigid fold; p_(2j)(T) = p_j(T^2) on every even harmonic tested.
  (4) [D] in the Heisenberg language: a periodic section is a stabilizer state of the shift by its period, and content two is its resonance.
Runtime: about 3 min.
"""
import itertools
import random
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026sk_k1_turn_recursion import records, reduce_fold, turns  # noqa: E402


def cube(h, families, nsec, seed):
    rng = random.Random(seed)
    out = {}
    for W in families:
        V = [v for v in range(h) if v not in W]
        secs = [("base", {v: 0 for v in V}), ("parity", {v: v % 2 for v in V}), ("mod4", {v: 1 if v % 4 == 0 else 0 for v in V}),
                ("half", {v: 1 if v >= h // 2 else 0 for v in V})]
        secs += [(f"rnd{i}", {v: rng.randrange(2) for v in V}) for i in range(nsec)]
        hist, maxv, deep = {}, 0, []
        for sname, s in secs:
            E = records([v + h * s[v] for v in V], h)
            for j in range(1, len(V)):
                r, J = turns(reduce_fold(E[j], h), h)
                assert r is not None
                hist[r] = hist.get(r, 0) + 1
                maxv = max(maxv, h * r + J)
                if r >= 2:
                    deep.append((sname, j, r, J))
        out[tuple(sorted(W))] = (hist, maxv, deep)
    return out


def run():
    t0 = time.time()
    c128 = cube(64, [{0, 32}, {0, 8}, {0, 8, 16}, set()], 60, 128)
    assert c128[(0, 32)][0] == {0: 2944, 1: 956, 2: 4} and c128[(0, 32)][1] == 154
    assert sorted(c128[(0, 32)][2]) == sorted([(s, 31, 2, 26) for s in ("base", "parity", "mod4", "half")])
    assert c128[(0, 8)][0] == {0: 3712, 1: 192} and c128[(0, 8)][1] == 114
    assert c128[(0, 8, 16)][0] == {0: 3456, 1: 384} and c128[(0, 8, 16)][1] == 90
    assert c128[()][0] == {0: 4032} and c128[()][1] == 63  # (1)
    c256 = cube(128, [{0, 64}, {0, 16}, set()], 12, 256)
    assert c256[(0, 64)][0] == {0: 1504, 1: 492, 2: 4} and c256[(0, 64)][1] == 314
    assert sorted(c256[(0, 64)][2]) == sorted([(s, 63, 2, 58) for s in ("base", "parity", "mod4", "half")])
    assert c256[(0, 16)][0] == {0: 1888, 1: 112} and c256[(0, 16)][1] == 214 and c256[()][0] == {0: 2032} and c256[()][1] == 127
    # (2) sections of the rigid fold at 128, middle layer
    h, j = 64, 31
    V = [v for v in range(h) if v not in (0, 32)]

    def content(s):
        return turns(reduce_fold(records([v + h * s[v] for v in V], h)[j], h), h)

    rng = random.Random(11)
    hr = {}
    for _ in range(1500):
        s = {v: rng.randrange(2) for v in V}
        r, J = content(s)
        hr[(r, J)] = hr.get((r, J), 0) + 1
    assert sum(c for (r, J), c in hr.items() if r == 1) == 1497 and sum(c for (r, J), c in hr.items() if r == 2) == 3
    assert hr[(1, 30)] == 752 and hr[(1, 34)] == 350 and max(h * r + J for (r, J) in hr) <= 160
    h8 = {}
    for bits in itertools.product((0, 1), repeat=8):
        r, J = content({v: bits[v % 8] for v in V})
        h8[(r, J)] = h8.get((r, J), 0) + 1
    assert h8 == {(2, 22): 128, (2, 26): 64, (2, 32): 64}
    h16 = {}
    for _ in range(600):
        bits = [rng.randrange(2) for _ in range(16)]
        r, J = content({v: bits[v % 16] for v in V})
        h16[(r, J)] = h16.get((r, J), 0) + 1
    assert all(r == 2 for (r, J) in h16) and set(J for (r, J) in h16) == {14, 18, 22, 26, 32}
    flips = {}
    for v0 in V:
        r, J = content({v: (1 if v == v0 else 0) for v in V})
        flips[(r, J)] = flips.get((r, J), 0) + 1
    assert flips == {(1, 30): 32, (1, 60): 16, (2, 24): 8, (2, 32): 6}
    maxv = max(h * r + J for d in (hr, h8, h16, flips) for (r, J) in d)
    assert maxv == 160 == 5 * h // 2  # (2)
    # (3) lifts over octaves
    h0 = 32
    rng = random.Random(3)
    res = {}
    for a in (1, 2, 3):
        hp = 2 ** a * h0
        for W, name in (({0, 16}, "rigid"), (set(), "ground"), ({0, 8}, "defect")):
            V = [v for v in range(h0) if v not in W]
            secs = [("base", {v: 0 for v in V}), ("top", {v: 2 ** a - 1 for v in V}), ("ramp", {v: v % 2 ** a for v in V})]
            secs += [(f"rnd{i}", {v: rng.randrange(2 ** a) for v in V}) for i in range(8)]
            maxe = maxh = 0
            rmax_e = rmax_h = 0
            octa = False
            cov_ok = cov_n = 0
            for sname, c in secs:
                T = [v + h0 * c[v] for v in V]
                E = records(T, hp)
                for jj in range(1, len(T)):
                    r, J = turns(reduce_fold(E[jj], hp), hp)
                    assert r is not None
                    maxe, rmax_e = max(maxe, hp * r + J), max(rmax_e, r)
                for jj in range(1, 2 * hp):
                    vec = np.zeros(2 * hp, dtype=object)
                    for t in T:
                        vec[(jj * t) % (2 * hp)] += 1
                    r, J = turns(reduce_fold(vec, hp), hp)
                    if r is None:
                        continue
                    v = hp * r + J
                    maxh, rmax_h = max(maxh, v), max(rmax_h, r)
                    if v == hp and jj == hp // 8 and sname == "base":
                        octa = True
                    if jj % 2 == 0:
                        T2 = [(2 * t) % (2 * hp) for t in T]
                        vec2 = np.zeros(2 * hp, dtype=object)
                        for t in T2:
                            vec2[((jj // 2) * t) % (2 * hp)] += 1
                        cov_n += 1
                        cov_ok += bool(all(vec2 == vec))
            res[(a, name)] = (maxe, rmax_e, maxh, rmax_h, octa, cov_ok == cov_n)
    for a in (1, 2, 3):
        hp = 2 ** a * h0
        assert res[(a, "rigid")] == (64, 1 if a == 1 else 0, hp, 1, True, True), res[(a, "rigid")]
        assert res[(a, "ground")][:2] == (31, 0) and res[(a, "ground")][3] == 0 and res[(a, "ground")][5]
        assert res[(a, "defect")][:2] == (56, 0) and res[(a, "defect")][2] == hp and res[(a, "defect")][3] == 1 and res[(a, "defect")][5]  # (3)
    print(f"(1) cubes at 128/256: content two only on the rigid fold's structured sections at the middle layer; (2) periodic sections of the rigid fold all "
          f"reach content two, random 3/1500, max v 160 = 5h/2; (3) lifts over 1-3 octaves: records' valuations fixed (64, 31, 56), harmonics one turn "
          f"at the octagon frequency, fold covariance exact")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
