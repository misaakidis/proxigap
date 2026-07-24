#!/usr/bin/env python3
r"""(P1) Newton majorant — uniform-P and refined — axis + full plane.

Newton–Girard majorant: from j|e_j| ≤ Σ_k |e_{j−k}| |π_k|,
define ê_0=1 and

    j ê_j = Σ_{k=1}^j ê_{j−k} |π_k|     (refined)
    j ê_j = P Σ_{i<j} ê_i                 (uniform P=max|π|)

⇒ ê_j = C(P+j−1, j) for uniform integer/real P (via Γ).

Plane:  A(u,v) = e_m({ψ(ua+va²): a∈μ_n}),  maj = ê_m.
Axis (even n): A=Σ_j e_j e_{m−j} on Γ=μ_{n/2},  maj = Σ ê_j ê_{m−j}
  = [t^m](Σ ê t^j)²; uniform ⇒ C(2P+m−1, m).

Also: genfcn bound [t^m] exp(Σ |π_k| t^k / k) (plane) /
  [t^m] exp(2 Σ |π_k| t^k / k) (axis convolution).
"""
from __future__ import annotations

import math
import sys
from math import comb, lgamma

import numpy as np


def prim_root(p: int) -> int:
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


def mu_n(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def binom_real(a: float, k: int) -> float:
    """C(a,k) = a(a-1)...(a-k+1)/k! via lgamma for a>0."""
    if k == 0:
        return 1.0
    if a <= 0:
        return float("inf")
    # C(a+k-1, k) for negative binomial uses a=P
    try:
        return math.exp(lgamma(a + 1) - lgamma(a - k + 1) - lgamma(k + 1))
    except ValueError:
        # fallback multiplicative
        r = 1.0
        for i in range(k):
            r *= (a - i) / (i + 1)
        return abs(r)


def negbin(P: float, j: int) -> float:
    """[t^j](1-t)^{-P} = C(P+j-1, j)."""
    if j == 0:
        return 1.0
    if P <= 0:
        return 0.0
    r = 1.0
    for i in range(j):
        r *= (P + i) / (i + 1)
    return r


def majorant_e(abs_pi: list[float], jmax: int) -> list[float]:
    """Refined Newton majorant ê_j from |π_1|..|π_{jmax}| (π_0 unused)."""
    e = [1.0]
    for j in range(1, jmax + 1):
        sm = sum(e[j - k] * abs_pi[k] for k in range(1, j + 1))
        e.append(sm / j)
    return e


def majorant_e_uniform(P: float, jmax: int) -> list[float]:
    return [negbin(P, j) for j in range(jmax + 1)]


def exp_gen_coeff(abs_pi: list[float], m: int, scale: float = 1.0) -> float:
    """[t^m] exp(scale * Σ_{k≥1} |π_k| t^k / k) via recurrence on egf/power."""
    # Let f = Σ (scale |π_k|/k) t^k; want [t^m] exp(f).
    # If E=exp(f)=Σ e_j t^j, then E' = E f' ⇒ n e_n = Σ_{k=1}^n k f_k e_{n-k}.
    f = [0.0] * (m + 1)
    for k in range(1, m + 1):
        if k < len(abs_pi):
            f[k] = scale * abs_pi[k] / k
    e = [1.0] + [0.0] * m
    for n in range(1, m + 1):
        sm = sum(k * f[k] * e[n - k] for k in range(1, n + 1))
        e[n] = sm / n
    return e[m]


def pi_axis(p: int, Gamma: list[int], v: int, kmax: int) -> list[float]:
    abs_pi = [0.0] * (kmax + 1)
    for k in range(1, kmax + 1):
        s = sum(np.exp(2j * np.pi * (((k * v) % p) * s % p) / p) for s in Gamma)
        abs_pi[k] = abs(s)
    return abs_pi


def pi_plane(p: int, H: list[int], H2: list[int], u: int, v: int, kmax: int) -> list[float]:
    abs_pi = [0.0] * (kmax + 1)
    for k in range(1, kmax + 1):
        s = 0j
        for a, a2 in zip(H, H2):
            s += np.exp(2j * np.pi * ((k * (u * a + v * a2)) % p) / p)
        abs_pi[k] = abs(s)
    return abs_pi


def actual_e_from_omegas(omegas: list[complex], jmax: int) -> list[complex]:
    e = [1 + 0j] + [0j] * jmax
    # Pascal
    for w in omegas:
        for j in range(jmax, 0, -1):
            e[j] += w * e[j - 1]
    return e


def axis_cell(p: int, n: int, m: int) -> dict:
    assert n % 2 == 0
    N = n // 2
    Gamma = mu_n(p, N)
    C = comb(n, m)
    g = prim_root(p)
    ncos = (p - 1) // N
    best = None
    for jr in range(ncos):
        v = pow(g, jr, p)
        abs_pi = pi_axis(p, Gamma, v, m)
        P = max(abs_pi[1:])
        e_hat = majorant_e(abs_pi, m)
        e_uni = majorant_e_uniform(P, m)
        maj_ref = sum(e_hat[j] * e_hat[m - j] for j in range(m + 1))
        maj_uni = sum(e_uni[j] * e_uni[m - j] for j in range(m + 1))
        # closed form check: C(2P+m-1, m)
        maj_closed = negbin(2 * P, m)
        maj_exp = exp_gen_coeff(abs_pi, m, scale=2.0)
        omegas = [np.exp(2j * np.pi * ((v * s) % p) / p) for s in Gamma]
        e = actual_e_from_omegas(omegas, m)
        A = sum(e[j] * e[m - j] for j in range(m + 1))
        L = abs(A) / math.sqrt(C * p)
        row = dict(
            v=v, P=P, A=abs(A), L=L,
            maj_ref=maj_ref, maj_uni=maj_uni, maj_closed=maj_closed,
            maj_exp=maj_exp,
            L_ref=maj_ref / math.sqrt(C * p),
            L_uni=maj_uni / math.sqrt(C * p),
            L_exp=maj_exp / math.sqrt(C * p),
            ratio_ref=maj_ref / abs(A) if abs(A) else float("inf"),
            trivial=comb(N, m // 2) ** 2 if m % 2 == 0 else comb(N, m // 2) * comb(N, m // 2 + 1),
        )
        # better trivial: |A| ≤ Σ √(c_j c_{m-j}) * max K... use C(N,⌊m/2⌋)^2 rough
        row["trivial"] = sum(
            math.sqrt(comb(N, j) * comb(N, m - j)) for j in range(m + 1)
        )  # Cauchy null * sharpness 1... absolute |A|≤ this only if |e|=√c
        # true trivial |A|≤ C(N,m)*something — use Σ c_j^{1/2}... keep comb(n,m) for plane
        if best is None or L > best["L"]:
            best = row
    best["WeilP"] = 2 * math.sqrt(p)
    best["N"] = N
    best["C"] = C
    return best


def plane_max(p: int, n: int, m: int, sample: int | None = None) -> dict:
    H = mu_n(p, n)
    H2 = [(a * a) % p for a in H]
    C = comb(n, m)
    norm = math.sqrt(C * p * p)
    best = None
    if sample is None:
        pairs = [(u, v) for u in range(p) for v in range(p) if u or v]
    else:
        rng = np.random.default_rng(1)
        pairs = []
        while len(pairs) < sample:
            u, v = int(rng.integers(0, p)), int(rng.integers(0, p))
            if u or v:
                pairs.append((u, v))
    for u, v in pairs:
        abs_pi = pi_plane(p, H, H2, u, v, m)
        P = max(abs_pi[1:]) if m >= 1 else 0.0
        e_hat = majorant_e(abs_pi, m)
        maj_ref = e_hat[m]
        maj_uni = negbin(P, m)
        maj_exp = exp_gen_coeff(abs_pi, m, scale=1.0)
        omegas = [
            np.exp(2j * np.pi * ((u * a + v * a2) % p) / p)
            for a, a2 in zip(H, H2)
        ]
        e = actual_e_from_omegas(omegas, m)
        A = abs(e[m])
        L = A / norm
        row = dict(
            u=u, v=v, P=P, A=A, L=L,
            maj_ref=maj_ref, maj_uni=maj_uni, maj_exp=maj_exp,
            L_ref=maj_ref / norm, L_uni=maj_uni / norm, L_exp=maj_exp / norm,
            ratio_ref=maj_ref / A if A else float("inf"),
            trivial=comb(n, m),
        )
        if best is None or L > best["L"]:
            best = row
    best["WeilP"] = 2 * math.sqrt(p)
    best["C"] = C
    return best


def report(p: int, n: int, m: int, tag: str = "") -> None:
    print(f"\n=== ({n},{m},{p}) {tag} ===")
    if n % 2 == 0:
        ax = axis_cell(p, n, m)
        print(
            f"  AXIS worst v={ax['v']}: |A|={ax['A']:.3e} L={ax['L']:.3f} P={ax['P']:.3f} "
            f"(Weil 2√p={ax['WeilP']:.2f})"
        )
        print(
            f"    maj_ref={ax['maj_ref']:.3e} (×{ax['ratio_ref']:.2f}) L_ref={ax['L_ref']:.3f}"
        )
        print(
            f"    maj_uni={ax['maj_uni']:.3e} L_uni={ax['L_uni']:.3f}  "
            f"closed C(2P+m-1,m)={ax['maj_closed']:.3e}"
        )
        print(
            f"    maj_exp={ax['maj_exp']:.3e} L_exp={ax['L_exp']:.3f}  "
            f"vs trivial_cauchy_null={ax['trivial']:.3e}"
        )
        # certify vs L≤1.22-style / L≤1?
        for name, Lv in ("ref", ax["L_ref"]), ("uni", ax["L_uni"]), ("exp", ax["L_exp"]):
            ok = "CERT" if Lv <= 1.0 else ("soft" if Lv <= 2.0 else "FAIL")
            print(f"    axis L_{name}≤1? {ok}")

    sample = None if p <= 100 else min(1500, p * p - 1)
    pl = plane_max(p, n, m, sample=sample)
    tag_s = "full" if sample is None else f"sample={sample}"
    print(
        f"  PLANE[{tag_s}] max |A|={pl['A']:.3e} L={pl['L']:.3f} at ({pl['u']},{pl['v']}) "
        f"P={pl['P']:.3f}"
    )
    print(
        f"    maj_ref={pl['maj_ref']:.3e} (×{pl['ratio_ref']:.2f}) L_ref={pl['L_ref']:.3f}  "
        f"maj_uni={pl['maj_uni']:.3e} L_uni={pl['L_uni']:.3f}  "
        f"maj_exp={pl['maj_exp']:.3e} L_exp={pl['L_exp']:.3f}"
    )
    print(f"    trivial C(n,m)={pl['trivial']:.3e}  beat_triv={pl['trivial']/pl['maj_ref']:.2f}×")
    for name, Lv in ("ref", pl["L_ref"]), ("uni", pl["L_uni"]), ("exp", pl["L_exp"]):
        ok = "CERT" if Lv <= 1.0 else ("soft" if Lv <= 2.0 else "FAIL")
        print(f"    plane L_{name}≤1? {ok}")


def main(argv: list[str]) -> None:
    cells = [
        # liquids
        (24, 8, 73, "liquid"),
        (24, 12, 73, "liquid"),
        (32, 8, 193, "liquid"),
        (32, 8, 257, "liquid"),
        # classical soft / ★
        (32, 8, 97, "STAR"),
        (24, 7, 73, "SOFT_B"),
        # FALSE
        (24, 12, 193, "FALSE"),
        (32, 8, 353, "FALSE"),
        (30, 8, 271, "FALSE"),
        # new soft Exc from DP
        (32, 10, 449, "softExc"),
        (32, 16, 449, "softExc"),
        (30, 10, 421, "softExc"),
        (28, 14, 673, "softExc"),
    ]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]), "")]
    for n, m, p, tag in cells:
        if (p - 1) % n:
            print(f"skip ({n},{m},{p})")
            continue
        report(p, n, m, tag)


if __name__ == "__main__":
    main(sys.argv)
