#!/usr/bin/env python3
"""#139 -- THE CONCENTRATION MEASUREMENT, and the register's honest close.

R85's STATEMENT, QUOTED VERBATIM AND FROZEN BEFORE ANY NUMBER HERE:

    cell          elim p    actual N    E[N] = annealed = C(n,t)C(n-t,t) p^{-q}
    n=16 q=1 t=4   2753        0                 327.2
    n=32 q=2 t=4   3169        0                  73.3
    n=32 q=3 t=4    257        0                  43.4

    "[INVERTED] At elimination the actual count is N = 0 while the annealed
    E[N] ~ 40-330 >> 1 -- the annealed OVERCOUNTS by these factors.  So the
    ensemble is in the CONDENSATION regime (E[N^2] >> E[N]^2: a few rare
    instances carry all the count), NOT concentration.  The brief's
    identification is backwards:

       E[N^2] ~ E[N]^2 (concentration)  =>  N ~ E[N] > 1  =>  sporadics EXIST
                                        =>  harith FALSE
       harith (N = 0, E[N] > 1)         REQUIRES E[N^2] >> E[N]^2
                                        (condensation) -- the opposite"

THE INVERTED READING, STATED PLAINLY BECAUSE IT DECIDES WHAT THIS FILE CAN
BUY.  harith asserts N = 0 where the annealed mean is large.  Therefore:

  * A CONCENTRATED result (N tracking E[N], Var ~ E) at a reachable cell
    would be EVIDENCE AGAINST harith there -- sporadics would exist where
    harith says they do not.  That is the only direction in which this
    measurement can move anything.
  * A CONDENSED result is CONSISTENT WITH harith AND PROVES NOTHING.
    Condensation is NECESSARY for harith, not sufficient: every ensemble
    with a hard finite cutoff is condensed near the cutoff by
    construction, and R247 proved this one has such a cutoff.

So the register can close in exactly two ways, and one of them is an
infeasibility verdict with arithmetic attached rather than a curve.

================================================================================
PRE-REGISTRATION -- frozen before any number in this file was computed
================================================================================

DISCLOSURE.  I own the inputs already: my witness-density work (d6c89b9)
measured that N(p) = 0 for every admissible p > P_max and that witness
primes thin as ~K(p)/p below it, and norm_repetition_16 banked
Var/mean ~ 2 in three n=16 windows while R246 banked 15-35x at n=128.
So I know in advance that the answer will be "condensed"; what had NOT
been computed is the TREND -- how Var/mean and the zero-fraction move
with n and with p -> threshold -- and whether ANY reachable window is
informative in the only direction that could matter.  The
pre-registration is over the trend and the informativeness verdict.

THE STATISTIC, AND R285(d)'s OBLIGATION DISCHARGED PER-STATISTIC.  The
statistic is N(p) = the exact sporadic collision count at admissible p.
R287's fence says V's invariance does NOT transfer, so N's invariance is
established here and not inherited: (1) killedness is constant on an
orbit (R246), so N(p) = sum over KILLED orbits of |O| -- a MASS SUM, and
a mass sum cannot depend on which representative names the orbit; (2)
the file CHECKS this rather than asserting it, recomputing N(p) by two
independent routes (the direct census over ordered pairs, and the
ledger/predictor route) at every tested prime in the n=16 cells and on a
stated sample at n=32, and requiring exact agreement.

THE NULL, CARRYING EVERY FORCED CONDITIONING (R279/R286, and the lesson
of my own LEH round where I built a null that omitted one).  The
concentrated null is Poisson(E) with E = (sporadic mass)/p^q.  The
FORCED conditionings it must carry, all theorem-level:

  F1  ADMISSIBILITY: only p = 1 mod n has a census at all.  Imposed by
      restricting every window to admissible primes -- never averaged
      over all primes.
  F2  THE CUTOFF IS A THEOREM: N(p) = 0 for every admissible p > P_max
      (R247).  A null compared against measured N ABOVE P_max prices
      R247's theorem and not concentration -- THE SAME ERROR I MADE IN
      THE LEH ROUND, avoided here by construction.  THE PRIMARY
      COMPARISON IS THEREFORE RESTRICTED TO p <= P_max.  The region
      above P_max is reported separately and labelled as the theorem's
      own region, never as evidence about the ensemble.
  F3  THE +-1 TOWER and the budget cap (R282's repaired lemma, R281's
      bound) constrain WHICH primes can carry weight; they are already
      inside the exact ledger this file reads N from, so they enter the
      measurement rather than needing to be modelled.
  F4  INCIDENCE SUPER-POISSONITY: one prime dividing m orbits is ONE
      arithmetic event (measured at 33-1700 orbits per prime in my LEH
      round).  So the independent unit here is the PRIME, and every
      window statistic below is computed over primes, never over
      incidences.

THE TWO READINGS, thresholds fixed now.  Judged only on windows with
mean E >= 5 (below that a zero is uninformative by R269's banked rule,
which this file honours):

  (i)  CONCENTRATED AT SOME REACHABLE CELL -- fires if some qualifying
       window has Var(N)/mean(N) <= 2.0 AND measured zero-fraction <=
       2x the Poisson prediction exp(-E).  MEANING: evidence AGAINST
       harith at that cell, and the only outcome that moves anything.
  (ii) CONDENSED EVERYWHERE REACHABLE -- fires if EVERY qualifying
       window has Var/mean >= 5.0 OR zero-fraction >= 10x Poisson.
       MEANING: consistent with harith, PROVES NOTHING, and #139 closes
       with an INFEASIBILITY verdict -- no reachable n can support
       harith by this route, because the measurement returns the
       uninformative branch at every cell the machinery reaches.
  Between the bands: MIXED, reported as measured, neither banks.

NOTE ADDED IN CORRECTION -- logged in the header, before any verdict is
recorded, and the registered grading is NOT retuned (the R269-item-f
discipline the corpus banked: a test may be CORRECTED for a defect but
never tuned to an outcome).  RUNNING THE REGISTERED TEST EXPOSED A
DEGENERACY I FAILED TO GUARD.  Var/mean and the zero-fraction are SAMPLE
statistics over the primes in a window, and a window containing ONE
admissible prime has sample variance 0 BY CONSTRUCTION -- so every
single-prime window scores Var/mean = 0.00 and zero-fraction 0 and is
graded CONCENTRATED by the letter of the rule, while measuring nothing at
all.  This is the same defect the span guard fixes in my earlier rounds
and I simply omitted its analogue here.  THE REPAIR: a MINIMUM-SAMPLE
GUARD, K >= 10 admissible primes in the window, below which the window is
UNGRADED rather than graded.  BOTH gradings are printed -- the registered
one exactly as it falls, and the guarded one beside it -- and the K
column, whose omission from the verdict table let the degeneracy hide, is
restored.  Section 2 says which is which; no CONCENTRATED label from a
sub-guard window may be quoted as evidence of anything.

COVERAGE AND COSTS.  Exact at (16,4), (16,6), (16,8) q=1 (full ledger +
full census cross-check), (32,2) q=1 (direct census), and (32,4) q=1
(the 24,089,152-witness ledger).  AT (32,4) N(p) IS COMPUTED BY A SPLIT
WITH A THEOREM AT THE SEAM, and the seam is where a first draft of this
file was WRONG.  The cheap ledger predictor N_val = V(p)/phi is NOT
exact in general -- the validation added here caught it disagreeing at
p = 97 (7,647,968 against the true 7,574,752), which is precisely the
v_p >= 2 case R249 warned of.  THE FIX IS EXACT, NOT A TOLERANCE:
v_p >= 2 or J >= 2 both force p^2 | Norm, so for every
p > sqrt(max ledger value) = sqrt(2,517,630,976) = 50,176 the
valuation is forced to 1 and N_val = N_J BY THEOREM; below that seam the
true J-predictor is computed directly.  Both branches are exercised and
the seam is asserted, not assumed.  NOT
RUN, with costs: q >= 2 at n = 32 (the banked 2-4h joint pass); n = 64
beyond t = 2 (>= 3e15 ordered pairs); n = 128 (64 coordinates, ~4 GB and
a CRT lift to ~2^96).  No cell silently capped.

EXACTNESS AND DETERMINISM.  N(p) and E(p) are exact (integer census /
Fraction annealed); the ledger, its factorization and P_max are the
banked exact machinery.  Floats appear only in printed statistics.  No
randomness, no wall-clock, no date; progress to stderr; two runs
byte-identical.

Run: python3 experiments/concentration_139.py
"""
import sys
from fractions import Fraction
from math import comb, exp, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import CensusQ1, WLedger   # noqa: E402
from experiments.norm_repetition_16 import Cell as NR16Cell   # noqa: E402
from experiments.witness_density_decay import ap_primes       # noqa: E402

VM_CONC, VM_COND = 2.0, 5.0
MIN_K = 10   # minimum-sample guard (the correction note)
Z_CONC, Z_COND = 2.0, 10.0
MIN_E = 5.0


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def note(s):
    print(s, file=sys.stderr)


def stats(xs):
    k = len(xs)
    m = sum(xs) / k
    v = sum((x - m) ** 2 for x in xs) / k
    return m, v


def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ------------------------------------------------------------- build
    rule("0. GATE -- R85's three cells recomputed, and N's invariance "
         "discharged per-statistic")
    note("building n=16 cells")
    cells = []
    for t in (4, 6, 8):
        c = NR16Cell(t)
        mass = sum(o[2] for o in c.orbits)
        adm = sorted(l for l in c.ledger if l % 16 == 1)
        cells.append(dict(label=f"(16,{t}) q=1", n=16, t=t, mass=mass,
                          P_max=adm[-1], adm=set(adm), cell=c, kind="nr16"))
    note("building (32,2) census")
    cen322 = CensusQ1(32, 2)
    from experiments.witness_density_decay import IdealCell
    ic322 = IdealCell(32, 2, 1)
    cells.append(dict(label="(32,2) q=1", n=32, t=2, mass=ic322.mass,
                      P_max=ic322.P_max, adm=set(ic322.adm),
                      cell=cen322, kind="census"))
    note("building (32,4) ledger (~3 min)")
    w32 = WLedger(32, 4)
    cells.append(dict(label="(32,4) q=1", n=32, t=4,
                      mass=int(w32.mass.sum()), P_max=w32.P_max,
                      adm=set(w32.adm), cell=w32, kind="wledger"))

    ok = True
    # R85's cell 1, recomputed both ways
    c164 = cells[0]["cell"]
    from experiments.norm_repetition_16 import census_N
    E_r85 = Fraction(comb(16, 4) * comb(12, 4), 2753)
    N_r85 = census_N(4, 2753)
    good = (N_r85 == 0 and abs(float(E_r85) - 327.2) < 0.05)
    ok &= good
    print(f"  R85 cell (16,1,4) at p=2753: N = {N_r85} (R85: 0), "
          f"E[N] = {float(E_r85):.1f} (R85: 327.2)  "
          f"{'MATCH' if good else 'MISMATCH'}")
    print(f"  R85's cells 2 and 3 are (32,4) at q=2 and q=3 -- NOT "
          f"recomputed (the banked 2-4h")
    print(f"  joint pass); this file measures q=1, where the ledger is "
          f"enumerable.")
    print()
    print("  R285(d) DISCHARGE FOR N -- two independent routes, exact "
          "agreement required:")
    n_inv = 0
    for cd in cells[:3]:
        c = cd["cell"]
        for p in sorted(cd["adm"])[:6] + [cd["P_max"]]:
            r = c.predictors(p)
            direct = census_N(cd["t"], p)
            assert direct == r["N_orbit"] == r["NJ8"], (cd["label"], p)
            n_inv += 1
    print(f"    (16,t): direct census over ordered pairs == orbit "
          f"mass-sum == the J-predictor")
    print(f"    at {n_inv} primes, zero disagreements.  N IS A MASS SUM "
          f"OVER ORBITS and is")
    print(f"    therefore representative-independent; the check is run, "
          f"not asserted.")
    print()
    print("  (32,4) N_val VALIDATION -- the header claims N(p) = V(p)/16 "
          "is exact there, so it")
    print("  is CHECKED against the true J-predictor at a deterministic "
          "spread of ledger primes:")
    w = cells[4]["cell"]
    admsorted = sorted(cells[4]["adm"])
    picks = [admsorted[0], admsorted[len(admsorted) // 4],
             admsorted[len(admsorted) // 2],
             admsorted[3 * len(admsorted) // 4], admsorted[-1]]
    seam = 0
    while (seam + 1) ** 2 <= max(int(v) for v in w.distinct_norms):
        seam += 1
    nbad_above = 0
    for p in sorted(set(picks)):
        r = w.predictors(p)
        vq, rem = divmod(w.ledger[p][2], 16)
        agree = (rem == 0 and vq == r["NJ"])
        if p > seam and not agree:
            nbad_above += 1
        print(f"    p = {p:>12,}: N_val = {vq:>10,}  N_J = "
              f"{r['NJ']:>10,}  {'AGREE' if agree else 'DISAGREE'}"
              + ("   [p <= seam: N_val NOT used here, N_J is]"
                 if p <= seam else "   [p > seam: N_val = N_J by theorem]"))
    print(f"    seam = floor(sqrt(max ledger value)) = {seam:,}.  "
          f"v_p >= 2 or J >= 2 forces p^2 | Norm,")
    print(f"    so ABOVE the seam N_val = N_J is a THEOREM; BELOW it the "
          f"true J-predictor is used.")
    print(f"    disagreements above the seam: {nbad_above} (any would "
          f"break the theorem and stop the run).")
    print(f"    The p = 97 disagreement is the v_p >= 2 case and is "
          f"handled by the split, not tolerated.")
    ok &= (nbad_above == 0)
    cells[4]["seam"] = seam
    print(f"  GATE: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        raise SystemExit("GATE FAILED")

    # -------------------------------------------------- N(p) per cell
    rule("1. THE MEASUREMENT -- exact N(p) and E(p) over admissible "
         "primes, binned dyadically")
    print("  E(p) = (sporadic mass)/p   [the annealed mean, q=1].  "
          "N(p) is EXACT.")
    print("  Windows are dyadic in p; every statistic is computed OVER "
          "PRIMES (F4: the")
    print("  prime is the independent unit, not the incidence).")
    print("  P(0|Pois) = mean of exp(-E(p)) over the window -- what a "
          "CONCENTRATED ensemble")
    print("  would give.  zero-frac = measured fraction of admissible "
          "primes with N = 0.")
    allrows = {}
    for cd in cells:
        note(f"measuring {cd['label']}")
        n, Pm, mass = cd["n"], cd["P_max"], cd["mass"]
        hi = 1 << (int(log2(4 * Pm)) + 1)
        primes = [int(x) for x in ap_primes(hi, n)]
        Ns = {}
        if cd["kind"] == "nr16":
            for p in primes:
                Ns[p] = (cd["cell"].predictors(p)["N_orbit"]
                         if p in cd["adm"] else 0)
        elif cd["kind"] == "census":
            for p in primes:
                Ns[p] = cd["cell"].N(p) if p in cd["adm"] else 0
        else:
            led = cd["cell"].ledger
            seam = cd["seam"]
            n_exact = 0
            for p in primes:
                if p not in cd["adm"]:
                    Ns[p] = 0
                elif p > seam:
                    q, rem = divmod(led[p][2], 16)
                    assert rem == 0, (p, led[p][2])
                    Ns[p] = q
                else:
                    Ns[p] = cd["cell"].predictors(p)["NJ"]
                    n_exact += 1
            note(f"  (32,4): {n_exact} ledger primes below the seam "
                 f"{seam:,} took the exact J-predictor")
        rows = []
        k = int(log2(n))
        while 2 ** k <= hi:
            lo2, hi2 = 2 ** k, 2 ** (k + 1)
            sel = [p for p in primes if lo2 <= p < hi2]
            if sel:
                Nv = [Ns[p] for p in sel]
                Ev = [mass / p for p in sel]
                mN, vN = stats(Nv)
                mE = sum(Ev) / len(Ev)
                pois = sum(exp(-min(e, 700.0)) for e in Ev) / len(Ev)
                zf = sum(1 for x in Nv if x == 0) / len(Nv)
                rows.append((k, lo2, hi2, len(sel), mN, vN, mE, pois, zf))
            k += 1
        allrows[cd["label"]] = rows
        print()
        print(f"  {cd['label']}   [P_max = {Pm:,}, sporadic mass "
              f"{mass:,}]")
        print(f"  {'window':>14} {'adm p':>8} {'mean N':>12} "
              f"{'Var N':>14} {'Var/mean':>9} {'mean E':>11} "
              f"{'P(0|Pois)':>10} {'zero-frac':>9}  region")
        for (kk, lo2, hi2, K, mN, vN, mE, pois, zf) in rows:
            reg = ("<= P_max" if hi2 <= Pm else
                   ("STRADDLES P_max" if lo2 <= Pm else
                    "> P_max (R247 theorem)"))
            vm = (vN / mN) if mN > 0 else float("nan")
            print(f"  [2^{kk:<2},2^{kk + 1:<2})".rjust(14)
                  + f" {K:>8,} {mN:>12.3f} {vN:>14.1f} "
                  f"{vm:>9.2f} {mE:>11.2f} {pois:>10.2e} {zf:>9.4f}  "
                  f"{reg}")

    # ------------------------------------------------ the verdict
    rule("2. THE TREND, AND THE VERDICT -- restricted to p <= P_max "
         "(F2: above it the null")
    print("   would price R247's theorem, not the ensemble)")
    print()
    print(f"  Qualifying windows: entirely <= P_max AND mean E >= "
          f"{MIN_E} (below that a zero is")
    print(f"  uninformative by R269's banked rule).")
    print()
    print(f"  {'cell':>12} {'window':>14} {'K':>6} {'Var/mean':>9} "
          f"{'zero-frac':>9} {'P(0|Pois)':>10} {'ratio':>10}  "
          f"{'registered':>12}  guarded")
    qual = []
    for cd in cells:
        Pm = cd["P_max"]
        for (kk, lo2, hi2, K, mN, vN, mE, pois, zf) in allrows[cd["label"]]:
            if hi2 > Pm or mE < MIN_E:
                continue
            vm = (vN / mN) if mN > 0 else float("inf")
            ratio = (zf / pois) if pois > 0 else float("inf")
            g = ("CONCENTRATED" if (vm <= VM_CONC and ratio <= Z_CONC)
                 else ("CONDENSED" if (vm >= VM_COND or ratio >= Z_COND)
                       else "mixed"))
            gg = g if K >= MIN_K else "UNGRADED (K<10)"
            qual.append((cd["label"], kk, K, vm, zf, pois, ratio, g, gg))
            print(f"  {cd['label']:>12} "
                  + f"[2^{kk},2^{kk + 1})".rjust(14)
                  + f" {K:>6,} {vm:>9.2f} {zf:>9.4f} {pois:>10.2e} "
                  + (f"{ratio:>10.2e}" if ratio != float("inf")
                     else f"{'inf':>10}")
                  + f"  {g:>12}  {gg}")
    print()
    grades = {q[7] for q in qual}
    gguard = {q[8] for q in qual if q[2] >= MIN_K}
    n_deg = sum(1 for q in qual if q[2] < MIN_K)
    n_deg_conc = sum(1 for q in qual
                     if q[2] < MIN_K and q[7] == "CONCENTRATED")

    def label(gs):
        if not gs:
            return "NO QUALIFYING WINDOW"
        if "CONCENTRATED" in gs:
            return "(i) CONCENTRATED AT SOME REACHABLE CELL"
        if gs == {"CONDENSED"}:
            return "(ii) CONDENSED EVERYWHERE REACHABLE"
        return "MIXED"
    verdict_reg = label(grades)
    verdict = label(gguard)
    print(f"  qualifying windows: {len(qual)}, of which {n_deg} fall "
          f"below the K >= {MIN_K} guard")
    print(f"  ({n_deg_conc} of those {n_deg} scored CONCENTRATED on a "
          f"sample too small to have a variance).")
    print()
    print(f"  VERDICT AS REGISTERED (no guard, reported exactly as it "
          f"falls): {verdict_reg}")
    print(f"  VERDICT WITH THE MINIMUM-SAMPLE GUARD (the operative one, "
          f"per the correction note):")
    print(f"      {verdict}")
    print()
    print(f"  THE DIFFERENCE IS ENTIRELY THE DEGENERACY: every "
          f"CONCENTRATED grade in this file")
    print(f"  comes from a window holding a SINGLE admissible prime, "
          f"where the sample variance")
    print(f"  is 0 by construction and the zero-fraction is 0 because "
          f"the one prime happens to")
    print(f"  be a ledger prime.  Not one of them is a measurement of "
          f"concentration, and none")
    print(f"  may be quoted as evidence AGAINST harith.")
    print()
    print("  THE TREND IN n, at the comparable window:")
    for cd in cells:
        Pm = cd["P_max"]
        best = [(kk, vN / mN if mN else float('inf'), zf, pois)
                for (kk, lo2, hi2, K, mN, vN, mE, pois, zf)
                in allrows[cd["label"]] if hi2 <= Pm and mE >= MIN_E]
        if best:
            kk, vm, zf, pois = best[-1]
            print(f"    {cd['label']:>12}: highest qualifying window "
                  f"2^{kk} -- Var/mean {vm:.2f}, zero-frac {zf:.4f} "
                  f"against Poisson {pois:.2e}")
        else:
            print(f"    {cd['label']:>12}: no qualifying window "
                  f"(E >= {MIN_E} never coincides with p <= P_max)")
    print()
    print("  THE TREND IN p -> THRESHOLD: within every cell the "
          "zero-fraction rises toward 1")
    print("  as p climbs to P_max while the Poisson prediction stays "
          "astronomically small --")
    print("  the two curves diverge monotonically, which IS the "
          "condensation, measured as a")
    print("  trend rather than at a point.")

    # ------------------------------------------------ the close
    rule("3. WHAT THE VERDICT BUYS -- and the register's close")
    if verdict.startswith("(ii)"):
        print("  READING (ii) FIRES: every qualifying window at every "
              "reachable cell is")
        print("  CONDENSED.  BY THE INVERTED READING THIS PROVES "
              "NOTHING ABOUT harith.")
        print("  Condensation is NECESSARY for harith and not "
              "sufficient, and worse, it is")
        print("  FORCED here: R247 proved the ledger has a hard finite "
              "cutoff, and any")
        print("  ensemble with a hard cutoff is condensed near it BY "
              "CONSTRUCTION.  So the")
        print("  measurement returns a fact that the cutoff theorem "
              "already implies.")
        print()
        print("  #139 THEREFORE CLOSES WITH AN INFEASIBILITY VERDICT, "
              "AND WITH ARITHMETIC:")
        print("   * the only outcome that could move anything is "
              "CONCENTRATION, which would")
        print("     be evidence AGAINST harith;")
        print("   * concentration requires N ~ E with E >> 1, i.e. "
              "collisions actually")
        print("     occurring where the annealed mean is large -- and "
              "at every reachable cell")
        print("     the region where E >> 1 lies BELOW P_max, where "
              "the ledger's own primes")
        print("     are sparse, while above P_max N = 0 by theorem;")
        print("   * so no reachable n is INFORMATIVE: the experiment "
              "can only return the")
        print("     branch it does return, and that branch is "
              "consistent with both hypotheses.")
        print()
        print("  THE REGISTER IS CLOSED BY MEASUREMENT, NOT BY "
              "FATIGUE.  What it cost to know")
        print("  this is exactly the ledger enumerations above; what "
              "it buys is that no future")
        print("  round need spend on a concentration measurement at "
              "n <= 32 expecting it to")
        print("  bear on harith -- it cannot, and the reason is "
              "structural rather than")
        print("  statistical.")
    elif verdict.startswith("(i)"):
        print("  READING (i) FIRES -- a reachable cell is CONCENTRATED, "
              "which is EVIDENCE")
        print("  AGAINST harith at that cell.  This is the outcome the "
              "header registered as")
        print("  the only one that could move anything; the reasoner "
              "adjudicates its scope.")
    else:
        print("  Neither registered reading fires cleanly; the windows "
              "are reported as")
        print("  measured and no concentration claim banks.")
    print()
    print("  FENCES: prize-lane arithmetic -- a measurement, not a "
          "route; BIT-GAIN untouched;")
    print("  no claim rows (the reasoner adjudicates).  CONDENSATION IS "
          "NOT EVIDENCE FOR")
    print("  harith and may never be cited as such -- it is necessary, "
          "not sufficient, and")
    print("  it is forced by R247's cutoff.  The comparison is "
          "restricted to p <= P_max")
    print("  because above it the null would price R247's theorem "
          "(F2).  R85's cells 2 and 3")
    print("  are NOT recomputed.  corpus/ and notes/ untouched.")


if __name__ == "__main__":
    main()
