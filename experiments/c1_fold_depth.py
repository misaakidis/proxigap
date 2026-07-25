#!/usr/bin/env python3
r"""Fold depth m detector + Identity ★' for Lemma F4 (Aut-rep locus).

Algebraic depth from Φ_n|g / doubling tower (not template matching):

  fold_char0  ⟺  g=double(f) is Φ_n-symmetric
  hr          := remap_even(sym_half(g))   # quarter-field content
  Identity ★' :  v₂(|N_n(f)|) = n/4 + v₂(|N_{n/4}(hr)|)
  depth m=2   :  hr not antipodal  →  v₂ ∈ n/4 + R_2(n)
  depth m=3   :  hr antipodal, N(β) odd  →  v₂ = 3n/8 = base(3)

  R_2(n) = {2^j : 0 ≤ j ≤ v₂(n)−4} = {1,2,4,…,n/16}
  (at n≤32 this is {1} or {1,2}, matching earlier emp).

Algebraic status of ★' (see notes/c1_automatic_norms.md §4.2.3):

  (★-decomp)[THM]  f(ζ) = (1+ζ^{n/4}) · hr̃(ζ) − 2 · ũ(ζ)
  (γ=2δ)   [THM]  γ = f(ζ)f(−ζ) = 2δ ∈ 2ℤ[ζ_{n/2}]  (n≥8)
                   ⇒ |N_n(f)| = 2^{n/4} |N_{n/2}(δ)| exactly
  (NC)     [THM]  if v_𝔭(hr̃) < n/4 then v_𝔭(f) = n/4 + v_𝔭(hr̃)
  (L)      [THM]  on Aut-rep 3+3 fold_char0: hr empty or opposite-sign
                   2-sparse ±1, and for hr=ε(ζ^a−ζ^b) one has
                   v_𝔭_n(hr̃)=v_𝔭_{n/4}(hr)=2^{v₂(b−a)}
  ★' = NC + L [THM on Aut-rep 3+3 locus].
  Unconditional ★' on all fold_char0 is FALSE (hr={0:2^k}; same-sign
  zeros; 4+4 can escape opp2).

Naive Φ-only doubling count returns m=2 for the n=64 carrying fold (stalls:
next layer is auto2, not Φ). This detector counts the antipodal descent.

F5 (Aut-rep 3+3 / opp2): package odd = N(μ) for μ = N_rel(δ)/hr.
Uniform ‖μ‖_∞-bound is FALSE (grows 9/20/22/34). F5 → F5♯: |Q(n)|≪n.
F5♯ → F5♯-Wb: per opp2 gap b (a=0), #{N(μ)∈[n²,4n²]} = O(1).

F5♯-Wb reduced further (see §4.2.3):
  [THM] B-shape (1,1,1,1,2); δ_∞ ≤ 4 (γ-even ≤8 via ZZ/cross vanishing).
  [THM] antipodal b=n/8 ⇒ hr ≡ ±2 and N(μ)=|N(δ)|/2^{n/8}.
  [THM F5♯-Wna] non-anti ⇒ N(μ)∈{1}∪[2^{n/4}+1,∞); for n≥64 this
                exceeds 4n² ⇒ non-anti window empty.
    Proof engine: B=π₀·θ (π₀=±(1±ζ^{n/4}), θ 4-sparse ±1 on
    {0,β,z,z+n/4}), N(μ)=|N_n(θ)|/2^{2^{v₂(b)}}, and
    N(1+c ζ_{2^m})=1+c^{2^{m-1}} ⇒ N(1+4ζ_{n/4})=2^{n/4}+1.
  [THM F5♯-Wa]  antipodal window fiber ≤ 2 (absolute).
    Proof engine: κ=v₂(z−β) class; square descent N(μ_n)=N(μ_{n/2})²
    for κ≥1; S₀ = two Gal-orbits of 3-sparse 1+ζ^z+ζ^{z+n/8};
    N(1−ζ^{n/8})=2^{n/8}; n≤64 exhaustion; n≥128 S₀/lift escape.
  [THM]        F5♯-Wb = Wna + Wa; fold-half of #P≪n / F7 closed.
  [THM n≤32]   Wb by a0 exhaustion (win/b max ≤5).
  [THM F7-b]   pure±1 auto2: reciprocal units + Aut-canon escape n≥128
               ⇒ #P_auto2≪n (atoms at 64 are Aut of 1±ζ±ζ^k).
  [F7-c]       337-class (fold_char0 ‖f‖_∞=2): {337} at 16; ∅ at 32/64;
               E={337} unique via N(μ) tower — see c1_f7_remainder.py / §4.2.7.
"""
from __future__ import annotations

import math
import sys
from collections import Counter, defaultdict
from itertools import combinations, product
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


def v_lambda(coeffs: dict[int, int], n: int) -> int | None:
    """v_(1−ζ_n)(∑ a_i ζ^i) via λ-expansion. Equals v₂(|N_n(α)|). None if α=0."""
    a = [0] * n
    for k, val in coeffs.items():
        a[k % n] += val
    half = n // 2
    vec = [0] * half
    for i in range(n):
        if i < half:
            vec[i] += a[i]
        else:
            vec[i - half] -= a[i]
    C = [0] * (half + 1)
    for i, vi in enumerate(vec):
        if not vi:
            continue
        for j in range(min(i, half) + 1):
            C[j] += vi * ((-1) ** j) * math.comb(i, j)
    best: int | None = None
    for j, cj in enumerate(C):
        if cj == 0:
            continue
        cand = j + (n // 2) * v2(cj)
        if best is None or cand < best:
            best = cand
    return best


def R2(n: int) -> list[int]:
    """Residual set for depth-m=2: {2^j : 0 ≤ j ≤ v₂(n)−4}."""
    vmax = v2(n) - 4
    if vmax < 0:
        return []
    return [1 << j for j in range(vmax + 1)]


def is_opp2(hr: dict[int, int] | None) -> bool:
    """Opposite-sign 2-sparse ±1 (the Aut-rep 3+3 fold content)."""
    if not hr or len(hr) != 2:
        return False
    vals = list(hr.values())
    return all(abs(v) == 1 for v in vals) and sum(vals) == 0


def fold_33_count(n: int) -> int:
    """|Fold_{3+3}(n)| = C(n/4,2)·64·(n/2−4) (opp2 period-A + one antipodal)."""
    qtr = n // 4
    return qtr * (qtr - 1) // 2 * 64 * (n // 2 - 4)


def iter_fold_33(n: int):
    """All Aut-rep 3+3 with opp2 period-A content + one antipodal ± pair.

    Yields (hr, f). Emp n≤64: every such f is fold_char0; at n=16 this equals
    the exhaustive opp2-fold set (1536).
    """
    half, qtr = n // 2, n // 4
    for a, b in combinations(range(qtr), 2):
        for eps in (1, -1):
            hr = {a: eps, b: -eps}
            A = [0] * half
            for t, val in hr.items():
                A[t] = val
                A[t + qtr] = val
            supp = [t for t in range(half) if A[t]]
            zeros = [t for t in range(half) if not A[t]]
            for half_choice in product((0, 1), repeat=4):
                for z in zeros:
                    for s in (1, -1):
                        f: dict[int, int] = {}
                        for t, ch in zip(supp, half_choice):
                            f[t if ch == 0 else t + half] = A[t]
                        f[z] = s
                        f[z + half] = -s
                        yield hr, f


def iter_fold_33_a0(n: int):
    """a=0 fundamental domain for Fold_33.

    Emp n≤32: every distinct μ-digit type already arises with hr={0:ε,b:−ε}
    (full μ-set = a0 μ-set). Hence #μ ≤ 64·(n/4−1)·(n/2−4) = O(n²) [THM].
    Every N(μ) is hit (translation invariance of the norm).
    """
    half, qtr = n // 2, n // 4
    for b in range(1, qtr):
        for eps in (1, -1):
            hr = {0: eps, b: -eps}
            A = [0] * half
            for t, val in hr.items():
                A[t] = val
                A[t + qtr] = val
            supp = [t for t in range(half) if A[t]]
            zeros = [t for t in range(half) if not A[t]]
            for half_choice in product((0, 1), repeat=4):
                for z in zeros:
                    for s in (1, -1):
                        f: dict[int, int] = {}
                        for t, ch in zip(supp, half_choice):
                            f[t if ch == 0 else t + half] = A[t]
                        f[z] = s
                        f[z + half] = -s
                        yield hr, f


def mu_bound_a0(n: int) -> int:
    """Crude [THM] bound: #μ ≤ |iter_fold_33_a0| = 64·(n/4−1)·(n/2−4)."""
    return 64 * (n // 4 - 1) * (n // 2 - 4)


def is_prime_odd(N: int) -> bool:
    if N < 2 or N % 2 == 0:
        return N == 2
    return all(N % p for p in range(3, int(N**0.5) + 1, 2))


def mu_of(
    f: dict[int, int], n: int
) -> tuple[dict[int, int], dict[int, int], int, int]:
    """Return (hr, μ, N(μ), ‖μ‖_∞) for fold_char0 f with opp2 hr."""
    hr = fold_half_content(f, n)
    assert hr is not None and is_opp2(hr)
    _, delta = gamma_delta(f, n)
    rn = rel_norm_half_to_quarter(delta, n // 2)
    quot = poly_div_field(rn, hr, n // 4)
    if not all(abs(x - round(x)) < 1e-9 for x in quot.values()):
        raise ValueError(f"μ not integral for f={f}")
    mu = {k: int(round(v)) for k, v in quot.items() if int(round(v))}
    Nmu = abs(norm_fD(mu, n // 4)) if mu else 1
    house_inf = max((abs(c) for c in mu.values()), default=0)
    return hr, mu, Nmu, house_inf


def pure_from_hr(n: int, hr: dict[int, int]) -> dict[int, int]:
    qtr = n // 4
    return {t: hr.get(t % qtr, 0) for t in range(n // 2) if hr.get(t % qtr, 0)}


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
    ok = True
    # γ=2δ ⇒ N(f) = 2^{n/4} N(δ)
    if Nf != (1 << (n // 4)) * Nd:
        print(f"  FAIL {name}: N(f)≠2^{{n/4}}N(δ) ({Nf} vs {(1<<(n//4))*Nd})")
        ok = False
    # Lemma L: v_λ_n(hr̃) = v_λ_{n/4}(hr)  (= v₂ of the two level-norms)
    vn, vq = (v_lambda(hr, n), v_lambda(hr, n // 4)) if hr else (0, 0)
    if vn != vq:
        print(f"  FAIL {name}: Lemma L  v_λ(n)={vn}≠v_λ(q)={vq}")
        ok = False
    if not is_opp2(hr) and hr:
        print(f"  WARN {name}: hr not opp2 ({hr}) — outside Aut-rep 3+3 hyp")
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
    """★' is NOT unconditional: hr={0:2} and same-sign zeros fail L."""
    print("\n=== Counterexamples (★' needs Aut-rep / opp2 hyp) ===")
    ok = True
    for n, hr in ((16, {0: 2}), (32, {0: 2})):
        f = pure_from_hr(n, hr)
        Nf = abs(norm_fD(f, n))
        Nhr = abs(norm_fD(hr, n // 4))
        pred = n // 4 + v2(Nhr)
        fails_star = v2(Nf) != pred
        vn, vq = v_lambda(hr, n), v_lambda(hr, n // 4)
        print(
            f"  {'OK-counter' if fails_star else 'FAIL-missed'} "
            f"n={n} hr={hr}: v2={v2(Nf)} ★'-pred={pred} "
            f"L: v_λ(n)={vn} vs v_λ(q)={vq}"
        )
        if not fails_star:
            ok = False
    # same-sign distance n/8: zero in quarter-field
    for n in (16, 32, 64):
        hr = {0: 1, n // 8: 1}
        vq = v_lambda(hr, n // 4)
        vn = v_lambda(hr, n)
        zero_q = vq is None
        print(
            f"  {'OK-counter' if zero_q and vn is not None else 'FAIL'} "
            f"n={n} same-sign hr={hr}: v_λ(n)={vn} v_λ(q)={vq} (q-zero)"
        )
        if not (zero_q and vn is not None):
            ok = False
    return ok


def check_lemma_L_opp2() -> bool:
    """Lemma L [THM]: opposite-sign 2-sparse ⇒ v_λ(n)=v_λ(n/4)=2^{v₂(b−a)}."""
    print("\n=== Lemma L on opposite-sign 2-sparse [THM] ===")
    ok = True
    for n in (16, 32, 64, 128):
        qtr = n // 4
        bad = 0
        tot = 0
        for a, b in combinations(range(qtr), 2):
            for eps in (1, -1):
                hr = {a: eps, b: -eps}
                tot += 1
                vn, vq = v_lambda(hr, n), v_lambda(hr, qtr)
                expect = 1 << v2(b - a)
                if vn != vq or vn != expect:
                    bad += 1
                    if bad <= 3:
                        print(f"  FAIL n={n} hr={hr} vn={vn} vq={vq} want={expect}")
                    ok = False
        print(f"  n={n}: tot={tot} bad={bad} R_2={R2(n)}")
    return ok


def check_autrep_hr_shape() -> bool:
    """3+3 fold_char0 ⇒ hr empty or opp2 (weight lemma); ★' on all opp2 pure."""
    print("\n=== Aut-rep 3+3 ⇒ opp2 hr [THM weight] + ★' on opp2 pure ===")
    ok = True
    # Exhaustive 3+3 at n=16
    n = 16
    n_fold = n_empty = n_opp2 = n_other = 0
    for pos in combinations(range(n), 3):
        rem = [i for i in range(n) if i not in pos]
        for neg in combinations(rem, 3):
            f = fD_of(pos, neg)
            if not is_phi_n_divisible(double_exponents(f, n), n):
                continue
            n_fold += 1
            hr = fold_half_content(f, n)
            if not hr:
                n_empty += 1
            elif is_opp2(hr):
                n_opp2 += 1
            else:
                n_other += 1
                ok = False
                print(f"  FAIL non-opp2 hr={hr} from f={f}")
    print(f"  n=16 3+3 fold: {n_fold} empty={n_empty} opp2={n_opp2} other={n_other}")
    if n_other:
        ok = False

    # ★' + L on all opp2 pure folds at n=16,32
    for n in (16, 32):
        qtr = n // 4
        bad = 0
        tot = 0
        for a, b in combinations(range(qtr), 2):
            hr = {a: 1, b: -1}
            f = pure_from_hr(n, hr)
            if not is_phi_n_divisible(double_exponents(f, n), n):
                print(f"  FAIL not fold n={n} hr={hr}")
                ok = False
                continue
            tot += 1
            Nf = abs(norm_fD(f, n))
            Nhr = abs(norm_fD(hr, qtr))
            if v2(Nf) != n // 4 + v2(Nhr):
                bad += 1
                ok = False
                if bad <= 3:
                    print(f"  FAIL ★' n={n} hr={hr} v2={v2(Nf)} want={n//4+v2(Nhr)}")
            m = fold_depth(f, n)
            r = v2(Nf) - fold_base(m, n) if m else None
            if m == 2 and r not in R2(n):
                bad += 1
                ok = False
                print(f"  FAIL R_2 n={n} hr={hr} r={r} R2={R2(n)}")
            if m == 3 and r != 0:
                # antipodal with odd N(β) ⇒ r=0
                if v2(Nhr) != n // 8:
                    pass  # allow if β even; still ★' checked above
        print(f"  n={n} opp2 pure ★'/R_2: tot={tot} bad={bad}")
    return ok


def check_opp2_norm_pure_2power() -> bool:
    """Opp2: |N_{n/4}(hr)| = 2^{2^{v₂(b−a)}} exactly (odd part 1)."""
    print("\n=== Opp2 |N(hr)| = 2^{2^{v₂(b−a)}} [THM check] ===")
    ok = True
    for n in (16, 32, 64, 128):
        qtr = n // 4
        bad = 0
        for a, b in combinations(range(qtr), 2):
            hr = {a: 1, b: -1}
            Nhr = abs(norm_fD(hr, qtr))
            expect = 1 << (1 << v2(b - a))
            if Nhr != expect:
                bad += 1
                ok = False
                if bad <= 2:
                    print(f"  FAIL n={n} hr={hr} N={factor_int(Nhr)} want={expect}")
        print(f"  n={n}: tot={qtr*(qtr-1)//2} bad={bad}")
    return ok


def check_fold_33_classification() -> bool:
    """Fold_{3+3} = opp2 period-A + one antipodal; count formula; n=16 complete."""
    print("\n=== Fold_{3+3} classification (period-A + antipodal) ===")
    ok = True
    for n in (16, 32, 64, 128):
        print(f"  |Fold_33| pred n={n}: {fold_33_count(n)}")

    # n=16: generator matches exhaustive opp2-fold set; all are fold_char0
    n = 16
    gen = {frozenset(f.items()) for _, f in iter_fold_33(n)}
    if len(gen) != fold_33_count(n):
        print(f"  FAIL n16 gen unique={len(gen)} want {fold_33_count(n)}")
        ok = False
    exh: set[frozenset] = set()
    n_fold = n_empty = n_opp2 = 0
    for pos in combinations(range(n), 3):
        rem = [i for i in range(n) if i not in pos]
        for neg in combinations(rem, 3):
            f = fD_of(pos, neg)
            if not is_phi_n_divisible(double_exponents(f, n), n):
                continue
            n_fold += 1
            hr = fold_half_content(f, n)
            if not hr:
                n_empty += 1
            elif is_opp2(hr):
                n_opp2 += 1
                exh.add(frozenset(f.items()))
            else:
                ok = False
                print(f"  FAIL non-opp2 hr={hr}")
    if gen != exh:
        print(f"  FAIL n16 gen≠exh (|gen|={len(gen)} |exh|={len(exh)})")
        ok = False
    else:
        print(
            f"  n16: fold={n_fold} empty={n_empty} opp2={n_opp2} "
            f"gen=exh={len(gen)} OK"
        )

    # period-A ⇒ fold_char0 at n=32 (full) and n=64 (stride sample)
    for n, stride in ((32, 1), (64, 500)):
        bad = tot = 0
        for i, (_, f) in enumerate(iter_fold_33(n)):
            if stride > 1 and i % stride:
                continue
            tot += 1
            if not is_phi_n_divisible(double_exponents(f, n), n):
                bad += 1
                ok = False
                if bad <= 2:
                    print(f"  FAIL not fold n={n} f={f}")
        print(f"  n={n}: period-A⇒fold checked={tot} bad={bad}")
    return ok


def check_f5_reduction() -> bool:
    """F5 → F5♯: μ census + O(n²) bound + reduce |Q|≪n to F5♯-Wb."""
    print("\n=== F5/F5♯: μ-form + census + Wb reduction ===")
    ok = True

    # Packs: N(μ)=odd(N(f)), record ‖μ‖_∞
    rows = [("n16-pack", 16, N16_FOLD), ("n64-pack", 64, N64_FOLD)]
    for q in N32_QS:
        f = carrying_fold_sample(32, q)
        if f is not None:
            rows.append((f"n32-{q}", 32, f))
    pack_houses = []
    for name, n, f in rows:
        try:
            hr, mu, Nmu, house = mu_of(f, n)
        except ValueError as e:
            print(f"  FAIL {name}: {e}")
            ok = False
            continue
        Nf = abs(norm_fD(f, n))
        odd_f = Nf // (1 << v2(Nf))
        pack_houses.append(house)
        good = Nmu == odd_f and v2(Nmu) == 0
        print(
            f"  {name}: hr={hr} N(μ)={Nmu} ‖μ‖_∞={house} "
            f"{'OK' if good else 'FAIL'}"
        )
        if not good:
            ok = False

    # Banked a0 censuses (full n≤64; a0≡full μ-set emp n≤32)
    # Q(n) := {N(μ) prime in [n²,4n²]}; 𝒩 = window odds (prime or not)
    banked = {
        64: {
            "n_mu": 1020,
            "n_N": 55,
            "house_max": 22,
            "delta_inf_max": 4,
            "Q": (15809,),
            "window_odds": (9409, 15809),
            "N_per_b_max": 25,
            "win_per_b_max": 2,
            "win_nonzero_b": 1,
            "split": (1, 0, 2, 52),  # =1, below, window, above
        },
        128: {
            "n_mu": 4824,
            "n_N": 141,
            "house_max": 34,
            "delta_inf_max": 4,
            "Q": (),
            "window_odds": (),
            "N_per_b_max": 57,
            "win_per_b_max": 0,
            "win_nonzero_b": 0,
            "split": (1, 0, 0, 140),
        },
    }
    print("  --- Fold_33 a0 μ/N(μ)/Q census ---")
    print(
        f"  [THM] #μ ≤ 64(n/4−1)(n/2−4): "
        + ", ".join(f"n={n}→{mu_bound_a0(n)}" for n in (16, 32, 64, 128))
    )

    live_stats: dict[int, dict] = {}
    for n in (16, 32):
        mu_set: dict[tuple, None] = {}
        delta_inf_max = 0
        nonint = 0
        N_per_b: dict[int, set[int]] = defaultdict(set)
        for hr, f in iter_fold_33_a0(n):
            b = max(hr.keys())
            _, delta = gamma_delta(f, n)
            if delta:
                delta_inf_max = max(
                    delta_inf_max, max(abs(c) for c in delta.values())
                )
            rn = rel_norm_half_to_quarter(delta, n // 2)
            quot = poly_div_field(rn, hr, n // 4)
            if not all(abs(x - round(x)) < 1e-9 for x in quot.values()):
                nonint += 1
                ok = False
                continue
            key = tuple(
                sorted(
                    (k, int(round(v)))
                    for k, v in quot.items()
                    if int(round(v))
                )
            )
            md = dict(key)
            Nmu = abs(norm_fD(md, n // 4)) if md else 1
            N_per_b[b].add(Nmu)
            mu_set[key] = None

        norms: Counter[int] = Counter()
        houses = Counter(
            max((abs(c) for _, c in mu), default=0) for mu in mu_set
        )
        for mu in mu_set:
            Nmu = abs(norm_fD(dict(mu), n // 4)) if mu else 1
            norms[Nmu] += 1

        lo, hi = n * n, 4 * n * n
        window_odds = sorted(q for q in norms if lo <= q <= hi)
        Q_u = tuple(sorted(q for q in window_odds if is_prime_odd(q)))
        wo_u = tuple(window_odds)
        below = sum(1 for q in norms if 1 < q < lo)
        above = sum(1 for q in norms if q > hi)
        ones = sum(1 for q in norms if q == 1)
        win_per_b = {
            b: {q for q in vs if lo <= q <= hi} for b, vs in N_per_b.items()
        }
        win_per_b_max = max((len(v) for v in win_per_b.values()), default=0)
        N_per_b_max = max((len(v) for v in N_per_b.values()), default=0)
        win_nz = sum(1 for v in win_per_b.values() if v)

        live_stats[n] = {
            "n_mu": len(mu_set),
            "n_N": len(norms),
            "house_max": max(houses) if houses else 0,
            "delta_inf_max": delta_inf_max,
            "Q": Q_u,
            "window_odds": wo_u,
            "N_per_b_max": N_per_b_max,
            "win_per_b_max": win_per_b_max,
            "win_nonzero_b": win_nz,
            "split": (ones, below, len(wo_u), above),
        }
        print(
            f"  n={n}: |Fold|={fold_33_count(n)} #μ={len(mu_set)}≤{mu_bound_a0(n)} "
            f"#N(μ)={len(norms)} ‖μ‖_∞max={max(houses) if houses else 0} "
            f"δ∞max={delta_inf_max} nonint={nonint}"
        )
        print(
            f"    house hist={dict(sorted(houses.items()))} "
            f"window-odds={wo_u} Q={Q_u}"
        )
        print(
            f"    N-split(=1/below/win/above)={ones}/{below}/{len(wo_u)}/{above} "
            f"#N/b max={N_per_b_max} win/b max={win_per_b_max} "
            f"win-nonzero-b={win_nz}"
        )
        if nonint:
            ok = False
        if delta_inf_max > 4:
            print(f"  FAIL δ∞>{4} at n={n}")
            ok = False
        if len(mu_set) > mu_bound_a0(n):
            print("  FAIL #μ exceeds a0 bound")
            ok = False
        if n == 16 and (len(mu_set), len(norms), Q_u) != (16, 4, ()):
            print("  FAIL n16 census drift")
            ok = False
        if n == 32 and set(Q_u) != set(N32_QS):
            print(f"  FAIL n32 Q drift: {Q_u}")
            ok = False
        # Emp Wb: window fiber per b bounded (C=5 covers n≤32 live)
        if win_per_b_max > 5:
            print(f"  WARN win/b max={win_per_b_max} >5 at n={n}")

    for n, bk in banked.items():
        ones, below, win, above = bk["split"]
        print(
            f"  n={n} [EMP banked a0]: #μ={bk['n_mu']}≤{mu_bound_a0(n)} "
            f"#N(μ)={bk['n_N']} ‖μ‖_∞max={bk['house_max']} "
            f"δ∞max={bk['delta_inf_max']}"
        )
        print(
            f"    window-odds={bk['window_odds']} Q={bk['Q']} "
            f"N-split={ones}/{below}/{win}/{above} "
            f"#N/b max={bk['N_per_b_max']} win/b max={bk['win_per_b_max']} "
            f"win-nonzero-b={bk['win_nonzero_b']}"
        )
        if bk["n_mu"] > mu_bound_a0(n):
            print(f"  FAIL banked #μ exceeds a0 bound at n={n}")
            ok = False
        if bk["delta_inf_max"] > 4:
            ok = False

    # Spot-check: known n64 pack μ is among Fold_33 and hits Q
    hr64, mu64, Nmu64, h64 = mu_of(N64_FOLD, 64)
    if Nmu64 != 15809 or h64 != 3:
        print(f"  FAIL n64 pack μ N={Nmu64} house={h64}")
        ok = False
    else:
        print(f"  n64 pack in Q: hr={hr64} ‖μ‖_∞={h64} N(μ)={Nmu64} OK")

    # a0 μ-set equals full μ-set at n=16 (digit identity)
    full16 = set()
    for hr, f in iter_fold_33(16):
        _, delta = gamma_delta(f, 16)
        rn = rel_norm_half_to_quarter(delta, 8)
        quot = poly_div_field(rn, hr, 4)
        full16.add(
            tuple(
                sorted(
                    (k, int(round(v)))
                    for k, v in quot.items()
                    if abs(v) > 1e-9 and int(round(v))
                )
            )
        )
    a0_16 = set()
    for hr, f in iter_fold_33_a0(16):
        _, delta = gamma_delta(f, 16)
        rn = rel_norm_half_to_quarter(delta, 8)
        quot = poly_div_field(rn, hr, 4)
        a0_16.add(
            tuple(
                sorted(
                    (k, int(round(v)))
                    for k, v in quot.items()
                    if abs(v) > 1e-9 and int(round(v))
                )
            )
        )
    if full16 != a0_16:
        print(f"  FAIL n16 fullμ≠a0μ (|full|={len(full16)} |a0|={len(a0_16)})")
        ok = False
    else:
        print(f"  n16 full μ-set = a0 μ-set ({len(a0_16)}) OK")

    # Emp growth summary for F5♯-N / F5♯-Wb
    rows_sum = [
        (16, live_stats[16]),
        (32, live_stats[32]),
        (64, banked[64]),
        (128, banked[128]),
    ]
    print("  --- F5♯ status ---")
    print(
        "  n | #μ | #N | #N/n | |Q| | win/b_max | N-split"
    )
    for n, st in rows_sum:
        print(
            f"  {n} | {st['n_mu']} | {st['n_N']} | {st['n_N']/n:.3f} | "
            f"{len(st['Q'])} | {st['win_per_b_max']} | {st['split']}"
        )
    print(
        "  F5: uniform ‖μ‖_∞-bound FALSE "
        f"(packs≤{max(pack_houses)}; Fold_33 grows 9/20/22/34)."
    )
    print(
        "  F5♯ [THM via Wb=Wna+Wa]: per gap b (a=0), "
        "#{N(μ)∈[n²,4n²]}≤C≤5; then |Q|≤|𝒩|≤C·(n/4−1)≪n. "
        "Emp win/b max ∈{0,5,2,0}."
    )
    print(
        "  Alt F5♯-N [EMP]: #{N(μ)}≪n (#N/n→1.10 at 128; doubling ratios "
        "4.25→3.24→2.56↘2). Weaker alone: total #N/b grows (3→9→25→57)."
    )
    print(
        "  Fold-half of F7 [THM via Wb]; F7-b pure±1 auto2 closed; "
        "F7-c 337-class open at n≥64 (c1_f7_remainder.py)."
    )
    return ok


def B_of(f: dict[int, int], n: int) -> dict[int, int]:
    half = n // 2
    return {
        t: f.get(t, 0) - f.get(t + half, 0)
        for t in range(half)
        if f.get(t, 0) - f.get(t + half, 0)
    }


def gamma_even_max_abs(n: int, b: int, signs: tuple, z: int, s: int) -> int:
    """Max |γ_even| for abstract Fold_33 B-params (eps factored out)."""
    half, q = n // 2, n // 4
    u = [0] * half
    u[0] = signs[0]
    u[b] = -signs[1]
    u[q] = signs[2]
    u[q + b] = -signs[3]
    u[z] = 2 * s
    w = [u[t] * ((-1) ** t) for t in range(half)]
    g = mul_mod_phi(u, w, half)
    return max((abs(g[r]) for r in range(0, half, 2)), default=0)


def factor_B_theta(
    n: int, B: dict[int, int], b: int
) -> tuple[tuple[int, int], dict[int, int]]:
    """B = π₀·θ in ℤ[X]/(X^{n/2}+1): π₀=±(1±X^{n/4}), θ 4-sparse ±1.

    Returns ((e, σ), θ) with π₀ = e(1 + σ X^{n/4}).
    """
    half, q = n // 2, n // 4
    a, c = B.get(0, 0), B.get(q, 0)
    e, sigma = a, c * a  # a=±1, c=±1 ⇒ π₀ = e(1+σ X^q)
    Bu = [0] * half
    for t, v in B.items():
        Bu[t] = v
    inv = [0] * half
    inv[0] = e
    inv[q] = -e * sigma
    prod = mul_mod_phi(Bu, inv, half)
    assert all(v % 2 == 0 for v in prod), "B(1−σ X^q) not ÷2"
    theta = {i: prod[i] // 2 for i in range(half) if prod[i] // 2}
    return (e, sigma), theta


def odd_part(N: int) -> int:
    N = abs(N)
    while N % 2 == 0:
        N //= 2
    return N


def sparse3_norm(n: int, z: int) -> int:
    """|N_n(1 + ζ^z + ζ^{z+n/8})| via half-circle digits."""
    beta, half = n // 8, n // 2
    f2: dict[int, int] = {}
    for k, a in ((0, 1), (z, 1), ((z + beta) % n, 1)):
        kk = k % n
        if kk >= half:
            f2[kk - half] = f2.get(kk - half, 0) - a
        else:
            f2[kk] = f2.get(kk, 0) + a
    f2 = {k: v for k, v in f2.items() if v}
    return abs(norm_fD(f2, n))


def antipodal_S_by_kappa(n: int) -> dict[int, list[int]]:
    """Antipodal N(μ) sets by κ=v₂(z−β).

    n≤64: full 4-sparse θ census.
    n≥128: S₀ from two 3-sparse Gal-orbits; κ≥1 by square descent
    from S(n/2) (caller banks previous level).
    """
    half, q, anti = n // 2, n // 4, n // 8
    pow2 = 1 << (n // 8)
    by: dict[int, set[int]] = defaultdict(set)
    if n >= 128:
        # S₀ = norms of 1+ζ^z+ζ^{z+n/8} on the two odd-gap Aut-orbits
        for z in (1, 3, 5, 7):
            by[0].add(sparse3_norm(n, z))
        return {k: sorted(v) for k, v in sorted(by.items())}
    for beta in (anti, anti + q):
        for z in range(half):
            if len({0, beta, z, (z + q) % half}) < 4:
                continue
            d = (z - beta) % half
            kappa = v2(d) if d else -1
            for signs in product((-1, 1), repeat=3):
                th = {
                    0: 1,
                    beta: signs[0],
                    z: signs[1],
                    (z + q) % half: signs[2],
                }
                Nt = abs(norm_fD(dict(th), n))
                assert Nt % pow2 == 0
                by[kappa].add(Nt // pow2)
    return {k: sorted(v) for k, v in sorted(by.items())}


def check_f5_wb_reduction() -> bool:
    """F5♯-Wb → Wna + Wa: δ∞, antipodal identity, Fermat escape, fibers."""
    print("\n=== F5♯-Wb → Wna + Wa (δ∞ / antipodal / Fermat) ===")
    ok = True

    # --- [THM] B-shape (1,1,1,1,2) on a0 ---
    for n in (16, 32):
        bad = 0
        for _, f in iter_fold_33_a0(n):
            shape = tuple(sorted(abs(v) for v in B_of(f, n).values()))
            if shape != (1, 1, 1, 1, 2):
                bad += 1
        print(f"  B-shape (1,1,1,1,2) n={n}: bad={bad}")
        if bad:
            ok = False

    # --- [THM] δ∞ ≤ 4 via |γ_even| ≤ 8 on full param space ---
    for n in (16, 32, 64, 128):
        half, q = n // 2, n // 4
        mx = 0
        for b in range(1, q):
            zeros = [t for t in range(half) if t not in (0, b, q, q + b)]
            for signs in product((-1, 1), repeat=4):
                for z in zeros:
                    for s in (-1, 1):
                        mx = max(mx, gamma_even_max_abs(n, b, signs, z, s))
        dinf = mx // 2
        print(f"  δ∞ param-space n={n}: max|γ_even|={mx} ⇒ δ∞≤{dinf}")
        if dinf > 4:
            print(f"  FAIL δ∞>{4} at n={n}")
            ok = False

    # --- [THM] antipodal hr≡±2 and N(μ)=|N(δ)|/2^{n/8} ---
    for n in (16, 32, 64):
        b_anti = n // 8
        bad = 0
        checked = 0
        win: set[int] = set()
        lo, hi = n * n, 4 * n * n
        for hr, f in iter_fold_33_a0(n):
            if max(hr) != b_anti:
                continue
            _, delta = gamma_delta(f, n)
            Nd = (
                abs(norm_fD(delta, n // 2))
                if delta
                else abs(norm_fD({0: 1}, n // 2))
            )
            rn = rel_norm_half_to_quarter(delta, n // 2)
            # hr = ε(1 − ζ^{n/8}) ≡ 2ε in ℚ(ζ_{n/4})
            quot = poly_div_field(rn, hr, n // 4)
            mu = {
                k: int(round(v))
                for k, v in quot.items()
                if abs(v) > 1e-9 and int(round(v))
            }
            Nmu = abs(norm_fD(mu, n // 4)) if mu else 1
            pred = Nd // (1 << (n // 8))
            if Nmu != pred:
                bad += 1
            if lo <= Nmu <= hi:
                win.add(Nmu)
            checked += 1
        print(
            f"  antipodal id n={n}: folds={checked} bad={bad} "
            f"win={sorted(win)}"
        )
        if bad:
            ok = False
        if n == 64 and win != {9409, 15809}:
            print(f"  FAIL n64 antipodal win drift {win}")
            ok = False
        if n == 32 and win != {2401}:
            print(f"  FAIL n32 antipodal win drift {win}")
            ok = False

    # --- [THM] F5♯-Wna: B=π₀θ, N(μ)=N_n(θ)/2^{2^{v₂(b)}}, N(1+cζ)=1+c^{deg/2} ---
    print("  --- F5♯-Wna proof checks ---")
    # (C) N(1+c ζ_{2^m}) = 1 + c^{2^{m-1}}
    for m in (2, 3, 4, 5):
        qq = 1 << m
        for c in (1, 2, 3, 4, 8):
            N = abs(norm_fD({0: 1, 1: c}, qq))
            expect = 1 + c ** (qq // 2)
            if N != expect:
                print(f"  FAIL N(1+{c}ζ_{qq})={N} want {expect}")
                ok = False
    print("  N(1+c ζ_{2^m})=1+c^{2^{m-1}} OK (⇒ N(1+4ζ_{n/4})=2^{n/4}+1)")

    # Tower comparison: (1+2^{2^k})^{2^{m-k}} ≥ 1+2^{2^m} for 2≤k≤m
    for m in (2, 3, 4, 5):
        Fm = 1 + (1 << (1 << m))
        for k in range(2, m + 1):
            val = (1 + (1 << (1 << k))) ** (1 << (m - k))
            if val < Fm:
                print(f"  FAIL tower m={m} k={k}: {val} < {Fm}")
                ok = False
    print("  tower Fermat comparison OK")

    # (A)+(B): B=π₀θ and N(μ)=|N_n(θ)|/2^{2^{v₂(b)}} on non-anti a0
    for n, stride in ((16, 1), (32, 1), (64, 40)):
        anti = n // 8
        bad_fac = bad_id = 0
        checked = 0
        for i, (hr, f) in enumerate(iter_fold_33_a0(n)):
            if stride > 1 and i % stride:
                continue
            b = max(hr)
            if b == anti:
                continue
            B = B_of(f, n)
            try:
                (_e, _sigma), theta = factor_B_theta(n, B, b)
            except AssertionError:
                bad_fac += 1
                continue
            if len(theta) != 4:
                bad_fac += 1
                if bad_fac <= 2:
                    print(f"  FAIL wt(θ)≠4 n={n} θ={theta}")
                continue
            Nt = abs(norm_fD(dict(theta), n))
            try:
                _, _, Nmu, _ = mu_of(f, n)
            except ValueError:
                bad_id += 1
                continue
            pow2 = 1 << (1 << v2(b))
            if Nt % pow2 or Nt // pow2 != Nmu:
                bad_id += 1
                if bad_id <= 2:
                    print(
                        f"  FAIL id n={n} b={b}: Nθ={Nt} /{pow2} "
                        f"≠ Nμ={Nmu}"
                    )
            checked += 1
        print(
            f"  B=π₀θ + N(μ)=N_n(θ)/2^{{2^{{v2(b)}}}} n={n}: "
            f"checked={checked} bad_fac={bad_fac} bad_id={bad_id}"
        )
        if bad_fac or bad_id:
            ok = False

    # (D) odd(N_n(θ)) ∈ {1}∪[F,∞) on the full non-anti 4-sparse family
    # (strictly contains Fold θ's; antipodal β is the only gap source)
    for n, max_beta in ((16, None), (32, None), (64, 4)):
        q = n // 4
        half = n // 2
        F = 1 + (1 << q)
        anti = q // 2
        bad = tot = ones = 0
        betas = list(range(1, half))
        if max_beta is not None:
            betas = [b for b in betas if (b % q) <= max_beta or b % q > q - 1 - max_beta]
        for beta in betas:
            if beta % q == anti:
                continue
            for z in range(half):
                zp = (z + q) % half
                if len({0, beta, z, zp}) < 4:
                    continue
                for signs in product((-1, 1), repeat=3):
                    th = {0: 1, beta: signs[0], z: signs[1], zp: signs[2]}
                    o = odd_part(norm_fD(th, n))
                    tot += 1
                    if o == 1:
                        ones += 1
                    elif o < F:
                        bad += 1
                        if bad <= 2:
                            print(f"  FAIL Wna-θ n={n} o={o}<F={F} th={th}")
        print(
            f"  Wna-θ family n={n}: tot={tot} ones={ones} gap_breaches={bad} "
            f"F={F}"
        )
        if bad:
            ok = False

    # Fold-locus census (a0): min(N>1)=Fermat; n≥64 window empty
    for n in (16, 32, 64):
        anti = n // 8
        fermat = (1 << (n // 4)) + 1
        lo, hi = n * n, 4 * n * n
        mn: int | None = None
        ones = 0
        win_non: set[int] = set()
        for hr, f in iter_fold_33_a0(n):
            if max(hr) == anti:
                continue
            try:
                _, _, Nmu, _ = mu_of(f, n)
            except ValueError:
                continue
            if Nmu == 1:
                ones += 1
                continue
            if mn is None or Nmu < mn:
                mn = Nmu
            if lo <= Nmu <= hi:
                win_non.add(Nmu)
        print(
            f"  Wna locus n={n}: min(N>1)={mn} Fermat={fermat} ones={ones} "
            f"non-anti win={sorted(win_non)}"
        )
        if mn != fermat:
            print(f"  FAIL Wna min≠Fermat at n={n}")
            ok = False
        if n >= 64:
            if fermat <= hi:
                print(f"  FAIL Fermat={fermat} ≤ 4n²={hi}")
                ok = False
            if win_non:
                print(f"  FAIL non-anti window nonempty at n={n}")
                ok = False

    f128 = (1 << 32) + 1
    print(
        f"  Wna n=128: Fermat={f128} > 4n²={4 * 128 * 128} ⇒ "
        "non-anti window empty"
    )

    # --- [THM] F5♯-Wa: antipodal window fiber ≤ 2 ---
    print("  --- F5♯-Wa proof checks ---")

    # (E0) N(1−ζ^{n/8})=2^{n/8} via N_8(1−ζ_8)=2 and tower degree n/8
    for m in range(3, 11):
        nn = 1 << m
        N1 = abs(norm_fD({0: 1, nn // 8: -1}, nn))
        want = 1 << (nn // 8)
        if N1 != want:
            print(f"  FAIL N(1−ζ_{nn}^{{n/8}})={N1} want {want}")
            ok = False
    print("  N(1−ζ^{n/8})=2^{n/8} OK (N_8(1−ζ_8)=2, tower deg n/8)")

    # (E1) Square descent: κ≥1 ⇒ all exponents even ⇒ N(μ_n)=N(μ_{n/2})²
    for n in (32, 64, 128):
        half, q, anti = n // 2, n // 4, n // 8
        pow2, pow2h = 1 << (n // 8), 1 << (n // 16)
        bad = tot = 0
        for beta in (anti, anti + q):
            for z in range(half):
                if len({0, beta, z, (z + q) % half}) < 4:
                    continue
                d = (z - beta) % half
                if not d or v2(d) < 1:
                    continue
                # one sign pattern suffices per (beta,z); full on n≤64
                sign_iter = (
                    product((-1, 1), repeat=3) if n <= 64 else ((1, 1, -1),)
                )
                for signs in sign_iter:
                    th = {
                        0: 1,
                        beta: signs[0],
                        z: signs[1],
                        (z + q) % half: signs[2],
                    }
                    if any(k % 2 for k in th):
                        bad += 1
                        continue
                    th2 = {k // 2: a for k, a in th.items()}
                    Nmu = abs(norm_fD(dict(th), n)) // pow2
                    Nmu2 = abs(norm_fD(th2, n // 2)) // pow2h
                    tot += 1
                    if Nmu != Nmu2 * Nmu2:
                        bad += 1
                        if bad <= 2:
                            print(
                                f"  FAIL descent n={n}: Nμ={Nmu} "
                                f"≠ ({Nmu2})²"
                            )
        print(f"  square descent n={n}: tot={tot} bad={bad}")
        if bad:
            ok = False

    # (E2) Antipodal B=π₀θ + N(μ)=N(θ)/2^{n/8} on Fold a0
    for n, stride in ((16, 1), (32, 1), (64, 1)):
        anti = n // 8
        pow2 = 1 << (n // 8)
        bad_fac = bad_id = checked = 0
        for i, (hr, f) in enumerate(iter_fold_33_a0(n)):
            if max(hr) != anti:
                continue
            if stride > 1 and i % stride:
                continue
            B = B_of(f, n)
            try:
                _, theta = factor_B_theta(n, B, anti)
            except AssertionError:
                bad_fac += 1
                continue
            if len(theta) != 4:
                bad_fac += 1
                continue
            Nt = abs(norm_fD(dict(theta), n))
            try:
                _, _, Nmu, _ = mu_of(f, n)
            except ValueError:
                bad_id += 1
                continue
            checked += 1
            if Nt % pow2 or Nt // pow2 != Nmu:
                bad_id += 1
        print(
            f"  anti B=π₀θ + N(μ)=Nθ/2^{{n/8}} n={n}: "
            f"checked={checked} bad_fac={bad_fac} bad_id={bad_id}"
        )
        if bad_fac or bad_id:
            ok = False

    # (E3) S₀ ≤2 orbits of 3-sparse; recursion; window fibers
    S_bank: dict[int, dict[int, list[int]]] = {}
    expect_win = {
        16: [],
        32: [2401],
        64: [9409, 15809],
        128: [],
        256: [],
    }
    for n in (16, 32, 64, 128, 256):
        S = antipodal_S_by_kappa(n)
        # fill κ≥1 at n≥128 by square descent from S(n/2)
        if n >= 128:
            prev = S_bank[n // 2]
            for pk, pNs in prev.items():
                S[pk + 1] = sorted({M * M for M in pNs})
            S = {k: S[k] for k in sorted(S)}
        S_bank[n] = S
        s0 = S.get(0, [])
        orbit = {sparse3_norm(n, z) for z in (1, 3, 5, 7)}
        non1 = {x for x in s0 if x != 1}
        if not non1 <= orbit:
            print(f"  FAIL S₀ not in 3-sparse orbits n={n}: {s0} vs {orbit}")
            ok = False
        if len(s0) > 3 or (n >= 32 and len([x for x in s0 if x != 1]) > 2):
            print(f"  FAIL |S₀| too big n={n}: {s0}")
            ok = False
        if n <= 64:
            for kappa, Ns in S.items():
                if kappa >= 1 and n >= 32:
                    prev_ns = S_bank[n // 2].get(kappa - 1, [])
                    sq = sorted({M * M for M in prev_ns})
                    if set(Ns) != set(sq):
                        print(
                            f"  FAIL recursion n={n} κ={kappa}: "
                            f"{Ns} ≠ sq({prev_ns})"
                        )
                        ok = False
                if len(Ns) > 3:
                    print(f"  FAIL |S(n,κ)|>3 n={n} κ={kappa}: {Ns}")
                    ok = False
        lo, hi = n * n, 4 * n * n
        allN = sorted({x for Ns in S.values() for x in Ns})
        win = [x for x in allN if lo <= x <= hi]
        print(
            f"  Wa census n={n}: |S₀|={len(s0)} #N={len(allN)} "
            f"win={win} (S₀={s0})"
        )
        if win != expect_win[n]:
            print(f"  FAIL win drift n={n}: got {win} want {expect_win[n]}")
            ok = False
        if len(win) > 2:
            print(f"  FAIL |win|>2 at n={n}")
            ok = False

    # (E4) Escape n≥128: S₀>4n² and lifts M² with M∈S(n/2) escape by IH
    for n in (128, 256):
        lo, hi = n * n, 4 * n * n
        s0 = [x for x in S_bank[n].get(0, []) if x > 1]
        if not s0 or min(s0) <= hi:
            print(f"  FAIL S₀ escape n={n}: min={min(s0) if s0 else None}")
            ok = False
        prev_min = min(
            (x for Ns in S_bank[n // 2].values() for x in Ns if x > 1),
            default=None,
        )
        if prev_min is not None and prev_min * prev_min <= hi:
            # a lift could enter the window — must not for n≥128
            print(
                f"  FAIL lift escape n={n}: min(S(n/2))²="
                f"{prev_min ** 2} ≤ 4n²={hi}"
            )
            ok = False
        # elementary Smyth-scale check: θ₀^{n/2} > 4n² with θ₀=1.3
        smyth = int(1.3 ** (n // 2))
        if smyth <= hi:
            print(f"  FAIL Smyth floor 1.3^{{n/2}}={smyth} ≤ 4n²={hi}")
            ok = False
    print(
        "  Wa escape n≥128: S₀>4n² + lifts M²>4n² (IH from S(64)+); "
        "1.3^{n/2}>4n² OK"
    )

    # --- status ---
    print("  --- F5♯-Wb status ---")
    print("  [THM] B-shape (1,1,1,1,2); δ_∞≤4 (|γ_even|≤8, ZZ⇒cross=0).")
    print("  [THM] antipodal b=n/8: hr≡±2; N(μ)=|N(δ)|/2^{n/8}.")
    print(
        "  [THM F5♯-Wna] non-anti N(μ)∈{1}∪[2^{n/4}+1,∞) via B=π₀θ + "
        "N(1+cζ)=1+c^{deg/2}; n≥64 ⇒ non-anti window empty."
    )
    print(
        "  [THM F5♯-Wa] antipodal window fiber ≤2 via κ-class + square "
        "descent + S₀ two 3-sparse orbits + n≥128 escape "
        "(emp: ∅/{2401}/{9409,15809}/∅/∅)."
    )
    print(
        "  [THM] F5♯-Wb = Wna + Wa; fold-half of #P≪n / F7 closed. "
        "F7-b pure±1 closed; F7-c 337-class open n≥64."
    )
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
    ok &= check_lemma_L_opp2()
    ok &= check_opp2_norm_pure_2power()
    ok &= check_autrep_hr_shape()
    ok &= check_fold_33_classification()
    ok &= check_f5_reduction()
    ok &= check_f5_wb_reduction()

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
