# SIS / Stern / dual Hahn / percolation / diffraction — scan

Scanner report (feeds P9, P11, the Askey naming, the aperiodic-
diffraction direction; 2026-08-03), transcribed by the orchestrator
from the scanner's text delivery (this scanner instance held a
read-only role). SECONDARY-source items are marked as such — they do
NOT meet the raw-fetch standard and must not be cited as sourced.
Item 2 (SDitH) was omitted this round; follow-up dispatched. Not
banked.

## 1. Stern identification protocol — NO WIKIPEDIA PAGE EXISTS

- CONFIRMED ABSENT from Wikipedia entirely (direct fetch of "Decoding
  methods" — only an unrelated 1989 Stern information-set-decoding
  bibliography entry — plus a zero-result search).
- SECONDARY ONLY (search-synthesized, unverified against primary):
  a three-move ZK protocol for syndrome decoding — prove knowledge of
  a low-weight vector satisfying a given syndrome without revealing
  it; "two blending factors: a permutation and a random vector";
  cheating probability 2/3 (3-pass), 1/2 (5-pass variant); hardness
  cited as NP-hard syndrome decoding for random linear codes,
  cryptanalysis "stable for many years." DATE DISCREPANCY flagged
  unresolved: 1993 vs 1996 across sources.
- Verdict for P9 use: the relation shape matches our crystal relation
  as expected, but NOTHING here is citable yet.

## 2. SDitH / MPC-in-the-head — NOT RESEARCHED THIS ROUND

Scanner's own flag: unintentional omission. Follow-up dispatched.

## 3. SIS / Ajtai — strong exact yield; the P9 answer

- Definition exact (Wikipedia "Short integer solution problem"):
  "Find a nonzero vector x ∈ Z^m such that 0 < ‖x‖ ≤ β and
  f_A(x) := Ax = 0 ∈ Z_q^n"; β < q required to avoid trivial
  solutions.
- Ajtai reduction exact: "solving SIS_{n,m,q,β} with nonnegligible
  probability is at least as hard as solving the GapSVP_γ and SIVP_γ
  for some γ = β·O(√n) with a high probability in the worst-case
  scenario"; m = poly(n), any β > 0, q ≥ βn^c.
- Structured variants present: Ring-SIS (R_q = Z_q[x]/(x^n − 1);
  compactness m ≈ log q vs m ≈ n log q) and Module-SIS ("M-SIS … is
  asymptotically at least as hard as R-SIS and therefore gives a
  tighter bound"). The page's overall posture: both named structured
  variants are AT LEAST AS HARD, not weaker.
- **VANDERMONDE STRUCTURE: CONFIRMED ABSENT.** The page contains no
  statement, either way, about Vandermonde-structured matrices vs
  unstructured SIS. This is the P9 answer at the Wikipedia level: the
  standard source is silent; a specialized source (Vandermonde/RS-
  structured lattice problems) would be needed to move P9 either way.

## 4. Dual Hahn + Askey scheme — name confirmed, one glitch flagged

- Exact ₃F₂ formula transcribed: w_n^(c)(s,a,b) =
  [(a−b+1)_n (a+c+1)_n]/n! · ₃F₂(−n, a−s, a+s+1; a−b+a, a+c+1; 1).
  TRANSCRIPTION GLITCH FLAG: the lower parameter "a−b+a" is almost
  certainly a rendering artifact for "a−b+1" — NOT independently
  re-verified; do not treat as final until checked (follow-up
  dispatched).
- Askey placement confirmed: Racah generalizes dual Hahn; dual q-Hahn
  is the q-analog; member of "the Askey scheme of hypergeometric
  orthogonal polynomials," on the non-uniform lattice x(s) = s(s+1).
- Status for R139's derivation: the NAME is now sourced (dual Hahn,
  Askey scheme); our Eberlein-₃F₂ identity itself was derived
  in-model and does not depend on this page.

## 5. Percolation on trees — threshold sourced, two absences

- Threshold exact: "p_c = 1/(z−1) for a coordination number z";
  restated "for the regular tree of degree z, p_c is equal to
  1/(z−1)." (Binary tree z = 3 ⟹ p_c = 1/2 follows, but see next.)
- Critical exponents for trees/Bethe lattice: CONFIRMED ABSENT from
  the page (exponents given only for d = 2, d ≥ 6 lattices).
- Explicit binary-tree worked example: CONFIRMED ABSENT.

## 6. Baake–Grimm / aperiodic diffraction — ABSENT on every page tried

- "Aperiodic set of prototiles": no trichotomy, no pure-point
  characterization, no cut-and-project/diffraction connection (page
  is the Wang-tile/undecidability cluster — different topic).
- "Quasicrystal": "sharp peaks"/"delta peaks" qualitative only; a
  cut-and-project construction section exists but NO formal statement
  of the pure-point/continuous trichotomy or the diffraction/model-set
  theorem.
- No dedicated "Baake–Grimm" or "mathematical diffraction theory"
  page confirmed to exist; "aperiodic order" page not fetched — gap.
- SECONDARY ONLY (unverified): quasicrystals have pure-point
  diffraction without translational symmetry; "the diffraction
  formula for regular cut-and-project sets can be proven using
  Bochner's theorem"; likely right primary source identified but NOT
  fetched: arXiv:1606.08831, "A short guide to pure point diffraction
  in cut-and-project sets" (follow-up dispatched).

## Follow-up round (same day, transcribed from text delivery)

### 2'. SDitH / MPC-in-the-head — CONFIRMED ABSENT from Wikipedia

"MPC-in-the-head" page: HTTP 404, does not exist. "Post-quantum
cryptography" page searched for MPC-in-the-head, Ishai, Kushilevitz,
Ostrovsky, Sahai, SDitH, Syndrome Decoding in the Head: zero matches —
the page covers only the six approach categories. Every sub-item
(relation, field size, transform attribution, structured parity
checks) is Wikipedia-absent. Non-Wikipedia sources (sdith.org, NIST
PQC submission page) are the next target — dispatched.

### 4'. Dual Hahn lower parameter — Wikipedia genuinely renders "a−b+a"

Re-fetched, read character-by-character across two independent
fetches: the page literally displays ₃F₂(−n, a−s, a+s+1; a−b+a,
a+c+1; 1). Whether this is a Wikipedia typo for "a−b+1" (expected by
analogy with the prefactor (a−b+1)_n) or an intentional form (= 2a−b)
is UNRESOLVED — requires a primary reference (Koekoek–Lesky–
Swarttouw / DLMF §18.25), dispatched. The literal transcription is
reported faithfully, not silently corrected.

### 6'. arXiv:1606.08831 (Richard–Strungaru) — item 6 CLOSED, primary

Method: raw curl of abs page + curl'd PDF through pdftotext; quotes
verified against extracted text.
- Bibliographic: "A short guide to pure point diffraction in
  cut-and-project sets," Richard & Strungaru, J. Phys. A 50:15 (2017).
- THE BAAKE–GRIMM ATTRIBUTION, exact: "It has been argued from the
  beginning that the diffraction of a cut-and-project set should be
  deducible from that of the underlying lattice. However a
  corresponding proof appeared only in 2013 by Baake and Grimm [4]
  for Euclidean superspace." Ref [4] glossed as "a very useful
  compendium … on mathematics of aperiodic order" (the monograph).
- MODEL-SET THEOREM DATED: pure-point diffractivity of cut-and-project
  sets proved by Schlottmann 2000 ("in fact for a more general
  setting than Euclidean space"); regular model set defined exactly
  (Definition 5.2: relatively compact measurable window W, nonempty
  interior, θ_H(∂W) = 0, ⋏(W) = π_G(L ∩ (G×W))).
- BOCHNER'S ROLE, formal (Theorem B.3): positive definite continuous
  φ ⟺ unique positive finite measure σ_φ with φ(x) = ∫χ(x)dσ_φ(χ) —
  the engine turning autocorrelation into a unique diffraction
  measure.
- TRICHOTOMY BY NAME: CONFIRMED ABSENT in this paper (grepped
  "absolutely continuous," "singular continuous," "Lebesgue
  decomposition," "trichotomy" — zero matches). Operational
  pure-point characterization present instead: the normalized
  infinite-volume limit is "a discontinuous limiting function
  vanishing almost everywhere, up to some countable set of Bragg
  peak positions." Route any trichotomy-by-name citation to the
  Baake–Grimm monograph, not this paper.
- BONUS, bridges to banked material: the paper identifies its
  autocorrelation ω∗ω̃ with THE PATTERSON FUNCTION by name ("is also
  called the Patterson function [19]") — a primary-sourced bridge
  between the aperiodic-diffraction literature and the banked
  Patterson/homometric material (R103.4, R113's stress-tensor
  corrections).

## Final round (sdith.org spec v2.0 + DLMF, transcribed)

### 2''. SDitH — CLOSED, primary (sdith.org + spec v2.0 PDF, raw-fetched)

- Scheme: "a digital signature scheme based on the hardness of the
  syndrome decoding problem for random linear codes on a finite
  field"; NIST additional-signatures submission.
- THE RELATION, exact: "a zero-knowledge proof of knowledge of a
  low-weight vector x solution of a syndrome decoding instance
  y = Hx, which is made non-interactive using the Fiat-Shamir
  transform."
- FIELD, with history: v2.0 moved to 𝔽₂ ("Previously, we focused on
  F256 and F251; now, we are using the binary field F2, which offers
  a more conservative security"); an 𝔽₂₅₆ variant retained for speed
  (§6.1).
- ATTRIBUTION VERIFIED against the spec bibliography: MPCitH
  "originally introduced in [IKO+07]" = Ishai–Kushilevitz–Ostrovsky–
  Sahai; prior notable use Picnic.
- STRUCTURE, the nuance that matters for P9: the scheme uses
  STRUCTURED instances (regular syndrome decoding — regularity of
  the error vector's block weights, NOT an algebraic H) as an
  efficiency device, WITH a cited provable reduction ([FJR22] via
  [BBG+24]) back to unstructured random-code SD: "the security …
  still inherits from … the syndrome decoding problem for
  (unstructured) random linear codes. This problem is known to be
  NP-hard."
- P9 reading (orchestrator): the deployed art structures the WITNESS
  and keeps H random-reducible; the crystal structures H itself
  (Vandermonde rows). No deployed scheme reached matches our
  structure axis — the P9 question stays genuinely open, now with a
  sourced map of where the existing reductions do and do not reach.

### 4''. Dual Hahn at DLMF — honest gap; question demoted

DLMF §18.25 raw-fetched: parameter conventions (γ, δ, N; lattice
x = y(y+γ+δ+1)), weight and norm formulas present, but the explicit
₃F₂ defining sum was NOT retrievable as plain text (DLMF renders
equations as MathML/PNG; extraction limitation, not proven absence).
§18.19/§18.20 checked, no "dual hahn" string. The character-level
Wikipedia-vs-primary comparison remains undone; convention mapping
(γδN vs abcs) would be needed anyway. ORCHESTRATOR NOTE, own-knowledge
flag: in Askey-scheme conventions the Pochhammer prefactors match the
lower parameters, so the prefactor (a−b+1)_n strongly implies the
lower parameter is a−b+1 and Wikipedia's "a−b+a" is a typo — an
INFERENCE, not sourced; Koekoek–Lesky–Swarttouw is the outstanding
primary. Materially moot for us: R139's Eberlein-₃F₂ identity is
derived in-model and does not depend on either page; only the NAME's
citation hygiene is affected.

## Flags

- Strongest sourced: the Vandermonde CONFIRMED ABSENT (a decisive
  negative for P9's sourcing state, not a research gap); p_c = 1/(z−1)
  exact; dual Hahn name + Askey placement.
- Gaps carried: item 1 secondary-only + date discrepancy; item 2
  outstanding; item 5's exponents + binary-tree example absent;
  item 6 absent everywhere tried, arXiv:1606.08831 unfetched; item
  4's lower-parameter glitch.
- Precisions vs brief: Wikipedia's only named structured-SIS variants
  are Ring/Module, both at-least-as-hard — the "structure can weaken"
  concern (Merkle–Hellman lesson) has no Wikipedia-level instance for
  SIS.
