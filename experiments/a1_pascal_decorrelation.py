#!/usr/bin/env python3
r"""Pascal de-correlation for (♠′).

For Γ = Γ₀ ∪ {g}, g∉Γ₀:
  B_Γ(v,j) = B_Γ₀(v,j) + ψ(v g) B_Γ₀(v,j−1)     (P)

With A=B_Γ₀(j), C=B_Γ₀(j−1), w=ψ(vg):
  |B_Γ|² = |A|²+|C|² + 2 Re(A conj(w C))
  cos(v) = Re(A conj(w C)) / (|A||C|) ∈[-1,1]

Induction sketch: if max|cos|≤δ and K_Γ₀≤K on j and j−1, then
  |B_Γ|² ≤ K² (c′_j + c′_{j−1} + 2δ √(c′_j c′_{j−1}))
         = K² c_j · (1 + 2δ √(λ(1−λ)))   where λ=c′_{j−1}/c_j, c′=C(N−1,·)
so K_Γ ≤ K √(1 + 2δ √(λ(1−λ))). For δ=0: K stable; for δ→1: up to √2·K
on balanced λ=1/2.

This script, peeling the last point of μ_N (as an ordered geometric list):
  - verifies (P) under numpy FFT conventions
  - measures max|cos|, mean|cos|, p90|cos| at each j
  - compares liquid vs FALSE growth of K along the peel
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
    if k == 0:
        r[0] = 1.0
        return r
    for S in itertools.combinations(range(len(Gamma)), k):
        r[int(Gamma[list(S)].sum() % p)] += 1.0
    return r


def B_from_r(r: np.ndarray) -> np.ndarray:
    """B(v)=Σ_t r(t) ψ(v t), ψ=e^{2πi ·/p}. Real r ⇒ conj(fft)."""
    return np.conj(np.fft.fft(r))


def analyze_peel(p: int, N: int, j_max: int | None = None):
    """Peel last element of μ_N; report cos stats and K for j=1..j_max."""
    Gamma = mu_n(p, N)
    g = int(Gamma[-1])
    G0 = Gamma[:-1]
    if j_max is None:
        j_max = N // 2
    twopi = 2 * math.pi / p
    # phase w(v)=ψ(v g)
    vs = np.arange(p)
    w = np.exp(1j * twopi * ((vs * g) % p))

    out = []
    for j in range(1, j_max + 1):
        rN = subset_sum_hist(Gamma, j, p)
        rA = subset_sum_hist(G0, j, p)
        rC = subset_sum_hist(G0, j - 1, p)
        BN = B_from_r(rN)
        A = B_from_r(rA)
        C = B_from_r(rC)
        pred = A + w * C
        id_err = float(np.max(np.abs(BN - pred)))

        cN = math.comb(N, j)
        cA = math.comb(N - 1, j) if j <= N - 1 else 0
        cC = math.comb(N - 1, j - 1) if j - 1 <= N - 1 else 0

        # nontrivial v
        An, Cn, Bn = A[1:], C[1:], BN[1:]
        wn = w[1:]
        denom = np.abs(An) * np.abs(Cn)
        num = np.real(An * np.conj(wn * Cn))
        with np.errstate(divide="ignore", invalid="ignore"):
            cos = np.where(denom > 1e-12, num / denom, 0.0)
        abs_cos = np.abs(cos)
        K = float(np.max(np.abs(Bn)) / math.sqrt(cN))
        KA = float(np.max(np.abs(An)) / math.sqrt(cA)) if cA else float("nan")
        KC = float(np.max(np.abs(Cn)) / math.sqrt(cC)) if cC else float("nan")

        # growth factor vs orthogonal prediction
        # at the v achieving max |BN|
        vstar = int(np.argmax(np.abs(Bn))) + 1
        orth = math.sqrt(abs(A[vstar]) ** 2 + abs(C[vstar]) ** 2)
        aligned = abs(A[vstar]) + abs(C[vstar])
        actual = abs(BN[vstar])
        cos_star = float(cos[vstar - 1]) if denom[vstar - 1] > 1e-12 else float("nan")

        # inductive majorant from children K and max|cos|
        delta = float(abs_cos.max())
        if cN and cA and cC:
            lam = cC / cN  # cC + cA = cN
            maj = max(KA, KC) * math.sqrt(1 + 2 * delta * math.sqrt(max(lam * (1 - lam), 0)))
        else:
            maj = float("nan")

        out.append(dict(
            j=j, K=K, KA=KA, KC=KC,
            cos_max=float(abs_cos.max()),
            cos_mean=float(abs_cos.mean()),
            cos_p90=float(np.quantile(abs_cos, 0.90)),
            cos_star=cos_star,
            id_err=id_err,
            ratio_orth=actual / orth if orth > 1e-12 else float("nan"),
            ratio_align=actual / aligned if aligned > 1e-12 else float("nan"),
            maj=maj, delta=delta,
        ))
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 100)
    print("Pascal de-correlation: max|cos| along peel of μ_N")
    print("=" * 100)

    CELLS = [
        ("LIQUID", 24, 12, 73),
        ("FALSE", 24, 12, 193),
        ("LIQUID", 32, 8, 193),
        ("LIQ⋆", 32, 8, 97),
        ("FALSE", 32, 8, 353),
        ("LIQUID", 32, 8, 257),
        ("LIQUID", 20, 10, 41),
        ("EDGE", 20, 10, 61),
    ]

    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        N = n // 2
        jmid = m // 2
        print(f"\n# {tag} ({n},{m},{p}) N={N} mid j={jmid}", flush=True)
        t1 = time.time()
        rows = analyze_peel(p, N, j_max=N // 2)
        print(f"  {'j':2s} {'K':5s} {'KA':5s} {'KC':5s} {'|cos|max':8s} {'|cos|p90':8s} "
              f"{'cos*':6s} {'|B|/orth':8s} {'maj':5s} {'err':8s}")
        for r in rows:
            mark = " <-- mid" if r["j"] == jmid else ""
            print(f"  {r['j']:2d} {r['K']:5.2f} {r['KA']:5.2f} {r['KC']:5.2f} "
                  f"{r['cos_max']:8.3f} {r['cos_p90']:8.3f} {r['cos_star']:6.2f} "
                  f"{r['ratio_orth']:8.3f} {r['maj']:5.2f} {r['id_err']:8.1e}{mark}")
        mid = rows[jmid - 1]
        print(f"  [{time.time()-t1:.1f}s] mid: K={mid['K']:.2f} |cos|max={mid['cos_max']:.3f} "
              f"|cos|p90={mid['cos_p90']:.3f} |B|/orth={mid['ratio_orth']:.3f}")

    print("\nVERDICT")
    print("  Identity (P) should have err~0. |cos|max~1 always exists somewhere;")
    print("  look at |cos|p90 / cos at v* / |B|/orth: FALSE should show more alignment.")
    print("  Inductive maj = max(KA,KC)·√(1+2δ√(λ(1−λ))) with δ=|cos|max (worst-case; loose).")
    print(f"\nDone in {time.time()-t0:.1f}s")
