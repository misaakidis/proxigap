# HINTS — for the agent working on proving the prize

*Written 2026-09-06 from the corpus at `main`. Every claim here carries a node id: look it
up with `dossier <id>` or `get <id>` rather than trusting this file, which is a **pointer**,
not a source. Where this file and the graph disagree, the graph wins.*

---

## Read first — 2026-10-20, after gap backfill 6 (the corpus now reaches `5df40359`)

The sections below §00 were written on 2026-09-06. Where they disagree with this section, this section
wins. In particular §1's "the whole open problem is `(256, ½)`" predates SPINE-REVISIONS 2 and 3 (`STATE.json`).

### 00.1 Where the prize stands

- **The answer point.** `δ*_C = 1/2 − 8193/2^{20}` at BLS12-381 (`M.answer_point_corrected`). In rungs, the attack is at
  `8192` and safety is claimed at `8193`. Units: `C_1 = C(127,62) = 2^{123.13}`, budget `B = 2^{126.857} = 13.28·C_1`.
- **The attack half is closed at BLS12-381.** (★′)'s exact enumeration finished on 2026-09-24 and was banked on 2026-10-18.
  The record is `Q.star_prime_ternary_lattice`, answered by `M.star_prime_distinctness_at_bls12_381`. BN254 needs its own run.
- **The safety half is one statement, (RB)** (`Q.rb_non_clique_bad_parameters`): at most `2^{126.62}` non-clique bad
  parameters on every line over `F_r`.
  - The clique layer is counted for every line (`M.clique_layer_count`, two independent derivations).
  - (RB) splits into three lemmas:
    - (L1) structure over any field: `Q.rich_lines_conjecture_III`;
    - (L2) Step B in characteristic 0: `Q.fold_loses_nothing_and_step_B`;
    - (L3) the field lemma at r: `Q.accident_budget_conjecture_IV`.
  - Each lemma is proved on sub-classes; none is proved in general.
- **The deployed answer rung is rung three at level 256**, with two minors
  (`K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`). The one-minor rung-two statement is the rung-8192 bracket.
- **The margin is thin.**
  - About 1.74 bits overall (`M.answer_point_margin_pi_pencil`).
  - The bare-evaluation pencil `5.903·C_1` (`M.answer_point_margin_bare_evaluation`) would cut it to about 1.17 bits at
    BLS12-381. It would also exceed the BN254 budget, but only once a realising line, distinct certificates and `λ₂` are
    shown (`Q.bn254_rung_8193_attack_candidate`).
  - On the census-bearing linear-type layer the bound is `11.42·C_1 = 2^{126.64}` against `2^{126.857}`
    (`M.census_linear_type_layer_bound`, `M.linear_type_twisted_layer_cap`).

### 00.2 The one live challenge to the answer point — settle it before building on 8193

`Q.mixed_stratum_reopens_the_answer_point`, quarantined both ways (`STATE.json` `open_contradictions`).

- **The challenge.** An ungated draft of 2026-10-05 (`notes/lanes/drafts/DRAFT_mixed_stratum_20261004.md`, harness `o026gb`) sums an
  exact per-skeleton law to `≥ 2^{143.08}/s` bad `γ` on the level-2 structured line at `n' = 128`. That is the same
  `n = 256`, rung-three setting as framework §392, and against the budget it says rung 8193 is unsafe.
- **What it rests on.** The bound holds only if four things do: pin sufficiency, per-skeleton distinctness, a sharing bound
  `s < 2^{16}`, and the level transfer `M = 2 → 8192`.
- **What answered it.** No later note does. The closing-proof assembly of 2026-10-18 does not mention it.
- **The cheapest decisive check** is named in the draft: sample pin-admissible configurations at `n = 256`, confirm each is a
  certificate, and count collisions. Then decide whether the §392/§394 fold telescope covers this line.

### 00.3 The frontier, ranked (synthesis pass S1; LOG.md batch 109)

1. **The mixed-stratum challenge** above.
2. **(RB) at layer 2 at r.** Next: the seven-lines-in-a-plane finite check and the ideal-type quadratic nets (about `0.59·C_1`),
   then layers `≥ 3`.
3. **(SR), the square-root lemma** (`Q.sr_square_root_lemma`). Next: the second minor's accidents on the exact virtual-pairing
   family at level 256 (about `2^{243}` sets; needs `c ≤ 4.4`), and the conductor-64/128 models, which have not been run.
4. **(H) via (C12)** (`Q.no_resonance_at_the_horizon_H`, `Q.collision_statement_C12`): off-diagonal collisions of the window
   minor at r within 12× of random. The energy route is alive in its head form (`M.offdiagonal_energy_bound`); §52.1's "dead"
   is superseded.
5. **(L1) from twisted certificates**, and **(L2) with the chord lemma** (`Q.chord_lemma`). Next for the chord lemma: the
   Newton-polygon count of chords for tangent and degenerate pencils (framework §399, "not yet carried out").
6. **Rigidity: a rank-one window implies a comb** (`Q.rigidity_rank_one_window_implies_comb`). Next: write the induction on
   patterns and report the `t = 126` coset table.
7. **BN254.** Its own (★′) run (about 4 days, same code), and the realising carrier line for the attack pencil.
8. **TIV at r** (`Q.tiv`). It is settled on average by the strong linear theorem (`M.strong_linear_theorem`: zero odd-moment
   accidents at all but `2^{−24.7}` of admissible primes) and undecided at r. Next: the `2^{84}`-node enumeration with the
   Hölder cut and a BKZ-60 basis.
9. **(Core₂)**, the reflection core. It is proved on five infinite classes
   (`K.cyclotomic.core2_is_proved_on_five_infinite_classes`). The residue is one statement with three faces
   (`K.cyclotomic.refl4_residue_is_one_statement_with_three_faces`) and the missing theorem is `Q.deep_face_forms_nonvanish`.
   Next: `F_∞` at three admissible points.
10. **A uniform excess bound `αn + c`** (`Q.refl_depth_bound`, `Q.seed_excess_bound`, `Q.lucas_order_radii_bound`).
    Four constant bounds are already refuted (`M.excess_at_most_one_carry_over_the_floor` and its successors), so do not
    propose a fifth.

### 00.4 New things not to repeat (each is a banked tombstone or quarantine entry)

- **A constant excess bound** of any form. It has been refuted four times: one carry, `n + c`, the content bound, and
  `2n − 16`.
- **`u ≤ n + 4` uniformly** (`M.lift_part_order_bound`). It was refuted inside this backfill, at N ≥ 11.
- **Amplitude, Weyl-maximum or Fourier methods at the horizon**
  (`K.cyclotomic.amplitude_methods_cannot_reach_the_horizon`). A proof must be about signs or counts.
  - Fold-clock §26.3's "Dirichlet frequency lemma" is **false as stated** (quarantined: `|H| = 1, p = 3`), so do not cite
    it as the reason.
- **Frobenius lifts / Buium `δ₂` on `Z₂[ζ_{2^K}]`.** No such lift exists.
- **Metric/SDP, rung-complex UCT, sign-layer anti-concentration, moment methods beyond the square root, subfamily censuses.**
- **"Goldilocks is lattice-generic at every 2-power level"**: `λ₁ = √7` at level 128 (framework §353).

### 00.5 Names that mean two things (check before you cite)

- *half-turn* (`K.method.two_results_are_called_half_turn`).
- *window theorem* (three results) and *Theorem A* (four results).
- *excess*: a 2-adic depth over the floor, not `O.Exc`.
- *seed*: `O.refl_seed` versus `O.octave_class`.
- *crystal prime*: `O.crystal_prime`, not `O.crystal`.
- *the trace of the certificate*: the relative Kummer trace is an iff; the absolute trace is sufficient only.
- *the merge rule*: `M.antipodal_merge_rule`, not the ultrametric merge.

---

## 0. Read this before you start, or you will lose a week

Five things this programme has done to itself repeatedly. They are not hypothetical — each
one is a banked node with a date.

1. **Do not bank about a subject before reading its dossier.** The corpus's signature error is
   two names for one object. Caught so far: three objects called *the weight floor*
   (`K.lattice.three_objects_are_called_the_weight_floor`), three called *norm residue*
   (`K.method.norm_residue_is_a_naming_collision`), two different 16s
   (`K.coding.the_two_sixteens_are_different`), two *kernel windows*, and a node system with
   **seven** independent derivations (`K.coding.the_node_system_has_seven_derivations`). The
   seventh was found by looking, not by luck.

2. **Read the note, never the commit message.** Two commits in this history are titled
   *"r524 retracted"* and their diffs **bank** the R524 construction
   (`K.method.a_commit_said_retracted_while_it_banked`). A corpus mined from subjects would
   have filed the load-bearing half of the two-sidedness argument as refuted.

3. **A retraction is not finished when it is written.** A census figure survived three rounds
   after its basis was retracted, because a later round silently re-imported the retracted
   lemma through a numerical identity (`K.method.a_retraction_that_did_not_propagate`). The
   round that corrected the dirt demand to `N₀ ≤ 6` records *in the same paragraph* that three
   earlier rounds still carry the superseded `2^26.5` (`K.method.the_2_26_5_figure_outlived_its_basis`).

4. **`THE_PROOF.md` and `CHAIN_PAPER.md` are stale by construction.** `CHAIN_PAPER.md` states
   in its own header that it carries **no history — no supersessions, no retractions, no dead
   ends** (`K.method.the_paper_spine_carries_no_history`). `THE_PROOF.md` still carries ten
   references to the retracted `c = H(μ)` (`K.coding.the_proof_md_is_deliberately_stale`).
   Both are the documents the paper is written from. Check any constant you take from them
   against the graph.

5. **"Three independent derivations" is currently unverified.** The answer point is said to be
   forced three independent ways in **three different documents, under nine different names**,
   with no two matched to each other (`K.coding.answer_point_has_a_third_named_triple`,
   `Q.answer_point_independence`). Until the steps are entered, treat it as one argument until
   shown otherwise.

---

## 1. Where the prize actually is

**The whole open problem is the single point `(n, ρ) = (256, 1/2)`**
(`K.coding.problem_collapses_to_one_point`). Everything below `n_clean` is provably clean for
every admissible prime; everything above `n_max` is provably unsafe; the band between them is
**one octave wide**, so it contains exactly one power of two (`M.octave`).

**The attack half is finished** (`K.coding.attack_finished`). It is a three-paragraph
construction: two monomials `f₁ = x^k`, `f₀ = x^{k+m}` — the classical deep holes — with the
numerals as challenges and correlated-agreement failure by a degree count
(`M.monomial_attack`, `M.ca_fails_by_degree_count`, `K.coding.the_attack_is_two_monomials`).
Its only prime-dependent input is numeral distinctness mod `p`.

**The safety half reduces to a dichotomy** (`K.lattice.dichotomy_theorem`): every smooth domain
with an admissible prime either satisfies MCA at the answer point or hands over an explicit
ternary lattice witness. No third outcome.

**The answer point moved on 2026-09-02 — check this before quoting any `δ*`.** O026 §115 shows the
two-term family `x^{k+M} + εx^{n−j}, x^k` attacks rung 8192, so **the safety half at `δ = 0.49609`
is false, by one explicit line**, and the answer point's safety statement moves one bracket to
`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219` (`M.answer_point_corrected`, superseding
`M.answer_point_general`; `K.coding.the_safety_half_was_a_bracket_too_optimistic`). The attack half
is untouched. **Nothing says 8193 is safe** — the bracket moved because an attack reached further,
not because anything was proved safe (`K.coding.8193_is_not_known_safe`), and three-term lines are
unexamined. The corrected rung **coincides with the Minkowski-certified rung**, so the census and
the residue now sit on one bracket line (`K.coding.census_and_residue_land_on_one_bracket`) —
worth explaining.

**The list half is not a second open problem** (`K.coding.the_list_is_not_a_second_open_problem`):
MCA binds at every rate, so `δ*` is set by MCA and the list follows one condition later.
**Note the tension** — [BCHKS25] Thm 1.9 says list-decoding bounds are a *prerequisite* past
Johnson (`K.coding.the_list_half_is_not_optional`). Both are banked. They are compatible, but
a referee will hear them as contradictory, so state both.

**Programme state, honestly**: `K.programme.state` — *"the attack side is finished and
unconditional at every rate; the safety side is reduced to a domain-only characteristic-zero
count and one NP lattice question. Nothing else is open, and the prize is not proved."*

---

## 2. What is closed — do not spend a day rediscovering these

The full list is `corpus/views/NEGATIVE.md`. The ones most likely to look attractive:

| route | verdict | node |
|---|---|---|
| sphere packing / Delsarte LP / SDP | **108.6 bits short**, exhaustively computed; level-1 SDP *is* Delsarte | `K.coding.combinatorial_packing_route_is_dead` |
| any depth / norm / volume / theta bound on the census | **impossible** — the certificate carries zero `𝔮`-depth on every alive pencil | `K.coding.no_depth_bound_can_work`, `M.certificate_is_a_unit` |
| crystallography | exact transfer, terminates **at Johnson** | `K.physics.crystallography_reaches_johnson_and_stops` |
| the moment method | closed **in both forms**, with an exact criterion | `K.coding.moment_method_closed_with_an_exact_criterion` |
| counting agreement sets | provably vacuous **at every rate** | `K.coding.counting_is_vacuous` |
| a single clean invariant | the obstruction has **codimension ≥ 2** — not hard, impossible | `M.single_functional_is_insufficient` |
| prime-counting / Markov over primes | true, and says **nothing about a named prime** | `K.coding.T4_holds_for_almost_every_prime` |
| Ring-SIS hardness | **wrong tool** — the regime is inverted; you need existence, not hardness | `K.lattice.the_sis_regime_is_inverted` |
| the digit ladder, on the `j ≡ 1 mod 4` converse | cannot finish; the finish is characteristic-zero rigidity | `K.coding.the_digit_ladder_cannot_finish` |
| buying cleanness back with radius | **not exchangeable currencies** near capacity | `M.rung_value` |

**The archimedean place is exhausted, not weak** (`K.coding.infinity_is_exhausted_not_weak`).
Johnson and Elias–Bassalygo extract everything `∞` contains. Only `𝔮` remains.

---

## 3. The live frontier, in the order I would attack it

Full list in `corpus/views/FRONTIER.md` (20 open questions).

**The one that is the prize**: `Q.n256_decision` — is `(256, 1/2)` safe?

Under it, two genuinely open inequalities:

- `Q.keystone.K1` — how many cell-sets pass the horizon condition (`Ēⱼ(C) = 0`, equivalently
  `N_r` even for every `r`)?
- `Q.keystone.K2` — a lower bound on `ρ(C) = rank_{F₂}{Φ_C(x^c)}`.

Together they are `Q.keystone`: the safety half, **domain-only and prime-free**. `K1` is
classically **Prouhet rigidity on 2-power domains**, with ties as Prouhet–Tarry–Escott pairs
(`Q.K1_kernel_law`) — that is the literature to read, and it is named.

And the arithmetic residue: `Q.tiv` / `Q.K3_cleanness` — does the prime ideal contain a short
ternary vector? **Two structural obstructions block a general theorem**
(`K.lattice.residue_is_blocked_for_stated_reasons`): the subgroup is `p^{1/32}` where
subgroup Gauss-sum bounds need about `p^{1/4}`, and the ternary cube sits below the lattice's
smoothing scale. **Per instance it stays cheap** — density `0.79 < 0.9408`, so one BKZ run in
dimension 128 per named prime (`K.lattice.per_instance_stays_cheap`, `M.instance_density`).

> If you want the highest-leverage single move: **`Q.which_floor_assumption_failed`**. The base
> constant was bracketed `c ∈ [0.82, H]` with the floor *"proved-modulo"*, and the exact value
> is `log₂3/2 = 0.79248` — **below its own floor**. Nothing says which hypothesis failed, and
> anything else resting on it is currently unaudited (`K.coding.the_base_constant_broke_its_own_floor`).

---

## 4. Two counter-intuitive facts worth holding

**More soundness is *easier*.** Demanding more security shrinks the allowance, shrinks `n_max`,
and pushes the whole capacity regime below `n_clean` where cleanness is unconditional. At
`E ≳ 191` bits over a 255-bit field the question is decided for every domain size with **no
arithmetic input**. Weakening `ε*` is what *creates* the open problem
(`K.coding.more_soundness_is_easier`).

**The Merkle intuition inverts, and the reason is the quantifier.** A Merkle adversary wants one
root with two openings; a proximity adversary must **cover** a `γ` drawn after they commit. So
their resource is image size, and every collision is *wasted adversarial work*
(`K.coding.the_merkle_intuition_inverts`). The certificate map **expands** — ≈2^124
configurations into a field of 2^255 — so nothing forces a single collision
(`K.coding.the_certificate_map_expands`). The identity the safety half rests on is
`|Bad| = |ℱ| / ⟨fibre⟩`, **exactly** (`M.census_identity`) — and dropping the fibre to 1 is the
step that made the conditional answer theorem true and vacuous
(`K.coding.a_true_bound_that_is_vacuous_where_it_is_needed`).

---

## 5. Where you stand relative to the literature

68 literature nodes; start at `corpus/views/LITERATURE.md`.

- **[YZ26] is the paper to position against methodologically.** It is the only published proof
  of proximity gaps *without list decoding as the engine*, and its machinery is the same shape
  as the safety half — syndromes, a low-weight witness matrix, a rank-reduction argument
  (`K.coding.yz26_is_the_same_shape_as_the_safety_half`). It also states, from a third party,
  **why** the structured case must count exactly rather than union-bound
  (`K.coding.the_structured_case_must_count_exactly`). But nothing in it reaches a smooth
  domain — it is a precedent, not a transferable theorem
  (`K.coding.yz26_is_a_precedent_not_a_theorem`).
- **The question is asked in print three times**, in 2020, 2025 and 2026
  (`K.coding.three_statements_of_one_open_problem`) — [BCIKS20] Rem 5.1 and [Hab25] fn 2 from the
  algebraic side, [YZ26] §1 from the probabilistic side.
  Framing the contribution as *the structured answer to [YZ26]'s question* is precise and
  legible to this audience.
- **Three published closed forms compete with §9's deficit** and none is in `THE_PROOF.md`
  (`K.coding.three_published_deficits_compete_with_s9`). Address them head-on.
- **The Elias ceiling is set by the base field, not the extension**
  (`K.coding.elias_ceiling_is_set_by_the_base_field`) — a first-order scope decision, not a detail.
- **StarkWare's own whitepaper conjectures prime fields may be different**, naming the absence
  of non-trivial additive subgroups as the mechanism
  (`K.coding.stwo_conjectures_prime_fields_are_different`). Same direction, *different*
  mechanism, and it is a **safety** conjecture — do not present it as endorsing a construction.

---

## 6. Method rules this programme paid for

- **Two places.** Route sums, averages, residues and products to the complex place; route
  rigidity, ties and classification to the `𝔮`-adic place. *Never sum where the metric is an
  antichain; never classify where the metric cancels.* (`K.method.two_places`)
- **Identities never estimates; prove at the edge and telescope; falsify eagerly.**
  (`K.method.the_rules_that_worked`) Every dead end in the R470–516 session became the next
  round's mechanism.
- **`[P as marked]` is not `[P written]`.** This programme has retracted seven confident claims
  precisely at the *"surely the assembly is routine"* stage
  (`K.coding.p_as_marked_is_not_p_written`).
- **Enumerate kernels, never sample bases** for universal claims — a basis-sampling artefact
  produced a false avoidance law (`K.coding.enumerate_kernels_never_sample_bases`).
- **Consult the coverage table before family work** — a law was promoted without a probe and
  refuted two rounds later, and the falsifier had been sitting in the table all along
  (`K.coding.consult_the_coverage_table_first`).

---

## 7. What has consistently worked — measured, not remembered

Across the 783 formulas and claims that carry a standing (735 live, 48 closed), the survival rate
of a result depends almost entirely on **how it was justified**:

| justification | nodes | died | rate |
|---|---|---|---|
| `[P]` — a proof | 181 | **1** (a supersession, not a refutation) | **0.6%** |
| machine-checked / Lean | 17 | 0 | **0%** |
| `THM` | 105 | 1 | 1.0% |
| `PROVED` | 440 | 10 | 2.3% |
| `MEASURED` | 70 | 6 | 8.6% |
| *"measured"* in `verified_how` | 50 | 9 | 18% |
| ***"exhaustive"*** in `verified_how` | 26 | **6** | **23%** |
| `CONJ` | 10 | 9 | 90% |

Base death rate is 6.1%. **Exhaustive computation is the least reliable evidence in this
programme — four times the base rate, and worse than ordinary measurement.**

**Why, and it is the same story every time: the counterexample lives one scale above the sweep.**

- `M.three_adic_unit_law` — exhaustively true to `h = 32`, **all 20,645,233,664 phase words**.
  Refuted at `h = 64`.
- `M.teichmuller_avoidance` — exhaustive `h ≤ 16`, 0 of 390,592. Refuted by explicit counterexample.
- `M.dichotomy_conjecture` — exhaustive agreement at `8 → 16`; 61 counterexamples at `16 → 32`.
  **One octave short.**
- `M.containment_law` — 12,288/12,288 measured; 1,024 counterexamples **on the stratum the
  measurement did not cover**.
- `M.L1_law` — exhaustive at `h = 16` over 10.7M pairs. Refuted.

Twenty billion confirmations bought nothing at the next octave. And this is not bad luck: it is
predicted by `K.lattice.poisson_calibration_fences_the_evidence` — with `3^L` vectors and norms in
`[1, L^{L/2}]`, the estimate is asymptotically right and **locally meaningless**, so *every*
toy-scale measurement of the dirty side sits in the failing regime. Two further measurement rules
were paid for in blood: `K.coding.enumerate_kernels_never_sample_bases` (a basis-sampling artefact
produced a false law and killed three results with it) and
`K.coding.consult_the_coverage_table_first`.

**What survived instead is short.** The recurring shape of a durable result here is a
**one- to five-line identity that converts a search into a classification, or an inequality into
an equality**. Twenty-six LIVE `PROVED`/`THM` nodes describe themselves that way, and they are
disproportionately the load-bearing ones:

- **valuation / the antichain** — `M.address_ultrametric`: `v(1 + y^d) = 2^{v₂(d)}`
- **Frobenius mod 2** — `M.frobenius_phase_descent`: `e_j(U²) = e_j(U)² mod 2`
- **duality / reciprocity** — `M.reciprocity`: `e_{m−j}(T) = e_m(T)·conj(e_j(T))`, so `ℱ_j = ℱ_{m−j}`
  **as sets**. One line, every `j`, and it halves the open case list for free.
- **a rank dichotomy** — `M.bridge_census_is_error`: `rank M(S) = 0 ⟺` correlated agreement,
  `= 1 ⟺` exactly one bad challenge. Two lines of rank algebra, no smoothness, every pair.
- **a degree count** — `M.ca_fails_by_degree_count`: the whole failure clause of the attack, in one
  line, carrying no arithmetic hypothesis at all.
- **a pigeonhole** — `K.coding.eps_ca_is_the_pigeonhole`
- **a reformulation that is free** — `M.lit.correlated_agreement_is_row_weight` (proved in two
  lines), `M.lit.syndrome_ball` (exact, one line)

**The single sharpest lesson is an equality-versus-inequality one.** `M.census_identity` says
`|Bad| = |ℱ| / ⟨fibre⟩`, **exactly**. `M.bad_le_family` is the *same content* with the fibre dropped
to 1 — and it is REFUTED, true but vacuous at deployed scale
(`K.coding.a_true_bound_that_is_vacuous_where_it_is_needed`). Dropping a factor to get an
inequality is what emptied the theorem.

**The programme's own four rules** (`K.method.the_rules_that_worked`), which the measurement
above independently confirms: *identities never estimates; prove at the edge and telescope; when
something looks ugly the elementary explanation exists at the horizon; falsify eagerly.*

**Two cheap filters to apply before spending a round.**
`K.coding.identities_pin_but_never_refute` — a derivation that only re-expresses the equation can
never close it, so a long chain of correct restatements is not progress.
`K.method.discipline` — below Johnson distance beats counting, at capacity **only identities do**;
a claim about a digit must be proved digitally, not by shape; in an ultrametric only differences
inform, so subtract and look for a tie.

**And when a duplicate is worth keeping**: `K.coding.re_derivation_is_the_cross_validation` — core
objects were derived four to six times in different vocabularies, and *where two derivations
disagreed, a bug was found*. Independent re-derivation is this programme's main error-detection
mechanism, not redundancy to prune. (But see trap 1: a duplicate reached by *reading* the first
derivation is not independent, and the corpus has seven of those.)

*Caveat on this section: it measures **durability**, not progress. 11% of the surviving
`PROVED`/`THM` nodes are route-closures rather than advances. Short identities are what lasts;
they are not by themselves what proves the prize.*

---

## 8. Using the corpus

```
python3 corpus/build.py --dossier <id>     # everything about one subject, plus what is UNREAD
python3 corpus/build.py --lint --anchors   # must be 0 problems before you commit
python3 corpus/batch.py read <sha>         # the NOTE a commit added -- never the message
python3 corpus/batch.py anchor <sha> <file> <text>
```

Views: `FRONTIER.md` (open) · `NEGATIVE.md` (closed, with reasons) · `MATH.md` (all formulas) ·
`DOSSIERS.md` (per subject) · `LITERATURE.md` · `QUARANTINE.md` (3 items awaiting adjudication).

**Two standing caveats on the corpus itself.** Coverage is *citation*, not traversal: every
commit was walked, but 2026-07 is only 1.6% cited, so absence of a result from that era is
**UNSEARCHED, not absent**. And 117 nodes still carry `read_depth: COMMIT` — mined from commit
messages, content unverified against the note. The linter names both every run. Trust the
notice, not the silence.

**The prize is not proved.**
