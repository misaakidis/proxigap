# CDPR / log-unit lattice / Dirichlet unit theorem / cyclotomic units — scan

Scanner report (feeds R96, task #156, 2026-07-30), transcribed by the
orchestrator. ACCESS NOTE: primary CDPR unreachable (the arXiv ID
1509.01752 in the brief was WRONG — resolves to an unrelated paper;
CDPR lives on IACR ePrint 2015/313 (403 bot-blocked) and Peikert's page
(503)). All CDPR quotes are ONE CITATION-HOP removed, via Ng–Toma
arXiv:2405.13420 which restates CDPR Theorems 3.1/4.1 verbatim with
original numbering. Treat as primary-quality with flagged indirection.
Not banked — for R96 to adjudicate.

## 1. CDPR (via Ng–Toma restatement)

- (a) Setting (exact): cyclotomic units b_j = (ζ_q^j−1)/(ζ_q−1),
  C = ⟨−1, ζ_q, b_j⟩; "the logarithm embedding Log(C) is a sublattice
  of the log-unit lattice Log(O_K*) … the vectors b_j = Log(b_j) form
  a basis of Log(C)."
- (b) MAIN GEOMETRIC THEOREM (CDPR Thm 3.1, exact): "all ‖b_j^∨‖ are
  equal, and ‖b_j^∨‖² ≤ 2|G|⁻¹·(ℓ(q)² + O(1)), where ℓ(q) satisfies
  L(1,χ) ≥ 1/ℓ(q)." Mechanism: "bounds on L(1,χ)⁻¹ from the
  well-known bounds 1/ℓ(q) ≤ L(1,χ) ≤ ℓ(q)."
  **CORRECTION to the R96 brief's framing: the bound is UNCONDITIONAL
  and elementary** — classical two-sided L(1,χ) bounds, no GRH, no
  zero-free-region machinery. GRH enters only in LATER refinements
  (Ng–Toma's own Thm 3.1 asymptotic, 2024; also
  Okumura–Sugiyama–Yasuda–Takagi explicit improvements). The
  edge-of-critical-strip non-vanishing is what makes L(1,χ) bounded at
  all, but CDPR's theorem uses only its elementary form.
- (c) Algorithmic consequence (CDPR Thm 4.1, exact): Babai round-off
  with the bounded dual basis recovers ±ζ^j·g from g′ = g·u
  (u a cyclotomic unit) with probability α, for distributions whose
  Log(g) projections are < c√q·(log q)^{−3/2} — the attack on
  principal-ideal schemes.
- (d) LOAD-BEARING CONDITIONALITY: CDPR ASSUME (not prove) the index
  [Log(O_K*):Log(C)] is small — "As in [CDPR], we assume that the
  index … is small." By the index theorem (item 3) this index is h⁺.
  The machinery is conditional on h⁺ small — open in general, believed
  small for power-of-2 conductors, NOT proven in these sources.
- (e) Power-of-2 explicit numerics: NOT FOUND (Ng–Toma is prime-q;
  the cited Holzer–Wunderer–Buchmann generalization is two-odd-prime-
  power conductors, not 2^k). Genuine gap.

## 2. Dirichlet's unit theorem (sourced exact)

- Units ≅ torsion × ℤ^{r₁+r₂−1}; log embedding image "is a lattice" in
  the sum-zero subspace; regulator R = |det of the submatrix| (any
  column deleted), fundamental-domain volume R√(r+1).
- Effectivity: the page frames regulator difficulty as COMPUTATIONAL
  ("cumbersome to calculate"), not theoretical ineffectivity. No
  Brauer–Siegel, no Siegel zeros anywhere.

## 3. Cyclotomic unit (sourced; stub page)

- Definition: products of (ζ_n^a − 1) forms.
- INDEX THEOREM (exact, unattributed on page): "The index of this
  subgroup of real cyclotomic units … within the full real unit group
  is equal to the class number of the maximal real subfield" — i.e.
  = h⁺, exactly the quantity CDPR's assumption needs. Kummer/Sinnott
  attribution NOT on the page (sourcing gap).

## Targeted answers (scanner's, unadjudicated)

- YES: CDPR's dual-norm bound is a genuine quantitative theorem about
  distances in exactly our log-space (power-of-2-family conductors in
  scope via prime-power statements), with L(1,χ) dependence — but in
  its original form the L-input is ELEMENTARY, so R96 must not
  over-claim critical-strip depth. The "first archimedean input not
  capped by R68" question is live but must be priced against the
  elementary character of the bound.
- BRAUER–SIEGEL/ineffectivity: ABSENT from every source checked —
  clean cluster-wide negative. The R96 item-4 hypothesis (rhyme =
  regulator-ineffectivity inheritance) has NO support in these
  sources; it needs its own dedicated sourcing (Brauer–Siegel theorem
  page / Siegel zero literature) before any banking.

## Scanner's flags

- Strongest CONTENT: CDPR Thm 3.1 (with the unconditional-elementary
  correction attached); the h⁺ conditionality (load-bearing); the
  index theorem = h⁺.
- Access gap: CDPR one-hop-removed; wrong arXiv ID in the brief
  corrected here for the record (ePrint 2015/313 is the primary).
- Open: power-of-2 numerics; Kummer/Sinnott attribution;
  Brauer–Siegel sourcing (if item 4 proceeds).
