"""o026xw: the conditional FRI regimes as implemented (rust/crystalline/src/security.rs, linter/stark_lint.py, integrations/plonky3)
(notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 8).

Re-derives in Python the numbers the Rust tests, the linter selftest and the Plonky3 patch tests assert, so the three
implementations are pinned to one arithmetic:
  1. First lattice-protected level (2016 unique-SVP estimate, lightest accident with norm = per-dimension determinant):
     2^10 at 128 bits with core-SVP exponent 0.292, 2^11 with 0.265.  [D]
  2. Radii: HeightsConditional delta_H = 1 - rho - (log n - 1)/(2b); HeightsProtected delta_P = 1 - rho - min(log n - 1, L - 1)/(2b).
     BabyBear quintic rate 1/4, n = 2^20: delta_P = 0.6044, 96 queries; Goldilocks cubic rate 1/2: delta_H = 0.3516 (205 queries),
     delta_P = 0.4297 (158 queries); BLS12-381 rate 1/2: 143 / 135 queries.  [P] for the formulas given the inputs
  3. Commit phase under (G0'), n_i * Gamma_per per round with the periodic envelope Gamma_per = max C(N, (1 - delta) N) over N = 2^j <= 2/g
     (dominates the round note's two-term lines: 58240 >= 113 at n = 32, 673171200 >= 277537 at n = 64), summed over FRI rounds (Rust,
     patch): BabyBear quintic at delta_P: 127.7 / 127.4 / 127.7 bits at rates 1/2, 1/4, 1/8 (short by under one bit; one bit of commit
     grinding or a sextic extension, 158.3 at rate 1/4, closes it); Goldilocks cubic rate 1/2: 157.5; KoalaBear EF4: refused.  Per code
     (linter): BabyBear quintic rate 1/4 at delta = 0.6: 128.4; Goldilocks cubic rate 1/2 at delta_H: 166.2.  [D] under (G0')
  4. The linter module agrees: imports linter/stark_lint.py and checks first_protected_level, protected_delta, g0_line_bits.

Runtime: under 2 s.
"""
import math, pathlib, sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "linter"))
import stark_lint as SL  # noqa: E402


def bkz_delta(b):
    return (b / (2 * math.pi * math.e) * (math.pi * b) ** (1 / b)) ** (1 / (2 * (b - 1)))


def bkz_block(d):
    if d <= 60:
        return None
    ok = lambda b: math.sqrt(b / d) <= bkz_delta(b) ** (2 * b - d - 1)
    if not ok(d):
        return d
    lo, hi = 50, d
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def first_level(lam, expo):
    return next(l for l in range(6, 41) if bkz_block(2 ** l) and expo * bkz_block(2 ** l) >= lam)


def radii(b, logn, logblow, lam=128, expo=0.292):
    rho = 2.0 ** -logblow
    bh = (logn - 1) / 2
    bp = min(bh, (first_level(lam, expo) - 1) / 2)
    return 1 - rho - bh / b, 1 - rho - bp / b


def queries(d, lam=128):
    return math.ceil(lam / -math.log2(1 - d))


def gamma_per(delta, g, n):
    best, N = 1, 2
    while N <= 2 / g + 1e-12 and N <= n:
        x = (1 - delta) * N
        best = max(best, math.comb(N, math.floor(x)), math.comb(N, math.ceil(x)))
        N *= 2
    return best


def commit_rounds(b, ext, logn, logblow, delta, commit_pow=0):
    g = 1 - 2.0 ** -logblow - delta
    total = sum(2 ** (logn - i) for i in range(logn - logblow)) * gamma_per(delta, g, 2 ** logn)
    return ext * b + commit_pow - math.log2(total)


def main():
    assert first_level(128, 0.292) == 10 and first_level(128, 0.265) == 11
    bb, gl, kb = math.log2(2 ** 31 - 2 ** 27 + 1), math.log2(2 ** 64 - 2 ** 32 + 1), math.log2(2 ** 31 - 2 ** 24 + 1)
    dH, dP = radii(bb, 20, 2)
    assert abs(dP - 0.6044) < 1e-4 and queries(dP) == 96 and dH < 1 - 0.5 - 0.5 / 20
    assert abs(commit_rounds(bb, 5, 20, 2, dP) - 127.4) < 0.2 and commit_rounds(bb, 5, 20, 2, dP, 1) >= 128
    assert abs(commit_rounds(bb, 6, 20, 2, dP) - 158.3) < 0.2
    assert abs(commit_rounds(bb, 5, 20, 1, radii(bb, 20, 1)[1]) - 127.7) < 0.2
    assert 64 * gamma_per(0.25, 3 / 64, 64) >= 277537 and 32 * gamma_per(0.25, 3 / 32, 32) >= 113
    dH, dP = radii(gl, 20, 1)
    assert abs(dH - 0.3516) < 1e-4 and queries(dH) == 205 and abs(dP - 0.4297) < 1e-4 and queries(dP) == 158
    assert abs(commit_rounds(gl, 3, 20, 1, dP) - 157.5) < 0.2
    assert commit_rounds(kb, 4, 20, 1, radii(kb, 20, 1)[1]) < 128
    dH, dP = radii(254.857, 20, 1)
    assert (queries(dH), queries(dP)) == (143, 135)
    # the linter agrees
    assert SL.first_protected_level(128) == 10 and SL.first_protected_level(128, 0.265) == 11
    pbb, _ = SL.FIELDS["babybear"]
    pgl, _ = SL.FIELDS["goldilocks"]
    assert abs(SL.protected_delta(pbb, 20, Fraction(1, 4), 128) - 0.6044) < 1e-4
    assert abs(SL.g0_line_bits(pbb, 20, Fraction(1, 4), Fraction(3, 5), 5) - 128.4) < 0.1
    assert abs(SL.g0_line_bits(pgl, 20, Fraction(1, 2), Fraction(3516, 10000), 3) - 166.2) < 0.1
    print("protected level 2^10 (classical) / 2^11 (quantum); BabyBear quintic rate 1/4: delta_P 0.6044, 96 queries, commit 127.4 bits (128.4 with one bit of grinding);")
    print("Goldilocks cubic rate 1/2: 205 / 158 queries, commit 157.5; KoalaBear EF4 refused; linter per-code bits 128.4 and 166.2")
    print("o026xw: conditional regimes pinned across Rust, linter and patch")


if __name__ == "__main__":
    main()
