#!/usr/bin/env python3
r"""Fold depth m detector + Identity ★' for Conditional Lemma F4.

Algebraic depth from Φ_n|g / doubling tower (not template matching):

  fold_char0  ⟺  g=double(f) is Φ_n-symmetric
  hr          := remap_even(sym_half(g))   # quarter-field content
  Identity ★' :  v₂(|N_n(f)|) = n/4 + v₂(|N_{n/4}(hr)|)
  depth m=2   :  hr not antipodal  →  v₂ ∈ n/4 + R_2,  R_2={1,2}
  depth m=3   :  hr antipodal, N(β) odd  →  v₂ = 3n/8 = base(3)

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
from norm_rung_check import is_phi_n_divisible, norm_fD  # noqa: E402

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
