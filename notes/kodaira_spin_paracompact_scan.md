# Kodaira vanishing / spin structures / paracompactness — literature scan

Scanner report (feeds the R94 appendix / R90, 2026-07-30), transcribed
by the orchestrator. Sources: three Wikipedia pages (live HTML),
targeted. Not banked — for the reasoner to adjudicate. VOCAB/CONTENT
flags are the scanner's, unadjudicated.

## 1. Kodaira vanishing theorem

- (a) Exact statement (Kähler form): compact Kähler M, L positive
  holomorphic line bundle ⟹ H^q(M, K_M⊗L) = 0 for q > 0.
- (b) Proof mechanism: ABSENT — no Bochner–Kodaira–Nakano identity, no
  curvature-positivity argument on the page; only "until 1987, the only
  known proof in characteristic zero was however based on the complex
  analytic proof and the GAGA comparison theorems." Sourcing gap for
  the identity itself.
- (c) Char p: Raynaud confirmed exact ("Raynaud (1978) showed that this
  result does not always hold over fields of characteristic p > 0").
  Deligne–Illusie confirmed BUT UNDERSPECIFIED: "in 1987 Pierre Deligne
  and Luc Illusie gave a purely algebraic proof" — the page does NOT
  state the hypotheses (W₂(k)-liftability, dim < p). **THE ROUND'S KEY
  GAP**: the downstream thesis "our crystal is char-0-liftable so the
  D-I hypothesis holds" CANNOT be checked against this page; needs
  Deligne–Illusie 1987 itself or technical notes on the method. The
  hypotheses as recalled by the orchestrator (W₂-lifting + dim < p) are
  from memory, correctly flagged as unverified-this-round.
- (d) Frobenius splitting: absent from the page.

## 2. Spin structure

- (a) Existence (exact): "a spin structure exists on E if and only if
  the second Stiefel–Whitney class w₂(E) vanishes."
- (b) Classification (exact, torsor form): "the set of the isomorphism
  classes of spin structures on M is acted upon freely and transitively
  by H¹(M, ℤ₂)."
- (c) Spin^c (exact): exists iff orientable and w₂ is in the image of
  H₂(M,ℤ) → H₂(M,ℤ/2) (equivalently the third integral
  Stiefel–Whitney class vanishes) — the "w₂ lifts integrally"
  weakening.
- (d) Metaplectic: bare See-also pointer, ZERO content (same
  named-not-unpacked pattern as NbE, Ostrowski).
- (e) Dirac (exact, terse): "Dirac operator is a square root of a
  second order operator, and exists due to the spin structure being a
  'square root'."

## 3. Paracompact space

- (a) Definition: every open cover has a locally finite open
  refinement.
- (b) PAYOFF (exact iff): "A Hausdorff space is paracompact if and only
  if it admits partitions of unity subordinate to any open cover."
- (c) Stone's theorem (exact): "Every metric space is paracompact."
  **CORRECTION to the orchestrator's assumed fact:** the page does NOT
  say all manifolds are paracompact — it says every CW complex is, and
  gives the LONG LINE as an explicit non-paracompact manifold.
  Paracompactness is an imposed hypothesis on manifolds, not automatic.
- (d) Purpose (exact): "Partitions of unity are useful because they
  often allow one to extend local constructions to the whole space"
  (integral of differential forms as the worked example).
- (e) Non-examples: long line, uncountable products, Prüfer manifold,
  Sorgenfrey plane. Zariski/AG content: completely absent (as
  predicted).

## Scanner's flags (unadjudicated)

- Strongest CONTENT: w₂ existence criterion + spin^c weakening;
  paracompact ⟺ partitions-of-unity (exact iff) for the
  local-to-global-glue thesis.
- KEY GAP (flagged strongly): Deligne–Illusie hypotheses not stated on
  the page — the crystal-liftability argument rests on
  orchestrator-recalled hypotheses, unverified this round. Source D-I
  1987 before banking anything that leans on the exact conditions.
- Correction: "manifolds are paracompact" is false as stated (long
  line); qualify to second-countable/metrizable manifolds if used.
- Metaplectic: pointer-only; the banked Weil-representation material
  (#53, R62) remains the program's own source for the symplectic-spinor
  side.
