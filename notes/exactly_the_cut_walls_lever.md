# Exactly-the-cut: the walls, the lever question, and sporadic
# equidistribution

Orchestrator note (2026-08-04, user: "what does exactly-the-cut
imply for the walls? can it become a lever? can we prove that the
sporadics as equidistributed mapped to either perfect randomness,
primes, or the non-sporadic distribution, or their whole class?").
Prize track. Feeds R184 (proposed slot: immediately after R178,
before R181 — prize-track priority) and a builder batch (P-CUT +
values, specced in §5). Counting law active on every phrasing.
Not banked.

## 1. First, an identity: R159 and R177(c) are ONE measurement

The level-0 norm is (up to sign) the product of the odd-row values
of the difference: N_0 = ∏_{r odd} g(ζ^r). Each odd row where g
vanishes mod p contributes (at least) one factor of p, so

    v_p(N_0) = Σ_{r odd} v_p(g(ζ^r)) ≥ #{odd rows vanishing},

with equality iff every vanishing is FIRST-ORDER. At the census
cells q = 2 the window contains exactly ONE odd row (row 1). So:
- R159's "valuation exactly 1, zero spread" and R177's "zero
  surplus odd-row vanishing" are THE SAME FACT in two coordinate
  systems, PLUS one increment neither stated alone: the row-1
  vanishing is first-order (no p² touch), else the valuation
  would exceed the row count.
- **P-CUT (pre-registered, builder-assignable, cheap, decisive):
  at cells with q > 2, sporadic level-0 valuation = the number of
  odd window rows EXACTLY (q/2), with zero spread.** q = 4 cells
  predict valuation exactly 2; q = 8 predict 4. A miss in either
  direction is major news: below = the window rows are not
  independent conditions on sporadics; above = surplus or
  higher-order vanishing exists after all. (Verify the identity's
  sign/multiplicity bookkeeping at q = 2 first — PRECONDITION-
  TEST-FIRST.)

## 2. What exactly-the-cut implies for the walls

- CHAR-0 CONTEXT, the mechanism it mimics: over ℚ the odd rows
  form ONE Galois orbit, so vanishing at one odd row forces
  vanishing at all — forces blockhood. Mod p (admissible, trivial
  decomposition group — R103/R177) NOTHING forces propagation —
  yet the sporadics behave as if char-0 rigidity still governed
  their out-of-window behavior: 0/16,024 against a null of ~7%.
  **The sporadics inherit char-0-strength rigidity outside the
  window with no visible mechanism enforcing it.** That
  unexplained rigidity is the round's central object.
- NULL-MODEL DUTY FIRST: the ~7% null was unconditioned (matched
  support profile, no collision condition). Before "anomaly" is
  claimed, price the CONDITIONAL null — does conditioning on
  in-window vanishing suppress out-of-window chance vanishing
  through the weight constraint? Estimate at small cells. If the
  conditional null is also ~7%, the zero is a real anomaly; if it
  crashes toward 0, exactly-the-cut is partly bookkeeping.
- WALL 1 (R111, symmetry): no-surplus is evidence AGAINST any
  hidden extra invariance on the sporadic sector — a symmetry
  evader would need surplus structure and the measurement finds
  none. The wall is corroborated, not weakened.
- WALL 3 (R126, no-index): the vanishing locus is CONSTANT across
  all sporadics (= the window, exactly). A constant invariant
  discriminates nothing — consistent with no-index; exactly-the-
  cut cannot itself become the discriminating quantity R126
  forbids.
- WALL 2 (R124, second-moment) NON-CONFLATION, mandatory: exactly-
  the-cut is a LOCUS statement (where sporadics vanish), not a
  COUNT statement (how many there are). It carries no
  concentration content and no FPRAS-inversion risk. Any
  equidistribution work in §4 must be typed value-type vs
  count-type before proof is attempted (count-type carries the
  inversion).

## 3. Can it become a lever? The VALUATION GAP target

The lever-shaped statement, assembled from §1+§2:

    **THE VALUATION GAP (conjecture, target): for colliding pairs,
    v_p(N_0) ∈ {q_odd, ∞} — exactly the window count (sporadic,
    all first-order, no surplus) or infinity (block). Nothing in
    between.**

- Status: measured at q = 2 (R159+R177 as one fact); P-CUT extends
  the test to q = 4, 8. The proof target underneath is the
  INCREMENT LEMMA: one surplus odd-row vanishing (or one
  second-order touch) forces blockhood. That is a mod-p rigidity
  statement of exactly the genre the 13-row lemma needs — and it
  is SMALLER than the lemma: one row's increment, not thirteen
  rows' forcing.
- RELATION TO THE PRIZE, stated with the counting law: the 13-row
  lemma in tower form is row-1-vanishing per level (R159 banked);
  row 1 is an odd window row at every level. A proven increment
  lemma would be the first mod-p rigidity theorem ON THE SPORADIC
  SECTOR — new genre — but whether it FEEDS the lemma is exactly
  the gate the counting law guards. Until the gate passes it is a
  lens with an unusually good pedigree: it is the first candidate
  born from a measured zero-of-16,024, not from a rephrasing.
- HONEST DIFFICULTY: the increment lemma quantifies over all
  {−1,0,1} vectors of bounded support; sparse-polynomial root
  bounds over μ_n mod p are exactly the subtle regime (the wall's
  1996 pedigree). Expected first outcome: a clean statement +
  small-cell exhaustive verification + a named obstruction, not a
  proof.

## 4. The equidistribution program (the user's third question)

Four comparison targets, each typed and with its honest machinery:
- (a) VS PERFECT RANDOMNESS — VALUE-TYPE, SAFE, TESTABLE NOW: for
  sporadic pairs, are the out-of-window odd-row VALUES g(ζ^r)
  equidistributed in 𝔽_p*? (Blocks are degenerate at 0; the
  tomography's SPREAD verdict is the character-basis sibling and
  says "matches null" in one projection already.) Builder item:
  histogram + KS-type statistic vs uniform, sporadic vs
  conditional null, at the three validated cells. Provable-
  adjacent via Weil-type bounds on the value sums [OK names
  fenced until scanned].
- (b) VS THE PRIMES: the primes analogy read honestly is the
  CRAMÉR-MODEL move — "structured set behaves pseudorandomly" —
  and the corpus already has its instance: R13's annealed count
  IS the sporadics' Cramér model, banked, with condensation
  (R85/R112) as the measured departure from it. Expected verdict:
  the primes mapping adds ZERO new bits beyond the banked
  annealed frame — price it and close it, unless the round finds
  a specific prime-analogous law (density across p; see (c)).
- (c) VS COUNTS ACROSS p — COUNT-TYPE, INVERSION-FENCED: the
  sporadic locus is variety-shaped and the repo already carries
  the machinery (experiments/sporadic_variety_irred.py — Lang–
  Weil ratio test; the R2/R26 monodromy round — CONSULT both
  before any new claim). Lang–Weil + monodromy is the honest
  proof machinery for "counts across p equidistribute per the
  geometry": what is provable is #V(𝔽_p) ~ c·p^d with error
  p^{d−1/2} IF absolute irreducibility/dimension are established.
  Pull the prior rounds' status (irreducible? which cells?) and
  state what a proof would give — with the R124 fence: any
  statement implying count CONCENTRATION at the knife-edge is
  inversion-risky and must be typed before proving.
- (d) THE WHOLE CLASS: "characterize the class" = the variety
  description itself (the sporadic variety's components over ℤ) —
  that is not equidistribution but classification; its status
  lives in the sporadic_variety_* prior work; summarize what is
  known, name what is missing.

## 5. Builder batch (tomographer — takes priority over the queued
##    syndrome-probe audit; prize track)

B1. P-CUT: at q = 4 and q = 8 cells (small n where the census is
    exhaustive — reuse the R159/R177 classifier), compute sporadic
    level-0 valuations. Pre-registered: exactly q/2, zero spread.
    Verify the §1 identity's bookkeeping at q = 2 first.
B2. VALUES: out-of-window odd-row value distribution in 𝔽_p*,
    sporadic vs CONDITIONAL null (condition the null on in-window
    vanishing — importance-sample if needed; state the method),
    plus the unconditioned null for continuity with R177. Report
    histograms + a uniformity statistic, no interpretation.
Deliverables: experiments/pcut_and_values.py + _out.txt +
notes/pcut_and_values.md; standard rules.

## For R184 (proposed: right after R178)

(a) BANK the §1 identity (R159 ≡ R177(c) + first-order increment)
after verifying the bookkeeping; adopt P-CUT as a registered
prediction (builder B1 may land first — adjudicate its result if
so). (b) BANK the §2 walls readings: char-0-mimicry as the central
unexplained rigidity (with the CONDITIONAL null priced first —
precondition-test-first); wall-1 corroboration; wall-3
locus-constancy; wall-2 non-conflation typed. (c) ADJUDICATE the
§3 valuation-gap target: statement, small-cell verification
status, the increment lemma as proof target with its honest
difficulty named, the counting-law gate explicit — lens until
passed, pedigree noted. (d) RUN the §4 program's paper half:
consult R2/R26 monodromy + sporadic_variety_* prior art and
report their actual status; type each equidistribution claim
value/count; price the primes analogy against the banked annealed
frame; adjudicate builder B2's values result if landed.
(e) Fences: no route claims; the walls cited by name; nothing
feeds BIT-GAIN without the gate; append-only §R184; corpus tools
only, lint 0; explicit pathspecs; standard trailer.
