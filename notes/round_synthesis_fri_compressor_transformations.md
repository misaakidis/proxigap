# Round synthesis — FRI, compressors, and other information transformations

*2026-07-23, orchestrator. Closes the round of `round_plan_fri_compressor_transformations.md`.
Full loop ran: three Opus generators (Tracks A/B/C) → three independent adversarial judges →
corrections applied by the generators with dated CORRECTION blocks. All three verdicts:
SOUND-WITH-CORRECTIONS, no FATAL findings. Corrected notes: `fri_deployment_benchmark.md`,
`diamantane_prior_art_and_benchmark.md`, `transformations_survey.md`; judge notes:
`judge_fri_deployment.md`, `judge_diamantane_benchmark.md`, `judge_transformations_survey.md`.*

## 0. The round in one sentence

> **Our work informs an information transformation exactly where worst-case-past-Johnson
> arithmetic on a smooth multiplicative domain is the binding resource — that is one deployed
> regime (Goldilocks-class FRI) and one unbuilt frontier (past-Johnson FRI-DAS) — and
> everywhere else the honest deliverable is a precise, tagged negative.**

## 1. What survived verification, per track

### FRI (Track A, post-correction)
- Every high-performance deployment prices each query at capacity `log₂(1/ρ)` bits under the
  up-to-capacity conjecture — disproved at its boundary; the unconditional Johnson floor is
  exactly half, at every rate. [VERIFIED src: ethSTARK's own s=41 conj vs s=104 proven]
- Our covered strip `(γ*, γ_J)` is a **proved third radius**: at ethSTARK proven parameters
  (s=104, ρ=1/4, 61-bit base) it yields **+25 proved LIST-bits** (δ*=0.578 vs δ_J=0.5),
  recovering ~15–27% of the factor-2 depending on rate — **conditional on the
  list→proximity-gap transfer, which is OPEN for the worst-case fold line** (the [THM] sector
  covers scalar/near-codeword/low-degree lines only; fold coverage needs the unproven descent).
  NOT yet deployable; Johnson remains the honest proved radius today.
- The strip is **empty at all 31-bit fields for deployed n ≥ 2^16** (threshold
  `log₂p > (1+log₂n)/(2(√ρ−ρ))`: 42.0 at ρ=1/4, 50.7–60.4 at ρ=1/2, n=2^20–2^24) — and the
  judge *strengthened* this: the degree-stratified theorem's in-phase requirement is itself
  field-gated above BabyBear. The industry's small-field turn moves out of our theorem's reach;
  the precise negative is the product.

### Compressors (Track B, post-correction)
- **Diamantane's mechanism is classical**: it is PinSketch (DORS BCH/RS syndrome sketch,
  [VERIFIED at source cs/0602007]) on μ_n; decode = Prony = Berlekamp–Massey; failure boundary
  as implemented = textbook unique-decoding radius (Λ_max never exercised by the artifact).
- **PARTIAL-ours, reinforced at source**: the two-fluid condensate peel (full-μ_{d₀}-coset
  syndrome invisibility with the 2w < d₀ window) appears NOWHERE in DORS — generic code-coset
  invariance ≠ domain-specific full-coset invisibility (no primitive-BCH analogue; odd group
  order). The decomposition on smooth 2-power domains is narrowly ours; the vocabulary is not
  a capability.
- **Benchmark (measured, reproducible)**: Diamantane loses on size (4–16× above entropy;
  Golomb–Rice sits ~1% off the floor) and on decode time (~100–1900× at n=2^20). On condensate
  workloads it beats structure-blind sparse coders 3.2–24.7× while general-purpose compressors
  still beat it ~6–18×. Its non-classical distinction is not compression at all: **the syndrome
  is literally the FRI prover's per-layer emission** — one construction read twice (static
  losslessness / interactive soundness) — a code-reuse and framing fact, [ANALOGY]-grade.
- Method note: the judge found Track B's errors clustered in the HARSH direction — the
  verification mill corrects over-harshness as a spin failure too, both directions.

### Other transformations (Track C, post-correction)
- **Ethereum DAS, split verdict**: deployed PeerDAS/KZG is erasure-decoding + commitment
  binding — past-Johnson machinery honestly irrelevant. FRI-based DAS (FRIDA line, 2026/1055)
  reaches beyond unique decoding **up to Johnson** (MCA-proven); our past-Johnson strip is the
  **next, unbuilt frontier** — IF FRI-DAS pushes past Johnson, our covered strip is the proved
  resource it would spend; the late-2025 MCA-past-capacity disproofs motivate the arithmetic
  route. (Regime conflation caught by the judge; corrected with a dated block.)
- **Prony/sparse recovery over F_p**: the above-unique-threshold ambiguity count IS the RS
  list size (classical); what is ours is its past-Johnson VALUE `Λ_max = Λ₀` on smooth μ_n —
  the quantity spark/coherence theory does not evaluate.
- **Kills stand**: regenerating codes (MDS pun), Freivalds/PIT (channel-floor term, not
  source-condensing), robust streaming (adaptive-vs-seed axis; though a genuine second bridge
  was salvaged: the 2w deterministic-recovery price randomized streaming avoids paying).

## 2. Open tasks surfaced by the round (ranked)

1. **The descent / e₂-dial** (`cluster_count_covered_cells_degree_stratified.md` §8): cap the
   FRI fold generator's degree at child rate → lands the fold sector in [THM] → converts the
   +25 ethSTARK bits from conditional to unconditional. The single highest-value FRI-native
   open lemma; everything in Track A's (c)-column gates on it.
2. **Circle f=2 covered-strip transfer** (Stwo/M31): the f=2 arithmetic is closed in the
   corpus; the covered-strip statement over the circle domain is unwritten — would extend our
   purchase to a deployed 31-bit system through the twisted route.
3. **FRI-DAS repricing table** (unique / Johnson / covered-strip / capacity): the DAS analogue
   of Track A's table, quantifying what the past-Johnson frontier would buy commitment-size-wise.
4. **ethSTARK absolute-bit calibration**: plug −log₂Λ₀ + commit terms into eq.10/eq.19 for a
   system's-own-units delta.

## 3. Method ledger for the round

3 generators + 3 independent judges + generator-applied corrections; 3× SOUND-WITH-CORRECTIONS,
0 FATAL; 3 MAJOR findings (fold-transfer overbooked as [THM]; benchmark numbers wrong in the
harsh direction; DAS regime conflation), each recorded as a dated CORRECTION block in the note
it corrects, per `RESEARCH_METHODOLOGY.md` §6. All external load-bearing claims re-verified at
source by the judges (DORS cs/0602007; ethSTARK 2021/582; Plonky3 config.rs; 2026/1055 +
2026/1367 abstracts verbatim). Reproducibility: `experiments/fri_pricing_table.py`,
`experiments/bench_compressors.py` + committed JSON regenerate every quantitative table.
