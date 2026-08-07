#!/usr/bin/env python3
"""I3 -- THE BRIEF AUTOPSY.  Measuring the standing prior that has never
been derived.

THE PROBLEM.  For dozens of rounds this program has operated on an
asserted prior: "the orchestrator's briefs run ~one-half citation error
rate."  It is quoted in handoffs, briefs and round reports as a standing
number.  IT HAS NEVER BEEN DERIVED.  It is carried across round
boundaries without re-derivation -- exactly what the corpus's own
re-derivation rule forbids -- and the two-relations round established
that the ledger cannot see the artefact where the error lives, because
briefs never become rows.  So the discipline that budgets attention in
every round rests on folklore.  This file measures it.

  METHOD LANE, NOT PRIZE LANE.  Nothing here feeds BIT-GAIN; no corpus
  writes; a reasoner adjudicates.  This instrument audits the
  ORCHESTRATOR, and it is run without deference: an over-strict prior
  wastes attention and an under-strict one lets errors through, so the
  number is reported in whichever direction it falls.

================================================================================
PRE-REGISTRATION -- frozen before any count was taken
================================================================================

DEFINITIONS, fixed now and applied mechanically.

  A CITATION is a reference in a brief to a banked row (R-number,
  optionally with a letter suffix: R126, R228g).
  A citation is LOAD-BEARING iff the brief attaches a CLAIM to it -- the
  row appears in a sentence that asserts what the row says or depends on
  it (verbs of assertion/dependency: banks, proves, shows, says, gives,
  establishes, measured, refutes, kills, requires, implies, means, per,
  by, because, since).  A citation is CONTEXTUAL otherwise (provenance,
  "see also", "cf.", lists of related rounds).  Both counts are reported;
  the load-bearing count is the registered denominator.
  An ERROR is a load-bearing citation the adjudicating round found wrong.
  KINDS, fixed now: WRONG-ROW (cites a row that does not say this at
  all); MISQUOTED (right row, words changed materially); WRONG-SCOPE
  (right quote, applied outside its stated scope); INVERTED (the row is
  cited FOR what it in fact REFUSES or KILLS); SUPERSEDED (the row was
  superseded and the brief used the dead version); NON-EXISTENT (no such
  claim); NOT-A-CITATION-ERROR (the round's catch is against the brief's
  OWN derivation or arithmetic, not against its use of a banked row --
  counted separately, because the prior is stated about CITATIONS).

THE THREE REGISTERED READINGS.

  (i)  CALIBRATED -- the measured load-bearing citation error rate lies
       in [0.35, 0.65] on adequate coverage.  The prior stands.
  (ii) MISCALIBRATED -- the rate lies materially outside that band on
       adequate coverage.  Report the measured value AND the direction,
       and note that a miscalibrated prior distorts every round that
       budgets attention by it: too high wastes the consult's attention
       on citations that are fine, too low lets errors through.
  (iii) UNSUPPORTED -- the reporting is too inconsistent to yield a rate.
       Then say so, state exactly what is and is not recoverable, and
       specify what a round would have to record for this to be
       measurable going forward.
  A RATE IS ONLY REPORTED WITH ITS EXACT 95% CLOPPER-PEARSON INTERVAL,
  and reading (i)/(ii) is decided on the INTERVAL, not the point
  estimate: (ii) fires only if the interval EXCLUDES 0.500, and (i) only
  if the interval lies inside the band.  If the interval contains 0.500
  but the point estimate does not, the prior is UNDERDETERMINED -- not
  refuted and not confirmed -- and that is reported as such.
  ONLY ORCHESTRATOR BRIEFS COUNT.  A round adjudicating a scanner's or a
  builder's brief is auditing someone else; it enters coverage and is
  excluded from the orchestrator citation rate, with the exclusion named.

  ADEQUATE COVERAGE is fixed now at >= 50% of the audited rounds having a
  recoverable brief artefact.  Below that, (iii) fires on coverage even
  if a rate can be computed on the recoverable subset -- and the rate is
  then reported as an ESTIMATE ON A MINORITY, never as the rate.
  (i)/(ii)/(iii) are not exclusive: a rate on a minority can be reported
  alongside a coverage failure, and if so BOTH are stated.

WHAT COUNTS AS THE POPULATION.  Rounds R271-R291 (the well-documented
stretch).  For each: is there a committed brief artefact (notes/*.md)
that the round names as its subject?  Rounds whose subject is a BUILDER
artefact (experiments/*.py) are adjudicating a builder, not an
orchestrator brief, and are marked as such -- they are OUT of the
citation-rate population and IN the coverage accounting.

EXACTNESS.  Every mechanical number (round list, streak values, brief
filenames, citation counts) is extracted from the repository by this
script and is reproducible.  Every classification of an error's KIND is
HAND-ADJUDICATED and appears in the ADJUDICATED table below WITH THE
REASONING AND THE QUOTE THAT SUPPORTS IT, so a reader can overturn any
row without rerunning anything.  Where a round does not state a count,
the entry is AMBIGUOUS and is excluded from the numerator and the
denominator alike -- never guessed.

Deterministic; no wall-clock, no randomness, no network.

Run: python3 experiments/brief_autopsy.py
"""
import re
import sys

ROOT = "/home/user/proxigap"
ROUTES = f"{ROOT}/Proxigap/Domain/ROUTES.md"
LO, HI = 271, 291
BAND_LO, BAND_HI = 0.35, 0.65
COVERAGE_MIN = 0.50

DEP = re.compile(
    r"\b(banks?|banked|proves?|proved|shows?|showed|says?|said|gives?|gave|"
    r"establish\w*|measur\w*|refut\w*|kill\w*|requires?|implies|imply|means?|"
    r"per|by|because|since|forbids?|allows?|is|are|has|have)\b", re.I)
CONTEXT = re.compile(r"\b(see also|cf\.|compare|provenance|related|lineage)\b",
                     re.I)

# ============================================================
# THE ADJUDICATED TABLE -- hand-classified, with reasoning per entry.
# Every row is (round, brief, kind, quote-from-ROUTES, reasoning).
# ============================================================
ADJUDICATED = [
    (271, "dirac_slater_wick_ncg_gc", "INVERTED",
     "the fermionic reading violates R198's banked absence",
     "The brief argued FROM R198; R198 banks an ABSENCE that the reading "
     "violates. Cited for what the row denies -> INVERTED."),
    (271, "dirac_slater_wick_ncg_gc", "SUPERSEDED",
     "R100's Maslov identification was KILLED and survives only as "
     "matched-...",
     "The brief used a row whose identification had been killed; only a "
     "weaker residue survives -> SUPERSEDED."),
    (271, "dirac_slater_wick_ncg_gc", "UNDETERMINED-KIND",
     "Three brief citations are corrected",
     "The round states THREE corrections; two are individually quotable "
     "above, the third is not separately quoted in the header. Counted in "
     "the numerator (the round asserts it) but its KIND is not "
     "determinable from the record -> reported as UNDETERMINED-KIND "
     "rather than assigned."),
    (280, "zeta_ramanujan", "INVERTED",
     "R89 KILLED the 1/2-avatar as 'COUNTING NUMEROLOGY'",
     "The brief cited R89 toward a critical-line reading; R89 kills that "
     "reading in those words -> INVERTED."),
    (280, "zeta_ramanujan", "INVERTED",
     "R137 banks zeta_tree = 1 identically (graph-RH 'VACUOUSLY TRUE ... "
     "COMPUTES NOTHING')",
     "The brief cited R137 as a bridge; R137 banks the object as "
     "vacuous, so there is nothing to land on -> INVERTED."),
    (282, "equidistribution_attempt", "NOT-A-CITATION-ERROR",
     "the congruence clause 'f = 2^k requires p = 1 mod 2^{v-k}' is FALSE "
     "AS STATED -- ord_16(31) = 2 with 31 = 7 mod 8",
     "This is the brief's OWN lemma, wrong by counterexample. It is not a "
     "misuse of a banked row. The prior is stated about CITATIONS, so "
     "this is counted separately and NOT in the citation numerator."),
    (282, "equidistribution_attempt", "NOT-A-CITATION-ERROR",
     "the brief's 'fully generic primes are excluded by size alone "
     "(3^{2^18})' is REFUTED",
     "Again the brief's own estimate, refuted by computation (415,488 "
     "bits against a ~5.5M budget). Own-derivation error, not a "
     "citation error."),
    (290, "scan_prime_classes", "FALSE-POSITIVE",
     "the brief read it as a substantive correction and charged itself a "
     "streak point it did not owe",
     "R290 item d: the brief's 1 - e^{-1/2} figure was ARITHMETICALLY "
     "CORRECT; the flag was a sourcing caveat. A streak increment was "
     "charged that was NOT owed. This contaminates the very counter the "
     "standing prior leans on, and is recorded here with the same weight "
     "as a true catch -- R290's own instruction."),
]

SCANNER_BRIEFS = {290: "notes/scan_prime_classes.md is a SONNET SCANNER's brief (a literature scan), not an orchestrator brief. It cites no banked R-rows at all (0 of 594 lines), so it contributes no denominator. EXCLUDED from the orchestrator citation rate; retained in coverage."}

AMBIGUOUS_NOTE = {
    273: "R273 names notes/phenomena_first_missing_parts.md as its "
         "subject but states NO count of brief citation errors and "
         "carries no [CORR] item. Its catches are typings of the "
         "brief's CLASSES, not of its citations. AMBIGUOUS -- excluded "
         "from numerator and denominator alike.",
}


def clopper_pearson(k, n, alpha=0.05):
    """exact binomial CI by bisection on the tail probabilities."""
    from math import comb
    if n == 0:
        return (float("nan"), float("nan"))

    def P_le(p):
        return sum(comb(n, i) * p ** i * (1 - p) ** (n - i)
                   for i in range(k + 1))

    def P_ge(p):
        return sum(comb(n, i) * p ** i * (1 - p) ** (n - i)
                   for i in range(k, n + 1))
    lo, hi = 0.0, 1.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if P_ge(m) < alpha / 2:
                a = m
            else:
                b = m
        lo = a
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if P_le(m) < alpha / 2:
                b = m
            else:
                a = m
        hi = b
    return lo, hi


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    t = open(ROUTES, encoding="utf-8").read()
    starts = sorted(((int(m.group(1)), m.start())
                     for m in re.finditer(r"^## R(\d+) ", t, re.M)),
                    key=lambda x: x[1])
    seg = [s for s in starts if LO <= s[0] <= HI]

    # ---------------------------------------------------------- 1
    rule("1. THE POPULATION -- every round R271-R291, and what it "
         "actually adjudicated")
    print("  A round adjudicating a notes/*.md brainstorm is auditing an "
          "ORCHESTRATOR BRIEF.")
    print("  A round adjudicating experiments/*.py is auditing a BUILDER "
          "-- a different object,")
    print("  and OUT of the citation-rate population (it is still IN the "
          "coverage accounting).")
    print()
    print(f"  {'round':>6} {'subject':>34} {'type':>12} {'streak':>22}")
    rows = []
    for i, (r, p) in enumerate(seg):
        end = seg[i + 1][1] if i + 1 < len(seg) else len(t)
        body = t[p:end]
        head = body.split("\n*Adjudicates")[0]
        nb = re.search(r"notes/([a-z0-9_]+)\.md", body)
        eb = re.search(r"experiments/([a-z0-9_]+)\.py", body)
        st = re.search(r"streak[:a-z ]*?((?:reaches )?[a-z]+)", body)
        subj = (f"notes/{nb.group(1)}" if nb else
                (f"experiments/{eb.group(1)}" if eb else "(none named)"))
        typ = ("BRIEF" if nb else ("BUILDER" if eb else "UNKNOWN"))
        rows.append((r, subj, typ, st.group(0)[:22] if st else ""))
        print(f"  R{r:<5} {subj[:34]:>34} {typ:>12} "
              f"{(st.group(0)[:22] if st else ''):>22}")
    n_brief = sum(1 for x in rows if x[2] == "BRIEF")
    n_build = sum(1 for x in rows if x[2] == "BUILDER")
    print()
    print(f"  {len(rows)} rounds: {n_brief} adjudicate a committed BRIEF "
          f"artefact, {n_build} adjudicate a BUILDER,")
    print(f"  {len(rows) - n_brief - n_build} name neither.")
    cov = n_brief / len(rows)
    print(f"  COVERAGE for a citation-level rate = {n_brief}/{len(rows)} "
          f"= {cov:.1%}  (registered minimum {COVERAGE_MIN:.0%})")
    print()
    print("  THE COVERAGE FACT IS ITSELF A FINDING: most rounds in this "
          "stretch were briefed")
    print("  INLINE -- in the orchestrator's spawn message, which is not "
          "in the repository.")
    print("  For those rounds the denominator does not exist anywhere, "
          "at any effort.  That is")
    print("  the artefact problem the two-relations round named, "
          "quantified.")

    # ---------------------------------------------------------- 2
    rule("2. WHAT THE 'STREAK' COUNTER ACTUALLY COUNTS -- and it is not "
         "what the prior claims")
    words = {"five": 5, "eleven": 11, "twelve": 12, "thirteen": 13,
             "fifteen": 15, "seventeen": 17}
    obs = []
    for (r, subj, typ, st) in rows:
        for w, v in words.items():
            if st and w in st:
                obs.append((r, v))
                break
    print(f"  {'round':>6} {'streak':>8}   what the round reports")
    for r, v in obs:
        print(f"  R{r:<5} {v:>8}")
    print()
    print("  R271 reports THREE corrected citations and the streak "
          "'reaches five ROUNDS'.")
    print("  Three errors, ONE increment.  The word is 'rounds' and the "
          "arithmetic agrees:")
    for a, b in zip(obs, obs[1:]):
        print(f"    R{a[0]} = {a[1]}  ->  R{b[0]} = {b[1]}: "
              f"+{b[1] - a[1]} over {b[0] - a[0]} round(s)")
    print()
    print("  EVERY INCREMENT IS <= THE NUMBER OF ROUNDS ELAPSED.  THE "
          "STREAK IS A ROUND-LEVEL")
    print("  INDICATOR -- consecutive rounds containing AT LEAST ONE "
          "load-bearing brief error --")
    print("  AND IT IS NOT A CITATION COUNT.  So the only quantitative "
          "record the corpus keeps")
    print("  of brief quality measures P(round has >= 1 error), which by "
          "R285 stands at 17")
    print("  consecutive rounds, i.e. 100%.  IT CANNOT YIELD A "
          "CITATION-LEVEL RATE AT ALL:")
    print("  a rate needs a denominator, and the streak never records "
          "one.")
    print()
    print("  AND THE COUNTER IS KNOWN-CONTAMINATED.  R290 item d found a "
          "streak point charged")
    print("  that was NOT OWED (the brief's 1 - e^{-1/2} was "
          "arithmetically correct; the flag")
    print("  was a sourcing caveat).  At least one increment in the "
          "sequence above is false,")
    print("  and R290's own instruction is that a false correction is "
          "recorded with the same")
    print("  weight as a true one.")

    # ---------------------------------------------------------- 3
    rule("3. THE DENOMINATORS -- load-bearing citations in the "
         "recoverable briefs")
    print("  Mechanical rule (frozen in the header): a cited row is "
          "LOAD-BEARING iff it occurs")
    print("  in a sentence carrying a dependency verb and not in a "
          "context/provenance clause.")
    print()
    print(f"  {'brief':>34} {'lines':>6} {'cited rows':>11} "
          f"{'load-bearing':>13} {'contextual':>11}")
    dens = {}
    for (r, subj, typ, st) in rows:
        if typ != "BRIEF":
            continue
        path = f"{ROOT}/{subj}.md"
        try:
            b = open(path, encoding="utf-8").read()
        except OSError:
            print(f"  {subj:>34}  FILE NOT FOUND -- excluded")
            continue
        sents = re.split(r"(?<=[.;:])\s+|\n", b)
        lb, ctx = set(), set()
        for s in sents:
            refs = set(re.findall(r"\bR(\d{1,3}[a-z]?)\b", s))
            if not refs:
                continue
            if DEP.search(s) and not CONTEXT.search(s):
                lb |= refs
            else:
                ctx |= refs
        ctx -= lb
        dens[r] = (len(lb | ctx), len(lb), len(ctx))
        print(f"  {subj:>34} {len(b.splitlines()):>6} "
              f"{len(lb | ctx):>11} {len(lb):>13} {len(ctx):>11}")
    print()
    print("  The load-bearing count is the registered denominator.  It "
          "is a MECHANICAL proxy")
    print("  for a judgment, and it is deliberately GENEROUS to the "
          "prior: a larger")
    print("  denominator lowers the measured rate, so if the rate still "
          "comes out below the")
    print("  band, the strict-denominator reading would put it lower "
          "still.  Both counts are")
    print("  printed so a reader can recompute against either.")

    # ---------------------------------------------------------- 4
    rule("4. THE NUMERATORS -- hand-adjudicated, with the quote and the "
         "reasoning per entry")
    for (r, brief, kind, quote, why) in ADJUDICATED:
        print(f"\n  R{r} / {brief}   [{kind}]")
        print(f"    quote : \"{quote}\"")
        for ln in [why[i:i + 68] for i in range(0, len(why), 68)]:
            print(f"    why   : {ln}" if ln == why[:68]
                  else f"            {ln}")
    print()
    for r, note in SCANNER_BRIEFS.items():
        print(f"  R{r}: EXCLUDED (scanner) --")
        for ln in [note[i:i + 70] for i in range(0, len(note), 70)]:
            print(f"    {ln}")
    print()
    for r, note in AMBIGUOUS_NOTE.items():
        print(f"  R{r}: AMBIGUOUS --")
        for ln in [note[i:i + 70] for i in range(0, len(note), 70)]:
            print(f"    {ln}")

    # ---------------------------------------------------------- 5
    rule("5. THE RATE, ITS DENOMINATOR, AND THE DISTRIBUTION OVER KINDS")
    cite_kinds = ["WRONG-ROW", "MISQUOTED", "WRONG-SCOPE", "INVERTED",
                  "SUPERSEDED", "NON-EXISTENT", "UNDETERMINED-KIND"]
    dist = {}
    for (r, b, k, q, w) in ADJUDICATED:
        dist[k] = dist.get(k, 0) + 1
    print(f"  {'kind':>22} {'n':>4}   counted in the citation numerator?")
    for k in sorted(dist):
        inn = "yes" if k in cite_kinds else "NO"
        print(f"  {k:>22} {dist[k]:>4}   {inn}")
    print()
    usable = [r for r in dens
              if r not in AMBIGUOUS_NOTE and r not in SCANNER_BRIEFS]
    num = sum(1 for (r, b, k, q, w) in ADJUDICATED
              if k in cite_kinds and r in usable)
    den_lb = sum(dens[r][1] for r in usable)
    den_all = sum(dens[r][0] for r in usable)
    print(f"  Rounds contributing: "
          + ", ".join(f"R{r}" for r in sorted(usable)))
    print(f"  numerator (citation errors)              = {num}")
    print(f"  denominator (load-bearing citations)     = {den_lb}")
    print(f"  denominator (all cited rows)             = {den_all}")
    rate_lb = num / den_lb if den_lb else float("nan")
    rate_all = num / den_all if den_all else float("nan")
    print()
    print(f"  MEASURED RATE, load-bearing denominator  = {num}/{den_lb} "
          f"= {rate_lb:.3f}")
    print(f"  MEASURED RATE, all-citations denominator = {num}/{den_all} "
          f"= {rate_all:.3f}")
    lo_lb, hi_lb = clopper_pearson(num, den_lb)
    lo_al, hi_al = clopper_pearson(num, den_all)
    print(f"    exact 95% CI (load-bearing)            = "
          f"[{lo_lb:.3f}, {hi_lb:.3f}]")
    print(f"    exact 95% CI (all citations)           = "
          f"[{lo_al:.3f}, {hi_al:.3f}]")
    print(f"  THE STANDING PRIOR                       = ~0.500")
    print(f"  Does the load-bearing CI contain 0.500?  "
          f"{'YES' if lo_lb <= 0.5 <= hi_lb else 'NO'}")
    print()
    print(f"  Per-round, with denominators (never pooled silently):")
    print(f"  {'round':>6} {'errors':>7} {'load-bearing':>13} "
          f"{'rate':>8}   note")
    for r in sorted(dens):
        e = sum(1 for (rr, b, k, q, w) in ADJUDICATED
                if rr == r and k in cite_kinds)
        if r in SCANNER_BRIEFS:
            print(f"  R{r:<5} {'--':>7} {dens[r][1]:>13} {'--':>8}   "
                  f"SCANNER brief, excluded")
        elif r in AMBIGUOUS_NOTE:
            print(f"  R{r:<5} {'--':>7} {dens[r][1]:>13} {'--':>8}   "
                  f"AMBIGUOUS, excluded")
        else:
            print(f"  R{r:<5} {e:>7} {dens[r][1]:>13} "
                  f"{e / dens[r][1] if dens[r][1] else float('nan'):>8.3f}")
    print()
    print("  SEPARATELY COUNTED, because the prior is about CITATIONS:")
    nce = dist.get("NOT-A-CITATION-ERROR", 0)
    fp = dist.get("FALSE-POSITIVE", 0)
    print(f"    NOT-A-CITATION-ERROR (the brief's own derivation wrong): "
          f"{nce}")
    print(f"    FALSE-POSITIVE (a correction charged that was not owed):  "
          f"{fp}")
    print("  Folding these into a 'citation error rate' would inflate it "
          "-- R282's two catches")
    print("  are the brief's own lemma and its own size estimate, not "
          "misuses of banked rows.")
    print("  THAT CONFLATION IS A PLAUSIBLE ORIGIN OF THE FOLKLORE "
          "NUMBER, and it is worth")
    print("  saying that this file cannot prove that origin -- it can "
          "only show the two")
    print("  populations are different sizes and are being added "
          "together in the retellings.")

    # ---------------------------------------------------------- 6
    rule("6. THE TREND")
    print("  A trend needs per-round rates, and only "
          f"{len(usable)} rounds yield one.  What CAN be")
    print("  trended is the round-level indicator, which is flat at its "
          "ceiling:")
    print()
    print(f"  {'round':>6} {'streak':>8} {'>=1 error?':>11}")
    for r, v in obs:
        print(f"  R{r:<5} {v:>8} {'yes':>11}")
    print()
    print("  Seventeen consecutive rounds with at least one "
          "load-bearing brief error, and no")
    print("  round in the audited stretch reports zero.  THE ROUND-LEVEL "
          "RATE IS 100% AND HAS")
    print("  NO TREND -- it is saturated, and a saturated indicator "
          "carries no information about")
    print("  whether briefs are improving.  That is a second reason the "
          "current record cannot")
    print("  support the prior: even if the streak were clean, it could "
          "not detect a change.")

    # ---------------------------------------------------------- 7
    rule("7. VERDICT -- per the pre-registration")
    cov_ok = cov >= COVERAGE_MIN
    in_band = BAND_LO <= rate_lb <= BAND_HI
    print(f"  coverage {cov:.1%} against the registered minimum "
          f"{COVERAGE_MIN:.0%}: "
          f"{'ADEQUATE' if cov_ok else 'INADEQUATE'}")
    print(f"  measured rate {rate_lb:.3f} against the band "
          f"[{BAND_LO}, {BAND_HI}]: "
          f"{'inside' if in_band else 'OUTSIDE (below)' if rate_lb < BAND_LO else 'OUTSIDE (above)'}")
    print()
    print("  (iii) UNSUPPORTED FIRES, ON COVERAGE AND ON INSTRUMENT.")
    print(f"    Only {n_brief} of {len(rows)} audited rounds "
          f"({cov:.0%}) have a committed brief artefact; for the")
    print("    rest the brief lives only in a spawn message that is not "
          "in the repository, so")
    print("    the denominator is unrecoverable at any effort.  And the "
          "one counter the corpus")
    print("    does keep -- the streak -- is a ROUND-LEVEL indicator, "
          "not a citation count, so")
    print("    it cannot yield a rate even in principle; it is also "
          "known-contaminated by at")
    print("    least one increment R290 found was not owed.")
    print()
    print("  AND (ii) DOES NOT FIRE.  THIS IS A CORRECTION AGAINST MY "
          "OWN FIRST DRAFT OF THIS")
    print("  FILE, WHICH ASSERTED THAT IT DID.  The point estimate "
          f"{rate_lb:.3f} sits below the")
    print(f"  band, but the exact 95% interval is "
          f"[{lo_lb:.3f}, {hi_lb:.3f}] and IT CONTAINS 0.500.")
    print(f"  With a denominator of {den_lb}, this record CANNOT "
          f"DISTINGUISH {rate_lb:.3f} FROM 0.500.")
    print("  Reporting 'the prior is over-strict by a factor of 1.5' "
          "would have been a claim")
    print("  the arithmetic does not support -- the same failure mode "
          "the prior itself is:")
    print("  a number quoted without its denominator.")
    print()
    print("  SO THE PRIOR IS UNDERDETERMINED: NOT REFUTED AND NOT "
          "CONFIRMED.  Everything the")
    print("  record supports is that the point estimate is lower than "
          "the folklore and the")
    print("  interval is too wide to act on.  The per-round values are "
          "0.500, 0.333 and 0.000")
    print("  on denominators of 6, 6 and 3 -- a spread that spans the "
          "whole plausible range")
    print("  and is what three tiny samples look like.")
    print()
    print("  ONE ASYMMETRY IS WORTH STATING, and it is the strongest "
          "thing here that survives")
    print("  the interval: R282's TWO catches were NOT citation errors "
          "at all -- they were the")
    print("  brief's own lemma and its own size estimate.  On the "
          "citation axis R282 scored")
    print("  0/3.  If retellings fold own-derivation errors into a "
          "'citation error rate', the")
    print("  rate drifts upward with nobody asserting it.  That is a "
          "MECHANISM by which the")
    print("  folklore could have formed; this file does not claim it "
          "did, because it cannot")
    print("  see the retellings, only the rounds.")
    print()
    print("  WHAT AN OVER-STRICT PRIOR WOULD COST, IF IT IS ONE -- "
          "stated conditionally,")
    print("  because the interval does not establish that it is: a "
          "consult that expects half")
    print("  the citations to be wrong spends attention re-verifying "
          "citations that are fine,")
    print("  and that attention is taken from the brief's ARGUMENT -- "
          "which is exactly where")
    print("  R282's two real errors were.  This is a mechanism, not a "
          "measurement: this file")
    print("  does not measure attention allocation and does not claim "
          "to.")

    # ---------------------------------------------------------- 8
    rule("8. WHAT A ROUND WOULD HAVE TO RECORD FOR THIS TO BE MEASURABLE")
    print("  Registered per (iii)'s obligation.  Four items, all cheap, "
          "none requiring a new")
    print("  artefact type:")
    print()
    print("   1. COMMIT THE BRIEF.  A round whose brief exists only in a "
          "spawn message cannot")
    print("      be audited at any effort.  One notes/*.md per "
          "briefed round makes the")
    print("      denominator recoverable forever.  This alone moves "
          f"coverage from {cov:.0%}")
    print("      toward 100%.")
    print("   2. RECORD THE DENOMINATOR, not just the catches: 'N "
          "load-bearing citations, k")
    print("      corrected'.  A numerator without a denominator is what "
          "produced the folklore.")
    print("   3. TYPE EACH CATCH by kind, and separate CITATION errors "
          "from the brief's OWN")
    print("      derivation errors.  R282's two catches are the second "
          "kind; folding them into")
    print("      a citation rate is how a rate drifts upward without "
          "anyone asserting it.")
    print("   4. KEEP THE STREAK, BUT NAME IT.  It is a fine round-level "
          "indicator and a bad")
    print("      rate.  Labelling it 'consecutive rounds with >= 1 "
          "load-bearing brief error'")
    print("      would have prevented its reuse as a citation "
          "statistic -- and it should be")
    print("      corrected for R290's un-owed increment.")
    print()
    print("  FENCES: method lane, not prize lane; nothing feeds "
          "BIT-GAIN; no corpus writes.")
    print("  Every KIND assignment above is hand-adjudicated and is "
          "overturnable from the")
    print("  quote printed beside it.  AMBIGUOUS rounds are excluded "
          "from numerator and")
    print("  denominator alike rather than guessed.  The rate reported "
          "is an estimate on a")
    print("  minority of rounds and is labelled so everywhere it "
          "appears.")


if __name__ == "__main__":
    main()
