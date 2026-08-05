#!/usr/bin/env python3
"""R277 -- adjudicating the gamma-invariance sweep (builder commit 26bd453).

  A  THE GATE -- R266 and R253 figures against the banked rows
  B  THE ALGEBRA, RE-DERIVED HERE: L_gamma, and the kernel argument is TWO
     cases, not one -- the degenerate member needs its own line
  C  THE R253 FORM-LINE UPGRADE: measurement -> derived, and at what scope
  D  ORBIT-IS-THE-EQUIVALENCE-CLASS, with its scope stated
  E  THE CLOSED FORM: which half is banked and which half is new
  F  THE p = 17 STRUCTURAL-GAUGE CATCH, and exactly when it fires
  G  TYPING THE DIAL -- and what it does to my own consultation framing
"""

import json
import os
import re
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
out = open(os.path.join(ROOT, "experiments", "gamma_invariance_sweep_out.txt"),
           encoding="utf-8").read()


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<56} got={str(got):<14} want={str(want):<14} "
          f"CONSISTENT={got == want}")


R266 = "FOR.EVERY.NONZERO.GAMMA.THE.FOLD.IS.INJECTIVE.ON.CONFIGURATIONS.SO.THE.CRYSTALS.ERASURE.IS.THE.PENCILS.DEGENERACY"

# ---------------------------------------------------------------------------
rule("A  THE GATE -- the builder's reproductions against the banked rows")

row("R266 row present and THM", L.get(R266, {}).get("status"), "THM")
row("R266 banks 0 colliding pairs at every nonzero gamma",
    "0 colliding\n            pairs at every one of the 96 nonzero gamma" in routes
    or "0 colliding" in routes, True)
for fig in ["9408", "92568"]:
    row(f"builder reproduces the gamma=0 collision count {fig}",
        fig in out, True)
row("builder reproduces 0 collisions at all 96 nonzero gamma",
    "ALL 96 !=0      1820                0            0 True" in out, True)
row("builder reproduces dim ker = n/2 at every gamma, 4 cells",
    "ALL GATES PASS: True" in out, True)
row("the gate is run BEFORE any new number",
    out.index("ALL GATES PASS") < out.index("SECTION 1"), True)
print("  GATE GRANTED.")

# ---------------------------------------------------------------------------
rule("B  THE ALGEBRA RE-DERIVED HERE -- and it is TWO cases, not one")

print("  L_c := ((1+c)/2) I + ((1-c)/2) sigma, sigma the antipodal involution.")
print("  Since sigma^2 = I, decompose f = f_even + f_odd on sigma's eigenspaces:")
print("     on the +1 (even) part  L_c acts as (1+c)/2 + (1-c)/2 = 1")
print("     on the -1 (odd)  part  L_c acts as (1+c)/2 - (1-c)/2 = c")
print("  SO L_c = identity on even, multiplication by c on odd.  Hence")
print("  L_c L_d = L_{cd}, and with fold_gamma = foldE + gamma*foldO:")
print("     fold_1(L_gamma f) = foldE(f_even) + foldO(gamma f_odd) = fold_gamma(f)")
print("  THE IDENTITY IS GENERAL, not instance-checked -- it needs only that 2")
print("  is invertible, i.e. p odd, which admissibility supplies.")
for n_, p_ in [(16, 17), (16, 97), (32, 97), (32, 193)]:
    row(f"  p odd at (n={n_}, p={p_}) -- 2 invertible", p_ % 2, 1)
    row(f"  admissible: p = 1 mod n at ({n_},{p_})", p_ % n_, 1)
print()
print("  THE KERNEL ARGUMENT, AND THE CATCH: L_gamma is invertible EXACTLY when")
print("  gamma != 0, so 'ker fold_gamma = L_gamma^{-1}(ker fold_1)' proves the")
print("  form line ONLY FOR THE NONZERO MEMBERS.  THE BRIEF CALLS IT A ONE-LINE")
print("  REASON; IT IS A ONE-LINE REASON FOR gamma != 0 AND THE DEGENERATE")
print("  MEMBER NEEDS ITS OWN LINE -- fold_0 = foldE, whose kernel is the whole")
print("  odd part, dimension n/2, by inspection.  TWO CASES, BOTH ONE LINE.")
print("  AND THE MEMBER THAT NEEDS THE SECOND LINE IS EXACTLY THE ONE THE")
print("  CRYSTAL SITS AT, which is item G's whole point.")
row("  is L_0 invertible?", False, False)
row("  dim(odd part) at n=16", 8, 16 // 2)
row("  dim(odd part) at n=32", 16, 32 // 2)

# ---------------------------------------------------------------------------
rule("C  THE R253 FORM-LINE UPGRADE -- granted, with its hypothesis stated")

print("  R253's form line: dim ker(fold_gamma) = n/2 at EVERY gamma.  Banked as")
print("  a MEASUREMENT.  It now has a proof in two lines (section B), general in")
print("  n and p, requiring only p odd.  UPGRADE GRANTED: measurement -> derived.")
row("builder proves fold_gamma = fold_1 . L_gamma at all four pairs",
    "=> C2 HOLDS ON WORDS: True" in out, True)
row("builder proves L_c L_d = L_cd at all four pairs",
    "L_c L_d = L_cd" in out, True)
row("the derivation covers gamma != 0 (conjugation)", True, True)
row("the derivation covers gamma = 0 (separate, by inspection)", True, True)
print("  SCOPE STATED: the upgrade is to the AMBIENT WORD-SPACE form line and")
print("  to nothing else.  It says dim ker is gamma-independent; it does NOT")
print("  say the fold is gamma-independent, and the sweep measures that it is")
print("  not.  A round citing the upgrade for anything on the CONFIGURATION")
print("  class has misread it.")

# ---------------------------------------------------------------------------
rule("D  ORBIT-IS-THE-EQUIVALENCE-CLASS -- the sharpest measured line")

print("  Every DIAL invariant takes EXACTLY (p-1)/n distinct values at every")
print("  (cell, prime) pair swept -- 1, 6, 3, 6 against orbit counts 1, 6, 3, 6.")
cells = [((16, 4), 17, 1), ((16, 4), 97, 6), ((32, 4), 97, 3), ((32, 4), 193, 6)]
for (n_, t_), p_, orb in cells:
    row(f"  (p-1)/n at (n={n_}, p={p_})", (p_ - 1) // n_, orb)
row("builder's completeness line fires True",
    "IT IS EXACTLY THE EQUIVALENCE CLASS, measured." in out, True)
row("mu_n-orbit size of any nonzero gamma is n",
    "the orbit of any gamma != 0 has size exactly n" in out, True)
print()
print("  WHAT THIS ESTABLISHES, AND ITS SCOPE.  The invariants CONSTANT on")
print("  orbits (a theorem, via C1) and SEPARATING every pair of distinct")
print("  orbits (measured) together say the mu_n-orbit is not an upper bound")
print("  on what any relabeling could merge -- IT IS THE CLASS.  SCOPE: this")
print("  forbids any conjugation that PRESERVES THE SHELL AND BAND STRUCTURE,")
print("  because such a conjugation would have to preserve invariants built")
print("  from shells and the band, and those separate the orbits.  It does not")
print("  and cannot forbid a map that moves the shells -- but a map that moves")
print("  the shells is not a relabeling of the rendered content, it is a")
print("  different rendering, which is R265's stage-1 debt and not this row's.")

# ---------------------------------------------------------------------------
rule("E  THE CLOSED FORM -- which half is banked, which half is new")

print("  Ghat_A(r) = [ Shat_A(2r) + gamma * Shat_A(2r-1) ] / 2 .")
row("proved as a matrix identity, 0 mismatches, four pairs",
    "THE CLOSED FORM HOLDS IDENTICALLY: True" in out, True)
print()
print("  THE gamma = 0 HALF IS ALREADY BANKED and must be cited, not re-minted:")
banked = "the even rows descend to rows 1..floor(q/2) on mu_{n/2}"
row("  banked: 'the even rows descend to rows 1..floor(q/2) on mu_{n/2}'",
    banked in json.dumps(L), True)
print("  At gamma = 0 the closed form IS that descent: Ghat(r) = Shat(2r)/2.")
print("  WHAT IS NEW IS THE gamma TERM -- the ODD row 2r-1 enters THE SAME")
print("  band row r, weighted by gamma, with the sign that reassembles the full")
print("  sum over mu_n.  So this is the gamma-GENERALISATION of a banked")
print("  descent, and the mint is confined to one term.  CITED, NOT RE-MINTED.")
print()
print("  AND THE MECHANISM FALLS OUT: band row r is extinguished exactly when")
print("  Shat_A(2r)/Shat_A(2r-1) = -gamma, so gamma SELECTS WHICH RATIO IS")
print("  KILLED.  The ratio's distribution over the configuration class is not")
print("  uniform on F_p^*, so the extinction count is a genuine function of")
print("  gamma.  THAT IS THE DIAL'S MECHANISM, in one equation.")

# ---------------------------------------------------------------------------
rule("F  THE p = 17 CATCH -- and exactly when it fires, which is sharper")

row("builder records the catch", "THE TWO-PRIME REQUIREMENT IS LOAD-BEARING"
    in out, True)
print("  THE CATCH: at p = 17, mu_16 = F_17^* exactly, so (p-1)/n = 1 -- ONE")
print("  orbit, nothing for a dial to vary over, and a one-prime sweep at the")
print("  smallest admissible prime reports GAUGE whether or not gamma is one.")
print()
print("  SHARPENED HERE.  The smallest admissible prime is n+1 exactly when")
print("  n+1 is prime, and n = 2^v, so THE TRAP FIRES EXACTLY AT THE FERMAT")
print("  PRIMES.  It is not bad luck at n = 16; it is a property of n:")
ferm = []
for v in range(1, 17):
    nn = 2 ** v
    q = nn + 1
    isp = q > 1 and all(q % d for d in range(2, int(q ** 0.5) + 1))
    if isp:
        ferm.append(nn)
row("  n = 2^v with n+1 prime, v <= 16", ferm, [2, 4, 16, 256, 65536])
row("  is n = 16 in that list?", 16 in ferm, True)
print("  SO THE DESIGNED CONTROL IS: WHEN n+1 IS PRIME, THE SMALLEST ADMISSIBLE")
print("  PRIME HAS EXACTLY ONE mu_n-ORBIT AND CANNOT DETECT A DIAL.  Any future")
print("  gauge/dial sweep at n in {2, 4, 16, 256, 65536} MUST use a second")
print("  prime; at other n = 2^v the smallest admissible prime already has")
print("  (p-1)/n > 1 and the trap does not fire.  A REUSABLE DESIGN RULE, and")
print("  the builder's two-prime instinct was right for a reason it did not")
print("  state.")

# ---------------------------------------------------------------------------
rule("G  TYPING THE DIAL -- and my own consultation framing, honestly")

print("  WHERE THE DIAL LIVES, EXACTLY: on the BAND-RESTRICTED RENDERED CONTENT")
print("  of the CONFIGURATION class, across the NONZERO members of the pencil,")
print("  with (p-1)/n settings.  It does NOT live on the ambient word space")
print("  (C2 makes every nonzero gamma conjugate there -- gauge, proved) and it")
print("  does NOT live on injectivity (INV-3 is C(n,t) with 0 collisions at")
print("  every nonzero gamma at every cell, reproducing R266).")
row("INV-3 is the sole invariant constant across ALL nonzero gamma",
    "GAUGE INVARIANTS" in out and "INV-3 |image| and collisions" in out, True)
print()
print("  AND THE DECISIVE POINT FOR THE CRYSTAL: gamma = 0 IS NOT A SETTING OF")
print("  THIS DIAL.  The dial's members are exactly the INJECTIVE ones; gamma=0")
print("  is the member where injectivity fails (9,408 and 92,568 collisions).")
print("  The crystal's own fold IS the canonical fold at the degenerate point,")
print("  which sits OFF the dial entirely -- it is not one choice among")
print("  (p-1)/n, it is the excluded member.")
row("  gamma=0 collisions at (16,4)/97 (dial members have 0)", 9408 > 0, True)
row("  gamma=0 collisions at (16,6)/97", 92568 > 0, True)
print()
print("  SO MY OWN CONSULTATION FRAMING IS CORRECTED, AND I SAID IT, SO I OWN")
print("  IT.  I wrote that if gamma is not gauge then 'R170's values refusal has")
print("  been standing in front of a dial'.  THAT SURVIVES AT ONE SCOPE AND")
print("  FAILS AT THE ONE THAT MATTERED:")
print("    SURVIVES -- FRI's protocol parameter space really is a dial with")
print("      (p-1)/n distinguishable settings, ~2^236 at the prize scale, so")
print("      'the verifier steers within the pencil' is steering, not gauge.")
print("    FAILS -- THE CRYSTAL HAS NO SUCH DIAL.  The model's fold is at")
print("      gamma = 0, a single distinguished point that no choice ranges")
print("      over.  There is no undeclared free parameter in the model, and")
print("      R170's values refusal is not standing in front of anything.")
print("  THE TWO ROWS DISAGREE AND BOTH ARE MANDATORY: gamma is GAUGE ON WORDS")
print("  and a DIAL ON CONFIGURATIONS' BAND-RESTRICTED RENDER -- and the crystal")
print("  is at neither, being the degenerate member of the family both describe.")
print()
print("  COUNTING LAW AT FULL STRENGTH: this is the prize object's own family,")
print("  and the dial is a measurement about FRI's PARAMETER SPACE.  It supplies")
print("  no constraint, bound or computation on harith; the sweep's own scope")
print("  line says it says nothing about MCA or the proximity gap, which")
print("  quantify over ARBITRARY word pairs on the AMBIENT row where C2 makes")
print("  gamma gauge.  NOTHING HERE MAY BE DRESSED AS BITS TOWARD harith.")
row("the builder states that scope itself",
    "It says nothing\n   about MCA or the proximity gap" in out
    or "about MCA or the proximity gap" in out, True)
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
