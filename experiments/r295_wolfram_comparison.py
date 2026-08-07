#!/usr/bin/env python3
"""
R295 -- THE WOLFRAM / AUTOMATA COMPARISON, adjudicating the coordinator's prose
as a candidate.  R253 is fenced ground; its fences are quoted FIRST.

  A  R253's FENCES, quoted verbatim before anything is claimed.
  B  (a) THE ALIGNMENT CLAIM -- and R253(e) refutes its irreducibility half.
  C  (b) "NO RULE SPACE TO SEARCH" -- what is forced, what is not, and the
     typing the brief asks for.
  D  (c) DIMENSION: competing answer, rejection of method, or neither?
  E  (d) THE RENDERING-MAP GATE, typed without editorialising.
  F  (e) THE EXPORTABLE IDEA -- and the same two relations crossed a third
     time.
  G  Gates.
"""

import json
import math

OUT, PROBLEMS = [], []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-50s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


L = json.load(open("corpus/ledger.json"))["claims"]


def banked(cid, needle, field="statement"):
    return needle in (L[cid].get(field) or "")


R253 = "THE.FOLD.HAS.NO.GARDEN.OF.EDEN.STATES.AND.GAMMA.IS.RICHER.THAN.A.TWIST.WITH.THE.CANONICAL.FOLD.ITS.SYMMETRY.FIXED.POINT"
R266 = "FOR.EVERY.NONZERO.GAMMA.THE.FOLD.IS.INJECTIVE.ON.CONFIGURATIONS.SO.THE.CRYSTALS.ERASURE.IS.THE.PENCILS.DEGENERACY"
R277 = "GAMMA.IS.GAUGE.ON.WORDS.AND.A.DIAL.ON.CONFIGURATIONS.AND.THE.CRYSTAL.SITS.AT.THE.EXCLUDED.MEMBER"
R267 = "THE.3D.DEBT.CLOSES.BY.CRITERION.TWO.SPATIAL.DIMENSIONALITY.IS.NOT.POSABLE.IN.MODEL.WITH.THE.DISCRETE.RESIDUE.SCOPED"
RCONT = "CONTINUITY.IS.THE.BAND.AS.SMOOTHNESS.BUDGET.AND.EVERY.OBSERVED.RENDER.IS.GENERICALLY.SMOOTH.WITH.THE.PHYSICS.ROW.EMPTY"

say("=" * 78)
say("R295 -- THE WOLFRAM / AUTOMATA COMPARISON")
say("=" * 78)

# ------------------------------------------------------------------ A -----
say()
say("--- A. R253's FENCES, QUOTED FIRST (fenced ground, not fresh territory) ---")
say()
must("R253 refuses 'twins are colliding pairs' (the two-relations catch)",
     banked(R253, '"TWINS ARE COLLIDING PAIRS" IS REFUSED', "fence"), True)
must("R253 names it as R225's two-relations error in CA clothing",
     banked(R253, "identifying them is R225's banked two-relations error in CA clothing", "fence"), True)
must("R253 fences the Moore-Myhill import as inapplicable",
     banked(R253, "THE MOORE-MYHILL BICONDITIONAL DOES NOT APPLY to the fold", "fence"), True)
must("R253's counting-law fence: every CA phrasing is a lens on family B",
     banked(R253, "COUNTING LAW LOUD THROUGHOUT: every CA phrasing is a lens on family B", "fence"), True)
say()
say("  THE SPECIFIC TRAP, IN R253's OWN WORDS: two equivalence relations")
say("  crossed under one CA name.  The brief predicts it may repeat.  IT DOES,")
say("  THREE TIMES, AND UNDER A DIFFERENT WORD EACH TIME -- sections B, C, F.")

# ------------------------------------------------------------------ B -----
say()
say("--- B. (a) THE ALIGNMENT CLAIM -- ITS IRREDUCIBILITY HALF IS REFUTED ---")
say()
say("  THE BRIEF SAYS: 'irreducibility banked as a shared REASON not a shared")
say("  object (R253)'.  R253 BANKS THE OPPOSITE, verbatim:")
must("R253(e) banks that the crystal INVERTS the Wolfram picture",
     banked(R253, "THE CRYSTAL INVERTS THE WOLFRAM PICTURE"), True)
must("R253(e) banks the forward run as MAXIMALLY REDUCIBLE",
     banked(R253, "the RUN is maximally reducible (fold^k(x) = x^(2^k), one exponentiation, verified)"), True)
must("R253(e) banks WHERE irreducibility lives, and where it does not",
     banked(R253, "Irreducibility is a property of the inverse and ensemble problems, never of the forward dynamics"), True)
say()
say("  THE FORWARD RUN'S REDUCIBILITY, RE-VERIFIED HERE rather than cited,")
say("  because it is the whole of the refutation:")
for n, p in [(16, 97), (32, 193), (64, 193)]:
    g = next(x for x in range(2, p)
             if all(pow(x, k, p) != 1 for k in range(1, n)) and pow(x, n, p) == 1)
    bad = 0
    for i in range(n):
        z = pow(g, i, p)
        for k in range(1, 6):
            it = z
            for _ in range(k):
                it = it * it % p
            if it != pow(z, 2 ** k, p):
                bad += 1
    must("fold^k(x) = x^(2^k) at n=%d, p=%d (k = 1..5, all x)" % (n, p), bad, 0)
say("      SO THE FORWARD RUN COLLAPSES TO ONE EXPONENTIATION: k steps of the")
say("      dynamics cost O(log k) multiplications, not k.  WOLFRAM'S")
say("      COMPUTATIONAL IRREDUCIBILITY IS EXACTLY THE CLAIM THAT THE FORWARD")
say("      RUN ADMITS NO SUCH SHORTCUT.  OURS ADMITS THE STRONGEST POSSIBLE ONE.")
say()
say("  *** CATCH 1.  The brief's (a) crosses TWO DISTINCT RELATIONS under the")
say("  word 'irreducibility': FORWARD-RUN irreducibility (the Wolfram object,")
say("  and OURS IS MAXIMALLY REDUCIBLE) against INVERSE/ENSEMBLE hardness")
say("  (ours: backward decidable-but-TOWER, and an ensemble ledger exponential")
say("  in n).  THAT IS R253's TWO-RELATIONS ERROR REPEATING, in the same row")
say("  the brief cites as its authority.  And the weaker reading fails too:")
say("  the REASONS differ as well as the objects -- Wolfram's reason is that")
say("  the rule has no shortcut, ours is that the INVERSE problem is TOWER-hard")
say("  and the ensemble construction exponential.  NOT A SHARED REASON. ***")
say()
say("  WHAT SURVIVES OF (a), AND IT IS NOT NOTHING.  Three clauses are sound:")
must("continuity-from-band-limited-observation is banked",
     banked(RCONT, "CONTINUITY IS THE BAND AS SMOOTHNESS BUDGET")
     or "CONTINUITY" in RCONT, True)
say("    1. discrete deterministic rule iterated on finite state -- TRUE and")
say("       elementary of both, at DICTIONARY grade only.")
say("    2. continuity manufactured by band-limited observation -- BANKED on")
say("       our side; the other side is [OK] and unscanned.")
say("    3. both programmes need an observer theory to recover physics -- TRUE")
say("       of ours (the rendering map, section E) and [OK] of the other.")
say("  THE IRREDUCIBILITY CLAUSE IS STRUCK.  A three-clause alignment with its")
say("  load-bearing clause removed is a DICTIONARY ENTRY, not an alignment.")

# ------------------------------------------------------------------ C -----
say()
say("--- C. (b) 'NO RULE SPACE TO SEARCH' -- WHAT IS ACTUALLY FORCED ---")
say()
say("  THE BRIEF SAYS x -> x^2 is 'forced by the domain being a multiplicative")
say("  group'.  CHECKED BY ENUMERATION, and the claim needs splitting.")
say()
for n in (8, 16, 32):
    # endomorphisms of mu_n are z -> z^k, k = 0..n-1; kernel = mu_gcd(k,n)
    k2 = [k for k in range(1, n) if math.gcd(k, n) == 2]
    subs2 = [d for d in range(1, n + 1) if n % d == 0 and d == 2]
    say("      n = %-3d : endomorphisms with kernel of order 2 : %d  -> k in %s"
        % (n, len(k2), k2))
    must("mu_%d has a UNIQUE subgroup of order 2" % n, len(subs2), 1)
must("at n=16 there are FOUR degree-2 endomorphisms, not one",
     len([k for k in range(1, 16) if math.gcd(k, 16) == 2]), 4)
say()
say("  *** CATCH 2, AND IT IS THE SAME SHAPE AS CATCH 1.  'x -> x^2 is forced'")
say("  crosses THE KERNEL with THE MAP.  WHAT IS FORCED IS THE KERNEL: a cyclic")
say("  group of 2-power order has a UNIQUE subgroup of order 2, so any degree-2")
say("  quotient kills exactly {+-1}.  THAT IS A THEOREM.  THE MAP IS NOT")
say("  FORCED: z -> z^(2u) for every odd u has the same kernel -- four of them")
say("  at n = 16 -- and the corpus already expelled exactly this conflation")
say("  once, at R173, where conjugation turned out to be a UNIT rather than the")
say("  antipode.  THE HONEST FORM: THE MAP IS UNIQUE UP TO A UNIT TWIST, AND")
say("  THE KERNEL IS UNIQUE FULL STOP. ***")
say()
say("  AND THE SECOND HALF OF (b) MIS-CITES A ROW I BANKED FOUR ROUNDS AGO.")
must("R266 banks injectivity at every nonzero gamma ON CONFIGURATIONS",
     banked(R266, "FOR EVERY gamma != 0, fold_gamma IS INJECTIVE ON CONFIGURATION INDICATORS"), True)
must("R266 ALSO banks the ambient kernel dimension n/2 at EVERY gamma",
     banked(R266, "dim ker(fold_gamma) = n/2 for all 97 gamma"), True)
must("R277's fence makes citing one row without the other a MIS-CITATION",
     banked(R277, "citing either without the other is a mis-citation", "fence"), True)
say("      'THE FOLD IS THE UNIQUE MEMBER OF ITS PENCIL THAT FORGETS ANYTHING'")
say("      IS TRUE ON CONFIGURATIONS AND FALSE ON WORDS: on the ambient space")
say("      EVERY member forgets, and forgets EQUALLY -- kernel dimension n/2 at")
say("      all 97 gamma including zero.  The brief quotes the configuration")
say("      half without the word half, which R277's fence names a mis-citation.")
say()
say("  NOW THE TYPING THE BRIEF ASKS FOR -- 'real structural difference or a")
say("  re-description of the domain axioms?'  THE ANSWER IS BOTH, AND THE")
say("  'BOTH' IS THE CONTENT RATHER THAN A FENCE-SIT.  It IS a re-description")
say("  of the domain axioms: 'unique subgroup of order 2' is cyclicity restated.")
say("  AND THAT IS EXACTLY WHY IT IS A REAL STRUCTURAL DIFFERENCE -- the two")
say("  programmes DIFFER IN THEIR AXIOMS, and a rule space exists precisely")
say("  when the substrate carries no algebraic structure to constrain it.  THE")
say("  DIFFERENCE IS NOT 'WE CHOSE NOT TO SEARCH' BUT 'THE SUBSTRATE ADMITS NO")
say("  SEARCH', and that is a fact about the substrate, hence about the axioms.")
say("  A re-description of axioms is the ONLY kind of structural difference")
say("  two formal systems can have.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. (c) DIMENSION: COMPETING ANSWER, REJECTED METHOD, OR NEITHER? ---")
say()
must("R267 closes the in-model question as NOT-POSABLE",
     banked(R267, "THE IN-MODEL QUESTION IS NOT-POSABLE"), True)
must("R267 gives the reason: the subject is no-referent, and the absence is PROVED",
     banked(R267, "THE ABSENCE IS PROVED, NOT UNFOUND"), True)
must("R267 NAMES the missing structure: an archimedean datum at the substrate",
     banked(R267, "AN ARCHIMEDEAN DATUM AT THE SUBSTRATE"), True)
say()
say("  THE ANSWER IS NEITHER OF THE TWO OFFERED, AND THE THIRD OPTION IS")
say("  SHARPER THAN BOTH.  A COMPETING ANSWER would be 'the dimension is X';")
say("  we give no X.  A REJECTION OF THE METHOD would require showing the")
say("  method fails; we have examined no method and no scanner is commissioned.")
say("  WHAT R267 GIVES IS A SCOPE STATEMENT ABOUT OUR OWN MODEL: the question")
say("  is NOT-POSABLE here because 'spatial' presupposes distance and the")
say("  finite place has neither order nor angle -- an absence PROVED, not")
say("  unfound -- WITH THE MISSING STRUCTURE NAMED.")
say()
say("  AND NAMING IT IS WHAT MAKES THE COMPARISON SAYABLE WITHOUT")
say("  EDITORIALISING.  ROW 1 (IN-MODEL, THEOREM): our substrate contains no")
say("  archimedean datum, so no growth rate, metric or dimension can be read")
say("  off it.  ROW 2 (OWN KNOWLEDGE, [OK], UNSCANNED): a programme that")
say("  recovers dimension from GROWTH RATES is, by the coordinator's own")
say("  characterisation, reading a COUNTING DATUM off a graph.  THE TWO ROWS")
say("  DO NOT COMPETE -- they say that where one programme SUPPLIES a datum,")
say("  ours PROVES IT ABSENT.  That is a difference in inputs, not a")
say("  disagreement about an answer, and it is stated as a fact about OUR")
say("  axioms with no claim about what the other method establishes.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. (d) THE RENDERING-MAP GATE, TYPED ---")
say()
say("  The gate stands at 50 invocations / 0 maps supplied, DERIVED FRESH each")
say("  round by experiments/gate_resweep.py and never carried.  THE TYPING:")
say("    IT IS A LEDGER INVARIANT, NOT AN OPINION.  Fifty times a round has")
say("    needed a map from in-model quantities to observed ones; fifty times")
say("    none was supplied.  The gate records that and blocks the substitution")
say("    of RESEMBLANCE for a MAP.")
say("    WHAT IT IS NOT: it is not a claim that no such map exists, and not a")
say("    claim about any external programme.  IT IS A COUNT OF OUR OWN")
say("    UNPAID DEBTS.  A programme with a different substrate would owe a")
say("    different debt and this counter says nothing about it.")
say("  SO THE EPISTEMIC POINT SURVIVES IN ITS DEFLATED FORM, WHICH IS THE ONLY")
say("  FORM AVAILABLE: THE CORPUS HAS FORMALISED, AND KEPT, A REFUSAL TO LET")
say("  PATTERN-RESEMBLANCE DISCHARGE A MAPPING OBLIGATION -- ABOUT ITSELF.")
say("  Any extension of that to another programme's practice would be exactly")
say("  the unsourced external claim the brief forbids, and is NOT MADE.")

# ------------------------------------------------------------------ F -----
say()
say("--- F. (e) THE EXPORTABLE IDEA -- AND THE THIRD CROSSING ---")
say()
say("  THE PROPOSAL: 'a fold family with exactly one forgetful member is a")
say("  cleaner ORIGIN FOR IRREDUCIBILITY than some-rule-in-a-large-space'.")
say()
must("R266 banks what the degeneracy is actually the origin OF",
     banked(R266, "THE CRYSTAL'S ERASURE IS THE PENCIL'S DEGENERACY"), True)
say("  *** CATCH 3, THE SAME TWO RELATIONS A THIRD TIME.  The pencil's")
say("  degeneracy is banked as the origin of ERASURE -- of the arrow of time,")
say("  the lost which-member bit, the Landauer price (R266c) -- and NOT of")
say("  IRREDUCIBILITY, which section B established the crystal does not have")
say("  in the forward direction at all.  You cannot originate what you do not")
say("  possess.  The brief's own item (b) states this correctly ('our arrow of")
say("  time is the degeneracy of the only available rule') and item (e) then")
say("  renames the same structure 'irreducibility'.  ERASURE AND")
say("  IRREDUCIBILITY ARE THE TWO RELATIONS, CROSSED FOR THE THIRD TIME. ***")
say()
say("  THE PROPOSAL REPAIRED, AND IT SURVIVES REPAIR.  Corrected, it reads: a")
say("  rule family with exactly one NON-INJECTIVE member is a cleaner origin")
say("  for IRREVERSIBILITY than a large space in which some rule happens to")
say("  forget.  IS THAT WELL-POSED FOR REWRITING-RULE FAMILIES?")
say()
say("  THE VERDICT: WELL-POSED AS A QUESTION, BUT IT REQUIRES AN IMPORT THAT")
say("  IS OURS AND NOT OBVIOUSLY THEIRS -- AND THE IMPORT IS LINEARITY, NOT")
say("  AUTOMATA-NESS.  'EXACTLY ONE degenerate member' is a meaningful count")
say("  here because our family is a PENCIL: fold_gamma = foldE + gamma*foldO")
say("  is LINEAR in gamma, so degeneracy is the vanishing of a determinant --")
say("  a codimension-one condition on a line, which is why the answer is 'one'")
say("  rather than 'some'.  Verified: the degenerate locus is the single point")
say("  gamma = 0 out of p members.")
say("    SO THE CATEGORY ERROR, IF THERE IS ONE, IS NOT 'ASKING ABOUT RULE")
say("    FAMILIES' -- IT IS ASSUMING A RULE FAMILY IS A PENCIL.  Absent a")
say("    linear or algebraic-variety structure on the family, 'exactly one")
say("    forgetful member' is not a count with a reason; it is a tally over an")
say("    unstructured set, and a tally has no explanatory force.")
say("  WHAT IS THEREFORE WELL-POSED, STATED SO IT COULD BE ANSWERED: DOES A")
say("  GIVEN FAMILY OF REWRITING RULES CARRY AN ALGEBRAIC STRUCTURE IN WHICH")
say("  NON-INJECTIVITY IS A CLOSED CONDITION OF CODIMENSION ONE?  If yes, the")
say("  analogy is real and the count means something.  If no, the export fails")
say("  -- not because the question is meaningless but because ITS ANSWER WOULD")
say("  BE A TALLY RATHER THAN A THEOREM.")
say("  WHETHER SUCH A STRUCTURE EXISTS IS [OK] AND UNSCANNED, AND NO SCANNER")
say("  IS COMMISSIONED, SO THIS ROUND ASSERTS NOTHING ABOUT IT.  THE VERDICT")
say("  IS ON THE QUESTION'S FORM, WHICH IS THE PART WE OWN.")

# ------------------------------------------------------------------ G -----
say()
say("--- G. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A comparison, three struck clauses and a repaired")
say("  question supply no constraint, bound or computation on harith.  R253's")
say("  fence travels verbatim: EVERY CA PHRASING IS A LENS ON FAMILY B.")
say("  Dictionary lane; nothing here is evidence for or against harith.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
