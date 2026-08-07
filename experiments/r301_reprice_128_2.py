#!/usr/bin/env python3
"""R301 -- RE-PRICING THE (128,2) q=1 CELL, AND THE TYPE OF R281's 96 BITS.

THE COMMISSION.  R292(d) parks the (128,2) q=1 cell -- the one cell whose
measurement would settle the Goldilocks crossing -- with R281's theorem bound
"~96 bits against a 64-bit prime".  The brief for this round proposes that 96
bits of search over short lattice vectors is not 96 bits of work, because
R299 recovered that a sporadic is a nonzero point of an index-p lattice and
LLL/BKZ handle far worse.  IT INSTRUCTS THAT THE TYPE QUESTION BE DECIDED
FIRST: if the 96 bits is not a POINT COUNT, reduction buys nothing.

THIS FILE DECIDES THE TYPE BY RE-DERIVATION (R289), then prices the cell for
real.  Nothing is carried: the exponent is rebuilt from R281's defining
Parseval/AM-GM derivation, and the enumeration cost is MEASURED, not
estimated from folklore.

SECTIONS
  1  Re-derive R281's bound from its defining source.  What does 96 count?
  2  The type test: three independent discriminators between a magnitude
     and a cardinality.
  3  The lattice branch: does R299's index-p lattice live at this cell, and
     is the 96-bit object a vector in it?  Both ideal/non-ideal branches.
  4  The norm engine (exact, halving recursion) + validation against the
     banked P_max(16,4) q=1 = 15,761.
  5  The REAL cost of (128,2) q=1, measured.
  6  The enumeration, if section 5 says it is affordable.
  7  Frontier verdict.

EXACTNESS.  All norms are exact integers computed by a negacyclic halving
recursion; no floats decide anything.  Deterministic, no wall-clock in the
verdict path (timings are printed as timings and feed no verdict).

Run: python3 experiments/r301_reprice_128_2.py
"""
import sys
import time
from math import comb, log2, gcd
from itertools import combinations

# ----------------------------------------------------------------------------
# exact negacyclic norm engine
# ----------------------------------------------------------------------------


def negacyclic_mul(a, b, m):
    """(a*b) mod (y^m + 1), exact integer coefficients."""
    out = [0] * m
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if not bj:
                continue
            k = i + j
            if k < m:
                out[k] += ai * bj
            else:
                out[k - m] -= ai * bj
    return out


def norm_negacyclic(f, m):
    """|N(f(zeta))| for zeta a primitive 2m-th root, m a power of 2.

    Computes Res(f, y^m + 1) up to sign by the halving identity

        f(x) f(-x) = f0(x^2)^2 - x^2 f1(x^2)^2,

    so with g(y) = f0(y)^2 - y f1(y)^2 in Z[y]/(y^(m/2)+1) one has
    |N_m(f)| = |N_{m/2}(g)|.  Derived here, not cited: as x runs over the
    roots of x^m+1 so does -x, hence prod f(-x) = prod f(x); and x^2 runs
    over the roots of y^(m/2)+1 hitting each twice.
    """
    f = list(f)
    while m > 1:
        h = m // 2
        f0 = f[0::2]
        f1 = f[1::2]
        s0 = negacyclic_mul(f0, f0, h)
        s1 = negacyclic_mul(f1, f1, h)
        # g = f0^2 - y*f1^2  in Z[y]/(y^h + 1)
        g = list(s0)
        # multiply s1 by y (negacyclic shift) then subtract
        shifted = [-s1[h - 1]] + s1[:h - 1]
        for i in range(h):
            g[i] -= shifted[i]
        f = g
        m = h
    # m == 1: ring is Z[y]/(y+1), y = -1; f is a length-1 list already reduced
    return abs(f[0])


def config_vector(A, B, n):
    """The witness element sum_{a in A} zeta^a - sum_{b in B} zeta^b, written
    in the power basis of Q(zeta_n), n = 2^v, i.e. reduced mod x^(n/2)+1."""
    half = n // 2
    v = [0] * half
    for a in A:
        if a < half:
            v[a] += 1
        else:
            v[a - half] -= 1
    for b in B:
        if b < half:
            v[b] -= 1
        else:
            v[b - half] += 1
    return v


def witness_norm(A, B, n):
    return norm_negacyclic(config_vector(A, B, n), n // 2)


# ----------------------------------------------------------------------------
# factorization (deterministic; Pollard rho with Brent, fixed seeds)
# ----------------------------------------------------------------------------

_SMALL = []


def _sieve(lim):
    global _SMALL
    if _SMALL:
        return _SMALL
    s = bytearray([1]) * lim
    s[0] = s[1] = 0
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    _SMALL = [i for i in range(lim) if s[i]]
    return _SMALL


def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n, c):
    if n % 2 == 0:
        return 2
    x = y = 2
    d = 1
    while d == 1:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = gcd(abs(x - y), n)
    return d if d != n else None


def factorize(n):
    """Deterministic factorization: trial division then Pollard rho with a
    fixed increasing sequence of c values.  Returns a sorted prime list."""
    out = []
    for p in _sieve(100000):
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
    if n == 1:
        return sorted(out)
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            out.append(m)
            continue
        d = None
        c = 1
        while d is None:
            d = _rho(m, c)
            c += 1
        stack.append(d)
        stack.append(m // d)
    return sorted(out)


# ----------------------------------------------------------------------------
def rule(s=""):
    print("\n" + "=" * 78)
    if s:
        print(s)
        print("=" * 78)


def main():
    out = []

    # ========================================================================
    rule("1  RE-DERIVING R281's BOUND FROM ITS DEFINING SOURCE (R289)")
    print("""
R281(d), verbatim from the ledger:

  "THE BOUND HALF IS A THEOREM, derived in two lines from R89's banked
   Parseval identity mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||^2 <= 4t via
   AM-GM -- N^2 = prod|c^(m)|^2 <= (mean)^phi <= (4t)^phi, hence EVERY q=1
   LEDGER VALUE WITH x_1 != 0 OBEYS N <= (4t)^{phi/2}."

RE-DERIVED HERE FROM THE DEFINITIONS, NOT CARRIED:

  N = |N_{Q(zeta_n)/Q}(s_1)| = prod_{m odd mod 2n} |c^(m)|,  phi = phi(n)
      factors, so N^2 = prod_{m} |c^(m)|^2 over phi factors.
  AM-GM on the phi nonnegative reals |c^(m)|^2:
      prod |c^(m)|^2 <= ( (1/phi) sum |c^(m)|^2 )^phi = (mean)^phi.
  Parseval (R89): mean_{m odd} |c^(m)|^2 = 4t - ||c_fold||^2 <= 4t.
  Hence N^2 <= (4t)^phi and N <= (4t)^{phi/2}.

  For n = 2^v, phi(n) = n/2, so phi/2 = n/4 and

      log2 N  <=  (n/4) * log2(4t).                              [THEOREM]

  Every ledger value at the cell divides ... no: IS bounded by this.  A
  prime dividing a nonzero ledger value is at most that value, so
      log2 P_max(n,t,q=1) <= (n/4) log2(4t).
""")
    n, t = 128, 2
    exponent = n // 4                       # phi/2
    base = 4 * t
    bound_bits = exponent * log2(base)
    bound_int = base ** exponent
    print(f"  AT THE CELL (n,t) = ({n},{t}):")
    print(f"    phi(n)        = {n // 2}")
    print(f"    phi/2 = n/4   = {exponent}")
    print(f"    4t            = {base}")
    print(f"    (4t)^(phi/2)  = {base}^{exponent} = {bound_int}")
    print(f"    log2 of it    = {bound_bits:.4f} bits   "
          f"(exact: {exponent} * log2({base}) = {exponent}*3 = "
          f"{exponent * 3})")
    assert bound_int == 2 ** 96, "8^32 must be 2^96"
    print(f"    THE BOUND IS EXACTLY 2^96, an INTEGER.  96 is its BIT LENGTH.")
    print(f"    Goldilocks = 2^64 - 2^32 + 1 has bit length 64.  "
          f"96 > 64 by 32 bits.")
    out.append(("bound_bits", bound_bits))

    # ========================================================================
    rule("2  THE TYPE TEST -- IS 96 A CARDINALITY OR A MAGNITUDE?")
    print("""
THE BRIEF'S PREMISE: "~96 bits of naive search over a set of short lattice
vectors".  That premise asserts 96 = log2 |S| for some search set S.  Three
independent discriminators are applied.  A cost estimate must not be built
on a quantity whose TYPE has not been checked.

DISCRIMINATOR A -- WHAT THE DEFINING ROW SAYS THE INEQUALITY IS ABOUT.
""")
    print("  R281(d):  'EVERY q=1 LEDGER VALUE ... OBEYS N <= (4t)^{phi/2}'")
    print("  pmax_crossing.py header (the row that uses it), verbatim:")
    print("      'P_max(n, t, q=1)  <=  (4t)^{n/4}          [THEOREM, R281]'")
    print("      'so log2 P_max <= (n/4) * log2(4t) WITHOUT ENUMERATING")
    print("       ANYTHING.'")
    print()
    print("  The bounded object on the left is P_max -- A PRIME.  The")
    print("  inequality is an upper bound on the SIZE OF AN INTEGER.  It is")
    print("  not a count of anything, and the row explicitly says it is")
    print("  obtained WITHOUT ENUMERATING ANYTHING -- a search-space size is")
    print("  the one thing an unenumerated bound cannot be.")
    print()
    print("DISCRIMINATOR B -- THE CARDINALITIES AT THE CELL ARE ALL DIFFERENT")
    print("  NUMBERS, AND EVERY ONE OF THEM IS SMALLER.")
    M = comb(n, t) * comb(n - t, t)
    M2 = comb(n, 2 * t) * comb(2 * t, t)
    print(f"    ordered pairs of disjoint {t}-subsets of Z/{n}")
    print(f"      C({n},{t})*C({n - t},{t}) = {M:,}   "
          f"= 2^{log2(M):.2f}")
    print(f"      (banked equivalent form C({n},{2 * t})*C({2 * t},{t}) = "
          f"{M2:,}  -- same integer: {M == M2})")
    print(f"    modulo translation (x{n}) and sign (x2):  ~2^"
          f"{log2(M / (2 * n)):.2f}")
    print(f"    the ambient coefficient lattice Z^phi = Z^{n // 2} is INFINITE")
    print(f"    legal configurations in it: exactly the {M:,} above")
    print()
    print(f"    2^25.93 is the search space.  2^96 is the bound.  THEY DIFFER")
    print(f"    BY {96 - log2(M):.2f} BITS.  If 96 were the search space the")
    print(f"    enumeration would be 2^70 times larger than the object it")
    print(f"    enumerates over.")
    print()
    print("DISCRIMINATOR C -- THE UNITS TEST, WHICH IS DECISIVE.")
    print("  Vary t at fixed n and watch both quantities.  A cardinality of")
    print("  configurations and a bound on a value are different FUNCTIONS")
    print("  of (n,t); if 96 were the log-cardinality they would agree.")
    print()
    print(f"  {'t':>3} {'log2 (4t)^(n/4)':>18} {'log2 pair count':>18} "
          f"{'difference':>12}")
    for tt in (1, 2, 3, 4, 8, 16, 32):
        if 2 * tt > n:
            continue
        b = (n / 4) * log2(4 * tt)
        m = log2(comb(n, tt) * comb(n - tt, tt))
        print(f"  {tt:>3} {b:>18.2f} {m:>18.2f} {b - m:>12.2f}")
    print()
    print("  THE TWO COLUMNS ARE NOT THE SAME FUNCTION AND DO NOT EVEN MOVE")
    print("  TOGETHER: the bound rises like (n/4)log2(4t) -- LOGARITHMIC in t")
    print("  -- while the count rises like log2 C(n,t)^2, which is nearly")
    print("  LINEAR in t at small t and then turns over.  The bound OVERSHOOTS")
    print("  the count at t=1,2 and is OVERTAKEN by it from t=4 on.  A")
    print("  quantity that crosses a cardinality is not that cardinality.")
    print()
    print("  TYPE VERDICT: 96 IS THE BIT LENGTH OF AN ARCHIMEDEAN HEIGHT")
    print("  BOUND ON A SINGLE INTEGER (the algebraic norm of the witness,")
    print("  hence any prime dividing it).  IT ENUMERATES NOTHING.")

    # ========================================================================
    rule("3  THE LATTICE BRANCH -- R299's OBJECT vs R281's OBJECT")
    print("""
R299 banks: A SPORADIC IS A NONZERO POINT OF AN INDEX-p LATTICE WHOSE
CHARACTERISTIC-ZERO COUNTERPART IS THE ORIGIN -- the band's vanishing
conditions are LINEAR MOD p on small integer vectors, so their solution
sets are lattices of covolume p.

IS THAT THE OBJECT R281 BOUNDS?  Checked on four coordinates, because
R299's own citation audit found four load-bearing errors from ONE root
cause: two objects merged across different cells.

  COORDINATE          R299's lattice Lambda        R281's budget
  ------------------  ---------------------------  ------------------------
  what is bounded     ||v||, a VECTOR NORM in      |N(s_1)|, an ALGEBRAIC
                      Z^phi (short vectors)        NORM = a product of phi
                                                   archimedean absolute
                                                   values -- a SCALAR
  characteristic      mod p (covolume p, index p)  characteristic ZERO
  the role of p       p DEFINES the lattice        p is the OUTPUT -- what
                                                   the bound bounds
  direction wanted    MINIMISE (lambda_1, SVP)     MAXIMISE (P_max is the
                                                   LARGEST prime factor of
                                                   the largest value)
  cell of record      (32,8) [R299 sect. b,d]      (128,2) [R292 sect. d]

THE OBJECTS ARE DISJOINT ON ALL FIVE ROWS.  The conflation the brief makes
is the SAME SHAPE as the one R299 caught in the previous brief: a lattice
statement banked at one cell is carried onto a magnitude statement at
another, because both sentences contain a norm.  ||v|| and |N(v)| are not
the same norm.  R299's is the Euclidean length of a lattice point;
R281's is the field norm, the product of phi conjugate absolute values.

AND THE DIRECTION IS THE KILL EVEN IF ONE GRANTED THE OBJECT.  LLL/BKZ
solve SVP -- they find SHORT vectors.  P_max asks for the LARGEST prime
factor of the LARGEST-height value in a finite list.  Lattice reduction
answers the opposite extremal question, over a different norm, in a
different characteristic.  There is no reduction to buy.

BOTH BRANCHES OF THE IDEAL-LATTICE QUESTION (R300's, not re-run here):
  IF Lambda IS an ideal lattice -- SVP admits the usual quasi-structural
    speedups; irrelevant here, because the target is not an SVP instance.
  IF Lambda IS NOT an ideal lattice -- generic BKZ applies; also
    irrelevant, for the same reason.
  THE CONCLUSION OF THIS ROUND IS INDEPENDENT OF R300's ANSWER.  Stated as
  a dependence and discharged, per the coordination note.
""")

    # ========================================================================
    rule("4  THE NORM ENGINE, AND ITS VALIDATION AGAINST A BANKED VALUE")
    print("""
Section 2 says reduction buys nothing, so the parked verdict at (128,2) is
UNCHANGED as regards R281's bound.  BUT the brief also asks whether the
COMPUTABLE FRONTIER moves, and R292 parked the cell on a COST claim
("~4 GB ... a CRT lift to ~2^96 ... outside the ~15-minute budget") that
was an estimate for one particular array-based implementation.  R289's
rule applies to that number too.  So it is re-derived -- by MEASUREMENT.

The engine: |N(f)| via the negacyclic halving identity, exact integers,
six levels for phi = 64.  Validated first against the banked
P_max(16,4) q=1 = 15,761 (R292 rebuilt it from scratch; so do we).
""")
    # sanity: tiny known norms
    print("  Sanity, n = 8 (phi = 4), element zeta^0 - zeta^1:")
    v = config_vector([0], [1], 8)
    print(f"    vector {v}  ->  |N| = {norm_negacyclic(v, 4)}   "
          f"(expect N(1 - zeta_8) = 2)")
    assert norm_negacyclic(config_vector([0], [1], 8), 4) == 2

    print("\n  VALIDATION RUN: full (16,4) q=1 ledger, P_max rebuilt.")
    n16, t16 = 16, 4
    tic = time.time()
    vals16 = set()
    for S in combinations(range(1, n16), 2 * t16 - 1):
        S = (0,) + S
        for Aidx in combinations(range(2 * t16), t16):
            if 0 not in Aidx:
                continue                    # sign symmetry: fix 0 in A
            A = [S[i] for i in Aidx]
            B = [S[i] for i in range(2 * t16) if i not in Aidx]
            N = witness_norm(A, B, n16)
            if N:
                vals16.add(N)
    t_val = time.time() - tic
    print(f"    distinct nonzero norms (up to translation & sign): "
          f"{len(vals16):,}   [{t_val:.1f}s]")
    pmax16 = 0
    for N in vals16:
        for p in set(factorize(N)):
            if p % n16 == 1 and p > pmax16:
                pmax16 = p
    print(f"    P_max(16,4) q=1  (largest admissible prime, p = 1 mod 16)")
    print(f"      COMPUTED HERE : {pmax16:,}")
    print(f"      BANKED (R292) : 15,761")
    ok16 = (pmax16 == 15761)
    print(f"      MATCH: {ok16}")
    assert ok16, "engine failed to reproduce the banked P_max"
    out.append(("pmax_16_4", pmax16))

    # ========================================================================
    rule("5  THE REAL COST OF (128,2) q=1 -- MEASURED, NOT ESTIMATED")
    print("""
THE ENUMERATION, SIZED FROM DEFINITIONS.  A q=1 witness at (n,t) = (128,2)
is a pair of disjoint 2-subsets A, B of Z/128.  Its norm is invariant under
translation (multiplication by the unit zeta^k) and under sign (swapping
A and B).  So it suffices to enumerate 4-subsets S of Z/128 containing 0
and, for each, the 3 sign-classes of splits into A|B:

    C(127,3) * 3  norm evaluations.

Every translation orbit is hit (at most 4 times, harmlessly), so the SET of
norms is complete and P_max is exact.
""")
    S_count = comb(127, 3)
    total_evals = S_count * 3
    print(f"    4-subsets of Z/128 containing 0 : C(127,3) = {S_count:,}")
    print(f"    splits per subset (sign-classed) : 3")
    print(f"    TOTAL NORM EVALUATIONS           : {total_evals:,} "
          f"= 2^{log2(total_evals):.2f}")
    print(f"    (against {M:,} raw ordered pairs = 2^{log2(M):.2f}; the")
    print(f"     symmetry quotient is worth {log2(M / total_evals):.2f} bits)")
    print()
    print("  THROUGHPUT, MEASURED on this machine with this engine:")
    tic = time.time()
    probe = 0
    for S in combinations(range(1, 128), 3):
        S = (0,) + S
        for Aidx in ((0, 1), (0, 2), (0, 3)):
            A = [S[i] for i in Aidx]
            B = [S[i] for i in range(4) if i not in Aidx]
            witness_norm(A, B, 128)
            probe += 1
        if probe >= 3000:
            break
    t_probe = time.time() - tic
    rate = probe / t_probe
    print(f"    {probe:,} evaluations in {t_probe:.2f}s "
          f"-> {rate:,.0f} norms/s")
    est_s = total_evals / rate
    print(f"    projected full enumeration: {est_s:,.0f} s "
          f"= {est_s / 3600:.2f} core-hours")
    print()
    print("  MEMORY.  The halving recursion holds ONE vector of <= 64 exact")
    print("  integers at a time and never materialises the pair array.  Peak")
    print("  working set is O(phi * 96 bits) = under a kilobyte per norm.")
    print("  R292's '~4 GB' is a property of the ARRAY FORM that machinery")
    print("  used (all folded rows at 64 coordinates held at once), not of")
    print("  the cell.  RE-DERIVED, NOT CARRIED: the cell needs O(1) memory.")
    print()
    print("  THE CRT LIFT TO 2^96 IS NOT A COST AT ALL IN THIS FORM: Python")
    print("  integers are exact and 96-bit values are 2 machine limbs.  The")
    print("  '2^96' in R292's cost sentence is R281's HEIGHT BOUND appearing")
    print("  as the WORD SIZE of the arithmetic -- the same magnitude,")
    print("  correctly used there as a magnitude.  R292 DID NOT make the")
    print("  brief's error; the brief made it when reading R292.")
    out.append(("rate_per_s", rate))
    out.append(("total_evals", total_evals))
    out.append(("proj_hours", est_s / 3600))

    # ========================================================================
    rule("6  RUNNING IT")
    budget_h = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    if est_s / 3600 > budget_h:
        print(f"  Projected {est_s/3600:.2f} h exceeds the {budget_h} h "
              f"budget for this round.  NOT RUN.")
        print("  The COST is nevertheless now measured rather than estimated,")
        print("  which is the deliverable section 5 owed.")
        ran = False
        pmax128 = None
    else:
        print(f"  Projected {est_s/3600:.2f} h is within the {budget_h} h "
              f"budget.  RUNNING THE FULL ENUMERATION.")
        tic = time.time()
        vals = set()
        done = 0
        for S in combinations(range(1, 128), 3):
            S = (0,) + S
            for Aidx in ((0, 1), (0, 2), (0, 3)):
                A = [S[i] for i in Aidx]
                B = [S[i] for i in range(4) if i not in Aidx]
                N = witness_norm(A, B, 128)
                if N:
                    vals.add(N)
            done += 3
            if done % 150000 == 0:
                sys.stderr.write(
                    f"    {done:,}/{total_evals:,}  "
                    f"{time.time()-tic:.0f}s  |V|={len(vals):,}\n")
        t_enum = time.time() - tic
        print(f"  ENUMERATION COMPLETE in {t_enum:,.0f}s "
              f"({t_enum/3600:.2f} h)")
        print(f"    distinct nonzero norms V = {len(vals):,}")
        mx = max(vals)
        print(f"    largest norm = {mx}  = 2^{log2(mx):.2f}")
        print(f"    R281's bound = 2^96 ; satisfied: {mx <= 2**96}")
        assert mx <= 2 ** 96, "R281's theorem VIOLATED -- report immediately"
        print()
        print("  FACTORING for the admissible-prime maximum (p = 1 mod 128):")
        tic = time.time()
        pmax128 = 0
        for i, N in enumerate(sorted(vals, reverse=True)):
            for p in set(factorize(N)):
                if p % 128 == 1 and p > pmax128:
                    pmax128 = p
            if (i + 1) % 20000 == 0:
                sys.stderr.write(f"    factored {i+1:,}/{len(vals):,}  "
                                 f"{time.time()-tic:.0f}s\n")
        print(f"  FACTORING COMPLETE in {time.time()-tic:,.0f}s")
        print(f"    P_max(128,2) q=1 = {pmax128:,}  "
              f"= 2^{log2(pmax128):.4f}")
        ran = True
        out.append(("V_128_2", len(vals)))
        out.append(("pmax_128_2", pmax128))
        out.append(("max_norm_bits", log2(mx)))

    # ========================================================================
    rule("7  THE FRONTIER VERDICT")
    print("""
AXIS 1 (PAIR COUNT).  UNCHANGED BY ANYTHING IN THIS FILE.  The frontier on
this axis is set by how many configurations can be swept; nothing here
sweeps more of them per second than the banked machinery, and lattice
reduction does not apply (section 3).  MOVEMENT: 0 CELLS.

AXIS 2 (FIELD DEGREE).  This is where the round has content, and it is NOT
the content the brief predicted.  R292 correctly identified field degree as
the barrier at (128,2) and priced it at ~4 GB.  That price was an
implementation property.  Re-derived by measurement in section 5, the
degree-64 evaluation is O(1) memory and the cost is the throughput above.
""")
    print(f"  MEASURED THROUGHPUT: {rate:,.0f} norms/s at phi = 64.")
    print(f"  PROJECTED (128,2) q=1: {est_s/3600:.2f} core-hours.")
    print()
    if ran and pmax128:
        gold = 2 ** 64 - 2 ** 32 + 1
        print(f"  P_max(128,2) q=1 = {pmax128:,} = 2^{log2(pmax128):.4f}")
        print(f"  Goldilocks       = {gold:,} = 2^{log2(gold):.4f}")
        print(f"  Goldilocks is {'BELOW' if gold <= pmax128 else 'ABOVE'} "
              f"P_max at this cell.")
        print(f"  R281's theorem bound at the cell was 2^96; the MEASURED")
        print(f"  value is 2^{log2(pmax128):.2f}, i.e. the theorem was slack")
        print(f"  by {96 - log2(pmax128):.2f} bits at this cell.")
    print()
    print("  WHAT MOVED, STATED AT ITS HONEST GRADE: not a reduction, not a")
    print("  speedup over a search -- a CORRECTED PRICE for one cell, from a")
    print("  re-derivation of a cost number that had been carried.")

    rule("SUMMARY")
    for k, v in out:
        print(f"  {k:>16} : {v}")


if __name__ == "__main__":
    main()
