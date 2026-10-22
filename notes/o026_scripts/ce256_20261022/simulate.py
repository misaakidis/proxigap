"""Chen-Nguyen BKZ simulator (fpylll.tools.bkz_simulator) from the LLL profile of L(r, omega), conductor 256:
predicted ||b_1||^2 and full-enumeration GH node count at radius^2 128 for BKZ-b, b up to 128 (b=128 ~ HKZ)."""
import sys, math
sys.path.insert(0, '.')
from common import enum_cost_gh
from fpylll import BKZ
from fpylll.tools.bkz_simulator import simulate
r = [float(l) for l in open(sys.argv[1]) if l.strip()]
for b in [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 128]:
    rs, _ = simulate(r, BKZ.Param(block_size=b, max_loops=16, flags=BKZ.MAX_LOOPS))
    lt, lev = enum_cost_gh(rs, 128.0)
    print(f'BKZ-{b:3d}: predicted b1^2={rs[0]:7.1f}  full-enum nodes at R2=128: 2^{lt:.1f}')
