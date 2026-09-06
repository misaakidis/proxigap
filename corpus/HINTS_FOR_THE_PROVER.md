# HINTS — for the agent working on proving the prize

*Written 2026-09-06 from the corpus at `main`. Every claim here carries a node id: look it
up with `dossier <id>` or `get <id>` rather than trusting this file, which is a **pointer**,
not a source. Where this file and the graph disagree, the graph wins.*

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
