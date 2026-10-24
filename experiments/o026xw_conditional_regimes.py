"""o026xw: the conditional FRI regimes as implemented (rust/crystalline/src/security.rs, linter/stark_lint.py, integrations/plonky3)
(notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 8).

Re-derives in Python the numbers the Rust tests, the linter selftest and the Plonky3 patch tests assert, so the three
implementations are pinned to one arithmetic:
  1. First lattice-protected level (2016 unique-SVP estimate, lightest accident with norm = per-dimension determinant):
     2^10 at 128 bits with core-SVP exponent 0.292, 2^11 with 0.265.  [D]
  2. Radii: HeightsConditional delta_H = 1 - rho - (log n - 1)/(2b); HeightsProtected delta_P = 1 - rho - min(log n - 1, L - 1)/(2b).
     BabyBear quintic rate 1/4, n = 2^20: delta_P = 0.6044, 96 queries; Goldilocks cubic rate 1/2: delta_H = 0.3516 (205 queries),
     delta_P = 0.4297 (158 queries); BLS12-381 rate 1/2: 143 / 135 queries.  [P] for the formulas given the inputs
  3. Commit phase under (G0'), n_i * Gamma_rung per round, rungs 1/rho <= N <= 1/g, summed over FRI rounds (Rust, patch): BabyBear
     quintic rate 1/4 at delta_P: 130.9 bits, rate 1/2: 131.5; Goldilocks cubic rate 1/2 at delta_P: 165.2; KoalaBear EF4 rate 1/2:
     101.0 (refused).  Per code (linter): BabyBear quintic rate 1/4 at delta = 0.6: 131.9 bits; Goldilocks cubic rate 1/2 at delta_H:
     170.0.  [D] under the named assumption (G0')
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


def rung(logblow, g, n):
    best, N = 1, 2 ** logblow
    while N <= 1 / g + 1e-12 and N <= n:
        best = max(best, math.comb(N, (N >> logblow) + 1))
        N *= 2
    return best


def commit_rounds(b, ext, logn, logblow, delta):
    g = 1 - 2.0 ** -logblow - delta
    total = sum(2 ** (logn - i) for i in range(logn - logblow)) * rung(logblow, g, 2 ** logn)
    return ext * b - math.log2(total)


def main():
    assert first_level(128, 0.292) == 10 and first_level(128, 0.265) == 11
    bb, gl, kb = math.log2(2 ** 31 - 2 ** 27 + 1), math.log2(2 ** 64 - 2 ** 32 + 1), math.log2(2 ** 31 - 2 ** 24 + 1)
    dH, dP = radii(bb, 20, 2)
    assert abs(dP - 0.6044) < 1e-4 and queries(dP) == 96 and dH < 1 - 0.5 - 0.5 / 20
    assert abs(commit_rounds(bb, 5, 20, 2, dP) - 130.9) < 0.2
    assert abs(commit_rounds(bb, 5, 20, 1, radii(bb, 20, 1)[1]) - 131.5) < 0.2
    dH, dP = radii(gl, 20, 1)
    assert abs(dH - 0.3516) < 1e-4 and queries(dH) == 205 and abs(dP - 0.4297) < 1e-4 and queries(dP) == 158
    assert abs(commit_rounds(gl, 3, 20, 1, dP) - 165.2) < 0.2
    assert abs(commit_rounds(kb, 4, 20, 1, radii(kb, 20, 1)[1]) - 101.0) < 0.2
    dH, dP = radii(254.857, 20, 1)
    assert (queries(dH), queries(dP)) == (143, 135)
    # the linter agrees
    assert SL.first_protected_level(128) == 10 and SL.first_protected_level(128, 0.265) == 11
    pbb, _ = SL.FIELDS["babybear"]
    pgl, _ = SL.FIELDS["goldilocks"]
    assert abs(SL.protected_delta(pbb, 20, Fraction(1, 4), 128) - 0.6044) < 1e-4
    assert abs(SL.g0_line_bits(pbb, 20, Fraction(1, 4), Fraction(3, 5), 5) - 131.9) < 0.1
    assert abs(SL.g0_line_bits(pgl, 20, Fraction(1, 2), Fraction(3516, 10000), 3) - 170.0) < 0.1
    print("protected level 2^10 (classical) / 2^11 (quantum); BabyBear quintic rate 1/4: delta_P 0.6044, 96 queries, commit 130.9 bits;")
    print("Goldilocks cubic rate 1/2: 205 / 158 queries, commit 165.2; KoalaBear EF4 refused (101.0); linter per-code bits 131.9 and 170.0")
    print("o026xw: conditional regimes pinned across Rust, linter and patch")


if __name__ == "__main__":
    main()
