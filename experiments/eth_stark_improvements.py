"""What this program's PROVEN per-code results buy Ethereum's STARK stack.

Task #125.  Self-contained, exact integer arithmetic (no floats in any
decision); floats appear only in printed display columns and are always
derived from an exact integer comparison that has already been made.

--------------------------------------------------------------------------
THE MACHINERY (all statements are per code, `C = RS[F, L, k]`, `n = |L|`,
`rho = k/n`, budget `eps*|F|` with `eps* = 2^-lam`)

 (F1) PROVEN FLOOR — Johnson, per code and field-explicit.
      `PerCode.listBoundHoldsFor_below_johnson` via
      `ParameterCard.listSize_interleave_below_johnson_le`:
          |Lambda| <= (1-d) / ((1-d)^2 - rho)
      so `d = j/n` is admissible for THIS code iff
          n(n-j) * 2^lam  <=  |F| * ((n-j)^2 - k n)        [exact ints]
      (and `(n-j)^2 > k n`, i.e. `d` strictly below the Johnson radius).

 (F2) PROVEN FLOOR — packing, the `G-CAPREACH` reach.
      `PerCode.listBoundHoldsFor_of_packing`:  radius `(n-a)/n` admissible as
      soon as `C(n,k) <= eps*|F| * C(a,k)`, i.e.
          C(n,k) * 2^lam  <=  |F| * C(a,k)                  [exact ints]

 (C1) PROVEN CEILING — the capacity radius, an IFF.
      `PerCode.capacity_admissible_iff`:  `d = (n-k)/n` admissible IFF
      `C(n,k) <= eps*|F|`.  Above the threshold the capacity radius is
      REFUTED, not merely unproven (witness `x -> x^k`, list exactly C(n,k)).

 (C2) PROVEN CEILING — the coset family (`Tower.lean` §10,
      `isDeltaStarGrid_lt_coset_of_eq`).  For `c | n`, `u = n/c`, `t = k/c`:
      if `C(u-1, t) > eps*|F|` then `j < n - k - (c-1)`, i.e.
          delta*_C  <=  (1 - rho) - 1/u .
      Minimising `u` maximises the gain.

 (C3) PROVEN CEILING — first moment (the repo's `linter/stark_lint.py`
      minting margin; max >= average).  At agreement `m > k` the average
      list is `>= C(n,m)/|F|^(m-k)`, so the radius `(n-m)/n` is refuted when
          C(n,m) * 2^lam  >  |F|^(m-k+1)                    [exact ints]

 (M1) MCA EXISTENCE THRESHOLD — `MCA.mcaError_zero_eq` /
      `no_mca_admissible_of_field_lt`:  `eps_mca(C,0) = 1/|F|` EXACTLY for
      every proper linear code, so NO radius is admissible at budget
      `2^-lam` unless `|F| >= 2^lam`.  Deployment reading: the batching /
      MCA step of any FRI-based system contributes at most `log2 |F|` bits,
      exactly, unconditionally.

--------------------------------------------------------------------------
DEPLOYED PARAMETERS — every one fetched at source, see
`notes/ethereum_stark_improvements.md` §1 for the citation ledger.
"""

from fractions import Fraction
from math import comb, isqrt

# --------------------------------------------------------------------------
# 0. exact helpers
# --------------------------------------------------------------------------


def lg(x):
    """log2 of a positive int/Fraction, as a float, for DISPLAY only.

    Exact to ~1e-9 for the sizes here: split off the integer part by
    bit_length so the float never sees a huge mantissa.
    """
    if isinstance(x, Fraction):
        return lg(x.numerator) - lg(x.denominator)
    assert x > 0
    e = x.bit_length() - 1
    return e + _log2_mantissa(x, e)


def _log2_mantissa(x, e):
    # x / 2^e in [1,2); compute log2 of it in float from a 60-bit truncation
    shift = e - 60
    m = (x >> shift) if shift > 0 else (x << -shift)
    import math

    return math.log2(m / (1 << 60))


def johnson_radius_num(n, k):
    """largest integer j with (n-j)^2 > k*n  (strictly inside Johnson)."""
    # (n-j)^2 > k n  <=>  n-j > sqrt(kn)
    s = isqrt(k * n)
    if s * s < k * n:
        s += 1  # ceil(sqrt(kn)); need n-j >= s+... handle exactly below
    j = n - s
    while j >= 0 and (n - j) ** 2 <= k * n:
        j -= 1
    while j + 1 <= n and (n - (j + 1)) ** 2 > k * n:
        j += 1
    return j


def johnson_reach(n, k, F, lam):
    """(F1) largest grid j admissible by the field-explicit Johnson bound."""
    hi = johnson_radius_num(n, k)
    best = None
    lo = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        d = (n - mid) ** 2 - k * n
        ok = d > 0 and n * (n - mid) * (1 << lam) <= F * d
        if ok:
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return best


def packing_reach(n, k, F, lam):
    """(F2) largest grid j = n-a admissible by packing; None if none."""
    target = comb(n, k) * (1 << lam)
    lo, hi, best_a = k, n, None
    while lo <= hi:  # condition is monotone: easier as a grows
        mid = (lo + hi) // 2
        if target <= F * comb(mid, k):
            best_a, hi = mid, mid - 1
        else:
            lo = mid + 1
    return None if best_a is None else n - best_a


def capacity_admissible(n, k, F, lam):
    """(C1) the IFF at the capacity radius, and the failure factor."""
    lhs = comb(n, k) * (1 << lam)
    return lhs <= F, Fraction(lhs, F)  # (admissible?, C(n,k)/(eps*|F|))


def coset_ceiling(n, k, F, lam):
    """(C2) smallest u | n with C(u-1, k*u//n) > eps*|F|; returns (u, c, jmax).

    Requires t = k/c = k*u/n integral.  jmax = n - k - c is the largest grid
    index NOT refuted by the family (the theorem gives j < n-k-(c-1)).
    """
    budget = F  # compare C(u-1,t) * 2^lam > F
    u = 1
    while u <= n:
        if n % u == 0 and (k * u) % n == 0:
            c = n // u
            t = (k * u) // n
            if 1 <= t <= u - 1 and comb(u - 1, t) * (1 << lam) > budget:
                return u, c, n - k - c
        u *= 2
    return None, None, None


def coset_shortfall_bits(n, k, F, lam, u):
    """bits by which the u-family misses the budget (positive = misses)."""
    if u is None or n % u or (k * u) % n:
        return None
    t = (k * u) // n
    if not (1 <= t <= u - 1):
        return None
    return lg(Fraction(F, comb(u - 1, t) * (1 << lam)))


def first_moment_ceiling(n, k, F, lam):
    """(C3) largest agreement m with C(n,m)*2^lam > F^(m-k+1); jmax = n-m-1."""
    lo, hi, best = k + 1, n, None
    while lo <= hi:  # ratio C(n,m)/F^(m-k) is decreasing in m for m>k
        mid = (lo + hi) // 2
        if comb(n, mid) * (1 << lam) > F ** (mid - k + 1):
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return None if best is None else (best, n - best - 1)


# --------------------------------------------------------------------------
# 1. the deployed parameter sets (at source; see the note's §1)
# --------------------------------------------------------------------------

BLS_MODULUS = 52435875175126190479447740508185965837690552500527637822603658699938581184513
M31 = 2**31 - 1
BABYBEAR = 2**31 - 2**27 + 1
KOALABEAR = 2**31 - 2**24 + 1
GOLDILOCKS = 2**64 - 2**32 + 1
ETHSTARK_P = 2**61 + 20 * 2**32 + 1

DEPLOYMENTS = [
    # name, n, k, F (the field the RS code / folded words live over), lam,
    # queries, pow_bits, bits/query the system CHARGES, source tag
    dict(
        name="EIP-4844/PeerDAS blob RS (ext blob)",
        n=8192, k=4096, F=BLS_MODULUS, lam=128,
        queries=None, pow=None, charged=None,
        note="FIELD_ELEMENTS_PER_EXT_BLOB = 2*4096; BLS12-381 scalar field. "
             "Availability is KZG, not FRI: proximity budget is nominal (audit only).",
    ),
    dict(
        name="ethSTARK Rescue, conjectured 128b (e=3)",
        n=2**22, k=2**20, F=ETHSTARK_P**3, lam=128,
        queries=55, pow=20, charged=Fraction(2),  # R = log2(1/rho) = 2
        note="rho=1/4 (blowup 4); eq.(19) lam >= min{zeta + R*s, log2|K|} - 1.",
    ),
    dict(
        name="ethSTARK Rescue, PROVEN 128b (e=4)",
        n=2**22, k=2**20, F=ETHSTARK_P**4, lam=128,
        queries=140, pow=20, charged=None,
        note="proven mode: query base sqrt(rho)(1+1/2m), m=3.",
    ),
    dict(
        name="Stwo/stwo-cairo prod 96b (log_blowup=1)",
        n=2**22, k=2**21, F=M31**4, lam=96,
        queries=70, pow=26, charged=Fraction(1),
        note="security_bits = pow_bits + log_blowup_factor * n_queries = 26 + 1*70. "
             "Circle domain (order 2^31 group), NOT mu_n: transfer expected, not formalized.",
    ),
    dict(
        name="Stwo multiverifier 96b (log_blowup=3)",
        n=2**24, k=2**21, F=M31**4, lam=96,
        queries=23, pow=27, charged=Fraction(3),
        note="pow_bits + log_blowup_factor*n_queries = 27 + 3*23 = 96 = SECURITY_BITS.",
    ),
    dict(
        name="Plonky3 bench KoalaBear^4 (log_blowup=1, 100q)",
        n=2**22, k=2**21, F=KOALABEAR**4, lam=116,
        queries=100, pow=16, charged=Fraction(1),
        note="conjectured_soundness_bits = log_blowup*num_queries + query_pow = 1*100+16.",
    ),
    dict(
        name="Plonky3 bench-ZK KoalaBear^4 (log_blowup=2, 100q)",
        n=2**22, k=2**20, F=KOALABEAR**4, lam=124,
        queries=100, pow=16, charged=Fraction(2),
        note="conjectured 2*100+16 = 216 bits, capped by uni-stark at num_modulus_bits = 124.",
    ),
    dict(
        name="Plonky3 KoalaBear^5 (BCSS25 128b provable target)",
        n=2**22, k=2**21, F=KOALABEAR**5, lam=128,
        queries=100, pow=16, charged=None,
        note="quintic extension added precisely to make 128-bit provable security fit.",
    ),
]

# fields to audit against the MCA existence threshold |F| >= 2^lam
FIELD_AUDIT = [
    ("Mersenne31 (base)", M31, 1),
    ("QM31 = M31^4 (Stwo SecureField)", M31, 4),
    ("BabyBear (base)", BABYBEAR, 1),
    ("BabyBear^4", BABYBEAR, 4),
    ("BabyBear^5", BABYBEAR, 5),
    ("KoalaBear (base)", KOALABEAR, 1),
    ("KoalaBear^4", KOALABEAR, 4),
    ("KoalaBear^5 (quintic)", KOALABEAR, 5),
    ("KoalaBear^8 (octic)", KOALABEAR, 8),
    ("Goldilocks (base)", GOLDILOCKS, 1),
    ("Goldilocks^2", GOLDILOCKS, 2),
    ("ethSTARK p (base)", ETHSTARK_P, 1),
    ("ethSTARK p^2", ETHSTARK_P, 2),
    ("ethSTARK p^3", ETHSTARK_P, 3),
    ("ethSTARK p^4", ETHSTARK_P, 4),
    ("BLS12-381 scalar", BLS_MODULUS, 1),
]


# --------------------------------------------------------------------------
# 2. output
# --------------------------------------------------------------------------


def bits_per_query(one_minus_delta):
    """-log2(1-delta), the bits of soundness one FRI query buys at radius delta."""
    return -lg(one_minus_delta)


def main():
    print("=" * 78)
    print("A. THE MCA EXISTENCE THRESHOLD  (M1)  --  |F| >= 2^lam or NO radius works")
    print("   Lean: MCA.mcaError_zero_eq (eps_mca(C,0) = 1/|F| EXACTLY),")
    print("         MCA.no_mca_admissible_of_field_lt.")
    print("   Reading: the batching/MCA step contributes at most log2|F| bits, exactly.")
    print("=" * 78)
    print(f"{'field':38} {'log2|F|':>14}  {'>=2^96':>7} {'>=2^100':>8} {'>=2^128':>8}")
    for nm, p, e in FIELD_AUDIT:
        F = p**e
        L = lg(F)
        print(f"{nm:38} {L:14.9f}  "
              f"{'PASS' if F >= 1 << 96 else 'FAIL':>7} "
              f"{'PASS' if F >= 1 << 100 else 'FAIL':>8} "
              f"{'PASS' if F >= 1 << 128 else 'FAIL':>8}")
    g2 = GOLDILOCKS**2
    print()
    print(f"  Goldilocks^2 = 2^128 - {(1 << 128) - g2} "
          f"= 2^128 * (1 - 2^{lg(Fraction((1 << 128) - g2, 1 << 128)):.4f})")
    print(f"  shortfall to 2^128: {128 - lg(g2):.3e} bits  (a factor "
          f"{float(Fraction(1 << 128, g2)):.12f})")
    print(f"  QM31 = M31^4 shortfall to 2^128: {128 - lg(M31**4):.9f} bits")

    print()
    print("=" * 78)
    print("B. THE SLIVER, AS AN ETHEREUM PRICE TAG")
    print("   The cheapest coset family (C2) at u = 128 needs C(127,64) > eps*|F|.")
    print("   Sliver.lean: 2^128/C(127,64) = 2*S_128 = 28.4147.. (log2 4.82857..),")
    print("                2^128/C(128,64) =   S_128 = 14.2074.. (log2 3.82857..).")
    print("=" * 78)
    c127 = comb(127, 64)
    c128 = comb(128, 64)
    print(f"  C(127,64) = {c127}")
    print(f"  C(128,64) = {c128}")
    print(f"  log2 C(127,64) = {lg(c127):.6f}   2^128/C(127,64) = "
          f"{float(Fraction(1 << 128, c127)):.4f}  (log2 {lg(Fraction(1 << 128, c127)):.5f})")
    print(f"  log2 C(128,64) = {lg(c128):.6f}   2^128/C(128,64) = "
          f"{float(Fraction(1 << 128, c128)):.4f}  (log2 {lg(Fraction(1 << 128, c128)):.5f})")

    print()
    print("=" * 78)
    print("C. PER-DEPLOYMENT: proven floor, proven ceiling, and the deployed radius")
    print("=" * 78)
    rows = []
    for d in DEPLOYMENTS:
        n, k, F, lam = d["n"], d["k"], d["F"], d["lam"]
        rho = Fraction(k, n)
        cap_ok, cap_factor = capacity_admissible(n, k, F, lam)
        jj = johnson_reach(n, k, F, lam)
        jp = packing_reach(n, k, F, lam)
        u, c, jcos = coset_ceiling(n, k, F, lam)
        fm = first_moment_ceiling(n, k, F, lam)
        # the binding proven ceiling on delta*_C (as a grid index)
        cands = [n - k - 1]  # capacity refuted (C1) whenever cap_ok is False
        if not cap_ok:
            cands.append(n - k - 1)
        if jcos is not None:
            cands.append(jcos)
        if fm is not None:
            cands.append(fm[1])
        jceil = min(cands)
        rows.append(dict(d=d, rho=rho, cap_ok=cap_ok, cap_factor=cap_factor,
                         jj=jj, jp=jp, u=u, c=c, jcos=jcos, fm=fm, jceil=jceil))

        print()
        print(f"--- {d['name']}")
        print(f"    n = 2^{n.bit_length()-1} = {n}   k = {k}   rho = {rho}   "
              f"log2|F| = {lg(F):.6f}   lam = {lam}")
        print(f"    eps*|F| = 2^{lg(Fraction(F, 1 << lam)):.4f}")
        print(f"    capacity radius (1-rho) = {float(1-rho):.8f}   "
              f"[C1] admissible: {cap_ok}")
        if not cap_ok:
            print(f"        REFUTED: C(n,k)/(eps*|F|) = 2^{lg(cap_factor):.1f}")
        print(f"    [F1] Johnson reach   j = {jj:>10}  delta = {jj/n:.8f}"
              f"   (Johnson radius {1 - (k/n)**0.5:.8f})")
        if jp is None:
            print(f"    [F2] packing reach   -- nothing")
        else:
            print(f"    [F2] packing reach   j = {jp:>10}  delta = {jp/n:.8f}"
                  f"   {'ABOVE' if jp > jj else 'below'} Johnson")
        if jcos is not None:
            print(f"    [C2] coset ceiling   u = {u}, c = {c}: delta*_C <= "
                  f"{jcos/n:.8f}  = (1-rho) - 1/{u}")
            sf = coset_shortfall_bits(n, k, F, lam, u // 2)
            if sf is not None:
                print(f"         next-cheaper family u = {u//2} misses the budget by "
                      f"{sf:.4f} bits -> costs a factor 2 in the ceiling gain")
        if fm is not None:
            print(f"    [C3] first-moment    m = {fm[0]}: delta*_C <= {fm[1]/n:.8f}")
        print(f"    ==> PROVEN BRACKET   {jj/n:.8f}  <=  delta*_C  <=  {jceil/n:.8f}"
              f"   (width {(jceil-jj)/n:.8f})")
        print(f"    note: {d['note']}")

    print()
    print("=" * 78)
    print("D. QUERY-COUNT ARITHMETIC  --  bits per FRI query at each radius")
    print("   A query at proximity delta buys -log2(1-delta) bits.")
    print("   radii: UDR (1-rho)/2 | Johnson 1-sqrt(rho)(1+1/20) [Plonky3 eta=sqrt(rho)/20]")
    print("        | capacity-conj 1-rho-rho/20 [Plonky3 CapacityBound]")
    print("        | flat capacity 1-rho [ethSTARK Conj.1 / Stwo security_bits]")
    print("        | OUR PROVEN CEILING (binding row of C)")
    print("=" * 78)
    hdr = (f"{'deployment':44} {'UDR':>6} {'John':>6} {'cap-eta':>8} "
           f"{'flat':>6} {'CEIL':>6}")
    print(hdr)
    for r in rows:
        d, rho, jceil, n = r["d"], r["rho"], r["jceil"], r["d"]["n"]
        b_udr = bits_per_query(Fraction(1 + rho, 2))
        srho = Fraction(1, 1)
        # sqrt(rho) is exact for rho = 2^-even; otherwise use the float display
        b_john = -_lg_float(1 - _sqrt(float(rho)) * 1.05)
        b_cap = bits_per_query(rho * Fraction(21, 20))
        b_flat = bits_per_query(rho)
        b_ceil = bits_per_query(Fraction(n - jceil, n))
        print(f"{d['name'][:44]:44} {b_udr:6.4f} {b_john:6.4f} {b_cap:8.4f} "
              f"{b_flat:6.4f} {b_ceil:6.4f}")

    print()
    print("   queries needed to reach the system's own lam, at each radius")
    print(f"{'deployment':44} {'lam':>4} {'pow':>4} {'dep.q':>6} "
          f"{'q@John':>7} {'q@flat':>7} {'q@CEIL':>7}")
    for r in rows:
        d, rho, jceil, n = r["d"], r["rho"], r["jceil"], r["d"]["n"]
        lam, pw, q = d["lam"], d["pow"] or 0, d["queries"]
        b_john = -_lg_float(1 - _sqrt(float(rho)) * 1.05)
        b_flat = float(bits_per_query(rho))
        b_ceil = float(bits_per_query(Fraction(n - jceil, n)))
        need = lam - pw
        qj = -(-need // 1) and int(need / b_john + 0.999999)
        qf = int(need / b_flat + 0.999999)
        qc = int(need / b_ceil + 0.999999)
        print(f"{d['name'][:44]:44} {lam:4d} {pw:4d} {str(q):>6} "
              f"{qj:7d} {qf:7d} {qc:7d}")

    print()
    print("   the deployed accounting vs the proven ceiling, at the deployed q")
    print(f"{'deployment':44} {'claims':>7} {'CEIL-max':>9} {'deficit':>8}")
    for r in rows:
        d, rho, jceil, n = r["d"], r["rho"], r["jceil"], r["d"]["n"]
        if d["charged"] is None or d["queries"] is None:
            continue
        claimed = float(d["charged"]) * d["queries"] + (d["pow"] or 0)
        ceil_max = float(bits_per_query(Fraction(n - jceil, n))) * d["queries"] + (d["pow"] or 0)
        print(f"{d['name'][:44]:44} {claimed:7.2f} {ceil_max:9.2f} "
              f"{claimed - ceil_max:8.2f}")

    print()
    print("=" * 78)
    print("E. WHERE THE COMPLETE PER-CODE RESOLUTION APPLIES  (C1 as an iff)")
    print("   delta*_C = 1 - rho EXACTLY  <=>  C(n,k) <= eps*|F|.")
    print("   Boundary, at eps* = 2^-128 and each deployed field:")
    print("=" * 78)
    print(f"{'field (rate 1/2)':38} {'largest n with C(n,n/2) <= eps*|F|':>36}")
    for nm, p, e in FIELD_AUDIT:
        F = p**e
        if F < 1 << 128:
            print(f"{nm:38} {'--  (eps*|F| < 1: no radius at all)':>36}")
            continue
        nmax = 0
        nn = 2
        while nn <= 4096:
            if comb(nn, nn // 2) * (1 << 128) <= F:
                nmax = nn
            nn += 2
        print(f"{nm:38} {nmax:>36}")
    print()
    print("   Smallest deployed domain is n = 8192 (PeerDAS ext blob); smallest")
    print("   deployed FRI domain is 2^22.  Every one is far above the boundary,")
    print("   so the COMPLETE resolution never applies to a deployed code, and")
    print("   the iff turns into a REFUTATION of the capacity radius there.")

    print()
    print("=" * 78)
    print("F. DAS / BLOB TABLE  (n = 8192, the smallest deployed domain)")
    print("=" * 78)
    n, k, F = 8192, 4096, BLS_MODULUS
    print(f"  n = {n}, k = {k}, rho = 1/2, F = BLS12-381 scalar (log2 = {lg(F):.6f})")
    print(f"  {'lam':>5} {'eps*|F|':>12} {'Johnson j':>10} {'pack j':>8} "
          f"{'coset u':>8} {'1st-mom j':>10} {'ceiling delta':>14}")
    for lam in (80, 96, 100, 112, 128):
        jj = johnson_reach(n, k, F, lam)
        jp = packing_reach(n, k, F, lam)
        u, c, jcos = coset_ceiling(n, k, F, lam)
        fm = first_moment_ceiling(n, k, F, lam)
        cands = [n - k - 1]
        if jcos is not None:
            cands.append(jcos)
        if fm is not None:
            cands.append(fm[1])
        jc = min(cands)
        print(f"  {lam:5d} {'2^%.2f' % lg(Fraction(F, 1 << lam)):>12} {jj:10d} "
              f"{jp if jp is not None else -1:8d} {u if u else -1:8d} "
              f"{fm[1] if fm else -1:10d} {jc/n:14.8f}")
    print()
    print("  The packing reach at every lam is far BELOW the Johnson reach, so the")
    print("  G-CAPREACH route improves NOTHING at n = 8192.  The frontier where it")
    print("  would help is measured next.")

    print()
    print("=" * 78)
    print("G. WHERE THE PACKING FRONTIER ACTUALLY SITS (rho = 1/2, eps* = 2^-128)")
    print("=" * 78)
    for nm, F in (("BLS12-381 scalar", BLS_MODULUS),
                  ("ethSTARK p^4", ETHSTARK_P**4),
                  ("ethSTARK p^3", ETHSTARK_P**3),
                  ("KoalaBear^5", KOALABEAR**5)):
        last_cap, last_beat = None, None
        nn = 4
        while nn <= 8192:
            kk = nn // 2
            ok, _ = capacity_admissible(nn, kk, F, 128)
            jp = packing_reach(nn, kk, F, 128)
            jj = johnson_reach(nn, kk, F, 128)
            if ok:
                last_cap = nn
            if jp is not None and jj is not None and jp > jj:
                last_beat = nn
            nn += 4
        print(f"  {nm:22} capacity reached up to n = {last_cap};  "
              f"packing beats Johnson up to n = {last_beat}")
    print()
    print("  Deployed n: 8192 (DAS) and 2^22 (FRI).  Both are 1-2 orders of")
    print("  magnitude above the frontier.  The per-code POSITIVE results are")
    print("  strongest exactly where nothing is deployed.")


# small float helpers kept out of the decision path
def _sqrt(x):
    import math

    return math.sqrt(x)


def _lg_float(x):
    import math

    return math.log2(x)


if __name__ == "__main__":
    main()
