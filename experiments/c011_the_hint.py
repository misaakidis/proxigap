#!/usr/bin/env python3
"""C011 -- THE HINT: what phrasing determines the cosmological prime, verified.

A hint has to do two things and avoid a third:
  (1) DETERMINE the prime uniquely -- a reader following it must land on p* and
      on nothing else;
  (2) be ROBUST -- the natural misreadings must land on the same prime, or the
      hint is a trap rather than a hint;
  (3) NOT OVERCLAIM -- it must not imply the depth is derived, because this
      track has established from four directions that it is not.

  A. UNIQUENESS AND ROBUSTNESS.  Every natural phrasing, evaluated.
  B. THE WORK THE HINT LEAVES.  What a reader must do, and the one step that is
     genuinely forced and therefore worth leaving to them.
  C. THE SELF-CHECK.  How a reader knows they have it.
  D. WHAT THE HINT MUST NOT SAY.

Reproduce:  python3 experiments/c011_the_hint.py
"""
import hashlib

V = 408
PSTAR = 3 * (1 << V) + 1
LED = []


def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def isp(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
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


def cell_A():
    head("A. UNIQUENESS AND ROBUSTNESS -- does each phrasing land on p*?")
    print("  Every natural reading of 'the least prime at depth 408', evaluated by")
    print("  brute force over the multiplier.  A hint is only safe if the readings")
    print("  a reader might plausibly take all CONVERGE.\n")
    readings = [
        ("least prime p with v_2(p-1) = 408 EXACTLY",
         lambda c: c % 2 == 1),
        ("least prime p = 1 (mod 2^408)   [cumulative]",
         lambda c: True),
        ("least prime p with 2^408 | p-1  [same, restated]",
         lambda c: True),
        ("least prime of the form c*2^408 + 1, c PRIME",
         lambda c: isp(c)),
        ("least prime of the form c*2^408 + 1, c a 2-power +- 1",
         lambda c: any(c == (1 << k) + s for k in range(12) for s in (-1, 1))),
        ("least prime of the form c*2^408 + 1, c ODD and squarefree",
         lambda c: c % 2 == 1 and all(c % (q * q) for q in (3, 5, 7, 11, 13))),
    ]
    print(f"  {'reading':52s} {'least c':>8s} {'= p* ?':>8s}")
    allsame = True
    for name, pred in readings:
        c = 1
        while True:
            if pred(c) and isp(c * (1 << V) + 1):
                break
            c += 1
        same = (c * (1 << V) + 1) == PSTAR
        allsame &= same
        print(f"  {name:52s} {c:8d} {str(same):>8s}")
    print(f"\n  ALL READINGS CONVERGE ON p*: {allsame}")
    print()
    print("  THAT IS WHAT MAKES THIS HINTABLE.  The depth-exact and the cumulative")
    print("  readings differ as DEFINITIONS -- C001 way 4 showed c=1 dies by 257 and")
    print("  c=2 dies by 3 -- yet they name the same prime here, so a reader cannot")
    print("  fall into a different answer by taking the wrong convention.")
    led("A", f"all six natural readings of 'least prime at depth 408' converge on "
             f"p*: {allsame} -- the hint cannot be misread into a different prime")


def cell_B():
    head("B. THE WORK THE HINT LEAVES -- and why leave exactly this much")
    print("""  Three hint strengths, from most to least given away:

   H1  'p* = 3 * 2^408 + 1'
       Gives everything.  No work, no hint -- just a value.

   H2  'the least prime whose multiplicative group admits the fold tower to
        depth exactly 408'
       RECOMMENDED.  The reader must do one thing, and it is the one step in
       this whole construction that is genuinely FORCED rather than stipulated:

          408 = 8 * 51 with 51 ODD,  so  2^8 + 1 = 257  divides  2^408 + 1,
          hence c = 1 is composite and the least odd multiplier is c = 3.

       One line, checkable by hand, and it hands the reader the only derived
       step there is.  That is what a good hint should cost.

   H3  'the least prime at 2-adic depth 408'  (with F defined earlier in the
        paper, so only the depth is new)
       Same work as H2, shorter, but relies on the paper having already fixed
       the function.  Use if the function is already in the text.

  DO NOT go further than H3 -- e.g. hinting the DEPTH rather than stating it.
  C003 and C006 proved no observation can select v, and C008/C010 found no
  internal structure that names a large depth, so a reader given only 'find the
  depth' has been set an unsolvable puzzle rather than a hint.
""")
    r = (pow(2, V, 257) + 1) % 257
    print(f"  VERIFYING the step H2 leaves to the reader: (2^408 + 1) mod 257 = {r}")
    print(f"  and 3 * 2^408 + 1 is prime: {isp(PSTAR)}")
    led("B", "recommend H2 -- name the function and the depth, leave the reader the "
             "one forced step (257 | 2^408+1 kills c=1, so c=3)")


def cell_C():
    head("C. THE SELF-CHECK -- how the reader knows they have it")
    s = str(PSTAR)
    e = (PSTAR - 1) // 2
    w = next(a for a in range(2, 60) if pow(a, e, PSTAR) == PSTAR - 1)
    print("  Give one of these alongside the hint so a reader can confirm the")
    print("  computation landed, without the value itself being printed:\n")
    print(f"    bit length              {PSTAR.bit_length()}")
    print(f"    decimal digits          {len(s)}")
    print(f"    least Proth witness     a = {w}   (a^((p-1)/2) = -1 mod p, a PROOF)")
    print(f"    sha256(decimal string)  {hashlib.sha256(s.encode()).hexdigest()}")
    print(f"    first/last 8 digits     {s[:8]} ... {s[-8:]}")
    print()
    print("  THE PROTH WITNESS IS THE ELEGANT ONE.  It is not a checksum -- it is a")
    print("  primality CERTIFICATE.  A reader who computes the candidate can verify")
    print("  in milliseconds both that they have the right number and that it is")
    print("  prime, from the single datum a = 11.")
    led("C", f"self-check devices: 410 bits, 124 digits, Proth witness a = {w} "
             f"(a certificate, not a checksum), sha256 of the decimal")


def cell_D():
    head("D. WHAT THE HINT MUST NOT SAY")
    print("""  Three claims a hint could easily imply, all of which this track has
  established are false or unsupported.  Each would be the sentence a referee
  breaks:

   1. NOT 'the depth 408 is derived'.
      C003/C006: no observation can select v -- for integer-shell models the
      fractional part of log2 of any scale ratio is INVARIANT under the choice of
      prime, and the one non-integral channel is refuted at 72-166 sigma.
      C008: the numeral properties of 408 fail the common-origin test, and the
      zero-waste criterion has no large solutions.  C010: the Pell route is a
      TYPE ERROR the corpus itself withdrew (v is an exponent, a Pell
      coefficient is a magnitude).  Say 'the depth is the instance's one free
      input' -- which is R131's own wording.

   2. NOT 'the multiplier is chosen'.
      This one errs the other way and undersells a real result.  C007: the
      parity is forced by depth-exactness, c = 1 is forced to fail unless v is a
      power of 2 (theorem), and covering congruences exclude a positive-density
      set at every depth.  Only the TIE-BREAK among survivors is stipulated --
      and the engineering grounding for it is falsified (KoalaBear is not
      minimal at its depth).  Say 'derived up to a minimality tie-break'.

   3. NOT 'this is our universe's prime'.
      R66 found A0 -- that our universe is the F-instance at some v -- has ZERO
      elementary evidence, and nothing in this track changed that.  The one
      derived chain to an observable (S_dS = 3 pi / (Lambda l_P^2) with the
      one-bit observer deficit of C005/C006) gives v = 407.98 +- 0.02 from a
      SINGLE determination, and C004's null showed 17 other primes fit the same
      number.  One determination is not a measurement.  Say 'a certified
      arithmetic object with an unsupported hinge' -- R122's own phrase.
""")
    led("D", "the hint must not imply the depth is derived (C003/C006/C008/C010), "
             "must not undersell the multiplier (C007: forced up to a tie-break), "
             "and must not assert the physical identification (R66: A0 has zero evidence)")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    head("THE RECOMMENDED HINT, in one sentence")
    print()
    print("    'The cosmological prime is the least prime whose multiplicative")
    print("     group admits the fold tower to depth exactly 408 -- the depth")
    print("     being the instance's one free input.  Its multiplier is then")
    print("     forced, and a Proth witness a = 11 certifies the result.'")
    print()
    print("  It determines the prime, survives every natural misreading, leaves the")
    print("  reader the single forced step, carries its own certificate, and makes")
    print("  no claim this session could not support.")
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
