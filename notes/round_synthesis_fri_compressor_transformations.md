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

## 2. Open tasks surfaced by the round — ALL FOUR EXECUTED AND JUDGED (2026-07-23, second wave)

All four ran as an open-attack round (same protocol: generate → judge → correct; judges
`judge_open_attack_round.md`, `judge_circle_transfer.md`). Outcomes:

1. **Descent / e₂-dial → RESOLVED NEGATIVE, airtight** (`descent_e2_dial_attempt.md`): the
   degree-stratified theorem's two [THM] escape sectors (low-degree; low-weight/near-codeword)
   are BOTH evaded by the worst-case fold generator — `deg e_o = n₂−1` for any non-antipodal
   error, `wt(e_o) ≈ 2δ*n`; the near-codeword carve-out applies but is VACUOUS (cost-0 radius
   exceeds the covering radius). Open case named: the high-weight-odd-part / folding-vulnerable
   fold line, gated on arithmetic self-averaging with **no FRI-native shortcut**. The
   (c)-column's conditionality is irreducible by FRI-specific structure. By-product [THM]:
   the fold-peel identity.
2. **Circle f=2 covered-strip transfer → WRITTEN, judged, scoped** (`circle_covered_strip_
   transfer.md`): the 62-bit field budget (residue degree f=2 doubles v_p in the char-0 norm;
   archimedean ceiling invariant — judge re-derived, NOT a conjugate double-count) was already
   [THM corpus] (`circle_ecfft` §1.3, delineation §3); the note carries it through to the strip:
   the abstract M31 circle code gets a **Goldilocks-budget strip (0.169, 0.207)** at ρ=1/2,
   n=2^20 — but the deployed Stwo x-line/Chebyshev code numbers are **transport-conditional**
   (x-line↔RS dictionary unaudited). Prices the benchmark's N/A cell; does not overturn its
   fence.
3. **FRI-DAS repricing → the round's surprise, judged and rescoped** (`fri_das_repricing.md`):
   the 31-bit strip REVIVES at short codewords — nonempty iff `n ≤ 2^⌊2log₂p(√ρ−ρ)−1⌋`. NOT
   deploying PeerDAS (1D, n=2^13: empty); the revival is a **design rule for future
   full-2D-danksharding columns (k=256, n=2^9: δ*=0.338 vs δ_J=0.293, +15.5% proved-list
   radius on 31-bit)** and any short-codeword FRI-DAS. Existence = unconditional arithmetic,
   on-hypothesis (judge-checked).
4. **ethSTARK absolute-bit calibration → SOUND outright** (`ethstark_absolute_bits.md`):
   validation gate passed (eq. 10 reproduces published s=79/104/140 to <0.15 bit, honest not
   fitted); substituting δ*=0.561 into ethSTARK's own formula: **79→57 / 104→74 / 140→97
   queries (~30% fewer openings)** or +26/+37/+52 bits at fixed s — every number priced as
   what self-averaging would buy (per #1, no cheaper route exists).

### Remaining opens after the second wave (ranked)
1. **Arithmetic self-averaging** (C1-adjacent) — now known to be THE gate for every deployed
   soundness conversion (fold sector), with no FRI-native shortcut. Unchanged as the campaign's
   central conjecture; the second wave sharpened its perimeter, not its interior.
2. **The x-line↔RS transport audit** (circle): the one lemma between the abstract circle strip
   and real Stwo numbers.
3. **Prior-art sweep on the degree-stratified theorem** (`lit_sweep25` outstanding) before any
   publication novelty claim.

## 3. Method ledger for the round

3 generators + 3 independent judges + generator-applied corrections; 3× SOUND-WITH-CORRECTIONS,
0 FATAL; 3 MAJOR findings (fold-transfer overbooked as [THM]; benchmark numbers wrong in the
harsh direction; DAS regime conflation), each recorded as a dated CORRECTION block in the note
it corrects, per `RESEARCH_METHODOLOGY.md` §6. All external load-bearing claims re-verified at
source by the judges (DORS cs/0602007; ethSTARK 2021/582; Plonky3 config.rs; 2026/1055 +
2026/1367 abstracts verbatim). Reproducibility: `experiments/fri_pricing_table.py`,
`experiments/bench_compressors.py` + committed JSON regenerate every quantitative table.
