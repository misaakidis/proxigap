"""Gas measurement with the CORRECT condensate removal (char-0 vs char-p).

Every earlier run in this session removed the condensate by "excluding z = 0".
That removes nothing: a collision M = T u A, M' = T u B with E_w(A) = E_w(B)
sits at E_w(T) + E_w(A), which is generally nonzero, so condensate coincidences
spread over ALL z through the shared part T.

THE CORRECT SPLIT.  By the factorisation theorem (gas_pair_lemma.md),
E_w(M) = E_w(M') iff E_w(A) = E_w(B) for the disjoint difference parts, and

    P = sum_{j} C(s-2j, m-j) * G_j,     G_j = #{disjoint j-pairs (A,B) matching}

so the whole question reduces to the G_j.  Within G_j the condensate is the
CHARACTERISTIC-ZERO part:

    structural (condensate): E_w(A) = E_w(B) already in Z[zeta_s]
    accidental (gas)       : holds only mod p

For s = 2^v, Phi_s(x) = x^{s/2} + 1 and {zeta^k : k < s/2} is a Q-basis, so with
c_i[k] = #{a in A : i*a = k mod s} - #{b in B : i*b = k mod s},

    sum_k c_i[k] zeta^k = 0   <=>   c_i[k] = c_i[k + s/2]  for all k < s/2.

That is an exact, cheap structural test -- no second prime needed.

THE GAS TEST (this is (K)'s content on the open side).  Annealed prediction:

    E[G_j] = C(s,j) * C(s-j,j) / (2 p^w)

so the question is whether G_j^gas / annealed stays O(poly), and in particular
whether it is stable as p grows at fixed s (A -> 0, deep into the open side).
"""

import itertools
import math
from collections import defaultdict

from sympy import primitive_root


def structural(A, B, s, w):
    """True iff E_w(A) = E_w(B) in Z[zeta_s] (char 0).  s must be a power of 2."""
    h = s // 2
    for i in range(1, w + 1):
        c = [0] * s
        for a in A:
            c[(i * a) % s] += 1
        for b in B:
            c[(i * b) % s] -= 1
        for k in range(h):
            if c[k] != c[k + h]:
                return False
    return True


def G_j(p, s, w, j):
    """(total, structural, gas) counts of disjoint matching j-pairs."""
    g = primitive_root(p)
    z = pow(g, (p - 1) // s, p)
    mu = [pow(z, e, p) for e in range(s)]
    buckets = defaultdict(list)
    for A in itertools.combinations(range(s), j):
        key = tuple(sum(pow(mu[a], i, p) for a in A) % p for i in range(1, w + 1))
        buckets[key].append(A)
    tot = st = 0
    for _, lst in buckets.items():
        if len(lst) < 2:
            continue
        for A, B in itertools.combinations(lst, 2):
            if set(A) & set(B):
                continue
            tot += 1
            if structural(A, B, s, w):
                st += 1
    return tot, st, tot - st


def main():
    print("Gas after CORRECT (char-0) condensate removal.  s = 2^v.\n")
    print(f"{'s':>4} {'p':>6} {'w':>2} {'j':>2} {'G_j':>7} {'struct':>7} {'gas':>7} "
          f"{'annealed':>10} {'gas/ann':>8}")
    for s, ps, w, js in [
        (16, [97, 193, 257, 577, 1153], 2, [3, 4, 5, 6]),
        (32, [97, 193, 449, 1153], 2, [3, 4, 5]),
        (16, [97, 193, 577], 3, [4, 5, 6]),
    ]:
        for p in ps:
            if p % s != 1:
                continue
            for j in js:
                tot, st, gas = G_j(p, s, w, j)
                ann = math.comb(s, j) * math.comb(s - j, j) / (2.0 * p ** w)
                r = gas / ann if ann > 0 else float("nan")
                print(f"{s:4d} {p:6d} {w:2d} {j:2d} {tot:7d} {st:7d} {gas:7d} "
                      f"{ann:10.2f} {r:8.3f}", flush=True)
        print()

    print("READ: gas/ann ~ O(1) and STABLE as p grows (A -> 0) supports (K) on the")
    print("      open side.  Systematic growth in p would be evidence against it.")
    print("      struct > 0 confirms the condensate really is present at z != 0,")
    print("      i.e. that 'exclude z=0' removed nothing.")


if __name__ == "__main__":
    main()
