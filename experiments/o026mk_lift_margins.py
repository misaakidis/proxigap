"""o026mk -- the audit of M1-M19 and where the lift part acts: the fold law is the depth frame (fold calculus section II, framework section
105; restated, not new), lifts act inside the content layer (so neither the parity of the fold sums nor one 2-adic digit decides u), the
shallower lift of a pair is the odd part one turn up, and the handedness law of the two-pair octagons is a lift-blind one-point fiber norm
(mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M20; the review lane's issues are applied inline in M1-M19 with [X]).

Conventions of o026gi (Cyc, G, val) and o026mb (lift L = bit j lifts the j-th point by n; u = floor excess - skeleton).  Fold basis:
pi_i = 1 - zeta^(2^i), B_k = prod_{i in bits(k)} pi_i, fold sums s_k = sum_{e superset k} c_e of X = sum_e c_e zeta^e (0 <= e < n).

Claims.
  (1) [P] The fold law (fold calculus section II, framework section 105 claim 1, restated in the basis B_k).  v(B_k) = k, so B_0..B_(n-1)
          is an integral basis, X = sum_k (-1)^|k| s_k B_k exactly, and v(X) = min_k (k + n v2(s_k)) = n m + j* (content m, position j*).
          Checked against Cyc.val on random elements at 16, 32, 64.
  (2) [T] Lifts act inside the content layer.  On the orbit class set (1, 5, 9, 17, 33, 37, 49) at 64, v(G) = 228 = 3n + 36 at lift 0 and
          every fold sum is divisible by 8 (content 3).  Lifting an octagon point (1, 17, 33, 49) moves G at margin 0 (v(G' - G) = 228) and
          deepens it to 260, 260, 292, 276; lifting 5, 9, 37 moves G at 260, 308, 260 and leaves v = 228.  The maximal floor excess is
          112 = 44 + 68 at the lift of 33 (v = 292), so u = 68 = n + 4.  Hence the parity of the fold sums does not make the skeleton
          lift-invariant beyond 3n/4, and u is not one 2-adic digit up: the coordinator's two readings of the fold law are [X] (M20).
  (3) [P] The odd-part lemma.  With G = E_a + O_a (even and odd parts in x_a), the lift of a gives E_a - O_a, so G(L) - G(L xor a) = 2 O_a:
          if the two lifts of a differ in depth, the shallower sits exactly at n + v(O_a), and v(G(L)) + v(G(L xor a)) = v(G(x_a) G(-x_a)),
          the one-point fiber norm, a function of x_a^2.  Checked on every lift of the class sets below.
      [T] On two-pair octagons at 64 the fiber norm of each pair point is the same for all 64 lifts of the other points (pair-sum of u
          = 8 + 8b), and a free point has u(L) = u(L xor a): the handedness law of M18 is "the pair point's fiber norm is lift-blind".
          On the orbit (three pairs: the octagon 1, 17, 33, 49 and the third pair 5, 37; single 9) only the single is inert; no pair point
          has a lift-blind fiber norm (sums - 2 min: {32, 48, 56, 64} on the octagon, {0, 64, 96, 120} on the third pair): the orbit
          cascade is the dependence of the pair points' fiber norms on the other lifts.
  (4) [P] Galois invariance of relative digits (review issue 2).  For a = 1 mod 4 and v = v2(d), a d agrees with d in the digits at
          positions <= v + 1; above, the pattern changes on 256 of the 480 pairs (d = 4..60 step 4, a mod 128) at 64.
  (5) [T] The towers of M5 at 256 (review issue 5): floor excess 184, 160, 96 (no-octagon rows), 192, 192 (octagon, orbit), 0 (generic);
          only the three deepest reach about 3n/4.
Runtime: about 2 s.  The prize is not proved.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026lc_dilation_towers import TOWERS  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def fold_sums(c, n):
    s = list(c)
    b = 1
    while b < n:
        for k in range(n):
            if not k & b:
                s[k] += s[k | b]
        b <<= 1
    return s


def lift(cs, L, n):
    return [k + n * ((L >> j) & 1) for j, k in enumerate(cs)]


if __name__ == "__main__":
    t0 = time.time()
    # (1) fold law
    rng = random.Random(1)
    for n in (16, 32, 64):
        C = Cyc(n)
        for _ in range(100):
            c = [rng.choice([0, 0, 0, 1, -1, 2, -2, 3, 4, -8]) * rng.choice([1, 1, 2, 4]) for _ in range(n)]
            if any(c):
                s = fold_sums(c, n)
                assert C.val(c) == min(k + n * v2(s[k]) for k in range(n) if s[k])
    print(f"(1) fold law v(X) = min_k (k + n v2(s_k)) in the basis prod (1 - zeta^(2^i)) [{time.time() - t0:.0f} s]")
    # (2) lifts inside the content layer on the orbit
    n = 64
    C = Cyc(n)
    orb = [1, 5, 9, 17, 33, 37, 49]
    G = C.G(orb)
    assert C.val(G) == 228 and min(v2(x) for x in fold_sums(G, n) if x) == 3
    want = {1: (260, 228), 5: (228, 260), 9: (228, 308), 17: (260, 228), 33: (292, 228), 37: (228, 260), 49: (276, 228)}
    for j, k in enumerate(orb):
        G2 = C.G(lift(orb, 1 << j, n))
        assert (C.val(G2), C.val(C.sub(G2, G))) == want[k], k
    off, ex = data(C, lift(orb, 1 << 4, n))
    assert off + ex == 112
    print(f"(2) orbit: v(G) = 228, content 3; octagon lifts at margin 0, free lifts at 32-80; max excess 112 = 44 + 68 [{time.time() - t0:.0f} s]")
    # (3) odd-part lemma and fiber norms
    for cs, kind in (([9, 13, 29, 37, 45, 49, 61], "oct"), ([1, 9, 17, 33, 45, 49, 61], "oct"), (orb, "orbit")):
        Gs = [C.G(lift(cs, L, n)) for L in range(128)]
        d = [C.val(g) for g in Gs]
        lo = min(d)
        kinds = []
        for j in range(7):
            for L in range(8):
                a, b = d[L], d[L ^ (1 << j)]
                if a != b:          # the difference is twice the odd part; the shallower lift sits at its depth
                    assert C.val(C.sub(Gs[L], Gs[L ^ (1 << j)])) == min(a, b)
            sums = {d[L] + d[L ^ (1 << j)] - 2 * lo for L in range(128)}
            if all(d[L] == d[L ^ (1 << j)] for L in range(128)):
                kinds.append("free")
            elif len(sums) == 1:
                kinds.append("blind")
            else:
                kinds.append(tuple(sorted(sums)))
        if kind == "oct":
            assert set(kinds) == {"free", "blind"} and len(set(d)) == 2, (cs, kinds)
            assert all((kinds[j] == "blind") == (sum(1 for c in cs if (c - cs[j]) % n == n // 2) == 1) for j in range(7)), cs
        else:
            oc, tp = (32, 48, 56, 64), (0, 64, 96, 120)
            assert kinds == [oc, tp, "free", oc, oc, tp, oc], kinds
    print(f"(3) shallower lift = n + v(odd part); octagons: pair points lift-blind, free points inert; orbit: every pair point "
          f"reads the other lifts [{time.time() - t0:.0f} s]")
    # (4) digit invariance
    bad = tot = 0
    for dd in range(4, n, 4):
        v = v2(dd)
        for a in range(1, 2 * n, 4):
            ad = (a * dd) % n
            assert (ad ^ dd) & ((1 << (v + 2)) - 1) == 0
            tot += 1
            bad += (ad >> (v + 1)) != (dd >> (v + 1))
    assert (bad, tot) == (256, 480)
    print(f"(4) relative digits are Galois-invariant at positions <= v + 1 only (pattern above changes {bad}/{tot}) [{time.time() - t0:.0f} s]")
    # (5) towers at 256
    fe256 = [sum(rows[2]) for _, rows in TOWERS]
    assert fe256 == [184, 160, 96, 192, 192, 0], fe256
    print(f"(5) M5 towers at 256: floor excess {fe256}; only the three deepest reach about 3n/4 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
