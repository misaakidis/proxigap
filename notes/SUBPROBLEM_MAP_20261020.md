# The prize as four open subproblems — a map for the next agent (2026-10-20)

RS over BLS12-381, n = 2^20, rate ½, ε* = 2^−128. Answer point δ* = ½ − 8193/n. Budget B = 2^126.857 = 13.28 C₁,
C₁ = C(127,62) = 2^123.13. Rendered version of this page: the "Prize Subproblem Map" artifact. This file condenses
`notes/THE_PROVED_SPINE_20261020.md` (what is proved) and `corpus/views/CHAIN_ATLAS.md` (39 chains, 292 steps,
07-21 → 10-18). Every id below is a corpus node: `python3 corpus/build.py --dossier <id>`, or MCP `get` / `chain_step`.

**The prize is not proved.** The attack half is a theorem at BLS12-381. The safety half reduces by proved links to
three lemmas, and one unresolved computation (R) could move the answer point again. Settle R first.

## 1. Structure

```
prize at δ* = ½ − 8193/n
├── attack half ............ PROVED  (monotonicity + E0 + two-term line + (★′))
└── safety half ............ ⟸ monotonicity + E0 + clique layer + (RB)
    ├── clique layer ....... PROVED  2.03 C₁ = 2^124.15, every line, every field   M.clique_layer_count
    └── (RB) non-clique bad parameters ≤ B − 2^124.15 = 2^126.62
        ⟸ L1 ∧ L2 ∧ L3                       K.coding.the_safety_half_is_reduced_to_one_statement_rb
            L1  every rich line is a carrier line          (any field)
            L2  count carrier lines in characteristic 0    (⟨0⟩)
            L3  reduction mod r adds nothing               (⟨r⟩)
R (dashed): the mixed-stratum draft challenges the target itself — Q.mixed_stratum_reopens_the_answer_point
```

## 2. The margin at rung 8193 (units of C₁; B = 13.28)

| layer | census | node |
|---|---|---|
| clique layer, every line | 2.03 (proved) | `M.clique_layer_count` |
| carrier lines, linear type (clique included) | ≤ 11.42 = 2^126.64 (proved) | `M.census_linear_type_layer_bound` |
| quadratic types 1–2 | ≤ 0.72 (proved) | `M.quadratic_type_census_reduction` |
| everything uncounted (other quadratic types, mixed strata, layers ≥ 3, non-carrier lines) | ≈ 1.1 left, if the layers add | — |
| best known line, the π-pencil (a lower bound on the worst line) | 3.97 = 2^125.09, 1.74 bits under B | — |

A factor 3.35 more census on one line refutes 8193. The mixed-stratum draft (R) claims ≥ 2^143.08/s on one line —
far off this scale; if any of it survives, this table is the wrong table.

## 3. The subproblems, in the order to work them

### R · Is 8193 the right target? — unresolved

An ungated draft (commit `06dd051c`) sums a per-skeleton law to ≥ 2^143.08/s distinct bad parameters at rung 8193 on
the level-2 structured line, against B = 2^126.857. If its four hypotheses hold, rung 8193 is unsafe and the answer
moves down again.

- **Corpus:** `Q.mixed_stratum_reopens_the_answer_point`; related `M.mixed_stratum_per_skeleton_law`,
  `M.mixed_stratum_pin_rule`, `M.mixed_stratum_twist_decomposition`,
  `K.coding.the_live_risk_is_that_safety_at_8193_may_be_false`.
- **Hypotheses:** pin sufficiency; per-skeleton distinctness ≥ 2^m ρ; sharing bound s < 2^16; level transfer M = 2 → 8192.
- **Connects to:** everything. Its stratum is L2's open middle, so the answer informs L2 either way.
- **Next:** the draft's own check — sample pin-admissible configurations at n = 256, confirm each is a certificate,
  count collisions. The weakest hypothesis is the level transfer; transfers are where this repository has erred before
  (`K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`).
- **Result (2026-10-20) `[M]`:** the check was run at n = 128 and n = 256 (lane X; details in the spine §6.4). Pin sufficiency and
  necessity exact on 68 000 / 17 000 samples, the per-skeleton law confirmed at n = 128, zero collisions. The draft survives; its
  stratum is O026 layers ≥ 3 (a mirror pair = two singles), outside every proved bound. **The decisive remaining hypothesis is the
  level transfer M = 2 → 8192** (tower invariance, `K.coding.tower_invariance_refutable_half_holds`, one step by the fold lemma,
  no written proof, no iteration). Until it is settled, 8193 is a candidate, not a target.

### L1 · Every rich line is a carrier line — open

Over 𝔽_r, every line with more than T₁ non-clique bad parameters at rung 8193 is a carrier line (a pull-back of a
horizon pencil along X^8192). Proved above count thresholds; open in general.

- **Corpus:** `X.closing.L1`, `Q.rich_lines_conjecture_III`.
- **Proved inputs:** `M.theorem_R_rich_pencils_are_folds` (⟨0⟩), `M.carrier_line_ratio_characterisation`,
  `M.rank_one_forces_carrier_times_envelope`.
- **Connects to:** reduces "every line" to carrier lines, which L2 counts. Theorem R is characteristic-zero, so over
  𝔽_r it needs a transfer — L3's kind of statement.
- **Lineage (8 chains):** 08-14 Lemma A `X.links0814.lemA` · 08-25 open item 3 `X.proof0825.uniform` · 09-07 the
  general-line bridge, unowned `X.complete0907.bridge` · 09-08 `X.proposal0908.L2`, `X.proposal0908.L4` · 09-18
  `X.statement0918.rest` · 09-27 `X.master.s6` · 10-18 `X.closing.L1` · 10-19 "a reading, not a theorem"
  `X.foldclock1019.L1`.
- **Tried:** coordinate-section extremality — dead, false at 2 of 6 points
  (`K.coding.four_claims_retracted_in_one_session`); (TOE) general-line coverage — dead, proved false
  (`K.coding.toe_is_false_and_the_s2_row_loses_an_owner`); fold induction — carries only pair-rich witnesses
  (`K.coding.fold_induction_carries_only_pair_rich_witnesses`); Theorem R — partial, above thresholds; rank-drop via
  (A1) — partial, closes L1 given a reading not yet a theorem (fold clock 64.2.6).
- **Next:** make the overdetermined-rank formulation a theorem, or push Theorem R's thresholds down to T₁. Owned by
  nobody since August.

### L2 · Count carrier lines in characteristic 0 — open

Over a number field, non-clique exact certificates on carrier lines number at most (K_L − 2.03)·C₁ with
K_L·C₁ + E_F ≤ B. Known K_L ≥ 2.74; the π-pencil reaches 3.97. Structure is the easy part; the exact maximum is the
hard part.

- **Corpus:** `X.closing.L2`, `Q.fold_loses_nothing_and_step_B`, `Q.no_accident_in_characteristic_zero`.
- **Proved inputs:** `M.contracted_two_term_lines`, `M.orthocentre_window_theorem`, `M.top_gap_forces_coset_union`,
  `M.one_class_pencils_never_twist`, `M.rank_theorem_pair_free`, `K.cyclotomic.core2_is_proved_on_five_infinite_classes`.
- **Fence:** the pairing lemma covers the model minor, not the prize's minor
  (`K.cyclotomic.the_pairing_lemma_closes_only_the_model_minor`).
- **Connects to:** counts what L1 hands over; leaves to L3 only what reduction mod r could add. Its open middle is R's stratum.
- **Lineage (13 chains):** 08-13 `X.elementary0813.mixed`, `X.entropy0813.FB` · 08-14 `X.links0814.lemB`,
  `X.links0814.lemC` · 08-20 `X.landing0820.keystone`, `X.ledger0820.K6` · 08-23 `X.paper0823.census` · 08-24 the
  squeeze `X.beautiful0824.l9` · 09-07 `X.complete0907.K1` · 09-16 `X.exterior0916.middle`, `X.ternary0916.R1` ·
  09-20 `X.y0920.F`, `X.y0920.stepB` · 09-27 `X.master.s4`, `X.master.s5` · 10-18 `X.closing.L2` · 10-19
  `X.foldclock1019.char0`.
- **Tried:** counting/pigeonhole/overlap — dead, provably vacuous at capacity
  (`K.coding.the_vacuity_theorems_are_theorems`); Bad ≤ family, collision abundance, family decay — dead
  (`M.bad_le_family`, `K.coding.safety_needs_collision_abundance`, `M.K2_family_decay`); Lemma K, (K1++), (D) — dead
  (`M.K1pp_ceiling`, `M.descent_inequality_D`); general moment-window and Padé window theorems — dead (09-20 handoff
  §5); entropy (FB*), Padé/Hankel on |D| = 1, folded Stepanov, kernel-law depth — open; structure at the ends
  (Lam–Leung, window theorem, E4, Theorem R, comb, contracted two-term lines) — works.
- **Next:** stop adding frames to the middle; five have failed. Classify structure types with the proven end
  machinery, then enumerate the maximum exactly. Do it after R.

### L3 · Reduction mod r adds nothing — open

Over 𝔽_r, the bad parameters on carrier lines that are not exact certificates of a characteristic-zero lift stay
within what L2 leaves. Sharpest form (H): at most √|X| = 2^125.8 hole sets T ⊂ μ_256 with the quadratic minor
D(T) = e₂e₃ − e₁e₄ in the prime 𝔭_r.

> *Correction (2026-10-20, later):* `e₂e₃ − e₁e₄` is the horizon **model** minor. The prize's true horizon minor is
> `D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}` (framework §389 `[X]`, fold-clock §81), and at the deployed rung the statement is
> rung three at level 256: two window minors on 125-subsets of μ_256 (spine §0, `K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`).
> Any (H)-statement, conditional theorem or computation targeted from this map must be on the true minor; the pairing lemma's
> fence (`K.cyclotomic.the_pairing_lemma_closes_only_the_model_minor`) applies here too.

- **Corpus:** `X.closing.L3`, `Q.reduction_adds_nothing_K`, `Q.no_resonance_at_the_horizon_H`,
  `Q.degree_one_prime_genericity`.
- **Proved inputs:** `M.transfer_mass_floor`, `M.level128_prime_ideal_lambda1`, `M.mass_theorem_horizon_average`,
  `M.strong_linear_theorem`, `M.crystal_prime_theorem`, `M.incidence_form_of_H`.
- **The question changed type.** In August the field question was linear (a short ternary vector in an ideal,
  certifiable by lattice enumeration, as (★′) was). At rung 8193 it is quadratic (rung three at level 256). The strong
  linear theorem does not reach the quadric and the norm route is saturated (`K.lattice.norm_route_saturated`).
- **Connects to:** transfers L2's count to the named prime. L1 over 𝔽_r and the pair-poor strata are recorded as
  reducing to it by a reading, not a theorem.
- **Lineage (14 versions):** 07-24 `X.c1plan0724.C1` · 08-11 `X.tree0811.BULK` · 08-13 `X.assembly0813.residue` ·
  08-16 `X.reduction0816.residual` · 08-20 `X.landing0820.tiv`, `X.ledger0820.K3` · 08-25 `X.proof0825.residue` ·
  09-05 `X.general.tiv` · 09-07 `X.complete0907.K2` · 09-08 `X.proposal0908.L6` · 09-11 `X.crystalline0911.NP` ·
  09-20 `X.y0920.K` · 09-27 `X.master.s7` · 10-18 `X.closing.L3` · 10-19 `X.foldclock1019.H`.
- **Tried:** averaging over primes — all but 2^−103.8 at the horizon, never one prime
  (`K.cyclotomic.averaging_proves_the_family_never_the_instance`); Fourier/amplitude — dead, Parseval forces
  |N̂| ≥ √|X| (`K.cyclotomic.amplitude_methods_cannot_reach_the_horizon`); Galois/equivariance — trivial at
  p ≡ 1 mod n (NS1003 §66); BGK — no-go at this scale (fold clock §57); incidence (Stevens–de Zeeuw) — 2^184 where
  2^126 is needed; linear norm floor and lattice enumeration — decide linear statements, saturate at the quadric;
  crystal primes y^{N/2}+1 — exact, but not the BLS family.
- **Next:** decide the target before investing: a conditional theorem, an almost-every-prime theorem, or theory plus
  a certified computation if (H) can be cast as short-vector statements. No technique family in the corpus has a live
  route to the quadratic statement at one prime.

## 4. How the subproblems depend on each other

1. **R gates the targets.** If the mixed stratum survives its check, rung 8193 is attacked and L1–L3 are restated at
   the next answer point. This has happened twice (4097 → 8193; 125/256 ↔ 126/256).
2. **(RB) = L1 ∧ L2 ∧ L3, after the clique layer.** The clique layer is counted for every line over every field; (RB)
   is the rest, ≤ 2^126.62.
3. **L1 → L2.** L1 shrinks "every line" to carrier lines; L2 counts those. A non-carrier rich line escapes L2's count.
4. **L2 → L3.** L2 is a characteristic-zero maximum; L3 says the named prime adds nothing. L3 cannot be stated sharply
   before L2 fixes what "the characteristic-zero census" is.
5. **L2's middle = R's stratum.** The mixed strata are the part of L2 never counted since 08-13, and the part R claims
   is large. One computation informs both.
6. **L1 over 𝔽_r leans on L3.** Carrying Theorem R to 𝔽_r is a transfer, the same kind of statement as L3.

## 5. Technique × subproblem

| family | L1 all lines | L2 char-0 count | L3 at r |
|---|---|---|---|
| rank, linear algebra ⟨any⟩ | works: carrier characterisation, clique count | works: clique layer, Theorems C/D of 09-20 | limited: Theorem C holds over 𝔽_r; one missing clique only |
| 2-adic, Galois, Lam–Leung, Kronecker ⟨0⟩ | partial: Theorem R above thresholds | works at the ends (window theorem, E4, comb); middle open | no-go: Galois trivial at p ≡ 1 mod n |
| counting, pigeonhole, packing, moments | vacuous: graph tools see only packing | vacuous at capacity (proved) | vacuous |
| averaging over primes | — | — | family only: 2^−103.8 at the horizon; P2 blocks the instance |
| lattice, height, norm floor ⟨r⟩ | one line: coordinate line certified from rung 39 088 | — | linear only: (★′) certified; saturated at the quadric |
| Fourier, Weyl, BGK, incidence | — | — | no-go / short: amplitude no-go; incidence gives 2^184 vs 2^126 |
| entropy, Stepanov, Padé/Hankel, kernel law | — | open: each tried on the middle, none closed it | — |
| exact computation | — | untried at scale: enumerate structure types guided by theory | linear parts: short-vector certificates, as for (★′) |

## 6. Proved base (citable by any subproblem) and answer-point history

- census = error, an equality: `M.bridge_census_is_error` (Lean), `M.E0_mca_is_the_certificate_census`
- one rung suffices: `M.one_rung`
- the fold: `M.digital_theorem`, `M.two_determinants`, `M.band_stack_full_row_rank`, `M.step_theorem`, `M.slack_law` (all Lean)
- characteristic zero: `M.balance_theorem_prime_power_polygon`, `M.comb_criterion`, `M.top_gap_forces_coset_union`,
  `M.orthocentre_window_theorem`, `M.theorem_R_rich_pencils_are_folds`
- the folded problem: `M.clique_agreement_is_row_agreement`, `M.carrier_transport_of_bad_parameters`,
  `M.kernel_scroll_singular_pencil`
- full list with statements: `notes/THE_PROVED_SPINE_20261020.md`

The answer point has moved; check the attack side first. 08-16: 125/256 at n = 256, attack tag withdrawn by the R331
audit · 08-20: rung 2, over the allowance on 08-23 · 08-25: a* = 4097, safety false on one explicit line
(`K.coding.the_safety_half_was_a_bracket_too_optimistic`) · 09-02: a* = 8193, standing; challenged by R.

## 7. Conventions that have caused errors

- **Rung = gap + 1** (agreement κ + a; e₁ = ⋯ = e_{a−1} = 0). NS1003 §65 counts window length. Mixing them moved a
  09-08 statement one octave at powers of two (`K.method.the_rung_is_counted_two_ways`).
- **Place tags:** ⟨any⟩, ⟨0⟩, ⟨r⟩. A ⟨0⟩ theorem says nothing at r without a transfer.
- **Status tags:** [P] [T] [M] [C] [D] [X]. A later statement wins; nothing is deleted.
- **Cite by content.** "Theorem A" names five results, "L1" four, "the bridge" three, (K1)/(K2) two each
  (`K.method.the_early_chains_reuse_theorem_and_link_labels`, `K.method.two_laws_are_called_mirror_and_two_are_called_corner`).
- **Before deriving:** `--dossier <id>` and MCP `ask`; absence from a dossier means unsearched. **Before trying a
  route:** read that subproblem's "Tried" and `chain_step` on its lineage. Summaries overstate: trust a status only when
  a corpus node or a harness backs it.

## 8. The second challenge: list size (round notes §174, §175)

- **Interleaving is free in the prize range** (`K.coding.interleaving_is_free_for_the_list_in_the_prize_range`): a random projection reduces
  every `m` to `m = 1` when `ε*²|𝔽| < 1`, i.e. `|𝔽| < 2^256`. O6 is closed there.
- **The list follows MCA one rung later** (`K.coding.product_words_attack_the_list_through_a_star_minus_two`). §174 first concluded the
  opposite; §175 retracted that the same day.
  - Product words attack the list through rung `a*_MCA − 2` at every rate: `8191`, and `4095` at rate 1/16.
  - The list's safety at `a*_MCA − 1` follows from CA safety of `RS[n/2−1]` at `a*_MCA` (monomial identity + [CS25] Thm 2).
- **No separate list problem:** the list challenge is (RB) for the code of dimension `n/2 − 1`. Work on R and L1–L3 should be stated so it
  covers both dimensions.

Status: a map, no new result. The prize is not proved.
