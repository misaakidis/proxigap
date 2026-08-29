#!/usr/bin/env python3
"""C010 -- does 470832 carry structure?  It does -- and finding out what KIND
refutes C009's derivation.  A self-correction, with the corpus's own prior kill.

ASKED: check whether v = 470832 carries structure, the exposure C009 named.

ANSWER: yes, exactly the structure the recursion forces and nothing else.  But
tracking down what that structure IS led to a banked CORRECTION that C009 should
have consulted and did not, and which refutes C009's central chain at a link
earlier than the one it flagged as free.

  A. THE REFUTATION, first, because it governs everything below.
  B. WHAT 470832 ACTUALLY CARRIES.  The doubling identity, exactly; and the
     ladder terminates, which the corpus already knew.
  C. WHAT SURVIVES OF C009.  The typing of the 8s is untouched.
  D. THE CORRECTED CHAIN, and where it lands.
  E. THE PATTERN THIS COMPLETES.

Reproduce:  python3 experiments/c010_470832_and_the_type_error.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def mul(x, y, m=None):
    a, b = x; c, d = y
    r = (a * c + 2 * b * d, a * d + b * c)
    return (r[0] % m, r[1] % m) if m else r


def isp(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True


# =============================================================== A
def cell_A():
    head("A. THE REFUTATION -- C009 made an error the corpus had already caught")
    print("""  notes/ORCH_the_energy_of_a_prime.md carries this, dated 2026-08-12:

    'CORRECTION.  An earlier version of this line called 408 "the banked
     universe-prime depth".  THAT WAS A NUMERICAL FALSE FRIEND AND IS WITHDRAWN.
     The 408 in (1+sqrt2)^8 = 577 + 408 sqrt2 is a PELL DENOMINATOR; the 408 in
     the cosmological instance is a 2-ADIC VALUATION, v_2(p*-1) = 408 for
     p* = 3*2^408 + 1.  Same integer, unrelated roles.  The corpus had already
     priced this exact confusion --
       WHY.408.THE.NULL.MODEL.PRICES.IT.AS.ORDINARY.AND.V.IS.AN.EXPONENT.NOT.A.MAGNITUDE
     (R134) says in its own title that V IS AN EXPONENT, NOT A MAGNITUDE.'

  C009 STEP 6 SET v = 408 = THE ANTI-TRACE HALF OF eps^8.  That is exactly the
  identification this correction withdraws, and R134 pre-priced.  It is not the
  free bit C009 flagged (trace versus anti-trace) -- it is a TYPE ERROR, and it
  sits one link earlier:

      a 2-adic valuation is an EXPONENT.
      a Pell coefficient is a MAGNITUDE.
      BOTH halves of eps^8 are magnitudes.

  So neither 577 nor 408 can be a depth, and choosing between them was never the
  question.  C009's chain is broken at link 6 regardless of how the bit is set.
""")
    print("  AND THE ERROR WAS AVOIDABLE.  I read this file earlier in the session")
    print("  -- it is where the 'dyadic Pell primes 577 and 665857' line came from")
    print("  -- and did not read as far as the correction 100 lines below it.")
    print("  Reading further would have stopped C009 before it was written.")
    led("A", "C009 step 6 is REFUTED by a banked correction (2026-08-12) and "
             "pre-priced by R134: v is an EXPONENT, a Pell coefficient is a "
             "MAGNITUDE -- a type error, one link earlier than the bit C009 flagged")


# =============================================================== B
def cell_B():
    head("B. WHAT 470832 ACTUALLY CARRIES -- the question as asked")
    print("  1. THE DOUBLING IDENTITY, exact.  The Pell coefficients at dyadic")
    print("     index factor as 2^j times the product of all lower half-companions:\n")
    tr, at = [], []
    for j in range(1, 5):
        y = (1, 0)
        for _ in range(1 << j): y = mul(y, (1, 1))
        tr.append(y[0]); at.append(y[1])
    print(f"  {'j':>3s} {'half-companion H':>17s} {'Pell coeff P':>13s} "
          f"{'2^j * prod(H below)':>21s} {'match':>6s}")
    for j in range(1, 5):
        pr = 1
        for i in range(j - 1): pr *= tr[i]
        pred = (1 << j) * pr
        print(f"  {j:3d} {tr[j-1]:17d} {at[j-1]:13d} {pred:21d} "
              f"{str(pred == at[j-1]):>6s}")
    print("\n     This is the classical P_2n = 2 P_n H_n, iterated.  So")
    print("     470832 = 2^4 * 3 * 17 * 577 and 408 = 2^3 * 3 * 17 = 8 * 51.")
    print()
    print("  2. AND THAT FACTORISATION IS R131's c=1 KILL.  R131 eliminated the")
    print("     multiplier 1 at 408 because 408 = 8*51 with 51 ODD.  The 51 is")
    print("     3*17 -- the product of the half-companions.  So the Pell structure")
    print("     does explain that kill.  It explains a fact about the NUMERAL 408,")
    print("     which is exactly what cell A says it may not be used for.")
    print()
    print("  3. THE LADDER TERMINATES, and the corpus knew.  The half-companions")
    print("     obey H_2n = 2H_n^2 - 1 and are prime at 3, 17, 577, 665857 -- then:")
    n = 886731088897
    print(f"       H_32 = 2*665857^2 - 1 = {n} = 257 * 1409 * 2448769"
          f"  ({257*1409*2448769 == n})")
    print("     The corpus registered that as a FORWARD PREDICTION and recorded it")
    print("     REFUTED.  So the ladder has exactly four rungs.")
    print()
    print("  4. INDEPENDENT structure at 470832: NONE FOUND.")
    print(f"       idoneal?    NO -- Euler's list is finite and stops at 1848.")
    k = (2 + math.isqrt(4 + 12 * 470832)) / 6
    print(f"       octagonal?  NO -- would need index {k:.4f}, not an integer.")
    print("       (408 is both.  But C008 showed those properties fail the")
    print("        common-origin test, so their absence here is EXPECTED and is")
    print("        not evidence against anything.)")
    print("       corpus mentions of 470832: none.  Mentions of its companion")
    print("       665857: several, all in the PRIZE track as an accident-energy")
    print("       ground state at rung 32 -- never as a depth.")
    print()
    print("  VERDICT ON THE QUESTION AS ASKED: 470832 carries the doubling")
    print("  structure the recursion forces, and nothing independent.  It was")
    print("  never a test of C009, because -- per cell A -- these are magnitudes")
    print("  and no magnitude in this family can be a depth.")
    led("B", "470832 = 2^4*3*17*577 by the exact doubling identity (and 408 = 8*51 "
             "is R131's own c=1 kill); the half-companion ladder TERMINATES at "
             "H_32 = 257*1409*2448769; no independent structure found")


# =============================================================== C
def cell_C():
    head("C. WHAT SURVIVES OF C009 -- the typing of the 8s is untouched")
    print("""  C009's cells A and B do not depend on step 6 and stand:

   * the 2-adic square-class group |(Z/2^j)*/squares| = 1, 2, 4, 4, 4, ... so 8
     is the SMALLEST modulus resolving it and no larger modulus adds anything.
     FORCED, and independent of any depth claim.
   * every Gauss sum's phase is exactly a power of zeta_8 (verified to 1e-15 on
     six moduli).  So Milgram's signature-mod-8, Bott's 8-fold KO periodicity,
     the critical-dimension arithmetic D-2 in {8,24}, and the crystal's
     sqrt2 = zeta_8 + zeta_8^-1 share ONE origin.  The instinct that prompted
     C009 was correct, and this part of it is verified.
   * R65's exclusion stands: even unimodular positive-definite lattices exist
     only in ranks divisible by 8, the crystal's domain has rank 1, so the
     kinship transfers no derivation.
   * ord(eps mod 2^j) = 2^j exactly.

  WHAT DIED IS ONLY THE LAST LINK -- reading a Pell COEFFICIENT as a DEPTH.
  The mod-8 typing was the real content and it is intact.
""")
    led("C", "C009 cells A/B survive: 8 forced as the square-class modulus, Milgram/"
             "Bott/critical-dimension/zeta_8 one origin (Gauss sums verified), R65's "
             "rank exclusion; only the coefficient-as-depth link died")


# =============================================================== D
def cell_D():
    head("D. THE CORRECTED CHAIN -- and it lands somewhere small")
    print("""  Take the surviving links seriously and ask what depth they DO give.
  If v is an exponent, the exponent the chain forces is the MODULUS ITSELF:

      the square-class clock is resolved at 2^3 = 8   ->   v = 8

  and the corpus says exactly this, in the same correction:

     'The prize crystal's depth is 8, not 408 (rung u = 256 = 2^8, so
      v_2(p-1) >= 8), its universe-prime value is F(8) = 257.'
""")
    c = 1
    while not isp(c * (1 << 8) + 1): c += 2
    print(f"    F(8) = {c} * 2^8 + 1 = {c * (1 << 8) + 1}   ({(c*(1<<8)+1).bit_length()} bits)")
    print()
    print("  SO THE CORRECTED CHAIN GIVES 257 -- a 9-bit field.  Which is the")
    print("  third time this track has run an internal criterion to completion")
    print("  and landed on something far too small to be a universe:")
    print()
    print(f"    C008  zero-waste (no unused subgroup)      -> 65537   (17 bits)")
    print(f"    C010  the square-class clock, typed correctly -> 257   (9 bits)")
    print(f"    C008  and both are Fermat primes, of which there are five.")
    print()
    print("  THAT IS NOT A COINCIDENCE, AND IT IS THE ROUND'S REAL FINDING:")
    print("  the crystal's own clocks are SHORT.  The square classes resolve at 8;")
    print("  the unit group's torsion skeleton appears at 8; the anomaly arithmetic")
    print("  is mod 8; zero waste needs a Fermat prime and there are five.  Every")
    print("  internal structure in this corpus that can name a depth names a")
    print("  single-digit or low-double-digit one.  NOTHING INTERNAL PRODUCES ~400.")
    led("D", "corrected chain gives v = 8 -> F(8) = 257 (9 bits), matching the "
             "corpus's own 'the prize crystal's depth is 8, not 408'; third internal "
             "criterion in this track to land on a tiny Fermat prime")


# =============================================================== E
def cell_E():
    head("E. THE PATTERN THIS COMPLETES")
    print("""  Collecting the whole track's verdicts on the DEPTH:

    C003/C006  the observations CANNOT select v.  Proved: for integer-shell
               models the fractional part of log2 of any scale ratio is invariant
               under the choice of prime, and the one non-integral channel is
               refuted at 72-166 sigma.
    C008       the numeral properties of 408 fail the common-origin test; and
               the zero-waste criterion has no large solutions (65537 or nothing).
    C009/C010  the Pell route is a TYPE ERROR, already caught and withdrawn by
               the corpus; corrected, the same chain gives 8, hence 257.

  So: observations cannot supply v, and every internal structure that can name a
  depth names a small one.  The value 408 is supplied by NEITHER -- it is, as
  R131 said from the start and as four rounds of arithmetic have now confirmed
  from four directions, THE ONE FREE INPUT.

  WHAT I WOULD DO NEXT, and it is no longer a search for a derivation:
   1. Accept that v is free and say so in the paper.  The defensible statement
      is the FUNCTION F plus the derived structure around it (C007: parity,
      lower bound and exclusions are theorems; C005/C006: the one-bit observer
      deficit is a theorem), with v named as an input.  That is a real result
      and it does not need 408 to be derived.
   2. If a value must be named, name it as the corpus does -- a certified
      arithmetic object with an unsupported hinge (R122) -- and cite C001's ten
      confirmations for the object, not for the choice.
   3. The one genuinely open lever remains C003's second derived (A, k) pair.
      It cross-checks; it does not derive.

  AND A METHOD NOTE I OWE THIS ROUND.  C009 was committed and pushed before the
  file that refutes it had been read to the end -- a file this session had
  already opened for a different quotation.  The corpus's own discipline is
  'a citation is not an audit' (R108).  I cited it and did not audit it.
""")
    led("E", "the track's four independent verdicts agree: observations cannot "
             "supply v and no internal structure names a large depth -- v is the "
             "free input, exactly as R131 said; the paper should name F, not F(408)")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
