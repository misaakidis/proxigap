#!/usr/bin/env python3
r"""THE EXACT v_2 LAW -- derivation verified.

CLAIM (derived in notes/V2_iterated_fold_law_20260813.md):  for n = 2^b, x = Psi(eps) =
sum_{beta < n/2} eps_beta zeta^beta with eps not identically even, and pi = 1 - zeta the
uniformizer of the unique (totally ramified) prime above 2:

    v_2(d_1(A)) = v_pi(x) = min{ k >= 0 :  m_k := sum_beta eps_beta * C(beta, k)  is ODD }
                = min{ k :  #{beta in supp(eps) : beta AND k == k}  is odd }        [Lucas]
                = min{ k :  (zeta-transform of supp(eps) mod 2)(k) = 1 }.

Consequences tested here:
  (C0) exact agreement with the negacyclic-determinant norm, exhaustively at n = 16
       (all 3^8 - 1 vectors eps) and sampled at n = 32;
  (C1) v_2 depends only on supp(eps) -- signs invisible;
  (C2) pair law: |supp| = 2  =>  v_2 = 2^t, t = lowest differing bit  (so {1,2,4} at n=16);
  (C3) full support  =>  v_2 = n/2 - 1  (the 128 = 2^7 cells);
  (C4) v_2 <= n/2 - 1 always;
  (C5) the achievable-minima table by support size (the quantization gaps, incl. the
       'never 4 at |S| = 4' gap derived in the note).
"""
import itertools
import random
from fractions import Fraction
from collections import defaultdict


def int_det(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = Fraction(1) / A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv
                for cc in range(c, n):
                    A[r][cc] -= f * A[c][cc]
    assert det.denominator == 1
    return int(det)


def norm_negacyclic(eps):
    half = len(eps)
    M = [[0] * half for _ in range(half)]
    for m in range(half):
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + m) % half, (b + m) // half
                M[r][m] += e * (-1) ** wrap
    return abs(int_det(M))


def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def law(eps):
    """min{k : #{beta in supp(eps): beta AND k == k} odd}; None if eps == 0 mod 2."""
    half = len(eps)
    supp = [b for b, e in enumerate(eps) if e % 2]
    if not supp:
        return None
    for k in range(half):
        if sum(1 for b in supp if b & k == k) % 2:
            return k
    return None


def main():
    print("=" * 96)
    print("(C0) EXHAUSTIVE CHECK, n = 16: law vs v_2(norm) over ALL 3^8 - 1 vectors")
    print("=" * 96)
    half = 8
    fails = 0
    minima = defaultdict(set)
    counts = defaultdict(lambda: defaultdict(int))
    for eps in itertools.product((-1, 0, 1), repeat=half):
        if not any(eps):
            continue
        d = norm_negacyclic(eps)
        if d == 0:
            continue                      # char-0 zeros carry no v2 datum
        pred = law(eps)
        act = v2(d)
        if pred != act:
            fails += 1
            if fails < 5:
                print(f"    MISMATCH eps={eps}: law={pred} actual={act} d={d}")
        s = sum(1 for e in eps if e)
        minima[s].add(act)
        counts[s][act] += 1
    print(f"    mismatches: {fails}   (must be 0)")

    print("\n(C5) achievable v_2 by support size |S| (the quantization table), n = 16:")
    for s in sorted(minima):
        print(f"    |S| = {s}:  v2 in {sorted(minima[s])}    "
              f"counts {dict(sorted(counts[s].items()))}")
    print("    gaps: |S|=2 -> {1,2,4} (pair law, powers of two); |S|=4 -> no 4 (derived);")
    print("    |S|=8 -> {7} only (full support).")

    print("\n" + "=" * 96)
    print("(C1) SIGN-INDEPENDENCE, n = 16: v_2 constant on each support class")
    print("=" * 96)
    bad = 0
    for smask in range(1, 1 << half):
        supp = [b for b in range(half) if smask >> b & 1]
        vals = set()
        for signs in itertools.product((-1, 1), repeat=len(supp)):
            eps = [0] * half
            for b, sg in zip(supp, signs):
                eps[b] = sg
            d = norm_negacyclic(eps)
            if d:
                vals.add(v2(d))
        if len(vals) > 1:
            bad += 1
    print(f"    support classes with non-constant v_2: {bad}   (must be 0)")

    print("\n" + "=" * 96)
    print("(C0') SAMPLED CHECK, n = 32 (half = 16): all |S| <= 3 with all signs, + 4000 random")
    print("=" * 96)
    half = 16
    fails = tested = 0
    for s in range(1, 4):
        for supp in itertools.combinations(range(half), s):
            for signs in itertools.product((-1, 1), repeat=s):
                eps = [0] * half
                for b, sg in zip(supp, signs):
                    eps[b] = sg
                d = norm_negacyclic(eps)
                if d == 0:
                    continue
                tested += 1
                if law(eps) != v2(d):
                    fails += 1
    rng = random.Random(20260813)
    for _ in range(4000):
        eps = [rng.choice((-1, 0, 1)) for _ in range(half)]
        if not any(eps):
            continue
        d = norm_negacyclic(eps)
        if d == 0:
            continue
        tested += 1
        if law(eps) != v2(d):
            fails += 1
    print(f"    tested: {tested}   mismatches: {fails}   (must be 0)")

    print("\n" + "=" * 96)
    print("(C2)+(C3) THE TWO CLOSED-FORM SUB-LAWS, n = 32")
    print("=" * 96)
    ok2 = True
    for b1 in range(half):
        for b2 in range(b1 + 1, half):
            t = (b1 ^ b2) & -(b1 ^ b2)        # lowest differing bit as a power of two
            eps = [0] * half
            eps[b1] = eps[b2] = 1
            if law(eps) != t:
                ok2 = False
    print(f"    pair law  v2 = 2^(lowest differing bit): {'OK' if ok2 else 'FAIL'}")
    eps = [1] * half
    print(f"    full support: law gives {law(eps)}  (must be n/2 - 1 = {half - 1});"
          f"  norm = {norm_negacyclic(eps)}  (must be 2^{half-1} = {2**(half-1)})")


if __name__ == "__main__":
    main()
