# Round plan — how the work informs FRI, compressors, and other information transformations

*2026-07-23, orchestrator. Branch `claude/fri-compressor-opus-research-ra6tg3`. User
directive: continue the research on how our results inform (1) FRI, (2) compressors,
(3) other information "transformations"; use reusable Opus depth agents per
`RESEARCH_METHODOLOGY.md`; benchmark against other tools/algorithms. Committed up front
for restart safety.*

## The three tracks (one Opus agent each, reused across follow-ups)

### Track A — FRI: from our theorems to deployed pricing (benchmark vs tools)
Deliverable: `notes/fri_deployment_benchmark.md`.
What our proved results (norm rigidity past Johnson in the covered strip, degree-stratified
cluster theorem for bounded-degree/FRI folding lines, delineation f = ord_n(p), saturation
boundary = Crites–Stewart corrected conjecture boundary) change for FRI/STIR/WHIR pricing —
benchmarked against how deployed systems actually price soundness (ethSTARK 2021/582 proven-vs-
conjectured toggle, Plonky3, RISC Zero, SP1, Stwo/Circle-M31, Binius additive domains).
Concrete numbers: for real deployed parameter sets, security bits under (a) Johnson-proven,
(b) our covered-strip theorem, (c) the up-to-capacity conjecture. Extends (does not redo)
`deployed_field_design_and_ledger.md`, `it_lens_for_fri_starks.md`, `crites_stewart.md`,
`FRI_TRANSFER.md`.

### Track B — Compressors: prior-art fence + empirical benchmark
Deliverable: `notes/diamantane_prior_art_and_benchmark.md` + `experiments/bench_compressors*`.
The pun-guard question first: syndrome coding of sparse sets is classical — PinSketch
(Dodis–Ostrovsky–Reyzin–Smith, BCH syndrome sketch), Minsky–Trachtenberg–Zippel CPI set
reconciliation, IBLTs. What exactly is OURS in Diamantane (candidates: the two-fluid
condensate peel via systematic absence on smooth 2-power domains; the melting-curve boundary
as the worst-case-list statement; the compressor↔FRI identity "Crystalline = Diamantane
iterated along the renormalization flow")? Then a real benchmark on identical sparse subsets
of mu_n at the README grid: Diamantane vs general-purpose (zstd/xz/bzip2/brotli on the
indicator bitmap) vs sparse-set coders (Golomb–Rice, Elias–Fano, arithmetic-coded bitmap) vs
set-reconciliation sketches; sizes + times + the entropy baselines already in rust/README.md.

### Track C — Other information transformations
Deliverable: `notes/transformations_survey.md` (ranked, tagged).
Where else the worst-case-list / proximity-gap / residue-degree machinery bites: Ethereum
data availability sampling (PeerDAS — RS on roots of unity: is the relevant guarantee unique-
decoding, list, or proximity? at-source check), erasure-coded storage, compressed sensing /
Prony–super-resolution (syndrome decoding = sparse exact recovery over F_p; melting curve as
the exact-recovery threshold — pun-guard this against RIP/spark vocabulary), KZG-vs-FRI
polynomial commitments, folding/accumulation schemes, network coding (there is a parked
`experiments/network_coding_headroom.py`). Rank by groundedness; every claim tagged.

## Method discipline for this round
- Generators are the three Opus agents; ADVERSARIAL JUDGES are separate agents spawned after
  delivery (no self-grading). Orchestrator commits (agents write files, do not commit).
- Every claim tagged per `RESEARCH_METHODOLOGY.md` §3; at-source verification for any cited
  external result; retractions written as first-class outputs.
- Benchmarks must be reproducible: scripts under `experiments/`, results JSON committed.

## Repo state note (2026-07-23)
A lagging replica briefly served a stale `main` (`9b7755d`, pre-correction
`sweep32_consequences.md`); verified our `ce96273` line is the strict superset; stale line
preserved locally at `refs/backup/formula-line`. Remote main == our base.
