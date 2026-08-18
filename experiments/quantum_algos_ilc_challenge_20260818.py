"""QUANTUM_ALGOS ROUND 1 -- TU Darmstadt Ideal Lattice Challenge: parse, verify, sweep, squeeze.

One file reproducing the whole challenge run:

  parse      the challenge file format (d basis rows of length d, then Phi_n's d+1 coefficients)
  identity   experiment A1 of round 312: check the challenge basis IS the campaign's relation
             lattice, i.e. B[i][0] = -alpha^i mod det, B[i][i] = 1, and Phi_n(alpha) = 0 mod det
  thresholds GH(L) = Gamma(d/2+1)^(1/d) pi^(-1/2) det^(1/d); SVP bar 1.05*GH, aSVP bar d*det^(1/d)
  sweep      the generator accepts any (cyclotomic index, integer seed); reduce many instances
             and record ||v||/GH, whose DISTRIBUTION is the object of interest
  verify     exact integer membership: v is in the ideal iff sum_i v_i alpha^i = 0 (mod det)

Subcommands:
  identity  <basisfile>...                    A1 on downloaded instances
  bars                                        validate the threshold model against the posted HoF
  sweep     <index> <lo> <hi>                 generate + reduce seeds [lo,hi), print ratios
  squeeze   <index> <seed> [maxblock]         escalating BKZ on one instance
  verify    <basisfile> <vecjson>             exact membership + norm + ratio

Needs fpylll (pip install fpylll cysignals) and numpy.  Network access to
latticechallenge.org is needed for `sweep` only; `identity`/`verify` work on local files.
"""
import json
import math
import os
import re
import subprocess
import sys
import time

GEN = 'https://www.latticechallenge.org/ideallattice-challenge/generator.php'
CACHE = os.environ.get('ILC_CACHE', 'ilc_cache')


# --------------------------------------------------------------------------- format
def parse(path):
    """d basis rows of length d, then the cyclotomic Phi_n as d+1 coefficients."""
    rows = [[int(x) for x in r.split()]
            for r in re.findall(r'\[([^\[\]]+)\]', open(path).read()) if r.strip()]
    d = len(rows[0])
    poly = [r for r in rows if len(r) == d + 1]
    return [r for r in rows if len(r) == d], (poly[0] if poly else None)


def basis_identity(B):
    d = len(B)
    det = B[0][0]
    alpha = (-B[1][0]) % det
    ok = (all(B[i][0] == (-pow(alpha, i, det)) % det for i in range(1, d))
          and all(B[i][i] == 1 for i in range(1, d))
          and all(B[0][j] == 0 for j in range(1, d))
          and all(B[i][j] == 0 for i in range(1, d) for j in range(1, d) if i != j))
    return det, alpha, ok


def gh(d, det):
    return math.exp((math.lgamma(d / 2 + 1) + math.log(det)) / d) / math.sqrt(math.pi)


def root_det(d, det):
    """det^(1/d) without overflowing float on 10*d-bit determinants."""
    return math.exp(math.log(det) / d)


def in_ideal(vec, alpha, det):
    return sum(v * pow(alpha, i, det) for i, v in enumerate(vec)) % det == 0


# --------------------------------------------------------------------------- reduction
def _fpylll():
    from fpylll import IntegerMatrix, LLL, BKZ, FPLLL
    FPLLL.set_precision(212)
    return IntegerMatrix, LLL, BKZ


def best_row(A):
    b = None
    for i in range(A.nrows):
        n2 = sum(int(x) * int(x) for x in A[i])
        if n2 and (b is None or n2 < b[0]):
            b = (n2, [int(x) for x in A[i]])
    return b


def reduce_basis(B, blocks=(20, 30)):
    IntegerMatrix, LLL, BKZ = _fpylll()
    A = IntegerMatrix.from_matrix(B)
    LLL.reduction(A)
    best = best_row(A)
    for bs in blocks:
        BKZ.reduction(A, BKZ.Param(block_size=bs, flags=BKZ.AUTO_ABORT | BKZ.GH_BND | BKZ.MAX_LOOPS,
                                   max_loops=10))
        c = best_row(A)
        if c[0] < best[0]:
            best = c
    return best


def fetch(index, seed, retries=4):
    os.makedirs(CACHE, exist_ok=True)
    path = f'{CACHE}/idx{index}seed{seed}.txt'
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path
    for a in range(retries):
        subprocess.run(['curl', '-sS', '--max-time', '90', '-X', 'POST',
                        '-F', f'dimension={index}', '-F', f'seed={seed}', '-F', 'sent=true',
                        GEN, '-o', path], capture_output=True)
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            return path
        time.sleep(2 ** a)
    return None


# --------------------------------------------------------------------------- commands
def cmd_identity(paths):
    for p in paths:
        B, poly = parse(p)
        d = len(B)
        det, alpha, ok = basis_identity(B)
        val = sum(c * pow(alpha, i, det) for i, c in enumerate(poly)) % det if poly else None
        G = gh(d, det)
        print(f"{os.path.basename(p)}  d={d}  A1 identity={ok}  Phi(alpha) mod det={val}")
        print(f"   det=2^{math.log2(det):.2f}  det^(1/d)={root_det(d, det):.3f}  GH={G:.1f}"
              f"  SVP bar={1.05*G:.1f}  aSVP bar={d*root_det(d, det):.0f}")


def cmd_bars(hof_json):
    rows = json.load(open(hof_json))
    bad = 0
    for c in rows['sv']:
        d, nrm = int(c[1]), float(c[4])
        if nrm > 1.05 * gh(d, 2 ** (10 * d)) * 1.002:
            bad += 1
    for c in rows['asv']:
        if float(c[4]) > int(c[1]) * 1024.0 * 1.002:
            bad += 1
    print(f"posted entries checked: {len(rows['sv'])} SVP + {len(rows['asv'])} aSVP;"
          f" above our computed bar: {bad}")


def cmd_sweep(index, lo, hi, blocks=(20, 30)):
    hits = 0
    for s in range(lo, hi):
        p = fetch(index, s)
        if not p:
            print(f'idx{index} seed{s}: FETCH FAILED', flush=True)
            continue
        B, _ = parse(p)
        d, det = len(B), B[0][0]
        G = gh(d, det)
        n2, vec = reduce_basis(B, blocks)
        nrm = math.sqrt(n2)
        hit = nrm <= 1.05 * G
        hits += hit
        print(f'idx{index:>4} seed{s:>4} d={d} |v|={nrm:9.2f} GH={G:8.1f}'
              f' ratio={nrm/G:.4f}{"  <<< under SVP bar" if hit else ""}', flush=True)
        if hit:
            json.dump(dict(index=index, seed=s, d=d, norm=nrm, gh=G, vec=vec),
                      open(f'{CACHE}/HIT_idx{index}_seed{s}.json', 'w'))
    print(f'idx{index}: {hits}/{hi-lo} instances under the 1.05*GH SVP bar')


def cmd_squeeze(index, seed, maxblock=60):
    p = fetch(index, seed)
    B, _ = parse(p)
    d, det = len(B), B[0][0]
    G = gh(d, det)
    blocks = tuple(b for b in (20, 30, 40, 45, 50, 55, 60) if b <= maxblock)
    n2, vec = reduce_basis(B, blocks)
    nrm = math.sqrt(n2)
    _, alpha, _ = basis_identity(B)
    print(f'idx{index} seed{seed} d={d}: |v|={nrm:.2f} ratio={nrm/G:.4f} bar={1.05*G:.1f}'
          f' in_ideal={in_ideal(vec, alpha, det)}')
    json.dump(dict(index=index, seed=seed, d=d, norm=nrm, gh=G, svp_bar=1.05 * G, vec=vec),
              open(f'{CACHE}/BEST_idx{index}_seed{seed}.json', 'w'))


def cmd_verify(path, vecjson):
    B, _ = parse(path)
    d, det = len(B), B[0][0]
    _, alpha, _ = basis_identity(B)
    vec = json.load(open(vecjson))['vec']
    n2 = sum(v * v for v in vec)
    G = gh(d, det)
    print(f"d={d}  nonzero={any(vec)}  in_ideal={in_ideal(vec, alpha, det)}"
          f"  |v|={math.sqrt(n2):.4f}  ratio={math.sqrt(n2)/G:.4f}"
          f"  under SVP bar={math.sqrt(n2) <= 1.05*G}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    c = sys.argv[1]
    if c == 'identity':
        cmd_identity(sys.argv[2:])
    elif c == 'bars':
        cmd_bars(sys.argv[2])
    elif c == 'sweep':
        cmd_sweep(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif c == 'squeeze':
        cmd_squeeze(int(sys.argv[2]), int(sys.argv[3]),
                    int(sys.argv[4]) if len(sys.argv) > 4 else 60)
    elif c == 'verify':
        cmd_verify(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
