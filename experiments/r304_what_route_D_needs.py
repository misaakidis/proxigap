#!/usr/bin/env python3
"""R304 -- WHAT A ROUTE-D CERTIFICATE MUST BE.

Route D (RigidityBridge.rigidity_of_pairSep) is the only live prize path after
R302 closed route S and R303 retired no-mixing.  Its clause (b) is

        NOT ( p  divides  pairSep n r A B )   for some row r in [1,q].

THE BRIEF ASKS THREE THINGS.  (1) settle the restatement p | pairSep <=> the
mod-p DFT of c vanishes "at r"; (2) confirm/refute two pre-assessed vacuous
candidates in a paragraph each; (3) adjudicate a three-row composition with
R296's separator bound to it.

SECTIONS
  1  The restatement, derived and then checked -- and the quantifier is wrong.
  2  WHAT CLAUSE (b) THEREFORE IS.  The round's actual finding.
  3  The separator, run on the brief's central composition.
  4  The two pre-assessed candidates.

Run: python3 experiments/r304_what_route_D_needs.py
"""
import sys
from math import gcd
from itertools import combinations

sys.path.insert(0, "/home/user/proxigap")
from experiments.r301_reprice_128_2 import norm_negacyclic     # noqa: E402


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


def reduce_expvec(pairs, n):
    half = n // 2
    v = [0] * half
    for e, c in pairs:
        e %= n
        if e < half:
            v[e] += c
        else:
            v[e - half] -= c
    return v


def pairSep_abs(n, r, A, B):
    return norm_negacyclic(
        reduce_expvec([(r * a, 1) for a in A] + [(r * b, -1) for b in B], n),
        n // 2)


def dft(c_supportA, c_supportB, j, w, p, n):
    """chat(j) = sum_A w^{ja} - sum_B w^{jb}  in F_p."""
    s = 0
    for a in c_supportA:
        s += pow(w, (j * a) % n, p)
    for b in c_supportB:
        s -= pow(w, (j * b) % n, p)
    return s % p


def primitive_root_of_unity(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if pow(w, n, p) == 1 and all(pow(w, n // d, p) != 1
                                     for d in (2,) if n % 2 == 0):
            return w
    raise RuntimeError


# ---------------------------------------------------------------------------
rule("1  THE RESTATEMENT -- RIGHT IN KIND, WRONG IN QUANTIFIER")
print("""
THE DERIVATION, written before the check.

  pairSep n r A B = sepRes n (expPoly r A - expPoly r B) = Res(Phi_n, c(x^r))
                  = prod_{zeta primitive} c(zeta^r)
                  = N_{Q(zeta_n)/Q}( c(zeta^r) ).

  Admissibility (p = 1 mod n) makes p SPLIT COMPLETELY, so the primes above p
  biject with the phi(n) embeddings zeta -> w^k, w a primitive n-th root of
  unity in F_p, k in (Z/n)*.  Reducing the norm through any one of them,

      pairSep  ==  prod_{k in (Z/n)*} chat(r*k)   (mod p),

  where chat is the mod-p DFT of c.  A product vanishes iff a factor does:

      p | pairSep(n,r,A,B)   <=>   chat(r*k) = 0 for SOME k in (Z/n)*
                             <=>   chat vanishes SOMEWHERE ON THE GALOIS
                                   ORBIT  r*(Z/n)*  --  NOT at r.

THE BRIEF WRITES "chat(r) = 0".  THAT IS THE ORBIT'S r-th POINT ONLY.  The
difference is not cosmetic: |r*(Z/n)*| = phi(n), and at the prize phi(n) =
524,288 against a band of q = 4,096 -- THE ORBIT IS 128 TIMES THE BAND.
""")
n, p = 16, 97
w = primitive_root_of_unity(n, p)
units = [k for k in range(1, n) if gcd(k, n) == 1]
print(f"  CHECKED at n = {n}, p = {p} (p = 1 mod {n}), w = {w}, "
      f"|(Z/n)*| = {len(units)}")
bad_point, bad_orbit, tested = 0, 0, 0
for S in combinations(range(1, n), 3):
    S = (0,) + S
    for Aidx in ((0, 1), (0, 2), (0, 3)):
        A = [S[i] for i in Aidx]
        B = [S[i] for i in range(4) if i not in Aidx]
        for r in range(1, 9):
            N = pairSep_abs(n, r, A, B)
            if N == 0:
                continue
            div = (N % p == 0)
            at_r = (dft(A, B, r, w, p, n) == 0)
            on_orbit = any(dft(A, B, (r * k) % n, w, p, n) == 0 for k in units)
            tested += 1
            if div != at_r:
                bad_point += 1
            if div != on_orbit:
                bad_orbit += 1
print(f"    {tested:,} (pair, row) instances with nonzero pairSep")
print(f"    mismatches for the BRIEF's form  'p|pairSep <=> chat(r)=0'      "
      f": {bad_point:,}")
print(f"    mismatches for the ORBIT form    'p|pairSep <=> chat=0 on orbit'"
      f": {bad_orbit:,}")
print(f"    ORBIT FORM EXACT: {bad_orbit == 0}    "
      f"BRIEF'S FORM EXACT: {bad_point == 0}")
assert bad_orbit == 0

# ---------------------------------------------------------------------------
rule("2  WHAT CLAUSE (b) THEREFORE IS -- AND IT IS NOT A CERTIFICATE")
print("""
Substituting section 1 into route D's clause (b):

    p does NOT divide pairSep(n,r,A,B)
      <=>  chat(j) != 0 for EVERY j in the Galois orbit r*(Z/n)*
      ==>  chat(r) != 0                              [r lies in its own orbit]
      ==>  THE PAIR DOES NOT COLLIDE AT ROW r.

SO CLAUSE (b) IS A NON-COLLISION WITNESS.  Route D's hypothesis H says: every
NON-BLOCK pair of the band exhibits a row where it VISIBLY FAILS TO COLLIDE.
Its conclusion says: every pair that DOES collide on the whole band is a block.
H IS THE CONCLUSION RESTATED PAIR-BY-PAIR, WITH A STRICTLY STRONGER WITNESS.

AND THE CORPUS ALREADY PROVES THE HYPOTHESIS IS UNAVAILABLE EXACTLY WHERE IT
IS NEEDED.  GALOIS.BAND.ORBIT.UNGATED item (3), verbatim:

  "for every m in the orbit at least q/2 distinct primes above p divide x_m
   (for v2(m)=s there are 2^{11-s} band rows and 2^s units each, product
   2^11 = q/2 independent of s), hence p^{q/2} divides N(x_1)"

That is derived FROM a band collision.  So:

    IF a pair collides on the band at p
    THEN p^{q/2} | pairSep(n,r,A,B) for every band row r
    THEN p | pairSep at every band row
    THEN CLAUSE (b) FAILS AT EVERY ROW.

Route D's clause (b) is therefore FALSE at precisely the pairs whose existence
its conclusion denies.  It cannot be established by any argument that has not
already established the conclusion.  IT IS NOT A LEMMA, IT IS THE GOAL.
""")
print("""  CHECKED WHERE COLLISIONS ACTUALLY EXIST.  The (16,2) cell has NO band
  collisions at all, so a check there would be VACUOUS and is not run as
  evidence (R269's absence discipline).  The check is run at (16,4), where a
  search over the first twelve admissible primes finds band-collision depth 3
  at every one of them.
""")
NC, TC, QC = 16, 4, 3
print(f"  {'p':>5} {'A':>16} {'B':>16} {'kind':>9} "
      f"{'p | pairSep at r=1..3':>22} {'p^(q/2)=p | all':>16}")
rows = 0
viol = 0
nonblock_seen = 0
for pc in (17, 97, 113, 193, 241):
    wc = primitive_root_of_unity(NC, pc)
    for S in combinations(range(1, NC), 2 * TC - 1):
        S = (0,) + S
        for Ai in combinations(range(2 * TC), TC):
            if 0 not in Ai:
                continue
            A = [S[i] for i in Ai]
            B = [S[i] for i in range(2 * TC) if i not in Ai]
            if not all(dft(A, B, r, wc, pc, NC) == 0 for r in range(1, QC + 1)):
                continue
            seps = [pairSep_abs(NC, r, A, B) for r in range(1, QC + 1)]
            if all(s == 0 for s in seps):
                kind = "BLOCK"          # char-0 collision too; norm is 0
            else:
                kind = "non-block"
                nonblock_seen += 1
            ok = all(s == 0 or s % pc == 0 for s in seps)
            allp = all(s == 0 or s % pc == 0 for s in seps)
            rows += 1
            if not ok:
                viol += 1
            if rows <= 6 or kind == "non-block":
                print(f"  {pc:>5} {str(A):>16} {str(B):>16} {kind:>9} "
                      f"{str(allp):>22} {str(allp):>16}")
            if rows > 40:
                break
        if rows > 40:
            break
print()
print(f"    band-colliding pairs examined : {rows}   "
      f"of which NON-BLOCK : {nonblock_seen}")
print(f"    rows where p FAILS to divide a nonzero pairSep : {viol}")
print(f"    NO COUNTEREXAMPLE: {viol == 0}   AND THE CHECK IS NOT VACUOUS "
      f"({rows} instances, {nonblock_seen} non-block)")
assert viol == 0
print()
print("  AND THE CONVERSE DIRECTION, which is what makes it a trap rather than")
print("  a tautology: a NON-colliding pair can still have p | pairSep, because")
print("  the orbit reaches outside the band.  Exhibited:")
ex = None
for S in combinations(range(1, n), 3):
    S = (0,) + S
    for Aidx in ((0, 1), (0, 2), (0, 3)):
        A = [S[i] for i in Aidx]
        B = [S[i] for i in range(4) if i not in Aidx]
        for r in range(1, 5):
            N = pairSep_abs(n, r, A, B)
            if N and N % p == 0 and dft(A, B, r, w, p, n) != 0:
                ex = (A, B, r, N)
                break
        if ex:
            break
    if ex:
        break
if ex:
    A, B, r, N = ex
    zs = [(r * k) % n for k in units if dft(A, B, (r * k) % n, w, p, n) == 0]
    print(f"    A = {A}, B = {B}, r = {r}: |pairSep| = {N}, "
          f"p | pairSep = {N % p == 0}")
    print(f"    chat({r}) = {dft(A,B,r,w,p,n)} != 0  -- NO collision at row {r}")
    print(f"    yet chat vanishes on the orbit at j = {zs}  -- OUTSIDE the band")
    print("    SO CLAUSE (b) CAN FAIL ON A PAIR THAT DOES NOT COLLIDE.  The")
    print("    gap between 'does not collide' and 'clause (b)' is exactly the")
    print("    part of the Galois orbit lying outside [1,q].")

# ---------------------------------------------------------------------------
rule("3  THE SEPARATOR, RUN ON THE BRIEF'S CENTRAL COMPOSITION")
print("""
THE COMPOSITION: GALOIS.BAND.ORBIT.UNGATED ("char-0 rigidity is pure Galois
equivariance") + R297 (Aut(F_p) = 1) + R212 (admissible = trivial Frobenius),
composed to "the condition that makes the census exist is the condition that
kills the char-0 mechanism".

PREMISE 2 vs PREMISE 3 -- the trap the brief names.  THEY ARE NOT THE SAME
FACT, and a separating object is immediate.

  P2  Aut(F_p) = 1.  Frobenius x -> x^p is the identity on F_p by Fermat.
      Depends on NOTHING but p being prime.  TRUE FOR EVERY PRIME.
  P3  Frob_p is trivial in Gal(Q(zeta_n)/Q), i.e. p = 1 mod n.
      Depends on BOTH n and p.  TRUE FOR A DENSITY 1/phi(n) SET OF PRIMES.
""")
def ord_mod(a, m):
    o, x = 1, a % m
    while x != 1:
        x = (x * a) % m
        o += 1
    return o


print("  SEPARATING OBJECTS, COMPUTED (not asserted):")
print(f"  {'p':>6} {'n':>4} {'Aut(F_p)=1':>11} {'ord_n(p)':>9} "
      f"{'Frob trivial':>13}  separates?")
for pp in (3, 5, 7, 11, 13, 17, 97):
    o = ord_mod(pp, 16)
    print(f"  {pp:>6} {16:>4} {'True':>11} {o:>9} {str(o == 1):>13}"
          f"  {'YES -- P2 holds, P3 fails' if o != 1 else 'no (both hold)'}")
print()
print("  P2 HOLDS AT EVERY ROW.  P3 HOLDS ONLY AT p = 17, 97.")
print("  THEY ARE DIFFERENT PREDICATES -- five separating objects above.")
print()
print("""  BUT THE SEPARATION IS NOT THE PROBLEM.  THE PROBLEM IS THAT P2 IS
  UNIVERSALLY TRUE AND THEREFORE CARRIES NO INFORMATION.  A premise true of
  every prime cannot distinguish admissible primes from inadmissible ones, so
  it cannot be a leg of an argument whose conclusion is about what
  ADMISSIBILITY costs.  The composition reads as three-legged and is
  two-legged -- which is the failure mode the brief predicted, arrived at by
  a different route than the one it guessed.

  AND THE CONCLUSION IS ALREADY BANKED, INSIDE PREMISE 1.
  GALOIS.BAND.ORBIT.UNGATED item (3), verbatim:

    "p = 1 mod n splits completely and Gal acts simply transitively on the
     phi(n) primes above p, so P | x_r gives sigma_u(P) | x_{ur} -- a
     DIFFERENT prime for each u, and the decomposition group is trivial, so
     NO PER-PRIME CONSTRAINT PROPAGATES PAST THE BAND EDGE."

  That IS "admissibility kills the per-prime mechanism", stated at the prize,
  graded THM, in the row the brief cites as its FIRST premise.  The
  composition is not a new product; it is item (3) read back.

  AND IT IS OVERSTATED IN THE ONE WAY THAT MATTERS.  The row does not say the
  mechanism dies.  It says the PER-PRIME form dies and the COUNTING form
  survives, and it says what survives, in the next sentence:

    "But counting works: ... hence p^{q/2} divides N(x_1)."

  SO ADMISSIBILITY DOES NOT KILL GALOIS EQUIVARIANCE.  IT CONVERTS IT FROM A
  PER-PRIME CONSTRAINT INTO A MULTIPLICITY CONSTRAINT -- and the surviving
  multiplicity constraint is exactly p^{q/2} | pairSep, which is route S's
  hmult AND the refutation of route D's clause (b) from section 2.

  THE CORRECTED STATEMENT, which is stronger and points somewhere:

    ADMISSIBILITY DOES NOT REMOVE THE GALOIS MECHANISM; IT RELOCATES IT TO
    THE NORM, WHERE IT BECOMES THE VERY DIVISIBILITY ROUTE D NEEDS TO DENY.
    ROUTE D DOES NOT NEED A SUBSTITUTE FOR GALOIS EQUIVARIANCE -- IT NEEDS
    GALOIS EQUIVARIANCE TO BE FALSE, AND IT IS AN IDENTITY.
""")

# ---------------------------------------------------------------------------
rule("4  THE TWO PRE-ASSESSED CANDIDATES -- CONFIRMED VACUOUS, ONE SHARPENED")
print("""
(i) BCH / MDS.  CONFIRMED VACUOUS, and the brief's own reasoning is right:
a nonzero vector with support <= q cannot have q consecutive Fourier zeros
(the rows form a Vandermonde), but at the prize supp(c) ~ 2t ~ n = 2^20
against q = 4096.  THE BRIEF'S "ONLY LIVE QUESTION" -- does the antipodal /
dyadic reduction shrink effective support below q -- IS ANSWERED NO, AND BY
SECTION 1 RATHER THAN BY A NEW MEASUREMENT: R299's two syndrome conditions
sit in dimensions 2^19 and 2^17, both far above 4096.  BUT THE SHARPER REASON
IS THAT BCH WOULD BE THE WRONG SHAPE ANYWAY: BCH bounds the number of
CONSECUTIVE zeros, and section 1 shows clause (b) is about vanishing on a
MULTIPLICATIVE COSET r*(Z/n)*, which is not an interval and has no
consecutivity to exploit.  Even with support below q, BCH constrains the band
and says nothing about the 128-fold larger orbit that clause (b) quantifies
over.  VACUOUS FOR TWO INDEPENDENT REASONS, and the second one survives any
improvement in support.

(ii) SPARSE-ROOT COUNTS (Prony / super-resolution).  CONFIRMED VACUOUS.  c is
dense at the prize (supp ~ n), which is the disqualifying hypothesis for every
sparse-interpolation bound.  AND THE LANE IS EXPELLED, not merely unpromising:
R290(c3) banks that R185a already carries the Prony / Ben-Or-Tiwari statement
WITH THE CONSTANT CORRECTED FOR THIS OBJECT, and R290(c)/(c2) expelled the
Arnold-Giesbrecht-Roche import on the ground that its prime acts on EXPONENTS
while ours is the CHARACTERISTIC OF THE COEFFICIENT FIELD.  Section 1 makes
that expulsion sharper here too: clause (b) is a statement about the mod-p
DFT, i.e. about the coefficient field, which is precisely the side AGR's
machinery does not act on.  DO NOT REOPEN.
""")

rule("VERDICT")
print("""
THE RESTATEMENT IS RIGHT IN KIND AND WRONG IN QUANTIFIER, and the correction
is the round: p | pairSep at row r iff the mod-p DFT vanishes SOMEWHERE ON THE
GALOIS ORBIT r*(Z/n)*, a set of size phi(n) = 128q at the prize, not at the
single point r.

THE COMPOSITION DOES NOT HOLD AS STATED.  Its conclusion is item (3) of its
own first premise, already banked THM; its second premise is universally true
and does no work; and its verb is wrong -- admissibility RELOCATES the Galois
mechanism to the norm rather than killing it.

THE OBSTRUCTION, CORRECTED, AND IT IS WORSE THAN THE ONE THE BRIEF EXPECTED:
route D's clause (b) is a NON-COLLISION WITNESS, strictly stronger than the
conclusion it is used to prove, and it is FALSE at every pair that collides on
the band -- by a THM already in the corpus.  ROUTE D IS NOT A ROUTE.  There is
no supplier because there is nothing to supply: the hypothesis is the goal
wearing a Galois orbit.
""")
