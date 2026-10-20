# The proved spine — what is a theorem, link by link, with its corpus node

**2026-10-20.** A reading of the repository from the definitions to the prize's reduction, keeping only what is proved, and naming
for every link the corpus node that holds it (`python3 corpus/build.py --dossier <id>`, or the MCP tools `get`, `chain_step`,
`chains`). Nothing here is new mathematics: it is the spine the paper is written from, assembled after every proof chain in the
repository was mapped (`corpus/views/CHAIN_ATLAS.md`) and every step those chains prove was banked (corpus `LOG.md` batches 110–117).

**The prize is not proved.** The attack half is a theorem at BLS12-381. The safety half reduces, by the proved links of §§1–5, to
three statements (§6), and the answer point itself carries one unresolved challenge (§6.4).

**How to read it.**
- Tags are the corpus statuses: `[P]` proved; `[P, Lean]` proved and machine-checked (`terminal-lean` and `Proxigap/`, both rebuilt
  2026-10-20 with no `sorry`); `[THM]` an external theorem, cited; `[M]` measured; `[D]` derived reading; `[C]` conjecture; `[X]`
  refuted.
- Place tags: `⟨any⟩` any field; `⟨0⟩` characteristic zero (uses the ℤ-basis, Galois, Kronecker or Lucas); `⟨r⟩` at the named prime.
- **Rung convention: rung = gap + 1** (agreement κ + a, gap e₁ = ⋯ = e_{a−1} = 0). NS1003 §65 counts window length instead; the two
  differ by one octave at powers of two (`K.method.the_rung_is_counted_two_ways`).
- **Names are by content.** "Theorem A" names five unrelated results in this repository, "L1" four, "the bridge" three
  (`K.method.the_early_chains_reuse_theorem_and_link_labels`; table in §8). Cite the node id, not the letter.

---

## 0. The statement

| symbol | value |
|---|---|
| code | `RS[𝔽_r, μ_n, k]`, `n = 2^{20}`, `k = 2^{19}` (rate ½), `r` the BLS12-381 scalar prime, `log₂ r = 254.86` |
| soundness | `ε* = 2^{−128}`; budget `B = ε*·|𝔽| = 2^{126.857}` |
| census unit | `C₁ = C(127, 62) = 2^{123.13}`; `B = 13.28·C₁` |
| claim | `δ*_mca = ½ − 8193/n = 0.49219`, i.e. rung 8192 attacked and rung 8193 safe |

The answer point is `M.answer_point_corrected` `[P]`: `a* = 2^{s*} + 1 = 8193`. It replaced `a* = 4097`, whose safety half is false
(`K.coding.the_safety_half_was_a_bracket_too_optimistic`, `M.answer_point_general` superseded). At the deployed rung a one-class line
descends to **rung three at level 256** — two window minors on 125-subsets of `μ_{256}`, not one on 126-subsets
(`K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`, `M.answer_rung_level_ladder`). Chain atlas: `X.closing.theorem`.

---

## 1. The reduction — any code, any line, any field `⟨any⟩`

1. **Subtraction.** Two distinct members of a line agreeing with `𝒞` on one set force the pair to agree there; so the certificate map
   is a partial function and the bad set is its image. `M.subtraction_lemma` `[P]`.
2. **The locator dictionary.** `R_S(f)` is the top `a` coefficients of `V_T(x)·f̂(x) mod Z_𝒟(x)`: certification is one convolution of
   the word with its error locator, cyclic on the smooth domain. `M.locator_dictionary` `[P]`.
3. **The census is the error.** For any line, rank `M(S) = 0` ⟺ correlated agreement, rank 1 ⟺ exactly one bad challenge; hence
   `Bad(L) = image(S ↦ γ_S)`, an equality. `M.bridge_census_is_error` `[P, Lean]` (`Chain/Bridge.mcaBadSet_eq_image`). On the smooth
   domain, `ε_mca(𝒞, 1 − ρ − a/n) = max_ℓ |Cert_a(ℓ)|/|𝔽|` exactly — no square-root loss, no union bound.
   `M.E0_mca_is_the_certificate_census` `[P]`.
4. **One rung suffices.** A bad parameter at rung `a` is bad at `a − 1`; safety at one rung propagates to every deeper radius.
   `M.one_rung` `[THM, machine-checked]`, `K.coding.one_rung_suffices`.
5. **Interleaving is free for MCA.** `ε_mca(𝒞^{≡d}, δ) = ε_mca(𝒞, δ)` for every 𝔽-additive code. `M.mca_is_interleaving_invariant`
   `[THM]` ([Jo26] Thm 4.7; `L.jo26_interleaving`). **The list follows MCA one condition later** (DEEP comes free):
   `K.coding.the_list_is_not_a_second_open_problem` `[P]`.

*So the prize is one census:* the number of distinct certificates of the worst line at rungs 8192 and 8193.

---

## 2. The smooth domain, read 2-adically — the fold `⟨0⟩` / `⟨any⟩`

6. **Everything is 1 + small.** `e_j(T) ≡ C(m, j) mod 𝔮` for every `T`. `M.digital_theorem` `[P, Lean]` (`Chain/Digital.digital_congruence`).
   The alive layers are Lucas, and the rung is one more than the Lucas gap. `M.lucas_gap_theorem` `[P]`.
7. **The gate.** Alive readouts at mass `m` form runs of length exactly `2^{v₂(m)}`; the rung-`a` window is alive iff
   `2^{⌈log₂a⌉} | m`; live masses force odd eliminations; a corner is carry-free iff `a = 2^k`.
   `M.lucas_gate_runs_and_windows`, `M.gate_sign_law_and_carry_free_corners` `[P, Lean]` (`Chain/Gate`).
8. **A lie is a tree.** `V_T = ∏_b D_{U_b}(X^{2^b})`, `U_b` pair-free, mass `m = Σ 2^b|U_b|`. `M.carry_tree_factorization` `[P]`,
   from the one-level split `E_T = ∏_P(1 − ζ^{2a}z²)·∏_U(1 + ζ^u z)` (`M.folded_times_squarefree` `[P]`). For the monomial pair a
   rung-`a` failure is exactly the gap `e₁ = ⋯ = e_{a−1} = 0` with certificate `±e_a`: `M.gapped_locator_normal_form` `[P, Lean]`.
9. **The one determinant.** For pair-free `U`, `Res(A_U, B_U) = ±∏(u_i + u_j)`, a unit at the prime ideal unconditionally.
   `M.two_determinants` `[P, Lean]` (`Chain/Polyphase.oddHalf_eval_ne_zero`).
10. **The fold preserves the gap.** Coprimality forces full row rank of the band stack at every truncation: the gap transfers onto the
    half-length shared locator, the certificate riding along. `M.band_stack_full_row_rank` `[P, Lean]` (`Chain/Transfer.no_row_dependency`).
11. **Pin or pay.** `∏(1 − tz) = A(z)B(z²)`: the rung-`a` condition is "A's odd coefficients vanish up to `a`", plus the same problem at
    rung `⌈a/2⌉`; carries satisfy `u = 0` or `u ≥ a`. `M.fold_generating_identity` `[P]`, `M.step_theorem` `[P, Lean]` (`Chain/Slack`).
12. **The slack law.** `σ′ = σ/2 − u`: every descent ends at a corner (`V = X^a + c`, a coset) or overshoots (empty).
    `M.slack_law` `[P, Lean]` (`Chain/Slack.slack_renormalization`, `Chain/Corner.corner_coset`).

---

## 3. Characteristic zero — what the exact half proves `⟨0⟩`

13. **Balance.** On the `2^K`-gon a weighted subset sums to zero iff it is centrally symmetric (Lam–Leung at a prime power).
    `M.balance_theorem_prime_power_polygon` `[P]`. Fourier form, any field of characteristic ∤ n: `p_k(f) = 0` for all `M ∤ k` ⟺
    `f` constant on `μ_M`-cosets. `M.comb_criterion` `[P]`.
14. **A top gap forces cosets.** `e₁ = ⋯ = e_{a−1} = 0` ⟺ `T` is a union of `μ_{2^L}`-cosets, `L = ⌈log₂ a⌉`.
    `M.top_gap_forces_coset_union` `[P]` (false over 𝔽₉₇, 𝔽₁₉₃: `K.coding.e4_needs_a_characteristic_zero_input`). Anywhere in the
    spectrum: `M.spectral_gap_theorem_on_a_cyclic_two_group` `[P]`.
15. **The window theorem.** `e_d ≠ 0`, `e_i = 0` on `(d, d + a′)`, `a′ > 2d` ⟹ `T = D ⊔ P`, `P` a union of `μ_M`-cosets, `d` islands.
    `M.orthocentre_window_theorem` `[P]` (14 is its `d = 0` case).
16. **Exact censuses.** On the coordinate line at rate ½, `census(n, a) = (3^{n/2a} − 1)/2` if `a` is a power of two, else 0 — so
    `census(2^{20}, 8193) = 0`. `M.coordinate_line_census_at_rate_half` `[P]`. Base count `|{e₁(B)}| = 3^{N/2}`: `M.base_count_exact` `[P]`.
17. **Rich pencils are folds.** A degree-`M` rational function with `k` full polygon fibres has `k ≤ 14(1 − |Γ|/M)`; beyond, it is
    `X^M` or dihedral. `M.theorem_R_rich_pencils_are_folds` `[P]`.
18. **The folded problem.** `f = Σ X^k f̂_k(X^M)`; agreement on a whole clique is agreement of all rows at its label
    (`M.clique_agreement_is_row_agreement` `[P]`); carrier lines transport bad parameters to rung `M + #holes`
    (`M.carrier_transport_of_bad_parameters` `[P]`); rank one forces carrier × envelope (`M.rank_one_forces_carrier_times_envelope` `[P]`);
    more than `n′ − k′` parameters force a singular pencil (`M.kernel_scroll_singular_pencil` `[P]`); carrier lines are exactly the lines
    whose ratio is constant on `μ_{8192}`-cosets (`M.carrier_line_ratio_characterisation` `[P]`).
19. **Contracted two-term lines.** At every rung `M < a ≤ 2M − 1`, including 8193, the certificates are exactly the clique unions minus
    the holes. `M.contracted_two_term_lines` `[P]` (the 09-20 "Theorem A").

**Fence.** The pairing lemma — exact zeros of the horizon minor are the antipodal unions (`M.exact_rank_one_locus_is_antipodal`) — is
proved for the **model** minor, not the prize's true minor (`K.cyclotomic.the_pairing_lemma_closes_only_the_model_minor`). The exact
half at the horizon is therefore not closed for the monomial pencil.

---

## 4. The attack half — a theorem at the named prime `⟨r⟩`

20. **The two-term line.** `(e₀, e_{4096})` at rung 8192 has the `3^{82}` unions of diameters of the 256-gon as certificates.
    `M.monomial_attack` `[P]`. No correlated agreement, by a degree count: `M.ca_fails_by_degree_count` `[P]`.
21. **(★′) distinctness.** The rank-84 lattice has no nonzero vector in the box `{−2..2}^{82} × {−1,0,1}^2`, so the `3^{82} = 2^{129.96}`
    certificates are distinct mod `r` and `ε_mca(½ − 8192/n) > 2^{−128}`. `M.star_prime_distinctness_at_bls12_381` `[P]` (exact
    enumeration 2026-09-20..24); independently `K.lattice.the_lower_half_is_proved_at_the_named_prime` `[P]` (0.11 bits to spare).
22. **Every large prime.** For every `p > 2^{249}`, all but a `2^{−4}` fraction of free-row pencils have all `C(128, 62)` ratios
    distinct. `M.free_row_pencil_distinct_ratios` `[P]`.

With 3 and 4, **rung 8192 is attacked at BLS12-381**: `X.closing.attack` compiles PROVED. (At rung 2, every rate and field, the
product word gives the earlier attack: `M.product_word_attack` `[P]`.)

---

## 5. The safety half — what is proved, and the reduction

**Proved at `r`, unconditionally:**
23. **The clique layer.** For any line over any field, parameters certified by `k′ + 1` full cliques of `μ_{8192}` and a hole number at
    most `C(128, 63) = 2^{124.15} = 2.03·C₁`. `M.clique_layer_count` `[P]`.
24. **The census-bearing layer.** Carrier lines of linear type, steering allowed: census `≤ 11.42·C₁ = 2^{126.64} < 2^{126.857}`.
    `M.census_linear_type_layer_bound`, `M.linear_type_twisted_layer_cap` `[P]` (exact DP plus finite checks at `r`). Quadratic types 1–2
    are bounded at `0.72·C₁`: `M.quadratic_type_census_reduction` `[P]`.
25. **The coordinate line.** Certified from rung 39 088 at BLS12-381 by the conjugacy lever. `M.conjugacy_lever_coordinate_line` `[P]`.
26. **Every line, to Johnson.** `δ ≤ 0.293` field-free. `M.three_regimes_of_the_radius_at_r` `[P]` — which also proves that between
    `0.456` and `0.492` **every proof must use primality**.

**Proved for almost every prime, never for one:** the horizon field half at all but `2^{−103.8}` of admissible primes
(`M.mass_theorem_horizon_average` `[P]`); the odd moments at all but `2^{−24.7}` (`M.strong_linear_theorem` `[P]`); exactly, at crystal
primes `y^{N/2} + 1` (`M.crystal_prime_theorem` `[P]`, not the BLS family). Averaging is consistent only over families far larger than
one prime (`K.cyclotomic.averaging_proves_the_family_never_the_instance`).

**The reduction** (`notes/CLOSING_PROOF_ASSEMBLY_20261018.md`; `X.closing.safety`). By 3, 4 and 23:

> safety at 8193 ⟸ **(RB)**: the non-clique bad parameters of every line number at most `B − 2^{124.15} = 2^{126.62}`,

and (RB) ⟸ (L1) + (L2) + (L3) of §6. The known margin at the answer point is about **1.74 bits**
(`K.coding.the_safety_half_is_reduced_to_one_statement_rb`).

---

## 6. What is not proved — exactly

1. **(L1) structure, any field.** Every line over `𝔽_r` with more than `T₁` non-clique bad parameters at rung 8193 is a carrier line.
   Proved above the count thresholds; open in general. `Q.rich_lines_conjecture_III` `[C]`; partial: `M.theorem_R_rich_pencils_are_folds`,
   `M.carrier_line_ratio_characterisation`. *History:* this is the August "general-line bridge" (THE_PROOF open item 3), carried
   unchanged through four chains (`X.proof0825.uniform` cluster in the atlas).
2. **(L2) Step B, characteristic zero.** For carrier lines over a number field the non-clique exact certificates number at most
   `(K_L − 2.03)·C₁`, with `K_L·C₁ + E_F ≤ B`. Known `K_L ≥ 2.74`. `Q.fold_loses_nothing_and_step_B` `[C]`; partial:
   `M.contracted_two_term_lines`, `M.one_class_pencils_never_twist`, `M.rank_theorem_pair_free`,
   `K.cyclotomic.core2_is_proved_on_five_infinite_classes`. Finite algebraic questions over ℚ(ζ): `Q.no_accident_in_characteristic_zero`.
3. **(L3) the field lemma at `r`.** Reduction mod `r` adds no certificates beyond what (L2) leaves. `Q.reduction_adds_nothing_K` `[C]`.
   Sharpest form **(H)**: `#{T ∉ Z₀ : D(T) ∈ 𝔭_r} ≤ √|X| = 2^{125.8}` on the hole sets of `μ_{256}`. `Q.no_resonance_at_the_horizon_H`;
   the conjecture behind it: `Q.degree_one_prime_genericity`. Equivalent forms: `M.incidence_form_of_H` `[P]` (and `Q.collision_statement_C12`);
   above the horizon: `Q.pair_statement_above_the_horizon`. Partial: `M.transfer_mass_floor`, `M.level128_prime_ideal_lambda1` `[P]`.
4. **The live risk.** An ungated draft sums a per-skeleton law to `≥ 2^{143.08}/s` bad parameters at rung 8193 on one structured line
   against `B = 2^{126.857}` — rung 8193 unsafe **if** four of its hypotheses hold. Unresolved; quarantined both ways:
   `Q.mixed_stratum_reopens_the_answer_point`. The decisive check it names is a computation (sample pin-admissible configurations at
   `n = 256`, confirm certificates, count collisions). **Run it before any further work on (L1)–(L3).**
   *Result (2026-10-20, `[M]`, lane X scratch `scratchpad/lanes/X/`, scripts `mixed256.py`, `mixed_skel.py`): run at `n = 128` and
   `n = 256` (level 2, rung 3, rate ½, two 61-bit primes ≡ 1 mod n). Pin sufficiency 68 000/68 000 at `n = 256`, pin necessity
   17 000/17 000 controls, the per-skeleton law `2^m·ρ·comp` matched quantitatively at `n = 128` (six skeletons) and without visible
   collapse at `n = 256`, zero γ-collisions within or across skeletons, prime-independent on 3 400 cross-checks; exact
   `LB(32) = 5.6486·C₁` (`lb32_exact.py`) against the draft's sampled 5.67. **No hypothesis of the draft fails at any size.** What the
   sample cannot see: distinctness beyond `≈ 2^{31}` (birthday) and the sharing bound. What remains between the draft and
   "`8193` unsafe": hypothesis 4, the level transfer `M = 2 → 8192` (tower invariance, `FINAL_IDEAS_20260927` §2, Lane A A45.1:
   one step by the fold lemma, measured at level 2 → 4 on three twists, no written proof, no iteration). The mixed stratum lives in
   O026 layers `≥ 3` (a mirror pair is two singles), which every proved bound excludes, so nothing proved contradicts it.*

---

## 7. The answer point's own history — a fence

| date | answer | fate | node |
|---|---|---|---|
| 08-16 | `125/256` at `n = 256` (rung 3) | attack tag withdrawn (R331) | `X.answers0816.mca` |
| 08-20 | rung 2 | rung 2 over the allowance at the instance (08-23) | `M.answer_point_rung`, `K.coding.deployed_n_is_above_the_rung2_ceiling` |
| 08-25 | `a* = 4097` at `n = 2^{20}` | safety half false | `K.coding.the_safety_half_was_a_bracket_too_optimistic` |
| 09-02 → | `a* = 8193` | standing; challenged by §6.4 | `M.answer_point_corrected` |

Each move came from an explicit line breaking a safety claim. The attack side is cheap to test and has been right every time.

---

## 8. Names that mean different things here

| name | meanings (corpus ids) |
|---|---|
| Theorem A | top gap ⟹ cosets (08-13, `M.top_gap_forces_coset_union`); ternary class sum (`M.class_count_as_ternary_lattice_sum`); product-word attack (CHAIN C6, `M.product_word_attack`); contracted two-term lines (`M.contracted_two_term_lines`); O026 and framework uses (`K.method.two_results_are_called_theorem_A`) |
| the bridge | the census is the error (`M.bridge_census_is_error`); the general-line bridge (§6.1); T3(b)'s row-direction lemma (`M.reversed_reduced_carrier_is_the_row_direction`) |
| (K1)/(K2) | LANDING's keystones (counts) vs THE_COMPLETE_CHAIN's keystones (ℚ̄ and modular) |
| L1 | fibre-Vandermonde (08-10), the ledger wall (08-11), coset lines (09-08, refuted at `a = 2^k`), rich lines (10-18) |
| mirror law | the self-inversive identity `e_{t−j} = e_t·ē_j` `[P]` vs the refuted `M.mirror_law` |
| corner | THE_PROOF's corner (in `M.slack_law`) vs the 3-adic `M.corner_law` |
| rung | gap + 1 (this note) vs window length (NS1003 §65) |

---

## 9. Where each piece lives

- Every node: `corpus/graph/`, or `python3 corpus/build.py --dossier <id>`.
- Every chain, step and parallel route: `corpus/views/CHAIN_ATLAS.md`; MCP `chains`, `chain_step <id>`.
- Lean: `terminal-lean/TerminalLean/Chain/` (§§1–2) and `Proxigap/` (certified instances, locator correspondence, energy identity).
- The closing assembly: `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`; the field-half framing: `notes/FOLD_CLOCK_FRAMING_20261018.md` §§64–70.

**The prize is not proved.** What is proved is §§1–5; what remains is §6, and §6.4 comes first.
