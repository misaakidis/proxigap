#!/usr/bin/env python3
"""stark_lint.py — certified-reserve parameter linter for FRI/STARK Reed-Solomon
proximity parameters over smooth (FFT-friendly) domains.

Every verdict is backed by something checkable in this repository:

  GREEN (deep)     Lean theorem `batchSoundnessLE_RS_uniqueDecode`
                   (Proxigap/ProximityGap.lean): unconditional batch soundness
                   error <= (n+1)/|F| for delta < (1-rho)/3.
                   Axioms: propext, Classical.choice, Quot.sound.

  GREEN (unique    Lean theorem `curveBatchSoundnessLE_RS_fullRadius`
  decoding)        (Proxigap/CurveUDCard.lean): unconditional curve-batch
                   soundness error <= ((k+2)*l*(e+1)+l)/|F| with
                   e = floor(delta*n), for EVERY delta < delta_min/2 and every
                   batching arity l+1 -- the arity costs CONSTANT, not radius.
                   At arity 2 this is `batchSoundnessLE_RS_fullRadius`, the
                   classic two-word fold above the (1-rho)/3 band. Same axioms.
                   Weak over small fields (needs |F| >> l*k*e); inside
                   (1-rho)/(l+2) the sharper l*(e+1)/|F| applies instead.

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
import math
import sys
from fractions import Fraction
from math import lgamma, log2, isqrt

LN2 = 0.6931471805599453

FIELDS = {
    # name: (p, default extension degree for the line field q_line = p^ext)
    "koalabear":  (2**31 - 2**24 + 1, 6),
    "babybear":   (2**31 - 2**27 + 1, 6),
    "goldilocks": (2**64 - 2**32 + 1, 2),
    "m31":        (2**31 - 1, 4),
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
         budget_bits: int, field_name: str = "custom", arity: int = 2) -> int:
    n = 2 ** log2n
    k = rho.numerator * n // rho.denominator
    if Fraction(k, n) != rho:
        print(f"note: rate {rho} not exact at n=2^{log2n}; using k={k} "
              f"(rho={Fraction(k, n)})")
        rho = Fraction(k, n)

    cap_delta = 1 - rho                       # capacity radius
    # Lean deep-regime threshold.  Two committed words folded with one
    # challenge give (1-rho)/3; batching `arity` words with the POWERS of one
    # challenge is a degree-(arity-1) curve and needs (1-rho)/(arity+1).
    ell = arity - 1
    deep_delta = (1 - rho) / (ell + 2)
    # Full unique-decoding radius: delta_min/2 with delta_min = 1 - (k-1)/n.
    # Reached for EVERY batching arity by curveBatchSoundnessLE_RS_fullRadius
    # (Proxigap/CurveUDCard.lean) -- the arity costs constant, not radius.
    delta_min = Fraction(n - k + 1, n)
    ud_delta = delta_min / 2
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
    if arity > 2:
        print(f"batching arity = {arity} words with powers of ONE challenge"
              f" (degree-{ell} curve; e.g. FRI folding factor {arity})")
    print(f"thresholds: deep = (1-rho)/{ell + 2} = {deep_delta} = {float(deep_delta):.5f}"
          f"   unique decoding = delta_min/2 = {ud_delta} = {float(ud_delta):.5f}"
          f"   Johnson = 1-sqrt(rho) ~ {1 - float(rho) ** 0.5:.5f}"
          f"   capacity = 1-rho = {cap_delta} = {float(cap_delta):.5f}")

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
        # sharp, incidence-counted constant: l*(floor(delta*n)+1)/|F|
        e = math.floor(delta * n)
        eps_sharp = Fraction(max(ell, 1) * (e + 1), p)
        if arity <= 2:
            eps = Fraction(n + 1, p)
            print(f"VERDICT: GREEN (deep, machine-checked) — delta < (1-rho)/3.")
            print(f"  Unconditional batch soundness error <= (n+1)/|F| = {eps}"
                  f" ~ 2^{log2(float(eps)):.1f}   [batchSoundnessLE_RS_uniqueDecode]")
            print(f"  Sharpened to (floor(delta*n)+1)/|F| = {eps_sharp}"
                  f" ~ 2^{log2(float(eps_sharp)):.1f}"
                  f"   [curveBatchSoundnessLE_RS_uniqueDecode_sharp, l = 1]")
            print("  Backing: Proxigap/ProximityGap.lean and")
            print("  Proxigap/CurveProtocol.lean; axioms propext/Classical.choice/")
            print("  Quot.sound only. Holds for any linear code.")
        else:
            eps = Fraction(ell * n, p)
            print(f"VERDICT: GREEN (deep, machine-checked) — delta <"
                  f" (1-rho)/{ell + 2}.")
            print(f"  Unconditional curve-batch soundness error"
                  f" <= l*(floor(delta*n)+1)/|F| = {eps_sharp}"
                  f" ~ 2^{log2(float(eps_sharp)):.1f}  (l = {ell}, floor(delta*n) = {e})")
            print(f"  The coarser l*n/|F| = {eps} ~ 2^{log2(float(eps)):.1f}"
                  f" is the shape the literature states.")
            print("  Backing: Lean `curveBatchSoundnessLE_RS_uniqueDecode_sharp`")
            print("  (Proxigap/CurveProtocol.lean), axioms propext/")
            print("  Classical.choice/Quot.sound only; on smooth domains via")
            print("  `curveBatchSoundnessLE_smoothDomain_sharp`.")
            print(f"  The l is real, not slack: `curveBatchSoundnessGE_of_roots`")
            print(f"  exhibits an invalid instance accepted on l/|F| = "
                  f"{Fraction(ell, p)}.")
            if eps_sharp >= 1:
                print("  ** WARNING: this bound is >= 1 and therefore VACUOUS at"
                      " these parameters — reduce the batching arity or grow the"
                      " field. **")
        print(f"  (The RADIUS extends to delta_min/2 = {float(ud_delta):.5f} for"
              f" every arity — see the next band.)")
        return 0

    if delta < ud_delta:
        # Full unique-decoding band: the radius carries no factor l, the
        # constant does.  curveBatchSoundnessLE_RS_fullRadius.
        e = math.floor(delta * n)
        l = max(ell, 1)
        eps_full = Fraction((k + 2) * (l * (e + 1)) + l, p)
        print(f"note: (1-rho)/{ell + 2} <= delta < delta_min/2 — inside the FULL"
              f" unique-decoding band, above the sharp-constant band.")
        print(f"  Curve-batch soundness error <= ((k+2)*l*(e+1)+l)/|F|"
              f" = {eps_full} ~ 2^{log2(float(eps_full)):.1f}"
              f"   (l = {l}, e = floor(delta*n) = {e})")
        if arity <= 2:
            print("  Backing: Lean `batchSoundnessLE_RS_fullRadius`")
            print("  (Proxigap/CurveUDCard.lean) — the classic two-word fold of")
            print("  Construction 6.9, above the (1-rho)/3 band of")
            print("  `batchSoundnessLE_RS_uniqueDecode`. Correlated agreement")
            print("  and the proximity gap come with it, at EQUAL radii:")
            print("  `caErrorLE_RS_fullRadius`, `pgErrorLE_RS_fullRadius`.")
        else:
            print("  Backing: Lean `curveBatchSoundnessLE_RS_fullRadius`")
            print("  (Proxigap/CurveUDCard.lean); on smooth domains via")
            print("  `Domain.Smooth.curveBatchSoundnessLE_fullRadius`.")
        print("  Axioms propext/Classical.choice/Quot.sound only. The batching")
        print("  arity costs CONSTANT here, not radius.")
        if eps_full < 1:
            print("VERDICT: GREEN (unique decoding, machine-checked) —"
                  " delta < delta_min/2.")
            return 0
        print("  ** this bound is >= 1 and therefore VACUOUS at these"
              " parameters: the constant is O(l*k*e) and needs a large"
              " field.  Measured extremum is l*(e+1)"
              " (experiments/curve_full_radius_ud.py) but that is NOT proved"
              " above (1-rho)/(l+2). **")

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
    ap.add_argument("--batch-arity", type=int, default=2,
                    help="number of words batched with the POWERS of a single "
                         "challenge (2 = a line, the classic two-word fold; "
                         "2^t = one FRI round at folding factor 2^t). Raises "
                         "the SHARP-CONSTANT band's denominator from 3 to "
                         "arity+1; the machine-checked radius itself stays at "
                         "delta_min/2 for every arity, with the arity paid for "
                         "in the constant")
    ap.add_argument("--budget-bits", type=int, default=128,
                    help="list budget exponent b in 2^-b * q_line (default 128)")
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
    if args.batch_arity < 2:
        ap.error("--batch-arity must be at least 2")
    return lint(p, args.log2n, args.rate, args.delta, ext,
                args.budget_bits, name, args.batch_arity)


if __name__ == "__main__":
    sys.exit(main())
