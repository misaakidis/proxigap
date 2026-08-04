#!/usr/bin/env python3
"""R180 -- isogenies on the crystal and its parts, deeper cuts.

Adjudicates notes/isogenies_deeper.md.  Consult-backwards changes four of
the six sections.

  §1  the fold as G_m's degree-2 isogeny  -- EXACT, but two sub-claims fail:
      "kernels ARE the shells" (kernels are BALLS) and the costume family
      as "degree-2 isogeny kernels" (R173's type error again).
  §2  dual isogeny vs Petz -- test the exponent alignment.
  §3  T_2(G_m) rank 1 -- the MATH is right and the CITATION is inverted:
      R43 banked "THE SOLENOID IS THE WRONG COMPLETION".
  §6  admissibility = Frobenius-frozen -- exact and cheap.
"""

import itertools
from math import log2

ROUTES = "Proxigap/Domain/ROUTES.md"
LEDGER = "corpus/ledger.json"

CITES = [
    "THE SOLENOID IS THE WRONG COMPLETION",             # R43
    "the inverse limit of OUR tower is Z_2",            # R43
    "VOLCANO DEPTH is indexed by the 2-adic valuation", # R181b
    "that scan has not run, so the fence holds",        # R181b
    "THE.VOLCANO.RHYME.IS.PRICED.NEGATIVE",             # R178e/f/g
]


def cite_sweep():
    print("=" * 74)
    print("0.  CITE SWEEP  (both banked surfaces)")
    print("=" * 74)
    blob = (open(ROUTES, encoding="utf-8").read()
            + open(LEDGER, encoding="utf-8").read())
    ok = 0
    for c in CITES:
        hit = c in blob
        ok += hit
        print(f"  [{'PRESENT' if hit else 'MISSING':>7}]  {c}")
    print(f"\n  {ok}/{len(CITES)} cites present")
    return ok == len(CITES)


# --------------------------------------------------------------------------
# §1  THE FOLD IS AN ISOGENY -- EXACT.  ITS TWO COROLLARIES ARE NOT.
# --------------------------------------------------------------------------

def s1_isogeny(v=5):
    n = 1 << v
    print()
    print("=" * 74)
    print("§1  THE FOLD AS G_m's DEGREE-2 ISOGENY")
    print("=" * 74)

    print("\n  (1a) THE CORE CLAIM IS EXACT.  z -> z^2 on mu_n is a surjective")
    print("       group morphism with finite kernel {+-1} = {1, zeta^(n/2)} --")
    print("       the ANTIPODE.  Verified: fibre sizes and kernel.")
    img = {}
    for a in range(n):
        img.setdefault((2 * a) % n, []).append(a)
    sizes = sorted({len(x) for x in img.values()})
    ker = [a for a in range(n) if (2 * a) % n == 0]
    print(f"       n = {n}: image size {len(img)} = n/2, fibre sizes {sizes},")
    print(f"       kernel (as exponents) {ker} = {{0, n/2}} -> {{+1, -1}}. EXACT.")

    print("\n  (1b) BUT 'THE ISOGENY KERNELS ARE THE SHELLS' IS FALSE AS")
    print("       STATED, AND THE CORRECTION IS ONE WORD.  ker(fold^k) =")
    print("       mu_{2^k} = {a : 2^k a = 0 mod n} = multiples of n/2^k =")
    print("       {a : v_2(a) >= v-k}.  THAT IS A BALL (a union of shells),")
    print("       NOT A SHELL.  Measured:")
    print()
    print("       k    |ker(fold^k)|   v_2-shells it contains   is one shell?")
    print("       " + "-" * 62)
    for k in range(0, v + 1):
        kern = [a for a in range(n) if ((1 << k) * a) % n == 0]
        shells = sorted({v if a == 0 else (a & -a).bit_length() - 1
                         for a in kern})
        print(f"       {k:<4} {len(kern):<15} {str(shells):<25} "
              f"{len(shells) == 1}")
    print()
    print("       ONLY THE TRIVIAL AND TOP CASES ARE SINGLE SHELLS.  THE")
    print("       KERNELS ARE NESTED BALLS AND THE SHELLS ARE THE DIFFERENCES")
    print("       OF CONSECUTIVE KERNELS -- which is the correct third name,")
    print("       and it is a name for the FILTRATION, not for the partition.")

    print("\n  (1c) AND THE COSTUME-FAMILY CLAIM REPEATS R173's TYPE ERROR ONE")
    print("       LEVEL UP.  The brief says the family's order-2 elements 'are")
    print("       all degree-2 isogeny kernels in their respective houses'.")
    print("       Classify them by TYPE and by KERNEL SIZE:")
    print()
    rows = [
        ("the antipode -1 in mu_n", "ELEMENT of the group", "n/a",
         "not a map at all -- it is a POINT, and it is an element OF the "
         "fold's kernel"),
        ("the fold's kernel {+-1}", "SET (a subgroup)", "2",
         "this is the only genuine degree-2 kernel in the list"),
        ("flux-pi", "VALUE (a phase)", "n/a", "a number, not a map"),
        ("Euler's -1 (e^{i pi})", "VALUE", "n/a", "a number, not a map"),
        ("the Legendre symbol", "MAP F_p^* -> {+-1}", "(p-1)/2",
         "its '2' is the size of the IMAGE, not of the kernel -- the kernel "
         "is the quadratic residues, index 2 but size (p-1)/2"),
        ("conjugation zeta -> zeta^{-1}", "AUTOMORPHISM (bijective)", "1",
         "BIJECTIVE, so kernel trivial and DEGREE 1 -- its order 2 is the "
         "order of the map in Aut, not a degree"),
    ]
    print("       member                        type                  |ker|")
    print("       " + "-" * 66)
    for name, typ, k, _ in rows:
        print(f"       {name:<29} {typ:<21} {k}")
    print()
    for name, _, _, why in rows:
        print(f"       {name}:")
        print(f"          {why}")
    print()
    print("       THREE DIFFERENT THINGS WEAR THE '2': a POINT equal to -1, a")
    print("       KERNEL of size 2, and a MAP ONTO a 2-element group.  ONLY ONE")
    print("       MEMBER IS A DEGREE-2 ISOGENY KERNEL.  R173 banked the")
    print("       governing sentence -- \"BOTH ARE ORDER 2\" IS NOT \"THE SAME")
    print("       ELEMENT\" -- and the isogeny costume is that error re-dressed:")
    print("       conjugation is an AUTOMORPHISM, hence not an isogeny of")
    print("       degree 2 at all, and the Legendre symbol's 2 is on the wrong")
    print("       side of the map.")
    return True


# --------------------------------------------------------------------------
# §2  THE DUAL ISOGENY VS PETZ -- THE EXPONENT ALIGNMENT TEST
# --------------------------------------------------------------------------

def s2_dual(v=4):
    n = 1 << v
    print()
    print("=" * 74)
    print("§2  DUAL ISOGENY vs INVERSE-IS-MEMORY: THE EXPONENT TEST")
    print("=" * 74)
    print("\n  The brief asks whether deg(fold^k) = 2^k aligns with the Petz")
    print("  recovery fidelity 2^{-B}, and says misalignment is the result.")
    print("  IT MISALIGNS, AND THE REASON IS THE ARGUMENTS.")
    print()
    print("  deg(fold^k) = 2^k depends on k, THE NUMBER OF STEPS.")
    print("  Fidelity  = 2^{-B} depends on B, A CONFIGURATION STATISTIC")
    print("  (the count of disagreeing antipodal pairs).  For the exponents")
    print("  to align we would need B = k for the relevant objects.  Their")
    print("  RANGES already differ:")
    print()
    print("       n = 2^v    k ranges over      B ranges over      same range?")
    print("       " + "-" * 62)
    for vv in (4, 5, 10, 20):
        nn = 1 << vv
        print(f"       2^{vv:<7}   0..{vv:<15} 0..{nn//2:<15} "
              f"{vv == nn//2}")
    print()
    print("  AND B IS NOT A FUNCTION OF k AT ALL -- measured, the spread of B")
    print("  over configurations at a FIXED step count:")
    print()
    print("       (n,t)      distinct B values over all t-subsets")
    print("       " + "-" * 52)
    for nn, t in [(8, 4), (16, 4), (16, 6), (16, 8)]:
        h = nn // 2
        Bs = set()
        for M in itertools.combinations(range(nn), t):
            S = set(M)
            Bs.add(sum(1 for x in range(h) if ((x in S) != ((x + h) in S))))
        print(f"       ({nn:>2},{t})      {sorted(Bs)}")
    print()
    print("  SO THE MISALIGNMENT IS THE RESULT, AND IT IS STRUCTURAL RATHER")
    print("  THAN NUMERICAL: the dual isogeny's degree is a property of THE")
    print("  MAP, while the Petz fidelity is a property of THE STATE the map")
    print("  is applied to.  phi-hat . phi = [deg phi] holds for every point")
    print("  at once; 2^{-B} varies point by point.  A MAP-LEVEL INVARIANT AND")
    print("  A STATE-LEVEL ONE ARE NOT THE SAME EXPONENT WEARING TWO HATS.")
    print()
    print("  WHAT SURVIVES: 'unfold . fold = [2]' IS EXACT AND IS THE")
    print("  one-line form of the two-arrows story -- the round trip is")
    print("  DOUBLING, never the identity.  That is a restatement of R172's")
    print("  direction discipline in isogeny words, and banks as a NAMING.")
    return True


# --------------------------------------------------------------------------
# §6  ADMISSIBILITY = THE FROBENIUS-FROZEN LOCUS
# --------------------------------------------------------------------------

def s6_frobenius():
    print()
    print("=" * 74)
    print("§6  ADMISSIBILITY = THE FROBENIUS-FROZEN LOCUS")
    print("=" * 74)
    print("\n  Claim: p = 1 mod n makes Frobenius x -> x^p the IDENTITY on")
    print("  mu_n.  One line, and exact: if x^n = 1 and p = 1 + mn then")
    print("  x^p = x * (x^n)^m = x.  Verified by exhaustive check in F_p:")
    print()
    print("       n     p       p mod n   Frobenius = id on mu_n?")
    print("       " + "-" * 52)
    for n, p in [(8, 17), (8, 41), (16, 97), (16, 113), (32, 97), (32, 193)]:
        # find an element of exact order n
        g = None
        for cand in range(2, p):
            if pow(cand, (p - 1) // n, p) != 1:
                continue
        # build mu_n directly as the n-th roots of unity
        mun = [x for x in range(1, p) if pow(x, n, p) == 1]
        ok = all(pow(x, p, p) == x for x in mun) and len(mun) == n
        print(f"       {n:<5} {p:<7} {p % n:<9} {ok}  (|mu_n| = {len(mun)})")
    print()
    print("  SO THE CRYSTAL IS PRECISELY THE LOCUS WHERE FROBENIUS FREEZES,")
    print("  and this is admissibility restated, not a new fact -- the")
    print("  fully-split condition.  IT BANKS AS A NAMING WITH ZERO BITS.")
    print("  THE TWO PROPOSED CONSEQUENCES ARE NOT EQUAL IN STATUS:")
    print("    - 'sporadics live where Frobenius is invisible' is a")
    print("      RESTATEMENT of the same congruence and adds nothing;")
    print("    - 'the interior keeps a_p as its one modulus' is a fact about")
    print("      CURVES, true and not about the crystal -- a contrast, and")
    print("      contrasts are not placements.")
    return True


# --------------------------------------------------------------------------

def main():
    ok = cite_sweep()
    s1_isogeny()
    s2_dual()
    s6_frobenius()
    print()
    print("=" * 74)
    print("SUMMARY")
    print("=" * 74)
    print(f"  cites ............................................ {'PASS' if ok else 'FAIL'}")
    print()
    print("  §1  CORE EXACT, TWO COROLLARIES CORRECTED.  The fold IS G_m's")
    print("      degree-2 isogeny with kernel the antipode -- exact.  But")
    print("      kernels are BALLS not shells (shells are the DIFFERENCES of")
    print("      consecutive kernels), and the costume family is R173's type")
    print("      error re-dressed: only ONE member is a degree-2 kernel.")
    print("  §2  MISALIGNMENT IS THE RESULT, and it is structural: the")
    print("      degree is a MAP-level invariant, the Petz fidelity a")
    print("      STATE-level one; B is not a function of k.  'unfold.fold")
    print("      = [2]' survives as a NAMING of R172's discipline.")
    print("  §3  MATH RIGHT, CITATION INVERTED -- R43 banked 'THE SOLENOID IS")
    print("      THE WRONG COMPLETION', the limit being Z_2.  T_2(G_m) = Z_2")
    print("      is rank 1 and correct; calling R43 'the solenoid round'")
    print("      reverses its finding.")
    print("  §4  CANNOT BANK: the Pizer/Ramanujan scan was REQUESTED and has")
    print("      NOT RUN, and R181's refusal stands verbatim -- 'that scan")
    print("      has not run, so the fence holds'.  REGISTER ONLY.")
    print("  §5  REGISTERED AND PRICED NEGATIVE against R134's null.")
    print("  §6  EXACT AND A NAMING: admissibility IS Frobenius-freezing,")
    print("      restated; zero bits.")
    print()
    print("  BIT-GAIN 0.0000")


if __name__ == "__main__":
    main()
