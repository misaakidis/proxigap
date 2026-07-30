# Holographic QEC (ADH, HaPPY, Knill–Laflamme) — literature scan

Scanner report (feeds R93, task #149 — priority harith-attack round,
2026-07-30), transcribed by the orchestrator. Primary sources: ADH
arXiv:1411.7041 and HaPPY arXiv:1503.06237 (both pdftotext'd);
Knill–Laflamme NOT primary-verified (Wikipedia misses it; WebSearch
synthesis only — flagged). Not banked — a note for R93 to adjudicate.

## 1. Almheiri–Dong–Harlow (arXiv:1411.7041)

- (a) Central claim (abstract, verbatim): bulk locality in AdS/CFT ↔
  quantum error correction; "the version of quantum error correction
  which is best suited to our analysis is the somewhat nonstandard
  'operator algebra quantum error correction' of Beny, Kempf, and
  Kribs"; precise formulation of subregion-subregion duality.
- (b) Reconstruction: causal wedge (weaker) vs entanglement wedge
  (extremal surface) both named; entanglement-wedge question framed as
  "is the code a quantum secret sharing scheme."
- (c) QUANTITATIVE CONDITIONS — the round's strongest hits:
  - EXACT (eq. 3.14): "The code can correct for the erasure of E if
    and only if ρ_RE[φ] = ρ_R[φ] ⊗ ρ_E[φ]" — recovery ⟺ decoupling
    (vanishing mutual information I_RE = 0).
  - APPROXIMATE (eq. 3.23): relax to ‖ρ_RE − ρ_R⊗ρ_E‖₁ ≤ ε = the
    DEFINITION of approximate error correction — a continuous
    DISTORTION measure.
  - LOWER BOUND (eq. 3.24–3.25): nonzero bulk-to-erased-region
    correlation C_φ(O,X_E) forces ‖ρ_RE−ρ_R⊗ρ_E‖₁ ≥ C_φ/(λ_O λ_X) —
    distortion bounded below by computable correlation functions.
  - THE MECHANISM THEOREM (Appendix B, "basic theorem of operator
    algebra quantum error correction"): reconstruction exists because
    g ≡ ρ_E = CC† is "a non-negative hermitian matrix with positive
    trace, [so] it will be invertible on a subspace of E … C has a
    right inverse Cg⁻¹." POSITIVITY ⟹ INVERTIBILITY ⟹ RECONSTRUCTION;
    failure = g degenerates (rank-deficient) = the puncture.
- (d) Erasure tolerance is RADIAL/position-dependent (Fig. 4): deep
  bulk points survive erasures that destroy near-boundary points —
  candidate structural analogue for depth-dependent puncture
  tolerance (flagged, unadjudicated).

## 2. HaPPY (arXiv:1503.06237)

- Abstract (verbatim): perfect tensors with "maximal entanglement
  along any bipartition, which gives rise to an isometry from the bulk
  Hilbert space to the boundary Hilbert space. The entire tensor
  network is an encoder for a quantum error-correcting code" (bulk =
  logical, boundary = physical).
- (a) STABILIZER (Theorem 6, §5.7, exact): "Consider a holographic
  code defined by a contracted network of perfect stabilizer tensors,
  and suppose that the greedy algorithm starting at the boundary
  reaches the entire network. Then the code is a stabilizer code." —
  NOTE: stabilizer-ness itself is CONDITIONAL on a
  no-puncture/no-obstruction hypothesis.
- (b) Isometry (Def. 1, eq. 2.2): T isometry ⟺ T†T = id; the network =
  composition of isometries layer by layer = the encoding map.
- (c) Operator pushing: greedy algorithm absorbs tensors with ≥ half
  their legs contracted; composition of isometries stays an isometry.
- (d) FAILURE MODES: qualitative (Fig. 7, three named: disconnected
  regions; POSITIVE-CURVATURE OBSTRUCTION at the center blocking the
  greedy geodesic; connected-region case) and quantitative (§5.6
  erasure threshold p_c, success 1 − doubly-exponentially-small;
  necessary condition: "there should not be any logical operator
  supported on a constant number of boundary spins which acts
  nontrivially on the central bulk index" — a minimum-distance
  condition; short logical operators = the structural weak point).
- (e) Perfect tensors ⟺ AME states (Def. 2): any n of 2n spins
  maximally entangled with the rest; "best possible protection
  against erasure errors" (extremal).

## 3. Knill–Laflamme (NOT primary-verified)

- PEᵢ†EⱼP = αᵢⱼP (P = code projector, α Hermitian) — necessary and
  sufficient for a recovery operation. Sourced only via search
  synthesis; needs Knill–Laflamme 1997 or Nielsen–Chuang for a hard
  citation. Honest flag.

## The targeted question — scanner's direct answer (unadjudicated)

YES: a named theorem of the exact "reconstruction ⟺
positivity/invertibility" form exists — ADH Appendix B. Recovery
succeeds because and only insofar as a positivity-derived operator is
invertible on its support; a rank-deficient g is precisely a puncture
the recovery map cannot cross. The approximate form (trace-norm ε) is
a continuous distortion measure; the correlation lower bound makes
distortion computable. ADH eq. 3.14 is the condition universally
called complementary recovery/decoupling in later literature (phrase
not in the extracted passages — substance present).

## Scanner's flags

- Strongest CONTENT: ADH App. B (positivity⟹invertibility⟹
  reconstruction); ADH 3.14/3.23 exact-vs-approximate decoupling;
  HaPPY Thm 6's conditional-stabilizer hypothesis (no-obstruction ⟹
  well-behaved code).
- Species-level: both constructions stabilizer-based with
  bulk-boundary isometries — term-by-term check against banked #67
  (crystal comb = stabilizer state) and M7 (fold = isometry/
  co-isometry) now possible from primary definitions.
- Gaps: Knill–Laflamme not primary-verified; ADH §3.5 main-text OAQEC
  derivation and HaPPY App. D (greedy threshold estimates) unread —
  follow-up candidates.
