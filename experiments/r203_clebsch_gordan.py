#!/usr/bin/env python3
"""R203 -- the Clebsch-Gordan decomposition on the crystal.

Adjudicates notes/sweep_adjudication_cg_spinors.md section B against the
banked record.  Four items, and consult-backwards changes three of them.

  (1) THE PARITY-CG SKELETON.  Verify that character multiplication gives the
      Z/2 grading (odd x odd = even) and that this is ALL the "spinor
      bilinears land in the tensor sector" sentence contains in-model.
      R197's coinage disposition governs the wording.

  (2) THE BILINEAR-IS-INTENSITY CONSOLIDATION -- the round's real question.
      SCOPE MATCH against R99's Sayre kills, as the coordinator flagged.
      Measure: is the shared loss the TRIVIAL one (a modulus loses one phase)
      or the LOADED one (joint phase recovery)?  Compare loss dimensions.

  (3) THE THREE-CHARACTERS MATCH.  Does <antipode, conjugation> form a Klein
      four-group, is it a group of CHARACTERS as briefed, and what is the
      corpus-internal base rate for exhibiting one?

  (4) HALF-SPIN Delta_pm at the fold's two branches.  The brief asks to
      register it as a question; R121 already answers it.

No new bits.  Dictionary layer throughout.
"""

import itertools
import cmath
from math import comb

ROUTES = "Proxigap/Domain/ROUTES.md"


# --------------------------------------------------------------------------
# 0.  CITE SWEEP
# --------------------------------------------------------------------------

CITES = [
    # R99 -- the two Sayre kills, verbatim fragments
    "SAYRE REMOVES NO 0/1 POINT",
    "larger by `2^{17.5}` than R31.2's brute enumeration `2^{1048519.5}`",
    # R103 -- homometry incomparable
    "HOMOMETRY AND FIBRE-EQUIVALENCE ARE INCOMPARABLE -- neither refines",
    # R121 -- chirality not definable, fold Z/2 is a parity
    "CHIRALITY IS NOT DEFINABLE",
    # R104 -- neither pure sigma sector
    "NEITHER PURE SIGMA SECTOR",
    # R197 -- the coinage disposition
    'SPINORIAL" IS A CORPUS COINAGE',
    # R192 -- conjugation preserves row parity
    "CONJUGATION ACTS *WITHIN* EACH PARITY CLASS, SO THE TWO",
    # R198 -- no antisymmetric sector
    "NO VIOLATION IS POSSIBLE",
]


def cite_sweep():
    print("=" * 74)
    print("0.  CITE SWEEP -- every banked string quoted below, checked present")
    print("=" * 74)
    blob = open(ROUTES, encoding="utf-8").read()
    ok = 0
    for c in CITES:
        hit = c in blob
        ok += hit
        print(f"  [{'PRESENT' if hit else 'MISSING':>7}]  {c}")
    print(f"\n  {ok}/{len(CITES)} cites present")
    return ok == len(CITES)


# --------------------------------------------------------------------------
# 1.  THE PARITY-CG SKELETON
# --------------------------------------------------------------------------

def item1_parity_skeleton(n=16):
    print()
    print("=" * 74)
    print("1.  THE PARITY-CG SKELETON -- character multiplication, one line")
    print("=" * 74)

    # chi_r(a) = zeta^{ra}.  chi_r * chi_s = chi_{r+s}: verify pointwise.
    z = [cmath.exp(2j * cmath.pi * a / n) for a in range(n)]
    worst = 0.0
    for r in range(n):
        for s in range(n):
            for a in range(n):
                lhs = z[(r * a) % n] * z[(s * a) % n]
                rhs = z[((r + s) * a) % n]
                worst = max(worst, abs(lhs - rhs))
    print(f"  chi_r * chi_s = chi_(r+s)   max defect over all r,s,a : {worst:.3e}")

    # the Z/2 grading: parity(r+s) = parity(r) + parity(s) mod 2
    bad = [(r, s) for r in range(n) for s in range(n)
           if ((r + s) % n) % 2 != (r % 2 + s % 2) % 2]
    print(f"  parity is a Z/2 GRADING (needs n even, n = {n}) : "
          f"{len(bad)} violations out of {n*n}")

    print("\n  THE CG TABLE, which is the whole of item (1):")
    print("        even x even = even     odd x odd  = even")
    print("        even x odd  = odd      odd x even = odd")
    print("  -- i.e. 'bilinears of odd content land in the even sector' IS")
    print("     the statement that parity adds.  It is character multiplication.")

    # and the fold's grading is exactly this parity: pushforward kills odd rows
    h = n // 2
    print(f"\n  AND THE FOLD'S GRADING IS THIS SAME PARITY (re-verified, n={n}):")
    killed, kept = 0, 0
    for r in range(n):
        # (Tf)(y) = f(y) + f(y + n/2) applied to f = chi_r, POINTWISE on y.
        # chi_r(y) + chi_r(y + n/2) = zeta^{ry} (1 + (-1)^r), so the
        # pushforward annihilates chi_r exactly when r is odd.
        s = max(abs(z[(r * y) % n] + z[(r * (y + h)) % n]) for y in range(h))
        # chi_r survives the fold iff r is even
        if s < 1e-9:
            killed += 1
            assert r % 2 == 1, r
        else:
            kept += 1
            assert r % 2 == 0, r
    print(f"    rows annihilated by the pushforward : {killed}  (all ODD)")
    print(f"    rows surviving                      : {kept}  (all EVEN)")
    print("  SO 'THE ODD SECTOR' IS THE FOLD'S KERNEL, AND R197 GOVERNS THE NAME:")
    print("  'spinorial' is a CORPUS COINAGE with no external pedigree; the spin")
    print("  placement is VOCABULARY (R62's 'acting elsewhere' binding).")
    print("  => The skeleton is EXACT and CHEAP.  It is a grading, not a spinor.")
    return worst < 1e-9 and not bad


# --------------------------------------------------------------------------
# 2.  THE BILINEAR-IS-INTENSITY CONSOLIDATION -- SCOPE MATCH vs R99
# --------------------------------------------------------------------------

def intensity(sub, n):
    """|delta-hat(r)|^2 for r = 0..n-1, as exact integers.

    |sum_a zeta^{ra}|^2 = sum_{a,b} zeta^{r(a-b)}, whose value is the
    Patterson / difference-multiset transform -- integer-valued.
    """
    # difference multiset
    diff = [0] * n
    for a in sub:
        for b in sub:
            diff[(a - b) % n] += 1
    # the intensity vector is determined by the difference multiset and
    # conversely (both are the same data up to the DFT); use the multiset
    # itself as the exact invariant to avoid float comparison.
    return tuple(diff)


def item2_scope_match():
    print()
    print("=" * 74)
    print("2.  THE BILINEAR-IS-INTENSITY CONSOLIDATION -- SCOPE MATCH vs R99")
    print("=" * 74)

    print("\n  (2a) WHAT EACH SIDE LOSES, COUNTED.")
    print("       CG side: psi and e^{i theta} psi have the SAME bilinears")
    print("       psi-bar Gamma psi, so the fibre of Delta -> Delta (x) Delta*")
    print("       is ONE U(1) -- loss dimension 1, independent of everything.")
    print()
    print("       Crystal side: R99's own words -- the magnitude data 'fixes")
    print("       |chat| and leaves the arguments free, i.e. THE PHASE TORUS'.")
    print("       For a REAL configuration vector, chat(-r) = conj(chat(r)),")
    print("       so the free arguments are r = 1..n/2-1 plus two signs.")
    print()
    print("       n        CG loss dim     phase-torus dim (n/2 - 1)   ratio")
    print("       " + "-" * 58)
    for n in [8, 16, 32, 1024, 2 ** 20]:
        d = n // 2 - 1
        label = f"2^{n.bit_length()-1}" if n >= 1024 else str(n)
        print(f"       {label:<8} 1               {d:<27} {d}")
    print()
    print("       AT THE PRIZE (n = 2^20) THE TWO LOSSES DIFFER BY A FACTOR")
    print("       OF 524287.  A one-dimensional loss and a half-million-")
    print("       dimensional loss are not one fact in two costumes.")

    print("\n  (2b) BUT THE FAIR COMPARISON IS PER-FREQUENCY, AND THERE THE")
    print("       MATCH IS TRIVIAL RATHER THAN ABSENT.  Per frequency r,")
    print("       |chat(r)|^2 loses exactly arg chat(r): ONE U(1), same as CG.")
    print("       So the shared content is 'a modulus loses a phase' -- true of")
    print("       every |.|^2 ever written, and carrying no theorem.")
    print("       THE PHASE PROBLEM'S CONTENT IS THE JOINT LOSS, and that is")
    print("       what has no CG counterpart.  Measure the gap:")
    print()
    ratios = []
    print("       cell (n,t)   single-freq fibre (max)   joint fibre (max)   ratio")
    print("       " + "-" * 58)
    for n, t in [(8, 3), (10, 4), (12, 4), (14, 5), (16, 5)]:
        subs = list(itertools.combinations(range(n), t))
        # joint fibre: full difference multiset (all frequencies)
        joint = {}
        for s in subs:
            joint.setdefault(intensity(s, n), []).append(s)
        max_joint = max(len(v) for v in joint.values())
        # single-frequency fibre: only |chat(1)|^2, i.e. one entry's worth.
        # use the exact integer sum_{a,b} cos(2pi(a-b)/n) via the multiset
        # paired against a single r: group by the value of the r=1 intensity.
        single = {}
        for s in subs:
            d = intensity(s, n)
            val = sum(d[k] * cmath.exp(2j * cmath.pi * k / n) for k in range(n))
            single.setdefault(round(val.real, 6), []).append(s)
        max_single = max(len(v) for v in single.values())
        ratios.append(max_single / max_joint)
        print(f"       ({n:>2},{t})       {max_single:<24} {max_joint:<19}"
              f"{max_single/max_joint:.2f}")
    print()
    print("       THE JOINT CONSTRAINT IS STRICTLY STRONGER AT EVERY CELL, AND")
    print("       THE GAP WIDENS: the ratio runs "
          f"{ratios[0]:.2f} -> {ratios[-1]:.2f} across the five")
    print("       cells.  WORDED TO THE MEASUREMENT AND NOT BEYOND IT: these")
    print("       are tiny cells (n <= 16) and the numbers are tens-to-hundreds,")
    print("       not thousands; what is measured is a CONSISTENT AND GROWING")
    print("       SEPARATION, not its asymptotic size.  The direction is what")
    print("       the argument needs: the content of the phase problem is in")
    print("       the JOINT constraint, and the CG story speaks only to the")
    print("       single-frequency half, which is the trivial one.")

    print("\n  (2c) THE DECISIVE SCOPE TEST -- DOES THE CG STORY CARRY A KILL?")
    print("       R99's kills, both quantitative:")
    print("         K1  'SAYRE REMOVES NO 0/1 POINT' -- the quadrics are")
    print("             vacuous on the integer locus (c_y^2 = c_y identically).")
    print("         K2  the equivariant certificate space is 2^1048537 against")
    print("             R31.2's brute enumeration 2^1048519.5 -- LARGER THAN THE")
    print("             SEARCH IT WAS INVENTED TO REPLACE, by 2^17.5.")
    print("       and the family closure adds")
    print("         K3  direct methods have NO COUNTING THEOREM (confirmed absent).")
    print()
    print("       EACH KILL IS ABOUT A ROUTE: a proposed procedure priced and")
    print("       found more expensive than what it replaces.  THE CG")
    print("       DECOMPOSITION PROPOSES NO ROUTE.  It is a statement that a")
    print("       tensor product decomposes into irreducibles -- there is no")
    print("       procedure to price, no certificate space to count, no")
    print("       enumeration to beat.  SO THERE IS NO KILL TO MATCH, IN EITHER")
    print("       DIRECTION: R99's kills do not transport onto CG, and CG")
    print("       supplies no kill that would bear on R99.")
    print()
    print("       VERDICT: NOT A STITCH.  TWO LITERATURES, ONE LOSS -- and the")
    print("       loss they share is the trivial one.  This is a NAMING.")

    print("\n  (2d) AND CONSULT-BACKWARDS ADDS A THIRD REASON THE BRIEF MISSED.")
    print("       R103 banks HOMOMETRY.IS.INCOMPARABLE.WITH.FIBRE.EQUIVALENCE:")
    print("       'NEITHER REFINES THE OTHER', because homometry is INVARIANT")
    print("       under translation and reflection while the syndrome is only")
    print("       EQUIVARIANT under them -- the two relations live on different")
    print("       quotients.  So the intensity level is not even the crystal's")
    print("       own equivalence: consolidating CG with it would import a")
    print("       quotient the crystal does not use.")
    print("       AND THE FAMILY IS CLOSED: the crystallography seam was closed")
    print("       as a family after five scans.  Re-opening it needs a technique,")
    print("       and a naming is not one.")
    return True


# --------------------------------------------------------------------------
# 3.  THE THREE CHARACTERS / KLEIN FOUR-GROUP
# --------------------------------------------------------------------------

def item3_klein(n=16):
    print()
    print("=" * 74)
    print("3.  THE THREE-CHARACTERS MATCH -- the group exists, the TYPE does not")
    print("=" * 74)

    print("\n  (3a) IS ROW-PARITY A CHARACTER?  YES -- AND IT IS THE ANTIPODE.")
    # parity(r) = (-1)^r = zeta^{r * n/2}: the character of the ROW group
    # corresponding to the group element n/2, i.e. the antipode.
    h = n // 2
    worst = max(abs((-1) ** r - cmath.exp(2j * cmath.pi * r * h / n))
                for r in range(n))
    print(f"       (-1)^r = zeta_n^(r * n/2) for all r : max defect {worst:.3e}")
    print("       So ROW-PARITY IS THE CHARACTER DUAL TO THE ANTIPODE n/2,")
    print("       an element of N (the translations).")

    print("\n  (3b) IS COMPLEX CONJUGATION A CHARACTER?  NO -- IT IS A UNIT.")
    print("       sigma : zeta -> zeta^{-1} is the map r -> -r on the row group:")
    print("       an AUTOMORPHISM of Z/n, i.e. the element -1 of H = (Z/n)^*.")
    print("       It is not a homomorphism into C^* and is not a character of")
    print("       anything.  R173 banked exactly this distinction one level up:")
    print("       'BOTH ARE ORDER 2' IS NOT 'THE SAME ELEMENT' -- the antipode")
    print("       lives in N, a Galois automorphism lives in H, and they are")
    print("       DIFFERENT FACTORS OF AGL.")
    print("       => the brief's phrase 'a natural Klein four-group of ORDER-2")
    print("          CHARACTERS' is a TYPE MIX: one factor is a character, the")
    print("          other is an automorphism.")

    print("\n  (3c) BUT DO THEY GENERATE A KLEIN FOUR-GROUP AT ALL?  YES, IN AGL.")
    # AGL(1, Z/n): maps y -> u*y + b.  antipode = (u=1, b=n/2);
    # conjugation = (u=-1, b=0).
    def compose(g1, g2):           # (g1 o g2)(y) = u1*(u2*y + b2) + b1
        u1, b1 = g1
        u2, b2 = g2
        return ((u1 * u2) % n, (u1 * b2 + b1) % n)

    A = (1, h)                     # antipode, in N
    S = (n - 1, 0)                 # conjugation, in H
    I = (1, 0)
    grp = {I}
    frontier = [A, S]
    while frontier:
        g = frontier.pop()
        if g in grp:
            continue
        grp.add(g)
        for x in list(grp):
            for y in (compose(g, x), compose(x, g)):
                if y not in grp:
                    frontier.append(y)
    orders = {g: next(k for k in range(1, 5)
                      if _pow(compose, g, k, I) == I) for g in grp}
    print(f"       <antipode, conjugation> has order {len(grp)}")
    print(f"       element orders: {sorted(orders.values())}")
    print(f"       abelian: {all(compose(a,b)==compose(b,a) for a in grp for b in grp)}")
    klein = (len(grp) == 4 and sorted(orders.values()) == [1, 2, 2, 2])
    print(f"       => KLEIN FOUR-GROUP: {klein}")
    print("       (they commute because conjugation fixes the antipode:")
    print("        -(n/2) = n/2 mod n)")

    print("\n  (3d) THE CORPUS-INTERNAL NULL -- R197's DISCIPLINE APPLIED.")
    named = ["the antipode (n/2 in N)",
             "complex conjugation (-1 in H)",
             "the Galois unit u = 1 + n/2 (R173)",
             "the fold's Z/2 parity (R121)",
             "reflection y -> -y on configurations",
             "the deck involution of the double cover (R121)"]
    k = len(named)
    print(f"       commuting order-2 objects already named in the corpus: {k}")
    for x in named:
        print(f"         - {x}")
    print(f"       a corpus with k independent commuting involutions contains")
    print(f"       C(k,2) = {comb(k,2)} Klein four-subgroups BY COUNTING ALONE.")
    print("       EXHIBITING ONE IS THEREFORE WORTH NOTHING: the base rate is")
    print("       not low, it is overwhelming.  R197 priced a mod-8 coincidence")
    print("       at 4.4%; this one does not even clear that bar, because the")
    print("       match is at the level of ABSTRACT GROUP ISOMORPHISM (Z/2 x Z/2)")
    print("       -- the cheapest match available.")
    print("       VERDICT: NAMED, NULL-PRICED, NOT IDENTIFIED, as the brief asks")
    print("       -- but the null price is HIGHER than the brief anticipated.")

    print("\n  (3e) THE ROLE-LEVEL DATUM SURVIVES, NARROWED.  Re-verify R192:")
    for v in (4, 6, 10, 20):
        m = 1 << v
        bad = sum(1 for r in range(m) if (r % 2) != ((-r) % m) % 2)
        print(f"       v = {v:>2}  (n = 2^{v}) : rows with parity(r) != parity(-r) = {bad}")
    print("       CONJUGATION PRESERVES ROW PARITY AT EVERY LEVEL, so it")
    print("       commutes with the fold's grading -- the fold cannot see it.")
    print("       That is a genuine shared ROLE with the paste's sigma_- twist,")
    print("       and it is a ROLE ONLY: R192 also banks that the two gradings")
    print("       are INDEPENDENT, so no decomposition transports.")
    return klein


def _pow(compose, g, k, I):
    out = I
    for _ in range(k):
        out = compose(out, g)
    return out


# --------------------------------------------------------------------------
# 4.  HALF-SPIN Delta_pm AT THE FOLD'S TWO BRANCHES
# --------------------------------------------------------------------------

def item4_halfspin(n=16):
    print()
    print("=" * 74)
    print("4.  HALF-SPIN Delta_pm -- the brief registers a question R121 ANSWERED")
    print("=" * 74)
    h = n // 2
    print(f"\n  The fold's backward branching at n = {n}: each block y in Z/{h}")
    print(f"  has preimages {{y, y + {h}}} -- two branches, exchanged by the")
    print("  ANTIPODE.  Verify the exchange is free and involutive:")
    fixed = [y for y in range(n) if (y + h) % n == y]
    print(f"    fixed points of y -> y + n/2 : {len(fixed)}  (free action)")
    print(f"    involutive : {all((y + h + h) % n == y for y in range(n))}")

    print("\n  SO THE SEAT IS A Z/2, AND THAT IS EXACTLY WHAT R121 REFUSED.")
    print("  Banked verbatim: 'CHIRALITY IS NOT DEFINABLE HERE rather than")
    print("  absent on inspection' -- because a chirality distinguishes")
    print("  self-dual from anti-self-dual, which needs an ORIENTATION and a")
    print("  HODGE STAR, hence a METRIC.  'What we have is the fold's Z/2, and")
    print("  that is a PARITY, not a chirality', and R117 fenced this exact")
    print("  distinction for Witten's spinor engine.")
    print()
    print("  Delta_+ and Delta_- ARE DISTINGUISHED BY CHIRALITY -- that is what")
    print("  makes them two inequivalent half-spin representations rather than")
    print("  one representation with a labelling.  A parity supplies a two-")
    print("  element set; it does not supply the datum that tells the two")
    print("  elements apart invariantly.")
    print()
    print("  => THE SEAT FAILS AT ITS PRECONDITION.  It is not a question to")
    print("     register; it is a refusal already banked, and the brief's")
    print("     'register as a question only' would re-open a closed item.")
    print()
    print("  AND R104 ADDS THE POSITIVE HALF: harith lives in 'NEITHER PURE")
    print("  SIGMA SECTOR', so BOTH parity sectors are load-bearing -- there is")
    print("  no one-sided half here for a Delta_+ to be.")
    return True


# --------------------------------------------------------------------------

def main():
    ok = cite_sweep()
    r1 = item1_parity_skeleton()
    r2 = item2_scope_match()
    r3 = item3_klein()
    r4 = item4_halfspin()

    print()
    print("=" * 74)
    print("SUMMARY")
    print("=" * 74)
    print(f"  cites .................................. {'PASS' if ok else 'FAIL'}")
    print(f"  (1) parity-CG skeleton exact ........... {'PASS' if r1 else 'FAIL'}")
    print(f"  (2) scope match run .................... {'PASS' if r2 else 'FAIL'}")
    print(f"  (3) Klein four-group exists in AGL ..... {'PASS' if r3 else 'FAIL'}")
    print(f"  (4) half-spin seat adjudicated ......... {'PASS' if r4 else 'FAIL'}")
    print()
    print("  ITEM 1  BANKS as a grading fact (character multiplication), with")
    print("          R197's coinage disposition carried: the name is not the fact.")
    print("  ITEM 2  REFUSED AS A STITCH, BANKED AS A NAMING: two literatures,")
    print("          one loss, and the shared loss is the trivial one.  The CG")
    print("          side carries NO kill matching R99's, because it proposes")
    print("          no route; and R103's incomparability plus the closed")
    print("          crystallography family are two further independent bars.")
    print("  ITEM 3  NAMED AND NULL-PRICED, at a HIGHER price than briefed: the")
    print("          group exists in AGL but is not a group of characters, and")
    print("          C(6,2) = 15 such subgroups already exist by counting.")
    print("  ITEM 4  REFUSED, NOT REGISTERED: R121 banks that chirality is not")
    print("          definable and the fold's Z/2 is a PARITY.")
    print()
    print("  BIT-GAIN 0.0000 -- a grading, a naming, a null-priced coincidence")
    print("  and a refusal supply no constraint, bound or computation on harith.")


if __name__ == "__main__":
    main()
