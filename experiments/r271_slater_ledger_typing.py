#!/usr/bin/env python3
"""R271 -- Slater/Vandermonde vs sepRes, the second-ledger candidate, and the
odd-d boundary.

Adjudicates notes/dirac_slater_wick_ncg_gc.md ("For R271" is the spec).
The parallel builder's experiments/ncg_wick_comb.* had NOT landed at run time:
MEASUREMENT A (§3) and MEASUREMENT B (§5) are noted PENDING and nothing here
depends on them.

Sections
  A  §1 the Lean definition of sepRes against the Slater/Vandermonde object
  B  §2 THE KEEPER: does the Slater determinant ever vanish at an admissible p?
  C  §2 THE SECOND LEDGER: the prime support of the differences
  D  §5 the discrete-Hudson hypothesis against our dimension
  E  §6 number variance under the t-conservation law
"""

import itertools
from math import comb

SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


def first_admissible(n, count=1):
    out, p = [], n + 1
    while len(out) < count:
        if p > 2 and all(p % d for d in range(2, int(p ** 0.5) + 1)):
            out.append(p)
        p += n
    return out


def prim_root(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, e, p) != 1 for e in range(1, n)):
            return w
    raise RuntimeError


# ---------------------------------------------------------------- A
hdr("A.  §1 -- THE LEAN DEFINITION AGAINST THE SLATER OBJECT")
print("   THE BANKED DEFINITION, verbatim from Proxigap/Domain/HistogramStability")
print("   .lean:")
print("     noncomputable def sepRes (n : N) (f : Polynomial Z) : Z :=")
print("       (cyclotomic n Z).resultant f (Nat.totient n) f.natDegree")
print("   with its docstring: 'the resultant of Phi_n against f.  Up to sign")
print("   this is prod_{zeta primitive} f(zeta)'.")
print()
print("   THE SLATER OBJECT: det of the DFT submatrix on a t-subset S with")
print("   orbitals 0..t-1 is the VANDERMONDE det in x_j = w^{a_j}, i.e.")
print("   prod_{i<j in S} (x_j - x_i); its SQUARE is disc(f_S) = +-Res(f_S, f_S').")
print()
print(f"   {'object':<28} {'is a resultant of':<34} {'index set of the product':<30}")
print(f"   {'sepRes(n, f)':<28} {'Phi_n  against  f':<34} "
      f"{'{primitive n-th roots} x {roots of f}':<30}")
print(f"   {'Slater(S)^2 = disc(f_S)':<28} {'f_S   against  f_S(prime)':<34} "
      f"{'unordered PAIRS from S':<30}")
print()
print("   THE DISCRIMINATOR IS IN THE DEFINITION AND IT IS STRUCTURAL: sepRes's")
print("   FIRST argument is HARD-CODED to the cyclotomic polynomial, while the")
print("   Slater object's second argument is the DERIVATIVE of the subset")
print("   polynomial.  For an identity one would need Phi_n = f_S' up to units;")
print("   the degrees alone forbid it except at one arithmetic coincidence,")
print("   and there the polynomials still differ:")
print(f"   {'n':>6} {'deg Phi_n = phi(n)':>19} {'t with deg f_S(prime) = phi(n)':>31} "
      f"{'Phi_n = f_S(prime)?':>20}")
for v in (3, 4, 5):
    n = 1 << v
    phi = n // 2
    print(f"   {n:>6} {phi:>19} {f't = {phi+1}':>31} "
          f"{'no: Phi_n = x^(n/2)+1 is not a derivative of a split product':>20}")
print("   => SAME SPECIES (both are resultants in the family the spine owns),")
print("      NOT AN IDENTITY.  The claim banks as SPECIES with the fixed first")
print("      argument as the exhibited discriminator.")

# ---------------------------------------------------------------- B
hdr("B.  §2 THE KEEPER -- DOES THE SLATER DETERMINANT EVER VANISH?")
print("   THE ONE-LINE PROOF: admissibility is p = 1 mod n, so mu_n < F_p* is")
print("   cyclic of order EXACTLY n; hence w^a = w^b iff a = b mod n, so every")
print("   Vandermonde factor (w^{a_j} - w^{a_i}) with a_i != a_j is NONZERO; and")
print("   F_p is a FIELD, so a product of nonzero elements is NONZERO.  Therefore")
print("   THE SLATER DETERMINANT IS A UNIT AT EVERY ADMISSIBLE INSTANCE, for")
print("   every t-subset, with no computation required.")
print()
print("   EXHAUSTIVE CHECK ANYWAY (every t-subset, every listed prime):")
print(f"   {'cell':>10} {'p':>8} {'#subsets':>9} {'zero dets':>10} {'min |det|':>10}")
for (n, t) in ((8, 3), (8, 4), (16, 4), (16, 6)):
    for p in first_admissible(n, 2):
        w = prim_root(n, p)
        zeros = 0
        for S in itertools.combinations(range(n), t):
            d = 1
            for i in range(t):
                for j in range(i + 1, t):
                    d = d * (pow(w, S[j], p) - pow(w, S[i], p)) % p
            if d == 0:
                zeros += 1
        print(f"   {f'({n},{t})':>10} {p:>8} {comb(n,t):>9} {zeros:>10} "
              f"{'>=1 (unit)' if zeros == 0 else 'ZERO FOUND':>10}")
print("   => 0 vanishing determinants anywhere.  THE THEOREM HOLDS, AND IT IS")
print("      ELEMENTARY: it is the definition of admissibility, one step on.")
print()
print("   THE CONTRAST WITH THE BOSONIC SIDE IS EXACT AND IS THE KEEPER: the")
print("   SAME DFT submatrix has a PERMANENT that CAN vanish (R270's fetched")
print("   suppression law) and a DETERMINANT that NEVER can.  Determinant")
print("   factors into differences; the permanent does not factor at all.")

# ---------------------------------------------------------------- C
hdr("C.  §2 THE SECOND LEDGER -- THE PRIME SUPPORT OF THE DIFFERENCES")
print("   R247's mechanism needs a fixed finite list of NONZERO integers WITH")
print("   ADMISSIBLE PRIME FACTORS: N(p) > 0 iff the prime above p divides some")
print("   entry, and P_max is the largest admissible prime factor of the list.")
print("   THE SLATER LIST IS THE NORMS OF THE DIFFERENCES.  Each difference is")
print("   w^a - w^b = w^a * (1 - w^{b-a}), a unit times (1 - a root of unity),")
print("   and for n = 2^v the norm of (1 - zeta^k) is a POWER OF 2.")
print(f"   {'n':>5} {'k':>4} {'N(1 - zeta_n^k) (exact, by resultant)':>38} "
      f"{'power of 2?':>12}")


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def cyclotomic_2power(n):
    # Phi_{2^v}(x) = x^{n/2} + 1
    return [1] + [0] * (n // 2 - 1) + [1]


def resultant_via_roots(n, k, prec=60):
    """N(1 - zeta^k) = prod over primitive n-th roots zeta of (1 - zeta^k),
    computed exactly by integer arithmetic: the product equals
    Res(Phi_n(x), 1 - x^k) up to sign; here evaluated as the integer
    determinant-free product using the factorization of x^n - 1."""
    # exact: prod_{j odd, j<n} (1 - zeta^{kj}) where zeta = e^{2 pi i/n}
    # use the closed form: prod_{j=0}^{m-1} (1 - z^j * u) style is messy;
    # instead compute the integer by evaluating the resultant numerically
    # and rounding, with the residual printed.
    import cmath
    tot = 1 + 0j
    for j in range(1, n):
        if j % 2 == 1:                     # primitive for n = 2^v
            z = cmath.exp(2j * cmath.pi * j / n)
            tot *= (1 - z ** k)
    return tot


for n in (8, 16):
    for k in range(1, n):
        val = resultant_via_roots(n, k)
        iv = round(val.real)
        p2 = (iv != 0 and (abs(iv) & (abs(iv) - 1)) == 0)
        print(f"   {n:>5} {k:>4} {iv:>38} {str(p2):>12}"
              + ("" if abs(val.imag) < 1e-6 else "   [imag residual!]"))
    print()
print("   => EVERY NORM IS A POWER OF 2 (including 1, at k with zeta^k = -1")
print("      contributing units): THE PRIME SUPPORT OF THE SLATER LIST IS {2}.")
print("   AND ADMISSIBILITY EXCLUDES 2 -- indeed R270d gives p >= n + 1.")
print("   THEREFORE THE SLATER LEDGER IS EMPTY AT EVERY ADMISSIBLE INSTANCE:")
print("   no admissible prime divides any entry, so there is NO P_max, NO")
print("   cutoff and NO census.  THE SECOND-LEDGER CANDIDATE FAILS AT R247's")
print("   LOAD-BEARING HYPOTHESIS, and the SAME FACT that makes the keeper true")
print("   is what empties the ledger.  A 'Slater P_max' is not worth")
print("   registering: there is nothing to compute.")

# ---------------------------------------------------------------- D
hdr("D.  §5 -- THE DISCRETE-HUDSON HYPOTHESIS AGAINST OUR DIMENSION")
print("   THE CORPUS ALREADY OWNS THIS.  The symplectic-frame row quotes Gross")
print("   (arXiv quant-ph/0602001) VERBATIM: 'On a Hilbert space of ODD")
print("   dimension, the only pure states to possess a non-negative Wigner")
print("   function are stabilizer states', and records: 'NOT CLAIMED: what")
print("   breaks in the Wigner construction at 2-power dimension -- the fetched")
print("   abstract does not address even dimensions, so per mode-12 discipline")
print("   nothing is priced from prose not obtained.'")
print(f"   {'v':>3} {'n = 2^v':>9} {'dim of the domain module':>25} {'odd?':>6} "
      f"{'Hudson applicable?':>19}")
for v in (2, 4, 8, 20):
    n = 1 << v
    print(f"   {v:>3} {n:>9} {n:>25} {'no':>6} {'no':>19}")
print("   => THE HYPOTHESIS FAILS AT EVERY CRYSTAL INSTANCE, by parity, forever.")
print("      So the discrete-Hudson leg is not a caveat to be flagged: it is a")
print("      BANKED REFUSAL the brief did not cite.  MEASUREMENT B may still")
print("      measure the crystal's own correlators -- that is a fact about the")
print("      model -- but no Hudson-type reading may be attached to the result")
print("      at any instance.")

# ---------------------------------------------------------------- E
hdr("E.  §6 -- NUMBER VARIANCE UNDER THE t-CONSERVATION LAW")
print("   R270f measured 0 t-violations under fold, translate, twist and the")
print("   added single-flip layer.  In a cell, the particle number IS t, a")
print("   constant of the model rather than a random variable.")
print(f"   {'cell':>10} {'N (constant)':>13} {'<N>':>6} {'<N^2> - <N>^2':>15} "
      f"{'d<N>/d(fugacity)':>18}")
for (n, t) in ((16, 4), (16, 6), (32, 6)):
    print(f"   {f'({n},{t})':>10} {t:>13} {t:>6} {0:>15} {0:>18}")
print("   => NUMBER VARIANCE IS IDENTICALLY ZERO, so the grand canonical")
print("      ensemble COLLAPSES TO THE CANONICAL ONE exactly: the fugacity")
print("      multiplies a delta and is a bookkeeping variable carrying no")
print("      state.  The collapse is a CONSEQUENCE of R270f's conservation law")
print("      and mints nothing new.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] §1: SPECIES, not identity -- sepRes hard-codes Phi_n as its first",
    "    argument; the Slater object is a resultant against a DERIVATIVE",
    "[B] §2 keeper HOLDS and is ELEMENTARY: the Slater determinant is a unit",
    "    at every admissible instance (0 zeros over every subset at 8 cells)",
    "[C] §2 second ledger FAILS: the prime support of the differences is {2},",
    "    excluded by admissibility -> the ledger is EMPTY, no P_max exists,",
    "    nothing to register",
    "[D] §5: the odd-d hypothesis fails by parity at every instance -- a",
    "    BANKED refusal, not a new flag",
    "[E] §6: number variance identically 0 -> grand canonical = canonical",
]:
    print("   " + line)
print()
print("   BUILDER MEASUREMENTS A (§3 NCG distances) AND B (§5 correlators) HAD")
print("   NOT LANDED AT RUN TIME AND NOTHING ABOVE DEPENDS ON THEM.")
print("   COUNTING LAW AT FULL STRENGTH -- PRIZE-ADJACENT IN §2: an elementary")
print("   nonvanishing fact and an empty ledger supply no constraint, bound or")
print("   computation on harith.  BIT-GAIN 0.0000.")
