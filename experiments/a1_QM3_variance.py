#!/usr/bin/env python3
r"""(A1★″) Parseval form: Q_M3 = ((m+1)/C) Σ_j Var(ρ_{j,m−j}).

ρ_{j,ℓ} = r_j ∗ r_ℓ where r_k(t)=#{S⊂Γ:|S|=k, ΣS=t}, Γ=μ_{n/2}.
Null cancels: Σ_u ρ² − (c_j c_ℓ)²/p = p Var(ρ).

Checks identity vs Fourier Q_M3 from a1_B_convolution, reports per-j
variance share, and tests crude majorants:
  Var(ρ) ≤ (max ρ)·(c_j c_ℓ)/p * something...
  Var(ρ) ≤ ||ρ||_2^2 related to additive energy.
"""
from __future__ import annotations

import itertools
import math
import sys
import time

import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primitive_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def mu_n(p: int, n: int) -> np.ndarray:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def subset_sum_hist(Gamma: np.ndarray, k: int, p: int) -> np.ndarray:
    r = np.zeros(p, dtype=np.float64)
    if k < 0 or k > len(Gamma):
        return r
    for S in itertools.combinations(range(len(Gamma)), k):
        r[int(Gamma[list(S)].sum() % p)] += 1.0
    return r


def analyze(p: int, n: int, m: int):
    assert n % 2 == 0
    N = n // 2
    Gamma = mu_n(p, N)
    C = math.comb(n, m)
    assert C == sum(math.comb(N, j) * math.comb(N, m - j) for j in range(m + 1))

    # precompute r_k for k=0..m (and up to N if needed)
    r = {}
    for k in range(0, min(m, N) + 1):
        r[k] = subset_sum_hist(Gamma, k, p)
    # also need m-j up to m
    for k in range(0, m + 1):
        if k not in r and k <= N:
            r[k] = subset_sum_hist(Gamma, k, p)
        elif k not in r:
            r[k] = np.zeros(p, dtype=np.float64)

    # Fourier Q_M3 for cross-check
    B = {k: np.fft.fft(r[k]) for k in range(m + 1)}
    cauchy = np.zeros(p)
    for j in range(m + 1):
        cauchy += (np.abs(B[j]) ** 2) * (np.abs(B[m - j]) ** 2)
    cauchy *= (m + 1)
    Q_M3_fft = float(cauchy[1:].sum()) / (C * p * p)

    # Variance form
    per_j = []
    var_sum = 0.0
    for j in range(m + 1):
        ell = m - j
        cj, cl = math.comb(N, j) if j <= N else 0, math.comb(N, ell) if ell <= N else 0
        if cj == 0 or cl == 0:
            per_j.append(dict(j=j, var=0.0, mass=0.0, share=0.0, max_rho=0.0))
            continue
        rho = np.fft.ifft(B[j] * B[ell]).real  # convolution r_j * r_ell
        # numerical cleanup
        rho = np.clip(rho, 0, None)
        # fix total mass
        mass = float(rho.sum())
        # should be cj*cl
        var = float(rho.var())  # population over p bins
        # check Exs = p*var = Σρ² - (cj cl)²/p
        sum_sq = float((rho ** 2).sum())
        exs = sum_sq - (cj * cl) ** 2 / p
        var_from_exs = exs / p
        per_j.append(dict(
            j=j, var=var, var_exs=var_from_exs, mass=mass, cjcl=cj * cl,
            max_rho=float(rho.max()),
            exs=exs,
        ))
        var_sum += var

    Q_M3_var = (m + 1) / C * var_sum
    # renormalize shares
    for row in per_j:
        row["share"] = row["var"] / var_sum if var_sum else 0.0

    # True Q for reference
    H = mu_n(p, n)
    H2 = (H * H) % p
    hist = np.zeros(p, dtype=np.float64)
    for S in itertools.combinations(range(n), m):
        hist[int(H2[list(S)].sum() % p)] += 1.0
    Q = float(hist.var()) / C
    dens = (C / (p * p)) / (2 * math.log(p))

    # Dominant j's
    top = sorted(per_j, key=lambda d: -d["var"])[:5]

    return dict(
        p=p, n=n, m=m, N=N, C=C, dens=dens, Q=Q,
        Q_M3_fft=Q_M3_fft, Q_M3_var=Q_M3_var,
        id_err=abs(Q_M3_fft - Q_M3_var),
        var_sum=var_sum, top=top, per_j=per_j,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 96)
    print("(A1★″) Q_M3 = ((m+1)/C) Σ_j Var(r_j ∗ r_{m−j})")
    print("=" * 96)

    CELLS = [
        ("EDGE", 16, 8, 17),
        ("LIQUID", 20, 10, 41),
        ("EDGE", 20, 10, 61),
        ("LIQUID", 24, 12, 73),
        ("FALSE", 24, 12, 193),
        ("LIQUID", 32, 8, 193),
        ("LIQ⋆", 32, 8, 97),
        ("FALSE", 32, 8, 353),
        ("LIQUID", 32, 8, 257),
    ]

    print(f"{'tag':7s} {'cell':14s} {'Q':6s} {'Q_M3':6s} {'err':8s} "
          f"{'top j shares (j:share)'}")

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"# {tag} ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = analyze(p, n, m)
        rows.append((tag, r))
        tops = " ".join(f"{t['j']}:{t['share']:.2f}" for t in r["top"][:4])
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['Q']:6.3f} {r['Q_M3_var']:6.3f} "
              f"{r['id_err']:8.1e}  {tops}  [{time.time()-t1:.1f}s]")

    print("\nVERDICT")
    print("  Identity: Q_M3 = ((m+1)/C) Σ_j Var(ρ_{j,m−j}), ρ=r_j∗r_{m−j}.")
    print("  (A1★″) ⇔ Σ_j Var(ρ_{j,m−j}) ≤ C((1−δ)−M)/(m+1).")
    for tag, r in rows:
        need = r["C"] * 0.75 / (r["m"] + 1)
        ok = r["var_sum"] <= need
        print(f"  {tag:7s} ({r['n']},{r['m']},{r['p']}): varΣ={r['var_sum']:.3e} "
              f"need≤{need:.3e} for Q_M3≤0.75 → {'OK' if ok else 'FAIL'} "
              f"(Q_M3={r['Q_M3_var']:.3f})")

    print(f"\nDone in {time.time()-t0:.1f}s")
