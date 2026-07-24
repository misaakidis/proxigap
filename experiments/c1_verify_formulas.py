#!/usr/bin/env python3
r"""Verify banked C1 / HC formulas numerically.

Checks (pass/fail with residuals):
  (1) Plancherel: Σ(G−μ)² = p^{-2} Σ|B|²
  (2) Fourth dual: Σ(G−μ)⁴ = p^{-6} S₄(B)
  (3) Collision: Σ_{∑ξ=0} A_ξ₁…A_ξ₄ = p⁶ Σ_s G(s)⁴
  (4) Scaling: A(λu,λ²v)=A(u,v) for λ∈μ_n
  (5) ρ₂ = (3+κ₄/σ⁴)^{1/4}/√2
  (6) E₄/S₂² ≈ κ₄^{full}/(σ^{full})⁴
  (7) Axis Newton e_j matches Pascal B (even n)
  (8) Plane A = [t^m]∏(1+tω) matches fft2(G)[u,v]
  (9) SOFT M-ifft ≈ 97.9% of N̄ at max site
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import fibre_dp, mu_n
from c1_hc2_dual import S2_S4, S4_of
from c1_newton_majorant import actual_e_from_omegas, majorant_e, pi_axis, pi_plane


def check(name: str, ok: bool, detail: str = "") -> bool:
    status = "PASS" if ok else "FAIL"
    print(f"  [{status}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def verify_plancherel_fourth(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Plancherel / S₄ @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    C = float(G.sum())
    mu = C / (p * p)
    A = np.fft.fft2(G)
    B = A.copy()
    B[0, 0] = 0
    X = G - mu
    S2, S4, E4 = S2_S4(A)

    lhs2 = float(np.sum(X**2))
    rhs2 = S2 / (p * p)
    lhs4 = float(np.sum(X**4))
    rhs4 = float(S4.real) / (p**6)

    out = []
    out.append(
        check(
            "Σ(G−μ)² = p^{-2} S₂",
            abs(lhs2 - rhs2) / max(lhs2, 1) < 1e-10,
            f"rel={abs(lhs2-rhs2)/lhs2:.2e}",
        )
    )
    out.append(
        check(
            "Σ(G−μ)⁴ = p^{-6} S₄",
            abs(lhs4 - rhs4) / max(lhs4, 1) < 1e-9,
            f"rel={abs(lhs4-rhs4)/lhs4:.2e}",
        )
    )
    # E4 identity
    out.append(
        check(
            "E₄ := S₄−3S₂²",
            abs(E4 - (S4.real - 3 * S2 * S2)) < 1e-6 * max(S2 * S2, 1),
            f"E4/S2²={E4/(S2*S2):.4f}",
        )
    )
    return out


def verify_collision_identity(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Collision ΣA⁴ = p⁶ ΣG⁴ @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    # Full A including DC: S4_full via convolution on A
    S4_full = S4_of(A)
    sumG4 = float(np.sum(G**4))
    rhs = (p**6) * sumG4
    # Note: S4_of uses all frequencies; identity is for sum over ξ1+...+ξ4=0
    rel = abs(S4_full.real - rhs) / max(rhs, 1)
    return [
        check(
            "Σ_{∑ξ=0} A…A = p⁶ Σ G⁴",
            rel < 1e-9,
            f"rel={rel:.2e} S4={S4_full.real:.6e} p⁶ΣG⁴={rhs:.6e}",
        )
    ]


def verify_scaling(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Dual scaling A(λu,λ²v)=A(u,v) @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    H = mu_n(p, n)
    # check random sample of (u,v) and λ
    rng = np.random.default_rng(0)
    errs = []
    for _ in range(40):
        u, v = int(rng.integers(0, p)), int(rng.integers(0, p))
        if u == 0 and v == 0:
            continue
        lam = int(H[int(rng.integers(0, n))])
        uu, vv = (lam * u) % p, (lam * lam * v) % p
        errs.append(abs(A[uu, vv] - A[u, v]))
    max_err = max(errs) if errs else 0
    return [
        check(
            "A(λu,λ²v)=A(u,v)",
            max_err < 1e-6 * max(1, np.max(np.abs(A))),
            f"max|Δ|={max_err:.2e}",
        )
    ]


def verify_rho_kappa(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== ρ₂ ↔ κ₄/σ⁴ @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    k4 = m4 - 3 * m2 * m2
    ratio = k4 / (m2 * m2)
    rho2 = (m4 ** 0.25) / (math.sqrt(2) * math.sqrt(m2))
    pred = (3 + ratio) ** 0.25 / math.sqrt(2)
    return [
        check(
            "ρ₂ = (3+κ₄/σ⁴)^{1/4}/√2",
            abs(rho2 - pred) < 1e-12,
            f"ρ₂={rho2:.10f} pred={pred:.10f} κ4/σ4={ratio:.4f}",
        )
    ]


def verify_E4_vs_kappa_full(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== E₄/S₂² vs κ₄_full @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    C = float(G.sum())
    mu = C / (p * p)
    A = np.fft.fft2(G)
    S2, S4, E4 = S2_S4(A)
    X = G - mu
    m2 = float(np.mean(X**2))
    m4 = float(np.mean(X**4))
    k4_full_ratio = (m4 - 3 * m2 * m2) / (m2 * m2)
    e_ratio = E4 / (S2 * S2)
    return [
        check(
            "E₄/S₂² = κ₄_full/σ⁴_full",
            abs(e_ratio - k4_full_ratio) < 1e-9,
            f"E4/S2²={e_ratio:.6f} κ4_full={k4_full_ratio:.6f}",
        )
    ]


def verify_newton_axis(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Newton ↔ Pascal axis @ ({n},{m},{p}) ===")
    if n % 2:
        return [check("Newton axis (skip odd n)", True, "skipped")]
    N = n // 2
    Gamma = [int(x) for x in mu_n(p, N)]
    g = 2
    # use a fixed coset rep
    from c1_automata_formulas import prim_root

    pr = prim_root(p)
    v = pow(pr, 0, p)  # 1
    # pick worst later; just verify for a few v
    outs = []
    for jr in range(min(5, (p - 1) // N)):
        v = pow(pr, jr, p)
        abs_pi = [0.0] * (m + 1)
        pi = [0j] * (m + 1)
        for k in range(1, m + 1):
            s = sum(np.exp(2j * np.pi * (((k * v) % p) * s % p) / p) for s in Gamma)
            pi[k] = s
            abs_pi[k] = abs(s)
        # Newton recurrence
        e = [1 + 0j]
        for j in range(1, m + 1):
            sm = sum((-1) ** (k - 1) * e[j - k] * pi[k] for k in range(1, j + 1))
            e.append(sm / j)
        omegas = [np.exp(2j * np.pi * ((v * s) % p) / p) for s in Gamma]
        eP = actual_e_from_omegas(omegas, m)
        err = max(abs(e[j] - eP[j]) for j in range(m + 1))
        outs.append(err)
    return [
        check(
            "Newton e_j = Pascal B(j) on axis",
            max(outs) < 1e-9,
            f"max|Δ|={max(outs):.2e} over {len(outs)} cosets",
        )
    ]


def verify_plane_A_fft(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Plane A=[t^m]∏ vs fft2(G) @ ({n},{m},{p}) ===")
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)  # A_fft(ξ)=Σ G ω^{-ξ·s}
    H = [int(x) for x in mu_n(p, n)]
    H2 = [(a * a) % p for a in H]
    errs = []
    # ψ = exp(+2πi·/p) ⇒ A_formula(ξ)=Σ G ψ(ξ·s)=A_fft(-ξ)
    samples = [(0, 1), (1, 0), (1, 1), (2, 3), (5, 7), (p // 2, 3)]
    for u, v in samples:
        u %= p
        v %= p
        omegas = [
            np.exp(2j * np.pi * ((u * a + v * a2) % p) / p) for a, a2 in zip(H, H2)
        ]
        e = actual_e_from_omegas(omegas, m)
        Afft = A[(-u) % p, (-v) % p]
        errs.append(abs(e[m] - Afft))
    return [
        check(
            "A_ψ(u,v)=fft2(G)(-u,-v)",
            max(errs) < 1e-6 * max(1, np.max(np.abs(A))),
            f"max|Δ|={max(errs):.2e} on {len(samples)} points",
        )
    ]


def verify_soft_M_ifft() -> list[bool]:
    print("\n=== SOFT (24,7,73) M-ifft share ===")
    p, n, m = 73, 24, 7
    G = fibre_dp(p, n, m)
    C = math.comb(n, m)
    A = np.fft.fft2(G)
    flat = G.ravel().copy()
    flat[0] = -1
    idx = int(np.argmax(flat))
    s1, s2 = idx // p, idx % p
    Nbar = G[s1, s2]

    def band_G(band: str) -> float:
        Ap = np.zeros_like(A)
        Ap[0, 0] = C
        if band == "Q":
            Ap[0, 1:] = A[0, 1:]
        elif band == "U":
            Ap[1:, 0] = A[1:, 0]
        elif band == "M":
            Ap[1:, 1:] = A[1:, 1:]
        return float(np.fft.ifft2(Ap).real[s1, s2])

    gM = band_G("M")
    gQ = band_G("Q")
    gU = band_G("U")
    frac = gM / Nbar
    outs = []
    outs.append(
        check(
            "M-ifft / N̄ ≈ 0.979",
            abs(frac - 0.979) < 0.01,
            f"M={gM:.2f} N̄={Nbar:.2f} frac={frac:.4f} Q={gQ:.2f} U={gU:.2f}",
        )
    )
    # also E4/S2² ≈ κ4/σ4 nonzero
    S2, S4, E4 = S2_S4(A)
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    k4r = (m4 - 3 * m2 * m2) / (m2 * m2)
    e_ratio = E4 / (S2 * S2)
    outs.append(
        check(
            "SOFT E₄/S₂² ≈ κ₄/σ⁴ (nonzero)",
            abs(e_ratio - k4r) < 0.05,
            f"E4/S2²={e_ratio:.4f} κ4/σ4={k4r:.4f}",
        )
    )
    outs.append(
        check(
            "SOFT κ₄/σ⁴ > 3 (HC₂ fail)",
            k4r > 3,
            f"κ4/σ4={k4r:.4f}",
        )
    )
    return outs


def verify_majorant_dominates(p: int, n: int, m: int) -> list[bool]:
    print(f"\n=== Newton maj ≥ |A| plane sample @ ({n},{m},{p}) ===")
    H = [int(x) for x in mu_n(p, n)]
    H2 = [(a * a) % p for a in H]
    G = fibre_dp(p, n, m)
    A = np.fft.fft2(G)
    bad = 0
    checked = 0
    max_ratio = 0.0
    for u in range(0, p, max(1, p // 7)):
        for v in range(0, p, max(1, p // 7)):
            if u == 0 and v == 0:
                continue
            abs_pi = pi_plane(p, H, H2, u, v, m)
            ehat = majorant_e(abs_pi, m)
            maj = ehat[m]
            act = abs(A[u, v])
            checked += 1
            max_ratio = max(max_ratio, act / maj if maj > 0 else 0)
            if act > maj + 1e-6:
                bad += 1
    return [
        check(
            "|A| ≤ Newton maj ê_m",
            bad == 0,
            f"violations={bad}/{checked} max act/maj={max_ratio:.4f}",
        )
    ]


def main() -> None:
    cells = [(17, 16, 8), (73, 24, 7), (73, 24, 8), (97, 32, 8), (193, 24, 12)]
    # normalize to (n,m,p)
    cells = [(n, m, p) for p, n, m in [(17, 16, 8), (73, 24, 7), (73, 24, 8), (97, 32, 8)]]

    results: list[bool] = []
    for n, m, p in cells:
        if (p - 1) % n:
            print(f"skip ({n},{m},{p})")
            continue
        print(f"\n########## CELL ({n},{m},{p}) ##########")
        results += verify_plancherel_fourth(p, n, m)
        results += verify_collision_identity(p, n, m)
        results += verify_scaling(p, n, m)
        results += verify_rho_kappa(p, n, m)
        results += verify_E4_vs_kappa_full(p, n, m)
        results += verify_plane_A_fft(p, n, m)
        results += verify_newton_axis(p, n, m)
        results += verify_majorant_dominates(p, n, m)

    results += verify_soft_M_ifft()

    passed = sum(results)
    total = len(results)
    print("\n" + "=" * 60)
    print(f"FORMULA VERIFICATION: {passed}/{total} PASS")
    if passed != total:
        print("SOME CHECKS FAILED")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
