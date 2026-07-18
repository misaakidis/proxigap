"""Exact lift live rate (p-1)/p² per N1_4 config (s_census_pricing §29).

PREDICTIONS (before run, 2026-07-18):
  P1: Every N1_4 config has rank(C)=1 on 8 fiber cells.
  P2: On H={<a,f>=0}, λ=<ℓ,f> homogeneous with ℓ not parallel to a.
  P3: Live rate = (p-1)/p²; E[T]=6528(p-1)/p²; E[I_b]=(p-1)/p².
  P4: Same at p∈{673,769}.

Claim: [FACT-C] for linear structure; [DERIV] rate formula.
"""
from __future__ import annotations

import sys
import time
from collections import Counter

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f_lift32 import N1_4, build_n14_dictionary  # noqa: E402
from verify_live_pair_lift32 import N, NUNK, cell_of, matrix_rank  # noqa: E402
from verify_live_pair_lift32_rate import left_null, solve_x  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def fiber_condition(rows, E, Sigma, cells, p):
    pts = list(E) + list(Sigma)
    B = [[1 if cell_of(pt, p) == c else 0 for c in cells] for pt in pts]
    U, rA = left_null(rows, p)
    C = [
        [
            sum(U[k][i] * B[i][j] for i in range(len(pts))) % p
            for j in range(len(cells))
        ]
        for k in range(len(U))
    ]
    rC = matrix_rank([r[:] for r in C], p, ncols=len(cells))
    if rC != 1:
        return None
    a = next(r for r in C if any(x % p for x in r))
    j = next(i for i in range(len(cells)) if a[i] % p)
    invj = pow(a[j], p - 2, p)
    others = [i for i in range(len(cells)) if i != j]
    return a, j, invj, others, pts


def fit_lambda_linear(rows, a, j, invj, others, cells, pts, p, rng, n_try=30):
    """Fit λ = c0 + sum c_k vals[k] on free coords; require c0=0."""
    nc = len(cells)
    nfree = nc - 1  # 7
    data = []
    for _ in range(n_try):
        vals = [int(rng.integers(0, p)) for _ in range(nfree)]
        f = [0] * nc
        for k, i in enumerate(others):
            f[i] = vals[k]
        f[j] = (-sum(a[i] * f[i] for i in range(nc)) * invj) % p
        rhs = [f[cells.index(cell_of(y, p))] for y in pts]
        x = solve_x(rows, rhs, p)
        if x is None:
            return None
        data.append((vals, x[-1] % p))
    # Try a few random 8-point fits, then validate on all data.
    ncols = nfree + 1
    for _attempt in range(12):
        idxs = list(rng.choice(len(data), size=ncols, replace=False))
        M = [[1] + list(data[i][0]) for i in idxs]
        b = [data[i][1] for i in idxs]
        A = [M[r][:] + [b[r]] for r in range(ncols)]
        rank = 0
        pivots = [-1] * ncols
        good = True
        for col in range(ncols):
            piv = next((r for r in range(rank, ncols) if A[r][col] % p), None)
            if piv is None:
                good = False
                break
            A[rank], A[piv] = A[piv], A[rank]
            inv = pow(A[rank][col], p - 2, p)
            A[rank] = [(v * inv) % p for v in A[rank]]
            for r in range(ncols):
                if r != rank and A[r][col] % p:
                    ff = A[r][col]
                    A[r] = [
                        (A[r][t] - ff * A[rank][t]) % p for t in range(ncols + 1)
                    ]
            pivots[col] = rank
            rank += 1
        if not good:
            continue
        c = [0] * ncols
        for col in range(ncols - 1, -1, -1):
            pr = pivots[col]
            c[col] = A[pr][ncols]
            for jj in range(col + 1, ncols):
                c[col] = (c[col] - A[pr][jj] * c[jj]) % p
        bad = sum(
            1
            for vals, lam in data
            if (c[0] + sum(c[k + 1] * vals[k] for k in range(nfree))) % p
            != lam % p
        )
        if bad == 0:
            return c
    return None


def ell_independent(a, j, invj, others, c, p):
    """Rebuild ℓ in F_p^{nc} from free-coord coeffs; check not ∥ a."""
    nc = len(a)
    # λ = c0 + sum_k c_{k+1} f[others[k]], with f[j] determined by a.
    # Homogeneous part: λ = sum_i ℓ_i f[i] on H.
    # On H: f[j] = -invj * sum_{i≠j} a[i] f[i]
    # λ = c0 + sum_k c_{k+1} f[others[k]]
    #    = c0 + sum_k c_{k+1} f[others[k]]  (no explicit f[j])
    # For this to be <ℓ,f> on all of H, extend:
    # ℓ[others[k]] = c[k+1], ℓ[j] = 0, and check consistency with
    # substituting f[j] — actually λ doesn't depend on expressing f[j],
    # so ℓ is supported on others. Independence: ℓ not parallel to a
    # means the restriction of ℓ to H is nontrivial, i.e. c[1:] not all 0
    # after accounting for... On H, <a,f>=0. <ℓ,f> with ℓ[j]=0, ℓ[others]=c[1:]
    # is zero for all f in H iff c[1:]=0 (since others free).
    if c[0] % p != 0:
        return False
    return any(c[k + 1] % p for k in range(len(others)))


def run(p: int, seed: int = 0, max_cfg: int | None = None) -> bool:
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    rng = np.random.default_rng(seed)
    t0 = time.time()
    print(f"building N1_4 p={p}...", flush=True)
    cfgs = build_n14_dictionary(p)
    assert len(cfgs) == N1_4
    if max_cfg is not None:
        cfgs = cfgs[:max_cfg]
    ok = fail = 0
    reasons = Counter()
    for E, Sigma, signs, rows in cfgs:
        fc = fiber_condition(rows, E, Sigma, cells, p)
        if fc is None:
            fail += 1
            reasons["rankC"] += 1
            continue
        a, j, invj, others, pts = fc
        c = fit_lambda_linear(rows, a, j, invj, others, cells, pts, p, rng)
        if c is None:
            fail += 1
            reasons["fit"] += 1
            continue
        if not ell_independent(a, j, invj, others, c, p):
            fail += 1
            reasons["dep_or_c0"] += 1
            continue
        ok += 1
        if (ok + fail) % 500 == 0:
            print(
                f"  ... {ok+fail}/{len(cfgs)} ok={ok} fail={fail}",
                flush=True,
            )
    n = ok + fail
    print(
        f"RESULT rate-exact p={p}: checked={n} ok={ok} fail={fail} "
        f"reasons={dict(reasons)} rate_formula=(p-1)/p^2 "
        f"E[T]_exact={N1_4 * (p - 1) / (p * p):.4f} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return fail == 0 and ok == n


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [673, 769]
    all_ok = True
    for p in primes:
        assert (p - 1) % 32 == 0
        all_ok &= run(p)
    print(f"ALL_OK={all_ok}")
    print("DONE")
