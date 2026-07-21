# RESULTS — consolidated results index

*Compiled 2026-07-20. Purpose: ONE reference collecting every named formula,
theorem, lemma, and open core across the whole program, tagged by status and
pointing to its source note and/or Lean location. This is an index, not a
rewrite of the proofs — read the cited note/Lean file for the argument.*

**Relationship to other synchronization artifacts.** `objects.md` (repo root)
remains the canonical glossary of OBJECTS and EDGES (names, fields, levels) —
this file does not fork or duplicate it; every row below that has an
`objects.md` counterpart says so and defers to it for the object's *identity*.
`notes/CORPUS.md` remains the reading map (which order to read notes in,
primers, tooling). This file is the third leg: a flat, status-tagged ledger of
*results themselves*, organized by track, for someone who wants to know
"what has actually been proved/measured/refuted, and where," without reading
40 notes end to end. No consolidated document of this kind existed before
this file (confirmed by survey — `objects.md` is object/edge-centric, not a
theorem ledger; `CORPUS.md` is a reading map with one-line file roles, not
status tags per result).

**How this file was built.** Six parallel research passes (one per track
below), each re-reading the source notes/Lean files directly and reporting
status tags *as literally stated in the source*, not upgraded for confident
prose. This corpus has a measured ~50% historical retraction rate on
confident claims (see `notes/session_review_2026-07-20.md`); treat every
[DERIV]/[MEASURED] entry as exactly that, not as a near-theorem.

## Status tag legend

| Tag | Meaning |
|---|---|
| `[THEOREM]` | Lean-checked, or rigorously proved on paper with no known gap |
| `[PROVED]` | Proved (paper-rigorous) but not yet formalized in Lean |
| `[MEASURED]` | Numerically/computationally observed; not proved |
| `[DERIV]` | Heuristic derivation, reduction, or argued-but-not-rigorous step |
| `[CITED]` | Imported from published literature (external theorem) |
| `[OPEN]` | Unresolved |
| `[REFUTED]` | Claimed at some point, then retracted/disproved — **kept here so it is not re-tried** |

Track partition follows the task's own framing: MCA ladder / list-track /
monodromy Layer-1&2 / Target-E / fold-descent, plus two tracks that turned
out to be large enough to need their own sections (admissibility/arithmetic,
and a literature-sweep ledger that cuts across all tracks).

---

# TRACK A — MCA ladder (line-decoding → ε_mca)

*Canonical objects: `objects.md` "Objects" table + "Proved edges" section
(B1–B22 namespace note: B1–B10 = MCA ladder / line→MCA; B11–B22 = MDS-coset
slices — do not collide the two series in prose). Root sources:
`dichotomy_lemma.md`, `bridging_lemma.md`, `lines_above_johnson.md`,
`map_680.md`.*

## A1. MCA ladder B1–B10

| # | Statement | Status | Source | Lean |
|---|---|---|---|---|
| B1 | `\|G\| > N_{t+1}·⌊(n−\|Z\|)/(t+1)⌋ + n·L_pers(a₀−t) ⟹` collinear (n+1)-family | [THEOREM] | `bridging_lemma.md` §B1 | `LineDecoding.lean` `mcaErrorLE_of_lineKernel_sharp` |
| B2 | scalar lines `f₂=s·f₁` cost ≤ 1/q unconditionally (no list hypothesis) | [THEOREM] | `bridging_lemma.md` §B2 | `LineDecoding.lean` `mcaBadFrac_le_of_scalar` |
| B2⁺ | near-codeword generator stability: `f₂=v+e`, `v∈𝒞`, `wt(e)=w ⟹ ε_mca(δ→δ+w/n)=0` | [THEOREM] (Lean now closes an earlier internal tag conflict — see Inconsistencies §Z1) | `bridging_lemma.md` §B2⁺ | `LineDecoding.lean` `mca_pairAgree_of_near_codeword`, `mcaBadFracProx_eq_zero_of_near_codeword` |
| B3 | `ε_mca(𝒞,δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q`; sharpened form deletes the `L` input entirely | [THEOREM] | `bridging_lemma.md` §B3 | `LineDecoding.lean` `mcaErrorLE_of_lineKernel_nonscalar` + 680 Thm 4.22 (external, quoted not Lean'd) |
| B4 | distinct-challenge clusters share ≤ m₂ points; concentration regime **δ<(1−ρ)/2** (below Johnson — self-corrected, not above) | [THEOREM] | `bridging_lemma.md` §B4 | `LineDecoding.lean` `slope_agrees_on_inter`, `card_inter_le_of_distinct_challenges`, `challenge_eq_of_two_clusters` |
| B5 | k-subset at ≥3 distinct challenges ⟹ one collinear family; `N_t ≤ 2·C(n−\|Z\|,k)/C(t,k)` | [THEOREM] | `bridging_lemma.md` §B5 | `LineDecoding.lean` `same_challenge_inter_le`, `collinear_of_triple`; `Bracket.lean` `RSCode_agreement_le` |
| B6 | far-generator case reduces to list quantities (narrows the open problem) | [PROVED] (prose only) | `bridging_lemma.md` §B6 | none (explicitly prose-only) |
| B7 | domination: `N_t ≥ \|Λ(𝒞,1−t/n,f)\|` for every word; drove Correction #3 (subfield-aware benchmark replacing refuted top-field-only form) | [THEOREM] | `bridging_lemma.md` §B7 | `LineDecoding.lean` `cluster_of_close_zeroFree` |
| B8 | half-quenched moment: `E_{f₂}[off-zero cluster count] ≤ A(t+1)` for every f₁; exceptional-generator fraction ≤ q⁻ˢ+n/q | [THEOREM] (fully Lean'd incl. summed form) | `bridging_lemma.md` §B8 | `LineDecoding.lean` `card_agree_ge_le`, `card_agreeOn_eq`, `card_generators_cluster_le`, `sum_generators_cluster_le` |
| B9 | two-tier decomposition (any extension degree): extension-challenge cluster of a base-valued line = (base cluster)×(generator-list member) | [THEOREM] | `bridging_lemma.md` §B9 | `TwoTier.lean` `twotier_components`; collapse in `TwoTierCollapse.lean` `twotier_collapse`; B9⁺ in `TwoTierMCA.lean` `poly_basis_decomp`, `twotier_pairAgrees_RS` |
| B10 | translation invariance: `mcaBadFrac` invariant under codeword translation of either word; capstone = scalar 1/q + class bounds at some translate of every non-scalar line | [THEOREM] | `bridging_lemma.md` §B10 | `LineDecoding.lean` `agreesOn_sub_mem_iff`, `pairAgreesOn_translate_iff`, `mcaBadFrac_translate`, `mcaErrorLE_of_lineKernel_main` (supply-target capstone) |

**Attribution notes** (external-novelty scoping, `objects.md` "Attribution
ledger"): single-word translate invariance is classical folklore — never
claim novelty. B10's two-word line invariance + coset-leader supply package,
and B8's "∀f₁/almost-all-f₂" quantifier shape, are both **[NOT FOUND]** in
BCIKS/BCHKS/Hab/GG25 (lit sweep #3) — genuinely new.

## A2. MDS-coset slices B11–B22

*None of B11–B22 is Lean-formalized — verified only by Python scripts
(`verify_B20/21/22.py` etc. under `experiments/`). All in `bridging_lemma.md`.*

| # | Statement | Status |
|---|---|---|
| B11 | weak cluster bound `N_t ≤ C(M,t)` for `t>m₂` | [THEOREM] |
| B12 | seed bound, `e₂=0`: `N_t ≤ C(M,t)/C(M−k−1,t−k−1)` | [THEOREM] |
| B13 | seed bound, general `e₂`: `s₀=m₂+1`, `N_t ≤ C(M,t)/C(M−s₀,t−s₀)` | [THEOREM] |
| B14.0–d | q-factor via per-point extension | [PARTIAL]; B14.d is an **[OBSTRUCTION]** (combinatorics alone can't restore the q-factor) |
| B14.a/b/i | relative seed identity / fixed-D₀ extension / line-meets-code ⟹ N_t=1 | [THEOREM] |
| B15 | `e₂=0 ⟹ D` is MDS `[n,k+1,n−k]` | [THEOREM] |
| B16 | weight-1 cosets poly-sharp past k+1 | [THEOREM] (cites Bonneau; Davydov–Marcugini–Pambianco, external) |
| B17 | max spor≤k+1 ⟹ N_t=0 for t≥k+2 (covers deep holes) | [THEOREM] |
| B18 | unique-decoding strip: `N_t≤1` for `t≥n−τ` | [THEOREM] |
| B19 | `W=d−2` near-deep-holes | [THEOREM] |
| B20 | weight-2 coset spectrum collapse (B21 special case) | [THEOREM] |
| B21 | weight-W spectrum collapse for `W≤τ` | [THEOREM] |
| B22 | `N_{k+2} ≤ 1+C(n−2,k−1)`; poly(n) only for `k=O(1)` | [THEOREM] |

**Open in A2 (explicit):** (1) constant-rate high-band `B*` for `2≤W≤τ` at
`k=Θ(n)` (B22's binomial is exponential at constant rate); (2) cosets with
`W>τ` (non-unique leaders).

## A3. Rung / fold-descent

| Result | Status | Source | Lean |
|---|---|---|---|
| **Rung Identity**: `agr_n(c,r) = 2·agr⁽²⁾ + S`, exact, unconditional, every word r | [THEOREM] (0 sorry; **not root-wired** — standalone build only, per `lean_status.md`'s isolation discipline) | `notes/rung_theorem.md`; verified `verify_rung32.py`, `verify_rung2w.py`, `verify_rung_curve.py` | `Proxigap/Rung.lean` `rung_agr`, `rung_agr_evenWord_evenSector` |
| E-type bound: mixed member has ≤ `⌊(m−2)/2⌋` E-type fibers | [THEOREM] with corrected scope (breaks for m≥6 in naive form; corrected from an earlier m≥7 claim) | `rung_theorem.md` | — |
| **Kernel-equivalence lemma** (E_w max-fiber form ⟺ windowed S-census form; B⟹A the useful direction) | **[DERIV]** as tagged in its own source; `objects.md`'s Proved-edges list carries it with no downgrade tag (see Inconsistencies §Z2) | `rung_theorem.md` | none |
| Merge Lemma (CA/line ledgers): per-slope Hankel/Berlekamp–Massey identification, one rung down | [DERIV], not Lean'd | `notes/merge_lemma_CA_line.md` | none |
| Descent-certificate roadmap step 1 (list ledger ↔ Hankel dictionary) | [DERIV] | `notes/descent_certificate_roadmap.md` §1 | none |
| "Priced rung" / class quenched ceiling for degree-≤D polynomial word classes | **[REFUTED as useful]** — dominated by the trivial degree bound; self-retracted same note | `notes/s_census_pricing.md` §3 | — |
| Valuation-parity lemma `A²=yB² ⟹ A=B=0` | [THEOREM] | `s_census_pricing.md` §1 | none |
| Deterministic S-ceiling for polynomial pair-parts | [THEOREM] | `s_census_pricing.md` §2 | none |
| Rung/curve-sector T1–T5 empirical program (32→16→…→128→64 descents) | [MEASURED] (`FACT-C`); wall-clock scaling prediction **[REFUTED in magnitude]** (predicted 30–60min, actual ~9.4h) | `descent_certificate_roadmap.md` §6 | — |
| Experimental per-rung Curve certificate packet | [OPEN], explicitly "not rs-mca / Paper D authority" | `notes/descent_rung_packet_experimental.md` | — |
| Exact N1 rate at toy n=16: `96(p−1)/p²` | [FACT-C] | `s_census_pricing.md` §14+ | none |
| Analytic Weil-style `p^{−δ}` main term for the almost-all-fiber program | **[REFUTED as stated]** — measured flat, not decaying; superseded by exact codim-1/2 decomposition | `s_census_pricing.md` §13 ("P2 FAILED") | — |
| Tower-induction `hstep: E(v+1)≤C·E(v)` multiplicative step | **[REFUTED]** — 12/24 prime counterexamples | `notes/tower_induction_lemma.md` §9.1 | — |
| Tower-induction affine replacement (`C≤1 ⟹` logarithmic accumulation) | [THEOREM, Lean] but its own hypothesis `C≤1` is **[REFUTED]** (25–30% of prize-band primes exceed 1); net effect **vacuous** for this application (§14: "measuring coefficients of a recursion that carries no information") | `tower_induction_lemma.md` §9–14 | `Proxigap/TowerInduction.lean` `tower_excess_affine`, `tower_excess_affine_log` (**not root-wired**) |
| `TowerStepInterface.LiftingStep` (uniform-in-p relative-quadratic splitting/inertia bound) | [OPEN] — ~~sole remaining input to the tower route~~ but the **route itself is empty**: the homogeneous channel carries a median share of *exactly* `0` of the excess (max `0.6%`, `s=32,64,128`), so level-`v` excess is native, not inherited, and the recursion transports nothing. Discharging `LiftingStep` would not close anything. | `tower_induction_lemma.md` §15.2 | `Proxigap/TowerStepInterface.lean` `excess_le_of_liftingStep` (conditional, Lean) |
| `E_ℂ(s)` char-0/lifting channel exponent | ~~[OPEN], resting on a `min`-over-6-primes heuristic~~ **[THEOREM, Lean]** — the heuristic is **[REFUTED]** (7.7% spread on its own `p`-independence validation) and replaced by the exact `E_ℂ(s) = 15s³−45s²+40s`; exponent is exactly `3`, not the fitted `3.1`. **Contradicted the Track-F row below; corrected 2026-07-20.** | `notes/char0_E_exact.md`; `tower_induction_lemma.md` §15.3 | `Proxigap/Char0Assembly.lean` `E_closed_form` |
| Fold-tower descent: `E_2` = profile⋉sign decomposition | [THEOREM], verified | `fold_descent.md` | none |
| Fold-tower product bound `Λ_max≤Λ_prof·Λ_sign` | [THEOREM], verified but **exponentially loose** (insufficient) | `fold_descent.md` | none |
| Sign-layer full-support closure | **[OVERSTATED, corrected]** in its own source (hedge box in `fold_descent.md`) | `fold_descent.md` | — |
| Fold-split of Vinogradov system exact | [THEOREM], verified 48/48 | `notes/fold_moment_recursion.md` | none |
| `S_max = C(2κ,κ)` at constant tuples ⟹ no pointwise proof possible | [THEOREM] | `fold_moment_recursion.md` | none |
| Newton triviality (`w≥κ ⟹ R=D`) | [THEOREM] | `fold_moment_recursion.md`; cross-verified `admissibility_sweep.md` | none |
| "√p wall is cleared" (fold-moment route) | **[REFUTED / retracted in the same document]** (§16.2: "presented a conjecture-contingent result as settled") | `fold_moment_recursion.md` §15–16 | — |
| Character-route redirect for δ_N | **[REFUTED / withdrawn]** one round later ("the character route is circular") | `fold_moment_recursion.md` §16–17 | — |
| Aggregate δ_N ≤ 0 (favorable sign, after fixing a sampling bug) | [MEASURED, favorable], not proved; only tested at small κ≤5, w=2 — unreachable at true prize regime w=Θ(n) | `fold_moment_recursion.md` §18.4 | none |

**Open cores (Track A):**
1. Constant-rate high-band `B*` (`objects.md` "Must prove #1").
2. Persistent-sector list problem — leader genericity (lists on non-aligned `Z_v` vs annealed) (`objects.md` "Must prove #2"); aligned-Z branch settled [THEOREM] via restriction proposition.
3. Cluster count `N_t` on coset-leader lines, moderate-`e₂` middle band (the residual after B2/B2⁺/B8/B10 discharge the ends).
4. Windowed S-census kernel `T(s₀)` — NOT yet welded to the cluster-count kernel (`objects.md` "Declared fork #2: two windows, not one kernel").
5. `TowerStepInterface.LiftingStep`.
6. Aggregate sign-layer / δ_N bound at the true prize regime.
7. Bilinear/joint decorrelation (sign-form vs folded-profile-form) — `[NOT FOUND]` over 𝔽_p.

---

# TRACK B — List-track (energies, Vinogradov conjecture, locator, Halász, condensate)

*Canonical objects: `objects.md` "List-track objects and edges (added
2026-07-19)". Synthesis notes: `kernel_synthesis.md`, `properties_of_V.md`;
operative plan: `plan_V.md`.*

## B1. Energies R_k / D_k / N_k and diagonal-exactness

| Result | Status | Source | Lean |
|---|---|---|---|
| `R_2 = 2s²−s` (fourth moment, diagonal-exact) | [THEOREM] | `higher_energy.md`, `halasz_w2_proof.md` | `Proxigap/DiagonalEnergy.lean` `moment_pair_iff`, `card_momentPairs` |
| `R_k` diagonal-exact for all `k≤w` (general w) | [THEOREM] | `higher_energy.md`, `properties_of_V.md` P1 | `Proxigap/PowerSumRigidity.lean` `psum_determines_multiset`, `esymm_eq_of_psum_eq_le`, `newton_multiset` |
| `D_k ~ k!·s^k`, `N_k = s^{2k}/p^w` | [DERIV] (definitional) | `higher_energy.md` | — |
| **(V)** subgroup Vinogradov: `R_k ≤ poly(s)·(D_k+N_k)` all k | **[OPEN]** — empirically tight (ratio ≤1, no growth, k=1..7, w=2,3) — *the* single load-bearing open statement for w=Θ(s) | `higher_energy.md`, `properties_of_V.md` | none |
| Interior bound `Λ_max ≤ A + C(w√p+m−1,m)` for `s>w√p` | [THEOREM] (Weil-on-subgroup + Newton majorization, unconditional) | `list_challenge_680.md`, `open_problem.md` | `Proxigap/InteriorBound.lean` `interior_fiber_bound`, `interior_fiber_bound_choose`; core in `Majorization.lean` `newton_majorization`, `NewtonBridge.lean` `esymm_norm_le_major` |
| μ_s-symmetry `X_z = X_{ζ⋆z}`; average generic fiber = A exactly | [THEOREM] | `condensate_rigidity.md`, `kernel_synthesis.md`; = `objects.md` list-track row | `Proxigap/Rigidity.lean` `fiber_card_twist`, `Ew_image_smul` |
| Vandermonde core `C(a,b)² ≤ C(2a,2b)` | [THEOREM] | feeds coset-condensate poly bound | `Rigidity.lean` `choose_sq_le` |
| Dual-cube second-moment identity (global, z-summed ±1-cube count) | [THEOREM] (elementary MacWilliams), verified 4–10 digits; explicitly does **not** bridge to the max fiber | `dual_cube.md` | none |
| Fixed-w signed anti-concentration `S ≤ 32p²/s² + p²e^{−s/8}` (general w: `O(p^w/s^w)`) | [THEOREM], verified; sole arithmetic input = R_2 diagonal-exactness | `halasz_w2_proof.md` | none |
| Generic-gas anti-concentration (R′): `max_z X_z ≤ poly(s)·max(1,A)` off condensate | **[OPEN]** — same √q wall; `w=1` case [THEOREM/verified exact]; `w≥2` `[NOT FOUND]` in literature (sweeps #7–#9) | `condensate_rigidity.md` | none |

## B2. The Vinogradov conjecture (V) and monodromy of the twist family {T_j}

| Result | Status | Source | Lean |
|---|---|---|---|
| Decomposition `P(ξ)=(1/d)Σ_j T_j(ξ)` | [DERIV] (definitional identity) | `monodromy_setup.md`, `monodromy_w2_problem.md` | — |
| `T_0` is rank 1 / abelian | [THEOREM], verified | `monodromy_w2_execution.md` §1; = `objects.md`'s "T_0 rank 1 [THM]" | none |
| `k≤w` twist correlations exact (orthogonality + torus selection rule) | [THEOREM], verified to 1e-12 | `monodromy_w2_execution.md` §2–3 | none |
| `M₄=2` (large-monodromy Larsen signature) | [MEASURED/PROVED via R_1,R_2] | `monodromy_setup.md` §4.1 | none |
| `k=w+1=3` first cohomological stratum, non-paired classes `~p^{5/2}` | [MEASURED], 3 independent cross-checks — the falsifiable target any monodromy theorem must reproduce | `monodromy_w2_execution.md` §4, `jacobi_kernel_w2.md` §5 | none |
| Quadratic twist (d=2) degenerate (Salié, `~p^{1.7}`) | [MEASURED] (control case) | `properties_of_V.md` P9 | none |
| Dense-stratum localization: (V)'s burden is 93–97% dense-ξ | [MEASURED] | `lit_sweep13_growing_w_monodromy_V.md` §V | none |
| **Layer 1**: per-class near-orthogonality `\|F(J;J')\| ≤ C·p^{5/2}`, uniform in d | [THEOREM] (FKM Prop 1.1 verbatim + monodromy package; hypothesis `p≥7`, vacuous in practice) | `properties_of_V.md` P19, `plan_V.md`, `lit_sweep16_validation_fkm_fit.md` | none (deep AG content not formalizable in current Mathlib) |
| **Layer 2**: coset-mixing / joint equidistribution across the twist coset | **[OPEN]** — sole remaining open core at w=2; phases equidistribute (measured, [NOT FOUND] as a theorem) | `properties_of_V.md` P20–21; `lit_sweep16_CE_FKM_largesieve.md` confirms [NOT FOUND] in all 5 strands searched | none |
| Assembly identity `F_3^dense = ⟨C3_J,C3_J'⟩/(p²(p−1)⁴)` | [THEOREM], verified 3 ways to 1e-13 | `moment_assembly_w2.md` §1 | none |
| Jacobi kernel `M_j(χ)=g(ρ^jχ²)g(χ̄)` | [THEOREM], verified 1e-12 | `jacobi_kernel_w2.md` §2 | none |
| Kernel purity `\|M_j(χ)\|=p` for nontrivial χ | [THEOREM] | `jacobi_kernel_w2.md` | none |
| Assembly conjecture `\|⟨C3_J,C3_J'⟩\| ≪_ε p^{6+ε}(p−1)^{5/2}` for non-paired (J;J') | **[OPEN]** — "(V) at k=3, w=2 in final form" | `moment_assembly_w2.md` §2b | none |
| Paired classes are norms; `C_paired=√(p−1)` exactly | [THEOREM] + measured | `moment_assembly_w2.md` §2a | none |
| Tannakian ID `G_J = F_{j1}⊗F_{j2}⊗F_{j3}` — checklist I1–I5 | I1 done (naming); **I2/I3/I4 [OPEN]**; I5 partial | `tannakian_assembly_identify.md` | none |
| First class theorem: d=4, `(0,0,0)` vs `(0,2,2)`, `\|S\|≤C·p^6(p−1)^{5/2}` | [PROVED] `C≤4√2+o(1)`, measured 0.03–0.30 | `first_class_theorem.md` | none |
| Evans–Greene quadratic ₂F₁ linearization of odd-j kernels | **[REFUTED]** | `rank2_cone_vanishing.md` §1 | none |
| Cone-vanishing Theorems A/B (exact `R_∘,R_m`, `p≡5 mod 8`) | [THEOREM], verified <1e-13 | `rank2_cone_vanishing.md` §2 | none |
| Theorem C (mixed 6th moment ≤ `C₀p⁴`), Theorem D (rank-2, `p≡5 mod 8`) | [THEOREM] | `rank2_cone_vanishing.md` §2–4 | none |
| Theorem D′: rank-2 class `(0,1,1)` vs `(0,0,2)`, unconditional `p≡1 mod 4` | [THEOREM], class constants ≤0.64, no growth | `rank2_p1mod8_closure.md` | none |
| Prize gap after all d=4 work: uniformity in `d~√p` | **[OPEN]**, consistent across all d=4 notes | — | — |
| Growing-w/growing-rank big monodromy uniform in w | **[OPEN]**, confirmed [NOT FOUND] across 6 lit-sweep strands | `lit_sweep13_growing_w_monodromy_V.md` | none |

## B3. Locator correspondence

**Locator correspondence**: with `k=m−w`, `f_z=−T_z`, the map `M ↦ σ_M−T_z`
is a bijection `{M:\|M\|=m, E_w(M)=z} ⟷ {R∈P_{<k}: agr(R,f_z)≥m}`, every such
R at agreement exactly m. Hence `X_z = \|L(f_z,δ)\|` both ways — the max-fiber
object and the RS list are literally the same count. Domain-agnostic.
Status: **[THEOREM, Lean]** = `objects.md`'s canonical statement.
Source: `locator_correspondence.md`.
Lean: `Proxigap/Locator.lean` `locator_eval_eq_zero_iff`, `locator_agreement_eq`,
`locator_agreement_card`, `locator_sub_degree_lt`, `agreement_card_le`;
supported by `Bracket.lean` `RSCode_agreement_le`.
*(Caveat: the component lemmas match the proof closely, but a single Lean
theorem stating the full bijection as one Prop was not confirmed distinctly
from its ingredients — see Inconsistencies §Z3.)*

## B4. Fixed-w tilted-Halász closure

| Result | Status | Source | Lean |
|---|---|---|---|
| `Λ_max ≤ C_{w,ρ}·(p^w/s)·max(1,A)` (fixed w, constant rate, k=Θ(s)) | [PROVED on paper]; pure decoupling step [Lean] | `halasz_w2_proof.md` §6, `kernel_synthesis.md` | `Proxigap/TiltedDecoupling.lean` `fiberCount_mul_le_tiltFiber`, `fiberCount_le_of_tiltFiber_le` (analytic layer-cake deriving ρ_tilt itself is on paper, not Lean) |
| Sharpened: `Λ_max ≤ C_{w,ρ}·(p^w/s^{3/2})·max(1,A)` | [PROVED on paper], via local-CLT sharpening | `fixed_w_constants.md` (supersedes the `p^w/s` form quoted in `kernel_synthesis.md` — staleness gap, see Inconsistencies §Z4) | none |
| The `~s²` gap between `ρ_tilt=Θ(1/s²)` and the true annealed `~1/p²` is not closable from R_2 alone — it IS (V) | [PROVED, structural argument] | `fixed_w_constants.md`, `properties_of_V.md` P15 ("universal wall") | — |
| Assembler thesis: the √q/p^{w/2} wall is a wall of Cauchy–Schwarz/MacWilliams, not the arithmetic | [ARGUED] | `kernel_synthesis.md`, `notes/lens_ag_combinatorial.md` | — |

Closes the fixed-w, k=Θ(s) max-fiber problem exactly (the [NOT FOUND] of lit
sweeps #8–#11). Does **not** reach w=Θ(s) (prefactor p^w is super-polynomial
off a bounded-w sliver).

## B5. Condensate sectors (list-track angle)

| Result | Status | Source | Lean |
|---|---|---|---|
| `X(0) ≥ C(s/d₀, j/d₀)` over 𝔽_p, any characteristic | [THEOREM] | `condensate_findings.md`, `condensate_rigidity.md` | `Proxigap/Condensate.lean` `Ew_eq_zero_of_lt_orderOf`; `CondensateCount.lean` `card_invariant_subsets`, `card_saturated` |
| Char-0 converse: `E_w(M)=0 ⟹ M` is μ_d-invariant, on `s=2^v` | [THEOREM] | `converse_condensate_2power.md` | `ConverseBase.lean` `vanishing_iff`, `neg_mem_of_sum_eq_zero`; `Converse.lean` `step`, `tower`, `converse` |
| Converse FALSE in general s; holds iff s prime power or squarefree w/ 2 prime factors | [PROVED + verified], counterexample s=30 | `condensate_findings.md`, `converse_condensate_2power.md` | — |
| Char-0 fiber over 0 = exactly `C(s/d₀,j/d₀)`, p-independent | [THEOREM] | `condensate_findings.md` | (as above) |
| 𝔽_p fiber `X(0) = C(s/d₀,j/d₀)` exactly (equality not just ≥) | **[REFUTED / MEASURED false in general]** — counterexample (s,j,w)=(32,6,2) | `condensate_findings.md`, `condensate_measurement.md` | — |
| Stabiliser recursion `X(0)=Σ_{e\|gcd(j,s)} T(s/e,j/e,⌊w/e⌋)` | [PROVED + verified] | `condensate_findings.md`, `zero_fiber_recursion.md` | — |
| `Λ_max = condensate = X_(0,0)` exactly, coset-composable arities | **[REFUTED / WITHDRAWN 2026-07-20]** at A≳1 — counterexamples (24,4): 7>6, (36,4): 11>9. Survives only at A≪1 | `condensate_rigidity.md` (see also latent-trap note, Inconsistencies §Z5), `condensate_findings.md` §8b | — |
| Argmax = largest structured sector (even/quarter/mixed), v₂-gated | [MEASURED] | `properties_of_V.md` P12, `condensate_findings.md` §8 | — |
| Condensate = coset count `K ≤ d(s)·√C(s,m) ≤ poly(s)·max(1,A)` | [THEOREM] — crosses n^c precisely at the KKH threshold | `condensate_rigidity.md` | — |
| Fold/FRI reading: condensate = family of locators `f(X)=h(X^d)` (pullbacks along fold x↦x²) | [PROVED, trivial restatement] | `condensate_findings.md` §2 | — |
| "(K) holds" ⟺ "gas is annealed" at w=Θ(s) | [ARGUED, structural] — explicitly cannot be settled by measurement (two fences: reach + power) | `condensate_findings.md` §5, `condensate_measurement.md` §6 | — |

## Open cores — Track B

1. **(V)** itself.
2. **Layer 2** (coset mixing of twist coset).
3. I2–I4 (irreducibility, non-isomorphism, sharp rate of `G_J`, uniform in d).
4. Uniformity in `d~√p` (all current d=4 fixed-d results need lifting).
5. w-uniformity (w=Θ(s), the actual prize regime) — [NOT FOUND] in lit (sweep #13).
6. (R′) generic-gas anti-concentration.
7. (K)/gas-Poisson at w=Θ(s) — argued unsettleable by measurement.
8. M3 "visibility" — weaker FRI-side statement, strictly easier than (K).
9. Weight-resolved dual-cube (max, not just 2nd moment).

---

# TRACK C — Monodromy Layer-1 & Layer-2 (proving (V))

*This track is the AG engine attempting to discharge Track B's (V)/Layer-1/
Layer-2 open items via explicit sheaf theory. Essentially none of its deep
content is Lean-formalizable with current Mathlib (no Weil-bound/ℓ-adic-sheaf
machinery) — confirmed by grep; only the elementary algebraic/selection-rule
skeleton is Lean'd (`Layer1Twist.lean`, `SelectionRule.lean`).*

## C1. Layer 1 results

| Claim | Status | Source | Lean |
|---|---|---|---|
| A0(1): `𝓕_j` rank 2, geometrically irreducible (j≢0) | [THEOREM] | `notes/a0_monodromy_family.md` E1, `notes/specialist_review_layer1.md` §2–3 | none |
| A0(2): `G_geom(𝓕_j) ⊇ SL₂` | [CITED] (Katz–Tiep Thm 10.1.5, unconditional p>5) — was [MEASURED], now converges from 3 independent closures | `notes/A0_is_katz_tiep_family.md` §2/§6; also `notes/a0_closures.md` C2, `notes/a2_finite_branch.md` | none |
| A0(3)/E4: `det 𝓕_j = Kummer(j)⊗L_{ψ(−1/4t)}` (j-independent wild factor) | [THEOREM] — confirmed 3 independent ways | `notes/a0_monodromy_family.md` E4, `notes/A0_is_katz_tiep_family.md` §6 | none |
| A0(4)/(5): pairwise twist-distinctness of `{𝓕_j}` | [THEOREM] — 3 independent proofs | `notes/a0_closures.md` C1, `notes/a0_distinctness_theorem.md`, `notes/A0_is_katz_tiep_family.md` §7 | algebraic core in `Proxigap/Layer1Twist.lean` |
| Layer-1 per-class bound `\|F_κ(J;J')\| ≤ C(κ)p^{κ−1/2}`, uniform in d, all κ | [THEOREM] (modulo write-up) | `notes/layer1_all_k_680.md` §3 | none |
| Explicit constant `C(κ)≤4^κ` | [THEOREM] | `notes/layer1_explicit_C0.md` | none |
| Axis terms of `R_κ` closed form, all w, all κ | [THEOREM] | `notes/layer1_axis_and_sparsity.md` §1 | none |
| Sparsity reduction: `r≤2`-support strata are curve problems at every w; obstruction starts at `r=3` | [THEOREM/reduction] | `notes/layer1_axis_and_sparsity.md` §2 | none |
| FKM multi-sheaf Prop 1.1 + Goursat–Kolchin–Ribet for the 2κ-tensor | [CITED] (was gap) | `notes/M1_gap62_fkm_source_read.md`, `notes/M1_goursat_2kappa.md` §9–11 | none |
| `A0(5)` general-(i,k) distinctness | **[OPEN]** — algebra proved, one Weil nontriviality step missing; a prior "discharged" claim retracted in the same note | `notes/layer1_ik_A05_theorem.md`, `notes/layer1_ik_distinctness_and_scatter.md` | algebra: `Layer1Twist.lean`/`SelectionRule.lean` |
| Conjectured distinctness constant `=i·k` | **[REFUTED]** — killed by 4 further test cases | `notes/layer1_ik_distinctness_and_scatter.md` §2 | — |
| `k=4` rank exclusion of rank-3 | **[MEASURED]** at 3 primes (p=65537, 250013, 700001), calibrations exact — ~~[MEASURED/PROVED]~~ **not proved**: these are Frobenius-trace moments, consistent with a rank reading but not a derivation of one, and they exclude rank 3 without establishing rank *exactly* 4 (the CI also contains the rank-≥5 target) | `notes/layer1_rank_k4_settled.md` §4 | none |
| Moment method **saturates** for rank confirmation at `k ≥ 5` | [MEASURED + structural] — the rank-`N`-vs-`N+1` gap collapses `20% → 4.35% → 0.84% → 0.14%` (exact Rains/Gessel targets) while sampling error falls only as `p^{-1/2}`, so the required prime grows ~25× per rank step; `k≥5` unreachable at any feasible `p` | `notes/layer1_rank_confirmation_limit.md` §2 | none |
| `C₀=k²` obstruction to w>2 (general-(i,k) strata) | **[REFUTED, same-day self-retraction]** — wrong comparison; absorbed by Halász assembler once κ>w | `notes/layer1_ik_sheaf_invariants.md` §2b | — |
| `G_geom⊇SL_r` violated at `(2,3)` (evidence against big monodromy off i=1) | **[REFUTED]** — undersampling artifact; at p≥16193 raw moments land on SU(3) | first raised `layer1_ik_sheaf_invariants.md` §2, refuted `notes/layer1_ik_moments_recheck.md` | — |
| `[UNREPRODUCIBLE]` constant `C≈1.35–1.6` | **[REFUTED as evidence]** — source script has zero executable code, never committed | `notes/layer1_all_k_680.md` inline flag; `notes/audit_three_items.md` §1 | — |

## C2. Layer 2 results

| Claim | Status | Source |
|---|---|---|
| Single Layer-2 statement: κ-uniform coset mixing `\|Σ_{non-paired}F_κ\| ≤ C^κ poly(s)d^{2κ−3/2}p^{κ−1/2}` | **[OPEN]** — sole remaining open core at w=2, six equivalent faces catalogued | `notes/layer2_what_we_know.md`; = `objects.md`'s "(V)... Layer 2 open" |
| Twist/coset Fourier duality `Σ_j e(mj/d)T_j = d·W_m` | [THEOREM], verified to ≤1.4e-12 | `notes/layer2_strategy.md` §2 |
| Route A: coset averaging supplies the missing factor of d | **[REFUTED]** — ratio flat (0.89–0.96), route needs `d^{−1/2}` | `notes/layer2_strategy.md` §3 |
| Route C: joint law of coset-sum vector `W(t)` | **[REFUTED]** — identical to already-refuted "Door A" | `notes/layer2_strategy.md` §6 → `notes/layer2_route_D_audit.md` D2 |
| Layer-2 shortfall is a factor `√d` | **[REFUTED — traced to be unsourced/invented]**; real gap is one factor of d | `notes/layer2_strategy.md` §1 → corrected `notes/layer2_route_D_audit.md` D1 |
| Route D: is the factor-d requirement a lossy-upstream artifact? | **[REFUTED — requirement is real]**, `KEY=\|NP\|/(d⁴p^{7/2})` measured with no decay | `notes/layer2_route_D_audit.md` D4 |
| `(V)` tight at κ=3, factor-d gap real but method-side | [MEASURED] | `notes/layer2_premise_audit.md` |
| `−1∈ker ρ` dichotomy | [MEASURED/THEOREM elementary equivalence] | `notes/layer2_strategy.md` §5 |
| Conic route: `R₃ ≪ s^{11/3}` | [THEOREM] (modulo cited CZ/MV) | `notes/layer2_conic_route.md` — see also Track E (Target-E), where this figures as "max reachable" and is itself now superseded by a same-day parallel-track result (Inconsistencies §Z6) |
| Conic-gas conjecture `#(μ_s×μ_s∩C_z)=O(1)` | **[OPEN]**, corrected to `max(1,s²/p)·(log p)^{O(1)}` after honest re-examination | `notes/layer2_conic_route.md` |
| Layer 2 ⟺ additive max N(u,v)=O(1) on collision conic ⟺ subgroup Vinogradov J₃(μ_s) | [DERIV] (equivalence argued) | `notes/handoff_targetE_layer2_2026-07-20.md`, `notes/conic_subgroup_problem.md` |
| `[−1]`-distinctness `𝓕_j ≇ [−1]^*𝓕_j` (all j≢0) | **[THEOREM]** — A0(5)+trace id+Schur; makes diagonal `[2]`-descent unconditional | `notes/V_minus1_distinctness_theorem.md` |
| Diagonal loss-free `[2]_*𝓕_j` big monodromy (Goursat+Layer 1) | **[THEOREM]** — was mod `[−1]`-distinctness; now unconditional | `notes/V_two_pushforward_proof_attempt.md`, `notes/V_minus1_distinctness_theorem.md` |
| (JD-alg): algebraic `2^κ`-distinctness of `[2]_*𝒢_J` via reindex `𝓕_j^{[−1]}≅𝓕_{−j}⊗L'` + A0(5)+GKR | **[THEOREM]** (generic J); colliding pairs classified by multiset equality | `notes/V_JD_alg_lemma.md`, `notes/V_joint_distinctness_attack.md`; verified `experiments/V_joint_distinctness_reindex.py` |
| (JD-alg) ⇒ loss-free mixing descent | **[BLOCKED / REFUTED as a route]** — reindexing shows expanded family ⊆ `{𝒢_J}`; (JD-alg)≠(JD-mix) | `notes/V_joint_distinctness_attack.md`, `notes/V_JD_mix_equals_conic.md` |
| Compose(1) glue: full-`F_3` NP = Gen+Deg+Non with Non≈0, Deg≳80%, Gen≲19% | **[MEASURED / LIVE]** — dense-line NonRes was an artifact; Deg-core Layer 2 is the commit path | `notes/layer2_compose1_glue_test.md`; `experiments/layer2_generic_vs_degenerate_NP.py`, `experiments/jacobi_kernel_w2.py` |

## C3. Tier-2 aggregation

| Claim | Status | Source |
|---|---|---|
| Tier-2 pairwise `H²_c≠0` for conditioned-route sheaves | [THEOREM/MEASURED] — exact closed form, cannot be proved to vanish | `notes/tier2_H2c_aggregate.md` |
| Tier-2 contributions cancel in aggregate over the family | [MEASURED] — `~n^{1.12}`, not `n^{3/2}` — softens but doesn't eliminate | `notes/tier2_H2c_aggregate.md` |
| The twist-route NP (Layer 2's actual object) has NO tier-2 structure | [THEOREM via A0(2)] — `⟨T_j,T_j'⟩` uniformly `p^{3/2}`, measured 1.000 — **corrects `layer2_what_we_know.md` §4**'s conflation of the two routes | `notes/tier2_trace_through_NP.md` |
| Net: Layer 2 has no independent tier-2 obstruction; sole open content is coset mixing | [DERIV] | `notes/tier2_trace_through_NP.md` |

## C4. a0/a2 family identification

| Claim | Status | Source |
|---|---|---|
| `{𝓕_j}` = Katz–Tiep family `F(2,1,ρ^j)` | [THEOREM] (elementary identification, verified 1.1e-14, 1200 checks) | `notes/A0_is_katz_tiep_family.md` §1 |
| `G°_geom=SL₂` unconditionally for p>5 | [CITED] (Katz–Tiep) | `notes/A0_is_katz_tiep_family.md` §2/§6 |
| A0(4) via hypergeometric classification (3rd independent proof) | [THEOREM] | `notes/A0_is_katz_tiep_family.md` §7, ESDE Cor. 8.5.3.1 |
| Closure C1/C2 (no hidden twist iso; finite Larsen branch excluded p≥7) | [THEOREM] | `notes/a0_closures.md` |
| A2 finite branch, independent elementary re-derivation | [THEOREM] (corroborative, duplicates the above, written independently) | `notes/a2_finite_branch.md` |
| Specialist adversarial review of the whole Layer-1 edifice | net **CONFIRMED with corrections** — 3 of 4 specialist "findings" were themselves wrong (interpretive, not computational) | `notes/specialist_review_layer1.md` |

## Open cores — Track C

1. **Layer 2 / (JD-mix)** coset-mixing/joint-independence — the central open
   item. Algebraic `2^κ`-distinctness (JD-alg) is now **[THEOREM]** and does
   **not** discharge mixing (`V_JD_alg_lemma.md`). After compose(1)
   (`layer2_compose1_glue_test.md`), the open content is **degenerate-class
   Vinogradov / Conjecture B** — generics cancel in full `F_3`.
2. General-(i,k) A0(5) distinctness (one Weil nontriviality step).
3. `r≥3` sparsity strata (needed for w=Θ(n), the actual prize band) — genuinely new obstruction, not curve-reducible.
4. Write-up-only remainders (E4 write-up, normalizer check, Goursat packaging) — not open mathematics, just unwritten.

---

# TRACK D — Target-E

*Base case (κ=3, w=2) of a 2-adic fold tower reducing w=Θ(n) prize instances
to w=2. Not referenced by name in `objects.md` (disjoint object system within
the list track's w=2 slice — no contradiction, just no cross-reference).*

## D1. Definitions

| Object | Definition | Source |
|---|---|---|
| `R_k` | `#{(a,b)∈μ_s^{2k}: Σaᵢʲ=Σbᵢʲ, 1≤j≤k}` | `notes/targetE_proofs.md` |
| `D_3` | `6s³−9s²+4s` exact (diagonal) | `notes/targetE_proofs.md` |
| `R_3(ℂ)` | `=D_3` for 3∤s (all FFT domains s=2^v); `=D_3+(4s²−12s)` for 3\|s | `notes/targetE_proof_attempt.md`; cube-triple correction from `notes/route1a_char0_theorem.md` |
| **excess(p,s)** | `R_3(𝔽_p)−R_3(ℂ)` | `notes/targetE_excess.md` |
| **Target E** (original) | `excess(p,s)=o(s³)` at prize point p≈s², s=2^v | `notes/targetE_excess.md` |
| **Target E, sufficient form** (adopted) | `max_p excess ≤ C·s³` uniformly (bounded, not necessarily →0) — what the tilted-Halász assembler actually needs | `notes/targetE_irreducible_core.md`, `notes/targetE_excess.md` §4 |
| **Target E′** | # orbits `(A,B)∈μ_s³×μ_s³` for which a prime p≈s² divides `Norm((Σa−Σb,Σa²−Σb²))⊆ℤ[ζ_s]` (arithmetic reformulation) | `notes/targetE_tail_law.md`, `notes/targetEprime.md` |

Equivalent reformulations (all [THEOREM] as *reductions*, none closing the
gap): ℓ∞ max-fiber form (`notes/targetE_linfty_maxfiber.md`); cubic-pencil
value-distribution form (`notes/targetE_proof_attempt.md`); Sidon/3rd-additive-
energy form (`notes/targetE_reformulation_insights.md`); fold/Littlewood–Offord
form (`notes/targetE_fold_LO_route.md`); norm-divisibility form = Target E′;
monodromy/AG form ⟺ Layer 2 (`notes/handoff_targetE_layer2_2026-07-20.md`).

## D2. Closed / refuted routes (do not re-try)

| Route | Verdict | Source |
|---|---|---|
| Weil / exponential-sum bound (only gives `R_3≤16s^5`) | [THEOREM, proved lossy — equivalent to (V) itself] | `notes/targetE_proof_attempt.md` |
| Naive Stepanov on the collision conic | **[REFUTED as a route to O(1)]** — ceils at s^{2/3} | `notes/targetE_stepanov_ceiling.md` |
| d-th power substitution | **[DEAD]** — Weil error cancels the density gain | `notes/targetE_density_aware_attempt.md` |
| Moment/concentration route | **[DEAD — circular]** | `notes/targetE_density_aware_attempt.md` |
| disc-(−3) conic factoring | **[DEAD]** | `notes/targetE_density_aware_attempt.md` |
| Subgroup descent (excess reducible to proper μ_e) | **[REFUTED]** — excess sits ≥98% in full stratum e=s | `notes/targetE_mechanism_audit.md` |
| Archimedean height-gap argument | **[REFUTED]** — `N(x)≤6^{s/2}≫p≈s²` | `notes/targetE_proof_attempt.md` |
| Smallest-odd-factor mechanism | **[REFUTED]** — opposite of predicted (prime s cleanest, 2^v middling) | `notes/targetE_mechanism_audit.md` |
| Subgroup-lattice stratification for Target E′ | **[REFUTED]** | `notes/targetE_mechanism_audit.md` |
| Stickelberger/𝔭-adic Newton-polygon route | **[REFUTED as independent route]** — excess is a 𝔭-adic unit, valuations carry zero info | `notes/targetE_stickelberger_route.md` |
| Makarychev–Vyugin Thm 3 applied to R_3 | **[REFUTED — arity mismatch]** | `notes/targetE_thm3_check.md` |
| `E_3^+(H)≤m^{7/2}` premise of the fold route | **[REFUTED/corrected]** — measured `≍s^4`, not `s^{3.5}` | `notes/targetE_fold_LO_litcheck.md` |
| LO degeneracy as the Target-E′ spike mechanism | **[REFUTED]** — present but too small (max cluster 2, spike 22×) | `notes/targetEprime.md` §6.3 |
| "No ℂ-degenerate family supplies a free condition" | **[REFUTED in §8.2 of the same file]** — a `y=0` family exists, rate 1/p not 1/p² | `notes/targetEprime.md` §7→§8 |
| "Anomaly recurses down the tower" (idea 1) | **[REFUTED in part]** — only 8.8% explained | `notes/targetEprime.md` §9 |
| Idea-3 exceptional-set architecture under excess>0 | **[REFUTED]** — exceptional fraction rises with s (0.25→0.73), not thin | `notes/idea3_exceptional_endgame.md` §2 |
| Resonance-class privacy findings | **[LARGELY DEFLATED]** — order-statistics artifact | `notes/idea3_exceptional_endgame.md` §11 |
| `max_p excess≍4.5s²`, "powers of two more stable" | **[RETRACTED]** — undersampling; max is heavy-tailed, grows with window | `notes/targetE_spikes_are_a_tail.md` |
| `δ_N^cond≤0` via characters | **[NOT PROVED — wrong object]** | `notes/delta_N_char_attempt.md` |
| "Seed⟹all w=2^j" free-moment induction reading | **[REFUTED]** — correlated frequencies, not free moment | `notes/conditioned_Rk_route.md` §7.3 |
| FKM Prop 1.1 unconditional pairwise application | **[RETRACTED]** — misstated hypothesis; fails "tier 2" by p^{1/4}; survives only as per-field decidable criterion | `notes/conditioned_Rk_route.md` §8→§9 |
| Fold-tower degree reduction (general-w Stepanov plan) | **[STRUCTURALLY BLOCKED]** — works only on fold-invariant configs, zero leverage on the gas | `stepanov_cube.md` |
| P1 ("gas≡0 mod s") for z=0 fiber decomposition | **[REFUTED]** — 80,736 explicit counterexamples | `notes/zero_fiber_recursion.md` |
| Excess symmetry-class count is `O(1)` (handful of classes) | **[REFUTED]** — grows ~`n^{0.6}` at n≤512; still ≪`Θ(n)` (Target E margin) | `notes/targetE_excess_classes.md`; `experiments/targetE_excess_classes_large.py` |
| Gas excess-class ratio classification (`α₀,α₁` thin structured set) | **[DEAD]** — 0/18 gas classes in `μ_n` or `±η^k`; short-word collapses are pigeonhole | `notes/targetE_gas_ratio_census.md` |
| Density-aware Stepanov by dropping HBK Lemma 3 (`AB>t`) | **[DEAD as route past `s^{2/3}`]** — Lemma 3 not necessary for this P, but `D·A~s^{4/3}≫ABC~s` still locks the ledger | `notes/targetE_conic_density_aware.md` |
| Crude-bound constant `C~n^{1/3}` deficit | **[REFUTED]** — `C→6` bounded (antipodal condensate sets the constant); lands on (V), not around it | `targetE_gap_is_logarithmic.md` |

## D3. Surviving/active route and current bound

| Result | Status | Source | Lean |
|---|---|---|---|
| **Thm 3** (elementary): `R_3 ≤ 2s⁴` | [PROVED, Lean] — sharp elementary bound, one factor of d=√p above truth | `notes/targetE_proofs.md` | `Proxigap/TargetEBound.lean` `card_Sol_le` |
| Corvaja–Zannier import: `R_3 ≤ C·s^{11/3}` | [THEOREM] (modulo cited García–Voloch 1988 + Corvaja–Zannier 2013) | `notes/targetE_corvaja_zannier.md`, `notes/targetE_max_reachable.md` | none |
| VS-ladder: `R_3 = 6s³+O(s^{18/5})` | [THM modulo referee-level constant-checking] — **better exponent than Corvaja–Zannier** (18/5=3.6 < 11/3≈3.667) — parallel-track result, not in Track D's own consolidation note (staleness gap, Inconsistencies §Z6) | `notes/s185_theorem_closures.md`, `notes/vs_ladder_adaptation.md`, `notes/two_condition_stepanov.md` | additive-side pieces in `Proxigap/SumNSq.lean`, `Proxigap/CubicPencil.lean` |
| Density-aware O(1)-per-conic (⟹ `R_3≤Cs³≍D_3`) | **[OPEN — the actual open core]** — true, measured to s=512 (max M≤3, stable), no method reaches it | `notes/targetE_O1_meaning.md`, `notes/targetE_max_reachable.md`, `notes/targetE_irreducible_core.md` | none |
| `max_p excess/s³` empirically ≤~0.3, band-stable to s=128 | [MEASURED], robust (368 primes) but "no trend" is an over-read (4 extreme-value points) | `notes/targetE_irreducible_core.md` | — |
| Two-component tail law: `excess=36s·[X_birthday+X_algebraic]` | [MEASURED], mechanism proposed not derived | `notes/targetE_tail_law.md` | — |
| Fold reduces Target E to one signed-root LO bound `LO≤Cs^{−1}` | [DERIV] — LO bound itself [NOT FOUND] in literature | `notes/targetE_fold_LO_litcheck.md` | — |
| w=2 is the base case of the 2-adic fold tower for w=Θ(n) | [DERIV, structure] | `notes/targetE_w2_to_wn_transfer.md` | — |
| Two-condition Stepanov/resolvent reduction `X(z)≤2N_res(z)` | [THM], verified 0/16k violations | `notes/two_condition_stepanov.md` | — |
| `N(0,0)∈{0,2s}` by `3∤s`/`3|s` on the collision conic | **[THEOREM]** — cube pairs iff `ω∈μ_s` | `notes/targetE_extremal_proof_attempt.md` Thm A; cf. Route 1(a) |
| `3|s` ⇒ `max N ≥ 2s`, achieved at `(u,v)=(0,0)` | **[THEOREM]**; at `ρ≈1` equality **[MEASURED]** across many s | `notes/targetE_extremal_incompatibility.md`, `notes/targetE_extremal_proof_attempt.md` |
| `3∤s` at `ρ≈1`: `N/s^{2/3}` decays (`δ≈0.39` on `s=2^v≤128`); extremal ≠`(0,0)` | **[MEASURED]** | `notes/targetE_extremal_incompatibility.md`; `experiments/targetE_extremal_incompatibility.py` |
| Conjecture B: `3∤s`, `(u,v)≠(0,0)`, `s≤√p` ⇒ `N=o(s^{2/3})` | **[OPEN]** — residual after Thm A; any `δ>0` beats `s^{11/3}` | `notes/targetE_extremal_proof_attempt.md` |
| (JD-mix) = resonant Vinogradov = collision-conic `O(1)` | **[DERIV]** — sharpens the Track C/D identification after (JD-alg) banked | `notes/V_JD_mix_equals_conic.md` |
| Compose(1): full-`F_3` NP mass on Deg; Gen cancel; Non≈0 | **[MEASURED / LIVE]** — commit = Deg-only / Conjecture B | `notes/layer2_compose1_glue_test.md` |

**Lean summary:** `Proxigap/TargetEBound.lean` (`card_Sol_le`, `R_3≤2s⁴`, header
explicitly states "this file does not advance Target E — it fixes the
location of the obstruction in machine-checked form"); `SumNSq.lean`
(`card_pairs_eq_sum_sq`, grouping identity); `CubicPencil.lean` (Vieta
identification of the (e₁,e₂)-grouping). No Lean proof of the `s^{11/3}` or
`O(1)` endpoints exists.

## Open core — Track D

> **Prove `max_p excess(p,s) ≤ C·s³` for s=2^v, p≈s²** — equivalently
> `max_{u,v} #(μ_s²∩C_{u,v})=O(1)` on the collision conic, equivalently big
> geometric monodromy of the twist family (= Track C's Layer 2 = (JD-mix)),
> equivalently the signed-root LO bound `LO≤Cs^{−1}`.

True (measured to s=512); needed only in bounded/`≍` form; proved only to
`s^{11/3}`/`s^{18/5}` (both ~s^{2/3} above target); not reachable by any
current finite-field method (each of Weil, Stepanov/Corvaja–Zannier, moment
ladder, Stickelberger, beyond-Lemma-3 Stepanov, gas-class formulas
provably stops short, for distinct proved reasons). Char-0 obstruction
(`N(0,0)=2s` when `3|s`) is excised by the FFT domain; residual is
Conjecture B (nonzero fibers when `3∤s`). Explicitly characterized as the
finite-field analogue of the number-field subspace theorem.

**Active commit (after compose(1)).** Full-`F_3` NP sits on degenerate
classes (`layer2_compose1_glue_test.md`). Prove Conjecture B / additive
`O(1)` only for reducible tensors (repeats, `0`, antipodes); do not budget
AG cancel on generics for the mixing gap.

---

# TRACK E — Admissibility / STARK-prime arithmetic, and char0 condensate exactness

*Two clusters. Cluster A: the STARK-prime admissibility submission draft
(cyclotomic norms, resonance, Bass coordinates, multiplace/archimedean
obstructions). Cluster B: exact char-0 combinatorics of the condensate
`C(s/d₀,j/d₀)` and its E_ℂ/D₃/triple siblings — overlaps Track B §B5's
list-track condensate but is treated here as its own exactness thread since
its Lean corpus (`Char0*.lean`, `D3Assembly.lean`, `CubicPencil.lean`) is
disjoint from `Condensate.lean`/`CondensateCount.lean`.*

## E1. STARK-prime admissibility — definitions and theorems (§A/A.5 series)

*Source unless noted: `notes/submission_stark_prime_admissibility.md`.*

| Item | Status | Statement | Lean |
|---|---|---|---|
| BCHKS admissibility Def 1.11 / Conj 1.12 | [CITED] | `(q,a,b)` admissible if some `G⊆𝔽_q^×`, `\|G\|=b`, has `\|G^{(+ℓ)}\|≥a` | — |
| KKH Lemma 1 | [CITED] | `p>s^{s/2}` ⟹ distinct r-sums `≥2^r C(s/2,r)`; excludes STARK primes at operative `s≈log p` | — |
| **Exact identity `E⁺(μ_s)=3s²−3s+24s·V₄`** | **[THEOREM, Lean]** — condensate floor + accidental gas term | 0 sorry, std axioms | `Proxigap/EnergyIdentity.lean` `additiveEnergy_eq_forcedFloor_add_24_mul_s_mul_V₄` |
| Scaling decomposition `E⁺=s²+s·T` | [THEOREM, Lean] | fiber bijection | `EnergyIdentity.lean` |
| **Unconditional first moment (m=4)**: `E_p[T_acc] ≤ (log2+o(1))s⁵/X` | [THEOREM] | via cyclotomic norms + Thorner–Zaman | none |
| Weight-m first moment, all even m≥4: `O(s^{m+1}/p)` | [THEOREM] | §A.7 | none |
| **Theorem A.5.2−** (hybrid, m=4, MRSS): `E_p[T_acc] ≪ min(s⁵/X, s^{49/20}log^{1/5}s)` | [THEOREM] — best current average, saves `s^{3/20}` at TZ edge | — | none |
| Two-fluid law (condensate + Poisson gas `~s^{m-1}/(m!p)`) | [MEASURED]; [OPEN] as sharp law | 44+9 data points | — |
| Accident onset `s_m(p)=Θ((m!p)^{1/(m-1)})` | [MEASURED] m=4,6 | BabyBear match | — |
| **Conjecture A.5** (dyadic equidistribution of `N(α_τ)` prime divisors) | **[OPEN]**, ensemble-anchored; no paper proves it | would give sharp `O(s^m/p)` | — |
| **Lemma A.5.2\*** (bilinear divisor energy, θ<2) | **[OPEN]** | no off-the-shelf tool supplies it | — |
| Lemma A.5.3.1–.5 (off-diagonal pair-vanishing structure) | [THEOREM] | fixed-gcd support, Lam–Leung ℂ-obstruction, resultant Hadamard bound | none |
| Sparse-resultant/Sombra height lead for A.5.3.5 | **[REFUTED]** — closed negatively, no factor-s saving | — | — |
| Theorem A.5.3.6 (tail max·sum, κ<0.6) | [THEOREM] — but adds **zero new info** beyond MRSS+CS (own consistency check) | — | none |
| Lemma A.5.3.7 (level-set reduction, lossless) | [THEOREM] | `Off^ω ≤ (s⁴/4)max d(p)·V(X)` | none |
| **Conjecture A.5.3\*/A.5.3\*\*** (avg good-gcd height κ<9/20; coincidence 1st moment) | **[OPEN]** — "sharpest known isolation of the wall" | = ideal-privacy axiom | — |
| Empirical BabyBear admissibility b∈{64,128,256} | [MEASURED], all 95% CLs pass | `verify_birthday.py` | — |
| MRSS `E⁺≪\|Γ\|^{49/20}log^{1/5}` for `\|Γ\|≤√p` | [CITED], verified (arXiv:1712.00410) | — | — |
| Improvement of exponent 49/20 (2018–2026 lit search) | **[NOT FOUND]** | `lit_verify_A536_deep_research.md` | — |
| Averaged subgroup energy over `p≡1(s)` in the literature | **[NOT FOUND]** | genuine gap | — |

## E2. Multiplace / archimedean obstruction findings

*Sources: `notes/multiplace_obstruction.md`, `notes/archimedean_cancellation.md`, `notes/lit_verify_resonance_privacy.md`.*

| Item | Status | Statement |
|---|---|---|
| Lemma A.5.3.8 (conditional rigidity, polynomial Bass box) | [DERIV] | under (Λ) `σ_min≥c₁`: `‖c‖_∞ ≤ √s(\|k\|+3)log s/(2c₁)` |
| Lemma A.5.3.9 (`ℓ²` form) | [DERIV] | `‖c‖_∞ ≤ ‖λ(u)‖_2/c₁` |
| **S1 shortcut** (few Myerson dips ⟹ small `ℓ²`) | **[REFUTED]** | counterexample `α=4=(0,0,0,0)`: 0 small places yet `‖λ‖_2=Θ(√s)` |
| **Polylog `‖λ(u)‖_2` upgrade** | **[REFUTED, structural]** | Bass columns have `‖col‖_2=Θ(√s)` — every nontrivial Bass word violates the polylog hypothesis |
| Fourier diagonalization bypass | **[REFUTED]** | rephrases the gap, doesn't close it |
| S2 (π-adic/2-adic route) | [OPEN] | not closed; must run natively in Bass/Coleman coords |
| S3 (interpolation) | [OPEN] | blocked by S1 |
| **Live gap**: `‖λ(u)‖_2 = O((\|k\|+1)·polylog s)` | **[OPEN]** — the precise remaining algebraic step |
| Myerson/Barber `f(4,s)=4sin²(π/s)` | [CITED] — retracts an earlier "4π² micro-conjecture" | — |
| Independent lit route for `‖c‖_∞=O(1)` | **[NOT FOUND]** — obstruction genuine, not just internal | `lit_verify_resonance_privacy.md` |

## E3. Resonance / Bass-coordinate facts

*Sources: `notes/rank2_cone_vanishing.md`, `notes/rank2_p1mod8_closure.md`, `notes/s_census_pricing.md`.*

| Item | Status | Statement |
|---|---|---|
| Unit-resonance mechanism `α_τ'=u·π^k·σ_t(α_τ)` | [MEASURED, exact] | corrects an earlier "modular accident" reading |
| `V=V_res+V_acc`; `V_acc=0` for all s≤64 | [MEASURED]+[CONJ] | every observed tail coincidence is resonant |
| Binomial-ratio route to resonance counting | **[REFUTED]** (0/188 at s≤64) | live route is Bass/Ennola relations, [OPEN] |
| Resonance census `R(s)≪s^{1.2±}` | [MEASURED] | refutes naive `s²` guess |
| Bass-coordinate `‖c‖_∞≤2` on 253 units | [MEASURED] | coefficient-bounded, not length-bounded; a priori `O(1)` bound [OPEN] |
| (Λ) Bass-lattice `σ_min≈0.88–0.98` | [MEASURED]+[DERIV] | absolute `σ_min≥c₁>0` not yet written out |
| House ≤4 classification | **[NOT FOUND]** in literature | may be first weight-4 enumeration up to unit/Galois |
| Ideal privacy axiom | **[OPEN]** | BCZ template does not transfer (not uniform over sparse family) |
| **Theorem D′** (rank-2, `(0,1,1)` vs `(0,0,2)`, unconditional `p≡1 mod 4`) | [THEOREM] | closes what Theorem D (`rank2_cone_vanishing.md`) had left [OPEN] for `p≡1 mod 8` — see Track B §B2 for the parent Theorems A–D | none |

## E4. Char0 condensate exactness

*Sources: `condensate_findings.md`, `condensate_measurement.md`, `condensate_rigidity.md`, `notes/char0_E_exact.md`, `notes/lean_status.md` §E. Overlaps Track B §B5 — repeated here only where the Lean home differs.*

| Item | Status | Lean |
|---|---|---|
| **E_ℂ(s) = 15s³−45s²+40s** (6-tuple antipodal vanishing-sum count), unconditional | [THEOREM, Lean] | `Proxigap/Char0Assembly.lean` `E_closed_form`, on `Char0Fibre.lean`+`Char0Count.lean` |
| `min`-over-6-primes estimator for E_ℂ(s) | **[REFUTED]** — 7.7% spread on own validation | superseded by exact form |
| **D₃(s) = 6s³−9s²+4s** (diagonal triple-multiset-equality), unconditional | [THEOREM, Lean] | `Proxigap/D3Assembly.lean` `D₃_closed_form`, on `DiagonalCount.lean`+`FibreCount.lean` |
| Char-0 triple dichotomy | [THEOREM, Lean] | `Proxigap/CharZeroTriples.lean` `triple_dichotomy` |
| Vieta/pencil identification (e₁,e₂)≡(Σa,Σa²), char≠2 | [THEOREM, Lean] | `Proxigap/CubicPencil.lean` `pow12_eq_iff` — shared with Track D's Target-E |
| Fiber-collision/list separation (m≤w ⟹ Λ_max=1) | [THEOREM, Lean] | `Proxigap/FiberInjective.lean` `Ew_eq_imp_eq`, `collision_separation` |
| Dual w-dim (MacWilliams-style) identity | [THEOREM] elementary, verified s=12 | `dual_cube.md` |
| **Fold identity** — `p_i(M)=0` for `e∤i`; `p_{et}(M)=e·Σc_l^t`; hence the `z=0` fibre is *recursive* | [THEOREM, Lean] — subsumes the two duplicate vanishing modules (`Condensate.lean`, `CosetVanishing.lean`), which prove only the first clause | `Proxigap/FoldIdentity.lean` `fold_powerSum_of_not_dvd`, `fold_powerSum_dvd`, `fold_conditions_iff` |
| **`m₂` closed form** `= (1/p)Σ_{ζ∈μ_g} χ̄(ζ)S(ζ)`, and the induced **selection rule**: trace vanishes identically unless `ρ` is trivial on `μ_{gcd(i,k,p−1)}` | [THEOREM, verified `≤8·10⁻¹⁵`; selection rule pre-registered then confirmed, incl. `max_t\|K(t)\|=1.6·10⁻¹⁵` at `(2,4),p=4093`] | `notes/layer1_m2_selection_rule.md`; group form in `Proxigap/SelectionRule.lean` `sum_monoidHom` |
| Character-summed-over-a-finite-group selection rule, general | [THEOREM, Lean] — one statement covering its three appearances (`m₂`, `A0(5)` Layer 2, `FoldIdentity`) | `Proxigap/SelectionRule.lean` `sum_monoidHom` |

All Char0/Diagonal/Fibre Lean modules + `D3Assembly.lean`, `FoldIdentity.lean`,
`SelectionRule.lean`, `CubicPencil.lean`, `SumNSq.lean`, `Layer1Twist.lean`,
`TargetEBound.lean`: confirmed 0 real `sorry`, no non-standard axioms — each
built explicitly, since **`Proxigap.lean` imports only a curated subset and 18
modules sit outside the default target**, so `lake build` alone does not compile
them (`notes/layer1_ik_A05_theorem.md`, commit `c6575ff`). `lean_status.md` §E self-discloses it
does **not** audit most of these modules — "unaudited, not unproved."

## Open cores — Track E

**Cluster A:**
1. Lemma A.5.2\*/Conjecture A.5.3\* at κ<9/20 — largest open item, confirmed absent from the literature 3 times independently.
2. Resonance counting `R(s) ≪ s^{2+c}`, c<1 — now pure Bass/Ennola algebra.
3. Accident exclusion `V_acc ≪ s^{3-δ}`.
4. Archimedean cancellation `‖λ(u)‖_2` polylog — obstructed via S1, live only via S2/2-adic-Bass.
5. House ≤4 classification; ideal privacy — literature-absent axioms.
6. Prize-face Gap A (admissibility → BCHKS PG/CA) and Gap B (ℓ∞ fiber → `\|Λ\|`) — "no E⁺→Λ dictionary" exists (`notes/prize_face_hamming_agreements.md`).

**Cluster B:**
1. `X(0)=C(s/d₀,j/d₀)` equality over 𝔽_p — false in general (shared with Track B §B5).
2. General-s (non-2-power) analogue of E_ℂ/D₃ formulas — not established.

---

# APPENDIX — Literature sweep ledger

*Cuts across all tracks: ~18 "lit sweep" investigations asking whether a
technique/result already exists in the literature that would shortcut a
needed lemma. Pattern: every sweep confirms the targeted gap is real —
adjacent tools exist (energy bounds, Vinogradov mean values, Stepanov,
monodromy, hypergeometric identities) but none close the exact quantity
needed at prize scale (huge index, smooth μ_n, worst-case not random).*

| Sweep | Topic | Verdict | Track | Source |
|---|---|---|---|---|
| #3 | Mixed coset/subset ensembles; ∀f₁/avg-f₂ line-cluster bounds | [NOT FOUND]; candidate matches [BREAKS] on quantifier/domain mismatch | A | `notes/lit_sweep3_mixed_coset_subset.md` |
| #4 | Restricted RS list decoding on S⊂μ_n beyond Johnson | [NOT FOUND]; random-puncturing results [BREAKS] as direct transfer | A | `notes/lit_sweep4_restricted_list_Z.md` |
| #5 | List interior/max-fiber Λ_max, poly(n)·A in the interior band | [NOT FOUND]; KKH/BSKR only cover the boundary or full-field | B | `notes/lit_sweep5_list_interior_maxfiber.md` |
| #6 | √q-free structure+remainder methods (slice-rank, Gowers, minor-arc) | [NOT FOUND] as direct closer; Janson/small-subgraph conditioning ranked [transferable as architecture] | B | `notes/lit_sweep6_structure_remainder_methods.md` |
| #7 | Higher-order energies / joint power-sum equidistribution, general w | w=1 [transferable]; w≥2 [NOT FOUND] in general (Mudgal 2024 best partial hit) | A+B | `notes/lit_sweep7_energy_powersum_kernel.md` |
| #8 | X₀/joint vanishing of power sums on μ_s, w≥2 | [NOT FOUND] — CS loses p^{w/2}; Lam–Leung/Sivek close structural term only | B | `notes/lit_sweep8_X0_joint_vanishing.md` |
| #9 | Multivariate Dickson fiber bounds on μ_s^k | [NOT FOUND]; Chou–Mullen–Wassermann only full-field, single-variable | B | `notes/lit_sweep9_Dickson_fibers_subgroup.md` |
| #10 | Littlewood–Offord sign layer over 𝔽_p | [partial] Halász-𝔽_p only when R_k small; uniform/roots-of-unity form [NOT FOUND] | B | `notes/lit_sweep10_Littlewood_Offord_signlayer.md` |
| #11 | Condensate counts + joint sign+fold LO | Both pieces [NOT FOUND]; bilinear/quadratic LO confirmed not applicable | B | `notes/lit_sweep11_condensate_joint_LO.md` |
| #12 | Stepanov/E(A) collision at w=Θ(s); + internal claim audit | [NOT FOUND] at needed scale; audit flags 2 internal claims OVERSTATED (sign-layer, MDS exponent) | D+A | `notes/lit_sweep12_Stepanov_E_collision.md` |
| #13 | Growing-w monodromy/subgroup Vinogradov/CLT for (V) | [NOT FOUND] in all 6 strands at joint (k,w)-growing regime; adds viable OSV partial route | B/C | `notes/lit_sweep13_growing_w_monodromy_V.md` |
| #14 | Diagonal/lacunary/Jacobi faces of M_k | [NOT FOUND] for k>w growing; corrects own first-pass Bourgain verdict | B | `notes/lit_sweep14_diagonal_lacunary_Jacobi.md` |
| #15 | Assembly near-orthogonality (hypergeometric/Mellin/Gauss-angle) | [NOT FOUND]; Evans–Greene linearization tested and refuted in-house | C | `notes/lit_sweep15_assembly_hypergeometric_Mellin.md` |
| #16 | Coset cancellation for 6-fold twist products | [NOT FOUND] across 5 strands | C | `notes/lit_sweep16_CE_FKM_largesieve.md` |
| #16v | FKM Prop 1.1 fit validation | **[FOUND — closes Layer 1 modulo one monodromy computation]** — upgrades #16's own verdict for Layer 1 only; Layer 2 stays [NOT FOUND] | C | `notes/lit_sweep16_validation_fkm_fit.md` |
| #17 | Two-condition Stepanov/subgroup intersections | Line case [tight, NOT FOUND to improve]; multi-shift improvement [NOT FOUND to transfer] to this object | D | `notes/lit_sweep17_two_condition_Stepanov.md` |
| #18 | Conditioned signed energy of √-root atoms under Σc=Σc′ | [NOT FOUND]; closest published object treats wrong domain (interval roots, not constrained subgroup) | D | `notes/lit_sweep18_conditioned_R_k.md` |
| #19 | Cross-domain (EC/modular forms, coding theory, cryptography) sweep for `R_3` 6th moment | [NOT FOUND] any lead beating banked `s^{11/3}`; convergent with #9/#11/#13/#17 from an independent (external) search; two new in-house-first dead ends (dual-BCH/Kasami, subgroup Salié); corroborates Piece-B joint sign+fold LO as sharpest open gap | D | `notes/lit_sweep19_cross_domain_R3_moment.md` |
| #20 | Pointwise wall / FF model / circle STARKs / annulus \(R_3\) | (1A) packaged \(E^+((H+c)^2)\) [NOT FOUND]; (1B) conic pointwise \({\|H\|}^{1/2}\) & clean \(L^2\) pencil [NOT FOUND], line \(2/3\) tight; (2) FF coset-Mellin \(\sqrt q\) [NOT FOUND], KR/Sawin critical variance yes; (3) circle CA via BCIKS transfer [FOUND 2024/278]; domain-\(p\) design for Track A [NOT FOUND]; annulus classical \(E_3\) **covered** (Shkredov FFA 2014 / MRSS 6.5), Vinogradov \(R_3\) still open | D/E | `notes/lit_sweep20_pointwise_FF_circle_annulus.md` |
| #21 | Signed / non-positive large sieve; twisted energies; \(E(\Gamma)-8E(\Gamma^2)\) | **[NOT FOUND]** all exact asks; closest = Shkredov \(T^g\) (PSD in apps), Kowalski dual LS (\(\ell^2\)), abs. \(\chi\)-bilinear over subgroups; confirms ⅛-rung needs new signed input | D | `notes/lit_sweep21_signed_largesieve.md` |
| #22 | Joint \((P,Q)\) incomplete quadratic + twist | Full-field Mellin/\((\mathcal F,\mathcal F\otimes L_\chi)\) Goursat **[FOUND]** (Katz/FKM); incomplete joint / 6th-Gaussian over \(\mu_n\) / Salié-twist phases / \(E(\Gamma^2)=\tfrac18 E(\Gamma)\) / mixed \(\sum P^3\overline Q^3\) all **[NOT FOUND]** | D | `notes/lit_sweep22_joint_PQ.md` |
| #23 | Effective Laurent / torsion mod \(p\) / GCD | Aliev–Smyth \(N_{\mathrm{tor}}(n,d)\) **[FOUND]** (codim-2 OK; \(N_0\) algorithmic); \(\#(\mu_n^k\cap V(\mathbb F_p))\) **[NOT FOUND]**; Levin/BCZ/CZ FF char-0 **[FOUND]**; mod-\(p\) GCD **[NOT FOUND]**; Silverman \(\mathbb F_q[T]\) blocks FF→mod-\(p\) transfer | D | `notes/lit_sweep23_Laurent_GCD.md` |
| #24 | Hua/VMVT on subgroups; EC along \(\mu_{2^v}\); \(\ell^2\)-decoupling→\(\mathbb F_p\) | (1) MM \(J_3\ll\|A\|^{35/9}\) for sparse \(A\subseteq\mathbb F_p\) **[FOUND partial]** (covers \(s=3,k=2\), not critical \(\|A\|^3\)); Hua-on-subgroups **[NOT FOUND]**; (2) Wooley nested EC in number/function fields **[FOUND]** (TDI+\(p\)-adic/degree); nesting along \(\mu_{2^v}\) **[NOT FOUND]**; (3) \(\mathbb Q_p\) parabola decoupling **[FOUND]**; BD-style \(\ell^2\) decoupling over \(\mathbb F_p\) / \(\delta\)-net on parabola **[NOT FOUND]** — \(R_3\ll s^3\) not covered | D/E | `notes/lit_sweep24_VMVT_Hua_EC_decoupling.md` |
| #25 | Sinnott/FW; splitting-boundary \(v_{\mathfrak p}\); Weber; Baker–Yu | (1) \(\mu=0\) via \(\Gamma\)-transform of rational measures **[FOUND]**; Sinnott→divisibility-event counting **[NOT FOUND]**; (2) classical split law + Hasse/local norms **[FOUND]**; packaged split→inert valuation jump for fixed \(\alpha\) **[NOT FOUND]**; (3) Weber open; Miller \(h^+(256)=1\); FK \(\ell<10^9\); Sinnott \((U:C)=c\cdot h\) **[FOUND]**; (4) Yu effective / Tate–Voloch qualitative **[FOUND]**; counting/average over many sums **[NOT FOUND]** | D | `notes/lit_sweep25_Sinnott_Weber_BakerYu.md` |
| #26 | (Arithmetic) self-averaging | Physics SA (Aharony–Harris / Wiseman–Domany) **[FOUND]**; phrase “arithmetic self-averaging” **[NOT FOUND]** (coinage); direct physics→Conj:SA transfer **blocked**; ANT shape analogues (BV, almost-all vs all, Var over families) **[FOUND]**; \(\mathrm{Var}_p(\Exc)\) **[NOT FOUND]** | D | `notes/lit_sweep26_self_averaging.md` |
| #27 | Standard conjectures ⇒ \(R_3\ll n^3\) at \(\sqrt p\)? | **None imply target.** GRH/EH/Lindelöf: no documented implication for mixed \(W\) (**[NOT FOUND]** Ankeny→subgroup cancel); SP conjectures miss mixed phase; \(E^+\ll n^{2+o(1)}\) **provably insufficient** for 6th moment; mod-\(p\) GCD / growing-family Deligne **[NOT FOUND]**; Cramér/Chowla predict heuristically only | D/E | `notes/lit_sweep27_conjectures_imply_R3.md` |
| #28 | Ternary near-min-weight of split \(p\)-ary BCH (\(n\mid p-1\), \(\delta=\gamma n\), wt \(O(w)\)) | Classical / Assmus–Mattson / MacWilliams: wrong scale (no poly(\(n\))); Krasikov–Litsyn: binary small-\(t\), binomial near \(n/2\); Ding–Li–Helleseth: extension length \(q^m-1\), no match; sparse-divisibility / Coppersmith: search not count; Lam–Leung: char-0 only — **poly(\(n\)) gas bound [NOT FOUND]**; heuristic main term \(\to0\) | D | `notes/lit_sweep28_BCH_ternary_near_min_weight.md` |
| #29 | Costas: all large orders algebraic? | Extinction of sporadics/UE **conjectured** (Drakakis–Iorio–Rickard 2011), not proved; exhaustive: 1 sporadic at 27, **0** at 28–29; poly(\(n\)) sporadic bound **[NOT FOUND]**; symmetry⇒algebraic **[NOT FOUND]** (anti-reflective fails); Welch \(=\) discrete exp on \(\mathbb F_p^\times\), exact count \(2(p-1)\varphi(p-1)\) | — | `notes/lit_sweep29_Costas_sporadic_algebraic.md` |
| #30 | EXTERNAL_SEARCH_PROMPT Targets A–E | **A** higher-dim `#(V∩H^r)` **[NOT FOUND]** (curves only); **B** KMSV drops `P(0,0)=0` for “lowest form ≥2 monomials” — still blocks nonzero constant; **C** GUV 6.9: natural RS condenser structurally lossy, not general impossibility; **D** moment-curve fibres `w=Θ(n)` **[NOT FOUND]**; **E** split BCH intermediate coset wt **[NOT FOUND]** | A–E | `notes/lit_sweep30_external_search_A_E.md` |
| #31 | Char-p unit eq; Subspace mod p; RS lossless; KSV `P^♯` | Voloch/Koymans 2-term counting **[FOUND]** (exception = Frobenius/isotrivial); split `μ_n⊂𝔽_p` / `k`-term counting **[NOT FOUND]**; Evertse torsion ≤`(k+1)^{3(k+1)²}` (not poly `n`); Subspace analogue **[NOT FOUND]** (negative FOUND); RS impossibility only GUV 6.9; arXiv:2005.05315 = KSV, `P^♯`=**lowest** homogeneous part | — | `notes/lit_sweep31_unit_eq_subspace_RS_condenser.md` |
| #32 | Quantitative toric MM; vanishing sums mod p; DM counting; RS↔MM bridge | Isolated torsion bounds indep. of order (Beukers–Smyth / Martínez); poly(`n`) with `r=Θ(n)` **[NOT FOUND]**; split-prime count **[NOT FOUND]**; Lam–Leung `W_p` / Dvornicich–Zannier structure (split = exceptional); DM/Adamczewski–Bell = decidability not poly counts; RS↔MM bridge **[NOT FOUND]**; Kalev = derivatives ≠ PV/squaring | — | `notes/lit_sweep32_toric_MM_vanishing_modp_bridge.md` |
| #33 | PHYSICS_SEARCH_PROMPT (constrained lattice counting) | Ice/dimer/vertex exact counts **[FOUND]** but **local-only**; global Fourier pins **[NOT FOUND]**; forced/accidental quantitative split **[NOT FOUND]** (Maxwell/CLS/ObD wrong shape); subextensive entropy **[FOUND]** (`∝N^{2/3}`, `∝L²`) via local packing; QMC config-vs-random excess **[NOT FOUND]** | — | `notes/lit_sweep33_PHYSICS_SEARCH_PROMPT.md` |

**Supporting (non-numbered):** `literature.md` (citation-hub map, confirms
the same hole bibliometrically); `minimal_reading_list.md` (annotated
bibliography, no verdict); `cluster_count_Nt.md` (parent sweep for N_t,
[NOT FOUND] on specific-coset low-weight/almost-all-cosets concentration);
`inspiration_cross_domain.md` (physics/combinatorics metaphors for N_t;
self-corrects sparse-root transfer to [BREAKS], upgrades Lee–Yang zeros to
[LITERAL]); `lit_crypto_physics_transfer.md` (confirms [NOT FOUND] any prior
paper running a REM/two-fluid physics program on algebraic RS codes for
FRI/MCA — methodological-novelty positioning, not a lemma closer).

**Self-corrections noticed while sweeping** (not cross-sweep contradictions —
no case found where sweep N's [NOT FOUND] was contradicted by a *different*
sweep claiming the same citation existed):
- #16's validation note reverses #16's own Layer-1 verdict (partial FOUND).
- #12's audit downgrades two *internal* claims (not literature) to OVERSTATED.
- #14's audit pass corrects its own first-pass Bourgain verdict and adds a missed citation (Garaev–Rudnick–Shparlinski 2024).

---

# INCONSISTENCIES FOUND (master list)

*Collected from all six research passes. These are internal documentation
inconsistencies — status-tag drift, staleness gaps, or self-contradicting
files — not new mathematical findings. Numbered Z1–Z6+ for cross-reference
from the track sections above; each track's research pass found additional
narrower inconsistencies not all repeated here — see each pass's own
"INCONSISTENCIES FOUND" section (preserved in session transcript) for the
full list. This section keeps the highest-value ones.*

**Z1. B2⁺ status contradicts itself within `bridging_lemma.md`.** Line ~390
tags it `[PROPOSED, elementary]`, "NOT yet formalized"; line ~904 of the
*same file* retags the same lemma `[THEOREM, elementary; verified]`.
`lines_above_johnson.md` §7.6 independently still says "[B2⁺ proposed]".
`objects.md` and current Lean (`LineDecoding.lean`) agree it is now genuinely
[THEOREM] — ground truth is clear, but `bridging_lemma.md` was never cleaned
up after the upgrade.

**Z2. Kernel-equivalence lemma (rung track) tag mismatch.** `rung_theorem.md`
explicitly tags it `[DERIV]`. `objects.md`'s "Proved edges" section lists the
same claim with no downgrade tag, directly below a genuine `[THEOREM]` row —
a reader could conflate the two rows' rigor.

**Z3. Locator correspondence: "[THEOREM, Lean]" (objects.md) vs "a natural
Lean target" (`locator_correspondence.md`'s own closing section).** Lean
component lemmas exist and closely match the proof structure, but no single
named theorem stating the full bijection as one Prop was found — the
[THEOREM, Lean] tag rests on inferring the pieces compose, not on reading one
closed statement.

**Z4. Fixed-w constant: stale exponent in `kernel_synthesis.md`.**
`fixed_w_constants.md` sharpens `p^w/s` to `p^w/s^{3/2}` (2026-07-19,
same day). `kernel_synthesis.md` still states the unsharpened `p^w/s` form as
its headline; `objects.md` correctly quotes the sharpened form. Not a
contradiction, a staleness gap.

**Z5. `condensate_rigidity.md` retains a stale table below its own withdrawal
box.** The file's top box explicitly retracts "Λ_max=condensate, zero gas,
confirmed to s=42" (counterexamples at (24,4), (36,4)). The body below still
prints the original pre-retraction all-zeros-gas table without editing it —
a reader who skips the top box is misled. `condensate_findings.md` correctly
reflects the retraction throughout.

**Z6. Target-E "best current bound" disagreement, and a same-day parallel-
track result not propagated into the track's own consolidation note.**
`targetE_max_reachable.md`, `targetE_corvaja_zannier.md`, and
`handoff_targetE_layer2_2026-07-20.md` (the session's own consolidation
document) all state `R_3≤C·s^{11/3}` as the current record. But
`s185_theorem_closures.md` (dated one day earlier) and `smooth_density_design_landscape.md`
(same day) report a better parallel-track result `R_3=6s³+O(s^{18/5})`,
already treated as "the new record" by `ethereum_fri_pcs.md` and
`fold_moment_recursion.md` outside this track. The handoff note never
mentions it. **This consolidated file adopts the `s^{18/5}` figure as current
in Track D §D3, but flags that the corpus's own internal notes disagree on
which is authoritative** — worth resolving in-repo.

**Z7. Layer1_ik_sheaf_invariants.md's (2,3) monodromy reading was refuted by
a later note but the original ledger table's strikethrough is easy to miss**
(`layer1_ik_moments_recheck.md` refutes it) — a skim-the-table reader risks
citing a stale reading.

**Z8. Two nominally-separate open problems (Track C's Layer 2 additive
object and Track D's conditioned-R_k / δ_N object) both reduce to bounds on
essentially the same character sum `P(t)=Σ_{a∈μ_n}e_p(t₁a+t₂a²)` at w=2, but
are tracked in separate notes with separate lit sweeps (#17 vs #18) and no
note in either track states outright "these are the same open lemma" —
`targetE_w2_to_wn_transfer.md` gestures at the connection but doesn't fully
identify it. Worth a follow-up note reconciling the two formalizations.

**Z9. Corpus-wide retraction rate is self-documented, not just inferred.**
`notes/session_review_2026-07-20.md` records ~12 self-corrections in one
22-commit session (Track C alone). This is consistent with the ~50%
historical retraction rate cited in this task's own instructions — treated
here as a corroborated fact, not a new finding.

**Z10. `condensate_measurement.md` §1 headline overclaims 𝔽_p equality.**
States "X(0)=C(s/d₀,j/d₀), independent of p" unqualified, reading as an
established 𝔽_p fact. Its own §7.2 error record, plus `converse_condensate_2power.md`
and `lean_status.md` §E, correct this: over 𝔽_p only `X(0)≥C(...)` is proved;
equality is measured, small-λ-only, and false in general ((32,6,2)
counterexample). The note itself calls this "an overclaim propagated into 7
docs before being caught" — self-flagged but the top-of-file framing was
never rewritten.

**Z11. `s_census_pricing.md` §3 — a `[THEOREM]`-tagged result is retracted
two paragraphs later in the same section** ("priced rung / quenched ceiling"
→ "[REFUTED as useful]", dominated by the trivial degree bound). A
grep-for-`[THEOREM]` pass would misclassify it. (Same item as Track A §A3's
"priced rung" row — flagged here again because it is exactly the failure
mode Z1/Z5/Z10 share: a correction present in-file but not reflected in the
section's own tag/heading.)

**Z12. `rank2_cone_vanishing.md`'s Theorem D leaves `p≡1 mod 8` marked
[OPEN]; `rank2_p1mod8_closure.md` (Theorem D′) closes it one day later.**
Not a contradiction once both are read, but citing Theorem D's status table
alone gives a stale [OPEN] tag (mirrors Z6's pattern for Target-E).

**Z13. `dual_cube.md` self-correction.** An earlier "most promising route to
close the kernel" (weight-resolved second moment) is retracted in the same
note — the moment ladder grows (2.55, 30.3, 576 across three tests), so the
second moment does not control the max at the A≲1 boundary. Route now
correctly marked dead-end, but the file's early framing still reads
optimistic if skimmed.

**Z14. `char0_E_exact.md` internal tag evolution across one file.** `E_ℂ(s)`'s
closed form migrates [MEASURED]→[DERIV]→[PROVED] within the same note, and a
"growth is logarithmic not power-law" verdict (§13) is explicitly retracted
two sections later (§13.1) as unfalsifiable on 5 data points — both are
self-corrected, but a reader citing an early section number would get a
superseded read.

**Z15. Scope/attribution note on Track E's own boundaries.** Several files
initially filed under "Cluster A" (`s_census_pricing.md`,
`prize_face_hamming_agreements.md`, `core_object.md`, `stepanov_cube.md`)
actually belong to the RS list-decoding kernel/S-census/rung track (= this
file's Track A §A3), not STARK-prime arithmetic proper — no mathematical
conflict, just a filing note so a future editor doesn't duplicate content
across Track A and Track E.

**No inconsistency found** between any track's final (most-recent) status and
`objects.md`'s own summary rows — despite high internal churn, every track's
*current* self-reported state matches what `objects.md` says about it. The
inconsistencies above are all about *stale intermediate states* still visible
in individual notes, not about the canonical glossary being wrong.
