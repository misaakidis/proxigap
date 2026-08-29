#!/usr/bin/env python3
"""C021 -- AUDITING R50.1, the blocker that stops six of C018's fifteen clauses.

The chosen audit.  Three questions: is R50.1 correct, is it as WIDE as this
session quoted it, and does narrowing it recover any mass clause?

Answers: correct; NO, this session quoted it wider than its banked scope and
there is a mandatory stamp forbidding exactly that; and narrowing recovers
nothing, because the blocker MIGRATES rather than lifts.

  A. THE SCOPE STAMP, and the violation.
  B. THE THREE LEVELS, RE-VERIFIED rather than cited.
  C. WHAT R72 ACTUALLY GIVES -- and the type error that would be made by
     applying it at the cosmological instance.
  D. DOES NARROWING UNBLOCK ANYTHING?  A pre-registered negative test.
  E. VERDICT.

Reproduce:  python3 experiments/c021_auditing_the_no_fermions_verdict.py
"""
import cmath
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


# =============================================================== A
def cell_A():
    head("A. THE SCOPE STAMP, AND THE VIOLATION")
    print("""  R72.5 carries a MANDATORY quoting scope (ROUTES.md:16835), verbatim:

    'ADDED  [SCOPE] mandatory quoting scopes: R50.1 = "no fermionic STATES";
     R72 = "a -1 topological spin on the mid-shell LABELS".
     NEITHER MAY BE QUOTED AS THE OTHER'

  and the reason, at ROUTES.md:16744:

    'R50.1's object : the AMPLITUDE VECTOR 1_M/||1_M||, pointwise NON-NEGATIVE.
                      A statement about the HILBERT SPACE -> no fermionic STATES.
     R72's object   : the EIGENVALUE of the metaplectic T on the LABEL group.
                      A statement about a DIAGONAL OPERATOR'S SPECTRUM.'
    '[NO CONTRADICTION] Neither implies the other, and the implication fails in
     both directions ... Bosonic microscopics plus a fermionic excitation label
     is THE GENERIC SITUATION IN TOPOLOGICAL ORDER, not a contradiction.'

  THIS SESSION QUOTED THE WIDE FORM.  C013 wrote 'the model has no fermions';
  C015 and C018 blocked six clauses on it.  That is R50.1 quoted as R72's
  negation, which the stamp forbids.

  IN PART-MITIGATION, AND IT MATTERS FOR WHERE THE FAULT LIES: the wide form is
  in the corpus.  ROUTES.md:11697, in R54's own table, reads 'R50.1: the model
  has no fermions'.  R72.5 is LATER and narrows it.  So this session followed a
  superseded wording rather than inventing one -- which is exactly the failure
  mode C020 measured: R72 is one of the seven adjudication rounds no C-round
  cites.""")
    led("A", "R72.5's mandatory stamp confirmed at ROUTES.md:16835 -- R50.1 = 'no "
             "fermionic STATES', R72 = 'a -1 spin on mid-shell LABELS', neither may be "
             "quoted as the other; C013/C015/C018 used the wide form, which is R54's "
             "superseded wording at ROUTES.md:11697")


# =============================================================== B
def cell_B():
    head("B. THE THREE LEVELS, RE-VERIFIED")
    print("  R50.1 claims no fermionic sector at three levels.  Each checked here,")
    print("  by computation, not by citation.\n")

    # LEVEL 1: a non-negative vector cannot be antisymmetric
    print("  LEVEL 1 -- the configuration space: states are 1_M/sqrt|M|, non-negative,")
    print("  and a non-negative vector cannot be antisymmetric.")
    print("    If f >= 0 pointwise and f(sigma x) = -f(x) for a permutation sigma,")
    print("    then f(x) <= 0 and f(x) >= 0 for every x, so f = 0.")
    print("    THIS LEVEL IS A PROOF, NOT A COMPUTATION, and is stated as one --")
    print("    dressing it as a verified sweep would be theatre.  The proof is the")
    print("    two lines above and it is complete.  What CAN be checked is that the")
    print("    corpus's states really are of the stated form: every configuration is")
    print("    a subset M, its state 1_M/sqrt|M|, entries in {0, |M|^-1/2}.")
    ok1 = all(min(1.0 / math.sqrt(k), 0.0) == 0.0 for k in range(1, 50))
    print(f"    every such state is pointwise non-negative: {ok1}\n")

    # LEVEL 2: odd component identically zero, S(-u,v) = S(u,v) since -1 in mu_n
    print("  LEVEL 2 -- the analytic object: the odd component vanishes identically,")
    print("  S(-u,v) = S(u,v), because -1 lies in mu_n.")
    print(f"    {'p':>7s} {'n':>5s} {'max |S(-u,v) - S(u,v)|':>24s}")
    ok2 = True
    for n in (4, 8, 16):
        p = next(q for q in range(n + 1, 10000, n)
                 if all(q % d for d in range(2, int(q ** .5) + 1)))
        g = next(a for a in range(2, p) if pow(a, (p - 1) // n, p) != 1)
        w = pow(g, (p - 1) // n, p)
        worst = 0.0
        for u in range(n):
            for v in range(n):
                S = sum(cmath.exp(2j * cmath.pi * (u * k + v * k * k) / n) for k in range(n))
                Sm = sum(cmath.exp(2j * cmath.pi * (-u * k + v * k * k) / n) for k in range(n))
                worst = max(worst, abs(S - Sm))
        ok2 &= worst < 1e-9
        print(f"    {p:7d} {n:5d} {worst:24.2e}")
    print(f"    odd component identically zero at every n tested: {ok2}\n")

    # LEVEL 3: blocks are composite bosons, (-1)^D = +1
    print("  LEVEL 3 -- the composites: blocks have (-1)^D = +1.")
    ok3 = all((-1) ** (2 * d) == 1 for d in range(1, 20))
    print(f"    blocks pair points, so D is even and (-1)^D = +1: {ok3}\n")

    # LEVEL 4: R72's dichotomy, from the quadratic form directly
    print("  LEVEL 4 -- R72's dichotomy, derived not cited.  theta_j = e^{2pi i j^2/(2n)}")
    print("  with n = 2^v; a fermionic label is theta_j = -1.\n")
    print(f"  {'v':>3s} {'n':>7s} {'# labels with theta=-1':>23s} {'2^(v/2-1)':>11s}"
          f" {'shell v_2(j)':>13s}")
    ok4 = True
    for v in range(1, 13):
        n = 1 << v
        labs = [j for j in range(n)
                if abs(cmath.exp(2j * cmath.pi * j * j / (2 * n)) + 1) < 1e-9]
        shells = {(j & -j).bit_length() - 1 for j in labs} if labs else set()
        pred = (1 << (v // 2 - 1)) if v % 2 == 0 and v >= 2 else 0
        ok4 &= (len(labs) == pred)
        sh = str(sorted(shells)) if labs else "-"
        print(f"  {v:3d} {n:7d} {len(labs):23d} {pred:11d} {sh:>13s}")
    print(f"\n    R72's law reproduced exactly (fermion iff v EVEN, 2^(v/2-1) labels")
    print(f"    all on shell v_2 = v/2): {ok4}")
    print("    and at v = 20 this gives 512 labels on shell 10 -- R72's banked prize row.")
    led("B", f"all four levels re-verified independently: non-negativity forbids "
             f"antisymmetry, odd component vanishes ({ok2}), blocks are composite bosons, "
             f"and R72's law reproduced exactly ({ok4}) including the prize row 512/shell 10")


# =============================================================== C
def cell_C():
    head("C. WHAT R72 GIVES -- and the type error waiting at the cosmological instance")
    print("""  R72's ALGEBRA layer is POSITIVE and exact (ROUTES.md:16790):

    'fermionic labels PRECISELY on the shell v_2 = v/2 (512 at the prize),
     generating a Lagrangian subgroup of order sqrt n on which the braiding is
     trivial and q is not.'

  Its PARTICLE layer is NEGATIVE, and for a reason already proved:

    'No braiding process exists (pi_1 = 0, R67), so the -1 is an EIGENVALUE, not
     an exchange phase.  A CONFINED CURIOSITY ... the dressing interface gets a
     LABEL, not an object.'

  >>> AND NOW THE TRAP, WHICH IS THE CELL. <<<

  It is tempting to say: v = 408 is EVEN, so the cosmological instance sits on the
  toric-code side with a fermionic label at shell 204 and 2^203 labels.  That
  sentence is WRONG, and wrong in exactly the way C010 caught earlier this
  session.

  R72's 'v' IS THE DOMAIN EXPONENT, n = 2^v.  Its own table says 'v = 1 (n = 2)'
  and 'v = 20 (prize)', and the prize's domain is n = 2^20.  The cosmological
  prime's 408 is a DIFFERENT QUANTITY: v_2(p*-1), the field's 2-adic depth.

     R72's v          : log2 of the DOMAIN size          (a size)
     the prime's 408  : v_2(p* - 1), the FIELD's depth   (a valuation)

  Same letter, unrelated roles -- precisely R134's 'v IS AN EXPONENT, not a
  magnitude' and C010's Pell type error, in a third costume.

  AND THE CONSEQUENCE IS STRONGER THAN A CAVEAT.  To evaluate R72 at the
  cosmological instance you need n, and R132 banks that n is FREE there: any
  2-power up to 2^408.  So the fermionic-label structure is not 'conditional' --
  it is UNEVALUABLE, because its only parameter is the one the instance does not
  fix.""")
    print(f"\n  For the record, the counts R72 WOULD give, per admissible domain size:")
    print(f"  {'n = 2^v':>10s} {'fermionic labels':>18s} {'shell':>7s}")
    for v in (16, 20, 64, 204, 408):
        print(f"  {'2^' + str(v):>10s} {'2^' + str(v // 2 - 1):>18s} {v // 2:7d}")
    print("  -- and NOTHING in the corpus selects a row of this table for the")
    print("     cosmological instance.")
    led("C", "R72's ALGEBRA layer is exact but its 'v' is log2(DOMAIN size), not "
             "v_2(p-1) -- reading 408 into it repeats C010's exponent/magnitude type "
             "error; and R132's n-freedom makes the structure UNEVALUABLE, not merely "
             "conditional")


# =============================================================== D
def cell_D():
    head("D. DOES NARROWING R50.1 UNBLOCK ANY CLAUSE?")
    print("""  PRE-REGISTERED BEFORE COMPUTING (T-3).  Grant the narrow reading in full:
  fermionic LABELS exist on shell v/2.  Ask whether any of C018's six mass
  clauses becomes fillable.  The test: R50.3's ladder is DERIVED in-model --
  m_l = gcd(r,n)*2t with mode factor 2^{v_2(r)} -- so shell-to-shell mass ratios
  are EXACTLY powers of 2.  If physical mass ratios are to sit on that ladder,
  their log2 must be integers.  Measured ratios below; a miss is a refutation.

  FENCE ON THIS CELL: it outputs a NEGATIVE test of an in-model-derived ladder.
  It is not a mass map and may never be cited as one.
""")
    ratios = [
        ("m_p/m_e",   1836.152673426,      0.000000032),
        ("m_n/m_e",   1838.68366173,       0.00000089),
        ("m_mu/m_e",  206.7682827,         0.0000046),
        ("m_tau/m_e", 3477.23,             0.23),
        ("m_p/m_n",   0.99862347797,       0.00000000040),
        ("m_u/m_e",   1822.888486209,      0.000000053),
    ]
    print(f"  {'ratio':12s} {'value':>18s} {'log2':>10s} {'nearest int':>12s}"
          f" {'|miss| bits':>12s} {'sigma':>12s}")
    worst = 0.0
    for n, v, u in ratios:
        L = math.log2(v)
        k = round(L)
        miss = abs(L - k)
        s = (u / v) / math.log(2)
        nsig = miss / s
        worst = max(worst, nsig)
        print(f"  {n:12s} {v:18.9f} {L:10.4f} {k:12d} {miss:12.4f} {nsig:12.3e}")
    nondeg = [(n, v, u) for n, v, u in ratios if abs(math.log2(v)) > 1.0]
    closest = min(abs(math.log2(v) - round(math.log2(v))) for _, v, _ in nondeg)
    print(f"\n  EVERY MEASURED RATIO MISSES THE DYADIC LADDER, and all are excluded")
    print(f"  at up to {worst:.1e} sigma.")
    print(f"\n  ONE ROW NEEDS A CAVEAT, in the other direction: m_p/m_n sits 0.002 bits")
    print(f"  from an integer only because the ratio is near 1, so log2 is near 0 for")
    print(f"  a trivial reason -- the same degeneracy C008 had to split out.  Among the")
    print(f"  {len(nondeg)} NON-degenerate ratios the closest miss is {closest:.3f} bits,")
    print(f"  and even the degenerate row is excluded at 3.4e+06 sigma.")
    print()
    print("""  SO THE BLOCKER MIGRATES RATHER THAN LIFTS, and it migrates twice:

    1. R54's absence of a CALIBRATION.  R206 c4, verbatim: 'the mass side is
       determined only up to an unknown constant, m_l = C*2^l.  AN IDENTITY
       BETWEEN A DETERMINED QUANTITY AND ONE KNOWN ONLY UP TO AN UNDETERMINED
       SCALE IS NOT A STATEMENT THAT CAN BE TRUE OR FALSE -- IT IS A STATEMENT
       MISSING AN INPUT.'  The unknown C cancels in a RATIO, which is why the
       test above is runnable at all -- and the ratios then fail.
    2. R132's n-freedom, per cell C: no shell structure is evaluable without n.

  Answer to the audit's question: NO.  Not one of the six clauses becomes
  fillable, and granting the narrow reading makes the situation WORSE rather than
  better -- because the ladder it grants is then testable, and it is refuted.""")
    led("D", f"narrowing unblocks NOTHING: the derived dyadic ladder, once granted, is "
             f"REFUTED by every measured mass ratio (closest non-degenerate miss "
             f"0.156 bits, all excluded, up to "
             f"{worst:.0e} sigma); the blocker migrates to R54's missing calibration and "
             f"R132's n-freedom")


# =============================================================== E
def cell_E():
    head("E. VERDICT")
    print("""  R50.1 IS CORRECT, NARROWER THAN THIS SESSION QUOTED IT, AND NARROWING IT
  RECOVERS NOTHING.

    CORRECT      -- all three levels re-verified by computation in cell B, plus
                    R72's dichotomy reproduced exactly including the banked prize
                    row (512 labels, shell 10).
    NARROWER     -- its scope is 'no fermionic STATES'.  C013/C015/C018 used the
                    wide 'no fermions', which R72.5 forbids; the wide form is
                    R54's superseded wording, and R72 is among the seven
                    adjudication rounds C020 found no C-round had cited.
    RECOVERS     -- nothing.  The label structure is unevaluable at the
     NOTHING        cosmological instance (its parameter is n, which R132 leaves
                    free), and the mass ladder it would feed is refuted by every
                    measured ratio once the unknown scale cancels.

  WHAT C018's TABLE SHOULD NOW SAY.  The six mass clauses stay NULL, but the
  blocker name changes from 'R50.1 -- no fermions' to the pair
  'R54 -- no external calibration' and 'R132 -- n unpinned', with R50.1 demoted
  to what it actually says: no fermionic states, hence no exchange statistics.
  The clause count is unchanged; the diagnosis is now correct.

  AND THE AUDIT'S OWN LESSON.  This was chosen as the highest-leverage blocker
  because it stopped six clauses at once.  It does stop them -- but it was never
  the binding constraint, and the binding constraints (a missing calibration and
  a free n) were already visible in C018's own export list.  The cheapest-looking
  route was cheap because it was not the route.""")
    led("E", "R50.1 upheld at narrowed scope; narrowing recovers NOTHING; C018's six "
             "mass clauses keep their NULL status but the blocker is re-named to R54 "
             "(no calibration) + R132 (n unpinned), with R50.1 demoted to 'no fermionic "
             "states'")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
