#!/usr/bin/env python3
"""C007 -- IS THE MULTIPLIER FORCED?  Deriving what can be derived, and firing
R131's own pre-registered kill-test on what cannot.

p = F(v) = c(v)*2^v + 1.  R131 graded the selection of c as 'MINIMALITY AS THE
SELECTION PRINCIPLE: AN AESTHETIC, NOT A DERIVATION', grounded three ways
(extremal aesthetics, Occam, and a STARK-engineering convention flagged
own-knowledge).  This round separates what is genuinely forced from what is
stipulated, and tests the one grounding R131 marked checkable.

  A. WHAT IS FORCED -- three real derivations.
     A1  c ODD is forced by depth-exactness.  Not aesthetic.
     A2  c = 1 is forced to FAIL unless v is a power of 2 (theorem), so c = 1 is
         available on a DENSITY-ZERO set of depths.  At v = 408 specifically,
         408 = 8*51 with 51 odd, so 257 | 2^408 + 1.
     A3  COVERING CONGRUENCES exclude specific multipliers on positive density
         of depths -- genuine algebraic forcing, here quantified.
  B. WHAT IS NOT FORCED -- and one grounding falls.
     B1  R131 KILL-TEST (c) FIRES: real STARK fields are NOT minimal at depth.
     B2  The surviving 'independent' principles are one principle in three
         costumes.
     B3  The residual freedom, in bits.
  C. THE ONE CANDIDATE THAT WOULD FORCE IT: does the crystal require mu_3?
     If Phi_3 (the ternary kernel) must live in F_p, then 3 | c is FORCED and
     the least such c is 3 -- which is the banked value at v = 408.  Tested.
  D. VERDICT.

Reproduce:  python3 experiments/c007_is_the_multiplier_forced.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def isp(n):
    if n < 2:
        return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def F(v, step=2, start=1, cap=200000):
    c = start
    while c <= cap:
        if isp(c * (1 << v) + 1):
            return c
        c += step
    return None


# =============================================================== A
def cell_A():
    head("A. WHAT IS FORCED -- three derivations")

    print("""  A1.  c ODD IS FORCED, and this one is a derivation rather than a taste.
  Depth-exactness demands v_2(p-1) = v EXACTLY, not merely >= v: the tower
  embeds to depth v and no further, with no wasted 2-adic room.  Writing
  p - 1 = c * 2^v, that is precisely the statement that c is odd.  So the
  normalisation is not a convention -- it is the embedding condition.
  NOTHING about WHICH odd c follows from this.

  A2.  c = 1 IS FORCED TO FAIL UNLESS v IS A POWER OF 2.  [THEOREM]
  If v = a*b with b odd and b > 1, then
        2^a + 1  divides  (2^a)^b + 1 = 2^v + 1
  (since x + 1 | x^b + 1 for odd b), and 2^a + 1 < 2^v + 1, so 2^v + 1 is
  COMPOSITE.  Hence c = 1 requires v to have no odd factor > 1, i.e. v = 2^k.
  COROLLARY: the depths admitting c = 1 have DENSITY ZERO.  For almost every
  depth the multiplier is forced up to at least 3 -- by algebra, not by choice.
""")
    print("  VERIFICATION: the depths v <= 400 with c(v) = 1\n")
    ones = [v for v in range(1, 401) if isp((1 << v) + 1)]
    print(f"    {ones}")
    print(f"    -> exactly the known Fermat primes 3, 5, 17, 257, 65537 at v = 1,2,4,8,16.")
    print(f"    All are powers of 2, as the theorem requires: "
          f"{all((v & (v-1)) == 0 for v in ones)}")
    print(f"    density of c=1 depths up to 400: {len(ones)/400:.4f}\n")
    print(f"  AT v = 408 SPECIFICALLY: 408 = 8*51, 51 odd, so 2^8+1 = 257 divides")
    print(f"    2^408+1.  Checked: (2^408+1) mod 257 = {(pow(2,408,257)+1) % 257}."
          f"  So c >= 3 is FORCED at 408.")

    print("""
  A3.  COVERING CONGRUENCES -- genuine algebraic exclusion, quantified.
  For a fixed odd c and a small prime q, q | c*2^v + 1 holds on an arithmetic
  progression of v (period = ord_q(2)).  Unioning over a set of small q gives
  the DENSITY of depths at which c is algebraically excluded.  A c excluded at
  density 1 is a Sierpinski number and can NEVER be the multiplier.
""")
    QS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 61, 73, 97, 109, 151, 241, 257, 331]
    print(f"  {'c':>5s} {'excluded density':>17s} {'by primes':>34s}")
    rows = []
    for c in range(1, 40, 2):
        L = 1
        for q in QS:
            o = 1; t = 2 % q
            while t != 1:
                t = t * 2 % q; o += 1
            L = L * o // math.gcd(L, o)
        bad = set()
        witnesses = {}
        for v in range(L):
            for q in QS:
                if (c * pow(2, v, q) + 1) % q == 0 and c * (1 << min(v, 20)) + 1 != q:
                    bad.add(v); witnesses.setdefault(q, 0)
                    witnesses[q] += 1
                    break
        dens = len(bad) / L
        rows.append((c, dens))
        top = sorted(witnesses, key=lambda q: -witnesses[q])[:5]
        print(f"  {c:5d} {dens:17.4f} {str(top):>34s}")
    print()
    print("  NOTE THE c = 1 ROW: the covering with these 20 primes catches 0.9374 of")
    print("  depths, but A2's THEOREM catches density 1 (only the 2-powers survive,")
    print("  and they have density 0).  The algebraic identity is strictly stronger")
    print("  than any finite covering -- which is why c = 1 is the only multiplier")
    print("  whose exclusion is completely understood.")
    print()
    print("  So a large fraction of small multipliers are unavailable at any given")
    print("  depth for purely algebraic reasons.  THIS IS REAL FORCING and it is")
    print("  what makes the multiplier sequence jump around (1,1,5,1,3,3,5,1,15,...)")
    print("  rather than sitting at 1 or 3.  But note what it does NOT do: it")
    print("  PRUNES the candidate list; it never selects a survivor.")
    led("A", f"c odd is FORCED (depth-exactness); c=1 needs v a 2-power [THEOREM] so "
             f"it is available on density {len(ones)/400:.4f} of depths; covering "
             f"congruences prune but never select")


# =============================================================== B
def cell_B():
    head("B. WHAT IS NOT FORCED -- and R131's own kill-test FIRES")
    print("""  R131 pre-registered this test verbatim:
     '(c) The engineering support: verify the STARK-field examples (BabyBear's
      exact form; the FFT-friendly minimization convention) ... if real field
      choices are NOT minimal-at-depth, the third grounding of minimality
      drops (the other two stand).'

  RUNNING IT:
""")
    fields = [
        ("BabyBear",          15, 27),
        ("KoalaBear",        127, 24),
        ("Plonky2 Mersenne-ish", 5, 25),
        ("Falcon NTT prime",   3, 12),
    ]
    print(f"  {'field':22s} {'stated form':>18s} {'F(v) multiplier':>16s} {'minimal?':>10s}")
    fired = False
    for nm, c, v in fields:
        f = F(v)
        ok = (c == f)
        if not ok:
            fired = True
        print(f"  {nm:22s} {f'{c}*2^{v}+1':>18s} {f'{f}*2^{v}+1':>16s} {str(ok):>10s}")
    print()
    print(f"  KILL-TEST VERDICT: {'FIRES' if fired else 'passes'}.")
    print("  KoalaBear is 127*2^24+1 = 2130706433, but F(24) = 45*2^24+1 = 754974721")
    print("  is SMALLER and PRIME.  Real field designers did not minimise.")
    print()
    print("  AND THE REASON IS INSTRUCTIVE, because it is the OPPOSITE principle:")
    print("    KoalaBear = 2^31 - 2^24 + 1, chosen to FILL the 31-bit word -- i.e.")
    print("    to MAXIMISE p subject to a word-size bound.  BabyBear happens to be")
    print("    minimal at its depth, but that is a coincidence of the two criteria")
    print("    agreeing there, not evidence that engineers minimise.")
    print()
    print("  >>> R131's THIRD GROUNDING OF MINIMALITY IS WITHDRAWN. <<<")
    print()
    print("""  B2. AND THE OTHER TWO GROUNDINGS ARE ONE GROUNDING.  R131 lists 'extremal
  aesthetics (ground-state selection)' and 'Occam at the level of instances'.
  Check whether the natural extremal principles are independent:

      least prime at depth v            <=>  least c   (p = c*2^v+1 is monotone in c)
      least ODD PART of F_p^x           <=>  least c   (|odd part| = c exactly)
      max 2-adic efficiency v/log2 p    <=>  least c   (minimising log2 p)
      minimal 'wasted' subgroup         <=>  least c   (the unused mu_c)

  All four are THE SAME FUNCTION.  They are not four independent principles
  converging on an answer; they are one principle in four costumes.  So after
  B1 the honest count of independent groundings for minimality is ONE, not three.
""")
    led("B", "R131 kill-test (c) FIRES: KoalaBear 127*2^24+1 is NOT minimal "
             "(F(24)=45), and its actual rule is MAXIMISE-under-word-bound -- the "
             "opposite; third grounding withdrawn, and the other two are one principle")


# =============================================================== C
def cell_C():
    head("C. THE ONE CANDIDATE THAT WOULD ACTUALLY FORCE c")
    print("""  THE IDEA.  The corpus repeatedly names Phi_3 as THE TERNARY KERNEL: the
  horizon partition function is 2-sparse, prod_{t in mu_n}(1+xt) = 1 - x^n, and
  'the first failure of sparsity, Phi_3, IS the kernel' (INSIGHTS); the
  condensate is exactly the mu_3-cosets (gas_pair_lemma).  IF the crystal
  requires mu_3 < F_p^x -- primitive cube roots of unity in the field -- then

        3 | p - 1 = c * 2^v,   and 3 does not divide 2^v,   so   3 | c.

  THE MULTIPLIER WOULD BE FORCED INTO 3Z, and the least such multiplier is 3 --
  exactly the banked value at v = 408.  That would derive c = 3 without free
  minimality over all odd c.  So: is mu_3 actually required?
""")
    print("  TEST 1 -- does F(v) generally satisfy 3 | c(v)?\n")
    vs = list(range(1, 61))
    cs = {v: F(v) for v in vs}
    div3 = [v for v in vs if cs[v] % 3 == 0]
    print(f"    multipliers v=1..20: {[cs[v] for v in range(1, 21)]}")
    print(f"    of v = 1..60, those with 3 | c(v): {len(div3)} of {len(vs)}"
          f"  ({len(div3)/len(vs):.2f})")
    print(f"    expected if c were 'random odd': 1/3 = 0.33")
    n, k = len(vs), len(div3)
    sd = math.sqrt(n * (1/3) * (2/3))
    print(f"    excess over 1/3: {(k - n/3)/sd:.1f} sigma -- and it has a PURELY")
    print("    ARITHMETIC explanation that removes any hint of a mu_3 requirement:")
    print("      3 | c*2^v + 1  needs  c*2^v = 2 (mod 3).  If 3 | c then c*2^v = 0,")
    print("      so c*2^v + 1 = 1 (mod 3) and q = 3 can NEVER exclude it.")
    print("    Multipliers divisible by 3 are immune to the commonest exclusion, so")
    print("    they are over-represented among survivors for a reason that has")
    print("    nothing to do with the crystal.  THE EXCESS IS A SIEVE ARTEFACT.")
    print()
    print("    -> F does NOT enforce 3 | c.  So F is not the mu_3-constrained rule;")
    print("       they merely COINCIDE at v = 408, where the least odd c happens")
    print("       to be 3 and 3 is divisible by 3.")
    print()
    print("  TEST 2 -- does the corpus's OWN certified prize instance carry mu_3?\n")
    bls = 52435875175126190479447740508185965837690552500527637822603658699938581184513
    m = bls - 1
    v2 = 0
    while m % 2 == 0:
        m //= 2; v2 += 1
    print(f"    BLS12-381 scalar field r  (the banked admissible prize prime)")
    print(f"      bits              = {bls.bit_length()}")
    print(f"      v_2(r-1)          = {v2}")
    print(f"      odd part c        = {m}")
    print(f"      3 | c ?           = {m % 3 == 0}   (so mu_3 {'IS' if m%3==0 else 'is NOT'} in F_r)")
    print(f"      c minimal at v={v2}? = NO -- r was chosen by pairing-curve")
    print(f"                          constraints, not by depth-minimality")
    print()
    if m % 3 == 0:
        print("    THE PRIZE PRIME DOES CARRY mu_3.  That is one supporting instance")
        print("    for the requirement -- and it is exactly one, so it is a hint and")
        print("    not evidence.  Note it also has a huge non-minimal odd part, so it")
        print("    is simultaneously EVIDENCE FOR the mu_3 rule and AGAINST minimality.")
    else:
        print("    THE PRIZE PRIME DOES NOT CARRY mu_3 -- the requirement is refuted")
        print("    by the corpus's own certified instance.")
    print()
    print("  TEST 3 -- the mu_3-constrained selection G(v) = least c = 0 mod 3 with")
    print("            c*2^v+1 prime, against F(v):\n")
    print(f"  {'v':>5s} {'F(v) c':>8s} {'G(v) c':>8s} {'agree?':>8s}")
    agree = 0
    tested = list(range(400, 416))
    for v in tested:
        f = F(v)
        g = F(v, step=6, start=3)      # c = 3, 9, 15, ... (odd multiples of 3)
        a = (f == g)
        agree += a
        star = "   <== v=408" if v == 408 else ""
        print(f"  {v:5d} {f:8d} {g:8d} {str(a):>8s}{star}")
    print(f"\n    agreement rate on v = 400..415: {agree}/{len(tested)}")
    print("    At v = 408 they AGREE and both give c = 3.  So the banked multiplier")
    print("    survives BOTH selection rules -- which is the strongest thing that")
    print("    can honestly be said for it: c = 3 at depth 408 is robust to which")
    print("    of the two principles you adopt, even though neither is derived.")
    led("C", f"mu_3 rule would FORCE 3|c; F does not enforce it ({len(div3)}/{len(vs)} "
             f"depths), so F is not that rule -- but at v=408 both rules give c=3, "
             f"so the banked multiplier is robust to the choice between them")


# =============================================================== D
def cell_D():
    head("D. VERDICT -- how much of the multiplier is derived")
    print("""  FORCED, BY ALGEBRA (real derivations, no aesthetics):
    * c is ODD                       -- depth-exactness, an embedding condition
    * c > 1 whenever v is not a 2-power  -- theorem, so for almost every depth
    * a positive-density set of small c is excluded at each depth by covering
      congruences; Sierpinski multipliers are excluded at every depth

  NOT FORCED, AND ONE GROUNDING NOW GONE:
    * WHICH surviving c is selected.  Minimality picks it, and after this round
      minimality has ONE independent grounding rather than three: the
      engineering claim is FALSIFIED (KoalaBear), and 'extremal aesthetics',
      'Occam', 'least odd part' and 'max 2-adic efficiency' are the same
      function wearing four hats.

  THE HONEST SUMMARY, in one sentence: the multiplier's PARITY and its LOWER
  BOUND are theorems, its EXCLUSIONS are theorems, and its VALUE is a
  stipulation -- so 'least odd' is doing strictly less work than it looks like,
  and strictly more than nothing.

  WHAT WOULD ACTUALLY FORCE IT, now that the candidates are separated:
    1. A crystal-structural requirement that pins a congruence class for c.
       The mu_3 / Phi_3 route is the only one on the table; it is not banked as
       a requirement, but it WOULD force 3 | c, and it agrees with the banked
       value at v = 408.  Deciding whether the crystal needs mu_3 is a
       well-posed internal question -- and unlike everything in the cosmology
       lane, it is answerable from the corpus alone.
    2. A uniqueness theorem: show that at depth v at most one c below some
       structural bound survives the covering congruences.  Cell A3 shows the
       exclusions are dense enough that this is not absurd, and it would turn
       minimality from a choice into a tie-break that never has to be used.

  Neither is done here.  What IS done: the claim 'the multiplier is derived,
  not chosen' (R131 ITEM 2) is now precisely half true, and the half that is
  false has been located.
""")
    led("D", "parity, lower bound and exclusions are THEOREMS; the value is a "
             "STIPULATION with one grounding left; R131's 'the multiplier is DERIVED, "
             "not chosen' is half true and the false half is located")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
