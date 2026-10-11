"""o026lo -- the digit accidents in binary: read in the frame of the top quad, the depth of every two-pair digit accident at level 64 is a
bitmask: a base value plus power-of-two steps switched by XORs of a few relative digits (mod + fold plane note MOD_FOLD_PLANE_20261011.md,
section M13; the user's guess: accidents share a common bitmask with the digits as the depth).

Conventions of o026lk / o026ln (tile tree, digit accidents = top quads), o026kv (floor excess fe = tie offset + excT).  Relative digits:
digit j of (k - c) for a frame point c.  Digits of a difference above its 2-adic valuation are invariant under the Galois action k -> a k
(a = 1 mod 4), so these are the invariant coordinates; raw column parities of k are not invariant and do not decide anything.

Claims.
  (1) [T] Cousin top quads (W = 40, skeleton 36; 512 sets at level 64, lift 0).  Frame c = the full tile from which the other full tile sits at
          +8 mod 32 (Galois-invariant).  With P3 = XOR over the seven points of digit 3 of (k - c):  fe = 48 - 8 P3.  512 of 512.  One column
          parity, its digit 3 switching a step of 2^3.
  (2) [T] Octagon top quads with two pairs and skeleton 44 (384 sets).  Frame c0 = the octagon point below 16 (lift 0: the orientation-0 pair),
          free points at relative residues r mod 16 and relative digit 4 written d4(r):
              residues (4, 4, 8):   fe = 64 - 16 P4,  P4 = XOR of digit 4 over the free points;
              residues (8, 12, 12): fe = 56 - 8 P4;
              residues (4, 8, 12):  fe = 48 if d4(8) = 1, else 64 + 8 (d4(12) XOR digit 2 of c0).
          All cells exact.  Octagon sets with skeleton 32 have fe = 32 (no bit enters).  The three-pair orbit sets (32 of them, fe 48-112) depend
          on the lifts (sections 110, 131) and are not covered.  [X] (review, M20: these 32 are the three-pair octagon sets with
          skeleton 44 and fe >= 56 at lift 0; only 8 belong to the section 110 orbit of 16 class sets, the rest to three other families, M19.)
  (3) [D] So the depth of a digit accident is base + sum of 2^j steps, each step switched by the XOR of one or two relative digits: a bitmask
          read in the top quad's frame.  The step equals 2^j for the digit j that switches it in three of the five rules (digit 3 -> 8, digit 4
          -> 16 twice); in the other two a digit-4 bit switches a step of 8.
Runtime: [X] about 2 s -> under 1 s (review, M20).  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

n = 64
bit = lambda x, j: (x >> j) & 1


def predict(cs):
    occ = {}
    for c in cs:
        occ.setdefault(c % 32, []).append(c)
    full = sorted(t for t, v in occ.items() if len(v) == 2)
    if len(full) == 2 and (full[1] - full[0]) % 16 == 8:                     # cousins (split at digit 3)
        c = full[0] if (full[1] - full[0]) % 32 == 8 else full[1]
        P3 = 0
        for k in cs:
            P3 ^= bit((k - c) % n, 3)
        return 48 - 8 * P3
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))   # octagon
    octo = {(c0 + 16 * j) % n for j in range(4)}
    d = sorted(((k - c0) % n) for k in cs if k not in octo)
    shape = tuple(sorted(x % 16 for x in d))
    P4 = sum(bit(x, 4) for x in d) % 2
    if shape == (4, 4, 8):
        return 64 - 16 * P4
    if shape == (8, 12, 12):
        return 56 - 8 * P4
    if shape == (4, 8, 12):
        by = {x % 16: x for x in d}
        return 48 if bit(by[8], 4) else 64 + 8 * (bit(by[12], 4) ^ bit(c0, 2))
    raise ValueError(cs)


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    rows = (([1, 5, 9, 13, 37, 45, 57], 40), ([1, 5, 9, 29, 37, 57, 61], 48), ([1, 5, 9, 17, 25, 49, 57], 40),
            ([1, 5, 9, 17, 21, 33, 49], 48), ([5, 9, 21, 25, 29, 37, 53], 64), ([1, 9, 13, 29, 37, 45, 61], 48),
            ([1, 5, 21, 37, 45, 53, 57], 64), ([1, 5, 9, 17, 29, 33, 49], 72), ([1, 9, 13, 17, 33, 49, 61], 48),
            ([1, 5, 9, 25, 41, 53, 57], 56))
    for cs, fe in rows:
        off, excT = data(C, cs)
        assert off + excT == fe == predict(cs), (cs, off + excT, predict(cs))
    print(f"(1)-(2) named rows: cousin fe = 48 - 8 P3; octagon fe by the shape rules (64 - 16 P4, 56 - 8 P4, 48 / 64 + 8 XOR) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
