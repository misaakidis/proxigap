#!/usr/bin/env python3
r"""(A1★″) mid-j energy: Var(r_j∗r_j)=(1/p²)Σ_{v≠0}|B(v,j)|⁴.

For critical j≈m/2 on Γ=μ_N:
  E4_nt = Σ_{v≠0}|B(v,j)|⁴
  Var_jj = E4_nt / p²

Majorants tested:
  (H1) E4_nt ≤ (max|B|²) · Σ_{v≠0}|B|²
       ⇒ Var ≤ (max|B|² / p²) · (p Σ r² − c²)
  (H2) measured: need Var_mid ≤ budget = 0.75·C/(m+1)  (enough alone for Q_M3≤0.75
       if other j ignored — optimistic). More honestly:
       need Var_mid ≤ share_factor · budget with share~0.35 from data,
       OR full Σ_j Var ≤ budget.

Also reports:
  flatness F_r = Var(r_j)/(c_j/p)  (1D Fano of j-subset sums)
  Weil-ish L = max|B|/√(c_j p)
  required L_* so that H1 meets budget (if Σ|B|² known)

Newton hint: B(v,j)=e_j(ψ(vΓ)) with power sums P_k=Σ_{s∈Γ}ψ(k v s)=S(kv),
|S(w)|≪√p (w≠0). Crude |e_j|≪_N p^{j/2} is useless; mean-square is the point.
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
    for S in itertools.combinations(range(len(Gamma)), k):
        r[int(Gamma[list(S)].sum() % p)] += 1.0
    return r


def S_Gamma(Gamma: np.ndarray, p: int) -> np.ndarray:
    """S(w)=Σ_{s∈Γ} ψ(w s), via FFT of indicator."""
    ind = np.zeros(p, dtype=np.float64)
    ind[Gamma] = 1.0
    return np.fft.fft(ind)


def analyze(p: int, n: int, m: int):
    N = n // 2
    Gamma = mu_n(p, N)
    C = math.comb(n, m)
    j = m // 2
    ell = m - j  # j or j+1
    c_j = math.comb(N, j)
    c_ell = math.comb(N, ell)

    r_j = subset_sum_hist(Gamma, j, p)
    r_ell = subset_sum_hist(Gamma, ell, p) if ell != j else r_j
    B_j = np.fft.fft(r_j)
    B_ell = np.fft.fft(r_ell) if ell != j else B_j

    # mixed / equal energy
    prod = (np.abs(B_j) ** 2) * (np.abs(B_ell) ** 2)
    E_nt = float(prod[1:].sum())
    Var_mixed = E_nt / (p * p)

    # also pure j=j if ell!=j for comparison
    if ell != j:
        E4_j = float((np.abs(B_j[1:]) ** 4).sum())
        Var_jj = E4_j / (p * p)
    else:
        E4_j = E_nt
        Var_jj = Var_mixed

    sum_B2_j = float((np.abs(B_j[1:]) ** 2).sum())  # = p Σr² - c²
    maxB_j = float(np.abs(B_j[1:]).max())
    L_j = maxB_j / math.sqrt(c_j * p) if c_j else float("nan")

    # H1 majorant for equal case; for mixed use max(|Bj|²,|Bell|²) style
    # E_nt ≤ max(|Bj|²) · Σ |Bell|² ·? better: ≤ √(Σ|Bj|⁴ Σ|Bell|⁴) Holder
    # Simple H1 for j=ell: E4 ≤ max|B|² · Σ|B|²
    H1_E = (maxB_j ** 2) * sum_B2_j
    H1_Var = H1_E / (p * p)

    # flatness of r_j
    lam = c_j / p
    F_r = float(r_j.var()) / lam if lam else float("nan")

    # S(w) bound reality
    S = S_Gamma(Gamma, p)
    maxS = float(np.abs(S[1:]).max())
    maxS_over_sqrtp = maxS / math.sqrt(p)

    budget = 0.75 * C / (m + 1)  # full Σ_j Var budget for Q_M3≤0.75
    # mid share ~0.35 optimistic single-term budget
    mid_budget = 0.40 * budget

    dens = (C / (p * p)) / (2 * math.log(p))

    # Required max|B| for H1 to meet mid_budget: maxB² · sumB2 / p² ≤ mid_budget
    # maxB ≤ p · sqrt(mid_budget / sumB2)
    if sum_B2_j > 0:
        maxB_need = p * math.sqrt(mid_budget / sum_B2_j)
        L_need = maxB_need / math.sqrt(c_j * p)
    else:
        maxB_need = float("nan")
        L_need = float("nan")

    return dict(
        p=p, n=n, m=m, N=N, j=j, ell=ell, C=C, dens=dens,
        c_j=c_j, Var_mixed=Var_mixed, Var_jj=Var_jj,
        E_nt=E_nt, maxB_j=maxB_j, L_j=L_j, F_r=F_r,
        H1_Var=H1_Var, sum_B2_j=sum_B2_j,
        maxS_over_sqrtp=maxS_over_sqrtp,
        budget=budget, mid_budget=mid_budget,
        H1_ok_mid=H1_Var <= mid_budget,
        true_ok_mid=Var_mixed <= mid_budget,
        true_ok_full=Var_mixed <= budget,  # if only mid term (optimistic)
        L_need=L_need,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 100)
    print("(A1★″) mid-j |B|⁴ energy and H1 majorant")
    print("=" * 100)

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

    print(f"{'tag':7s} {'cell':14s} {'j':2s} {'Var':8s} {'H1Var':8s} {'L_j':5s} "
          f"{'Lneed':5s} {'F_r':6s} {'|S|/√p':6s} {'mid?':4s}")

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"# {tag} ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = analyze(p, n, m)
        rows.append((tag, r))
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['j']:2d} {r['Var_mixed']:8.1e} "
              f"{r['H1_Var']:8.1e} {r['L_j']:5.2f} {r['L_need']:5.2f} "
              f"{r['F_r']:6.1f} {r['maxS_over_sqrtp']:6.2f} "
              f"{'Y' if r['true_ok_mid'] else 'N':4s}  [{time.time()-t1:.1f}s]")

    print("\nNOTES")
    print("  Var = Var(r_j∗r_ell), j=⌊m/2⌋, ell=m−j")
    print("  H1Var = (max|B_j|² · Σ|B_j|²)/p²  (equal-j style; indicative if ell≈j)")
    print("  L_j = max|B|/√(c_j p); Lneed = L so H1 meets 40% of full Q_M3≤0.75 budget")
    print("  F_r = Var(r_j)/(c_j/p); |S|/√p = max|Σ_{s∈Γ}ψ(ws)|/√p")
    print("  mid? = Var ≤ 0.4 · (0.75 C/(m+1))")

    print("\nVERDICT")
    for tag, r in rows:
        gap = r["H1_Var"] / r["Var_mixed"] if r["Var_mixed"] else float("nan")
        print(f"  {tag:7s} ({r['n']},{r['m']},{r['p']}): Var={r['Var_mixed']:.2e} "
              f"H1/true={gap:.1f} L={r['L_j']:.2f} needL≲{r['L_need']:.2f} "
              f"F_r={r['F_r']:.1f} midOK={r['true_ok_mid']}")

    print(f"\nDone in {time.time()-t0:.1f}s")
