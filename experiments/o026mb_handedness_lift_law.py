"""o026mb -- the lift law of the two-pair top quads at level 64, for every lift: cousins are lift-free with u = 12 - 8 P3, octagons have
u = 4 + 8 b(S) [h = h*(S)], one handedness bit switching on a size b in {1, 2, 3} that is an XOR of relative digits (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M18).

Conventions of o026lo (frames, relative digits d_j(r) = digit j of the free point at relative residue r mod 16 from the octagon base c0, P_j
column parities) and o026kv.  Handedness h = XOR of the two quarter-turn pairs' orientation bits (top bit of k + k' + 2 mod 2n, section 125),
computed on the lifted exponents.  u = floor excess - skeleton.

Claims.
  (1) [T] Cousin top quads (W = 40, skeleton 36): u = 12 - 8 P3 for every lift (lift-independent; it is the alignment padding of section 147).
  (2) [T] Octagon top quads with two pairs (skeleton 44): u = 4 + 8 b(S) [h = h*(S)] with
          free residues (8, 12, 12):  b = 1,  h* = not P4
          free residues (4, 4, 8):    b = 2,  h* = not P4
          free residues (4, 8, 12):   b = 2 + (d4(8) XOR d4(12) XOR digit 2 of c0),  h* = not d4(8).
      One handedness gives the minimal padding 4, the other adds b bytes: the peer's section 131 cascade (the handedness bit switches the
      dependence on, an eighth-turn digit sets its size), with the size made explicit as an XOR of three digits.
      Exact on all 128 lifts of each of the 56 Galois representatives (7,168 certificates; scratch u_lifts.py) and on 400 random class sets with
      random lifts (scratch u_law.py); the harness re-checks the named representatives at all lifts.
  (3) [D] Two-pair seeds without a top quad are lift-free with u = 0 (section 147: lift dependence needs an octagon at 64).  With the peer's closed
      skeleton formula for every two-pair seed (section 172) this gives the full excess of every two-pair seed at level 64, at every lift, as a
      binary formula: 4 skT + u.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, skeleton  # noqa: E402

n, N2, M = 64, 128, 6
bit = lambda x, j: (x >> j) & 1
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1


def u_law(cs, ks):
    full = sorted(t for t in set(k % 32 for k in cs) if sum(1 for k in cs if k % 32 == t) == 2)
    if (full[1] - full[0]) % 16 == 8:
        c = full[0] if (full[1] - full[0]) % 32 == 8 else full[1]
        P3 = 0
        for k in cs:
            P3 ^= bit((k - c) % n, 3)
        return 12 - 8 * P3
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    octo = {(c0 + 16 * j) % n for j in range(4)}
    d = sorted((k - c0) % n for k in cs if k not in octo)
    shape, by = tuple(sorted(x % 16 for x in d)), {x % 16: x for x in d}
    P4 = sum(bit(x, 4) for x in d) % 2
    if shape == (8, 12, 12):
        b, hs = 1, 1 - P4
    elif shape == (4, 4, 8):
        b, hs = 2, 1 - P4
    else:
        b, hs = 2 + (bit(by[8], 4) ^ bit(by[12], 4) ^ bit(c0, 2)), 1 - bit(by[8], 4)
    lk = dict(zip(cs, ks))
    prs = [(a, b2) for a, b2 in itertools.combinations(cs, 2) if (b2 - a) % n == n // 2]
    h = orient(lk[prs[0][0]], lk[prs[0][1]]) ^ orient(lk[prs[1][0]], lk[prs[1][1]])
    return 4 + 8 * b * (h == hs)


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    reps = ([1, 5, 9, 17, 25, 49, 57], [1, 5, 9, 29, 37, 57, 61], [1, 9, 17, 33, 45, 49, 61], [1, 5, 9, 17, 21, 33, 49],
            [5, 13, 17, 29, 45, 57, 61], [5, 13, 21, 37, 41, 49, 53], [9, 13, 29, 37, 45, 49, 61])
    for cs in reps:
        E = min(energy(S, n) for S in itertools.combinations(cs, 5))
        sk = skeleton(C, cs)
        for L in range(128):
            ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
            assert C.val(C.G(ks)) - (28 + n + E) - sk == u_law(cs, ks), (cs, L)
    print(f"(1)-(2) the lift law on all 128 lifts of 7 representatives (2 cousins, 5 octagons) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
