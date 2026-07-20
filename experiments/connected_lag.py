#!/usr/bin/env python3
"""
connected_lag.py -- Wick + connected decomposition of the 6-point class correlator.

S_k(t,u) = sum_{a in Fp^x} rho^k(a) e_p(t a + u a^2).
2-point:  C(j,j') = (1/p^2) sum_{t,u} S_j conj(S_j') = (p-1) delta_{j,j'}   [exact, diagonal]
6-point:  F(K;K') = (1/p^2) sum_{t,u} prod S_{k_i} conj(prod S_{k'_i}).
Wick_6(K;K') = (p-1)^3 * sum_{sigma in S_3} prod_i delta_{k_i, k'_sigma(i)}  (paired only).
F_conn := F - Wick_6 (for non-paired configs Wick_6=0, so F_conn = F = the connected part).

Measures, at critical primes (class lattice = mu_n twist classes k in nZ, d classes):
  (1) C(j,j') diagonal check;
  (2) Wick closed forms:  SIGNED_3^Wick = 42 s^3,  + kappa4*kappa2 = -135 s^2  (diagonal poly);
  (3) |F| weight (log_p|F|) for PAIRED vs NON-PAIRED configs -> the weight-6 vs weight-5 gap.
"""
import numpy as np
from sympy import primitive_root, isprime
from itertools import product, permutations
from collections import Counter


def Sgrids(p, n):
    d = (p - 1) // n
    g = int(primitive_root(p)); zeta = np.exp(2j * np.pi / (p - 1))
    dlog = np.zeros(p, dtype=np.int64); x = 1
    for e in range(p - 1):
        dlog[x] = e; x = x * g % p
    a = np.arange(1, p); ea = dlog[a]; asq = a * a % p
    w = np.exp(2j * np.pi / p)
    classes = [n * m for m in range(d)]
    S = {}
    for k in classes:
        rho = zeta ** ((k * ea) % (p - 1))
        out = np.empty((p, p), dtype=np.complex128)
        for u in range(p):
            V = np.zeros(p, dtype=np.complex128)
            V[a] = rho * (w ** ((u * asq) % p))
            out[:, u] = np.fft.fft(V)
        S[k] = out.ravel()
    return S, classes, d


def run(p, n):
    S, classes, d = Sgrids(p, n)
    P2 = p * p
    # (1) 2-point diagonal
    err = 0.0
    for j in classes:
        for jp in classes:
            c = np.vdot(S[jp], S[j]) / P2      # (1/p^2) sum S_j conj(S_jp)
            target = (p - 1) if j == jp else 0
            err = max(err, abs(c - target))
    # 6-point via Gram matrix: G_mat[K] = prod S_{k_i}; F = G_mat @ G_mat^H / p^2
    trips = list(product(classes, repeat=3))
    M = len(trips)
    Gm = np.empty((M, P2), dtype=np.complex128)
    for i, K in enumerate(trips):
        Gm[i] = S[K[0]] * S[K[1]] * S[K[2]]
    Fmat = (Gm @ Gm.conj().T) / P2            # Fmat[i,j] = (1/p^2) sum G_Ki conj(G_Kj)
    R3 = Fmat.real.sum() / d**6
    pmask = np.zeros((M, M), dtype=bool)
    ctr = [Counter(K) for K in trips]
    for i in range(M):
        for j in range(M):
            pmask[i, j] = (ctr[i] == ctr[j])
    aA = np.abs(Fmat)
    # trivial class k=0 involved?
    trivmask = np.array([0 in K for K in trips])
    triv2 = trivmask[:, None] | trivmask[None, :]
    absF_paired = aA[pmask]; absF_nonpaired = aA[~pmask]
    wt_paired = np.log(absF_paired[absF_paired > 1]) / np.log(p)
    wt_nonpaired = np.log(absF_nonpaired[absF_nonpaired > 1]) / np.log(p)
    # nontrivial paired weight (exclude k=0 configs)
    ntp = aA[pmask & ~triv2]
    wt_ntpaired = np.log(ntp[ntp > 1]) / np.log(p) if (ntp > 1).any() else np.array([0.0])
    # connected = non-paired, nontrivial: signed sum vs abs sum, and triangle-vs-actual
    connmask = (~pmask) & (~triv2)
    conn = Fmat[connmask]
    conn_signed = conn.real.sum() / d**6
    conn_abs = np.abs(conn).sum() / d**6
    extra = dict(wt_ntpaired=wt_ntpaired, conn_signed=conn_signed, conn_abs=conn_abs,
                 conn_cancel=abs(conn_signed) / conn_abs if conn_abs else 0,
                 tri_nonpaired=aA[~pmask].sum() / d**6)
    s = n
    D3 = 6*s**3 - 9*s**2 + 4*s
    out = dict(p=p, n=n, d=d, twopt_err=err, R3=R3, exc=R3 - D3,
               wp=wt_paired, wn=wt_nonpaired,
               aP=absF_paired, aN=absF_nonpaired, s=s)
    out.update(extra)
    return out


def main():
    for (p, n) in [(97, 16), (193, 16), (257, 16), (241, 16)]:
        if (p - 1) % n or not isprime(p):
            continue
        r = run(p, n)
        s = r['s']
        print(f"=== p={p} n={n} d={r['d']} ===")
        print(f"  2-point diag err={r['twopt_err']:.1e}  R3={r['R3']:.0f} exc={r['exc']:.1f} "
              f"(exc/s^3={r['exc']/s**3:.3f})")
        print(f"  |F| PAIRED    : max={r['aP'].max():.0f} weight[max]={np.log(r['aP'].max())/np.log(p):.2f} "
              f" (~p^3={p**3:.0f})")
        if len(r['aN']):
            aN = r['aN']; big = aN[aN > 1]
            print(f"  |F| NONPAIRED : max={aN.max():.0f} weight[max]={np.log(max(aN.max(),1))/np.log(p):.2f} "
                  f" mean(nonzero)={big.mean() if len(big) else 0:.0f}  (~p^2.5={p**2.5:.0f}, p^2={p**2:.0f})")
            print(f"                  weight histogram (nonpaired, |F|>1): "
                  f"median={np.median(r['wn']):.2f} max={r['wn'].max():.2f}")
        print(f"  nontrivial PAIRED weight: median={np.median(r['wt_ntpaired']):.2f} "
              f"max={r['wt_ntpaired'].max():.2f}  (p^3 => weight 3)")
        print(f"  CONNECTED (nonpaired,nontriv): signed_sum={r['conn_signed']:.1f} "
              f"abs_sum={r['conn_abs']:.1f} cancel_ratio={r['conn_cancel']:.3f}")
        print(f"  triangle-on-nonpaired={r['tri_nonpaired']:.1f}  vs |exc|={abs(r['exc']):.1f} "
              f"(triangle/exc={r['tri_nonpaired']/max(abs(r['exc']),1):.1f}, ~d={r['d']})")
        # Wick closed-form check for the signed rung diagonal
        wick = 42*s**3; k4 = -135*s**2
        print(f"  Wick closed form: SIGNED3^Wick=42s^3={wick}, +k4k2=-135s^2={k4}, "
              f"diag poly 42s^3-135s^2+124s={42*s**3-135*s**2+124*s}")


if __name__ == "__main__":
    main()
