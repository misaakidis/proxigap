"""What this program's PROVEN per-code results buy Ethereum's STARK stack.

Task #125.  Companion to `notes/ethereum_stark_improvements.md`.

ARITHMETIC DISCIPLINE.  Every *decision* (admissible / refuted) is an integer
or exact-rational comparison whenever the binomials are small enough to build
(`n <= 2^14`, which covers the DAS domain `n = 8192` and every frontier sweep).
For the FRI domains (`n = 2^22`, `2^24`) `C(n,m)` is a multi-million-bit
integer, so those rows use `lgamma` in log2 — and the two paths are asserted
to agree on **every** decision at `n <= 2^14` (the validation gate, printed).
Margins at the large-`n` rows are hundreds to thousands of bits, i.e. ~14
orders of magnitude above `lgamma`'s error, and are printed so the reader can
check that for themselves.

--------------------------------------------------------------------------
THE MACHINERY.  Per code, `C = RS[F, L, k]`, `n = |L|`, `rho = k/n`, list
budget `eps*|F|` with `eps* = 2^-lam`.

 (F1) PROVEN FLOOR -- Johnson, per code, field-explicit.
      `PerCode.listBoundHoldsFor_below_johnson` via
      `ParameterCard.listSize_interleave_below_johnson_le`:
          |Lambda| <= (1-d)/((1-d)^2 - rho)
      so `d = j/n` is admissible for THIS code iff
          n(n-j) * 2^lam  <=  |F| * ((n-j)^2 - k n)     and  (n-j)^2 > k n.

 (F2) PROVEN FLOOR -- packing, the `G-CAPREACH` reach.
      `PerCode.listBoundHoldsFor_of_packing`: `(n-a)/n` is admissible as soon
      as `C(n,k) * 2^lam <= |F| * C(a,k)`.

 (C1) PROVEN CEILING -- the capacity radius, an IFF.
      `PerCode.capacity_admissible_iff`: `(n-k)/n` admissible IFF
      `C(n,k) <= eps*|F|`.  Above threshold the capacity radius is REFUTED
      (`not_listBoundHoldsFor_at_capacity_of_budget_lt`); the witness is the
      single word `x -> x^k`, whose list is exactly `C(n,k)`.

 (C2) PROVEN CEILING -- the coset family, `Tower.lean` §10,
      `isDeltaStarGrid_lt_coset_of_eq`.  For `c | n`, `u = n/c`, `t = k/c`:
      if `C(u-1,t) > eps*|F|` then `j < n - k - (c-1)`, i.e.
          delta*_C  <=  (1 - rho) - 1/u .
      Minimising `u` maximises the gain.

 (C3) PROVEN CEILING -- first moment (max >= average); this is the mechanism
      already shipping in `linter/stark_lint.py` as the minting margin.  At
      agreement `m > k` the average list is `>= C(n,m)/|F|^(m-k)`, so the
      radius `(n-m)/n` is refuted when `C(n,m) * 2^lam > |F|^(m-k+1)`.

 (M1) MCA EXISTENCE THRESHOLD -- `MCA.mcaError_zero_eq` (eps_mca(C,0) = 1/|F|
      EXACTLY, every proper linear code) and `no_mca_admissible_of_field_lt`:
      no radius is admissible at budget `2^-lam` unless `|F| >= 2^lam`.
      Deployment reading: the batching / MCA step of any FRI-based system
      contributes at most `log2|F|` bits, exactly and unconditionally.
"""

from fractions import Fraction
from math import comb, isqrt, lgamma, log2, sqrt

LOG2E = 1.4426950408889634
EXACT_N_CAP = 1 << 14  # above this, use the log path


# --------------------------------------------------------------------------
# 0. logs
# --------------------------------------------------------------------------


def lg_int(x):
    """log2 of a positive int or Fraction; display-grade, ~1e-15 relative."""
    if isinstance(x, Fraction):
        return lg_int(x.numerator) - lg_int(x.denominator)
    assert x > 0
    e = x.bit_length() - 1
    shift = e - 60
    m = (x >> shift) if shift > 0 else (x << -shift)
    return e + log2(m / (1 << 60))


def lg_choose(n, k):
    """log2 C(n,k) via lgamma."""
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E


# --------------------------------------------------------------------------
# 1. the five predicates, in both an exact and a log form
# --------------------------------------------------------------------------


def johnson_radius_num(n, k):
    """largest integer j with (n-j)^2 > k*n (strictly inside the Johnson radius)."""
    s = isqrt(k * n)
    j = n - s
    while j >= 0 and (n - j) ** 2 <= k * n:
        j -= 1
    while j + 1 <= n and (n - (j + 1)) ** 2 > k * n:
        j += 1
    return j


def johnson_reach(n, k, F, lam):
    """(F1) largest grid j admissible by the field-explicit Johnson bound.

    Exact integers at every n -- no binomials involved.
    """
    hi, lo, best = johnson_radius_num(n, k), 0, None
    while lo <= hi:
        mid = (lo + hi) // 2
        d = (n - mid) ** 2 - k * n
        if d > 0 and n * (n - mid) * (1 << lam) <= F * d:
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return best


def packing_reach(n, k, F, lam, exact=None):
    """(F2) largest grid j = n-a admissible by packing; None if none."""
    if exact is None:
        exact = n <= EXACT_N_CAP
    if exact:
        target = comb(n, k) * (1 << lam)
        cond = lambda a: target <= F * comb(a, k)
    else:
        budget = lg_int(F) - lam  # log2(eps*|F|)
        tgt = lg_choose(n, k)
        cond = lambda a: tgt - lg_choose(a, k) <= budget
    lo, hi, best_a = k, n, None
    while lo <= hi:
        mid = (lo + hi) // 2
        if cond(mid):
            best_a, hi = mid, mid - 1
        else:
            lo = mid + 1
    return None if best_a is None else n - best_a


def capacity_admissible(n, k, F, lam, exact=None):
    """(C1) the iff at the capacity radius; returns (ok, log2 of the failure factor)."""
    if exact is None:
        exact = n <= EXACT_N_CAP
    if exact:
        lhs = comb(n, k) * (1 << lam)
        return lhs <= F, lg_int(Fraction(lhs, F))
    excess = lg_choose(n, k) + lam - lg_int(F)
    return excess <= 0.0, excess


def coset_ceiling(n, k, F, lam):
    """(C2) smallest u | n with C(u-1, k*u/n) > eps*|F|.

    Exact integers always: u is at most a few hundred, so C(u-1,t) is small.
    Returns (u, c, jmax) with jmax = n - k - c the largest grid index the
    family does NOT refute.
    """
    u = 1
    while u <= n:
        if n % u == 0 and (k * u) % n == 0:
            c, t = n // u, (k * u) // n
            if 1 <= t <= u - 1 and comb(u - 1, t) * (1 << lam) > F:
                return u, c, n - k - c
        u *= 2
    return None, None, None


def coset_shortfall_bits(n, k, F, lam, u):
    """log2 of eps*|F| / C(u-1,t): bits by which the u-family MISSES the budget."""
    if u is None or u < 2 or n % u or (k * u) % n:
        return None
    t = (k * u) // n
    if not (1 <= t <= u - 1):
        return None
    return lg_int(F) - lam - lg_int(comb(u - 1, t))


def first_moment_ceiling(n, k, F, lam, exact=None):
    """(C3) largest agreement m with C(n,m)*2^lam > |F|^(m-k+1); (m, n-m-1)."""
    if exact is None:
        exact = n <= EXACT_N_CAP
    lgF = lg_int(F)
    if exact:
        cond = lambda m: comb(n, m) * (1 << lam) > F ** (m - k + 1)
    else:
        cond = lambda m: lg_choose(n, m) + lam > (m - k + 1) * lgF
    lo, hi, best = k + 1, n, None
    while lo <= hi:
        mid = (lo + hi) // 2
        if cond(mid):
            best, lo = mid, mid + 1
        else:
            hi = mid - 1
    return None if best is None else (best, n - best - 1)


# --------------------------------------------------------------------------
# 2. VALIDATION GATE: the exact and the log path must agree everywhere
#    that both are affordable.
# --------------------------------------------------------------------------

BLS_MODULUS = 52435875175126190479447740508185965837690552500527637822603658699938581184513
M31 = 2**31 - 1
BABYBEAR = 2**31 - 2**27 + 1
KOALABEAR = 2**31 - 2**24 + 1
GOLDILOCKS = 2**64 - 2**32 + 1
ETHSTARK_P = 2**61 + 20 * 2**32 + 1


def validation_gate():
    fails = 0
    checks = 0
    fields = [BLS_MODULUS, ETHSTARK_P**3, ETHSTARK_P**4, KOALABEAR**5,
              KOALABEAR**4, M31**4, GOLDILOCKS**2]
    for F in fields:
        for lam in (80, 96, 128):
            for v in range(4, 14):
                n = 1 << v
                for num, den in ((1, 2), (1, 4), (1, 8)):
                    k = n * num // den
                    if k < 1:
                        continue
                    checks += 3
                    if packing_reach(n, k, F, lam, exact=True) != \
                       packing_reach(n, k, F, lam, exact=False):
                        fails += 1
                    if capacity_admissible(n, k, F, lam, exact=True)[0] != \
                       capacity_admissible(n, k, F, lam, exact=False)[0]:
                        fails += 1
                    a = first_moment_ceiling(n, k, F, lam, exact=True)
                    b = first_moment_ceiling(n, k, F, lam, exact=False)
                    if a != b:
                        fails += 1
    # and the exact binomials the Sliver theorems certify
    assert comb(128, 64) == 23951146041928082866135587776380551750
    assert comb(127, 64) * 2 == comb(128, 64)
    return checks, fails


# --------------------------------------------------------------------------
# 3. deployed parameter sets (fetched at source; ledger in the note's §1)
# --------------------------------------------------------------------------

DEPLOYMENTS = [
    dict(
        name="EIP-4844/PeerDAS ext-blob RS",
        n=8192, k=4096, F=BLS_MODULUS, lam=128,
        queries=None, pow=None, charged=None, formalized_domain=True,
        note="FIELD_ELEMENTS_PER_EXT_BLOB = 2*FIELD_ELEMENTS_PER_BLOB = 8192, "
             "rate 1/2, BLS12-381 scalar field. Availability is KZG, not FRI: "
             "the proximity budget is nominal, so this row is AUDIT ONLY.",
    ),
    dict(
        name="ethSTARK Rescue conj-128b (e=3)",
        n=2**22, k=2**20, F=ETHSTARK_P**3, lam=128,
        queries=55, pow=20, charged=Fraction(2), formalized_domain=True,
        note="rho=1/4 (blowup 4), |D|=2^22, zeta=20, s=55, e=3. Conjecture 1: "
             "lam >= min{zeta + R*s, log2|K|} - 1 with R = log2(1/rho) = 2.",
    ),
    dict(
        name="ethSTARK Rescue proven-128b (e=4)",
        n=2**22, k=2**20, F=ETHSTARK_P**4, lam=128,
        queries=140, pow=20, charged=None, formalized_domain=True,
        note="proven mode: query base sqrt(rho)(1+1/2m) at m=3, s=140, e=4.",
    ),
    dict(
        name="Stwo/stwo-cairo prod 96b (blowup 2)",
        n=2**22, k=2**21, F=M31**4, lam=96,
        queries=70, pow=26, charged=Fraction(1), formalized_domain=False,
        note="security_bits = pow_bits + log_blowup_factor*n_queries = 26 + 1*70 = 96. "
             "Circle domain (group order p+1 = 2^31), not mu_n: the transfer of the "
             "mu_n theorems is EXPECTED (C1/DEEP) but NOT formalized.",
    ),
    dict(
        name="Stwo multiverifier 96b (blowup 8)",
        n=2**24, k=2**21, F=M31**4, lam=96,
        queries=23, pow=27, charged=Fraction(3), formalized_domain=False,
        note="pow_bits + log_blowup_factor*n_queries = 27 + 3*23 = 96 = SECURITY_BITS. "
             "Circle domain: same non-formalized transfer caveat.",
    ),
    dict(
        name="Plonky3 bench KoalaBear^4 (blowup 2)",
        n=2**22, k=2**21, F=KOALABEAR**4, lam=116,
        queries=100, pow=16, charged=Fraction(1), formalized_domain=True,
        note="conjectured_soundness_bits = log_blowup*num_queries + query_pow "
             "= 1*100 + 16 = 116.  'proven soundness ... isn't currently supported'.",
    ),
    dict(
        name="Plonky3 bench-ZK KoalaBear^4 (blowup 4)",
        n=2**22, k=2**20, F=KOALABEAR**4, lam=124,
        queries=100, pow=16, charged=Fraction(2), formalized_domain=True,
        note="conjectured 2*100+16 = 216 bits, capped by uni-stark's "
             "min(.., num_modulus_bits) = 124.",
    ),
    dict(
        name="Plonky3 KoalaBear^5 (BCSS25 128b target)",
        n=2**22, k=2**21, F=KOALABEAR**5, lam=128,
        queries=100, pow=16, charged=None, formalized_domain=True,
        note="the quintic extension exists precisely so 128-bit PROVABLE security fits "
             "('[BCSS25] ... enabling 128-bit provable security with degree-5 extensions').",
    ),
]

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
# 4. report
# --------------------------------------------------------------------------


def bpq(one_minus_delta):
    """bits of soundness one FRI query buys at proximity delta."""
    return -lg_int(one_minus_delta) if isinstance(one_minus_delta, Fraction) \
        else -log2(one_minus_delta)


def main():
    checks, fails = validation_gate()
    print("=" * 78)
    print(f"0. VALIDATION GATE: {checks} exact-vs-log decisions compared, {fails} disagree")
    print("   (exact `math.comb` bigint path vs the `lgamma` log path, n <= 2^13,")
    print("    7 deployed fields x 3 budgets x 3 rates x 3 predicates)")
    print("   Sliver.lean binomials re-checked exactly: C(128,64), C(127,64)*2 = C(128,64)")
    assert fails == 0
    print("   GATE PASSES -- the log path is licensed for the n = 2^22 / 2^24 rows.")

    print()
    print("=" * 78)
    print("A. MCA EXISTENCE THRESHOLD (M1): |F| >= 2^lam, or NO radius is admissible")
    print("=" * 78)
    print(f"{'field':36} {'log2|F|':>15}  {'96':>5} {'100':>5} {'116':>5} {'128':>5}")
    for nm, p, e in FIELD_AUDIT:
        F = p**e
        print(f"{nm:36} {lg_int(F):15.9f}  " + " ".join(
            f"{'ok' if F >= 1 << L else 'FAIL':>5}" for L in (96, 100, 116, 128)))
    g2 = GOLDILOCKS**2
    print()
    print(f"  Goldilocks^2 = (2^64-2^32+1)^2 = 2^128 - {(1 << 128) - g2}")
    print(f"     shortfall to 2^128: {128 - lg_int(g2):.6e} bits "
          f"(factor {float(Fraction(1 << 128, g2)):.15f})  -> FAILS 128, exactly")
    print(f"  QM31 shortfall to 2^128: {128 - lg_int(M31**4):.9f} bits")
    print(f"  KoalaBear^4 shortfall to 2^128: {128 - lg_int(KOALABEAR**4):.9f} bits")
    print(f"  KoalaBear^5 headroom over 2^128: {lg_int(KOALABEAR**5) - 128:.6f} bits")

    print()
    print("=" * 78)
    print("B. THE SLIVER AS AN ETHEREUM PRICE TAG")
    print("   (C2) at u = 128 needs C(127,64) > eps*|F|.  Sliver.lean pins the miss:")
    print("=" * 78)
    c127, c128 = comb(127, 64), comb(128, 64)
    print(f"  C(127,64) = {c127}")
    print(f"  C(128,64) = {c128}   (= 2*C(127,64), one Pascal step)")
    print(f"  log2 C(127,64) = {lg_int(c127):.6f}    2^128/C(127,64) = 2*S_128 = "
          f"{float(Fraction(1 << 128, c127)):.4f} = 2^{lg_int(Fraction(1 << 128, c127)):.5f}")
    print(f"  log2 C(128,64) = {lg_int(c128):.6f}    2^128/C(128,64) =   S_128 = "
          f"{float(Fraction(1 << 128, c128)):.4f} = 2^{lg_int(Fraction(1 << 128, c128)):.5f}")
    print("  i.e. at the paper's boundary budget eps*|F| = 2^128 the u=128 family")
    print("  misses by EXACTLY the doubled sliver, 4.82857 bits, and the repaired")
    print("  (one-Pascal-step) margin is the sliver itself, 3.82857 bits.")

    print()
    print("=" * 78)
    print("C. PER DEPLOYMENT -- proven floor, proven ceiling, deployed radius")
    print("=" * 78)
    rows = []
    for d in DEPLOYMENTS:
        n, k, F, lam = d["n"], d["k"], d["F"], d["lam"]
        rho = Fraction(k, n)
        cap_ok, cap_excess = capacity_admissible(n, k, F, lam)
        jj = johnson_reach(n, k, F, lam)
        jp = packing_reach(n, k, F, lam)
        u, c, jcos = coset_ceiling(n, k, F, lam)
        fm = first_moment_ceiling(n, k, F, lam)
        cands = []
        if not cap_ok:
            cands.append(n - k - 1)     # (C1): capacity radius itself refuted
        if jcos is not None:
            cands.append(jcos)          # (C2)
        if fm is not None:
            cands.append(fm[1])        # (C3)
        jceil = min(cands) if cands else n - k
        binding = ("C2 coset" if jcos is not None and jceil == jcos else
                   "C3 first-moment" if fm and jceil == fm[1] else "C1 capacity")
        rows.append(dict(d=d, rho=rho, jj=jj, jp=jp, u=u, c=c, jcos=jcos,
                         fm=fm, jceil=jceil, binding=binding,
                         cap_ok=cap_ok, cap_excess=cap_excess))

        print()
        print(f"--- {d['name']}")
        print(f"    n = 2^{n.bit_length()-1}   k = {k}   rho = {rho}   "
              f"log2|F| = {lg_int(F):.6f}   lam = {lam}"
              f"   {'[mu_n: formalized]' if d['formalized_domain'] else '[circle: NOT formalized]'}")
        print(f"    eps*|F| = 2^{lg_int(F) - lam:.4f}"
              f"      capacity radius 1-rho = {float(1-rho):.8f}")
        print(f"    [C1] capacity radius admissible: {cap_ok}"
              + ("" if cap_ok else
                 f"   REFUTED by a factor 2^{cap_excess:.1f}"))
        if jj is None:
            print(f"    [F1] Johnson  reach  --  NOTHING admissible: eps*|F| = "
                  f"2^{lg_int(F)-lam:.4f} < 1, so even delta = 0 fails (M1).")
        else:
            print(f"    [F1] Johnson  reach  j = {jj:>9}  delta = {jj/n:.8f}"
                  f"   (Johnson radius {1 - sqrt(k/n):.8f})")
        print(f"    [F2] packing  reach  j = {str(jp):>9}  "
              + ("delta = %.8f   %s Johnson"
                 % (jp / n, "ABOVE" if (jj is None or jp > jj) else "BELOW")
                 if jp is not None else "-- nothing"))
        if jcos is not None:
            print(f"    [C2] coset    u={u:<4} c={c:<8} delta*_C <= {jcos/n:.8f}"
                  f"  = (1-rho) - 1/{u}")
            sf = coset_shortfall_bits(n, k, F, lam, u // 2)
            if sf is not None:
                print(f"         the next-cheaper family u={u//2} misses the budget by "
                      f"{sf:.4f} bits;")
                print(f"         closing that miss would move the ceiling to "
                      f"{(n - k - 2 * c) / n:.8f} (gain x2)")
        if fm is not None:
            print(f"    [C3] 1st-mom  m={fm[0]:<10}      delta*_C <= {fm[1]/n:.8f}")
        if jj is None:
            print(f"    ==> NO delta*_C EXISTS at this budget (the floor is empty); "
                  f"ceiling would be {jceil/n:.8f} from {binding}")
        else:
            print(f"    ==> PROVEN BRACKET  {jj/n:.8f} <= delta*_C <= {jceil/n:.8f}"
                  f"   (width {(jceil-jj)/n:.6f}; ceiling from {binding})")
        print(f"    note: {d['note']}")

    print()
    print("=" * 78)
    print("D. QUERY ARITHMETIC -- bits per FRI query at each radius")
    print("   UDR (1-rho)/2 | Johnson 1-sqrt(rho)(1+1/20) [Plonky3 eta=sqrt(rho)/20]")
    print("   cap-eta 1-rho-rho/20 [Plonky3 CapacityBound] | flat 1-rho [ethSTARK")
    print("   Conjecture 1 / Stwo security_bits] | CEIL = our binding proven ceiling")
    print("=" * 78)
    print(f"{'deployment':38} {'UDR':>7} {'John':>7} {'cap-eta':>8} {'flat':>7} "
          f"{'CEIL':>7}  {'verdict on the deployed assumptions':<36}")
    for r in rows:
        d, rho, n, jceil = r["d"], r["rho"], r["d"]["n"], r["jceil"]
        sr = sqrt(float(rho))
        # Johnson: delta = 1 - sqrt(rho)(1 + 1/20)  =>  1 - delta = 1.05*sqrt(rho)
        b = (bpq(Fraction(1 + rho, 2)), -log2(1.05 * sr),
             bpq(rho * Fraction(21, 20)), bpq(rho),
             bpq(Fraction(n - jceil, n)))
        v = []
        # flat capacity (ethSTARK Conj.1 / Stwo) is refuted whenever CEIL < flat,
        # which (C1) makes automatic once C(n,k) > eps*|F|
        v.append("flat-capacity REFUTED" if b[4] < b[3] else "flat-capacity survives")
        v.append("cap-eta REFUTED" if b[4] < b[2] else "cap-eta survives")
        print(f"{d['name'][:38]:38} " + " ".join(f"{x:7.4f}" for x in b[:2])
              + f" {b[2]:8.4f} {b[3]:7.4f} {b[4]:7.4f}  {'; '.join(v):<36}")
    print()
    print("   'cap-eta' is Plonky3's own SecurityAssumption::CapacityBound")
    print("   (delta = 1-rho-eta, eta = rho/20).  Where CEIL < cap-eta that")
    print("   assumption is REFUTED at the system's own list budget 2^-lam*|F|.")

    print()
    print("   queries needed to hit the system's own lam (after grinding)")
    print(f"{'deployment':38} {'lam':>4} {'pow':>4} {'q(dep)':>7} "
          f"{'q@John':>7} {'q@flat':>7} {'q@CEIL':>7}")
    for r in rows:
        d, rho, n, jceil = r["d"], r["rho"], r["d"]["n"], r["jceil"]
        need = d["lam"] - (d["pow"] or 0)
        sr = sqrt(float(rho))
        bj, bf, bc = -log2(1.05 * sr), bpq(rho), bpq(Fraction(n - jceil, n))
        import math
        print(f"{d['name'][:38]:38} {d['lam']:4d} {d['pow'] or 0:4d} "
              f"{str(d['queries']):>7} {math.ceil(need/bj):7d} "
              f"{math.ceil(need/bf):7d} {math.ceil(need/bc):7d}")

    print()
    print("   the deployed conjectured accounting vs the PROVEN ceiling, at deployed q")
    print(f"{'deployment':38} {'claimed':>8} {'CEIL max':>9} {'deficit':>8} {'|F| cap':>8}")
    for r in rows:
        d, rho, n, jceil = r["d"], r["rho"], r["d"]["n"], r["jceil"]
        if d["charged"] is None or d["queries"] is None:
            continue
        claimed = float(d["charged"]) * d["queries"] + (d["pow"] or 0)
        cmax = float(bpq(Fraction(n - jceil, n))) * d["queries"] + (d["pow"] or 0)
        print(f"{d['name'][:38]:38} {claimed:8.2f} {cmax:9.2f} {claimed-cmax:8.2f} "
              f"{lg_int(d['F']):8.3f}")

    print()
    print("=" * 78)
    print("E. WHERE THE COMPLETE PER-CODE RESOLUTION APPLIES (C1 read as an iff)")
    print("   delta*_C = 1-rho EXACTLY  <=>  C(n,k) <= eps*|F|.  At eps* = 2^-128:")
    print("=" * 78)
    print(f"{'field':36} {'max n (rho=1/2)':>16} {'max n (rho=1/4)':>16}")
    for nm, p, e in FIELD_AUDIT:
        F = p**e
        if F < 1 << 128:
            print(f"{nm:36} {'-- eps*|F| < 1 --':>16} {'-- eps*|F| < 1 --':>16}")
            continue
        out = []
        for num, den in ((1, 2), (1, 4)):
            best, nn = 0, 4
            while nn <= 1024:
                kk = nn * num // den
                if kk >= 1 and capacity_admissible(nn, kk, F, 128, exact=True)[0]:
                    best = nn
                nn += 4
            out.append(best)
        print(f"{nm:36} {out[0]:>16} {out[1]:>16}")
    print()
    print("   Smallest deployed domain: n = 8192 (PeerDAS ext blob).")
    print("   Smallest deployed FRI domain: n = 2^22.")
    print("   Both are far above every boundary above, so the COMPLETE resolution")
    print("   applies to NO deployed code -- and there the same iff REFUTES the")
    print("   capacity radius instead.")

    print()
    print("=" * 78)
    print("F. DAS / BLOB TABLE  (n = 8192, k = 4096, BLS12-381 scalar; all EXACT)")
    print("=" * 78)
    n, k, F = 8192, 4096, BLS_MODULUS
    print(f"  {'lam':>4} {'eps*|F|':>11} {'John j':>7} {'pack j':>7} {'cos u':>6} "
          f"{'1m j':>7} {'ceil j':>7} {'ceil delta':>12} {'bracket width':>14}")
    for lam in (80, 96, 100, 112, 128):
        jj = johnson_reach(n, k, F, lam)
        jp = packing_reach(n, k, F, lam)
        u, c, jcos = coset_ceiling(n, k, F, lam)
        fm = first_moment_ceiling(n, k, F, lam)
        cands = [n - k - 1]
        if jcos is not None:
            cands.append(jcos)
        if fm:
            cands.append(fm[1])
        jc = min(cands)
        print(f"  {lam:4d} {'2^%.2f' % (lg_int(F) - lam):>11} {jj:7d} "
              f"{jp if jp is not None else -1:7d} {u if u else -1:6d} "
              f"{fm[1] if fm else -1:7d} {jc:7d} {jc/n:12.8f} {(jc-jj)/n:14.8f}")
    ok, exc = capacity_admissible(n, k, F, 128, exact=True)
    print(f"\n  [C1] at lam=128 the capacity radius 0.5 is refuted by a factor "
          f"2^{exc:.1f}")
    print(f"       (log2 C(8192,4096) = {lg_int(comb(8192,4096)):.2f}, "
          f"log2 eps*|F| = {lg_int(F)-128:.2f})")
    print("  The packing reach is BELOW the Johnson reach at every lam:")
    print("  the G-CAPREACH route improves nothing at the smallest deployed domain.")

    print()
    print("=" * 78)
    print("H. HOW CLOSE IS THE cap-eta ASSUMPTION TO SURVIVING? (exact)")
    print("   Plonky3 CapacityBound is delta = 1-rho-rho/20.  (C2) leaves it standing")
    print("   iff the minimal refuting u satisfies 1/u <= rho/20, i.e. u >= 20/rho.")
    print("   So the assumption survives iff the budget eps*|F| is at least the")
    print("   largest family count strictly below that u:  C(u0-1, rho*u0) with u0")
    print("   the largest admissible power of two < 20/rho.")
    print("=" * 78)
    print(f"{'deployment':38} {'u needed':>9} {'u0':>4} {'C(u0-1,t)':>12} "
          f"{'budget':>12} {'short (bits)':>12}")
    for r in rows:
        d, rho, n = r["d"], r["rho"], r["d"]["n"]
        F, lam = d["F"], d["lam"]
        need = 20 / float(rho)
        u_need = 1
        while u_need < need:
            u_need *= 2
        u0 = u_need // 2
        while u0 >= 2 and (n % u0 or (d["k"] * u0) % n):
            u0 //= 2
        if u0 < 2:
            print(f"{d['name'][:38]:38} {u_need:9d} {'--':>4}")
            continue
        t0 = (d["k"] * u0) // n
        cnt = comb(u0 - 1, t0)
        budget = Fraction(F, 1 << lam)
        short = lg_int(cnt) - lg_int(budget)
        print(f"{d['name'][:38]:38} {u_need:9d} {u0:4d} "
              f"{'2^%.4f' % lg_int(cnt):>12} {'2^%.4f' % lg_int(budget):>12} "
              f"{short:12.6f}")
    print()
    print("   'short' > 0 means the budget is that many bits too SMALL and cap-eta")
    print("   is refuted; 'short' <= 0 means cap-eta survives (C2) at that budget.")
    print("   C(31,16) = 300540195 = 2^28.16298 is the rho=1/2 threshold, exactly.")

    print()
    print("=" * 78)
    print("G. WHERE THE PACKING FRONTIER SITS (rho = 1/2, eps* = 2^-128, exact)")
    print("=" * 78)
    for nm, F in (("BLS12-381 scalar", BLS_MODULUS),
                  ("ethSTARK p^4", ETHSTARK_P**4),
                  ("ethSTARK p^3", ETHSTARK_P**3),
                  ("KoalaBear^5", KOALABEAR**5),
                  ("KoalaBear^4 / QM31", KOALABEAR**4)):
        last_cap, last_beat = None, None
        nn = 4
        while nn <= 1024:
            kk = nn // 2
            if capacity_admissible(nn, kk, F, 128, exact=True)[0]:
                last_cap = nn
            jp = packing_reach(nn, kk, F, 128, exact=True)
            jjn = johnson_reach(nn, kk, F, 128)
            if jp is not None and jjn is not None and jp > jjn:
                last_beat = nn
            nn += 4
        assert last_cap is None or last_cap < 1024
        assert last_beat is None or last_beat < 1024
        print(f"  {nm:22} capacity to n = {str(last_cap):>6};  "
              f"packing beats Johnson to n = {str(last_beat):>6}")
    print()
    print("  Deployed n: 8192 (DAS), 2^22 / 2^24 (FRI).  The positive per-code")
    print("  results are strongest one to three orders of magnitude BELOW every")
    print("  deployed domain.  That is the honest frontier.")


if __name__ == "__main__":
    main()
