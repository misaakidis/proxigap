"""Shared helpers for char-0 Chebotarev probes."""
from __future__ import annotations

import math
from collections import Counter


def units(n: int) -> list[int]:
    return [c for c in range(n) if math.gcd(c, n) == 1]


def fD_of(ms: tuple[int, ...], ms2: tuple[int, ...]) -> dict[int, int]:
    f: dict[int, int] = {}
    for e in ms:
        f[e] = f.get(e, 0) + 1
    for e in ms2:
        f[e] = f.get(e, 0) - 1
    return {e: a for e, a in f.items() if a}


def double_exponents(fD: dict[int, int], n: int) -> dict[int, int]:
    g: dict[int, int] = {}
    for e, a in fD.items():
        ee = (2 * e) % n
        g[ee] = g.get(ee, 0) + a
    return {e: a for e, a in g.items() if a}


def is_antipodal(fD: dict[int, int], n: int) -> bool:
    """auto2 digit symmetry: f(e+n/2) = −f(e)."""
    half = n // 2
    return all(fD.get(e, 0) == -fD.get((e + half) % n, 0) for e in range(half))


def sym_half(fD: dict[int, int], n: int) -> dict[int, int]:
    """Half-restriction of a Φ_n-symmetric vector (equal antipodes)."""
    half = n // 2
    out: dict[int, int] = {}
    for e in range(half):
        a = fD.get(e, 0)
        if a != fD.get(e + half, 0):
            raise ValueError("sym_half requires Φ_n-symmetric digits")
        if a:
            out[e] = a
    return out


def anti_half(fD: dict[int, int], n: int) -> dict[int, int]:
    """Half-restriction of an antipodal vector (opposite antipodes)."""
    half = n // 2
    out: dict[int, int] = {}
    for e in range(half):
        a = fD.get(e, 0)
        if a != -fD.get(e + half, 0):
            raise ValueError("anti_half requires antipodal digits")
        if a:
            out[e] = a
    return out


def remap_even_support(fD: dict[int, int]) -> dict[int, int]:
    """Map even-supported digits e=2t ↦ t (doubling image → half-field)."""
    out: dict[int, int] = {}
    for e, a in fD.items():
        if e % 2:
            raise ValueError(f"remap_even_support: odd exponent {e}")
        out[e // 2] = out.get(e // 2, 0) + a
    return {e: a for e, a in out.items() if a}


def fold_base(m: int, n: int) -> int:
    """base(m) = n/2 − n/2^m for fold depth m≥2."""
    if m < 2:
        raise ValueError("fold depth m requires m≥2")
    return n // 2 - n // (1 << m)


def fold_depth(fD: dict[int, int], n: int) -> int | None:
    """Algebraic fold depth m from the Φ_n|g / doubling tower.

    Definition (works on all known window fold_char0 packs):
      - Require g=double(f) with Φ_n|g (fold_char0). Start at m=2.
      - Let hr = remap_even(sym_half(g)) ∈ digit vectors on Z/(n/4).
      - If hr is antipodal on n/4: depth m=3 (Φ then auto2 on the
        quarter-field). Deeper Φ-folds on hr would increment m further.
      - Else: depth m=2 (shallow; residual r=v₂(N(hr))∈{1,2} emp).

    Naive Φ-only counting stalls at m=2 for the n=64 carrying fold because
    the next layer is antipodal (auto2), not Φ-symmetric.
    """
    from norm_rung_check import is_phi_n_divisible  # local avoid cycle

    g = double_exponents(fD, n)
    if not g or not is_phi_n_divisible(g, n):
        return None
    h = sym_half(g, n)
    if not h:
        return 2
    hr = remap_even_support(h)
    m = 2
    cur, level = hr, n // 4
    while cur and level >= 4:
        if is_antipodal(cur, level):
            m += 1
            break
        gg = double_exponents(cur, level)
        if gg and is_phi_n_divisible(gg, level):
            m += 1
            cur = remap_even_support(sym_half(gg, level))
            level //= 4
            continue
        break
    return m


def fold_half_content(fD: dict[int, int], n: int) -> dict[int, int] | None:
    """Quarter-field content hr of a fold_char0 vector, or None."""
    from norm_rung_check import is_phi_n_divisible

    g = double_exponents(fD, n)
    if not g or not is_phi_n_divisible(g, n):
        return None
    h = sym_half(g, n)
    if not h:
        return {}
    return remap_even_support(h)


def orbit_rep_pair(ms: tuple[int, ...], ms2: tuple[int, ...], n: int) -> frozenset:
    best = None
    for c in units(n):
        a = tuple(sorted((c * x) % n for x in ms))
        b = tuple(sorted((c * x) % n for x in ms2))
        key = frozenset((a, b))
        if best is None or sorted(key) < sorted(best):
            best = key
    assert best is not None
    return best


def factor_int(m: int) -> str:
    m = abs(m)
    if m == 0:
        return "0"
    fac: list[int] = []
    while m % 2 == 0:
        fac.append(2)
        m //= 2
    d = 3
    while d * d <= m:
        while m % d == 0:
            fac.append(d)
            m //= d
        d += 2
    if m > 1:
        fac.append(m)
    ctr = Counter(fac)
    return "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(ctr.items()))
