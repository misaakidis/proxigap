# Self-averaging toward infinity, and what the fold's minimization
# says about RG flow

Orchestrator note (2026-08-04, user: "what about arithmetic self
averaging toward infinity? what does the fold's minimization tell
us about renormalization group flow?"). Extends
notes/self_averaging_status.md; the minimization half is
CONDITIONAL on R179's adjudication (in flight). Feeds R187 (after
R186). Not banked.

## 1. Self-averaging toward infinity: TWO limits, and they disagree

"Toward infinity" is two different limits, and the split answer of
R186's brief refines into a disagreement between them:

- LIMIT ONE — p → ∞ AT FIXED n (the vertical/arithmetic family):
  here self-averaging is PROVABLE-ADJACENT. The sporadic locus is
  variety-shaped; Lang–Weil gives #V(𝔽_p) ~ c·p^d with error
  p^{d−1/2} once absolute irreducibility and dimension are
  established (the repo's own machinery,
  experiments/sporadic_variety_irred.py; the Katz lane V.MELLIN
  named — R184e reported both). Counts across p equidistribute
  per the GEOMETRY: arithmetic self-averaging toward infinity
  HOLDS in this limit, and it is theorem-shaped.
- LIMIT TWO — n → ∞ AT THE KNIFE-EDGE (the prize's joint scaling):
  here the banked frame says the OPPOSITE is the conjecture's
  content. R85: harith IS condensation, and a concentration
  result would disprove it; R124's inversion makes it operational.
  **"Arithmetic self-averaging toward infinity" at the knife-edge
  IS the refutation lane: proving it would disprove harith;
  harith true means it fails forever.** The empirical probe of
  which way the limit goes is exactly #139 (count/E[count] as
  p → threshold at larger n) — the frontier item, again.
- THE SENTENCE THE ROUND SHOULD EARN: **the two infinities
  disagree, and harith lives in the gap** — geometry restores
  self-averaging when n is held fixed and p runs off; the
  knife-edge tuning holds the system at the exact scaling where
  condensation (conjecturally) survives the limit. The prize
  parameters are a PATH to infinity chosen so that the
  Lang–Weil regime never takes over.
- FENCE: the v = ∞ reversed-scope-stamp family (R174 chaos, R175
  wild solutions, R178 genus 1 — flexible-at-∞) is a DIFFERENT
  pattern: those are tower-limit statements (v → ∞), not
  ensemble limits (n, p → ∞ at fixed v-per-n structure). Do not
  merge the two infinity families; if the round finds a real
  bridge, that is a finding — but the default is separation.

## 2. The fold's minimization vs renormalization group flow

The banked fence first, quoted duty: RG FLOW is earned VOCABULARY
that "must not be cited as a result" (R116/R168 — pull verbatim).
The minimization reading (R179's item (b), conditional on its
adjudication) lets the fence be SPLIT rather than merely
maintained:

- RG HAS TWO HALVES. (i) THE BLOCKING MAP — coarse-grain, discard
  fine content. (ii) THE COUPLING FLOW — the effective couplings
  run under blocking (the beta function, fixed points, critical
  exponents). These are separable, and the crystal's relation to
  them is opposite:
- THE BLOCKING HALF THE CRYSTAL OWNS EXACTLY: the fold is
  DECIMATION — a 2-to-1 real-space blocking (merge antipodes,
  consume odd rows) with EXACT bookkeeping (Landauer rows R142,
  the conservation law R157). And the minimization reading
  upgrades "a blocking scheme" to "THE blocking scheme": the
  Myhill–Nerode quotient is universal/minimal — the unique
  quotient by indistinguishability-under-surviving-tests. **The
  crystal's RG blocking is canonical (scheme-independence by
  universal property), where textbook real-space RG must choose a
  scheme and live with the artifacts.** (Conditional on R179
  banking the minimization placement.)
- THE FLOW HALF THE CRYSTAL OWES: there are NO couplings to run —
  the layer is unopened (R169), the free spectrum is
  equipartition-white by identity (R175b), so the beta function
  is IDENTICALLY ZERO for the trivial reason that its argument
  is empty. No nontrivial fixed points: the flow is ABSORBING,
  reaching the terminal object in exactly v steps (R174) — a
  terminus, not a fixed point with a basin. Critical exponents
  and anomalous dimensions are LAYER DEBTS (R175c's one-debt
  consolidation: they are flux/nonlinearity phenomena).
- WHAT THE MINIMIZATION ADDS THAT IS NEW: (i) RELEVANCE IS
  QUANTIZED — "relevant vs irrelevant operator" becomes the v₂
  grading: an observable's survival depth under blocking is
  exactly its shell index, an integer; no continuous dimension,
  no anomalous part (absent-with-reason: the layer). (ii) THE
  IRRELEVANT SET IS THE DISCARDED TEST SET — the odd sector,
  which the tomography/block-degeneracy theorem showed is
  exactly where sporadics (and only sporadics) are visible: **in
  RG language, the sporadic sector is pure irrelevant-operator
  content — invisible to every coarse-grained description, dying
  at the first blocking step (R159's absorption).** This is the
  R112/R140 descent kill in RG costume; counting law — a lens,
  and the lens must cite its antecedents.
- PROPOSED FENCE UPGRADE for the round to adjudicate: the R116/
  R168 fence splits into "BLOCKING: earned, theorem-backed (fold
  = canonical decimation)" and "FLOW: vocabulary only, owed by
  the layer" — replacing a blanket prohibition with a typed one.
  Only if R179's minimization placement banks; otherwise the
  blanket fence stands unchanged.

## For R187 (after R186; conditional items gated on R179)

(a) BANK the two-limits disagreement (§1): Lang–Weil
self-averaging in the vertical limit (status from the prior-art
scripts reported, not overclaimed — "provable-adjacent" until the
irreducibility inputs are established), the knife-edge limit as
the refutation lane (R85/R124 verbatim), the path-to-infinity
sentence, and the #139 pointer; the two-infinity-families fence
explicit. (b) ADJUDICATE the RG split (§2): the blocking/flow
separation; canonical-decimation upgrade CONDITIONAL on R179;
beta ≡ 0 by empty argument; absorbing-not-fixed-point terminus;
quantized relevance = v₂ grading; sporadics as pure
irrelevant-operator content with antecedents cited (R112, R140,
R159); the fence-upgrade proposal adjudicated (blanket → typed)
— either verdict banks. (c) Fences: R116/R168 quoted verbatim
before anything RG-flavored is written; counting law on every
prize-adjacent phrasing; no route claims; nothing feeds BIT-GAIN;
append-only §R187; corpus tools only, lint 0; explicit pathspecs;
standard trailer.
