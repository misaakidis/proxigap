"""o026lf -- the fold-plane square class sits inside the square-wave equality set: every square-class set at level 64 has a top quad and
skeleton = W - 4 (framework sections 156, 158), and inside that equality set the minimal tie offset of the family decides (mod + fold
plane note MOD_FOLD_PLANE_20261011.md, section M7; the cross-check was proposed by the peer lane of sections 152-158).

Conventions of o026kv ((tie offset, excT), square class <=> excT >= n - 4), W = W_tree of o026kt (the largest order of a pair or a quad of
the class set; a top quad has two quarter-turn pairs at cross distance a >= 3, W = 40 or 48 at n = 64), skeleton of o026kj.

Claims.
  (1) [T] Exhaustively at level 64, lift 0 (scratch census64.py + topquad.py, all 11,440 class sets): all 388 square-class sets have
          W in {40, 48} and skeleton = W - 4 (36 or 44, = 4 mod 8), the equality case of the square-wave law.  The square class is a proper
          subset of the 960 equality sets, and inside them the tie offset decides:
          W = 40, skeleton 36 (512 sets, no octagon): offset -28 -> square (excT 68, 76; 256), offset +20 -> ramified (excT 20, 28; 256);
          W = 48, skeleton 44 (448 sets, octagon): square at offset 4 (excT 60, 68; 128) and the three-pair orbit (offset 28, excT 68-84; 4);
          ramified at offset 4 (excT 44; 128), 12 (excT 36-52; 128) and 28 (three pairs, excT 20-52; 60).
          Top-quad sets off equality (skeleton 16, 24, 32) have excT <= 28.  Named rows re-checked here.
  (2) [D] So the fold-plane square class (the Hensel regime of sections 49, 65, 71) = the square-wave equality set (skeleton = W - 4) cut by
          the minimal tie offset of the family: the skeleton side sees the top quad, the Pell side sees whether the Pell tie is at its floor.
Runtime: [X] about 5 s -> about 1 s (review, M20).  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import skeleton  # noqa: E402
from o026kt_square_waves import W_tree  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

ROWS = (  # class set, W, skeleton, (tie offset, excT)
    ([1, 5, 9, 17, 25, 49, 57], 40, 36, (-28, 68)),
    ([1, 5, 13, 21, 29, 37, 45], 40, 36, (-28, 76)),
    ([1, 5, 9, 13, 25, 37, 45], 40, 36, (20, 20)),
    ([1, 5, 9, 29, 37, 57, 61], 40, 36, (20, 28)),
    ([1, 5, 9, 17, 29, 33, 49], 48, 44, (4, 68)),
    ([1, 5, 9, 17, 33, 45, 49], 48, 44, (4, 60)),
    ([5, 9, 21, 29, 37, 41, 53], 48, 44, (28, 84)),
    ([1, 5, 9, 13, 25, 41, 57], 48, 44, (4, 44)),
    ([1, 5, 13, 29, 45, 49, 61], 48, 44, (12, 52)),
    ([1, 5, 9, 13, 17, 33, 41], 40, 16, (-12, 28)),
    ([1, 5, 9, 17, 25, 33, 49], 48, 32, (4, 28)),
)

if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(64)
    for cs, w, sk, fp in ROWS:
        got = (W_tree(cs, 64), skeleton(C, cs), data(C, cs))
        assert got == (w, sk, fp), (cs, got)
        if fp[1] >= 60:
            assert w in (40, 48) and sk == w - 4 and sk % 8 == 4, cs
    print(f"(1) square rows: top quad, skeleton = W - 4; equality rows at non-minimal offset are ramified; off-equality top quads at excT <= 28 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
