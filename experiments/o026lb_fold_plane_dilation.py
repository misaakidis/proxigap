"""o026lb -- the fold plane under dilation: the hypotenuse (Pell tie) dilates rigidly, the angle doubles except on octagons and the
square class, and the deepest accidents of a level do not propagate (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M4).

Dilation k -> 2k - 1 from level 64 to level 128 (the configuration rotated by zeta_(4n)^-1 one level up: zeta_(4n)^(2k-1) = zeta_(2n)^k zeta_(4n)^-1).
Conventions of o026kv: tie offset = w - 4N - E_min, w = v(q1) + v(q~2), excT = v(G) - n - w.

Claims.
  (1) [T] The Pell coordinates dilate by their full Weierstrass degree.  v(q~2) -> 2v(q~2) - (2N + 4) on all 250 random lift-0 class sets of the
          scratch run dilpell.py, and v(q1) -> 2v(q1) - 2N on all 220 tie cases (excT > 0); the exceptions 2v(q1) - (2N - 4) occur only
          without a tie (excT = 0, 19 of 30).  So in the tie case the Pell tie dilates exactly, w -> 2w - 4N - 4, and
              tie offset -> 2 (tie offset) - 4:
          the offset is not bounded by a constant across levels (-28 at 64 maps to -60 at 128, +32 to +60).
  (2) [T] The certificate's dilation law v(G) -> 2v(G) - 4N (section 107) holds on 229 of the 250 and fails only on octagon and square-class
          sets (13 at -4N + 8, 5 at -4N - 16, 1 at -4N - 32, 2 at -4N - 48).  Hence excT -> 2 excT + 4 off those, and the square class does not
          double: on the named rows below the octagon square rows leave the square class (excT 68 -> 92 < 128 - 4), the three-pair orbit
          collapses ((28, 84) -> (52, 44), floor excess 112 -> 96 instead of 224), while the no-octagon square class carries over
          ((-28, 68) -> (-60, 148 = n + 20), the largest excT seen at 128).
  (3) [T] Named rows (level 64 -> 128, (offset, excT), Pell and certificate laws) re-checked here.
Runtime: about 2 s.  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ks_hole_fold_plane import pell  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

ROWS = (  # class set at 64, (offset, excT) at 64, at 128 after dilation, laws (q1, q~2, G)
    ([1, 5, 9, 17, 25, 49, 57], (-28, 68), (-60, 148), (-14, -18, -20)),
    ([1, 5, 13, 21, 29, 37, 45], (-28, 76), (-60, 140), (-14, -18, -44)),
    ([1, 5, 9, 17, 33, 37, 53], (-28, 52), (-60, 108), (-14, -18, -28)),
    ([1, 5, 9, 17, 29, 33, 49], (4, 68), (4, 92), (-14, -18, -76)),
    ([1, 5, 9, 17, 33, 45, 49], (4, 60), (4, 92), (-14, -18, -60)),
    ([1, 5, 9, 13, 25, 41, 57], (4, 44), (4, 100), (-14, -18, -20)),
    ([5, 9, 21, 29, 37, 41, 53], (28, 84), (52, 44), (-14, -18, -156)),
    ([1, 13, 41, 57, 85, 101, 117], (-20, 20), (-44, 44), (-14, -18, -28)),
    ([1, 5, 21, 25, 33, 53, 57], (24, 0), (48, 0), (-10, -18, -28)),
    ([1, 5, 9, 25, 49, 53, 61], (12, 4), (20, 12), (-14, -18, -28)),
)

if __name__ == "__main__":
    t0 = time.time()
    C64, C128 = Cyc(64), Cyc(128)
    for cs, d64, d128, laws in ROWS:
        dil = [2 * k - 1 for k in cs]
        a1, a2 = pell(C64, cs)
        b1, b2 = pell(C128, dil)
        at, bt = C64.add(a2, C64.scal(6, a1)), C128.add(b2, C128.scal(6, b1))
        got = (C128.val(b1) - 2 * C64.val(a1), C128.val(bt) - 2 * C64.val(at), C128.val(C128.G(dil)) - 2 * C64.val(C64.G(cs)))
        assert data(C64, cs) == d64 and data(C128, dil) == d128 and got == laws, (cs, data(C64, cs), data(C128, dil), got)
        if d64[1] > 0:
            assert got[:2] == (-14, -18) and d128[0] == 2 * d64[0] - 4, cs
            assert (got[2] == -28) == (d128[1] == 2 * d64[1] + 4), cs
    print(f"(1)-(3) Pell laws (-2N, -2N - 4) and offset -> 2 offset - 4 in the tie case; certificate law -4N except octagon / square class; "
          f"octagon square rows -> 92, orbit (28, 84) -> (52, 44), no-octagon square (-28, 68) -> (-60, 148) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
