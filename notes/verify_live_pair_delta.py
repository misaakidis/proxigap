"""Live-pair p^{-δ} / rank / fiber-bias probe (s_census_pricing §12–§13 cut).

Toy atom: n=16, m=8, a=10, agr2=3, s0=4, N_cfg=4480.
Coefficient matrix of (E,Σ,ε) is f-independent (5 unknowns, 7 rows).
Excess δ_nom = 7-5 = 2. Heuristic E[T]≈N_cfg/p^2 underestimates (§11 P2).

PREDICTIONS (before run, 2026-07-18):
  P1: Most configs have coeff-matrix rank = 5 (full column rank).
  P2: For rank-5 configs, uniform random RHS on the 7 points has
      solve rate ≈ p^{-2}.
  P3: Fiber-structured re (re(y)=f(y^2), 4 cell values) has solve rate
      > p^{-2} on average — explains E[T] > N_cfg/p^2.
  P4: The bias is a fiber-codimension drop: a p-independent count N1 of
      configs impose only 1 condition on the 4-dim fiber subspace
      (rate p^{-1}), while N2 impose 2 (rate p^{-2}), so
      E[#cfgs] ≈ N1/p + N2/p^2.

Claim tags: [FACT-C] for enumerative match; analytic Weil error still OPEN.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations, product
from math import comb

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import sample_fiber  # noqa: E402
from verify_live_pair import (  # noqa: E402
    AGR2,
    H,
    S0,
    re_from_r,
    solve_atom_config,
    tonelli,
    vanish_poly,
)
from verify_rung32 import build_domain  # noqa: E402

N = 16


def coeff_matrix(E, Sigma, signs, p):
    """7×5 coefficient matrix (no RHS) for unknowns (q0_0..q0_3, λ)."""
    piE = vanish_poly(E, p)
    rows = []
    for e in E:
        rows.append([pow(e, j, p) for j in range(4)] + [0])
    for sig, eps in zip(Sigma, signs):
        s = tonelli(sig, p)
        if s is None:
            return None
        pi = 0
        for cf in reversed(piE):
            pi = (pi * sig + cf) % p
        rows.append([pow(sig, j, p) for j in range(4)] + [(-eps * s * pi) % p])
    return rows


def matrix_rank(rows, p, ncols=5):
    A = [r[:] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = next((r for r in range(rank, len(A)) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(len(A)):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(ncols)]
        rank += 1
    return rank


def consistent_with_rhs(rows, rhs, p, ncols=5):
    """Gaussian elim; return (ok, rank, free_λ_or_q)."""
    A = [rows[i][:] + [rhs[i]] for i in range(len(rows))]
    rank = 0
    pivots = [-1] * ncols
    for col in range(ncols):
        piv = next((r for r in range(rank, len(A)) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(len(A)):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(ncols + 1)]
        pivots[col] = rank
        rank += 1
    for r in range(rank, len(A)):
        if A[r][ncols] % p:
            return False, rank, False
    if pivots[4] < 0:
        return False, rank, True  # λ free — discard as in solve_atom_config
    free = any(pivots[col] < 0 for col in range(ncols))
    return True, rank, free


def all_configs(Dh, p):
    """Yield (E, Sigma, signs, rows) for configs with defined Tonelli roots."""
    for E in combinations(Dh, AGR2):
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            for signs in product((-1, 1), repeat=S0):
                rows = coeff_matrix(E, Sigma, signs, p)
                if rows is None:
                    continue
                yield E, Sigma, signs, rows


def rhs_from_re(E, Sigma, re):
    return [int(re[e]) for e in E] + [int(re[s]) for s in Sigma]


def run_rank_census(p=97):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    assert len(Dh) == H
    ranks = Counter()
    n_tonelli_fail = 0
    n_cfg = 0
    for E in combinations(Dh, AGR2):
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            for signs in product((-1, 1), repeat=S0):
                n_cfg += 1
                rows = coeff_matrix(E, Sigma, signs, p)
                if rows is None:
                    n_tonelli_fail += 1
                    continue
                ranks[matrix_rank(rows, p)] += 1
    return ranks, n_cfg, n_tonelli_fail


def run_uniform_rhs(p=97, n_cfg_sample=400, n_rhs=200, seed=0):
    """Solve rate for uniform random RHS, stratified by rank."""
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    configs = list(all_configs(Dh, p))
    if len(configs) > n_cfg_sample:
        idx = rng.choice(len(configs), size=n_cfg_sample, replace=False)
        configs = [configs[i] for i in idx]
    by_rank = {}
    for E, Sigma, signs, rows in configs:
        rk = matrix_rank(rows, p)
        ok = 0
        for _ in range(n_rhs):
            rhs = [int(rng.integers(0, p)) for _ in range(7)]
            good, _, _ = consistent_with_rhs(rows, rhs, p)
            if good:
                ok += 1
        by_rank.setdefault(rk, []).append(ok / n_rhs)
    return {rk: (float(np.mean(v)), len(v)) for rk, v in by_rank.items()}


def run_fiber_rhs(p=97, n_cfg_sample=400, n_f=200, seed=1):
    """Solve rate for fiber-structured re, stratified by rank."""
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    configs = list(all_configs(Dh, p))
    if len(configs) > n_cfg_sample:
        idx = rng.choice(len(configs), size=n_cfg_sample, replace=False)
        configs = [configs[i] for i in idx]
    # Pre-sample fiber re's
    res = []
    for _ in range(n_f):
        r, _ = sample_fiber(D, p, rng)
        res.append(re_from_r(r, D, p))
    by_rank = {}
    for E, Sigma, signs, rows in configs:
        rk = matrix_rank(rows, p)
        ok = 0
        for re in res:
            rhs = rhs_from_re(E, Sigma, re)
            good, _, _ = consistent_with_rhs(rows, rhs, p)
            if good:
                ok += 1
        by_rank.setdefault(rk, []).append(ok / n_f)
    return {rk: (float(np.mean(v)), len(v)) for rk, v in by_rank.items()}


def run_reconstruct_ET(p=97, n_f=40, seed=11, n_cfg_sample=None):
    """E[T] ≈ (#distinct live pairs) via solve, vs N_cfg * mean rate.

    Uses full config enum if n_cfg_sample is None (slow but exact match
    to verify_live_pair); else samples configs for rate only.
    """
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    n_cfg = comb(H, AGR2) * comb(H - AGR2, S0) * (2 ** S0)
    Ts = []
    t0 = time.time()
    for fi in range(n_f):
        r, _ = sample_fiber(D, p, rng)
        re = re_from_r(r, D, p)
        pairs = set()
        for E, Sigma, signs, rows in all_configs(Dh, p):
            out = solve_atom_config(E, Sigma, signs, re, p)
            if out is None:
                continue
            q0, q1, free = out
            if free:
                continue
            # accept; distinct pairs
            pairs.add((tuple(q0), tuple(q1)))
        Ts.append(len(pairs))
        if (fi + 1) % 10 == 0 or fi == 0:
            print(
                f"  reconstruct f={fi+1}/{n_f} |pairs|={len(pairs)} "
                f"mean={np.mean(Ts):.3f} [{time.time()-t0:.0f}s]",
                flush=True,
            )
    # mean fiber solve rate over all configs (one pass on last? better: average)
    # Recompute mean rate on same samples
    rate_sum = 0
    rate_n = 0
    rng2 = np.random.default_rng(seed)
    res = []
    for _ in range(n_f):
        r, _ = sample_fiber(D, p, rng2)
        res.append(re_from_r(r, D, p))
    configs = list(all_configs(Dh, p))
    if n_cfg_sample is not None and len(configs) > n_cfg_sample:
        idx = np.random.default_rng(2).choice(len(configs), size=n_cfg_sample, replace=False)
        configs = [configs[i] for i in idx]
    for E, Sigma, signs, rows in configs:
        ok = sum(
            1
            for re in res
            if consistent_with_rhs(rows, rhs_from_re(E, Sigma, re), p)[0]
        )
        rate_sum += ok / len(res)
        rate_n += 1
    mean_rate = rate_sum / rate_n
    return {
        "E_T": float(np.mean(Ts)),
        "N_cfg": n_cfg,
        "mean_rate": mean_rate,
        "N_cfg_times_rate": n_cfg * mean_rate,
        "heur_pinv2": n_cfg / (p**2),
        "delta_eff": float(-np.log(mean_rate) / np.log(p)) if mean_rate > 0 else None,
    }


def run_fiber_codim(p=97):
    """Codimension of consistency conditions on the 4-dim fiber RHS subspace.

    Fiber words have re(y)=f(y^2), so RHS lies in a 4-dimensional subspace
    of F_p^7 (one coordinate per μ_4-cell). For a rank-5 coefficient matrix,
    the number of independent conditions on the fiber coords is
    rank([rows|B]) - rank(rows), and the solve rate is ~ p^{-codim}.
    """
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({y * y % p for y in Dh})
    assert len(cells) == 4
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if (y * y % p) == c else 0 for y in Dh] for c in cells]
    codims = Counter()
    n_antip_S = 0
    for E, Sigma, signs, rows in all_configs(Dh, p):
        Sset = set(Sigma)
        if any((p - y) % p in Sset and y < (p - y) % p for y in Sigma):
            n_antip_S += 1
        pts = list(E) + list(Sigma)
        B7 = [[basis[j][idx[pt]] for j in range(4)] for pt in pts]
        aug = [rows[i][:] + B7[i][:] for i in range(7)]
        cd = matrix_rank(aug, p, ncols=9) - matrix_rank(rows, p, ncols=5)
        codims[cd] += 1
    n = sum(codims.values())
    mean = sum(codims[c] * (p ** (-c)) for c in codims) / n
    return codims, n, mean, n_antip_S


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    mode = sys.argv[2] if len(sys.argv) > 2 else "all"
    t0 = time.time()
    print(f"live-pair-delta p={p} mode={mode}", flush=True)

    if mode in ("all", "rank"):
        ranks, n_cfg, n_fail = run_rank_census(p)
        print(
            f"RESULT rank p={p}: N_cfg={n_cfg} tonelli_fail={n_fail} "
            f"rank_hist={dict(sorted(ranks.items()))} "
            f"frac_rank5={ranks[5]/max(sum(ranks.values()),1):.4f} "
            f"[{time.time()-t0:.0f}s]",
            flush=True,
        )

    if mode in ("all", "codim"):
        codims, n, mean, n_antip = run_fiber_codim(p)
        n1 = codims.get(1, 0)
        n2 = codims.get(2, 0)
        print(
            f"RESULT fiber_codim p={p}: hist={dict(sorted(codims.items()))} "
            f"N1={n1} N2={n2} mean_p^-cd={mean:.6g} "
            f"N1/p+N2/p^2={n1/p + n2/(p*p):.4f} "
            f"heur_p^-2={n/(p*p):.4f} "
            f"configs_with_antip_S={n_antip} "
            f"[{time.time()-t0:.0f}s]",
            flush=True,
        )

    if mode in ("all", "uniform"):
        uni = run_uniform_rhs(p)
        print(
            f"RESULT uniform_rhs p={p}: "
            + " ".join(
                f"rank{rk}:mean={mu:.6g}(n={n},p^-{7-rk}={p**(-(7-rk)):.6g})"
                for rk, (mu, n) in sorted(uni.items())
            )
            + f" [{time.time()-t0:.0f}s]",
            flush=True,
        )

    if mode in ("all", "fiber"):
        fib = run_fiber_rhs(p)
        print(
            f"RESULT fiber_rhs p={p}: "
            + " ".join(
                f"rank{rk}:mean={mu:.6g}(n={n},p^-2={p**(-2):.6g})"
                for rk, (mu, n) in sorted(fib.items())
            )
            + f" [{time.time()-t0:.0f}s]",
            flush=True,
        )

    if mode == "ET":
        et = run_reconstruct_ET(p, n_f=40, seed=11)
        print(
            f"RESULT ET p={p}: E[T]={et['E_T']:.4f} "
            f"N_cfg*rate={et['N_cfg_times_rate']:.4f} "
            f"mean_rate={et['mean_rate']:.6g} "
            f"heur={et['heur_pinv2']:.4f} "
            f"delta_eff={et['delta_eff']:.4f} "
            f"[{time.time()-t0:.0f}s]",
            flush=True,
        )


if __name__ == "__main__":
    main()
