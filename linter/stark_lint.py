#!/usr/bin/env python3
"""stark_lint.py — certified-reserve parameter linter for FRI/STARK Reed-Solomon
proximity parameters over smooth (FFT-friendly) domains.

Every verdict is backed by something checkable in this repository:

  GREEN (deep)     Lean theorem `batchSoundnessLE_RS_uniqueDecode`
                   (Proxigap/ProximityGap.lean): unconditional batch soundness
                   error <= (n+1)/|F| for delta < (1-rho)/3.
                   Axioms: propext, Classical.choice, Quot.sound.

  GREEN (Johnson)  Lean theorem `listChallenge_holds_interleaved`
                   (Proxigap/ParameterCard.lean): for delta below Johnson
                   (rho < (1-delta)^2) the list bound
                   K = (1-delta)/((1-delta)^2 - rho) holds for EVERY batching
                   arity m (same constant, via the interleaved code's MDS row
                   distance). Field-independent. Same axiom footprint.

  RED (unsafe)     The rs-mca list-row minting inequality (pigeonhole floor
                   over p^w prefix tuples of elementary symmetric functions):
                   agreement m mints an unsafe certificate iff
                       log2 C(n,m) + budget_bits > (w + ext) * log2 p,
                   w = m - k. Proof read and both KoalaBear/M31 list rows
                   independently replayed in notes/audit_rsmca_unsafe.md
                   (layers 1-2: PASS). Above the resulting floor the prize's
                   list predicate |Lambda| <= 2^-budget * p^ext provably FAILS.

  CONDITIONAL (heights)  Exit 3, never 0. Proved: for delta <= delta_H =
                   1 - rho - log2(n/2)/(2 log2 p), p the prime holding the
                   2-power domain, the number of j-subsets with vanishing first h
                   power sums equals its characteristic-zero value at every level
                   (notes/CONDITIONAL_THEOREM_20261022.md 9.2 + 9.7). Assumed,
                   named (G0'): that every line's bad challenges are controlled by
                   those set counts; the corpus reduction
                   M.mca_bounded_by_gapped_set_count is derived for the model line
                   f1 = x^j only (notes/STEP_char0_rigidity_proved_20260812.md 1
                   fence), and the general line is an open rich-line problem
                   (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 6-7). Under (G0')
                   (G0') bounds a line's bad challenges by n * Gamma_per (one full factor
                   of n, as in the published floor(delta n) lower bound, times the periodic
                   envelope max C(N, (1-delta) N) over N <= 2/g, which dominates the known
                   two-term and periodic lines, round note 115-116), checked against the
                   budget plus --commit-pow-bits. Printed when --assume g0prime is given.

  CONDITIONAL (protected)  Exit 3, never 0. delta <= delta_P = 1 - rho - beta_P/log2 p:
                   heights cover every level below the first level 2^L whose planted
                   accident costs >= 2^budget to find (2016 unique-SVP estimate, core-SVP
                   exponent 0.292; beta_P = (L - 1)/2 = 4.5 at 128 bits). Assumes (G0')
                   and that lattice hardness. Printed with --assume g0prime --assume lattice.

  AMBER (gated)    The band [Johnson, unsafe floor): safety here is exactly
                   the open kernel. The printed delta* estimate is the
                   two-fluid prediction 1 - rho - c/log2(n) with c calibrated
                   from the audited KoalaBear floor. ADVISORY ONLY.

Usage:
  stark_lint.py --field koalabear --log2n 21 --rate 1/2 --delta 2/5
  stark_lint.py --p 2130706433 --log2n 21 --rate 1/2 --delta 1/4 --ext 6
  stark_lint.py --field goldilocks --log2n 24 --rate 1/8 --delta 1/2
  stark_lint.py --selftest
"""

import argparse
import sys
from fractions import Fraction
from math import ceil, lgamma, log2, isqrt

LN2 = 0.6931471805599453

FIELDS = {
    # name: (p, default extension degree for the line field q_line = p^ext)
    "koalabear":  (2**31 - 2**24 + 1, 6),
    "babybear":   (2**31 - 2**27 + 1, 6),
    "goldilocks": (2**64 - 2**32 + 1, 2),
    "m31":        (2**31 - 1, 4),
    # large FFT primes (line field = base field): EIP-4844 BLS_MODULUS, Ethereum's
    # BN254 precompile field, Starknet's STARK field
    "bls12_381_fr": (0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001, 1),
    "bn254_fr":   (21888242871839275222246405745257275088548364400416034343698204186575808495617, 1),
    "stark252":   (2**251 + 17 * 2**192 + 1, 1),
    "f97":        (97, 1),
    "f193":       (193, 1),
}

# Audit-confirmed list-row floor for KoalaBear, n=2^21, k=2^20, p^6, 2^-128
# (notes/audit_rsmca_unsafe.md layer 2). Used only to calibrate the advisory
# two-fluid constant c; never as a safety claim.
AUDITED_KB_FLOOR = (1116046, 2**21, Fraction(1, 2), 21)


def log2binom(n: int, m: int) -> float:
    if m < 0 or m > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(m + 1) - lgamma(n - m + 1)) / LN2


def mint_margin(n: int, k: int, m: int, p: int, ext: int, budget_bits: int) -> float:
    """Bits of slack in the audited list-row minting inequality at agreement m.

    margin > 0  =>  the pigeonhole floor forces a delta-list (delta = 1 - m/n)
    larger than the budget 2^-budget_bits * p^ext, i.e. the list predicate of
    the prize FAILS at that radius.
    """
    w = m - k
    return log2binom(n, m) + budget_bits - (w + ext) * log2(p)


def unsafe_floor_agreement(n: int, k: int, p: int, ext: int, budget_bits: int):
    """Largest agreement m in [k, n] with mint_margin > 0, or None.

    The margin is strictly decreasing in m on [k, n] whenever p > n
    (each step costs log2 p and gains < log2 n), so bisection is exact.
    """
    if p <= n:
        raise ValueError("floor search assumes p > n (holds for all STARK fields)")
    lo, hi = k, n
    if mint_margin(n, k, lo, p, ext, budget_bits) <= 0:
        return None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mint_margin(n, k, mid, p, ext, budget_bits) > 0:
            lo = mid
        else:
            hi = mid - 1
    return lo


def v2(x: int) -> int:
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def calibrated_c() -> float:
    a0, n, rho, log2n = AUDITED_KB_FLOOR
    return (a0 / n - float(rho)) * log2n


def heights_delta(p: int, log2n: int, rho: Fraction):
    """delta_H = 1 - rho - log2(n/2)/(2 log2 p), or None if mu_n is not in F_p."""
    if v2(p - 1) < log2n or log2n < 1:
        return None
    return 1 - float(rho) - (log2n - 1) / (2 * log2(p))


def _bkz_delta(b: float) -> float:
    """root Hermite factor of BKZ-b (2016 estimate)"""
    from math import e, pi
    return (b / (2 * pi * e) * (pi * b) ** (1 / b)) ** (1 / (2 * (b - 1)))


def _bkz_block(d: int):
    """least BKZ block finding the lightest accident at level d (its norm equals the
    per-dimension determinant, so beta cancels); None below dimension 61"""
    if d <= 60:
        return None
    ok = lambda b: (b / d) ** 0.5 <= _bkz_delta(b) ** (2 * b - d - 1)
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


def first_protected_level(budget_bits: int, expo: float = 0.292):
    """log2 of the first level d = 2^L whose accident costs >= 2^budget to find"""
    for l in range(6, 41):
        b = _bkz_block(2 ** l)
        if b is not None and expo * b >= budget_bits:
            return l
    return None


def protected_delta(p: int, log2n: int, rho: Fraction, budget_bits: int, expo: float = 0.292):
    """delta_P = 1 - rho - min((log2 n - 1)/2, (L - 1)/2) / log2 p, or None"""
    if v2(p - 1) < log2n or log2n < 1:
        return None
    L = first_protected_level(budget_bits, expo)
    if L is None:
        return None
    return 1 - float(rho) - min((log2n - 1) / 2, (L - 1) / 2) / log2(p)


def g0_line_bits(p: int, log2n: int, rho: Fraction, delta: Fraction, ext: int) -> float:
    """ext*log2 p - log2(n * Gamma_per): the bits left after the (G0') count of a line's
    bad challenges for one code (no sum over FRI rounds, no grinding). Gamma_per is the
    periodic envelope max C(N, (1-delta) N) over N = 2^j <= 2/g (round note 115-116)."""
    from math import comb, floor, ceil
    n = 2 ** log2n
    g = 1 - float(rho) - float(delta)
    gamma, N = 1, 2
    while N <= 2 / g + 1e-12 and N <= n:
        x = (1 - float(delta)) * N
        gamma = max(gamma, comb(N, floor(x)), comb(N, ceil(x)))
        N *= 2
    return ext * log2(p) - log2(n * gamma)


def queries_for(delta: float, budget_bits: int, pow_bits: int = 0) -> int:
    """FRI queries so that (1 - delta)^t <= 2^-(budget - pow)."""
    return int(ceil((budget_bits - pow_bits) / -log2(1 - delta)))


def parse_frac(s: str) -> Fraction:
    return Fraction(s)


def excess_readout(n: int, k: int, p: int, delta: Fraction):
    """The excess-dictionary (w-band) readout.

    notes/ethereum_fri_pcs.md §6 organises the whole proven/open frontier by the
    EXCESS w = m - k, where m = (1-delta)n is the agreement.  Equivalently
    w/n = (1-rho) - delta, the gap to capacity.

    The band edge is where the AVERAGE fiber of E_w crosses 1:
        log2 A = log2 C(n,m) - w*log2(p),
    i.e. exactly mint_margin at budget_bits = 0, ext = 0.  Below the edge
    (log2 A < 0) the count is diagonal-dominated -- no accidental power-sum
    coincidences are forced, and the list challenge is open-but-expected-true.
    Above it the average fiber already exceeds 1 and the pigeonhole floor mints
    a certificate (notes/dictionary_m_w_delta_rho.md §7).

    Returns (m, w, log2A).
    """
    m = int((1 - delta) * n)
    w = m - k
    return m, w, log2binom(n, m) - w * log2(p)


def band_edge_delta(n: int, k: int, p: int):
    """delta at which log2 A crosses 0 (the budget-0 unsafe floor), or None."""
    m0 = unsafe_floor_agreement(n, k, p, ext=0, budget_bits=0)
    return None if m0 is None else Fraction(n - m0, n)


def lint(p: int, log2n: int, rho: Fraction, delta: Fraction, ext: int,
         budget_bits: int, field_name: str = "custom",
         accept_heights: bool = False, assume_lattice: bool = False,
         lattice_exponent: float = 0.292, commit_pow_bits: int = 0) -> int:
    n = 2 ** log2n
    k = rho.numerator * n // rho.denominator
    if Fraction(k, n) != rho:
        print(f"note: rate {rho} not exact at n=2^{log2n}; using k={k} "
              f"(rho={Fraction(k, n)})")
        rho = Fraction(k, n)

    cap_delta = 1 - rho                       # capacity radius
    deep_delta = (1 - rho) / 3                # Lean deep-regime threshold
    johnson_ok = (1 - delta) ** 2 > rho       # exact rational Johnson test
    adicity = v2(p - 1)
    smooth_ok = adicity >= log2n

    print(f"field: {field_name}  p = {p}  (v2(p-1) = {adicity})")
    print(f"domain: n = 2^{log2n}" + ("" if smooth_ok else
          f"  ** p-1 has 2-adicity {adicity} < {log2n}: no multiplicative"
          f" smooth domain of this size in F_p (M31 uses the circle group;"
          f" circle transport of the unsafe floor is NOT audited) **"))
    print(f"rate rho = {rho} (k = {k})   proposed delta = {delta} "
          f"= {float(delta):.5f}")
    print(f"line field q_line = p^{ext}   list budget = 2^-{budget_bits} * q_line")
    print(f"thresholds: deep = (1-rho)/3 = {deep_delta} = {float(deep_delta):.5f}"
          f"   Johnson = 1-sqrt(rho) ~ {1 - float(rho) ** 0.5:.5f}"
          f"   capacity = 1-rho = {cap_delta} = {float(cap_delta):.5f}")

    dH = heights_delta(p, log2n, rho)
    jP3 = 1 - float(rho) ** 0.5 - float(rho) ** 0.5 / 20
    if dH is None:
        print("heights band: not applicable (no 2-power domain of this size in F_p)")
    else:
        print(f"heights band: delta_H = 1 - rho - log2(n/2)/(2 log2 p) = {dH:.5f}"
              + ("" if dH > 1 - float(rho) ** 0.5 else
                 "  (below Johnson: no gain at this field size)"))
        print(f"  FRI queries at {budget_bits} bits: Johnson (Plonky3, eta = sqrt(rho)/20)"
              f" {queries_for(jP3, budget_bits)}, heights {queries_for(dH, budget_bits)}"
              if dH > 0 else "")

    dP = protected_delta(p, log2n, rho, budget_bits, lattice_exponent)
    Lp = first_protected_level(budget_bits, lattice_exponent)
    if dP is not None and dH is not None and dP > dH:
        print(f"protected band: delta_P = {dP:.5f} (heights below level 2^{Lp}, lattice-protected"
              f" from 2^{Lp} at exponent {lattice_exponent:g}); FRI queries {queries_for(dP, budget_bits)}")

    floor_m = unsafe_floor_agreement(n, k, p, ext, budget_bits)
    floor_delta = None
    if floor_m is not None:
        floor_delta = Fraction(n - floor_m, n)
        reserve = cap_delta - floor_delta
        print(f"unsafe floor: agreement a0 = {floor_m}  =>  delta >= "
              f"{float(floor_delta):.6f} is UNSAFE (list predicate fails);"
              f" certified reserve below capacity = {float(reserve):.6f}"
              f" ~ 2^{log2(float(reserve)):.2f}")
    else:
        print("unsafe floor: no certificate mints at these parameters"
              " (n too small for this budget)")

    # ---- excess-dictionary (w-band) readout ---------------------------------
    m_agree, w_exc, log2A = excess_readout(n, k, p, delta)
    edge = band_edge_delta(n, k, p)
    print(f"excess dictionary: agreement m = {m_agree}, excess w = m - k "
          f"= {w_exc}  (w/n = capacity - delta = {float(cap_delta - delta):.6f})")
    if edge is not None:
        print(f"  band edge (average fiber = 1, i.e. budget-0 floor): "
              f"delta_x = {float(edge):.6f}"
              f"   reserve = capacity - delta_x = {float(cap_delta - edge):.6f}"
              f" ~ H2(1-delta_x)/log2(q)")
    print(f"  log2(average fiber) = log2 C(n,m) - w*log2 p = {log2A:+.1f}"
          f"  ->  {'GAS side (avg fiber > 1)' if log2A > 0 else 'DIAGONAL side (avg fiber < 1)'}")
    if log2A <= 0:
        print("  diagonal side: no accidental power-sum coincidences are forced;")
        print("  this is where (V) predicts the list challenge holds [OPEN].")
    else:
        print("  gas side: the average fiber already exceeds 1 — the pigeonhole")
        print("  floor mints a certificate here [audited].")

    c = calibrated_c()
    tf = 1 - float(rho) - c / log2n
    print(f"two-fluid advisory (conditional, NOT a guarantee): "
          f"delta* ~ 1 - rho - {c:.3f}/log2(n) = {tf:.5f}")
    print()

    if delta >= 1 or delta <= 0:
        print("VERDICT: INVALID — delta must lie in (0,1)")
        return 2

    if floor_delta is not None and delta >= floor_delta and smooth_ok:
        print(f"VERDICT: RED (unsafe) — delta = {float(delta):.5f} >= audited"
              f" unsafe floor {float(floor_delta):.5f}.")
        print("  The prize's list predicate provably fails here: the pigeonhole")
        print("  floor mints a list larger than the budget. Backing:")
        print("  notes/audit_rsmca_unsafe.md (layers 1-2 PASS); floor lemma")
        print("  proof-read; KoalaBear/M31 rows replayed independently.")
        return 1

    if delta < deep_delta:
        eps = Fraction(n + 1, p)
        print(f"VERDICT: GREEN (deep, machine-checked) — delta < (1-rho)/3.")
        print(f"  Unconditional batch soundness error <= (n+1)/|F| = {eps}"
              f" ~ 2^{log2(float(eps)):.1f}.")
        print("  Backing: Lean `batchSoundnessLE_RS_uniqueDecode`")
        print("  (Proxigap/ProximityGap.lean), axioms propext/Classical.choice/")
        print("  Quot.sound only. Holds for any linear code via RVW half-")
        print("  threshold correlated agreement.")
        return 0

    if johnson_ok:
        K = (1 - delta) / ((1 - delta) ** 2 - rho)
        budget = Fraction(p ** ext, 2 ** budget_bits)
        ok = K <= budget
        print(f"VERDICT: GREEN (below Johnson, machine-checked list bound).")
        print(f"  |Lambda(delta)| <= (1-delta)/((1-delta)^2-rho) = {float(K):.2f}"
              f" — field-independent, for EVERY batching arity m.")
        print(f"  List budget 2^-{budget_bits}*q_line ~ 2^{log2(float(budget)):.1f}:"
              f" bound {'respects' if ok else 'EXCEEDS'} budget.")
        print("  Backing: Lean `listChallenge_holds_interleaved` +")
        print("  `listSize_below_johnson_le` (Proxigap/ParameterCard.lean).")
        print("  Note: this certifies the LIST side; an unconditional protocol-")
        print("  epsilon number is currently proved only in the deep regime.")
        return 0

    if dH is not None and float(delta) <= dH:
        left = g0_line_bits(p, log2n, rho, delta, ext) + commit_pow_bits
        fits = left >= budget_bits
        if accept_heights:
            print(f"VERDICT: CONDITIONAL (heights; assumes (G0')) — delta = {float(delta):.5f}"
                  f" <= delta_H = {dH:.5f}.")
            print("  Proved: the set counts equal their characteristic-zero values at every")
            print("  level (notes/CONDITIONAL_THEOREM_20261022.md 9.2, 9.7); bad challenges are")
            print("  those named by witness sets of one size (terminal-lean Chain/Shrink).")
            print("  Assumed (G0'): every line's bad challenges number at most n * max_{N<=2/g} C(N,(1-delta)N);")
            print("  open for general lines (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 6-7).")
            print(f"  Under (G0'): MCA error <= 2^-{left:.1f} per code"
                  f" ({'fits' if fits else 'DOES NOT FIT'} the 2^-{budget_bits} budget).")
            return 3
        print(f"note: delta <= delta_H = {dH:.5f}: the heights regime covers this delta under the")
        print("  named assumption (G0') (general-line reduction, open); rerun with --assume g0prime")
        print("  to see it. The verdict below stays AMBER.")
        print()
    elif dP is not None and float(delta) <= dP:
        left = g0_line_bits(p, log2n, rho, delta, ext) + commit_pow_bits
        fits = left >= budget_bits
        if accept_heights and assume_lattice:
            print(f"VERDICT: CONDITIONAL (protected; assumes (G0') and lattice hardness) — delta ="
                  f" {float(delta):.5f} <= delta_P = {dP:.5f}.")
            print(f"  Proved: the set counts at every level below 2^{Lp}. Assumed: accidents at levels")
            print(f"  >= 2^{Lp} cost >= 2^{budget_bits} to find (2016 unique-SVP estimate), and (G0').")
            print(f"  Under (G0'): MCA error <= 2^-{left:.1f} per code"
                  f" ({'fits' if fits else 'DOES NOT FIT'} the 2^-{budget_bits} budget).")
            return 3
        print(f"note: delta <= delta_P = {dP:.5f}: the protected regime covers this delta under (G0')")
        print("  and lattice hardness; rerun with --assume g0prime --assume lattice to see it.")
        print("  The verdict below stays AMBER.")
        print()

    print(f"VERDICT: AMBER (kernel-gated) — Johnson <= delta"
          + (f" < unsafe floor {float(floor_delta):.5f}." if floor_delta is not None
             else " < capacity, and no unsafe certificate mints."))
    print("  No unconditional theorem covers this band in either direction;")
    print("  it is exactly the open kernel (quenched max-fiber bound).")
    print(f"  Two-fluid advisory estimate: delta* ~ {tf:.5f} — treat as a")
    print("  design target, not a soundness guarantee. The danger zone is")
    print("  quotient-symmetric (condensate) words; per-field gas emptiness")
    print("  is a finite computation (see notes/s_census_pricing.md).")
    return 3


def selftest() -> int:
    ok = True

    def check(name, got, want, tol):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] {name}: got {got:.2f}, "
              f"printed {want}")

    print("audit rows (notes/audit_rsmca_unsafe.md, layer 2):")
    n, k = 2**21, 2**20
    pkb, _ = FIELDS["koalabear"]
    check("KoalaBear m=1116046", mint_margin(n, k, 1116046, pkb, 6, 128), 9.2, 0.2)
    check("KoalaBear m=1116047", mint_margin(n, k, 1116047, pkb, 6, 128), -22.0, 0.2)
    pm31, _ = FIELDS["m31"]
    check("M31 m=1116022", mint_margin(n, k, 1116022, pm31, 4, 100), 28.1, 0.2)
    check("M31 m=1116023", mint_margin(n, k, 1116023, pm31, 4, 100), -3.1, 0.2)

    a0 = unsafe_floor_agreement(n, k, pkb, 6, 128)
    good = a0 == 1116046
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] bisection recovers audited "
          f"KoalaBear a0: {a0} (want 1116046)")
    a0m = unsafe_floor_agreement(n, k, pm31, 4, 100)
    good = a0m == 1116022
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] bisection recovers audited "
          f"M31 a0: {a0m} (want 1116022)")

    print("excess-dictionary readout (notes/dictionary_m_w_delta_rho.md §7):")
    # w = m - k identically, and w/n = capacity - delta
    for d in (Fraction(1, 4), Fraction(2, 5), Fraction(46, 100)):
        m_a, w_e, _ = excess_readout(n, k, pkb, d)
        good = (w_e == m_a - k) and abs(w_e / n - float(1 - Fraction(1, 2) - d)) < 1e-6
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] delta={d}: w={w_e}, "
              f"w/n={w_e/n:.6f} vs capacity-delta="
              f"{float(1 - Fraction(1,2) - d):.6f}")
    # the band edge IS the budget-0 floor, and log2A changes sign across it
    edge = band_edge_delta(n, k, pkb)
    good = edge is not None
    ok &= good
    if edge is not None:
        # larger delta => smaller m => smaller w => GAS side (log2A > 0),
        # matching the floor's semantics (delta >= floor is unsafe).
        _, _, above = excess_readout(n, k, pkb, edge + Fraction(1, n))
        _, _, below = excess_readout(n, k, pkb, edge - Fraction(1, n))
        good = below < 0 < above
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] log2A changes sign at the band "
              f"edge delta_x={float(edge):.6f}: "
              f"{above:+.1f} (delta above edge = gas) / "
              f"{below:+.1f} (below = diagonal)")
        # and it agrees with mint_margin at budget 0, ext 0
        m0 = unsafe_floor_agreement(n, k, pkb, 0, 0)
        good = (1 - Fraction(m0, n)) == edge
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] band edge == "
              f"unsafe_floor_agreement(budget=0, ext=0)")

    print("Lean-anchored sanity (F97 card, Proxigap/Instances):")
    rho, delta = Fraction(10, 32), Fraction(2, 5)
    K = (1 - delta) / ((1 - delta) ** 2 - rho)
    good = K < 13 and int(K) == 12
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] Johnson bound at rho=10/32, "
          f"delta=2/5: K = {float(K):.2f} => list <= 12 "
          f"(matches `F97.listSize_le_12_below_johnson`)")

    print("heights band, conditional on (G0') (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 6-7; o026xg, o026xo):")
    pbls, _ = FIELDS["bls12_381_fr"]
    check("BLS12-381 delta_H at n=2^32, rho=1/2", heights_delta(pbls, 32, Fraction(1, 2)), 0.4392, 1e-4)
    check("BLS12-381 delta_H at n=2^20, rho=1/2", heights_delta(pbls, 20, Fraction(1, 2)), 0.4627, 1e-4)
    pgl, _ = FIELDS["goldilocks"]
    check("Goldilocks delta_H at n=2^20, rho=1/2", heights_delta(pgl, 20, Fraction(1, 2)), 0.3516, 1e-4)
    check("Goldilocks heights queries at n=2^20", queries_for(heights_delta(pgl, 20, Fraction(1, 2)), 128), 205, 0)
    check("Plonky3 Johnson queries at rho=1/2", queries_for(1 - 0.5 ** 0.5 - 0.5 ** 0.5 / 20, 128), 298, 0)
    good = heights_delta(pkb, 21, Fraction(1, 2)) < 1 - 0.5 ** 0.5
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] KoalaBear n=2^21: delta_H below Johnson (no gain on 31-bit fields)")
    good = heights_delta(pm31, 20, Fraction(1, 2)) is None
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] M31: no multiplicative 2-power domain, band not applicable")
    check("Goldilocks cubic (G0') bits at delta_H, n=2^20",
          g0_line_bits(pgl, 20, Fraction(1, 2), Fraction(3516, 10000), 3), 166.2, 0.1)
    check("BabyBear quintic (G0') bits at delta = 3/5, rate 1/4",
          g0_line_bits(pbb_q := FIELDS["babybear"][0], 20, Fraction(1, 4), Fraction(3, 5), 5), 128.4, 0.1)
    good = first_protected_level(128) == 10 and first_protected_level(128, 0.265) == 11
    ok &= good
    print(f"  [{'ok' if good else 'FAIL'}] first lattice-protected level: 2^10 classical, 2^11 quantum")
    pbb, _ = FIELDS["babybear"]
    check("BabyBear delta_P at n=2^20, rho=1/4", protected_delta(pbb, 20, Fraction(1, 4), 128), 0.6044, 1e-4)
    check("BabyBear protected queries at rho=1/4", queries_for(protected_delta(pbb, 20, Fraction(1, 4), 128), 128), 96, 0)

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--field", choices=sorted(FIELDS))
    ap.add_argument("--p", type=int, help="custom prime field modulus")
    ap.add_argument("--log2n", type=int, help="log2 of evaluation-domain size")
    ap.add_argument("--rate", type=parse_frac, help="rate rho = k/n, e.g. 1/2")
    ap.add_argument("--delta", type=parse_frac, help="proposed proximity radius")
    ap.add_argument("--ext", type=int, help="line-field extension degree "
                    "(default: field-specific)")
    ap.add_argument("--budget-bits", type=int, default=128,
                    help="list budget exponent b in 2^-b * q_line (default 128)")
    ap.add_argument("--assume", action="append", default=[], choices=["g0prime", "lattice"],
                    help="print a CONDITIONAL verdict under named assumptions: g0prime = the "
                         "general-line reduction (G0'); lattice = planted-uSVP hardness above the "
                         "heights levels (protected band, needs g0prime too); exit code stays 3")
    ap.add_argument("--commit-pow-bits", type=int, default=0,
                    help="proof-of-work bits per folding challenge, added to the (G0') commit budget")
    ap.add_argument("--lattice-exponent", type=float, default=0.292,
                    help="core-SVP exponent of the lattice estimate (0.292 classical, 0.265 quantum)")
    ap.add_argument("--accept-heights", action="store_true",
                    help="deprecated alias of --assume g0prime")
    ap.add_argument("--selftest", action="store_true",
                    help="reproduce the audited rows and Lean-anchored numbers")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if not (args.log2n and args.rate is not None and args.delta is not None):
        ap.error("--log2n, --rate, --delta are required (or use --selftest)")
    if args.field:
        p, default_ext = FIELDS[args.field]
        name = args.field
    elif args.p:
        p, default_ext, name = args.p, 6, f"custom(p={args.p})"
    else:
        ap.error("give --field or --p")
    ext = args.ext if args.ext is not None else default_ext
    return lint(p, args.log2n, args.rate, args.delta, ext,
                args.budget_bits, name, args.accept_heights or "g0prime" in args.assume,
                "lattice" in args.assume, args.lattice_exponent, args.commit_pow_bits)


if __name__ == "__main__":
    sys.exit(main())
