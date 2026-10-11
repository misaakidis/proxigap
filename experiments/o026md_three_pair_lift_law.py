"""o026md -- the lift part of the three-pair octagon seeds at level 64, at every lift: skeleton-32 sets are lift-free (u = 0), the skeleton-44
sets outside the section 110 orbit obey the two-pair handedness law u = 4 + 8 b [h = h*] with b constant on Galois families, and the orbit is a
cascade of lift bits (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M19).

Conventions of o026mb (h = handedness of the octagon's two quarter-turn pairs, u = floor excess - skeleton).  c0 = the octagon point below 16;
pair A = {c0, c0 + 32}, pair B = {c0 + 16, c0 + 48}, third pair T.

Claims.
  (1) [T] Three-pair octagon class sets with skeleton 32 (176 sets, 11 Galois families): u = 0 at every lift (checked here on a representative,
          all 128 lifts; scratch u_three.py on all 11 representatives).
  (2) [T] Skeleton 44 outside the orbit (48 class sets, 3 Galois families): u = 4 + 8 b [h = h*], b = 3, 1, 1 per family, h* read off lift 0
          (review, M20: b and h* are fitted per family, not predicted by a digit rule as in o026mb).
          Exact on all 48 x 128 = 6,144 certificates (scratch u_three_all.py).
  (3) [T] The orbit (the 16 class sets of [1, 13, 29, 33, 45, 53, 61]): on the representative, u is a cascade of lift bits:
          h != h*                                                    -> 4
          h = h*, g = 0 (g = lift of 13 XOR lift of 29: the two octagon pairs' relative sign) -> 36
          h = h*, g = 1, octagon orientation 0                        -> 52
          h = h*, g = 1, octagon orientation 1, third pair orientation 0 -> 68, orientation 1 -> 60.
          All 128 lifts of the representative.  On the other 15 class sets of the orbit no simple frame for g found so far transfers (best
          1,408 of 2,048; scratch orbit_frame.py): the cascade's form is the same, its frame across the orbit is open.
  (4) [D] With sections M13, M15, M18 this covers the lift part of every seven-point accident at level 64 except the frame of the orbit's cascade.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, skeleton  # noqa: E402

n, N2, M = 64, 128, 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1


def lift_table(C, cs):
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    sk = skeleton(C, cs)
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
    A = [p for p in prs if c0 in p][0]
    B = [p for p in prs if (c0 + 16) % n in p][0]
    T = [p for p in prs if p not in (A, B)][0]
    out = []
    for L in range(128):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        lk, lb = dict(zip(cs, ks)), {c: (L >> i) & 1 for i, c in enumerate(cs)}
        h = orient(lk[A[0]], lk[A[1]]) ^ orient(lk[B[0]], lk[B[1]])
        out.append((h, orient(lk[A[0]], lk[A[1]]), orient(lk[T[0]], lk[T[1]]), lb[c0] ^ lb[(c0 + 16) % n],
                    C.val(C.G(ks)) - (28 + n + E) - sk))
    return sk, out


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    sk, rows = lift_table(C, [1, 5, 9, 17, 33, 41, 49])
    assert sk == 32 and all(u == 0 for *_, u in rows)
    print(f"(1) skeleton-32 three-pair set: u = 0 at all 128 lifts [{time.time() - t0:.0f} s]")
    for cs, b in (([1, 17, 29, 33, 49, 57, 61], 1), ([1, 5, 17, 25, 33, 37, 49], 3), ([1, 9, 21, 25, 41, 53, 57], 1)):
        sk, rows = lift_table(C, cs)
        h0, u0 = rows[0][0], rows[0][4]
        hs = h0 if u0 > 4 else 1 - h0
        assert sk == 44 and all(u == 4 + 8 * b * (h == hs) for h, oA, o3, g, u in rows), cs
    print(f"(2) skeleton-44 non-orbit families: u = 4 + 8 b [h = h*], b = 1, 3, 1, all lifts [{time.time() - t0:.0f} s]")
    sk, rows = lift_table(C, [1, 13, 29, 33, 45, 53, 61])
    h0, u0 = rows[0][0], rows[0][4]
    hs = h0 if u0 > 4 else 1 - h0
    for h, oA, o3, g, u in rows:
        pred = 4 if h != hs else (36 if g == 0 else (52 if oA == 0 else (68 if o3 == 0 else 60)))
        assert pred == u, (h, oA, o3, g, u)
    print(f"(3) the orbit representative: cascade 4 / 36 / 52 / 68, 60 over all 128 lifts [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
