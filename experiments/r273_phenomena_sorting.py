#!/usr/bin/env python3
"""R273 -- phenomena-first sorting, the dimension-coupled third book, the dark
phenomena taken raw.

Adjudicates notes/phenomena_first_missing_parts.md ("For R273" is the spec).

Sections
  A  §2 THE CHECKABLE CLAIM: is the required matter-era exponent d/2?
  B  §2 do the two banked books carry d at all?
  C  §1 the four classes, each assignment against the row that owns it
  D  §1 Class H: the ladders the merger would have to merge
  E  §3 the dark phenomena: which in-model referents does each need?
  F  §3 the two-metric frame against the Bullet-type duty
"""

from math import log2

SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


# ---------------------------------------------------------------- A
hdr("A.  §2 -- IS THE REQUIRED MATTER-ERA EXPONENT d/2?")
print("   THE CHAIN, stated at its own level (ALL RENDERED-SIDE):")
print("     pressureless matter dilutes by volume:  rho_m ~ a^{-d}")
print("     Friedmann:                              H^2 ~ rho_m")
print("     hence                                   H ~ a^{-d/2}")
print("     the pacing diagnostic's variable:       t_step = ln2 / H ~ a^{+d/2}")
print("     the substrate identification (mapping (i)):  a = 2^k")
print("     therefore  d log2 t_step / dk = d/2.")
print()
print(f"   {'d':>3} {'H ~ a^(-d/2)':>14} {'t_step ~ a^(d/2)':>18} "
      f"{'d log2 t_step/dk':>18} {'= builder +1.5000?':>19}")
for d in (1, 2, 3, 4, 5):
    e = d / 2
    print(f"   {d:>3} {f'a^-{e}':>14} {f'a^+{e}':>18} {e:>18.4f} "
          f"{str(abs(e - 1.5) < 1e-12):>19}")
print("   => THE MEASURED +1.5000 IS d/2 AT d = 3, EXACTLY, AND THE EXPONENT IS")
print("      A FUNCTION OF THE RENDERED SPATIAL DIMENSION THROUGH MATTER")
print("      DILUTION.  The builder's own closed form agrees: its era factor is")
print("      (3/2)*Omega_m(1+z)^3/(Omega_m(1+z)^3 + Omega_Lambda) -> 3/2, and")
print("      the 3 in (1+z)^3 IS the d in a^{-d}.")
print()
print("   THE LEVEL, POLICED: this is a statement about WHERE THE EXPONENT")
print("   LIVES, not a derivation of it.  Friedmann and matter dilution are")
print("   rendered-side; d is a stage-2 parametrization input (R267); so the")
print("   number +3/2 is STAGE-2 DATA.  Nothing here derives 3, and nothing")
print("   here is an in-model quantity.")

# ---------------------------------------------------------------- B
hdr("B.  §2 -- DO THE TWO BANKED BOOKS CARRY d AT ALL?")
books = [
    ("BOOK 1  R228g's Landauer halving", "tick k erases n/2^k bits",
     -1.0, "no: a halving schedule on the tower"),
    ("BOOK 2  R248's ledger increments", "per-tick accessible-bit increments",
     -0.13, "no: a combinatorial increment on cells"),
    ("REQUIRED (rendered)", "t_step = ln2/H with rho_m ~ a^{-d}",
     +1.5, "YES: the exponent IS d/2"),
]
print(f"   {'schedule':<36} {'what it counts':<38} {'exponent':>9} {'carries d?':>12}")
for a, b, e, c in books:
    print(f"   {a:<36} {b:<38} {e:>9.2f} {c:>12}")
print("   => THE TWO SUBSTRATE BOOKS ARE d-FREE BY CONSTRUCTION: neither has a")
print("      spatial dimension anywhere in its definition, and neither could")
print("      acquire one without an added input.  The required curve's plateau")
print("      is d/2 and its TURNOVER is set by Omega_Lambda -- ANOTHER stage-2")
print("      calibration input (R265e already required the turnover as a second")
print("      shape condition).  BOTH FEATURES OF THE TARGET ARE STAGE-2 DATA.")
print("   CONSEQUENCE, stated at the honest strength: a substrate schedule")
print("   matching +3/2 would be matching a DIMENSION-CARRYING number with a")
print("   DIMENSION-FREE mechanism -- a numerical coincidence, not an")
print("   explanation.  So the third book, IF it is to explain rather than")
print("   coincide, must carry d, hence lives at STAGE 2 and inherits the")
print("   dimension debt exactly as R167's Coulomb exponent d-1 does.")

# ---------------------------------------------------------------- C
hdr("C.  §1 -- THE FOUR CLASSES, EACH AGAINST THE ROW THAT OWNS IT")
rows = [
    ("N  native", "ratio laws; quantization; conservation; irreversibility",
     "R250/R205 (z reads a ratio); AngularMomentum.lean; R157",
     "HOLDS -- re-cites, no new debt"),
    ("C  continuity", "smooth fields and trajectories",
     "R261d (band-limitation; measurement IS band restriction)",
     "HOLDS -- priced, and its PHYSICS ROW IS EMPTY (R261's own fence)"),
    ("H  harmonicity", "CMB peak spacing; Rydberg 1/n^2; fringes",
     "R260 (octave annotation; acoustic mechanism NO-REFERENT); R263c2(iii)",
     "FAILS -- see (D): merges a DEBT with a NO-REFERENT"),
    ("D  dimension-exponent", "inverse-square; Coulomb d-1; the pacing d/2",
     "R167 ('the crystal has no dimension to supply it'); R267; §2 above",
     "HOLDS -- and §2 adds a third member"),
]
print(f"   {'class':<22} {'raw phenomena':<44} {'verdict'}")
for a, b, c, v in rows:
    print(f"   {a:<22} {b:<44} {v}")
    print(f"   {'':<22} cites: {c}")
print("   => THREE CLASSES HOLD AS A TABLE OF RE-CITES (R258's precedent: 'no")
print("      row is upgraded by appearing in it'); THE FOURTH FAILS.")

# ---------------------------------------------------------------- D
hdr("D.  §1 CLASS H -- THE LADDERS THE MERGER WOULD HAVE TO MERGE")
lad = [
    ("the crystal's SHELLS", "boundaries at 2^j", "GEOMETRIC (ratio 2)",
     "R260(d) / R227"),
    ("the crystal's ENERGY ladder", "E(B) = (n/2)B", "ARITHMETIC (linear in B)",
     "R263c (verified set equality)"),
    ("acoustic peak spacing", "approximately equal spacing in l",
     "ARITHMETIC (constant difference)", "[OK] + R260(d)'s contrast"),
    ("Rydberg", "E_n ~ -1/n^2", "RECIPROCAL-SQUARE", "[OK]; R263c2(iii)"),
]
print(f"   {'ladder':<28} {'form':<28} {'type':<28} cite")
for a, b, c, d in lad:
    print(f"   {a:<28} {b:<28} {c:<28} {d}")
print()
print("   THE MERGER'S PREMISE -- 'substrate ladders render geometrically' --")
print("   IS TRUE OF THE SHELLS AND FALSE OF THE ENERGY LADDER, which is")
print("   LINEAR.  And the two targets are of THREE different types, not one.")
print()
print("   THE GRADE MISMATCH IS THE DECISIVE OBJECTION.  R263c2(iii) banks a")
print("   DEBT: 'the crystal's banked ladder is LINEAR in B and NO banked row")
print("   produces a 1/n^2 ladder -- the Rydberg shape needs a map that does")
print("   not exist' (an in-model object exists; its map is missing).  R260")
print("   banks a NO-REFERENT: the acoustic mechanism needs a fluid, a sound")
print("   speed and a baseline, all banked-absent, and R165 item a is quoted")
print("   verbatim -- 'NO SUBSTRATE PREDICTION OF THE PEAKS EXISTS, NONE IS")
print("   CLAIMED, AND NONE SHOULD BE' -- so 'THERE IS NOTHING WHOSE SPACING")
print("   COULD BE OCTAVE OR HARMONIC'.")
print("   A MISSING MAP FOR AN EXISTING OBJECT AND A MISSING OBJECT ARE")
print("   DIFFERENT GRADES.  Merging them into 'one octave->harmonic")
print("   conversion problem' merges a debt with a no-referent, and there is")
print("   no conversion because there is nothing to convert.")
print()
print("   AND THE 'MISSING EQUATION IS THE WAVE EQUATION' HALF IS A")
print("   RESTATEMENT: a wave operator needs a SECOND TIME DERIVATIVE, and")
print("   R167's statics fence already banks 'a force is dp/dt, and we have")
print("   neither momentum nor a time derivative', with R119/R218's kinetic")
print("   absence beside it.  R214's restatement test FAILS.")

# ---------------------------------------------------------------- E
hdr("E.  §3 -- THE DARK PHENOMENA: WHICH IN-MODEL REFERENTS ARE NEEDED?")
need = [
    ("(i) deviation below a characteristic acceleration",
     "ACCELERATION", "NO-REFERENT",
     "R167: 'a force is dp/dt, and we have neither momentum nor a time derivative'"),
    ("(ii) that scale tracks c*H_0",
     "the RATIO a_0/(c H_0)", "RATIO-SHAPED, admissible in FORM",
     "R250/R205: ratios readable; but its arguments are the ones above"),
    ("(iii) lensing mass separates from luminous gas",
     "a SPATIAL DISTRIBUTION and a METRIC", "NO-REFERENT",
     "R162 fence (3): 'a halo is a spatial distribution and the model supplies"
     " no substrate geometry for one'"),
    ("the dark-matter phenomenon as such",
     "GRAVITATES", "NO-REFERENT",
     "R162: 'GRAVITATES HAS NO IN-MODEL REFERENT'; R51's identification kill stands"),
]
print(f"   {'raw phenomenon':<48} {'needs':<28} {'status':<32}")
for a, b, c, d in need:
    print(f"   {a:<48} {b:<28} {c:<32}")
    print(f"   {'':<48} {d}")
print("   => (i)+(ii) CANNOT BE CLASS N.  Class N is 'rendered with NO missing")
print("      parts'; the a_0 phenomenon's own quantity has no in-model referent.")
print("      WHAT IS ADMISSIBLE IS THE SHAPE ONLY: a dimensionless O(1)")
print("      coincidence between a local scale and the global rate is")
print("      ratio-shaped, which is the corpus's favourite type -- so the")
print("      phenomenon joins R165a3's AWAITING-RENDERING-MAPS class, with BOTH")
print("      halves of the membership rule still missing.  NOT Class N.")

# ---------------------------------------------------------------- F
hdr("F.  §3 -- THE TWO-METRIC FRAME AGAINST ITS THREE ADVERSARIAL DUTIES")
duties = [
    ("(a) must not contradict the dark-dominance rows",
     "VACUOUSLY SATISFIED -- the frame is refused below, so nothing is"
     " contradicted; and R162's dominance row is SPECTRAL BOOKKEEPING ABOUT"
     " VISIBILITY, not about mass distribution, so it could not have been"
     " enlisted either way"),
    ("(b) the Bullet-type separation is the hard test",
     "FAILED, WITH NO MECHANISM.  A choice of metric datum is a choice of"
     " OPERATOR; it is position-independent by construction, so a two-metric"
     " artifact tracks whatever the operator says everywhere at once and"
     " cannot separate spatially from the gas in a collision.  Producing"
     " separation needs the metric choice to be BOTH position-dependent AND"
     " collision-sensitive, and no such structure exists or is proposed"),
    ("(c) R272's transported-inputs correction governs",
     "FAILS AT THE PREMISE.  R272 typed the two geometries as TRANSPORTED"
     " INPUTS: D1 and D2 are two operators one CHOOSES to build, and the"
     " measured property is that the Connes construction is faithful to"
     " whichever is chosen.  There is no 'the rendered algebra HAS two"
     " metrics' -- there is 'you get the metric you build'.  So the frame's"
     " premise misreads the measurement in exactly the way R272's typing"
     " was written to prevent"),
]
print(f"   {'duty':<46} verdict")
for a, b in duties:
    print(f"   {a:<46} {b[:32]}")
    for chunk in [b[i:i+70] for i in range(32, len(b), 70)]:
        print(f"   {'':<46} {chunk}")
print("   => THE FRAME DIES.  It is NOT registered as a live question; what is")
print("      registered is the OBLIGATION it failed to meet -- a selection")
print("      mechanism saying which phenomena read which metric datum, plus a")
print("      reason that mechanism could be position-dependent.  Without both,")
print("      any future two-metric proposal is a just-so story and this row is")
print("      the standing answer.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] +3/2 = d/2 at d = 3, exactly, through matter dilution rho ~ a^{-d}",
    "[B] both banked books are d-FREE; the required curve's plateau AND its",
    "    turnover are stage-2 data -> the third book lives at stage 2",
    "[C] three classes hold as a table of re-cites; the fourth fails",
    "[D] Class H merges a DEBT (R263's missing spectrum map) with a",
    "    NO-REFERENT (R260's acoustic mechanism), and its 'wave equation'",
    "    half restates R167's statics fence",
    "[E] a_0 ~ cH_0 is NOT Class N: acceleration has no in-model referent;",
    "    the SHAPE is admissible, the phenomenon joins the awaiting class",
    "[F] the two-metric frame fails duties (b) and (c) -- refused, with the",
    "    missing selection mechanism registered in its place",
]:
    print("   " + line)
print()
print("   TWO-ROW ON ALL ASTRONOMY [OK]; R240's fence travels with every pacing")
print("   number; R170's values refusal untouched -- no constant is derived.")
print("   BIT-GAIN 0.0000.")
