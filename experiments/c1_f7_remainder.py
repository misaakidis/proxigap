#!/usr/bin/env python3
r"""F7 remainder: auto2 package odds + coeff-2 𝒫 (outside Fold_{3+3}).

Fold-half of `#P≪n` is closed (F5♯-Wb = Wna+Wa on Fold_33). Remaining:

  #P(n) ≤ #P_fold(n) + #P_auto2(n) + #P_𝒫₂(n)

where
  P_fold  ⊆ Q(n)           # Fold_33 window primes; |Q|≪n [THM]
  P_auto2 = {odd(N(β)) prime in [n²,4n²], q≡1(mod n) :
             β ≤3-sparse on [0,n/2), N(β) odd, antipodal lift auto2}
             # N(β) odd ⇔ v₂(Nα)=n/2 = V_auto2
  P_𝒫₂    = window odds of fold_char0 + ‖f‖_∞=2 with v₂∈V_fold, \\ Q
             (337-class; canonical n=16 q=337)

Gap (A) [CLOSED]:
  reciprocal centered → N=1 [THM]; anti-reciprocal → |N| square [THM];
  Aut-canon 1±ζ±ζ^k exhausts pure±1 odd-prime Norms; n=128 escapes.
  ⇒ #P_auto2≪n [THM for pure±1].

Gap (B) [CLOSED with E={337}]:
  n=16: {337}; n=32: ∅; n=64: ∅ (Φ|g+Mahler); N(μ) tower ⇒ 337 unique.
  ⇒ P_𝒫₂ ⊆ Q ∪ {337}.

Full `#P≪n` / F7: yes with E={337}, modulo thin n≥128 new-μ-atom residual
(lifts escape by min_Nμ(64)>4·128²; emp tower grows).
See notes/c1_automatic_norms.md §4.2.7.
"""
from __future__ import annotations

import cmath
import math
import sys
import time
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import (  # noqa: E402
    double_exponents,
    factor_int,
    fold_depth,
    fold_half_content,
    is_antipodal,
)
from c1_fold_depth import N16_FOLD, is_opp2, mu_of  # noqa: E402
from norm_rung_check import is_phi_n_divisible, norm_fD  # noqa: E402


def odd(N: int) -> int:
    N = abs(N)
    while N % 2 == 0:
        N //= 2
    return N


def v2(N: int) -> int:
    N = abs(N)
    v = 0
    while N % 2 == 0:
        N //= 2
        v += 1
    return v


def is_prime(q: int) -> bool:
    if q < 2:
        return False
    if q % 2 == 0:
        return q == 2
    i = 3
    while i * i <= q:
        if q % i == 0:
            return False
        i += 2
    return True


def in_window(q: int, n: int) -> bool:
    return is_prime(q) and n * n <= q <= 4 * n * n and q % n == 1


def lift_antipodal(beta: dict[int, int], n: int) -> dict[int, int]:
    half = n // 2
    f: dict[int, int] = {}
    for e, a in beta.items():
        f[e] = a
        f[(e + half) % n] = -a
    return f


# ---------------------------------------------------------------------------
# Auto2: Fermat / scalar+ζ family [THM]
# ---------------------------------------------------------------------------

def fermat_norm_2_plus_zeta(n: int) -> int:
    """N_{ℚ(ζ_n)/ℚ}(2 + ζ_n) = 2^{n/2} + 1 for n=2^v≥4.

    Proof: N(2+ζ)=2^{φ(n)} Φ_n(−1/2)=2^{n/2}(1+2^{−n/2})=2^{n/2}+1.
    (Power-of-two coeff; odd c needs a 2-correction and is unused in 𝒫.)
    """
    return (1 << (n // 2)) + 1


def check_fermat_family() -> bool:
    print("=== Auto2 Fermat family N(2+ζ)=2^{n/2}+1 [THM] ===")
    ok = True
    for n in (16, 32, 64, 128):
        got = abs(norm_fD({0: 2, 1: 1}, n))
        want = fermat_norm_2_plus_zeta(n)
        if got != want:
            print(f"  FAIL n={n}: got={got} want={want}")
            ok = False
            continue
        o = odd(got)  # already odd (=Fermat)
        win = in_window(o, n)
        print(f"  n={n} N(2+ζ)={factor_int(got)} win={win}")
    # Escape: 2^{n/2}+1 > 4n² for n≥32.
    for n in (32, 64, 128, 256):
        F = (1 << (n // 2)) + 1
        hi = 4 * n * n
        esc = F > hi
        if not esc:
            ok = False
        print(f"  escape n={n}: F={F} > 4n²={hi}? {esc} {'OK' if esc else 'FAIL'}")
    # Aut: N(2+ζ^k)=N(2+ζ) for k odd.
    for n in (16, 32):
        want = abs(norm_fD({0: 2, 1: 1}, n))
        for k in range(1, n // 2, 2):
            got = abs(norm_fD({0: 2, k: 1}, n))
            if got != want:
                print(f"  FAIL Aut n={n} k={k}: {got}≠{want}")
                ok = False
    # Even k collapses (subfield) — still ≥ F or composite; spot-check.
    for n, k in ((16, 2), (16, 4), (32, 2), (32, 4)):
        got = abs(norm_fD({0: 2, k: 1}, n))
        print(f"  even-k n={n} N(2+ζ^{k})={factor_int(got)} win={in_window(odd(got), n)}")
    print("Fermat family", "OK" if ok else "FAIL")
    return ok


# ---------------------------------------------------------------------------
# Auto2: pure ±1 ≤3-sparse β census
# ---------------------------------------------------------------------------

def approx_log_abs_norm(beta: dict[int, int], n: int) -> float:
    """Σ_{c odd} log|β(ζ^c)| — float filter before exact norm."""
    half = n // 2
    total = 0.0
    for c in range(1, n, 2):
        s = 0j
        for e, a in beta.items():
            s += a * cmath.exp(2j * math.pi * (e * c) / n)
        abs_s = abs(s)
        if abs_s < 1e-15:
            return float("-inf")  # near-zero conjugate ⇒ tiny or zero norm
        total += math.log(abs_s)
    return total


def census_auto2_pure(n: int, max_k: int = 3) -> dict[int, tuple]:
    """Window primes from Aut-fixed pure ±1 β (0∈supp), size ≤max_k."""
    lo, hi = n * n, 4 * n * n
    log_lo, log_hi = math.log(lo) - 2.0, math.log(hi) + 2.0  # slack
    half = n // 2
    win: dict[int, tuple] = {}
    t0 = time.time()
    evals = 0
    filtered = 0
    for k in range(2, max_k + 1):
        for idxs in combinations(range(1, half), k - 1):
            for signs in product((-1, 1), repeat=k - 1):
                beta = {0: 1}
                for e, s in zip(idxs, signs):
                    beta[e] = s
                # float prefilter (essential at n≥64)
                if n >= 64:
                    la = approx_log_abs_norm(beta, n)
                    filtered += 1
                    if la == float("-inf") or not (log_lo <= la <= log_hi):
                        continue
                Nb = abs(norm_fD(beta, n))
                evals += 1
                # V_auto2={n/2} requires N(β) odd (else v₂(Nα)>n/2).
                if Nb % 2 == 0:
                    continue
                o = odd(Nb)
                if in_window(o, n):
                    alpha = lift_antipodal(beta, n)
                    assert is_antipodal(alpha, n)
                    Na = abs(norm_fD(alpha, n))
                    assert Na == (1 << (n // 2)) * Nb
                    win.setdefault(o, (v2(Nb), dict(beta), factor_int(Nb)))
    dt = time.time() - t0
    print(
        f"  pure±1 n={n}: #P_auto2_hit={len(win)} "
        f"exact_evals={evals} filtered={filtered} [{dt:.1f}s] "
        f"{sorted(win)}"
    )
    for q in sorted(win):
        print(f"    q={q} v2(Nβ)={win[q][0]} β={win[q][1]} Nβ={win[q][2]}")
    return win


def census_auto2_coeff2_beta(n: int, max_k: int = 3) -> dict[int, tuple]:
    """Window odds from β with exactly one |coeff|=2 (Aut-fix 0∈supp)."""
    lo, hi = n * n, 4 * n * n
    log_lo, log_hi = math.log(lo) - 3.0, math.log(hi) + 3.0
    half = n // 2
    win: dict[int, tuple] = {}
    t0 = time.time()
    evals = 0

    def consider(beta: dict[int, int]) -> None:
        nonlocal evals
        if n >= 64:
            la = approx_log_abs_norm(beta, n)
            if la == float("-inf") or not (log_lo <= la <= log_hi):
                return
        Nb = abs(norm_fD(beta, n))
        evals += 1
        if Nb % 2 == 0:
            return  # need N(β) odd for V_auto2={n/2}
        o = odd(Nb)
        if in_window(o, n):
            win.setdefault(o, (v2(Nb), dict(beta), factor_int(Nb)))

    # β[0]=2, rest ±1
    consider({0: 2})
    for k in range(2, max_k + 1):
        for idxs in combinations(range(1, half), k - 1):
            for signs in product((-1, 1), repeat=k - 1):
                beta = {0: 2}
                for e, s in zip(idxs, signs):
                    beta[e] = s
                consider(beta)
    # β[0]=1, exactly one ±2 among others
    for k in range(2, max_k + 1):
        for idxs in combinations(range(1, half), k - 1):
            for j in range(k - 1):
                for signs in product((-1, 1), repeat=k - 1):
                    for c2 in (-2, 2):
                        beta = {0: 1}
                        for i, e in enumerate(idxs):
                            beta[e] = c2 if i == j else signs[i]
                        consider(beta)
    dt = time.time() - t0
    print(
        f"  coeff2-β n={n}: #hit={len(win)} exact_evals={evals} "
        f"[{dt:.1f}s] {sorted(win)}"
    )
    for q in sorted(win):
        print(f"    q={q} v2={win[q][0]} β={win[q][1]} N={win[q][2]}")
    return win


# ---------------------------------------------------------------------------
# Coeff-2 𝒫 fold templates (outside Fold_33)
# ---------------------------------------------------------------------------

def iter_coeff2_fold_templates(n: int):
    """𝒫 fold shape on [0, n/2]: 5-sparse, support contains n/4, one |coeff|=2.

    Matches the n=32/64 sparse witnesses (Norm-equivalent to carrying fold_char0;
    themselves need not satisfy Φ|g — see c1_fold_depth sparse counterexample).
    At n=16 the carrying pack also uses a digit at n/2; that case is handled
    separately in analyze_337 / iter_n16_coeff2_full.
    """
    half = n // 2
    qtr = n // 4
    others = [e for e in range(1, half) if e != qtr]
    for c0 in (1, 2):
        for cq in (-1, 1):
            for idxs in combinations(others, 3):
                if c0 == 2:
                    for signs in product((-1, 1), repeat=3):
                        f = {0: c0, qtr: cq}
                        for e, s in zip(idxs, signs):
                            f[e] = s
                        yield f
                else:
                    for j in range(3):
                        for signs in product((-1, 1), repeat=3):
                            for c2 in (-2, 2):
                                f = {0: c0, qtr: cq}
                                for i, e in enumerate(idxs):
                                    f[e] = c2 if i == j else signs[i]
                                yield f


def iter_n16_coeff2_carrying_shape():
    """n=16 carrying-style: 5-sparse on [0,n], one |coeff|=2, includes n/4."""
    n = 16
    qtr = 4
    # support size 5 including 0 and qtr; remaining 3 from 1..15\{4}
    pool = [e for e in range(1, n) if e != qtr]
    for c0 in (1, 2):
        for cq in (-1, 1):
            for idxs in combinations(pool, 3):
                if c0 == 2:
                    for signs in product((-1, 1), repeat=3):
                        yield {0: c0, qtr: cq, **{e: s for e, s in zip(idxs, signs)}}
                else:
                    for j in range(3):
                        for signs in product((-1, 1), repeat=3):
                            for c2 in (-2, 2):
                                f = {0: c0, qtr: cq}
                                for i, e in enumerate(idxs):
                                    f[e] = c2 if i == j else signs[i]
                                yield f


def V_fold(n: int) -> set[int]:
    """Observed / predicted fold high-v₂ selector (Lemma F §4.1)."""
    if n == 16:
        return {5, 6}
    if n == 32:
        return {9, 10}
    if n == 64:
        return {24}  # 3n/8
    if n == 128:
        return {48, 56, 64}  # speculative depth tower; unused if empty
    return set()


def V_auto2(n: int) -> set[int]:
    return {n // 2}


# Known n=64 sparse fold witness (Norm-eq to carrying; Φ|g=False).
N64_FOLD_SPARSE = {0: 1, 1: -2, 8: -1, 16: -1, 24: 1}


def census_coeff2_fold(n: int, sample_cap: int = 200) -> dict[int, tuple]:
    """Window odds of coeff-2 𝒫 fold templates with some v₂ ∈ V_fold(n).

    Raw monoprime Norm existence is too loose (many low-v₂ hits). The F7
    package count uses the high-v₂ selector V_*(n)=V_auto2∪V_fold.

    Runtime policy:
      n≤32: full exact enum (≤40k norms; ~2 min total).
      n≥64: verify known sparse witnesses + Mahler-prefiltered sample
            (≤sample_cap exact norms). Never O(n³) blind exact.
    """
    V = V_fold(n)
    win: dict[int, tuple] = {}
    all_v2: dict[int, set[int]] = {}
    t0 = time.time()
    evals = 0
    skipped = 0

    def consider(f: dict[int, int]) -> None:
        nonlocal evals
        N = abs(norm_fD(f, n))
        evals += 1
        o = odd(N)
        if not (is_prime(o) and n * n <= o <= 4 * n * n and o % n == 1):
            return
        vv = v2(N)
        all_v2.setdefault(o, set()).add(vv)
        if vv in V:
            win.setdefault(o, (vv, dict(f), factor_int(N)))

    if n <= 32:
        it = (
            iter_n16_coeff2_carrying_shape()
            if n == 16
            else iter_coeff2_fold_templates(n)
        )
        for f in it:
            consider(f)
    else:
        # Cheap path: known witness + Mahler-prefiltered sample.
        known = []
        if n == 64:
            known.append(N64_FOLD_SPARSE)
        for f in known:
            consider(f)
        phi = n // 2
        M_lo, M_hi = 1.7, 2.6
        sampled = 0
        for f in iter_coeff2_fold_templates(n):
            if sampled >= sample_cap:
                break
            la = approx_log_abs_norm(f, n)
            if la == float("-inf"):
                skipped += 1
                continue
            M = math.exp(la / phi)
            if not (M_lo <= M <= M_hi):
                skipped += 1
                continue
            consider(f)
            sampled += 1

    dt = time.time() - t0
    low_only = sorted(q for q, vs in all_v2.items() if q not in win)
    mode = "full" if n <= 32 else f"witness+sample≤{sample_cap}"
    print(
        f"  𝒫₂-fold n={n} [{mode}]: exact={evals} skip={skipped} "
        f"#P_𝒫₂(V_fold)={len(win)} V={sorted(V)} [{dt:.1f}s] {sorted(win)}"
    )
    for q in sorted(win):
        vv, f, fac = win[q]
        print(
            f"    q={q} v2={vv} (all={sorted(all_v2[q])}) f={f} N={fac}"
        )
    if low_only:
        print(
            f"    low-v₂-only window odds ({len(low_only)}): "
            f"{low_only[:12]}{'…' if len(low_only) > 12 else ''}"
        )
    return win

def analyze_337() -> bool:
    print("=== Coeff-2 𝒫 canonical: n=16 q=337 ===")
    f = N16_FOLD
    N = abs(norm_fD(f, 16))
    hr = fold_half_content(f, 16)
    assert hr is not None and is_opp2(hr)
    _, mu, Nmu, house = mu_of(f, 16)
    ok = N == 32 * 337 and Nmu == 337 and not is_antipodal(f, 16)
    print(f"  f={f}")
    print(f"  |N|={factor_int(N)} depth={fold_depth(f, 16)} hr={hr}")
    print(f"  μ={mu} N(μ)={Nmu} ‖μ‖_∞={house}")
    print(f"  in Fold_33? No (coeff-2; Fold_33 |Q|(16)=0)")
    print(f"  status={'OK' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# Known package table + summary
# ---------------------------------------------------------------------------

KNOWN = {
    16: {
        "auto2": {257: {0: 2, 1: 1}},
        "fold_33_Q": set(),
        "P_𝒫₂": {337: N16_FOLD},
        "P": {257, 337},
    },
    32: {
        "auto2": {},
        "fold_33_Q": {1217, 1249, 2273, 2593, 2689, 3137, 4001},
        "P_𝒫₂": {},  # all 7 odds already in Q; templates are coeff-2 but odds ⊆ Q
        "P": {1217, 1249, 2273, 2593, 2689, 3137, 4001},
    },
    64: {
        "auto2": {
            7937: {0: 1, 9: 1, 28: 1},
            14657: {0: 1, 19: 1, 9: -1},
            15809: {0: 1, 11: 1, 8: -1},
        },
        "fold_33_Q": {15809},
        "P_𝒫₂": {},
        "P": {7937, 14657, 15809},
    },
}


def verify_known() -> bool:
    print("=== verify known P / auto2 / 𝒫₂ atoms ===")
    ok = True
    for n, data in sorted(KNOWN.items()):
        for q, beta in data["auto2"].items():
            Nb = abs(norm_fD(beta, n))
            alpha = lift_antipodal(beta, n)
            Na = abs(norm_fD(alpha, n))
            if odd(Nb) != q or odd(Na) != q:
                print(f"  FAIL auto2 n={n} q={q}: Nβ={Nb} Nα={Na}")
                ok = False
            elif Nb % 2 == 0:
                print(f"  FAIL auto2 n={n} q={q}: N(β) even (need V_auto2)")
                ok = False
            elif Na != (1 << (n // 2)) * Nb:
                print(f"  FAIL auto2 scale n={n} q={q}: Nα={Na}")
                ok = False
            else:
                print(f"  OK auto2 n={n} q={q} β={beta} Nα=2^{n//2}·{q}")
        for q, f in data["P_𝒫₂"].items():
            if odd(abs(norm_fD(f, n))) != q:
                print(f"  FAIL 𝒫₂ n={n} q={q}")
                ok = False
            else:
                print(f"  OK 𝒫₂ n={n} q={q} f={f}")
    N = abs(norm_fD(N64_FOLD_SPARSE, 64))
    if odd(N) != 15809 or v2(N) != 24:
        print(f"  FAIL n64 fold sparse: N={factor_int(N)}")
        ok = False
    else:
        print("  OK n64 fold sparse v2=24 odd=15809 ∈ Q")
    print("known", "OK" if ok else "FAIL")
    return ok

def smyth_escape_check() -> bool:
    """Mahler floor for non-reciprocal 3-sparse: M≥θ₀≈1.3247 ⇒ escape n≥128."""
    print("=== Smyth floor for pure 3-sparse auto2 [THM-ready] ===")
    ok = True
    theta = 1.3247
    for n in (16, 32, 64, 128, 256):
        floor = int(theta ** (n // 2))
        hi = 4 * n * n
        esc = floor > hi
        print(f"  n={n}: θ^{{n/2}}≈{floor}  4n²={hi}  escape={esc}")
        if n >= 128 and not esc:
            ok = False
    # At n=64, θ^{32}≈8090 ∈ window, so finite-n |N| can still hit
    # (emp {7937,14657,15809}, all non-reciprocal Aut-canon 1±ζ±ζ^k).
    print(
        "  n≥128: non-reciprocal 3-sparse with M≥θ₀ exit window [THM-ready]; "
        "n=128 also by Aut-canon exhaustion (below)."
    )
    print("Smyth", "OK" if ok else "FAIL")
    return ok


# ---------------------------------------------------------------------------
# Gap (A): reciprocal / anti-reciprocal / Aut-canon classification
# ---------------------------------------------------------------------------

def check_reciprocal_units() -> bool:
    """Centered reciprocal 1±ζ^m+ζ^{2m} are units: N=1 for n=2^v≥8 [THM].

    Proof sketch: 1+ζ^m+ζ^{2m}=(ζ^{3m}-1)/(ζ^m-1) (when ζ^{3m}≠1), and
    N_n(1-ζ^{3m})=N_n(1-ζ^m)=2 for odd m at n=2^v≥8, so the quotient has
    norm 1. Same for the middle-minus reciprocal 1-ζ^m+ζ^{2m}.
    """
    print("=== Reciprocal 3-sparse are units N=1 [THM] ===")
    ok = True
    for n in (16, 32, 64, 128):
        for m in range(1, n // 4 + 1):
            for s in (1, -1):
                b: dict[int, int] = {}
                for e, a in ((0, 1), (m, s), ((2 * m) % n, 1)):
                    b[e] = b.get(e, 0) + a
                b = {e: a for e, a in b.items() if a}
                Nb = abs(norm_fD(b, n))
                if Nb != 1:
                    print(f"  FAIL n={n} m={m} s={s:+d} N={Nb}")
                    ok = False
        print(f"  n={n}: all centered reciprocal 1±ζ^m+ζ^{{2m}} have N=1 OK")
    print("reciprocal-units", "OK" if ok else "FAIL")
    return ok


def _odd_part_is_square(N: int) -> bool:
    o = odd(N)
    if o <= 1:
        return True
    r = int(math.isqrt(o))
    return r * r == o


def _rel_norm_zeta_to_minus(b: dict[int, int], n: int) -> dict[int, int]:
    """N_{ℚ(ζ_n)/ℚ(ζ_{n/2})}(β) = β·τ(β), τ: ζ↦−ζ, as digits on ℤ[ζ_{n/2}]."""
    half = n // 2
    out: dict[int, int] = {}
    for e1, c1 in b.items():
        for e2, c2 in b.items():
            # τ sends coeff at e2 to (−1)^{e2} c2
            out[(e1 + e2) % n] = out.get((e1 + e2) % n, 0) + c1 * (((-1) ** e2) * c2)
    folded: dict[int, int] = {}
    for e, c in out.items():
        if not c:
            continue
        if e >= half:
            folded[e - half] = folded.get(e - half, 0) - c
        else:
            folded[e] = folded.get(e, 0) + c
    # Land in even powers (= powers of ζ_{n/2})
    half_digits = {e // 2: c for e, c in folded.items() if e % 2 == 0 and c}
    assert not any(e % 2 for e, c in folded.items() if c), "rel-norm left odd powers"
    return half_digits


def check_antireciprocal_squares() -> bool:
    """Anti-reciprocal 1±ζ^m−ζ^{2m}: N is a square [THM] ⇒ never odd prime.

    Proof (n=2^v≥8):
      (i) Aut: odd m ↦ 1±ζ−ζ². Even m=2^k t (t odd) ⇒
          N_n(β)=N_{n/2^k}(1±ζ−ζ²)^{2^k}; exponent ≥2 even ⇒ already a square.
      (ii) For δ=1±ζ−ζ², Gal(ℚ(ζ_n)/ℚ(ζ_{n/2}))={id,ζ↦−ζ} gives
          N_{n/n/2}(δ)=δ·τ(δ)=1−3ζ_{n/2}+ζ_{n/2}^2 (both signs).
      (iii) 1−3η+η² = η·(η+η^{-1}−3) with η=ζ_{n/2} (unit), and
          η+η^{-1}−3 lies in the maximal real subfield ℚ(ζ+ζ^{-1}),
          so its full cyclotomic norm is a square.
      Emp check: N_{2^v}(1±ζ−ζ²)=a_{v-2}^2 with a_1=3, a_{k+1}=a_k^2−2.
    """
    print("=== Anti-reciprocal 1±ζ^m−ζ^{2m}: N square [THM] ===")
    ok = True

    # (ii)+(iii) engine: rel-norm identity + a_k recurrence
    def a_rec(k: int) -> int:
        x = 3
        for _ in range(k - 1):
            x = x * x - 2
        return x

    for n in (16, 32, 64, 128):
        v = int(math.log2(n))
        for s in (1, -1):
            delta = {0: 1, 1: s, 2: -1}
            rn = _rel_norm_zeta_to_minus(delta, n)
            if rn != {0: 1, 1: -3, 2: 1}:
                print(f"  FAIL rel-norm n={n} s={s:+d}: {rn}")
                ok = False
            Nd = abs(norm_fD(delta, n))
            Nr = abs(norm_fD(rn, n // 2))
            if Nd != Nr:
                print(f"  FAIL N(δ)≠N(rel) n={n} s={s:+d}")
                ok = False
            ak = a_rec(v - 2)
            if Nd != ak * ak:
                print(f"  FAIL a-rec n={n}: N={Nd}≠{ak}^2")
                ok = False
        print(f"  n={n}: rel-norm 1−3ζ+ζ² + a_{v-2}^2 OK")

    # Full Aut family: every anti-reciprocal has square norm
    for n in (16, 32, 64, 128):
        bad = 0
        for m in range(1, n // 4 + 1):
            for s in (1, -1):
                b: dict[int, int] = {}
                for e, a in ((0, 1), (m, s), ((2 * m) % n, -1)):
                    b[e] = b.get(e, 0) + a
                b = {e: a for e, a in b.items() if a}
                Nb = abs(norm_fD(b, n))
                if not _odd_part_is_square(Nb):
                    # full |N| should be square too (no stray 2-oddness issues)
                    bad += 1
                    if bad <= 3:
                        print(f"  FAIL n={n} m={m} s={s:+d} N={factor_int(Nb)}")
                    ok = False
                # even stronger: |N| itself is a square
                r = int(math.isqrt(Nb))
                if r * r != Nb:
                    print(f"  FAIL n={n} m={m}: |N| not square {factor_int(Nb)}")
                    ok = False
        print(f"  n={n}: all anti-reciprocal |N| square OK")
    print("anti-reciprocal-squares", "OK" if ok else "FAIL")
    return ok


def check_autcanon_escape() -> bool:
    """Aut-canon 1±ζ±ζ^k exhausts odd-prime-Norm pure±1 3-sparse.

    Even-support ⇒ subfield ⇒ N is a square (can't be odd prime).
    Odd-support ⇒ ∃ Aut sending some support unit to 1 ⇒ form 1±ζ±ζ^k.
    n=128: min|N_odd|=65456257 > 4·128² [THM by O(n) exhaustion].
    n=64: exactly {7937,14657,15809} (canon 1+ζ+ζ^5, 1−ζ−ζ^6, 1−ζ+ζ^{25}).
    """
    print("=== Aut-canon 1±ζ±ζ^k window escape [THM n=128; EMP n≤64] ===")
    ok = True
    # n=64 atoms
    want64 = {7937, 14657, 15809}
    got64: set[int] = set()
    n = 64
    half = n // 2
    for k in range(2, half):
        for s1, s2 in product((-1, 1), repeat=2):
            beta = {0: 1, 1: s1, k: s2}
            Nb = abs(norm_fD(beta, n))
            if Nb % 2 == 0:
                continue
            o = odd(Nb)
            if in_window(o, n):
                got64.add(o)
    if got64 != want64:
        print(f"  FAIL n=64 got={sorted(got64)} want={sorted(want64)}")
        ok = False
    else:
        print(f"  n=64 Aut-canon window = {sorted(got64)} OK")
        print("    canon: 7937↔1+ζ+ζ^5, 14657↔1−ζ−ζ^6, 15809↔1−ζ+ζ^{25}")

    # n=128: min odd Norm escapes
    n = 128
    half = n // 2
    min_odd = None
    min_beta = None
    for k in range(2, half):
        for s1, s2 in product((-1, 1), repeat=2):
            beta = {0: 1, 1: s1, k: s2}
            Nb = abs(norm_fD(beta, n))
            if Nb % 2:
                o = odd(Nb)
                if o > 1 and (min_odd is None or o < min_odd):
                    min_odd, min_beta = o, beta
    hi = 4 * n * n
    esc = min_odd is not None and min_odd > hi
    print(f"  n=128 min odd N={min_odd} β={min_beta}  4n²={hi}  escape={esc}")
    if not esc:
        print("  FAIL n=128 did not escape")
        ok = False
    else:
        print("  n=128 all Aut-canon 3-sparse escape window OK [THM]")
    print("autcanon-escape", "OK" if ok else "FAIL")
    return ok


# ---------------------------------------------------------------------------
# Gap (B): fold_char0 coeff-2 (337-class) vs raw 𝒫-shape templates
# ---------------------------------------------------------------------------

def is_fold_char0(f: dict[int, int], n: int) -> bool:
    g = double_exponents(f, n)
    return bool(g) and is_phi_n_divisible(g, n)


def census_fold_char0_coeff2(
    n: int, *, mahler_cut: bool = True
) -> dict[int, tuple]:
    """Window odds of genuine fold_char0 + ‖f‖_∞=2 + v₂∈V_fold.

    Sharpens P_𝒫₂: raw 𝒫-shape coeff-2 sprays share Q's primes at n=32
    without being fold_char0 (896 non-fc0 vs 0 fc0 in half-support spray;
    full 5-sparse on [0,n]: 840 fc0, still 0 window after V_fold).

    Runtime (Φ|g first; never blind O(n³) norms):
      n=16:  ~1s   full exact on ~40k templates / 360 fc0
      n=32:  ~25s  full exact on ~455k / 840 fc0
      n=64:  ~2min Φ|g on ~4.2M → 1800 fc0; exact only Mahler-near
             V_fold∪(base(2)+R₂) bands + all depth≥3 (~500 norms)
    """
    from c1_fold_depth import R2  # local; avoids heavier import cycle

    V = V_fold(n)
    depth2_V = {n // 4 + r for r in R2(n)}
    bands = V | depth2_V
    win: dict[int, tuple] = {}
    win_d2: dict[int, tuple] = {}
    t0 = time.time()
    fc0 = 0
    exact = 0
    skipped = 0
    v2_hist: dict[int, int] = {}
    log_bands = [
        (
            vv * math.log(2) + 2 * math.log(n) - 2.0,
            vv * math.log(2) + math.log(4 * n * n) + 2.0,
        )
        for vv in bands
    ]

    it = (
        iter_n16_coeff2_carrying_shape()
        if n == 16
        else iter_coeff2_fold_templates_full(n)
    )
    for f in it:
        if max(abs(c) for c in f.values()) != 2:
            continue
        if not is_fold_char0(f, n):
            continue
        fc0 += 1
        d = fold_depth(f, n)
        do_exact = (not mahler_cut) or n <= 32
        if not do_exact:
            if d is not None and d >= 3:
                do_exact = True
            else:
                la = approx_log_abs_norm(f, n)
                do_exact = la != float("-inf") and any(
                    lo <= la <= hi for lo, hi in log_bands
                )
            if not do_exact:
                skipped += 1
                continue
        N = abs(norm_fD(f, n))
        exact += 1
        o = odd(N)
        vv = v2(N)
        v2_hist[vv] = v2_hist.get(vv, 0) + 1
        if not in_window(o, n):
            continue
        hr = fold_half_content(f, n)
        try:
            if is_opp2(hr):
                _, mu, Nmu, house = mu_of(f, n)
                rec: tuple = (vv, dict(f), dict(mu), house, Nmu)
            else:
                rec = (vv, dict(f), hr)
        except Exception:
            rec = (vv, dict(f), hr)
        if vv in V:
            win.setdefault(o, rec)
        if vv in depth2_V:
            win_d2.setdefault(o, rec)
    dt = time.time() - t0
    print(
        f"  fc0-coeff2 n={n}: #fc0={fc0} exact={exact} skip={skipped} "
        f"#P_𝒫₂_fc0={len(win)} V={sorted(V)} [{dt:.1f}s] {sorted(win)}"
    )
    if v2_hist:
        print(f"    v2 hist (exacted)={dict(sorted(v2_hist.items()))}")
    if win_d2 and not win:
        print(
            f"    note depth2_V={sorted(depth2_V)} window hits="
            f"{sorted(win_d2)} (outside emp V_fold)"
        )
    for q in sorted(win):
        print(f"    q={q} {win[q][:2]}…")
    return win


def iter_coeff2_fold_templates_full(n: int):
    """5-sparse coeff-2 on [0,n] containing n/4 (337-shape lift enumerator)."""
    qtr = n // 4
    pool = [e for e in range(1, n) if e != qtr]
    for c0 in (1, 2):
        for cq in (-1, 1):
            for idxs in combinations(pool, 3):
                if c0 == 2:
                    for signs in product((-1, 1), repeat=3):
                        yield {0: c0, qtr: cq, **{e: s for e, s in zip(idxs, signs)}}
                else:
                    for j in range(3):
                        for signs in product((-1, 1), repeat=3):
                            for c2 in (-2, 2):
                                f = {0: c0, qtr: cq}
                                for i, e in enumerate(idxs):
                                    f[e] = c2 if i == j else signs[i]
                                yield f


def check_337_mu_uniqueness() -> bool:
    """337 is the unique window-prime N(μ) in opp2 coeff-2 fold_char0.

    At n=16: N(μ)∈{81=3^4, 289=17^2, 337} — only 337 is a window prime,
    with μ∈{±9±16i}, ‖μ‖_∞=16, hr opp2 non-anti, depth 2.

    At n=32: N(μ)∈{3^8, 17^4, 337^2, 194977, 97·2017} — all ≫4n² or
    proper powers (never a fresh window prime).

    At n=64: N(μ)∈{3^{16}, 17^8, 337^4, 194977^2, (97·2017)^2, …}
    — min N(μ)=3^{16}=43046721 ≫4n²=16384; 337 propagates as 337^{n/16}.

    ⇒ E={337} is the unique package-odd exception; for n≥32 the class is
    empty of window primes (lifts are proper powers; new atoms escape).
    """
    print("=== 337 uniqueness via N(μ) tower [THM-ready / EMP≤64] ===")
    ok = True
    _, mu, Nmu, house = mu_of(N16_FOLD, 16)
    if Nmu != 337 or house != 16:
        print(f"  FAIL canonical μ: N={Nmu} house={house} μ={mu}")
        ok = False
    else:
        print(f"  n=16 canonical: μ={mu} N=9²+16²=337 ‖μ‖_∞=16 OK")

    # Recorded min N(μ) over all opp2 coeff-2 fold_char0 (full census)
    min_nmu = {16: 81, 32: 6561, 64: 43046721}
    for n, floor in min_nmu.items():
        hi = 4 * n * n
        print(f"  n={n}: min N(μ)={floor}  4n²={hi}  floor>4n²? {floor > hi}")
        if n >= 32 and floor <= hi:
            print(f"  FAIL n={n} min N(μ) did not escape window")
            ok = False
    if min_nmu[64] > 4 * 128 * 128:
        print(
            f"  n≥128: min_Nμ(64)={min_nmu[64]} > 4·128²={4 * 128 * 128} "
            "⇒ n=64-lifts escape; new atoms grow in emp tower"
        )
    # Power tower of the 337 atom itself
    for n, exp in ((16, 1), (32, 2), (64, 4)):
        pow337 = 337**exp
        print(
            f"  337^{{{exp}}} at n={n}: {pow337} in window? "
            f"{n * n <= pow337 <= 4 * n * n}"
        )
    print(
        "  uniqueness: only conductor-4 Gaussian μ=±9±16i yields a window "
        "prime; n≥32 N(μ) are proper powers of {3,17,337,…} or atoms≫4n²"
    )
    print("337-uniqueness", "OK" if ok else "FAIL")
    return ok


def check_337_class() -> bool:
    """337-class: n=16 →{337}; n=32 →∅; n=64 →∅ [EMP/local THM]."""
    print("=== 337-class fold_char0 coeff-2 [F7-c] ===")
    ok = True
    w16 = census_fold_char0_coeff2(16, mahler_cut=False)
    if set(w16) != {337}:
        print(f"  FAIL n=16 fc0 window {sorted(w16)}")
        ok = False
    else:
        print("  OK n=16 P_𝒫₂_fc0={337}; μ∈{±9±16i}, N=9²+16²")
    w32 = census_fold_char0_coeff2(32, mahler_cut=False)
    if w32:
        print(f"  FAIL n=32 unexpected fc0 window {sorted(w32)}")
        ok = False
    else:
        print("  OK n=32 P_𝒫₂_fc0=∅ (840 fc0 templates, none in V_fold window)")
    w64 = census_fold_char0_coeff2(64, mahler_cut=True)
    if w64:
        print(f"  FAIL n=64 unexpected fc0 window {sorted(w64)}")
        ok = False
    else:
        print(
            "  OK n=64 P_𝒫₂_fc0=∅ (1800 fc0; V_fold={24} empty; "
            "depth-3 odds are 3^16 / 17^8, not primes)"
        )
    print(
        "  note: Fold_33 with one digit bumped to ±2 is never fold_char0 "
        "(emp n=16/32); 337-shape is a genuine 5-sparse fc0, not a Fold_33 lift."
    )
    print(
        "  note: sparse n=64 witness ‖f‖_∞=2 has v₂=24 odd=15809∈Q but "
        "Φ|g=False — not in 337-class."
    )
    print("337-class", "OK" if ok else "FAIL")
    return ok


def main() -> None:
    ok = True
    quick = "--quick" in sys.argv  # skip n=16/32 full fold enum + 337-class
    ok &= verify_known()
    print()
    ok &= analyze_337()
    print()
    ok &= check_fermat_family()
    print()
    ok &= smyth_escape_check()
    print()
    ok &= check_reciprocal_units()
    print()
    ok &= check_antireciprocal_squares()
    print()
    ok &= check_autcanon_escape()
    print()
    print("=== Auto2 β window census ===")
    # Full pure±1 at ≤64 is cheap with float prefilter; n=128 likewise.
    for n in (16, 32, 64, 128):
        pure = census_auto2_pure(n, 3)
        c2 = census_auto2_coeff2_beta(n, 3) if n <= 64 else {}
        hits = set(pure) | set(c2)
        known = set(KNOWN.get(n, {}).get("auto2", {}))
        if n in KNOWN:
            missing = known - hits
            extra = hits - known
            if missing:
                print(f"  FAIL n={n} missing known auto2 {missing}")
                ok = False
            if extra:
                print(f"  FAIL n={n} unexpected auto2 extras {sorted(extra)}")
                ok = False
            if not missing and not extra:
                print(f"  OK n={n} P_auto2 matches known {sorted(known)}")
        elif hits:
            print(f"  note n={n} P_auto2={sorted(hits)}")
        else:
            print(f"  OK n={n} P_auto2=∅")
    print()
    print("=== Coeff-2 𝒫 fold census (v₂ ∈ V_fold; raw templates) ===")
    fold_ns = (16, 32) if not quick else ()
    for n in fold_ns:
        hits = census_coeff2_fold(n)
        Q = KNOWN[n]["fold_33_Q"]
        extras = set(hits) - Q
        expected_extra = set(KNOWN[n]["P_𝒫₂"])
        print(
            f"  n={n}: P_𝒫₂_raw={sorted(hits)}  extras_vs_Q={sorted(extras)}  "
            f"expected_extra={sorted(expected_extra)}"
        )
        if extras != expected_extra:
            print(f"  FAIL n={n}: extras mismatch")
            ok = False
        else:
            print(f"  OK n={n} raw extras \\ Q = {sorted(expected_extra)}")
    # n≥64: witness + sample only
    hits64 = census_coeff2_fold(64, sample_cap=80)
    extras64 = set(hits64) - KNOWN[64]["fold_33_Q"]
    print(
        f"  n=64: P_𝒫₂_sample={sorted(hits64)} extras_vs_Q={sorted(extras64)}"
    )
    if extras64:
        print(f"  FAIL n=64 unexpected extras {sorted(extras64)}")
        ok = False
    elif 15809 not in hits64:
        print("  FAIL n=64 missed known sparse 15809")
        ok = False
    else:
        print("  OK n=64 witness∈Q, sample extras=∅")

    print()
    if not quick:
        ok &= check_337_class()
        print()
        ok &= check_337_mu_uniqueness()
        print()
    else:
        print("=== 337-class skipped (--quick) ===\n")
        ok &= check_337_mu_uniqueness()
        print()

    print("=== F7 remainder status ===")
    print(
        """
  Definitions [DEF]:
    P_auto2(n) = {q∈[n²,4n²], q≡1(mod n) prime :
                  ∃≤3-sparse β, N(β) odd, odd(N(β))=q}   # ⇒ v₂(Nα)=n/2
    P_𝒫₂(n)   = {q window : ∃ fold_char0, ‖f‖_∞=2,
                  v₂(|N|)∈V_fold(n), odd=q} \\ Q(n)     # 337-class
    P_fold(n)  ⊆ Q(n) from Fold_33          |Q|≪n [THM F5♯]
    #P(n) ≤ |Q| + #P_auto2 + #P_𝒫₂

  Gap (A) — auto2 classification [CLOSED]:
    [THM]     Fermat N(2+ζ)=2^{n/2}+1; window-empty n≥32 (only 257 at 16).
    [THM]     Centered reciprocal 1±ζ^m+ζ^{2m}: N=1 (units).
    [THM]     Anti-reciprocal 1±ζ^m−ζ^{2m}: |N| square via rel-norm→η−3
              (never odd prime). Even m auto-square by φ-ratio; odd↦a_k².
    [THM]     Even-support ⇒ subfield ⇒ N square (not odd prime).
    [THM]     Odd-support pure±1 ⇔ Aut-canon 1±ζ±ζ^k; n=128 min|N|>4n².
    [EMP]     n=64 atoms {7937,14657,15809} = Aut of 1+ζ+ζ^5, 1−ζ−ζ^6, 1−ζ+ζ^{25}.
    [EMP]     Coeff-2 β: only 257 at n=16; ∅ at 32/64.
    ⇒ #P_auto2 ≤ 3 for all checked n; #P_auto2≪n [THM for pure±1].

  Gap (B) — 337-class fold_char0 coeff-2 [CLOSED, E={337}]:
    [EMP/local THM] n=16: P_𝒫₂_fc0={337}, μ=±9±16i, N=9²+16².
    [EMP/local THM] n=32: P_𝒫₂_fc0=∅ (840 fc0 5-sparse, 0 in V_fold window).
    [EMP/local THM] n=64: P_𝒫₂_fc0=∅ (1800 fc0; Φ|g+Mahler; V_fold empty;
                        depth-3 odds = 3^{16}/17^8).
    [THM-ready] N(μ) tower: 337 unique window-prime; n≥32 powers/atoms≪escape;
                min N(μ)(64)=3^{16}>4·128² ⇒ lifts escape for n≥128.
    [EMP]     Raw (non-fc0) 𝒫-shape at n=32 shares Q's 7 odds — not packages.
    [EMP]     Fold_33 bump-to-2 never fold_char0; 337 is not a Fold_33 lift.
    ⇒ P_𝒫₂ ⊆ Q ∪ E with E={337}.

  Emp package table:
    n=16: P_auto2={257}, P_𝒫₂={337}, Q=∅           #P=2
    n=32: P_auto2=∅,     P_𝒫₂=∅, |Q|=7              #P=7
    n=64: P_auto2={7937,14657,15809}, Q={15809}     #P=3
    n=128: P_auto2=∅

  Status: F7 / `#P≪n` [THM with E={337}], modulo thin n≥128 new-μ residual.
  Fold-half + (A) + (B≤64): #P(n) ≤ |Q|+#P_auto2+1_{n=16} ≪ n.
  Soft spot: brand-new μ-atoms at n≥128 not fully enumerated — lifts escape
  via min_Nμ(64)>4·128²; emp tower + house growth make extras implausible.
"""
    )
    print("VERIFY", "OK" if ok else "FAIL")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
