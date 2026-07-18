"""Live-pair count for the E-lemma atom (s_census_pricing §10–§11 cut).

At toy n=16,m=8,a=10,s0=4 on fiber words r=f(x^4):
  mixed survivors need agr^(2)=3 and S=4 exactly (2*3+4=10).
  deg q1 <= 3 with 3 roots on mu_8 => q1 = λ·π_E, λ≠0.
  q0 deg<=3: 3 conditions on E-points + 4 signed S-conditions on Σ
  => 7 constraints on 5 unknowns (q0 coeffs + λ) => excess 2.

PREDICTIONS (before run, 2026-07-18):
  P1: Every mixed S>=4 member at a=10 has agr^(2)==3 and S==4
      (atom rigidity; already suggested by S-hist).
  P2: Config count N_cfg = C(8,3)*C(5,4)*2^4 = 4480.
      Heuristic E[T] ≈ N_cfg / p^2  (2 excess linear constraints).
      p=97: ≈0.476; p=193: ≈0.120. Empirics were 0.70 / 0.60 —
      order-of-magnitude at p=97; p=193 may need bias (not all
      configs full rank / not all excess independent).
  P3: Direct solve: for random f, fraction of (E,Σ,ε) that yield a
      consistent (q0,λ) with q1=λπ_E, and count distinct pairs —
      should reproduce E[T] within sampling error (FACT-C match).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations, product
from math import comb

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import (  # noqa: E402
    e_lemma_s0,
    lam_mixed_S,
    m0_m1,
    sample_fiber,
)
from verify_rung32 import build_domain  # noqa: E402

N = 16
M = 8
H = 8  # |mu_{n/2}|
AGR2 = 3
S0 = 4
A = 10


def eval_poly(c, y, p):
    v = 0
    for cf in reversed(c):
        v = (v * y + int(cf)) % p
    return v


def vanish_poly(roots, p):
    """Monic poly with given roots; coeffs low-to-high."""
    c = [1]
    for r in roots:
        nc = [0] * (len(c) + 1)
        for i, a in enumerate(c):
            nc[i] = (nc[i] + a * ((-r) % p)) % p
            nc[i + 1] = (nc[i + 1] + a) % p
        c = nc
    return c


def tonelli(n, p):
    if n % p == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m = s
    c = pow(z, q, p)
    r = pow(n, (q + 1) // 2, p)
    t = pow(n, q, p)
    while t != 1:
        i = 1
        t2 = (t * t) % p
        while t2 != 1:
            t2 = (t2 * t2) % p
            i += 1
            if i == m:
                return None
        b = pow(c, 1 << (m - i - 1), p)
        r = (r * b) % p
        c = (b * b) % p
        t = (t * c) % p
        m = i
    return r


def re_from_r(r, D, p):
    inv2 = pow(2, p - 2, p)
    idx = {x: i for i, x in enumerate(D)}
    re = {}
    for x in D:
        y = x * x % p
        xm = (p - x) % p
        re[y] = (int(r[idx[x]]) + int(r[idx[xm]])) * inv2 % p
    return re


def solve_atom_config(E, Sigma, signs, re, p):
    """Solve for q0 (4 coeffs) and λ given E, Σ, signs.
    Returns (q0, q1, free) or None if inconsistent / λ=0.
    """
    piE = vanish_poly(E, p)
    rows = []
    rhs = []
    for e in E:
        rows.append([pow(e, j, p) for j in range(4)] + [0])
        rhs.append(re[e] % p)
    for sig, eps in zip(Sigma, signs):
        s = tonelli(sig, p)
        if s is None:
            return None
        pi = eval_poly(piE, sig, p)
        # q0(σ) - eps·s·λ·π(σ) = re(σ)
        rows.append([pow(sig, j, p) for j in range(4)] + [(-eps * s * pi) % p])
        rhs.append(re[sig] % p)
    A = [rows[i][:] + [rhs[i]] for i in range(7)]
    nunk = 5
    rank = 0
    pivots = [-1] * nunk
    for col in range(nunk):
        piv = next((r for r in range(rank, 7) if A[r][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        A[rank] = [(v * inv) % p for v in A[rank]]
        for r in range(7):
            if r != rank and A[r][col] % p:
                f = A[r][col]
                A[r] = [(A[r][j] - f * A[rank][j]) % p for j in range(nunk + 1)]
        pivots[col] = rank
        rank += 1
    for r in range(rank, 7):
        if A[r][nunk] % p:
            return None
    if pivots[4] < 0:
        return None  # λ free — discard
    x = [0] * nunk
    free = any(pivots[col] < 0 for col in range(nunk))
    for col in range(nunk - 1, -1, -1):
        pr = pivots[col]
        if pr < 0:
            continue
        x[col] = A[pr][nunk]
        for j in range(col + 1, nunk):
            x[col] = (x[col] - A[pr][j] * x[j]) % p
    lam = x[4]
    if lam % p == 0:
        return None
    q0 = x[:4]
    q1 = [(lam * cf) % p for cf in piE]
    while len(q1) < 4:
        q1.append(0)
    q1 = q1[:4]
    return q0, q1, free


def verify_member(q0, q1, re, Dh, p, a=A):
    agr2 = Sc = 0
    for y in Dh:
        q0y = eval_poly(q0, y, p)
        q1y = eval_poly(q1, y, p)
        if q1y == 0:
            agr2 += 1 if q0y == re[y] % p else 0
        else:
            if ((re[y] - q0y) ** 2 - y * q1y * q1y) % p == 0:
                Sc += 1
    return agr2, Sc, 2 * agr2 + Sc >= a and Sc >= S0


def live_pairs_for_re(re, Dh, p):
    pairs = set()
    n_ok = n_free = 0
    atom_ok = True
    for E in combinations(Dh, AGR2):
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            for signs in product((-1, 1), repeat=S0):
                out = solve_atom_config(E, Sigma, signs, re, p)
                if out is None:
                    continue
                q0, q1, free = out
                if free:
                    n_free += 1
                agr2, Sc, ok = verify_member(q0, q1, re, Dh, p)
                if ok:
                    n_ok += 1
                    pairs.add((tuple(q0), tuple(q1)))
                    if agr2 != AGR2 or Sc != S0:
                        atom_ok = False
    return pairs, n_ok, n_free, atom_ok


def run(p=97, n_f=40, seed=11):
    n_cfg = comb(H, AGR2) * comb(H - AGR2, S0) * (2 ** S0)
    heur = n_cfg / (p ** 2)
    s0 = e_lemma_s0(A, M)
    print(
        f"live-pair: p={p} m0m1={m0_m1(M)} s0={s0} N_cfg={n_cfg} "
        f"heur N_cfg/p^2={heur:.4f} n_f={n_f} seed={seed}",
        flush=True,
    )
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    assert len(Dh) == H

    Ts_solve, Ts_list, Ts_free = [], [], []
    atom_rigid = True
    t0 = time.time()
    for fi in range(n_f):
        r, _ = sample_fiber(D, p, rng)
        re = re_from_r(r, D, p)
        pairs, n_ok, n_free, atom_ok = live_pairs_for_re(re, Dh, p)
        if not atom_ok:
            atom_rigid = False
        Ss = lam_mixed_S(r, D, p, M, A)
        T_list = sum(1 for s in Ss if s >= s0)
        Ts_solve.append(len(pairs))
        Ts_list.append(T_list)
        Ts_free.append(n_free)
        if (fi + 1) % 10 == 0 or fi == 0:
            print(
                f"  f={fi+1}/{n_f} |pairs|={len(pairs)} T_list={T_list} "
                f"ok_cfgs={n_ok} free={n_free} "
                f"mean_solve={np.mean(Ts_solve):.3f} mean_list={np.mean(Ts_list):.3f} "
                f"[{time.time()-t0:.0f}s]",
                flush=True,
            )
    Ts = np.array(Ts_solve, dtype=float)
    Tl = np.array(Ts_list, dtype=float)
    match = bool(np.array_equal(Ts, Tl))
    print(
        f"RESULT live-pair p={p}: E[T_solve]={Ts.mean():.4f} "
        f"E[T_list]={Tl.mean():.4f} match={match} "
        f"E[T^2]={((Ts**2).mean()):.4f} frac0={(Ts==0).mean():.3f} "
        f"max={int(Ts.max())} heur={heur:.4f} "
        f"atom_rigid={atom_rigid} mean_free={np.mean(Ts_free):.1f} "
        f"[{time.time()-t0:.0f}s]",
        flush=True,
    )
    return Ts, Tl


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    nf = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    run(p=p, n_f=nf)
