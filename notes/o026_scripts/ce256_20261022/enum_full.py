"""Full UNPRUNED enumeration of all v in L with ||v||^2 <= R2 (fpylll/fplll, +-v counted once).
usage: enum_full.py basisfile p N R2
Prints every solution with membership check and ternary flag, node count and wall time."""
import sys, time
sys.path.insert(0, '.')
from common import *
from fpylll import IntegerMatrix, GSO, LLL, Enumeration, EnumerationError


def enum_all(rows, R2, nr=10**6):
    A = IntegerMatrix.from_matrix(rows)
    M = GSO.Mat(A); M.update_gso()
    E = Enumeration(M, nr_solutions=nr)
    t = time.time()
    try:
        sols = E.enumerate(0, A.nrows, R2 + 0.5, 0)  # integer lattice: <= R2 + 0.5 is <= R2
    except EnumerationError:
        sols = []
    dt = time.time() - t
    out = []
    for d, c in sols:
        c = [int(round(x)) for x in c]
        v = [sum(c[i] * A[i, j] for i in range(A.nrows)) for j in range(A.ncols)]
        out.append(v)
    return out, E.get_nodes(), dt


if __name__ == '__main__':
    bf, p, N, R2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    g, w = find_omega(p, N)
    rows = [[int(x) for x in l.split()] for l in open(bf) if l.strip()]
    vs, nodes, dt = enum_all(rows, R2)
    print(f'full enumeration {bf} R2<={R2}: {len(vs)} solutions (up to sign), nodes={nodes}, time={dt:.2f}s, '
          f'rate={nodes/max(dt,1e-9):.3g} nodes/s')
    for v in sorted(vs, key=lambda v: sum(x*x for x in v)):
        d = describe(v)
        print(f'  norm2={d["norm2"]} weight={d["weight"]} maxabs={d["maxabs"]} ternary={d["ternary"]} member={member(v,p,w)}')
