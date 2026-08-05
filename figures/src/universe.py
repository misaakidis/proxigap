"""Shared machinery for THE SMALLEST UNIVERSE suite (figs 12-16):
one small crystal run end-to-end, with the crystal's own banked atom as
resident.  This is NOT a hydrogen simulation -- see the README section's
four-debts disclaimer.

Fixed conventions (stated once, used by every figure in the suite):

  * THE UNIVERSE: n = 64 (mu_64), t = 4.  t is chosen so the full
    weight-t ensemble (C(64,4) = 635 376 configurations) is exhaustively
    enumerable for the ledger; the initial configuration is
    A = {0, 1, 3, 7} -- fig10 (comb_resonance)'s shifted-pair base set
    transplanted to n = 64 -- whose DFT is zero-free (asserted below by
    the exact integer criterion).
  * THE ATOM: the comb 1_{mu_8} (subgroup indicator, positions 8Z in
    Z/64) and its translates/modulates.
  * THE FOLD: R159 verbatim, fold(a)(y) = a(y) + a(y + m/2)
    (crystal.foldvec); even domains only, tower k = 0..6, 64 -> 1.
  * THE RENDER (R261's continuity convention: the observed read is band
    restriction, and band-limited => smooth): the low-band partial
    Fourier sum.  For a level-k vector v on m = 64/2^k sites,
        render(theta) = (1/m) * sum_{s in S(m)} vhat(s mod m)
                                 * exp(2*pi*i*s*theta/m),
    over the signed band S(m) = {s : -m/2 < s <= m/2, |s| < D} with
    D = 16 throughout the suite (wide enough to contain the atom's
    first spectral line pair s = +-8; for m <= 16 the band is the full
    Nyquist range and the render is the trigonometric interpolant).
    For REAL data the drawn render is the real part (the unpaired
    Nyquist row s = m/2 then contributes cos(pi*theta) -- the standard
    cosine convention; for m > 16 the band is symmetric and the sum is
    already real).
    Every rendered profile is checked against Bernstein's budget
    (R261): max_x |f(x+1)-f(x)| / max|f| <= 2*pi*s_max/m.
  * THE BOOK (R157's budget, as reproduced by R248): ACCESSIBLE(k) =
    log2(#distinct folded objects of the uniform weight-4 ensemble at
    level k); LEDGER(k) = log2 C(64,4) - ACCESSIBLE(k); the identity
    ACCESSIBLE + LEDGER = log2 C(64,4) holds at every level, and at
    n = 2^6 the tower ends fully erased (terminal level size 1).
  * EXACT SPECTRA: for 0/1 configurations, spectral support is decided
    by R119's exact integer criterion (n = 2^k, so zeta's minimal
    polynomial is x^{n/2}+1; reduce the exponent-count vector
    negacyclically and test for zero) -- no floats.

validate_banked() reproduces banked numbers BEFORE any figure renders:
  * R119's comb check at n = 64: the subgroup comb saturates
    |supp f| * |supp fhat| = n exactly (8 * 8 = 64), and fig8's banked
    equality d * (16/d) = 16 at every divisor d | 16;
  * the comb and its translate are in R119's banked intersection at
    n = 64: Donoho-Stark equality AND Q = nB = 0 (B = 0 broken
    antipodal pairs);
  * R170's banked tower totals (quoted verbatim in R248): log2 C(8,4)
    = 6.1293 and log2 C(16,8) = 13.6517, both with terminal accessible
    0.0000 bits (complete erasure at 2-power n).
"""
import json
import os
from itertools import combinations
from math import comb, log2

import numpy as np

import crystal

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
FIGDIR = crystal.FIGDIR

N = 64
T = 4
A = (0, 1, 3, 7)                 # fig10's base set, transplanted to n = 64
COMB = tuple(range(0, N, 8))     # the atom: 1_{mu_8} in Z/64
BAND_D = 16


# ------------------------------------------------- exact spectra (R119 route)
def fhat_is_zero(S, r, n):
    """fhat(r) = 0 for the 0/1 configuration with support S, decided in
    exact integer arithmetic (n a 2-power: reduce mod x^{n/2}+1)."""
    half = n // 2
    v = [0] * half
    for x in S:
        e = (r * x) % n
        if e < half:
            v[e] += 1
        else:
            v[e - half] -= 1
    return all(c == 0 for c in v)


def dual_support(S, n):
    return [r for r in range(n) if not fhat_is_zero(S, r, n)]


# ------------------------------------------------------- the render (R261)
def band(m, D=BAND_D):
    """signed frequencies S(m) = {s : -m/2 < s <= m/2, |s| < D}."""
    if m == 1:
        return [0]
    return [s for s in range(-(m // 2) + 1, m // 2 + 1) if abs(s) < D]


def render(vec, thetas, D=BAND_D):
    """low-band partial Fourier sum of vec at continuous points thetas
    (units of one site); complex-valued -- real for real vec with a
    symmetric band."""
    v = np.asarray(vec, dtype=complex)
    m = len(v)
    vh = np.fft.fft(v)
    th = np.asarray(thetas, dtype=float)
    out = np.zeros(len(th), dtype=complex)
    for s in band(m, D):
        out += vh[s % m] * np.exp(2j * np.pi * s * th / m)
    return out / m


def bernstein_ok(vec, D=BAND_D, tol=1e-9):
    """R261's budget: the render's one-site step ratio obeys
    2*pi*s_max/m.  True (trivially) for constant renders."""
    m = len(vec)
    f = render(vec, np.arange(m), D)
    mx = np.abs(f).max()
    if mx < tol:
        return True
    smax = max(abs(s) for s in band(m, D))
    step = np.abs(np.roll(f, -1) - f).max()
    return step / mx <= 2 * np.pi * smax / m + tol


# --------------------------------------------- the (64,4) tower and its book
def tower64(force=False):
    """level sizes of R157's fold tower for the uniform weight-4
    ensemble at n = 64 (distinct folded objects per level, k = 0..6),
    exhaustively enumerated; cached."""
    path = os.path.join(CACHE, "universe64.json")
    if os.path.exists(path) and not force:
        with open(path) as fh:
            out = json.load(fh)
    else:
        cfgs = np.zeros((comb(N, T), N), dtype=np.int16)
        for i, c in enumerate(combinations(range(N), T)):
            cfgs[i, list(c)] = 1
        sizes = []
        cur = cfgs
        while True:
            cur = np.unique(cur, axis=0)
            sizes.append(int(len(cur)))
            m = cur.shape[1]
            if m == 1:
                break
            cur = cur[:, :m // 2] + cur[:, m // 2:]
        out = {"cell": [N, T], "level_sizes": sizes}
        os.makedirs(CACHE, exist_ok=True)
        with open(path, "w") as fh:
            json.dump(out, fh)
    sizes = out["level_sizes"]
    assert sizes[0] == comb(N, T) == 635376, sizes[0]
    assert sizes[-1] == 1 and len(sizes) == 7, sizes      # complete erasure
    assert all(a > b for a, b in zip(sizes, sizes[1:])), sizes
    return out


def book(sizes):
    """(ACCESSIBLE(k), LEDGER(k)) in bits; the sum is constant."""
    tot = log2(sizes[0])
    acc = [log2(s) for s in sizes]
    led = [tot - a for a in acc]
    for a, l in zip(acc, led):
        assert abs((a + l) - tot) < 1e-12                 # the identity, exact
    return tot, acc, led


def _small_tower(n, t):
    cur = {tuple(1 if i in set(c) else 0 for i in range(n))
           for c in combinations(range(n), t)}
    out, m = [len(cur)], n
    while m > 1 and m % 2 == 0:
        cur = {crystal.foldvec(v) for v in cur}
        m //= 2
        out.append(len(cur))
    return out


def broken_pairs(cfg):
    """B = #{x < n/2 : c(x) != c(x + n/2)}; Q = n*B (R119's row)."""
    n = len(cfg)
    return sum(1 for x in range(n // 2) if cfg[x] != cfg[x + n // 2])


def validate_banked():
    """reproduce banked numbers before rendering anything."""
    # R119 comb check, extended to n = 64: DS equality exactly
    ds = dual_support(COMB, N)
    assert ds == list(range(0, N, 8)), ds                 # the dual comb
    assert len(COMB) * len(ds) == N                       # 8 * 8 = 64 = n
    # fig8's banked equality at n = 16: d * (16/d) = 16 for every d | 16
    for d in (1, 2, 4, 8, 16):
        S = list(range(0, 16, 16 // d))
        assert len(S) * len(dual_support(S, 16)) == 16, d
    # R119's intersection at n = 64: comb and translate have Q = nB = 0
    for S in (COMB, tuple((x + 1) % N for x in COMB)):
        cfg = tuple(1 if x in S else 0 for x in range(N))
        assert broken_pairs(cfg) == 0, S                  # zero energy
    # R170's banked totals (as quoted and reproduced by R248)
    for (n_, t_), quoted in [((8, 4), 6.1293), ((16, 8), 13.6517)]:
        ls = _small_tower(n_, t_)
        assert abs(log2(ls[0]) - quoted) < 5e-5, (n_, t_, ls)
        assert ls[-1] == 1, ls                            # terminal 0.0000 bits
    # the universe's own initial data: A's spectrum is zero-free
    assert len(dual_support(A, N)) == N, "A not zero-free"
    return True


if __name__ == "__main__":
    validate_banked()
    print("banked gates: OK")
    sizes = tower64()["level_sizes"]
    tot, acc, led = book(sizes)
    print("(64,4) level sizes:", sizes)
    print("log2 C(64,4) =", round(tot, 4))
    print("ACCESSIBLE:", [round(a, 4) for a in acc])
    print("LEDGER    :", [round(l, 4) for l in led])
