"""PROBABILISTIC (PRUNED) enumeration -- NOT A CERTIFICATE.
Searches L(p, omega) for vectors with ||v||^2 <= R2 using fplll pruning coefficients optimised for success
probability t (fplll Pruner, PROBABILITY_OF_SHORTEST metric: chance to find one fixed vector of norm^2 R2).
Every nonzero v of norm^2 <= 128 comes with its 256 images under multiplication by +-zeta^k (128 up to sign),
all of the same norm, so if such a vector exists the chance that this run sees at least one of them is roughly
1 - (1 - t)^128 (heuristic: treats the orbit as independent directions w.r.t. the reduced basis).
usage: enum_pruned.py basisfile p N R2 t"""
import sys, time, math
sys.path.insert(0, '.')
from common import *
from fpylll import IntegerMatrix, GSO, Enumeration, EnumerationError, Pruning

bf, p, N, R2, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
g, w = find_omega(p, N)
rows = [[int(x) for x in l.split()] for l in open(bf) if l.strip()]
A = IntegerMatrix.from_matrix(rows); M = GSO.Mat(A); M.update_gso(); n = A.nrows
r = [M.get_r(i, i) for i in range(n)]
P = Pruning.Pruner(R2, 2.0**30, [r], t, metric=Pruning.PROBABILITY_OF_SHORTEST, flags=Pruning.GRADIENT)
c = P.optimize_coefficients_cost_fixed_prob([1.0] * n)
cost, pr = P.single_enum_cost(c), P.measure_metric(c)
print(f'PROBABILISTIC (pruned), NOT a certificate. basis={bf} R2<={R2} predicted nodes=2^{math.log2(cost):.2f} '
      f'success prob per fixed vector={pr:.3e}, orbit-amplified ~{1-(1-pr)**128:.3e}', flush=True)
print('coefficients:', ' '.join(f'{x:.4f}' for x in c), flush=True)
E = Enumeration(M, nr_solutions=10**5)
t0 = time.time()
try:
    sols = E.enumerate(0, n, R2 + 0.5, 0, pruning=c)
except EnumerationError:
    sols = []
dt = time.time() - t0
print(f'done: {len(sols)} solutions, nodes={E.get_nodes()} (2^{math.log2(max(E.get_nodes(),1)):.2f}), '
      f'time={dt:.0f}s, rate={E.get_nodes()/dt:.3g} nodes/s', flush=True)
for _, cc in sols:
    cc = [int(round(x)) for x in cc]
    v = [sum(cc[i] * A[i, j] for i in range(n)) for j in range(n)]
    d = describe(v)
    print(f'  norm2={d["norm2"]} weight={d["weight"]} maxabs={d["maxabs"]} ternary={d["ternary"]} '
          f'member={member(v, p, w)} :', ' '.join(map(str, v)), flush=True)
    if d['ternary'] and member(v, p, w):
        open('TERNARY_FOUND.txt', 'a').write(' '.join(map(str, v)) + '\n')
