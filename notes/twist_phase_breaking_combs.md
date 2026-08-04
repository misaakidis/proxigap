# Is the twist the phase? What breaks the gauge in reality?
# And the comb experiment suite

Orchestrator note (2026-08-04, user: "is the twist the phase?
what breaks the gauge symmetry in reality? ask tomographer to
implement experiments with a comb"). Feeds R222 (after R221);
the comb suite is commissioned to the tomographer in parallel
(spec in §3 — the tomographer's copy is the dispatch message;
this section is the record). Consult duties: R221 (in flight —
the twist = gauge candidate; this round composes with its
outcome), the phase-is-the-angular addendum (banked with
R145's configuration-space naming), R147 (the AGL split), R173
(the N-vs-H part-error precedent), R209 (Γ-not-J — the window
not closed under the unit action; the measured instance), the
9504-check invariance-commutes-with-fold theorem (Λ-module
run), R153/R156 (SSB and Higgs verdicts), R219/R220 (combs as
duality fixed points; saturation), R199 (two-row form). Not
banked.

## 1. Is the twist the phase? NO — the twist is the phase's UNIT

The typing is the answer, and R173's N/H discipline is the
instrument:
- THE PHASE is the ANGULAR COORDINATE (banked: phase is the
  angular) — additive, N-side: a phase SHIFT is a translation
  of the angular position.
- THE TWIST is a UNIT u acting by DILATION — multiplicative,
  H-side: re-twisting maps the pairing λ^{xy} to λ^{uxy},
  RESCALING the angular clock rather than advancing it.
- One sentence: **the twist is not the phase; it is the choice
  of angular UNIT — which rotation counts as one click. The
  phase is the clock's hand; the twist is the clock's
  calibration.** The two are the two halves of AGL (N
  translations, H dilations), and conflating them would be
  R173's part error again — same groups, same discipline.

## 2. What breaks the gauge symmetry in reality? THE WINDOW —
##    explicit, not spontaneous

- THE DYNAMICS NEVER BREAKS IT: the unit action commutes with
  the fold (the banked invariance theorem — 9504 checks, 0
  failures). Gauge symmetry survives time.
- WHAT BREAKS IT IS EVERY OBSERVER-SIDE CHOICE THAT NAMES A
  SCALE: the band's WINDOW {1..q} is not closed under the unit
  action (R209's Γ-not-J is the measured instance — not closed
  even under the sign unit); the MARKER ROW (row 1) names a
  generator; the binary expansion names a digit convention.
  Candidate: **the gauge is broken by the window — the
  verifier's selection of rows is the symmetry-breaking choice;
  the base object and its dynamics are gauge-invariant, and
  every breaking in the corpus is a probe-side selection.**
- THE TYPED CONTRAST WITH PHYSICS (the round's sharpest
  candidate): physics breaks gauge symmetry SPONTANEOUSLY (a
  condensate picks a direction; the Higgs mechanism — whose
  in-model verdicts are banked, R153/R156: no mechanism, mode
  killed). The crystal breaks it EXPLICITLY (a choice picks a
  scale). **The crystal's gauge breaking is explicit, not
  spontaneous: a window, not a condensate.** Two-row form on
  any "in reality" reading — the in-model statement is the
  theorem side; mapping any of this to electroweak breaking is
  rendering-side and unclaimed.
- COMPOSITION WITH §3 (registered for the round): combs are
  DILATION-INVARIANT (a unit maps μ_d to μ_d — subgroups are
  preserved), so **the combs are the gauge-invariant states**
  — the duality's fixed points (R220) and the gauge's fixed
  points are the same family. If the tomographer's suite
  verifies this at scale, the comb family is: arrow-closed,
  duality-fixed, gauge-invariant, and uncertainty-saturating —
  four banked/measured characterizations of one family, to be
  typed (are they four consequences of one property?) — a
  candidate consolidation for R222 with the four-failure-mode
  file open on the desk.

## 3. THE COMB EXPERIMENT SUITE (tomographer commission — record)

E1. FIXED-POINT AND INVARIANCE CHECKS AT SCALE: comb ↦ comb
    under Fourier (the R219 5/5 extended across n, d);
    dilation-invariance of every comb (u·μ_d = μ_d); the comb
    ladder under the fold (squaring maps μ_d onto μ_{d/2} for
    even d — verify the exact image law and its odd-d case).
E2. THE UNCERTAINTY LANDSCAPE (the suite's prize-adjacent
    measurable): |supp f|·|supp f̂| measured for (i) all combs
    (= n exactly, the floor), (ii) comb perturbations (one
    element moved/added/removed — how fast saturation
    degrades), (iii) SPORADIC-PAIR DIFFERENCES vs their matched
    null: where does the sporadic sector sit on the uncertainty
    landscape — near the saturation floor (structured) or at
    generic heights (the null's location)? Pre-registered
    dichotomy, counting law, orbit sampling with verified
    invariance, per current practice.
E3. THE TWO-OBSERVER BUDGET SPLIT: for combs, the syndrome
    observer and the query observer (R220's banked pair) have
    budgets d and n/d — measure the identification cost of a
    comb from each side (how many probes to pin d and the
    coset) and verify the equal-budget claim the fixed-point
    property implies.
E4. GAUGE ORBITS: orbit sizes of non-comb configurations under
    the unit action (gauge equivalence classes) — the
    distribution of orbit sizes across configuration families,
    with combs as the fixed points (size-1 orbits... verify:
    orbits of the SET μ_d — the comb config — vs pointwise);
    report the orbit-size spectrum.
Deliverables: experiments/comb_suite.py + manifest + out +
notes/comb_suite.md; standard rules (pull-rebase, explicit
pathspecs, no corpus/ROUTES/DEEP edits, no model-ID strings,
exact trailer); forward-validation tables at inversion walls;
feasibility stated before results.

## For R222 (after R221)

(a) BANK §1 (twist ≠ phase; the clock's-calibration sentence;
the N/H typing with R173 cited as the precedent). (b)
ADJUDICATE §2: the window-breaks-the-gauge candidate (R209's
measured instance + the invariance theorem as the two legs);
the explicit-not-spontaneous contrast typed with the SSB
verdicts cited; two-row fence on "in reality." (c) ADJUDICATE
the four-characterizations composition (arrow-closed,
duality-fixed, gauge-invariant, saturating — one property or
four?) USING the tomographer's E1/E2 data if landed; the
four-failure-mode file governs any consolidation sentence. (d)
Adjudicate E2's dichotomy result if landed (the sporadic
uncertainty landscape — either verdict banks; counting law
loud). (e) Fences: type discipline; R214 two tests; nothing
feeds BIT-GAIN; append-only §R222; corpus tools only, lint 0
count-gated; explicit pathspecs; standard trailer.
