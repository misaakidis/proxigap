"""QUANTUM_ALGOS ROUND 1 -- experiment A2: does FLATNESS beat LENGTH as a search score?

T4 (LATTICE_TRANSFER.md sec.5, CRYPTANALYTIC_REACH.md sec.4.3) proposed scoring lattice
candidates by the AM-GM defect

    Delta(v) = (d/2) log2 ||v||^2 - log2 |N(v)|          (>= (d/2) log2 d, with equality iff flat)

instead of by ||v||, and called it "the one genuinely offensive idea, and it is untested".
Round 312 designated the Ideal Lattice Challenge as the external bench that would settle it.
This is that test, run on real downloaded/generated challenge instances.

Two things are measured.

  (1) THE DECOMPOSITION.  For any v in the ideal I (det = N(I)),
          (d/2) log2 ||v||^2 = Delta(v) + log2 |N(v)|,   log2 |N(v)| = log2 det + iota(v),
      where iota(v) >= 0 is the norm index in bits (I1: |N(v)| is a nonzero multiple of det).
      So shortness has exactly two independent causes: being FLAT (small Delta) and being
      PRIMITIVE (small iota).  Which one carries the variation is an empirical question, and
      it decides whether T4 can be a useful score.

  (2) THE A/B TEST.  Identical preprocessing, identical candidate budget, two selection rules:
          (L) keep the candidate minimising ||v||
          (F) keep the candidate minimising Delta(v)
          (H) keep the shortest candidate among the flattest decile   [the hybrid T4 really wants]
      Report the norm each reaches.

Needs: fpylll, numpy.  Instances come from the challenge generator (see the companion
methodology note); this script takes challenge basis files as arguments.
"""
import glob
import math
import sys

import numpy as np

try:
    from fpylll import IntegerMatrix, LLL, BKZ, FPLLL
    FPLLL.set_precision(212)
except ImportError:  # pragma: no cover
    IntegerMatrix = None


# --------------------------------------------------------------------------- parsing
def parse(path):
    import re
    rows = [[int(x) for x in r.split()]
            for r in re.findall(r'\[([^\[\]]+)\]', open(path).read()) if r.strip()]
    d = len(rows[0])
    return [r for r in rows if len(r) == d], d


def gh(d, det):
    return math.exp((math.lgamma(d / 2 + 1) + math.log(det)) / d) / math.sqrt(math.pi)


# --------------------------------------------------------------------------- the norm form
def primitive_indices(n):
    return [j for j in range(1, n) if math.gcd(j, n) == 1]


def log2_abs_norm(vec, n, prim):
    """log2 |N(v)| for v in Z[zeta_n] given by coefficients (deg < phi(n)), via one n-point FFT."""
    pad = np.zeros(n)
    pad[:len(vec)] = vec
    F = np.fft.fft(pad)
    return float(np.sum(np.log2(np.abs(F[prim]))))


def canonical_norm2(vec, n, prim):
    pad = np.zeros(n)
    pad[:len(vec)] = vec
    F = np.fft.fft(pad)
    return float(np.sum(np.abs(F[prim]) ** 2))


def defect(vec, n, prim, d):
    """Delta = (d/2) log2 ||v||^2 - log2 |N(v)|, coefficient-embedding length."""
    n2 = float(sum(int(x) * int(x) for x in vec))
    return (d / 2) * math.log2(n2) - log2_abs_norm(vec, n, prim), n2


# --------------------------------------------------------------------------- experiment
def analyse(path, index, budget=4000, seed=1):
    B, d = parse(path)
    det = B[0][0]
    n = index
    prim = primitive_indices(n)
    assert len(prim) == d, (len(prim), d)
    G = gh(d, det)
    log2det = math.log2(det)

    A = IntegerMatrix.from_matrix(B)
    LLL.reduction(A)
    BKZ.reduction(A, BKZ.Param(block_size=20, flags=BKZ.AUTO_ABORT | BKZ.GH_BND | BKZ.MAX_LOOPS,
                               max_loops=8))
    basis = [[int(x) for x in A[i]] for i in range(A.nrows)]

    rng = np.random.default_rng(seed)
    Bm = np.array(basis, dtype=object)

    cands = []
    for i in range(A.nrows):                        # the reduced basis itself
        cands.append(basis[i])
    for _ in range(budget):                         # small random combinations
        k = int(rng.integers(2, 5))
        idx = rng.choice(A.nrows, size=k, replace=False)
        co = rng.integers(-2, 3, size=k)
        if not co.any():
            continue
        v = [0] * d
        for c, i in zip(co, idx):
            bi = basis[int(i)]
            v = [a + int(c) * b for a, b in zip(v, bi)]
        if any(v):
            cands.append(v)

    rows = []
    for v in cands:
        D, n2 = defect(v, n, prim, d)
        iota = log2_abs_norm(v, n, prim) - log2det
        rows.append((math.sqrt(n2), D, iota, v))

    norms = np.array([r[0] for r in rows])
    Ds = np.array([r[1] for r in rows])
    iotas = np.array([r[2] for r in rows])

    # (1) decomposition: which term carries the variation in (d/2) log2 ||v||^2 ?
    lhs = (d / 2) * np.log2(norms ** 2)
    print(f"\n-- {path.split('/')[-1]}  d={d}  GH={G:.1f}  candidates={len(rows)}")
    print(f"   I1 floor check: min iota = {iotas.min():.3f} bits  (must be >= 0)  "
          f"violations: {(iotas < -1e-6).sum()}")
    print(f"   spread (sd, bits):  (d/2)log2||v||^2 = {lhs.std():7.2f}"
          f"   Delta = {Ds.std():7.2f}   iota = {iotas.std():7.2f}")
    print(f"   correlation with length:  corr(Delta, log||v||) = {np.corrcoef(Ds, np.log(norms))[0,1]:+.3f}"
          f"   corr(iota, log||v||) = {np.corrcoef(iotas, np.log(norms))[0,1]:+.3f}")

    # (2) the A/B test at equal budget
    iL = int(np.argmin(norms))
    iF = int(np.argmin(Ds))
    thresh = np.quantile(Ds, 0.10)
    flat = np.where(Ds <= thresh)[0]
    iH = int(flat[np.argmin(norms[flat])])
    print(f"   (L) argmin ||v||   -> |v| = {norms[iL]:9.2f}  ({norms[iL]/G:.4f} GH)")
    print(f"   (F) argmin Delta   -> |v| = {norms[iF]:9.2f}  ({norms[iF]/G:.4f} GH)"
          f"   [{norms[iF]/norms[iL]:.2f}x longer]")
    print(f"   (H) shortest among flattest decile -> |v| = {norms[iH]:9.2f}  ({norms[iH]/G:.4f} GH)")
    return dict(d=d, gh=G, sdD=float(Ds.std()), sdI=float(iotas.std()),
                corrD=float(np.corrcoef(Ds, np.log(norms))[0, 1]),
                corrI=float(np.corrcoef(iotas, np.log(norms))[0, 1]),
                L=float(norms[iL]), F=float(norms[iF]), H=float(norms[iH]),
                iota_min=float(iotas.min()))


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        print("usage: quantum_algos_T4_flatness_on_challenge_20260818.py <basisfile>:<index> ...")
        sys.exit(0)
    out = []
    for a in args:
        path, index = a.rsplit(':', 1)
        out.append(analyse(path, int(index)))
    print("\n== verdict ==")
    wins = sum(1 for r in out if r['F'] <= r['L'] * 1.0001)
    hwin = sum(1 for r in out if r['H'] <= r['L'] * 1.0001)
    print(f"  instances: {len(out)}")
    print(f"  (F) flatness-scored search matched or beat (L) length in {wins}/{len(out)}")
    print(f"  (H) hybrid matched or beat (L) in {hwin}/{len(out)}")
    print(f"  mean sd(Delta) = {np.mean([r['sdD'] for r in out]):.2f} bits,"
          f"  mean sd(iota) = {np.mean([r['sdI'] for r in out]):.2f} bits")
    print(f"  mean corr(Delta, log|v|) = {np.mean([r['corrD'] for r in out]):+.3f},"
          f"  mean corr(iota, log|v|) = {np.mean([r['corrI'] for r in out]):+.3f}")
    print(f"  I1 floor (iota >= 0) held on every candidate:"
          f" {all(r['iota_min'] >= -1e-6 for r in out)}")
