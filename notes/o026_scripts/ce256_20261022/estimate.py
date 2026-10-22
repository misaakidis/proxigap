"""Full (unpruned) enumeration cost at radius^2 R2 from a saved GSO profile: Gaussian-heuristic
node count, plus fpylll Pruner's own estimate with all coefficients 1.0.
usage: estimate.py profile_file R2 [nodes_per_sec]"""
import sys, math
sys.path.insert(0, '.')
from common import enum_cost_gh
from fpylll import Pruning
Pruner = Pruning.Pruner
r = [float(l) for l in open(sys.argv[1]) if l.strip()]
R2 = float(sys.argv[2]); n = len(r)
lt, lev = enum_cost_gh(r, R2)
pk = max(range(n), key=lambda k: lev[k])
out = f'{sys.argv[1]}: R2={R2} GH nodes log2={lt:.2f} (peak level k={pk+1}: 2^{lev[pk]:.2f})'
try:
    pr = Pruner(R2, 1.0, [r], target=0.99, metric=Pruning.PROBABILITY_OF_SHORTEST)  # cost model only
    c = pr.single_enum_cost([1.0] * n)
    out += f' | Pruner.single_enum_cost(all 1.0) log2={math.log2(c):.2f}'
except Exception as e:
    out += f' | Pruner failed: {e}'
if len(sys.argv) > 3:
    s = float(sys.argv[3])
    out += f' | est. wall {2**lt/s/3600:.3g} CPU-h at {s:.3g} nodes/s'
print(out)
