# Smooth-domain list decoding: cover note and reading order

*An entry point to this repository's investigation of the list-decoding and
mutual-correlated-agreement challenges of Arnon–Boneh–Fenzi, "Open Problems in
List Decoding and Correlated Agreement" (ePrint 2026/680), for Reed–Solomon codes
on a smooth (FFT/FRI-native) evaluation domain. 2026-07-19.*

## One paragraph

Neither grand challenge is solved. What this corpus contains is: (i) a
**machine-checked reduction** of mutual correlated agreement to a worst-case
list-size kernel on a smooth domain, and a **machine-checked list bound in the
interior regime** (`s > w√p`); (ii) a proof that the **fixed-`w` case at code
dimension `k = Θ(s)` is polynomial** — the exact regime the literature leaves
open — via a tilted Littlewood–Offord / Halász argument that dodges the
Cauchy–Schwarz "`√q` wall"; and (iii) a **reduction of the remaining prize regime
(`w = Θ(s)`, a constant gap below capacity) to a single, empirically-confirmed
statement in ℓ-adic monodromy** — reached independently from additive
combinatorics and from algebraic geometry, which converge on it. The endpoint is a
clean problem for an arithmetic geometer, with a fully classical `w = 2` toehold.

## Status at a glance

| Result | Status | Where |
|---|---|---|
| MCA ⇒ list-kernel reduction (4 generator regimes) | **proved, machine-checked**, audited faithful to 680 | `list_challenge_680.md`; `Proxigap/LineDecoding.lean`, `TwoTierMCA.lean` |
| Interior list bound `Λ_max ≤ A + C(w√p+m−1,m)` | **proved, machine-checked** | `majorization.md`; `Proxigap/Majorization.lean` |
| μ_s-symmetry, poly condensate (Sivek tower) | **proved, machine-checked** | `condensate_rigidity.md`; `Proxigap/Rigidity.lean` |
| Fixed `w`, `k = Θ(s)`: `Λ_max ≤ poly·max(1,A)` | **theorem** (tilted Halász) | `notes/halasz_w2_proof.md`, `kernel_synthesis.md` |
| Diagonal-exact moment-curve energy `R_2 = 2s²−s` (Halász input) | **proved, machine-checked** | `Proxigap/*` (commit `a4743ea`); `higher_energy.md` |
| Subgroup Vinogradov main conjecture (V) `R_k ≤ poly(D_k+N_k)` | **open; empirically tight** (`w=2,3`); burden localizes to dense `ξ` | `higher_energy.md`; `notes/lit_sweep13_growing_w_monodromy_V.md` |
| Prize (`w = Θ(s)`) ⇔ joint independence / large monodromy of `P(ξ)=Σ_{a∈μ_s}ψ(ξ·(a,…,a^w))` | **open; Gaussian-law-confirmed**; step 1 done (`T_0` rank 1, `k≤w` exact); sharp target = `k=3` twist spectrum `∼p^{5/2}` | `monodromy_w2_problem.md`, `monodromy_w2_execution.md`, `monodromy_setup.md` |

All Lean theorems use only the standard axioms (`propext`, `Classical.choice`,
`Quot.sound`), no `sorry`. Every quantitative claim has a reproducible script under
`experiments/`.

## Reading orders

**For an arithmetic geometer (the live problem).**
1. `monodromy_w2_problem.md` — the self-contained ℓ-adic monodromy problem, with
   the elementary target moments and the two genuine subtleties. *Start here.*
2. `higher_energy.md` — why that monodromy statement is what the whole prize
   reduces to (the subgroup Vinogradov main conjecture), and the numerics.
3. `monodromy_setup.md` — the general-`w` sheaf setup, Larsen's alternative, and
   the `w = Θ(s)` uniformity frontier.
4. `notes/lens_ag_combinatorial.md` — the AG-vs-combinatorial lens comparison and
   the assembler thesis (why `√q` is the RH exponent, why Halász beats it).

**For a list-decoding / 680 reader.**
1. `list_challenge_680.md` — the account in 680's terminology: the two challenges,
   the reduction, the interior theorem, the boundary structure.
2. `kernel_synthesis.md` — the master map: the one open statement, its seven
   equivalent faces, what is proved / 2-power-forced / open.
3. `open_problem.md` — the standalone conjecture (max fiber of the power-sum map on
   a subgroup), for circulation.

**For an additive combinatorialist / analytic number theorist.**
1. `open_problem.md` → 2. `higher_energy.md` (the `R_k` main conjecture) →
3. `dual_cube.md` and `coding_reframe.md` (the Halász / bounded-height-codeword
   assembler and why MacWilliams is `±1`-lossy).

**For someone auditing what is actually proved.**
`Proxigap/Majorization.lean`, `Rigidity.lean`, `LineDecoding.lean`,
`TwoTierMCA.lean` (build with `lake build`; check axioms with `#print axioms`),
and the interior write-up `majorization.md`.

**For a STARK designer / practitioner.**
1. `notes/stark_playbook.md` — 15 actionable items, each tagged with its backing
   (Lean / audited / theorem / conjecture). *Start here.*
2. `linter/` — the parameter linter: GREEN/AMBER/RED verdict for any
   (field, n, ρ, δ), every claim traceable to a Lean theorem or audited row.
3. `notes/ethereum_fri_pcs.md` — which deployed systems are in scope and which
   design knobs this research moves.
4. `notes/audit_rsmca_unsafe.md` — the independently replayed unsafe floor
   (KoalaBear/M31 at `n = 2²¹`), i.e. where parameters are provably broken.

## The arc, in one line each

- `gas_pair_lemma.md` — the second-moment factorization and the level-set object.
- `condensate_rigidity.md` — max fiber = μ_d-coset condensate + gas; symmetry;
  the coset count is poly (Sivek for `s=2^v`).
- `coding_reframe.md` — the kernel is an RS coset weight distribution; MacWilliams
  is exponentially lossy on the `±1` restriction.
- `dual_cube.md` — a `w`-dimensional dual character sum; Mahler measure 1; gives
  the *second moment*, not the max.
- `fold_descent.md`, `bilinear_2power.md` — the fold decomposition and the proof
  that both decorrelation halves are 2-power-forced.
- `stepanov_cube.md` — the Stepanov route; closes bounded `w`; the fold-tower
  degree reduction is [NOT FOUND] and structurally blind to the gas.
- `lens_ag_combinatorial.md` — the assembler thesis: swap Cauchy–Schwarz for
  Halász / Katz monodromy; the `√q` wall is the assembler, not the arithmetic.
- `higher_energy.md`, `monodromy_setup.md`, `monodromy_w2_problem.md` — the
  convergent endpoint.

## Honest scope

- **The Johnson bound is proved unconditionally**, so *deployed* FRI/STIR/WHIR
  soundness does not rest on any open item here. The open problem is the barrier to
  pushing the list radius (hence prover rate) from Johnson toward capacity on a
  worst-case smooth domain.
- Two claims flagged and corrected by an internal validation pass: an earlier
  "sign-layer closure" was overstated (it is a thin, MRSS-contingent, full-support
  bound — see `fold_descent.md`), and an MDS-exponent was off by a factor `p` (see
  `coding_reframe.md`). Both corrections are in the bodies, not just the log.
- Foundational claims are anchored on ePrint 2026/680 and the Boneh prize talk;
  no reliance on unrefereed material.

## Contact of the mathematics

The single sentence to hand forward: *establish large geometric monodromy for the
family `P(ξ) = Σ_{a∈μ_s} ψ(ξ_1 a + ⋯ + ξ_w a^w)` on `𝔸^w`, uniformly for `w` up to
`Θ(s)` — the `w = 2` case is classical (Gauss/Salié), and success closes
Reed–Solomon list decoding above the Johnson bound on smooth domains.*
