"""o026lc -- dilation towers in the fold plane at levels 64, 128, 256: the no-octagon square class grows as excT = 5n/4 - 12 with tie offset
-(n/2 - 4) and floor excess 3n/4 - 8; octagon and orbit towers heal at the first dilation and then double; every seed tower reaches a
floor excess of about 3n/4 at 256 [X] (review, M20: only the three deepest; [1, 5, 13, 21, 29, 37, 45] reaches 160 and
[1, 5, 9, 17, 33, 37, 53] reaches 96 at 256) (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M5).

Dilation k -> 2k - 1 per level (k -> 4k - 3 for two levels).  Conventions of o026kv: (tie offset, excT), floor excess = their sum.

Claims.
  (1) [T] The no-octagon square tower of [1, 5, 9, 17, 25, 49, 57]: (-28, 68) -> (-60, 148) -> (-124, 308), i.e. tie offset -(n/2 - 4),
          excT = 5n/4 - 12 and floor excess 3n/4 - 8 at n = 64, 128, 256; the certificate gains 8 over its dilation law at each step
          (excT -> 2 excT + 12), so the excess over the tie is linear in n with slope 5/4 on this tower: (iii) is not "one turn plus a constant".
          The other no-octagon square row [1, 5, 13, 21, 29, 37, 45]: (-28, 76) -> (-60, 140) -> (-124, 284) (generic doubling after birth);
          the ramified-maximum row [1, 5, 9, 17, 33, 37, 53]: (-28, 52) -> (-60, 108) -> (-124, 220).
  (2) [T] Octagon and orbit towers heal once and then double: [1, 5, 9, 17, 29, 33, 49] (4, 68) -> (4, 92) -> (4, 188);
          [5, 9, 21, 29, 37, 41, 53] (the orbit) (28, 84) -> (52, 44) -> (100, 92); floor excess 72 -> 96 -> 192 and 112 -> 96 -> 192.
  (3) [T] A generic tower doubles throughout: [1, 13, 41, 57, 85, 101, 117] (-20, 20) -> (-44, 44) -> (-92, 92), floor excess 0.
Runtime: [X] about 5 s -> about 2 s (review, M20).  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

TOWERS = (
    ([1, 5, 9, 17, 25, 49, 57], [(-28, 68), (-60, 148), (-124, 308)]),
    ([1, 5, 13, 21, 29, 37, 45], [(-28, 76), (-60, 140), (-124, 284)]),
    ([1, 5, 9, 17, 33, 37, 53], [(-28, 52), (-60, 108), (-124, 220)]),
    ([1, 5, 9, 17, 29, 33, 49], [(4, 68), (4, 92), (4, 188)]),
    ([5, 9, 21, 29, 37, 41, 53], [(28, 84), (52, 44), (100, 92)]),
    ([1, 13, 41, 57, 85, 101, 117], [(-20, 20), (-44, 44), (-92, 92)]),
)

if __name__ == "__main__":
    t0 = time.time()
    Cs = (Cyc(64), Cyc(128), Cyc(256))
    for cs, rows in TOWERS:
        ks = list(cs)
        for C, want in zip(Cs, rows):
            assert data(C, ks) == want, (cs, C.n, data(C, ks), want)
            ks = [2 * k - 1 for k in ks]
    for n, (off, ex) in zip((64, 128, 256), TOWERS[0][1]):
        assert off == -(n // 2 - 4) and ex == 5 * n // 4 - 12 and off + ex == 3 * n // 4 - 8
    print(f"(1) no-octagon square tower: offset -(n/2 - 4), excT 5n/4 - 12, floor excess 3n/4 - 8 at 64, 128, 256; "
          f"(2) octagon / orbit heal once then double (floor excess 192 at 256); (3) generic doubles [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
