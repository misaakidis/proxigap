#!/usr/bin/env python3
r"""Fold depth m detector + Identity ★' for Conditional Lemma F4.

Algebraic depth from Φ_n|g / doubling tower (not template matching):

  fold_char0  ⟺  g=double(f) is Φ_n-symmetric
  hr          := remap_even(sym_half(g))   # quarter-field content
  Identity ★' :  v₂(|N_n(f)|) = n/4 + v₂(|N_{n/4}(hr)|)
  depth m=2   :  hr not antipodal  →  v₂ ∈ n/4 + R_2,  R_2={1,2}
  depth m=3   :  hr antipodal, N(β) odd  →  v₂ = 3n/8 = base(3)

Algebraic status of ★' (see notes/c1_automatic_norms.md §4.2.3):

  (★-decomp)[THM]  f(ζ) = (1+ζ^{n/4}) · hr̃(ζ) − 2 · ũ(ζ)
  (γ=2δ)   [THM]  γ = f(ζ)f(−ζ) = 2δ ∈ 2ℤ[ζ_{n/2}]  (n≥8)
                   ⇒ |N_n(f)| = 2^{n/4} |N_{n/2}(δ)| exactly
  (NC)     [THM]  if v_𝔭(hr̃) < n/4 then v_𝔭(f) = n/4 + v_𝔭(hr̃)
                   (no cancellation vs 2ũ; v(2ũ) ≥ n/2)
  (L)      [EMP]  v_𝔭(hr̃) = v₂(|N_{n/4}(hr)|)   # equal-level; holds on
                   all 9 carrying packs + sparse ±1; fails for some
                   2-divisible / mixed-content digit vectors
  ★' = NC + L.  Unconditional ★' on all fold_char0 is FALSE
  (counterexamples: hr = {0:2^k}).

Naive Φ-only doubling count returns m=2 for the n=64 carrying fold (stalls:
next layer is auto2, not Φ). This detector counts the antipodal descent.

See notes/c1_automatic_norms.md §4.2.3.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_census import carrying_pairs, classify_pair  # noqa: E402
from c1_chebotarev_char0_lib import (  # noqa: E402
    double_exponents,
    factor_int,
    fD_of,
    fold_base,
    fold_depth,
    fold_half_content,
    is_antipodal,
)
from norm_rung_check import is_phi_n_divisible, mul_mod_phi, norm_fD  # noqa: E402

# Known carrying fold_char0 samples (Φ_n|g True).
N16_FOLD = {0: 2, 4: 1, 1: -1, 5: -1, 8: -1}
N64_FOLD = {0: 1, 11: 1, 27: 1, 3: -1, 32: -1, 51: -1}
N64_SPARSE = {0: 1, 1: -2, 8: -1, 16: -1, 24: 1}  # same |N|, NOT Φ|g
N32_QS = (1217, 1249, 2273, 2593, 2689, 3137, 4001)


def v2(N: int) -> int:
    N = abs(N)
    v = 0
    while N % 2 == 0:
        N //= 2
        v += 1
    return v


def fold_decomp(f: dict[int, int], n: int) -> tuple[dict[int, int], dict[int, int]]:
    """★-decomp data: hr̃ digits and ũ digits so f(ζ)=(1+ζ^{n/4})hr̃ − 2ũ.

    Returns (hr_tilde, u_tilde) as digit dicts on [0, n).
    Requires Φ_n | double(f).
    """
    half = n // 2
    qtr = n // 4
    hr = fold_half_content(f, n)
    assert hr is not None
    hr_tilde = {t: hr.get(t, 0) for t in range(qtr) if hr.get(t, 0)}
    u_tilde = {t: f.get(t + half, 0) for t in range(half) if f.get(t + half, 0)}
    return hr_tilde, u_tilde


def gamma_delta(f: dict[int, int], n: int) -> tuple[dict[int, int], dict[int, int]]:
    """γ = f(ζ)f(−ζ) ∈ ℚ(ζ_{n/2}) as even-power digits, and δ = γ/2.

    Returns (gamma_dict, delta_dict) on ℤ[ζ_{n/2}] digit keys.
    """
    half = n // 2
    B = {t: f.get(t, 0) - f.get(t + half, 0) for t in range(half)}
    u = [0] * half
    w = [0] * half
    for t, b in B.items():
        if not b:
            continue
        u[t] += b
        w[t] += b * ((-1) ** t)
    gamma_vec = mul_mod_phi(u, w, half)
    gamma = {i // 2: gamma_vec[i] for i in range(0, half, 2) if gamma_vec[i]}
    assert all(v % 2 == 0 for v in gamma.values()), "γ=2δ failed"
    delta = {k: v // 2 for k, v in gamma.items() if v // 2}
    return gamma, delta


def rel_norm_half_to_quarter(delta: dict[int, int], n_half: int) -> dict[int, int]:
    """N_{ℚ(ζ_{n_half})/ℚ(ζ_{n_half/2})}(δ) = δ · τ(δ), τ: η ↦ −η."""
    half = n_half // 2

    def to_vec(d: dict[int, int]) -> list[int]:
        v = [0] * half
        for k, a in d.items():
            kk = k % n_half
            if kk < half:
                v[kk] += a
            else:
                v[kk - half] -= a
        return v

    tau = {k: a * ((-1) ** k) for k, a in delta.items() if a}
    prod = mul_mod_phi(to_vec(delta), to_vec(tau), half)
    return {i // 2: prod[i] for i in range(0, half, 2) if prod[i]}


def poly_div_field(
    num: dict[int, int], den: dict[int, int], n_field: int
) -> dict[int, float]:
    """Divide num/den in ℚ(ζ_{n_field}) via linear algebra over ℚ."""
    half = n_field // 2

    def to_vec(d: dict[int, int]) -> list[int]:
        v = [0] * half
        for k, a in d.items():
            kk = k % n_field
            if kk < half:
                v[kk] += a
            else:
                v[kk - half] -= a
        return v

    D = to_vec(den)
    N = to_vec(num)
    A = [[0.0] * (half + 1) for _ in range(half)]
    for j in range(half):
        ej = [0] * half
        ej[j] = 1
        col = mul_mod_phi(D, ej, half)
        for i in range(half):
            A[i][j] = float(col[i])
    for i in range(half):
        A[i][half] = float(N[i])
    for col in range(half):
        piv = next((r for r in range(col, half) if A[r][col] != 0), None)
        if piv is None:
            continue
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(half):
            if r == col:
                continue
            fac = A[r][col]
            if fac:
                A[r] = [A[r][c] - fac * A[col][c] for c in range(half + 1)]
    return {i: A[i][half] for i in range(half) if abs(A[i][half]) > 1e-10}


def carrying_fold_sample(n: int, q: int) -> dict[int, int] | None:
    for ms, ms2 in carrying_pairs(n, q):
        c = classify_pair(ms, ms2, n)
        if c is None or c["kind"] != "fold_char0":
            continue
        odd = abs(c["Na"])
        while odd % 2 == 0:
            odd //= 2
        if odd == q:
            return fD_of(ms, ms2)
    return None


def check_identity_star(name: str, n: int, f: dict[int, int]) -> bool:
    """Identity ★': v₂(N_n(f)) = n/4 + v₂(N_{n/4}(hr))."""
    g = double_exponents(f, n)
    if not is_phi_n_divisible(g, n):
        print(f"  FAIL {name}: not fold_char0 (Φ∤g)")
        return False
    hr = fold_half_content(f, n)
    assert hr is not None
    Nf = abs(norm_fD(f, n))
    Nhr = abs(norm_fD(hr, n // 4)) if hr else 1
    vf, vhr = v2(Nf), v2(Nhr)
    pred = n // 4 + vhr
    ok = vf == pred
    m = fold_depth(f, n)
    base = fold_base(m, n) if m else None
    r = vf - base if m else None
    print(
        f"  {'OK' if ok else 'FAIL'} {name}: v2={vf} = n/4+v2(hr)={pred} "
        f"hr={hr} anti(hr)={is_antipodal(hr, n // 4) if hr else False} "
        f"m={m} base={base} r={r} N={factor_int(Nf)}"
    )
    return ok


def check_algebraic_lemmas(name: str, n: int, f: dict[int, int]) -> bool:
    """Verify γ=2δ, N(f)=2^{n/4}N(δ), L, and N_rel(δ)=hr·μ with N(μ) odd."""
    g = double_exponents(f, n)
    if not is_phi_n_divisible(g, n):
        print(f"  FAIL {name}: not fold_char0")
        return False
    hr = fold_half_content(f, n)
    assert hr is not None
    gamma, delta = gamma_delta(f, n)
    Nf = abs(norm_fD(f, n))
    Nd = abs(norm_fD(delta, n // 2)) if delta else abs(norm_fD({0: 1}, n // 2))
    Nhr = abs(norm_fD(hr, n // 4)) if hr else 1
    Nhr_n = abs(norm_fD(hr, n)) if hr else 1  # equal-level probe
    ok = True
    # γ=2δ ⇒ N(f) = 2^{n/4} N(δ)
    if Nf != (1 << (n // 4)) * Nd:
        print(f"  FAIL {name}: N(f)≠2^{{n/4}}N(δ) ({Nf} vs {(1<<(n//4))*Nd})")
        ok = False
    # Lemma L: v₂(N_n(hr)) = v₂(N_{n/4}(hr))
    if v2(Nhr_n) != v2(Nhr):
        print(f"  FAIL {name}: Lemma L  v2(N_n(hr))={v2(Nhr_n)}≠v2(N_q(hr))={v2(Nhr)}")
        ok = False
    # μ-form: N_rel(δ)/hr has odd norm
    rn = rel_norm_half_to_quarter(delta, n // 2)
    quot = poly_div_field(rn, hr if hr else {0: 1}, n // 4)
    if not all(abs(x - round(x)) < 1e-9 for x in quot.values()):
        print(f"  FAIL {name}: N_rel(δ)/hr not integral {quot}")
        ok = False
    else:
        mu = {k: int(round(v)) for k, v in quot.items() if int(round(v))}
        Nmu = abs(norm_fD(mu, n // 4)) if mu else 1
        if v2(Nmu) != 0:
            print(f"  FAIL {name}: N(μ) not odd ({factor_int(Nmu)})")
            ok = False
        odd_mu = Nmu  # already odd if v2=0
        odd_f = Nf // (1 << v2(Nf))
        if odd_mu != odd_f:
            print(f"  FAIL {name}: N(μ)={odd_mu} ≠ odd(N(f))={odd_f}")
            ok = False
        else:
            print(
                f"  {'OK' if ok else 'FAIL'} {name}: γ=2δ, L, "
                f"N_rel(δ)=hr·μ with N(μ)={odd_mu} odd"
            )
            return ok
    print(f"  FAIL {name}: algebraic lemmas")
    return False


def check_counterexamples() -> bool:
    """★' is NOT unconditional: hr={0:2} pure fold fails."""
    print("\n=== Counterexamples (★' needs NC+L) ===")

    def pure_from_hr(n: int, hr: dict[int, int]) -> dict[int, int]:
        qtr = n // 4
        return {t: hr.get(t % qtr, 0) for t in range(n // 2) if hr.get(t % qtr, 0)}

    ok = True
    for n, hr in ((16, {0: 2}), (32, {0: 2})):
        f = pure_from_hr(n, hr)
        Nf = abs(norm_fD(f, n))
        Nhr = abs(norm_fD(hr, n // 4))
        pred = n // 4 + v2(Nhr)
        fails_star = v2(Nf) != pred
        print(
            f"  {'OK-counter' if fails_star else 'FAIL-missed'} "
            f"n={n} hr={hr}: v2={v2(Nf)} ★'-pred={pred} "
            f"L: v2(N_n)={v2(abs(norm_fD(hr,n)))} vs v2(N_q)={v2(Nhr)}"
        )
        if not fails_star:
            ok = False
    return ok


def verify_all() -> bool:
    print("=== Identity ★' + fold_depth on known packs ===")
    ok = True
    ok &= check_identity_star("n16 q=337", 16, N16_FOLD)
    for q in N32_QS:
        f = carrying_fold_sample(32, q)
        if f is None:
            print(f"  FAIL n32 q={q}: no carrying fold_char0 sample")
            ok = False
            continue
        want_m = 2
        m = fold_depth(f, 32)
        ok &= check_identity_star(f"n32 q={q}", 32, f)
        if m != want_m:
            print(f"  FAIL depth: got m={m} want {want_m}")
            ok = False
    ok &= check_identity_star("n64 q=15809", 64, N64_FOLD)
    m64 = fold_depth(N64_FOLD, 64)
    if m64 != 3:
        print(f"  FAIL n64 depth: got m={m64} want 3")
        ok = False

    print("\n=== Algebraic lemmas (γ=2δ, L, μ-form) on packs ===")
    ok &= check_algebraic_lemmas("n16 q=337", 16, N16_FOLD)
    for q in N32_QS:
        f = carrying_fold_sample(32, q)
        if f is not None:
            ok &= check_algebraic_lemmas(f"n32 q={q}", 32, f)
    ok &= check_algebraic_lemmas("n64 q=15809", 64, N64_FOLD)

    ok &= check_counterexamples()

    print("\n=== Naive Φ-only counter (shows n=64 stall) ===")
    for name, n, f, want in (
        ("n16", 16, N16_FOLD, 2),
        ("n64", 64, N64_FOLD, 3),
    ):
        naive = _naive_phi_depth(f, n)
        fixed = fold_depth(f, n)
        print(f"  {name}: naive_Φ={naive} fixed={fixed} want={want}")

    print("\n=== Sparse witness is Norm-equivalent but not Φ|g ===")
    g = double_exponents(N64_SPARSE, 64)
    print(
        f"  sparse Φ|g={is_phi_n_divisible(g, 64)} "
        f"N={factor_int(abs(norm_fD(N64_SPARSE, 64)))} "
        f"depth={fold_depth(N64_SPARSE, 64)}"
    )
    print("VERIFY", "OK" if ok else "FAIL")
    return ok


def _naive_phi_depth(f: dict[int, int], n: int) -> int | None:
    """Broken detector: count only consecutive Φ-preserving doublings."""
    from c1_chebotarev_char0_lib import sym_half

    g = double_exponents(f, n)
    if not g or not is_phi_n_divisible(g, n):
        return None
    m = 2
    cur, level = sym_half(g, n), n // 2
    while cur and level >= 4:
        gg = double_exponents(cur, level)
        if gg and is_phi_n_divisible(gg, level):
            m += 1
            cur = sym_half(gg, level)
            level //= 2
            continue
        break
    return m


def main() -> None:
    if not verify_all():
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
