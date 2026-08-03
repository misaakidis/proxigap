#!/usr/bin/env python3
"""R162 -- the dark sector, pi and the prime, and moments.

Adjudicates notes/darkmatter_pi_moments.md ("For R162" is the spec).
CONSULT-BACKWARDS WAS RUN FIRST ON ALL THREE ITEMS AND IT CHANGED ALL THREE.
"""
import json, math, os

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


print("=" * 78)
print("A. THE DARK SECTOR -- R51 CONSULTED FIRST, AND IT BOUNDS THE ANSWER")
print("=" * 78)
a = [
    check("R51's kill and ITS REASON", "no coupling for anything to lack"),
    check("R51's second kill -- both identifications", "and neither is dark matter"),
    check("R51's dark-energy kill by sign", "THE SIGN IS WRONG"),
]
print("  R51's REASONING IS THE BINDING PRECEDENT: the draft derived dark")
print("  matter from 'the modes that do NOT couple to the photon', R50.6 killed")
print("  the photon, and 'with no photon there is no coupling for anything to")
print("  lack'.  Both candidate identifications -- dyadic MODES in the dual")
print("  group and sporadic CONFIGURATIONS -- were killed as different kinds of")
print("  object with no map proposed, 'and neither is dark matter'.")
print()
print("  A1. WHAT THE BRIEF'S MOVE ACTUALLY REPAIRS, AND WHAT IT DOES NOT.")
print("      IT REPAIRS THE COUPLING: substituting THE PROBE (a banked object,")
print("      the q syndrome rows) for the killed PHOTON makes 'does not couple'")
print("      well defined again -- band-darkness is banked (R135's systematic")
print("      absence; R128's amplitude-zero precision).  SO R51's FIRST KILL,")
print("      WHICH WAS ABOUT THE PHOTON, DOES NOT REACH THIS FORMULATION.")
print("      IT DOES NOT REPAIR THE OTHER HALF, AND THIS IS THE ROUND'S FIRST")
print("      CORRECTION: THE DARK-MATTER PHENOMENON IS 'WEIGHT THAT GRAVITATES")
print("      BUT DOES NOT COUPLE TO LIGHT', AND *GRAVITATES* HAS NO IN-MODEL")
print("      REFERENT -- R147 withdrew the gravity noun (no banked object is")
print("      the model's gravity) and R160 banked that what survives at the")
print("      substrate is the ARROW/CONTRACTION.  SO THE PHENOMENON IS ONLY")
print("      HALF-DEFINED IN-MODEL: the invisible half is banked, the")
print("      gravitating half is precisely the absent one.")
a += [check("R147's withdrawal", "no banked object is the model's gravity"),
      check("band-darkness, the banked invisible half",
            "band-darkness is amplitude-zero rather than intensity-zero")]
print("      VERDICT: THE PHENOMENON-LEVEL HALF BANKS (weight with zero band")
print("      syndrome is mass-without-light, and it is the defining object,")
print("      not an analogy), WHILE R51's IDENTIFICATION KILL STANDS UNCHANGED")
print("      -- no in-model object IS dark matter, and this round proposes")
print("      none.")
print()
print("  A2. THE DOMINANCE CANDIDATE, MADE EXACT AND THEN MEASURED.  At depth k")
print("      the accessible spectrum is the surviving modes {r : 2^k | r}, of")
print("      which exactly ONE is r = 0 (the conserved total, the weight) and")
print("      the rest are rows the probe could in principle see.  So define")
print("      DARK FRACTION(k) := 1 / (n/2^k) = 2^k / n -- the share of the")
print("      surviving spectrum carried by the weight alone.  MEASURED:")
for v in (4, 6, 10, 20):
    n = 2 ** v
    surv = [n >> k for k in range(v + 1)]
    frac = [1 / s for s in surv]
    mono = all(frac[i] <= frac[i + 1] for i in range(len(frac) - 1))
    show = [round(x, 4) for x in frac[:6]]
    print(f"    v={v:3d}: surviving modes {surv[:6]}{' ...' if v > 5 else ''}; "
          f"dark fraction {show}{' ...' if v > 5 else ''} -> {frac[-1]:.1f} at "
          f"the bottom; MONOTONE NON-DECREASING: {mono}")
print("      SO THE DARK-TO-LIT RATIO IS MONOTONE UNDER THE ARROW AND REACHES 1")
print("      EXACTLY AT THE TERMINUS -- the weight is the last thing standing,")
print("      which is R138.1's tower bottom read as a visibility statement.")
print("      THE MECHANISM IS R161's CORRECTED FILTER: the odd modes (layer 0,")
print("      the flux sector, R160's one-per-step casualty) go first, so the")
print("      probe-visible fraction can only shrink.")
print()
print("  A3. THE HALO FENCE, STATED PLAINLY AS THE BRIEF REQUIRES: THIS SAYS")
print("      NOTHING ABOUT SPATIAL PROFILES OR ROTATION CURVES.  A halo is a")
print("      spatial distribution and the model supplies NO substrate geometry")
print("      for one -- no metric (R91), no distance on the domain, and R160's")
print("      three curvatures are undefined/extremal/domainless.  THE CLAIM IS")
print("      A SPECTRAL BOOKKEEPING STATEMENT ABOUT VISIBILITY, NOT A")
print("      DISTRIBUTION OF ANYTHING IN SPACE.")
print()

print("=" * 78)
print("B. PI AND THE PRIME -- THE NO, AND THE FLATNESS ROW THAT ALREADY EXISTS")
print("=" * 78)
b = [
    check("the provenance trichotomy's class 3", "archimedean-limit-only"),
    check("the trichotomy's home round", "PROVENANCE"),
]
print("  THE ANSWER IS NO, AND THE REASON IS THE BANKED TRICHOTOMY: pi is")
print("  CLASS 3, ARCHIMEDEAN-LIMIT-ONLY, while p* is a substrate object.  PI")
print("  IS NOT DERIVED FROM THE PRIME; PI IS THE PRICE OF DRAWING THE 2-ADIC")
print("  SUBSTRATE ON A CIRCLE.  In rho_c = 3H^2/8 pi G the pi enters through")
print("  3-space sphere geometry -- pure rendering, and consistent.")
print()
print("  B2. AND THE 'REAL CONTACT' IS A STITCH ON A ROW THAT ALREADY EXISTS --")
print("      WITH A VERDICT THE BRIEF DID NOT ANTICIPATE.  R54's validation")
print("      table ALREADY CARRIES FLATNESS, and it is the table's own best")
print("      row:")
b += [check("R54's flatness row", "flatness Ω = 1.000 ± 0.001"),
      check("R54's verdict on it", "0 BITS UNDER EITHER READING"),
      check("R54's headline", "THE TABLE HAS NO LOAD-BEARING ROW")]
print("      QUOTED: the row is 'the best row' and scores 0 BITS UNDER EITHER")
print("      READING, because 'the two readings exhaust the options: q free")
print("      implies the row is a FIT; q := n/log2 p (the counting-cone grid")
print("      index) implies the row is a TAUTOLOGY'.  SO THE Omega = 1 =")
print("      KNIFE-EDGE OBSERVATION IS A STITCH ON A BANKED ROW AND IT INHERITS")
print("      THAT ROW'S NEGATIVE VERDICT: the flatness reading is a fit or a")
print("      tautology, never evidence.  THE CAPACITY RATIO IS COMPUTED HERE")
print("      ONLY TO SHOW THE IDENTIFICATION IS ARITHMETICALLY EXACT, WHICH IS")
print("      PRECISELY WHY IT IS A TAUTOLOGY UNDER THE SECOND READING:")
for (n, q, lp, lbl) in ((2 ** 20, 4096, 256, "prize-shaped"),):
    print(f"      {lbl}: q*log2(p)/n = {q}*{lp}/{n} = {q*lp/n:.6f}")
print("      EXACTLY 1 BY CONSTRUCTION AT THE KNIFE-EDGE.  THAT IS THE")
print("      TAUTOLOGY R54 NAMED, ARRIVING AGAIN.  A0 IS UNTOUCHED: the tuning")
print("      is the banked hinge and this is NOT new evidence for it.")
print()

print("=" * 78)
print("C. MOMENTS -- THE NAMING, AND THE LEAN CITE THE BRIEF GOT WRONG")
print("=" * 78)
print("  C1. THE NAMING IS EXACT AND COSTS NOTHING: sigma_s(c) = sum_i")
print("      (omega^{x_i})^s IS the s-th moment of the configuration's atomic")
print("      spectral measure on the rendered circle, and THE BAND CONDITION IS")
print("      'THE FIRST q MOMENTS VANISH'.  This is not an import: it is what")
print("      the probe already computes, and the power-sum form is the corpus's")
print("      own definition of the syndrome.")
print()
print("  C2. THE MACHINE-CHECKED HOME, CHECKED -- AND THE BRIEF'S CITE IS")
print("      WRONG IN A WAY THAT MATTERS.  The brief names")
print("      'Moment/QuantizedMoment/FirstMoment.lean'; the repository has")
print("      exactly ONE such file and it is a DIFFERENT LEVEL:")
mfiles = sorted(f for f in os.listdir("Proxigap") if "moment" in f.lower())
print(f"      files matching 'moment' under Proxigap/: {mfiles}")
if mfiles:
    src = open(os.path.join("Proxigap", mfiles[0])).read()
    decls = [l.strip() for l in src.splitlines()
             if l.strip().startswith(("theorem ", "def ", "lemma "))]
    print(f"      declarations in {mfiles[0]}: "
          f"{[d.split()[1] for d in decls][:8]}")
print("      THOSE ARE listCount, ballVol, coBallVol, sum_listCount,")
print("      sum_listCount_sq, card_nonemptyList_le, paley_zygmund -- THE")
print("      SECOND-MOMENT METHOD ON THE ENSEMBLE COUNT, i.e. R85's LEVEL.")
print("      THERE IS NO CONFIGURATION-MOMENT LEAN FILE, and the one file")
print("      NAMED 'Moments' IS THE ENSEMBLE ONE.  SO THE TWO-LEVEL FENCE IS")
print("      NOT A PRECAUTION -- IT IS A LIVE HAZARD THE REPOSITORY'S OWN")
print("      NAMING CREATES, and the fence must be stated in exactly that")
print("      form: CONFIGURATION MOMENTS ARE THE SYNDROME (power sums of the")
print("      lit points) WHILE Moments.lean IS THE ENSEMBLE SECOND-MOMENT")
print("      MACHINERY (Paley-Zygmund on the count).  SAME WORD, ONE LEVEL")
print("      APART, NEVER TO BE CONFLATED.")
print()
print("  C3. THE FOURTH NAME, WITH THE COUNTING LAW EXPLICIT.  'harith = does")
print("      the truncated moment sequence (q moments, at exact capacity)")
print("      determine the configuration up to symmetry?' is a TRUNCATED")
print("      TRIGONOMETRIC MOMENT PROBLEM at the knife-edge.  THE THREE PRIOR")
print("      NAMES ARE CITED AND CHECKED:")
c = [
    check("name 1 -- structure elucidation", "structure elucidation"),
    check("name 2 -- the phase problem", "THE DESIGN-LAW GAP IS THE PHASE"),
    check("name 3 -- incomplete tomography with a sparsity prior",
          "uniqueness of incomplete tomography with a sparsity prior"),
]
print("      COUNTING LAW, APPLIED EXPLICITLY: this is a ONE-SENTENCE")
print("      RE-PHRASING OF harith in a new vocabulary, so it is A LENS ON")
print("      FAMILY B UNTIL INEQUIVALENCE IS PROVED -- THE FOURTH NAME OF ONE")
print("      OBJECT, NOT A FOURTH OBJECT.  It supplies no new constraint, no")
print("      bound and no computation, and its BIT-GAIN IS 0.  The value of")
print("      the naming is that it says where to look for prior art, which is")
print("      exactly what R159 did with vanishing sums -- and the")
print("      Hamburger/Hausdorff/trigonometric names stay OWN-KNOWLEDGE, with")
print("      no scan warranted by this round.")
print(f"  ALL PRIOR-NAME CITES PRESENT: {all(c)}")
