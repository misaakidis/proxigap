#!/usr/bin/env python3
"""Exact audit for section 20 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Weighted form of the nonvanishing conjecture: put ONE weight w_v on each line
Q*zeta^v, 0 <= v < d (zeta a primitive 2d-th root of unity, d a power of two),
and ask whether e_j(w_v zeta^v) = 0 with at least j nonzero weights.  Weights
in {-1,0,1} are exactly the pair-free sets; a pair is two points on one line,
so pair-freeness is built in.

Claims checked (all exact integer arithmetic in Z[t]/(t^d+1)):

  1. Integer weights: no zero for d=4 with |w| <= 6 (28,561 weight vectors)
     and d=8 with |w| <= 2 (390,625 weight vectors), every j.
  2. Non-proportionality: for every pair-free S at N=16 and every unused
     class v, the coordinate vectors of e_j(S) and zeta^v e_{j-1}(S) are not
     proportional over Q (81,648 tests); same for 4,000 seeded random
     pair-free sets at N=32 (199,467 tests).  Proportionality with ratio c is
     exactly a zero after inserting the weight -c on line v.

Stdlib only; under ten seconds.  Finite evidence, not a proof.
"""
import random
from itertools import combinations, product

from binary_carry_proof_audit import records, shift


def weighted_zeros(d, weights):
    zeros = configs = 0

    def rec(v, out, supp):
        nonlocal zeros, configs
        if v == d:
            configs += 1
            zeros += sum(1 for j in range(1, supp + 1) if not any(out[j]))
            return
        rec(v + 1, out, supp)
        base = [None] + [shift(out[k], v) for k in range(d)]
        for w in weights:
            new = [out[0]] + [[a + w * b for a, b in zip(out[k], base[k])]
                              for k in range(1, d + 1)]
            rec(v + 1, new, supp + 1)

    rec(0, [[1] + [0] * (d - 1)] + [[0] * d for _ in range(d)], 0)
    return configs, zeros


def proportional(a, b):
    piv = next(i for i, x in enumerate(b) if x)
    return all(a[i] * b[piv] == b[i] * a[piv] for i in range(len(a)))


def proportional_cases(N, sets):
    d = N // 2
    tests = hits = 0
    for T in sets:
        rec = records(T, N)
        used = {t % d for t in T}
        for v in range(d):
            if v in used:
                continue
            for j in range(1, len(T) + 1):
                a, b = rec[j], shift(rec[j - 1], v)
                assert any(a) and any(b)
                tests += 1
                hits += proportional(a, b)
    return tests, hits


def pairfree(N):
    d = N // 2
    for n in range(1, d):
        for V in combinations(range(d), n):
            for s in product((0, 1), repeat=n):
                yield tuple(v + d * b for v, b in zip(V, s))


def main():
    c4 = weighted_zeros(4, [w for w in range(-6, 7) if w])
    assert c4 == (28561, 0), c4
    c8 = weighted_zeros(8, [-2, -1, 1, 2])
    assert c8 == (390625, 0), c8
    print(f"integer weights: d=4 {c4[0]} vectors, d=8 {c8[0]} vectors, 0 zeros")

    p16 = proportional_cases(16, pairfree(16))
    assert p16 == (81648, 0), p16
    rng = random.Random(5)
    sample = []
    for _ in range(4000):
        V = rng.sample(range(16), rng.randrange(2, 15))
        sample.append(tuple(v + 16 * rng.randrange(2) for v in V))
    p32 = proportional_cases(32, sample)
    assert p32 == (199467, 0), p32
    print(f"non-proportionality: N=16 {p16[0]} tests, N=32 {p32[0]} tests, "
          "0 proportional")
    print("weighted lines: all assertions passed")


if __name__ == '__main__':
    main()
