"""Progressive LLL -> BKZ 2.0 (fpylll, default strategies, auto-abort) on L(p, omega).
usage: run_bkz.py TAG p N blocks(comma) [start_basis_file]
Writes TAG_b<k>.txt (basis after each stage), TAG.log, and TAG_ternary.txt on any ternary hit."""
import sys, time, json
sys.path.insert(0, '.')
from common import *
from fpylll import IntegerMatrix, LLL, BKZ, GSO
from fpylll.algorithms.bkz2 import BKZReduction

tag, p, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
blocks = [int(b) for b in sys.argv[4].split(',')]
K = N // 2
import os
STRAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dl", "default.json")  # fplll master strategies/default.json (the wheel ships none)
g, w = find_omega(p, N)
logf = open(tag + '.log', 'a')


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); logf.write(s + '\n'); logf.flush()


log(f'# {tag} p={p} N={N} K={K} omega={g}^((p-1)/{N}) = {w} GH_lambda1^2={gh_sq(K, p):.2f}')
if len(sys.argv) > 5:
    rows = [[int(x) for x in l.split()] for l in open(sys.argv[5]) if l.strip()]
    log('# start from', sys.argv[5])
else:
    rows = basis(p, w, K)
A = IntegerMatrix.from_matrix(rows)


def report(stage, t):
    best = None
    tern = []
    for i in range(A.nrows):
        v = [A[i, j] for j in range(A.ncols)]
        d = describe(v)
        if d['norm2'] == 0:
            continue
        assert member(v, p, w)
        if best is None or d['norm2'] < best[1]['norm2']:
            best = (v, d)
        if d['ternary']:
            tern.append(v)
    M = GSO.Mat(A); M.update_gso()
    r = [M.get_r(i, i) for i in range(A.nrows)]
    log(f'{stage}: time={t:.1f}s best norm2={best[1]["norm2"]} weight={best[1]["weight"]} '
        f'maxabs={best[1]["maxabs"]} ternary={best[1]["ternary"]} #ternary_rows={len(tern)} '
        f'log2(b1*/bn*)={0.5*math.log2(r[0]/r[-1]):.2f}')
    log('   best =', ' '.join(map(str, best[0])))
    if tern:
        with open(tag + '_ternary.txt', 'a') as f:
            for v in tern:
                f.write(' '.join(map(str, v)) + '\n')
    with open(f'{tag}_{stage}.txt', 'w') as f:
        for i in range(A.nrows):
            f.write(' '.join(str(A[i, j]) for j in range(A.ncols)) + '\n')
    with open(f'{tag}_{stage}.profile', 'w') as f:
        f.write('\n'.join(repr(x) for x in r) + '\n')
    return best, tern


t0 = time.time()
LLL.reduction(A)
report('lll', time.time() - t0)
for b in blocks:
    t1 = time.time()
    par = BKZ.Param(block_size=b, strategies=STRAT,
                    flags=BKZ.AUTO_ABORT | BKZ.GH_BND | BKZ.MAX_LOOPS, max_loops=8)
    BKZ.reduction(A, par)
    best, tern = report(f'b{b}', time.time() - t1)
log(f'# total {time.time()-t0:.1f}s')
