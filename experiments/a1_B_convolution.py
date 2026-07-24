#!/usr/bin/env python3
r"""(A1★) A(0,v)=Σ_j B(v,j) B(v,m−j) and mean-square majorants.

B(v,k)=Σ_{|S|=k⊂Γ} ψ(v ΣS), Γ=μ_{n/2}. Then
  A(0,v)=[t^m]∏_{s∈Γ}(1+ψ(vs)t)² = Σ_{j=0}^m B(v,j) B(v,m−j).

Checks identity, then compares Q to majorants:
  (M0) trivial |A|≤C                 ⇒ Q≤(p−1)/p² · C   (useless when dense)
  (M1) |A|≤Σ_j b_j b_{m−j}, b_k=C(N,k) (p-free) ⇒ Q≤B_*^2/(C p)
  (M2) measured max_v |A|/√(Cp)       ⇒ Q≤L²
  (M3) Cauchy in j: |A|²≤(m+1) Σ_j |B(j)|²|B(m−j)|²
       averaged — check if mean of RHS/(C p²) closes (A1★)

Also records mean_v |B(v,k)|² vs C(N,k) (should be ~C(N,k) if flat).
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
    """r[t]=#{S⊂Γ:|S|=k, ΣS≡t}."""
    r = np.zeros(p, dtype=np.float64)
    for S in itertools.combinations(range(len(Gamma)), k):
        r[int(Gamma[list(S)].sum() % p)] += 1.0
    return r


def analyze(p: int, n: int, m: int):
    assert n % 2 == 0
    N = n // 2
    Gamma = mu_n(p, N)
    # B(v,k) via FFT of k-subset sum hist on Γ
    B = []  # list of length-N+1 arrays over v
    ck = []
    for k in range(0, N + 1):
        if k > m and k > N:  # unreachable
            break
        if k > N:
            break
        hist = subset_sum_hist(Gamma, k, p) if k <= N else np.zeros(p)
        # only need k<=m
        if k <= m:
            Bk = np.fft.fft(hist)  # B(v,k) = Σ_t hist(t) ψ(v t)
            B.append(Bk)
            ck.append(math.comb(N, k))
    # pad B to m+1
    while len(B) < m + 1:
        B.append(np.zeros(p, dtype=np.complex128))
        ck.append(0)

    # A from convolution Σ_j B(j)B(m-j)
    A_conv = np.zeros(p, dtype=np.complex128)
    for j in range(m + 1):
        A_conv += B[j] * B[m - j]

    # A from full n-set (squares) via m-subsets of μ_n
    H = mu_n(p, n)
    H2 = (H * H) % p
    r = np.zeros(p, dtype=np.float64)
    for S in itertools.combinations(range(n), m):
        r[int(H2[list(S)].sum() % p)] += 1.0
    A_fft = np.fft.fft(r)
    C = float(r.sum())
    assert abs(C - math.comb(n, m)) < 1e-6

    # identity at all v
    id_err = float(np.max(np.abs(A_conv - A_fft)))

    Q = float(r.var()) / C
    dens = (C / (p * p)) / (2 * math.log(p))
    magA = np.abs(A_fft)
    magA2_nt = magA[1:] ** 2
    L = float(magA[1:].max() / math.sqrt(C * p))
    rms = float(np.sqrt(magA2_nt.mean() / (C * p)))

    # Majorants
    # M1: p-free coefficient bound
    Bstar = sum(ck[j] * ck[m - j] for j in range(m + 1))
    Q_M1 = (Bstar ** 2) / (C * p)  # from |A|≤Bstar ⇒ Q≤Bstar²/(Cp)  [loose: uses max]

    # M2: measured L
    Q_M2 = L ** 2

    # M3: Cauchy average
    # |A|² ≤ (m+1) Σ_j |B(j)|²|B(m-j)|²
    cauchy_pt = np.zeros(p)
    for j in range(m + 1):
        cauchy_pt += (np.abs(B[j]) ** 2) * (np.abs(B[m - j]) ** 2)
    cauchy_pt *= (m + 1)
    # mean-square majorant for Q: (1/(C p²)) Σ_{v≠0} cauchy_pt[v]
    Q_M3 = float(cauchy_pt[1:].sum()) / (C * p * p)

    # How tight is Cauchy vs true |A|²
    true_sum = float(magA2_nt.sum())
    cauchy_sum = float(cauchy_pt[1:].sum())
    cauchy_ratio = cauchy_sum / true_sum if true_sum else float("nan")

    # B energy: mean_{v≠0} |B(v,k)|² / C(N,k) ≈ 1 if flat
    B_flat = {}
    for k in range(0, min(m, N) + 1):
        if ck[k] == 0:
            continue
        B_flat[k] = float(np.mean(np.abs(B[k][1:]) ** 2)) / ck[k]

    return dict(
        p=p, n=n, m=m, N=N, C=C, dens=dens, Q=Q, L=L, rms=rms,
        id_err=id_err, Bstar=Bstar, Q_M1=Q_M1, Q_M2=Q_M2, Q_M3=Q_M3,
        cauchy_ratio=cauchy_ratio, B_flat=B_flat,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 96)
    print("(A1★) B-convolution identity + mean-square majorants")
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

    print(f"{'tag':7s} {'cell':14s} {'Q':6s} {'Q_M3':7s} {'Q_M2':6s} {'cau/A':6s} "
          f"{'idε':8s} {'flatB':12s}")

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        # skip very slow: N=16,k up to 8 means C(16,8)=12870 per k — OK
        # N=12,k up to 12: C(12,6)=924 — OK
        print(f"# {tag} ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = analyze(p, n, m)
        rows.append((tag, r))
        flat = ",".join(f"{k}:{r['B_flat'][k]:.2f}" for k in sorted(r["B_flat"])[:4])
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['Q']:6.3f} {r['Q_M3']:7.2f} "
              f"{r['Q_M2']:6.2f} {r['cauchy_ratio']:6.1f} {r['id_err']:8.1e} "
              f"{flat}  [{time.time()-t1:.1f}s]")

    print("\nNOTES")
    print("  idε = max_v |Σ_j B(j)B(m−j) − A(0,v)|  (should be ~0)")
    print("  Q_M3 = Cauchy majorant of Q; Q_M2 = L² from measured max Weil")
    print("  cau/A = (Σ Cauchy_pt) / (Σ |A|²); ≫1 ⇒ Cauchy too loose for (A1★)")
    print("  flatB = mean_{v≠0}|B(v,k)|² / C(N,k) (~1 if equidistributed)")

    print("\nVERDICT")
    for tag, r in rows:
        closes = r["Q_M3"] <= 0.75  # rough Fano room
        print(f"  {tag:7s} ({r['n']},{r['m']},{r['p']}): Q={r['Q']:.3f} "
              f"Q_M3={r['Q_M3']:.2f} cau/A={r['cauchy_ratio']:.1f} "
              f"{'M3-ok' if closes else 'M3-loose'}")

    print(f"\nDone in {time.time()-t0:.1f}s")
