# Session 2026-07-22 — conceptual results from dialogue, captured

*Orchestrator. Items settled in conversation with the user but not previously written into
the corpus. Canon terms per Amendments 1-6. Cross-references to agent notes where the
quantitative side landed separately.*

## 1. Diamantane vs the best existing compressors — the honest comparison

- **Position-only sparse sets: Diamantane does not win and nothing could.** Floor is
  log2 C(n,w) ≈ w log2(n/w); arithmetic/enumerative coding meets it to O(1). Diamantane
  emits 2w syndromes of log2 p bits with p > n forced, hence a constant-factor loss
  ≈ 2 log2 p / log2(n/w) (measured 5-11x at deployment points). The paper must not claim
  otherwise.
- **Where the optimality claim lives:** the source is a w-sparse VECTOR over F_p (positions
  and values), entropy ≈ w log2 p in the melting-curve regime log p >> log n. There the
  ratio is ≈ 2, and the route from 2 toward 1 (half the syndrome budget sufficing) is the
  v=1 law's half-threshold separation, conditional on C1. That is the content of
  "Shannon-optimal ⟺ C1".
- **Class advantages no entropy coder has:** linear (O(log n) update per insert/delete vs
  full re-encode), robust (it IS a decoder — corruption below the melting curve corrected
  for free vs one flipped bit destroying an arithmetic-coded stream), composable (outputs
  are the layers Crystalline commits; a zstd stream proves nothing).
- **Paper-ready line:** entropy coders achieve the floor but produce opaque, fragile,
  non-composable bits; Diamantane pays the opacity price ≈ log n / 2H and buys linearity,
  robustness, and verifiability — and C1 is precisely the statement that no further price
  is owed.

## 2. The split field design (base + extension) — rationale as settled

- Conflict: Diamantane wants log p minimal (every bit above the melting-curve minimum is
  pure overhead); Crystalline wants |field| large (per-round survival ~ n/|F|).
- Resolution: DATA vs PROBE. Data (codeword, NTT, syndromes, layers, commitments) stays in
  the base field F_p at the melting-curve minimum; RANDOMNESS (folding challenges, batching
  coefficients) is drawn from the extension F_{p^k} via a cheap binomial (x^5-2 over
  BabyBear, x^2-7 over Goldilocks). ~4x faster than a native 128-bit field at equal
  commitment security (field_search_artifacts.md, exhaustive confirmation).
- Two disjoint base fields per artifact: FORBIDDEN by composition — Crystalline's layers
  ARE Diamantane outputs; a field crossing needs a nonarithmetic bridge (bit decomposition
  + hashing) that destroys the linearity making layers syndromes. Nested fields, not
  disjoint ones.
- Caveat (quantified in field_search_artifacts.md): the BASE governs the proved
  past-Johnson coverage strip; the extension buys security bits but cannot buy coverage.
- Paper-ready image (use once): the crystal is grown in the smallest field that sustains
  it; the probes that interrogate it live in the extension. Bulk and instrument, one
  lattice.

## 3. Design-space map: fields, folds, operations

- **Two disjoint fields:** no (composition argument above). The one hard exclusion.
- **Field staircase down the tower [OPEN, promising]:** each decimation step halves the
  domain and shrinks surviving degree, so the melting-curve minimum log2 p DECREASES with
  depth — deep layers are over-provisioned in a single-field tower. Switching to smaller
  primes mid-descent is the lattice-crypto "modulus switching" move; the norm map lives
  inside one field's tower, so the crossing step needs its own soundness proof. None of our
  theorems currently cover it. First new architectural question the theory poses rather
  than answers; candidate dedicated investigation.
- **Different folds = different crystal system, paid in symmetry:** the 2-power
  multiplicative fold is distinguished (G4: norm map; all rigidity theorems proved along
  it). Mixed-radix folds (decimation by 3 on cube-triples, G1) are legitimate but
  NON-centrosymmetric — they lose the selection rule's Neumann protection; literally the
  piezoelectric case: a channel that did not exist becomes one that must be bounded.
  Additive folds (subspace polynomials, Binius): G2 dichotomy — defect forms N^Θ(m) vs our
  O(1); provably the bad branch.
- **Different operations (circle group, ECFFT elliptic curves):** outside the current
  theorems — delineation's governing quantity f = ord_n(p) only exists inside the
  multiplicative group. Under investigation (circle_ecfft_domains agent); working
  hypothesis: circle = our crystal in the quadratic extension (f=2 twisted crystal, THE
  ROOT mirrored to n | p+1); ECFFT = isogeny-chain flow without global isomorphism to μ_n,
  disorder ensemble shifting from primes to curves-at-fixed-p.

## 4. Field-choice reasoning preserved from dialogue

- Mersenne31 exclusion for OUR object: v2(p-1) = 1 — no 2-power domain beyond {±1} in the
  multiplicative group; Circle STARKs escape via the circle group, which changes the
  object (see §3). Not a performance judgment.
- BabyBear selection: unique ≤31-bit prime of fast shape with v2 ≥ 27 (later confirmed
  exhaustively); 62-bit products leave lazy-reduction headroom in 64-bit accumulators;
  4 lanes per 128-bit SIMD register; deployed standard (Plonky3, RISC Zero, SP1) — the
  benchmark is legible to the community and reinvents nothing.
- Measured (rust/): BabyBear proving ~25-30% faster than Goldilocks even on a 64-bit
  machine; gap widens on 32-bit/SIMD targets.

## 5. Six + seven crystal lessons

Captured separately at time of dialogue: crystal_lessons_optimality.md (six lessons) and
crystal_lessons_security.md (seven, incl. the CRYSTALS-Kyber self-averaging identification
subsequently deepened in pq_crystals_connections.md, and the Fiat-Shamir quench heuristic
now under dedicated investigation).
