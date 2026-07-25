#!/usr/bin/env python3
r"""F7 remainder: auto2 package odds + coeff-2 𝒫 (outside Fold_{3+3}).

Fold-half of `#P≪n` is closed (F5♯-Wb = Wna+Wa on Fold_33). Remaining:

  #P(n) ≤ #P_fold(n) + #P_auto2(n) + #P_𝒫₂(n)

where
  P_fold  ⊆ Q(n)           # Fold_33 window primes; |Q|≪n [THM]
  P_auto2 = {odd(N(β)) prime in [n²,4n²], q≡1(mod n) :
             β ≤3-sparse on [0,n/2), N(β) odd, antipodal lift auto2}
             # N(β) odd ⇔ v₂(Nα)=n/2 = V_auto2
  P_𝒫₂    = window odds of coeff-2 fold templates in 𝒫 \ Fold_33
             (canonical: n=16’s 337)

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
    factor_int,
    fold_depth,
    fold_half_content,
    is_antipodal,
)
from c1_fold_depth import N16_FOLD, is_opp2, mu_of  # noqa: E402
from norm_rung_check import norm_fD  # noqa: E402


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
    # Known: at n=64, floor≈49k > 16k so *generic* escapes, but reciprocal /
    # small-Mahler atoms still hit {7937,14657,15809}. Not a full kill at 64.
    print(
        "  n≥128: every non-reciprocal 3-sparse with M≥θ₀ exits window [THM]."
    )
    print(
        "  Caveat: reciprocal / cyclotomic-factor β can have M=1 or small; "
        "need Aut-orbit / factor classification (emp: empty at 128 on sample)."
    )
    print("Smyth", "OK" if ok else "FAIL")
    return ok


def main() -> None:
    ok = True
    quick = "--quick" in sys.argv  # skip n=16/32 full fold enum
    ok &= verify_known()
    print()
    ok &= analyze_337()
    print()
    ok &= check_fermat_family()
    print()
    ok &= smyth_escape_check()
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
    print("=== Coeff-2 𝒫 fold census (v₂ ∈ V_fold) ===")
    fold_ns = (16, 32) if not quick else ()
    for n in fold_ns:
        hits = census_coeff2_fold(n)
        Q = KNOWN[n]["fold_33_Q"]
        extras = set(hits) - Q
        expected_extra = set(KNOWN[n]["P_𝒫₂"])
        print(
            f"  n={n}: P_𝒫₂={sorted(hits)}  extras_vs_Q={sorted(extras)}  "
            f"expected_extra={sorted(expected_extra)}"
        )
        if extras != expected_extra:
            print(f"  FAIL n={n}: extras mismatch")
            ok = False
        else:
            print(f"  OK n={n} P_𝒫₂ \\ Q = {sorted(expected_extra)}")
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
    print("=== F7 remainder status ===")
    print(
        """
  Definitions [DEF]:
    P_auto2(n) = {q∈[n²,4n²], q≡1(mod n) prime :
                  ∃≤3-sparse β, N(β) odd, odd(N(β))=q}   # ⇒ v₂(Nα)=n/2
    P_𝒫₂(n)   = {q window : ∃ coeff-2 𝒫 fold template with
                  v₂(|N|)∈V_fold(n), odd=q} \\ Q(n)
    P_fold(n)  ⊆ Q(n) from Fold_33          |Q|≪n [THM F5♯]
    #P(n) ≤ |Q| + #P_auto2 + #P_𝒫₂

  Proved:
    [THM] N(2+ζ_n)=2^{n/2}+1; n≥32 ⇒ Fermat>4n²
          ⇒ 2+ζ^k (k odd) auto2 empty in window (only n=16: q=257).
    [THM] Fold-half |Q|≪n (F5♯-Wb).
    [THM-ready] Smyth M≥θ₀ ⇒ non-reciprocal 3-sparse auto2 empty for n≥128
          (caveat: reciprocal / cyclotomic-factor β).

  Emp (exact n≤32; auto2≤128; n=64 witness+sample):
    n=16: P_auto2={257}, P_𝒫₂={337}, Q=∅           #P=2
    n=32: P_auto2=∅,     P_𝒫₂=∅ (raw⊆Q), |Q|=7     #P=7
    n=64: P_auto2={7937,14657,15809}, Q={15809}     #P=3
    n=128: P_auto2=∅ on pure±1 ≤3-sparse
    Without V_fold: many low-v₂ window odds (not packages).

  Status: F7 remainder [REDUCED], not closed.
  Full `#P≪n` / F7: NOT yet theorem.
  Gaps:
    (A) #P_auto2 ≪ n uniformly — need small-Mahler / reciprocal β class.
    (B) P_𝒫₂ ⊆ Q ∪ E with |E|≪1 — emp E={337} at n=16 only;
        need coeff-2 ⊂ Fold_33-odds for n≥32 (or extend F5♯ to ‖f‖_∞=2).
"""
    )
    print("VERIFY", "OK" if ok else "FAIL")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
