"""o026so -- the forces and the quadric: the smallest move of the fold is the Euler derivation D_v = x_v d/dx_v, a sheet flip is its half-turn
integral, and the digits of a section's record are polynomial in the section with the forces as coefficients.  For a fold image V and a
section s (sheet signs), with E_V(X) = prod (1 + x_v X) and the force F_v := D_v e_j(V) = x_v sum_m (-x_v)^m e_(j-1-m)(V),
        e_j(T_s) = e_j(V) - 2 sum_(v in s) F_v + 4 sum_(u<v in s) G_uv  (mod 8),   G_uv = x_u x_v [X^(j-2)] E_V / ((1 + x_u X)(1 + x_v X)),
so digit 1 is constant, digit 2 is F2-linear in s with the forces mod 2 as coefficients, and digit 3 is the quadric
Q(s) = b + sum_s g_v + sum_(u<v in s) (G_uv + f_u f_v) with f, g the digits of the forces, b the third digit of e_j(V).  Content >= 2 is the
affine subspace A = {s : sum_s f_v = a} (a the second digit of e_j(V)); content >= 3 is the zero set of Q on A.  Euler's identity
sum_v D_v e_j = j e_j makes the sum of all forces the degree times the record.  Rigid fold at conductor 128, middle layer (places note
section 22, framework section 253).

Claims.
  (1) [P] the congruence mod 4 and Euler's identity; [T] exact on 33 sections (base, parity, mod-8, thirty random).
  (2) [T] the force matrix over F2 has rank 10 (62 columns, 64 rows) and the system is solvable: the content-two locus is an affine subspace
          of dimension 52, density 2^-10 (19 of 20000 random sections; the census of section 250 saw 3 of 1500); all 256 sections periodic
          mod 8 lie in it; the single flips in it are exactly the 14 vertices v = 0 mod 4 of the 16-gon other than 0 and 32; content >= 2
          coincides with membership on 100 sections tested by the turn recursion.
  (3) [T] the mod-8 formula with cross terms is exact on 12 random sections; the quadric Q sampled on 3000 points of A (seed 11) has no zero
          (no section of content three found, as (K1++) requires) and no coordinate identically 1 on the sample: there is no one-coordinate
          certificate of content <= 2 on A; the 64 quadrics exclude content three only jointly.
  (4) [P] the forces are removal records: F_v = x_v e_(j-1)(V minus v) and G_uv = x_u x_v e_(j-2)(V minus {u, v}) exactly, because
          E_V/(1 + x_v X) = E_(V minus v); hence the section's record is the inclusion-exclusion
          e_j(T_s) = sum over I subset of the flipped set of (-2)^|I| x_I e_(j-|I|)(V minus I), exactly: digit r + 1 is the removal of r
          points, one turn each.  [T] 12/12, 6/6, 4/4.  The forces mod 2 of the rigid fold at the middle layer fall into 18 classes: the
          16 conjugate pairs {v, 64 - v} of odd v, the 16 points v = 2 mod 4, and the 14 points v = 0 mod 4 (the 16-gon): the force is a
          function of the point's orbit under reflection and the sub-polygon structure, which is why the rank is 10.
Runtime: about 5 min.
"""
import itertools
import random
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026sk_k1_turn_recursion import records, reduce_fold, turns  # noqa: E402

h, j = 64, 31


def run():
    t0 = time.time()
    C = Cyc(h)
    V = [v for v in range(h) if v not in (0, 32)]
    E = [C.mono(0)] + [[0] * h for _ in range(j)]
    for v in V:
        x = C.mono(v)
        for i in range(j, 0, -1):
            E[i] = C.add(E[i], C.mul(x, E[i - 1]))
    ejV = E[j]
    assert all(c % 2 == 0 for c in ejV)
    F = {}
    for v in V:
        acc, xp = [0] * h, C.mono(v)
        for m in range(j):
            acc = C.add(acc, C.scal((-1) ** m, C.mul(xp, E[j - 1 - m])))
            xp = C.mul(xp, C.mono(v))
        F[v] = acc
    tot = [0] * h
    for v in V:
        tot = C.add(tot, F[v])
    assert tot == C.scal(j, ejV)  # Euler

    def record_section(s):
        return reduce_fold(records([v + h * s[v] for v in V], h)[j], h)

    rng = random.Random(11)
    secs = [{v: 0 for v in V}, {v: v % 2 for v in V}, {v: int(v % 8 == 0) for v in V}] + [{v: rng.randrange(2) for v in V} for _ in range(30)]
    for s in secs:
        rec, pred = record_section(s), list(ejV)
        for v in V:
            if s[v]:
                pred = C.sub(pred, C.scal(2, F[v]))
        assert all((p - q) % 4 == 0 for p, q in zip(rec, pred))  # (1)
    target = [(c // 2) % 2 for c in ejV]
    cols = {v: [c % 2 for c in F[v]] for v in V}

    def rank_f2(vectors):
        rows = [int("".join(map(str, vec)), 2) for vec in vectors]
        r = 0
        for bit in range(h - 1, -1, -1):
            piv = next((i for i, x in enumerate(rows) if (x >> bit) & 1), None)
            if piv is None:
                continue
            p = rows.pop(piv)
            r += 1
            rows = [x ^ p if (x >> bit) & 1 else x for x in rows]
        return r

    rk, rk_aug = rank_f2([cols[v] for v in V]), rank_f2([cols[v] for v in V] + [target])
    assert rk == rk_aug == 10  # (2)

    def in_subspace(s):
        acc = list(target)
        for v in V:
            if s[v]:
                acc = [p ^ q for p, q in zip(acc, cols[v])]
        return not any(acc)

    assert [v for v in V if cols[v] == target] == [v for v in range(4, 64, 4) if v != 32]
    assert sum(in_subspace({v: bits[v % 8] for v in V}) for bits in itertools.product((0, 1), repeat=8)) == 256
    assert sum(in_subspace({v: rng.randrange(2) for v in V}) for _ in range(20000)) == 19
    agree = 0
    for bits in list(itertools.product((0, 1), repeat=8))[:40]:
        s = {v: bits[v % 8] for v in V}
        agree += (turns(record_section(s), h)[0] >= 2) == in_subspace(s)
    for _ in range(60):
        s = {v: rng.randrange(2) for v in V}
        agree += (turns(record_section(s), h)[0] >= 2) == in_subspace(s)
    assert agree == 100
    print(f"(1)(2) forces: congruence exact, Euler identity, rank 10, affine subspace of dimension 52, single flips = the 16-gon, periodic 256/256, random 19/20000, agreement 100/100  t {time.time() - t0:.0f}s")
    # (3) the quadric
    b = [((c - 2 * ((c // 2) % 2)) // 4) % 2 for c in ejV]
    f = {v: [c % 2 for c in F[v]] for v in V}
    g = {v: [((c - (c % 2)) // 2) % 2 for c in F[v]] for v in V}
    Aser = {}
    for u in V:
        xu, a = C.mono(u), [E[0]]
        for m in range(1, j):
            a.append(C.sub(E[m], C.mul(xu, a[-1])))
        Aser[u] = a

    def cross(u, v):
        xv, c = C.mono(v), [Aser[u][0]]
        for m in range(1, j - 1):
            c.append(C.sub(Aser[u][m], C.mul(xv, c[-1])))
        return C.mul(C.mul(C.mono(u), C.mono(v)), c[j - 2])

    ok8 = 0
    for _ in range(12):
        s = {v: rng.randrange(2) for v in V}
        flipped = [v for v in V if s[v]]
        rec, pred = record_section(s), list(ejV)
        for v in flipped:
            pred = C.sub(pred, C.scal(2, F[v]))
        for u, v in itertools.combinations(flipped, 2):
            pred = C.add(pred, C.scal(4, cross(u, v)))
        ok8 += all((p - q) % 8 == 0 for p, q in zip(rec, pred))
    assert ok8 == 12  # (3)
    Gm = {(u, v): [c % 2 for c in cross(u, v)] for u, v in itertools.combinations(V, 2)}
    M = np.array([[cols[v][m] for v in V] for m in range(h)], dtype=np.uint8)
    aug = np.concatenate([M, np.array(target, dtype=np.uint8).reshape(-1, 1)], axis=1).copy()
    pivcols, r = [], 0
    for c in range(len(V)):
        piv = next((i for i in range(r, h) if aug[i, c]), None)
        if piv is None:
            continue
        aug[[r, piv]] = aug[[piv, r]]
        for i in range(h):
            if i != r and aug[i, c]:
                aug[i] ^= aug[r]
        pivcols.append(c)
        r += 1
    free = [c for c in range(len(V)) if c not in pivcols]

    def solve(vals):
        x = np.zeros(len(V), dtype=np.uint8)
        for c, val in zip(free, vals):
            x[c] = val
        for i, c in enumerate(pivcols):
            x[c] = aug[i, -1] ^ (sum(int(aug[i, cc]) * int(x[cc]) for cc in free) % 2)
        return x

    zeros, const = 0, [set() for _ in range(h)]
    for _ in range(3000):
        x = solve([rng.randrange(2) for _ in free])
        flipped = [v for i, v in enumerate(V) if x[i]]
        Qs = list(b)
        for v in flipped:
            Qs = [p ^ q for p, q in zip(Qs, g[v])]
        for u, v in itertools.combinations(flipped, 2):
            Qs = [p ^ q ^ (f[u][i] & f[v][i]) for i, (p, q) in enumerate(zip(Qs, Gm[(u, v)]))]
        zeros += not any(Qs)
        for i in range(h):
            const[i].add(Qs[i])
    ones = [i for i in range(h) if const[i] == {1}]
    assert zeros == 0 and ones == [], (zeros, ones)  # (3)
    print(f"(3) quadric on 3000 points of A: zeros {zeros}; coordinates identically 1: {ones}")
    # (4) removal identities, inclusion-exclusion, classes
    def recs(S, J):
        EE = [C.mono(0)] + [[0] * h for _ in range(J)]
        for v in S:
            x = C.mono(v)
            for i in range(J, 0, -1):
                EE[i] = C.add(EE[i], C.mul(x, EE[i - 1]))
        return EE

    rng2 = random.Random(3)
    assert all(F[v] == C.mul(C.mono(v), recs([u for u in V if u != v], j - 1)[j - 1]) for v in rng2.sample(V, 12))
    for u, v in [tuple(rng2.sample(V, 2)) for _ in range(6)]:
        assert cross(u, v) == C.mul(C.mul(C.mono(u), C.mono(v)), recs([w for w in V if w not in (u, v)], j - 2)[j - 2])
    for _ in range(4):
        s = rng2.sample(V, 3)
        lhs = recs([v + h * (1 if v in s else 0) for v in V], j)[j]
        rhs = [0] * h
        for r_ in range(4):
            for I in itertools.combinations(s, r_):
                rhs = C.add(rhs, C.scal((-2) ** r_, C.mul(C.mono(sum(I)), recs([w for w in V if w not in I], j - r_)[j - r_])))
        assert lhs == rhs
    cls = {}
    for v in V:
        cls.setdefault(tuple(cols[v]), []).append(v)
    classes = sorted(cls.values(), key=lambda L: (len(L), L[0]))
    assert len(classes) == 18 and classes[-1] == list(range(2, 64, 4)) and classes[-2] == [v for v in range(4, 64, 4) if v != 32]
    assert all(len(cl) == 2 and cl[0] + cl[1] == 64 and cl[0] % 2 == 1 for cl in classes[:16])
    print("(4) removal identities and inclusion-exclusion exact; 18 force classes: 16 conjugate odd pairs, the 2 mod 4 class, the 16-gon")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
