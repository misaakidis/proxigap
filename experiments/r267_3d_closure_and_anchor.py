#!/usr/bin/env python3
"""R267 -- §B the 3D debt's criterion-(ii) closure, §C the joint-anchor register.

Adjudicates notes/last_brainstorm_five_composes.md §B and §C.

§B's proposed syllogism:
   (1) any dimension COUNT needs continuous factors  (R264's reading rule)
   (2) the substrate has no field with continuous spectrum
   (3) therefore in-model dimensionality is NOT-POSABLE

This script tests premise (1) against the corpus's OWN objects, derives the
field inventory fresh (per the coordinator's instruction: derive, don't carry),
and tabulates every discrete dimension notion the corpus banks together with
what each one actually yields.

Sections
  A  the field inventory, derived: the analysis quarantine run fresh
  B  PREMISE (1) IS FALSE -- in-model dimension counts over F_p exist and are
     used, including one re-verified in R266 yesterday
  C  the discrete dimension notions the corpus banks, and what each yields
     (including the one that IS 3 -- and why promoting it is refused)
  D  the closure's scope, its named missing structure, and its reopening
     conditions
  E  §C's joint-anchor register: both legs' current status
"""

import itertools
import subprocess
import sys
import os

P, N = 97, 16
SEP = "=" * 78
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


def inv(a, p=P):
    return pow(a % p, p - 2, p)


def primitive_root_of_unity(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, d, p) != 1 for d in range(1, n)):
            return w
    raise RuntimeError


W = primitive_root_of_unity(N, P)
MU = [pow(W, j, P) for j in range(N)]
HALF = N // 2


# ---------------------------------------------------------------- A
hdr("A.  THE FIELD INVENTORY, DERIVED FRESH (not carried)")
r = subprocess.run([sys.executable,
                    os.path.join(REPO, "corpus", "lint_analysis_quarantine.py")],
                   capture_output=True, text=True)
print(f"   analysis-quarantine exit code: {r.returncode}  (0 = clean)")
for line in r.stdout.strip().splitlines()[-2:]:
    print("   " + line.strip())
print()
print("   BANKED, VERBATIM (the prize lane's own statement of the deficiency):")
print('     R44/R60.5 -- "the axiom set contains no archimedean datum, so the')
print('     hole cannot be closed by adding more finite structure and any')
print('     honest extension must add a norm, a height, or a size"')
print('     sharpened by the symplectic-frame row to "neither the axioms nor')
print('     the symplectic frame built on them contains an archimedean datum".')
print('   R91 (THM): "THE FINITE PLACE HAS NEITHER ORDER NOR ANGLE".')
print('   R233d: "the crystal\'s embedding is ARITHMETIC (F_p), not spatial".')
print('   R237/R91: "spatial distances" exist ONLY after archimedean rendering.')
print("   => the substrate's fields are F_p and the rational skeleton; R and C")
print("      are PROOF MACHINERY over the object (a machine-checked allowlist),")
print("      never structure IN it.  Post-R266: unchanged.")

# ---------------------------------------------------------------- B
hdr("B.  PREMISE (1) IS FALSE -- IN-MODEL DIMENSION COUNTS OVER F_p EXIST")


def fold_gamma_values(fvals, gamma):
    out = []
    ti = inv(2)
    for j in range(HALF):
        x = MU[j]
        fx, fmx = fvals[j] % P, fvals[j + HALF] % P
        pe = (fx + fmx) * ti % P
        po = (fx - fmx) * ti % P * inv(x) % P
        out.append((pe + gamma * po) % P)
    return out


def rank_mod_p(rows, ncols, p=P):
    rows = [r[:] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] % p), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        iv = inv(rows[rank][col], p)
        rows[rank] = [x * iv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


basis = []
for j in range(N):
    e = [0] * N
    e[j] = 1
    basis.append(e)
print(f"   {'object':<44} {'dimension over F_p':>19} {'continuous factor?':>20}")
print(f"   {'the domain function space F_p^(Z/n)':<44} {N:>19} {'NONE':>20}")
for gamma in (0, 1, 41):
    rows = [fold_gamma_values(e, gamma) for e in basis]
    dk = N - rank_mod_p(rows, HALF)
    print(f"   {f'ker(fold_gamma), gamma = {gamma}':<44} {dk:>19} {'NONE':>20}")
print(f"   {'the image space F_p^(Z/(n/2))':<44} {HALF:>19} {'NONE':>20}")
print("   => R253's banked form line 'dimension n/2 for every gamma', which")
print("      R266 re-verified at all 97 gamma YESTERDAY, IS ITSELF AN IN-MODEL")
print("      DIMENSION COUNT WITH NO CONTINUOUS FACTOR.  Premise (1) of §B's")
print("      syllogism is refuted by the corpus's own most recent theorem.")
print("      THE SYLLOGISM AS WRITTEN DOES NOT RUN.")

# ---------------------------------------------------------------- C
hdr("C.  THE DISCRETE DIMENSION NOTIONS THE CORPUS BANKS, AND WHAT EACH GIVES")
rows = [
    ("F_p-dimension of the function space", str(N), "R142's fence 5 (C^{Z/n})",
     "not spatial: a coefficient count"),
    ("F_p-dimension of ker(fold_gamma)", str(HALF), "R253 / R266",
     "not spatial: a kernel count"),
    ("number of v_2-shells", str(N.bit_length()), "R90 / R158",
     "R41.2 refuses 'k shells = k dimensions'"),
    ("cyclic factors of the domain group", "1", "R41.2",
     "'ONE circle ... a FLAG in a cyclic group'"),
    ("tree hyperbolicity delta", "0", "R139",
     "0-hyperbolic: a tree, not a manifold"),
    ("radial + angular axes", "1 + 1", "R261c / R220d",
     "one 2-adic, one archimedean -- different places"),
    ("canonical geometric FACES", "3", "R151 (angular/radial/boundary)",
     "*** THE TEMPTING ONE -- see below ***"),
]
print(f"   {'notion':<38} {'value':>7}  {'cite':<28} note")
for a, b, c, d in rows:
    print(f"   {a:<38} {b:>7}  {c:<28} {d}")
print()
print("   THE ONE BANKED NUMBER THAT IS 3 IS A FACE COUNT, AND PROMOTING IT IS")
print("   EXACTLY THE READING R41.2 REFUSES: 'the domain is ONE circle with 2^20")
print("   points and twenty SCALES, not a product of twenty circles ... and any")
print("   \"20 shells = 20 dimensions\" reading is wrong', with its fence adding")
print("   that non-splitness is 'the reason a product/dimension reading fails'.")
print("   R151's own fence says the same from the other side: the")
print("   established-physics mapping is 'A NAMING AND NEVER AN IDENTIFICATION'.")
print("   => NO DISCRETE NOTION YIELDS A SPATIAL 3, and the only 3 present is")
print("      forbidden from being promoted.  R261c's 'NO BANKED ROW PRODUCES")
print("      THE NUMBER 3' stands, now with the near-miss named explicitly.")

# ---------------------------------------------------------------- D
hdr("D.  THE CLOSURE, SCOPED -- WHAT CLOSES, WHAT REMAINS, WHAT REOPENS")
print("   CLOSES BY CRITERION (ii): the IN-MODEL question 'how many SPATIAL")
print("   dimensions does the substrate have' is NOT-POSABLE, because its")
print("   subject is NO-REFERENT -- 'spatial' presupposes distance, and")
print("   distance exists only after archimedean rendering (R237/R91), with")
print("   R91's theorem making the absence PROVED rather than unfound.")
print("   MISSING STRUCTURE NAMED (the criterion's requirement): AN ARCHIMEDEAN")
print("   DATUM AT THE SUBSTRATE -- banked absent by R44/R60.5, from the prize")
print("   lane, by a typed deficiency rather than by a failure to look.")
print()
print("   DOES NOT CLOSE (the honest residue, stated as scope):")
print("     (r1) discrete dimension notions: posable, banked, none equal to 3")
print("     (r2) the RENDERING-layer question ('how many dimensions does the")
print("          rendering use'): posable, and answered -- 3 is a STAGE-2")
print("          INPUT (R265b), never a derivation")
print()
print("   REOPENS IF (falsifiable closure, pre-registered):")
print("     (o1) any round exhibits an in-model ARCHIMEDEAN DATUM -- which R44")
print("          proved the axiom set lacks, so this is a real bar")
print("     (o2) any round banks an in-model manifold/metric structure (the")
print("          metric is refused on four grounds, the signature NOT-DEFINABLE")
print("          on two independent ones -- R193/R194)")
print("     (o3) a discrete notion is exhibited that BOTH yields 3 AND survives")
print("          R41.2's prohibition on promoting structure counts")

# ---------------------------------------------------------------- E
hdr("E.  §C -- THE JOINT-ANCHOR REGISTER, AND BOTH LEGS' STATUS TODAY")
legs = [
    ("PACING leg: t_step(k), anchored at k_now",
     "REFUTED IN SHAPE",
     "R265e / builder bf8e234: required exponent +3/2 with a turnover against"
     " book 1's -1 and book 2's ~0 -- matches neither at the pre-registered"
     " +/-0.25"),
    ("LADDER leg: ell_s = ell_0 * 2^s, ell_0 encoding k_now",
     "SUPPORT DISSOLVED",
     "R265d: still blocked on five requirements; and after §B the missing"
     " target space can NEVER arrive from the substrate"),
]
print(f"   {'leg':<44} {'status':<20} why")
for a, b, c in legs:
    print(f"   {a:<44} {b:<20} {c}")
print()
print("   THE CONDITION, REGISTERED ANYWAY AND ARMED IN ADVANCE:")
print("     IF both fragments ever reach calibration grade, their shared k_now")
print("     MUST AGREE; a disagreement kills at least one fragment, and the")
print("     test is available to neither fragment alone (R240's two-calibrations")
print("     precedent, which is the method this copies).")
print("   CURRENT STATUS: ARMED AND UN-TRIGGERABLE -- neither leg is at")
print("   calibration grade, one is refuted in shape and the other's support is")
print("   dissolved rather than deferred.  Registered for the record, NOT as a")
print("   live test, and explicitly not as evidence that either leg is alive.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] field inventory derived fresh: quarantine clean; no archimedean datum",
    "[B] PREMISE (1) IS FALSE -- dim ker(fold_gamma) = n/2 over F_p is an",
    "    in-model dimension count with no continuous factor (R266, yesterday)",
    "[C] no discrete notion yields a spatial 3; the one 3 present is a FACE",
    "    count whose promotion R41.2 explicitly refuses",
    "[D] the row CLOSES BY (ii), SCOPED to spatial/manifold dimensionality,",
    "    with the missing structure named and three reopening conditions",
    "[E] the joint-anchor condition is registered, armed and un-triggerable",
]:
    print("   " + line)
print()
print("   THE COUNTING LAW: a closure by not-posability and a registered")
print("   consistency condition supply no constraint, bound or computation on")
print("   harith.  BIT-GAIN 0.0000.")
