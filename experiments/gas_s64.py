"""s = 64, w = 2, j = 3,4 -- a second clean scale for the char-0 gas measurement.

Same split as gas_correct_condensate.py (structural = matches already in
Z[zeta_s]; gas = matches only mod p), but at s = 64, where C(64,4) = 635376 makes
the naive pair scan too slow.  Optimisation: precompute each subset's CHAR-0
SIGNATURE once, packed to bytes, so the structural test inside a bucket is a
byte-compare instead of rebuilding the c_i vectors.

signature(A) = for i = 1..w, the vector (c_i[k] - c_i[k+s/2])_{k < s/2}, where
c_i[k] = #{a in A : i*a = k mod s}.  For s = 2^v this is a faithful coordinate
for E_w(A) in Z[zeta_s], since {zeta^k : k < s/2} is a Q-basis and
zeta^{k+s/2} = -zeta^k.  So E_w(A) = E_w(B) in char 0 iff sig(A) == sig(B).
"""

import itertools
import math
from collections import defaultdict

from sympy import primitive_root

S, W = 64, 2
HALF = S // 2


def signature(A):
    """Char-0 coordinate of E_W(A), packed to bytes (values in [-j, j])."""
    out = bytearray(b"\x80" * (W * HALF))   # offset 128: values live in [-j, j]
    for idx, i in enumerate(range(1, W + 1)):
        base = idx * HALF
        for a in A:
            k = (i * a) % S
            if k < HALF:
                out[base + k] += 1
            else:
                out[base + k - HALF] -= 1
    return bytes(out)


def run(p, j):
    g = primitive_root(p)
    z = pow(g, (p - 1) // S, p)
    mu = [pow(z, e, p) for e in range(S)]
    pw = [[pow(a, i, p) for i in range(1, W + 1)] for a in mu]

    # store (bitmask, signature) inline: avoids a second dict, and makes the
    # disjointness test a single AND instead of building sets per pair
    buckets = defaultdict(list)
    for A in itertools.combinations(range(S), j):
        key = [0] * W
        for a in A:
            r = pw[a]
            for i in range(W):
                key[i] += r[i]
        mask = 0
        for a in A:
            mask |= 1 << a
        buckets[tuple(k % p for k in key)].append((mask, signature(A)))

    tot = st = 0
    for lst in buckets.values():
        if len(lst) < 2:
            continue
        for (ma, sa), (mb, sb) in itertools.combinations(lst, 2):
            if ma & mb:
                continue
            tot += 1
            if sa == sb:
                st += 1
    ann = math.comb(S, j) * math.comb(S - j, j) / (2.0 * p ** W)
    return tot, st, tot - st, ann


if __name__ == "__main__":
    print(f"s={S} w={W}: char-0 condensate removal, second clean scale\n")
    print(f"{'p':>6} {'j':>2} {'G_j':>9} {'struct':>7} {'gas':>9} "
          f"{'annealed':>10} {'gas/ann':>8}")
    for j in (3, 4):
        for p in (449, 1153, 2689, 3329):
            if p % S != 1:
                continue
            tot, st, gas, ann = run(p, j)
            r = gas / ann if ann > 0 else float("nan")
            print(f"{p:6d} {j:2d} {tot:9d} {st:7d} {gas:9d} {ann:10.2f} {r:8.3f}",
                  flush=True)
        print(flush=True)
    print("struct must be p-INDEPENDENT (char-0 signature); gas/ann ~ 1 => annealed.")
