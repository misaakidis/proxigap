# STATUS — CHAIN.md item ↦ Lean

*2026-08-20.  `notes/LEAN_HANDOFF_20260820.md`: the machine-checked frontier,
item by item, against `CHAIN.md` (repo root, the source of truth).  Revision (b),
same day — the session's new work under `TerminalLean/Chain/` is folded in; the
rows it changed are marked **[new]**.*

*Revision (c), 2026-08-25 — `notes/LEAN_POLYPHASE_20260825.md`.  Eight modules
added — `Chain/Polyphase`, `Chain/Symmetry`, `Chain/WidthOne`, `Chain/Stratum`,
`Chain/SquareStratum`, `Chain/Lucas`, `Chain/ClosedForm`, `Chain/Moments` —
plus new rows in `Chain/PartA` (A12) and `Chain/Census` (the graded
composition), formalizing the items
`CHAIN_PAPER.md` (the paper's final numbering) leans on at its live frontier:
the **Pell identity** and the **polyphase determinant** (paper 49a/49c/56 =
CHAIN B61), **parity separation** (paper 49b/67a = B62), **non-degeneracy at
every `|U| ≥ 2`** (paper 48b″ = B81's coprimality half), the cell-closed horn of
the **parity dichotomy** (paper 31), the **width-1 renormalization's certificate
half and its fibre** (paper 67a `t = 1` = CHAIN B63), the **carry convolution**
that carries every stratum at once (paper 49 = B62) with item **68**'s two
forms written as theorems, the **square stratum**'s total collapse at the first
odd rung (paper 48b‴/48b″ = B81's determinant), **grain**, **reciprocity**
and **rigidity of solutions** (paper 27, 28, 53 = B7, B8, B25′), the
**Lucas step** (paper 23/24) that says *which* pencils B10 kills, the **closed
form** (paper 22 = B9), and A12's answer point **parametrically**.  Rows changed by
that revision are marked **[c]**.*

**Build.** `lake build` in this directory: **0 sorries, 0 warnings, 3037 jobs,
clean.**  No `native_decide` and no `sorry` anywhere; every theorem cited below
was checked with `#print axioms` and depends only on
`propext, Classical.choice, Quot.sound`.
The parent repo's historical `Proxigap/` library (60+ modules) carries **116
`sorry`s** and is *not* a trust anchor; it is cited below only where a module
plainly shadows a CHAIN item, and every such citation is marked `[Proxigap,
unaudited]`.

**Legend.**

| tag | meaning |
|---|---|
| **P** | proved here, parametrically (any code / any domain, as the item is scoped) |
| **P·i** | proved here, but only at the **instance** `(n,κ,a) = (256,128,·)` — the parametric statement is absent |
| **S** | *stated* as a named `Prop` (the library's convention for open items — never `sorry`) |
| **—** | absent |

**Convention note.** This library states open items as named `Prop` definitions
(`T1`…`T5`, `Separation`, …) rather than as `theorem … := sorry`, so the build
stays sorry-free and `#print axioms` remains meaningful on everything proved.
New CHAIN targets follow the same rule.

---

## The audit, in four lines

*CHAIN's own criteria, applied to the Lean.*

**Correct.**  0 sorries, 0 warnings, no `native_decide`; every theorem
`#print axioms`-clean.  Beyond the kernel, each statement was checked against
independent computation: **A9 and B6** against brute-force Reed–Solomon
agreement at five `(p, n, κ, a)` settings covering rungs 1, 2, 3 and two primes
(~22 000 `(S, j, γ)` cases, 0 mismatches, and the witness counts match CHAIN's
readings — at rung 1 exactly one `γ` per set, at rung 2 only 22 of 5950);
**B25, B33, blockTwo** on 900 random configurations over `ℤ`; **B10** against
the char-0 criterion B12 at `n = 16`, `m = 10`, where the families at
`j = 2, 8` are empty on the nose and those at `j = 1, 3, 5` are not.
Two defects found by self-review and fixed: A16's hypothesis excluded the
prize's own threshold, and A15 was compared against the wrong side of the
allowance.

**Scope is load-bearing, and it holds.**  `digital_theorem` is stated over a
ring with an `𝔽₂`-point, never over the code's field — and that is not
pedantry: over `𝔽₉₇` (`n = 16`, `m = 10`) the families at `j = 2, 8` have **32**
members each while characteristic zero has none.  Stating B10 over `𝔽_p` would
have been *false*.  Those 32 are CHAIN's accidents, and `97` is below C4's
weight floor `(n/4)^{n/4} = 256`, so they are expected.

**Sufficient — the pieces compose.**  `Chain/Census.antipodal_is_witness`
chains A9 → B6 → B15 into one theorem over the field: *every cell-closed
configuration is a witness at every odd `j`, certifying `(−1)^j e_{j+1}(T)`*.
They do **not** compose across characteristic: B6 lives over `𝔽_p`, B10 over a
ring with an `𝔽₂`-point, and nothing joins them but C1's reduction principle and
C2's cleanness, neither formalized.  That is not a gap in the Lean — it is
CHAIN **A18** ("the division of labour is forced") appearing as a type error.
What is here is *not* sufficient for anything CHAIN calls a theorem: Theorem A
holds only at the instance (pre-existing `Obligations.t1`), Theorem B needs
K1 + K3.

**Necessary — what is redundant, and it is labelled.**  `ceiling_collapse` is
strictly weaker than the pre-existing `Obligations.choose_lt_card`;
`ceiling_census` is weaker than its own `census_upper`.  Both are kept as C9's
*nominal* forms and say so.  `binomial_line_witness` carries `hn : |𝒟| = n`,
which `hcyc` already implies — harmless, since it does not weaken the theorem.
One genuinely unused lemma: `Chain/Esymm.esymmOn_insert` (Pascal), kept because
it is the tool B35's missing half needs.  `rung_family_empty` used the `a − 1`
convention where `Chain/BinomialLine` uses `b`; realigned so the two statements
are literal negations of each other.

**Non-vacuous — the revision (c) witnesses.**  `Chain/Polyphase` exhibits a
pair-free carry word over `ℚ` (`{1,2}`, so `polyphase_not_proportional`'s
hypotheses are satisfiable) and `Chain/SquareStratum` exhibits a *solution* of
the rung's condition — the sibling `(3,6,−2)` over `ℚ`, pair-free with
`e₂ = 0` — on which the collapse theorem concludes a **nonzero** certificate.
The `𝔽₉₇` search behind the second (30 genuine solutions, all matching) is in
the round note.  The older caveat still stands:

**Non-vacuous, with one standing caveat.**  Every composed hypothesis set is
satisfiable and was exhibited: at `(17, 8, κ=2)` there are 12 cell-closed-and-odd
`(S, j)` pairs and all 12 fire; `blockTwo`'s congruence is non-trivial in
110 of 300 random cases (it is not silently asserting `4 ∣ 0`).  **The caveat:**
`pigeonhole_exceedsAllowance` and `census_within_allowance` are universally
quantified over `PrizeField`, and this library still does **not** prove one
exists — `Instance.PrizeFieldInhabited` is an open `Prop` (a 255-bit prime needs
a Pocklington certificate).  Every `P : PrizeField` statement in the library,
old and new, is conditional on that.

---

## THE_PROOF.md ↦ Lean *(revision (d), 2026-08-25)*

*The campaign's proof core is now `THE_PROOF.md` (assembled R517, audited
R522–R527), whose §11 ledger asks for "**Lean (~8 elementary lemmas)**".  The
map is `notes/LEAN_THE_PROOF_20260825.md`; the rows below are the ones this
library discharges.*

| THE_PROOF | statement | Lean |
|---|---|---|
| §3 | the chart (`e_j ≡ C(m,j)`), and *which* `j` survive | `Chain/Digital.digital_congruence`; `Chain/Lucas` |
| §3 | the antichain — `Res = ±∏(u_i+u_j) ≠ 0`, root-by-root | `Chain/Polyphase.two_mul_oddHalf_eval`, `oddHalf_eval_ne_zero` |
| §4 | a lie is a gapped locator, `cert = ±e_a` | `Chain/Locator` + `Chain/BinomialLine` (monomial pair) |
| **§5** | **the fold preserves the gap** — full row rank, in two lines | `Chain/Transfer.no_row_dependency`, `polyphase_no_row_dependency` |
| §5 | the Pell coupling `A² − yB² = ±V_Ū` | `Chain/Polyphase.pell_gen` |
| **§6** | **pin or pay**: pinned ⟹ the rung does not grow (halves at `u = 0`); the free branch's rate-two payment **is** the carry | `Chain/Slack.pinned_rung_le`, `pinned_rung_zero_carry`, `free_payment_eq_carry`, `free_slack_eq` |
| **§7** | **the slack law** `σ′ = σ/2 − u`, and **termination** after `⌈log₂σ₀⌉` folds | `Chain/Slack.slack_renormalization`, `two_mul_slack_le`, `slack_terminates` |
| **§7** | **corner**: `V = X^a + c`, hence a `μ_a`-coset | `Chain/Corner.locator_corner`, `corner_coset` |
| **§7** | **overshoot ⟹ empty** | `Chain/Corner.overshoot_empty` |
| **§8** | **row law** (runs of length exactly `2^{v₂(m)}`) and **window law** (`2^{⌈log₂a⌉} ∣ m`) | `Chain/Gate.run_law`, `window_law` |
| **§8** | **sign law** (even mass ⟹ live index odd) and **corner-carry law** (a corner is carry-free iff `a = 2^k`) | `Chain/Gate.sign_law`, `corner_carry_free` |
| **§1 scope** | `δ^*` is **above the Johnson bound** at `ρ = ½, ¼, ⅛`, and the attack band has relative width `< 4·10^{−3}` | `Chain/Scope.above_johnson_half/_quarter/_eighth`, `attack_band_width` — checked against `Real.sqrt`, no decimals |
| §9 | `δ^* = 1 − ρ − a^*/n` is the grid point at threshold `κ + a^*` | `Chain/PartA.gridThreshold_answer_point` |
| §9 ∘ §8 | the answer rung is a **bracket entry**: `⌈log₂a^*⌉ = s`, so its window demands `2^s ∣ m` | `Chain/Gate.clog_bracket_entry`, `answer_rung_window` |
| §2¾ ∘ §7 | **the corner theorem, live**: a corner witness's support is a `μ_a`-coset, certificate `±∏T` | `Chain/Corner.corner_witness_coset`, `corner_cert_eq_prod` |
| **§2¾** | **the bridge `Bad(L) = image(S ↦ γ_S)`, for every line** | `Chain/Bridge.mcaBadSet_eq_image` (set equality) and `mcaBadCount_eq_ncard_image` (the count), with `set_trichotomy` and `existsUnique_cert`.  Any submodule — no smoothness, no domain, no prime.  *Not* formalized: THE_PROOF's GRS-dual packaging of the same content (`Chain/Locator`'s A9 is the locator-coordinate version) |
| §2¾ + (2026-10-24) | **one witness size suffices**: for `RS v k` with injective `v` and threshold `s ≥ k + 1`, a witness larger than `s` contains a witness one point smaller naming the same challenge; hence `Bad(L) = cert '' {S witness, |S| = s}` — no sum over agreement sizes (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §6 Lemma 3) | `Chain/Shrink.agreesOn_of_forall_erase`, `witnessSet_shrink`, `exists_witness_card_eq`, `mcaBadSet_eq_image_card_eq`; axioms `propext`, `Classical.choice`, `Quot.sound` |

**The named Lean ask is now discharged.**  THE_PROOF §11's "~8 elementary
lemmas" are all here: §2¾ (for every pair), §5, §6, §7 (slack law, termination,
corner, overshoot), §8 (row, window, sign, corner-carry), plus §1's scope claim
and §9's grid dictionary.  What is *not* formalized, and is marked as such
throughout: THE_PROOF's GRS-dual **packaging** of §2¾ (the library uses locator
coordinates), the **census itself** (§9's `β_free(N) = H(μ)N − Θ(log N)`, which
is mathematics, not bookkeeping), and everything in §11's open list — ★ at the
named prime, the `ρ = ½` edge, the safety half's extremality/uniform bound, and
the list-decoding half.

**A hypothesis the prose omits, found by formalizing:** §7's corner statement is
false at `a = 0` (`V_∅ = 1`), so `Chain/Corner` carries `0 < a` explicitly.

---

## Revision (c)'s own audit, in five lines

*CHAIN's criteria, applied to the eight modules added on 2026-08-25, plus the
new rows in `Chain/PartA` (A12) and `Chain/Census` (the graded composition).*

**Correct.**  `lake build`: 3031 jobs, 0 sorries, 0 warnings, no `native_decide`.
The axiom check is now **exhaustive, not sampled**: all **279** public theorems
in the library were `#print axioms`-ed in one pass — 256 report exactly
`propext, Classical.choice, Quot.sound` and the remaining 23 report a strict
*subset* (`[propext, Quot.sound]`, `[propext]`, or none).  Nothing anywhere
depends on `sorryAx` or on `native_decide`.  Every identity was checked against
independent brute-force computation before or after being proved: the Pell
identity 2000/2000 and parity separation 300/300 over `ℚ`; non-degeneracy 0 of
2002 pair-free configurations against **126 of 1401** that contain an antipodal
or repeated pair (so the hypothesis is load-bearing, not decorative); grain
1000/1000, reciprocity 1740/1740, movability 2000/2000; the width-1 certificate
520/520; the carry convolution and each of item 68's two forms 397/397; the
`|U| = 3` expansions and the pairwise-sum determinant 388/388; the square-stratum
conclusion on **30/30 genuine solutions** over `𝔽₉₇`; the Lucas criterion on
all `(m,j)` with `m < 200` (20100/20100) and all `m = 2^r − 2`, `r ≤ 11`
(4083/4083); B9's closed form 3000/3000; and A12's grid dictionary on all
`(n,s)` with `n < 300` (45149/45149).

**Cohesive.**  The modules are one object seen from several sides, and the
identifications are *theorems*: `Chain/Census.binomial_line_graded` composes B6
with the convolution, so the paper's frontier forms are statements about the
code's **own bad challenges** over its own field (brute-forced end to end at
`(p,n,κ) = (97,16,4)`: 1185/1185 cases, 52 of them genuine witnesses, the
predicted certificate matching the unique bad `γ` every time); `Chain/Stratum`'s coefficient vectors are proved
to **be** `Chain/Polyphase`'s `ν` and `η` (`esymmOn_carry_odd_nu`,
`esymmOn_carry_succ_eta`); the convolution reproduces
`Chain/WidthOne.certificate_widthOne` independently (an `example` in
`Chain/Stratum`); `Chain/Lucas` composes with `Chain/Digital` to **derive** the
odd-index restriction the rest of Part B had assumed.

**Necessary.**  No duplicate declaration names library-wide (364 declarations,
83 of them new).  Where a statement was provable twice, the second proof is an
`example`, not a theorem: `Chain/Stratum` re-derives `Chain/WidthOne`'s
certificate from the convolution, and `Chain/ClosedForm` re-derives
`Chain/Digital`'s congruence from B9 — both as cross-checks that add no name.  Two redundancies were found by this audit and removed:
`esymmOn_eq_zero_of_card_lt` was proved twice (it now lives in `Chain/Esymm`
with `esymmOn_one_eq_sum`), and `Chain/Stratum`'s `ν`/`η` identification was a
docstring claim until it became a theorem.  One knowing wrapper is kept:
`Chain/Polyphase.evenHalf_expand` is mathlib's `contract_expand`, kept because
the cell-closed horn reads through it.

**Sufficient — for the statements, not the census.**  What these modules give is
the *algebra* of the strata: the convolution, its band, its two ends, the
determinant that makes width-1 collapse and width-3 collapse, and the criterion
that says which pencils exist at all.  What they do **not** give, and must not be
read as giving: B81's resultant at general `t`, the general square stratum
`t = a−2`, the classification behind `E_o ∝ E_e`, and every *count* (`Ξ₁`, the
census, the fibre sizes) — those remain `[O]` or **S**.  The chain's open
question is now a statement about named Lean objects; it is not closer to being
answered.

**Non-vacuous.**  Three witnesses are exhibited in-library: a pair-free carry
word `{1,2}` over `ℚ` (`Chain/Polyphase`); a genuine solution of the rung's
condition, the sibling `(3,6,−2)` over `ℚ`, on which the collapse theorem
concludes a nonzero certificate (`Chain/SquareStratum`); and two configurations
over `𝔽₉₇` differing in one antipode that carry the **same** certificate
(`Chain/WidthOne`) — the collision the census lives on, in the kernel.

---

## Part A — the reduction

| id | item | status | Lean |
|---|---|---|---|
| A1 | the grid | **P** | `Basic.gridThreshold`, `gridThreshold_le_iff`, `relDist_le_iff`; `List.listAt_gridThreshold`; `MCA.mcaBadSetFrac_eq`; `Filtration.certifiedSetFrac_eq` — the *dictionary* (every `δ` in a grid cell gives the same object) is proved for all three primitives; the words "right-continuous step function" are not themselves a Lean statement |
| A2 | capacity is an integer | **P** (per line) **[new]** | `Chain/PartA.exists_least_safe_threshold` — abstract, for *any* `ℕ`-valued count that is safe somewhere — and `exists_capacity_threshold`, its instance for `mcaBadCount` on **one line**.  The code-level `ε_mca(𝒞,δ) = max over lines` is not defined in this library, so the code-level `δ*` is not literally constructed; the abstract lemma applies verbatim once it is |
| A3 | one-sidedness | **P** | `List.listAt_antitone`, `listSizeAt_antitone`; `MCA.mcaBadSet_antitone`, `mcaBadCount_antitone`; `Obligations.exceeds_listSizeAt_of_le`, `exceeds_mcaBadCount_of_le` (the upward propagation of an attack) |
| A4 | existence, `ε_mca(𝒞,0) = 1/\|𝔽\|` | half **P** **[new]** | `Chain/PartA.mcaBadCount_full_le_one`: at `δ = 0` a line has at most one bad challenge, so `ε_mca(𝒞,0) ≤ 1/\|𝔽\|`.  The matching `≥` (an explicit line attaining it) is absent |
| A5 | span | **P** | `Filtration.forall_certified_iff_pairAgreesOn`, `certifiedSet_eq_univ_of_pairAgreesOn`, `agreesOn_combo_of_pairAgreesOn` |
| A6 | subtraction — the only lemma | **P** | `Basic.pairAgreesOn_of_two_combos` (331-A1's engine) |
| A7 | the certificate map / MCA is an image count | **P** | `Basic.badGamma_unique`; `MCA.mcaBadCount_le_ncard_witness` (the count form).  **Finding:** `Bad = im(cert)` needs a *no-correlated-agreement* fence — on a rank-0 set every `γ` is certified, so `cert` is not a function there — and CHAIN's A7 does not state it.  The Lean carries the fence explicitly (`ncard_certifiedSet_le_choose`'s `hno`), and `Chain/Budget.mem_badImage_iff` is unconditional only because the rung-2 binomial line has *no* rank-0 stratum (`coeff_vanish_mul_X_pow_kappa`) |
| A8 | syndrome, and the rung | — | no `R_S` and no MDS uniformity |
| A9 | **the locator dictionary** | **P** **[new]** | `Chain/Locator.locator_dictionary` (degree form) and `locator_dictionary_coeff` (the "top `a` coefficients" form), for RS of any dimension on any finite domain in any field; with `vanish_split` (`Z_𝒟 = V_S·V_T`) and the degree bookkeeping.  The instance shadow `R125.coeff_vanishing_mul_r125Poly_255` is now a special case |
| A10 | rank stratification | partial **P** | `Basic.RankZeroAt`, `RankLeOneAt` (definitions); `MCA.mcaBadSet_eq_empty_of_pairAgrees` (rank 0 deletes the stratum); `Filtration.mcaBadSet_subset_certifiedSet`, `certifiedSet_dichotomy`.  The chain `ε_pg ≤ ε_ca ≤ ε_mca` is not stated as an inequality of three numbers |
| A11 | the geometry of the rung | — | needs A8 |
| A12 | the answer point, 1st derivation | **P** **[c]** | `Chain/PartA.gridThreshold_answer_point`: on a domain of size `n`, the radius `1 − κ/n − a/n` **is** the grid point with threshold `s = κ + a` — CHAIN's `δ* = 1 − ρ − a/n`, parametrically, with `gridThreshold_sub_div` as the general dictionary.  The instance rows (`s = 129, 130` at `δ = 127/256, 126/256`) stay in `Obligations`.  The *geometric* half of A12 — that rung 1 always fires and safety is conceivable only from rung 2 — is B6's `binomial_line_rung_one` |
| A13 | **collapse** | **P** | `Filtration.exists_pairAgreesOn_of_choose_lt`, `certifiedSet_eq_univ_iff`; instance: `Obligations.certified_collapse` with `choose_lt_card` |
| A14 | two counting forms | partial **P** | `Filtration.certifiedSet_dichotomy` is the rank-0 ⊔ rank-1 split; the two-term soundness formula is absent |
| A15 | vacuity I — the pigeonhole | **P** **[new]** | the bound is `Filtration.ncard_certifiedSet_le_choose`; its **vacuity** is `Chain/PartA.pigeonhole_vacuous` (`2¹²⁸ ≤ C(256,130)`) and, in the library's own predicate, `pigeonhole_exceedsAllowance` — the domain-free bound is on the *attack* side of `WithinAllowance` for **every** admissible prime |
| A16 | vacuity II — overlap counting | **P** **[new]** | `Chain/PartA.overlap_counting_vacuous`: for **every** `n ≥ 5` and every `2 ≤ s ≤ n−2`, `s² < n(s−1)` — the Fisher/Johnson double count's hypothesis fails outright, at every rate.  The range is *sharp* (`s = n−1` reverses it) and contains the prize's `s = 130`, `n = 256` (`overlap_counting_vacuous_prize`, now a corollary rather than a separate `decide`) |
| A17 | vacuity III — the second moment | — | (A16 is the operative half; A17's "expected overlap is exactly `s²/n`" is not stated) |
| A18 | vacuity IV — digital blindness | — | |

## Part B — the domain

Part B is now formalized in the *scope CHAIN gives it* — every item below is
proved in an **arbitrary commutative ring**, with no field, no prime and no
domain structure, exactly as Part B's scope box demands.  The domain enters
only through explicit hypotheses (`vanish D = X^n − 1` for B6; a ring hom to
`𝔽₂` for B10; an antipodal involution for B15).

| id | item | status | Lean |
|---|---|---|---|
| B1–B5 | ramification at 2, mod-`𝔮` collapse, lowbit law, fold = Frobenius, Merkle readout | — | B1/B2's *consequence* is the hypothesis of `Chain/Digital.digital_congruence`; the ramification itself is not formalized (and, per the handoff, deliberately not: "avoid formalizing valuations of `ℤ[ζ]`") |
| B6 | **the binomial-line formula** | **P** **[new]** | smoothness enters as the single hypothesis `vanish D = X^n − 1` (i.e. `𝒟 = μ_n`), which the library proves attainable elsewhere (`Instance.mu_eq_nthRoots`, `muCard`) but is not wired to.  `Chain/BinomialLine.binomial_line_witness` (rung `a = b+1`, in full), `binomial_line_rung_one` (the attack: no condition), `binomial_line_rung_two` (the answer point: `e_j(T) = 0`, `cert = (−1)^j e_{j+1}(T)`), `binomial_line_exists_challenge` (= C14: MCA at rung `a` is the list problem at rung `a−1`).  Supporting: `coeff_vanish` (Vieta), `coeff_modByMonic_X_pow_sub_one` (the wrap lemma), `coeff_vanish_mul_X_pow_kappa` (the direction word's syndrome `(0,…,0,1)`) |
| B7 | **grain** (paper 27) | **P** **[c]** | `Chain/Symmetry.esymmOn_smul` (`e_j(ζT) = ζ^j e_j(T)`), `esymmOn_smul_eq_zero_iff` (the family is rotation-invariant — item 51's group action), `esymmOn_smul_of_pow_eq_one` (**the certificate is constant along `{ζ : ζ^d = 1}`**, `d = j+a−1`: item 67's fibre factor `g`).  *Mechanism: equivariance.*  Field-free |
| B8 | **reciprocity** (paper 28) | **P** **[c]** | `Chain/Symmetry.esymmOn_inv`: `e_m(T)·e_j(T^{−1}) = e_{m−j}(T)` for invertible points, by the complementation bijection `W ↦ T∖W`; `esymmOn_inv_eq_zero_iff` is the counting half `\|ℱ_j\| = \|ℱ_{m−j}\|`.  Field-free, as CHAIN's `[P]` half claims; the per-configuration `[P₀]` half (`V(T)` symmetric about `m/2`) is *not* formalized |
| B9 | **the closed form** (paper 22) | **P** **[c]** | `Chain/ClosedForm.esymmOn_shift` — `e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν` in the displacements `φ_c = α_c − 1`, **signless**, in any commutative ring (`gen_shift` is its generating-function half); `esymmOn_sub_choose` isolates the `ν = 0` term, so **B10's congruence is this identity's leading term with the corrections named**.  The file re-derives `Chain/Digital.digital_congruence` from it as a cross-check.  The **Kummer subcube** is now proved too, in `Chain/Lucas` (`odd_choose_row_iff`, `odd_choose_row_iff_land`): the row at `ν` is odd iff `(j−ν) &&& (m−j) = 0`, a mask fixed by `(m,j)` alone |
| B10 (Lucas half) | **which `j` die** (paper 23, 24) | **P** **[c]** | `Chain/Lucas.odd_choose_iff` — `C(m,j)` odd ⟺ every bit of `j` is a bit of `m` (Lucas at `p = 2`, by strong induction on mathlib's `choose_modEq_choose_mod_mul_choose_div_nat`); `odd_choose_two_pow_sub_two` — at the answer point `m = 2^r − 2`, odd ⟺ `j` **even**; `even_family_empty` — composed with B10, **every even pencil is empty at the answer point**, so Part B's standing odd-index hypothesis is *derived*, not assumed; `filter_odd_choose` is "half the families die" as a set equality.  **Kummer at `p = 2`** is here too — `odd_choose_add_iff` (`C(K+B,K)` odd ⟺ `K &&& B = 0`, the carry-free condition, proved by halving) and `odd_choose_row_iff(_land)`, which turns `Chain/ClosedForm`'s rows into paper 22's **subcube**.  Checked against brute force on all `(m,j)` with `m < 200`, all `m = 2^r − 2` with `r ≤ 11`, all `(K,B) < 120²`, and all `(m,j,ν)` with `m < 60` |
| B10 | **the digital theorem** | **P**, *modulo B1* **[new]** | the *existence* of the ring hom `φ : R → 𝔽₂` killing every domain point is a **hypothesis**, not proved: it is B1/B2 (total ramification at 2), which the handoff explicitly puts out of scope.  Given `φ`: `Chain/Digital.digital_congruence` (`φ(e_j(T)) = C(\|T\|,j)` for every `T`) and `digital_theorem` (`C(m,j)` odd ⟹ `ℱ_j = ∅`), plus `rung_family_empty`.  The Lucas description of *which* `j` (`bits(j) ⊆ bits(m)`) is a fact about `C(m,j)` alone and is not formalized |
| B11, B12, B14 | radius, exact criterion, selection rule | — | |
| B13 | **the carry grading** | **P** **[new]** | `Chain/Carry.gen_fullCells` (`E_P(z) = G(z²)`, via `Polynomial.expand`) and `esymmOn_fullCells` (`e_{2i}(P) = (−1)^i e_i(P̄)`, `e_{2i+1}(P) = 0`).  Domain modelled as `K × Bool` — one cell, two antipodal points |
| B15 | **the antipodal stratum, complete** | **P** **[new]** | *both halves.*  **Count**: `Chain/Crystal.card_crystal` — `Ξ₀ = C(h, m/2)` exactly, the constant C7's budget, C9's census row and C10's `n_max` edge all rest on.  **Containment**: `crystal_subset_cellFamily` — every cell-closed configuration lies in every odd family (a parity fact in the cell model, from B13).  **Composed**: `card_crystal_le_cellFamily` — `C(h,m/2) ≤ \|ℱ_j\|`, i.e. *the family census is tight from below*.  Over the field: `Chain/Census.antipodal_is_witness` (cell-closed ⟹ witness).  Also `Chain/Digital.esymmOn_antipodal` (`e_j = (−1)^j e_j` on a cell-closed configuration, by re-indexing the `j`-subsets — a symmetry, not a computation), `two_esymmOn_antipodal_odd`, `esymmOn_antipodal_odd_eq_zero` |
| B16 | the enumerator's two hats | **P** **[new]** | `Chain/Crystal.card_crystal_compl` (the complement bijection on cells, counted through `card_crystal`) and the arithmetic form `Chain/Digital.choose_complement`.  Retires an item the file states twice under two names |
| B17 | **the descent** | **P** **[new]** | `Chain/Carry.descent` (`e_{2i+1}(T) = (α_{u₁}+α_{u₂})·(−1)^i e_i(P̄)`) and `descent_iff` (the `⟺` under B17's non-degeneracy).  The mechanism behind the fold tower and B18's fixed point |
| B18–B19, B21–B24, B26 | fold fixed point, hyperplane, layer stack, ladder, nesting, cell-closed injection | — | B25 is proved (below) |
| B20 | the stratum ratio | **refuted; replacement PROVED** **[new]** | B20 is refuted by the file's own R436 profile (`2^{+2.63}` at `n = 32` against the formula's `2^{−0.50}` — wrong sign, error growing); the mechanism was identified in review (B20 substitutes the crystal for the sub-family, i.e. assumes family-level K2, which R436 killed), and an independent exhaustive `n = 16` run gives `Ξ₀ = 56`, `Ξ₁ = 240`, `\|ℱ₃\| = 392`.  **Its replacement is proved in full**: `Chain/CarryCount.xiOneRecursion` — `Ξ₁ = \|ℱ^{(n/2)}_i\|·C(h−r,2)·4`.  Algebraic half `Chain/Carry.descent_iff` (B17); counting half `Chain/CarryCount` — the unique decomposition `T = P ⊎ U` plus `card_validCarries` (`C(2s,2) − s = 4·C(s,2)`, so the unordered pair and the two signs are counted together and no factor is inserted by hand) |
| B25 | **the balance identity** | **P** **[new]** | `Chain/Esymm.balance`, proved as the **derivative of a product** (`derivative_gen`) — R6's "pin the mechanism: a move" |
| paper 47b–47d (R459–R462) | **the moment form**: condition = first moment, certificate = second | **P** **[c]** | `Chain/Moments`: `esymmOn_erase_of_family` (on the family, deleting a point turns `e_j` into `−α_c e_{j−1}` — Pascal), **`second_moment`** — `(j+1)e_{j+1}(T) = −Σ_c α_c²·e_{j−1}(T∖c)`, so *the certificate is the second moment of a weight vector whose first moment vanishes*, the second row being the **fold** of the first; `first_moment_eq_zero`; and `ladder_two`, CHAIN's `C(j,r)e_j = Σ_{\|S\|=r}α^S e_{j−r}(T∖S)` at `r = 2` in ordered form (B25 applied twice, no division).  **47d's antipodal annihilation** is here too — `antipodal_annihilation`: on the family, `Σ_{c≠c'} α_cα_{c'}(α_c+α_{c'})e_{j−2}((T∖c)∖c') = −2(j²−1)·cert`, whose weight is the **pairwise sum**, zero exactly on antipodal pairs (`antipodal_term_eq_zero`), so *the cells contribute nothing to the certificate*.  **The ladder at every `r`** is here too: `deletionSum` (peel a point, weight it, recurse) and `deletionSum_eq` — `deletionSum α T i r = (i+r).descFactorial r · e_{i+r}(T)`, which is CHAIN's `C(j,r)e_j = Σ_{\|S\|=r}α^S e_{j−r}(T∖S)` with the `r!` that counts orderings kept explicit (division-free, so it holds in any ring); `balance` is `r = 1` and `ladder_two` the `r = 2` shape, cross-checked in-file |
| B25′ | **rigidity of solutions** (paper 53) | **P** **[c]** | `Chain/Symmetry.esymmOn_update` (`e_{i+1}` is **affine in one point's value**) and `movable_iff`: a point is movable *anywhere* iff deleting it kills two consecutive invariants, `movable_descends` being the index-and-size drop.  Any commutative ring.  The counting corollary ("at most `j−1` movable points") is not stated |
| B27–B32 | shell rigidity, tie telescoping, master object, banded families, width law, parity dichotomy | one horn **P** **[c]** | B31/paper 31's *cell-closed* horn is `Chain/Polyphase.oddHalf_gen_fullCells` — on the antipodal stratum the odd half of `D_T` is **identically zero**, so only the parity-`(j mod 2)` half of a band acts; the other horn (the stratum cut one level down) is the width law, absent.  B27–B30, B32 absent |
| B33 | **the move expansion** | **P** **[new]** | `Chain/Esymm.gen_flip` (generating-function form) and `esymmOn_flip` (CHAIN's own statement).  Its truncations: `blockOne` (the sign-blind horizon, mod 2) and `blockTwo` (mod 4) |
| B34 | **the Block-2 generator** | **P** **[new]** | `Chain/Esymm.blockGen` + `blockTwo`: `Φ_C(α_c) = α_c·e_{j−1}(T̂∖c)` is the single-flip coefficient of B33.  The product and dual/tail forms are not stated; their mechanism (`gen_insert`) is |
| B35 | the universal kernel | half **P** **[new]** | `Chain/Esymm.universal_kernel`: at odd `j` the all-ones sign vector is a symmetry (`e_j(−T) = −e_j(T)`), unconditionally.  The *paired cancellation* (`Σ_{c∈U} Φ_C ≡ j·e_j(T̂) mod 2`) is absent |
| B36–B37 | ultrametric toolkit, `t = 2` | — | |
| B61 | **the polyphase matrix** (paper 56) | **P** **[c]** | `Chain/Polyphase`: the split `p = A(z²) + zB(z²)` (`polyphase_split`), the **Pell identity** `A² − yB² = p(z)p(−z)` (`pell_identity`) and its carry-word form **`D_e(y)² − y·D_o(y)² = ∏_u(1 − α_u²y)`** (`pell_gen` — paper 49c, `[M] 1792/1792` in the file, now `[P]` in any commutative ring), the matrix `M_U = [[A, yB],[B, A]]` and **`det M_U = V_{Ū}(y)`** (`det_transferMatrix_gen`).  *Mechanism: the symmetry `z ↦ −z`.*  The telescoping product over levels, and the pole/exception reading, are **not** formalized |
| B62 (full form) | **the carry convolution and item 68's two forms** (paper 49, 68) | **P** **[c]** | Composed over the field in `Chain/Census.binomial_line_graded` (B6 ∘ B62): for a graded support, *witness ⟺ `⟨ν(U), w(P)⟩ = 0`* and *bad challenge `= −(w_{i+1}(P) + ⟨η(U)_{≥2}, w(P)⟩)`*.  Upstream, `Chain/Stratum`: `esymmOn_carry` — `e_j(T) = Σ_r w_r(P)·e_{j−2r}(U)` for **any** carry word in any commutative ring (`gen_carry` is its generating-function half); `esymmOn_carry_term_eq_zero` is the **band** (paper 30); `esymmOn_carry_odd` and `esymmOn_carry_succ` are item 68's *most economical form* verbatim — the family condition is a linear form in the level-down window `w(P)` with the **odd** `e_i(U)` as coefficients, the certificate is `w_{(j+1)/2}(P)` plus a linear form with the **even** ones, `i ≥ 2`.  `crystal_certificate`/`crystal_family` are the `t = 0` end (paper 67a).  What is **open** is the *range* of the second form over the kernel of the first — the algebra is now pinned so the open question cannot drift.  Cross-checked in-file: the convolution reproduces `Chain/WidthOne.certificate_widthOne` independently |
| B81 (determinant), 48b‴ | **the square stratum's total collapse** | **P·i** **[c]** | `Chain/SquareStratum`: `esymmOn_triple_det` — `e₁e₂ − e₃ = (u₁+u₂)(u₁+u₃)(u₂+u₃)`, CHAIN's *product of pairwise sums*; `carry_three_condition`/`carry_three_certificate` — the band leaves a `2×2` system at `\|U\| = 3`; `square_stratum_certificate(_triple)` — on the condition, `cert = −w_i(P)·∏(u+u')`, **one** level-down coefficient times a sibling constant; `square_stratum_cert_eq_zero_iff` — for a pair-free sibling in a domain, `cert = 0 ⟺ w_i(P) = 0`.  **Instance-level**: proved at `\|U\| = 3` (the first odd rung, where the phenomenon is not vacuous), not for general `t = a−2`; the general determinant is B81's resultant, absent |
| B63 | **the width-1 renormalization** (paper 67a, `t = 1`) | **P** **[c]** | `Chain/WidthOne`: `certificate_widthOne` — `e_{2i+2}(T) = (−1)^{i+1}e_{i+1}(P̄) + α_{u₁}α_{u₂}·(−1)^i e_i(P̄)`, exact and unconditional (the *even*-index companion of B17's `Chain/Carry.descent`); `certificate_widthOne_of_family` — **on the family the unpaired pair drops out**, `cert = (−1)^{i+1}e_{i+1}(P̄)`; `widthOne_renormalization` — condition and certificate together, one level down; and `cert_eq_of_family`, the **fibre**: two width-1 configurations over the same paired part have the *same* certificate.  This is CHAIN's "abundance mechanism with nothing left over", **proved** rather than measured.  The *counts* (`\|ℱ^{(1)}\| = 4C(f,2)\|ℱ_{n/2}\|`, `fibre(1) = 4C(f,2)fibre_{n/2}`) still need the counting bijection, which is `Chain/Carry.XiOneRecursion` (**S**) |
| B62 | **parity separation** (paper 49b, 67a) | **P** **[c]** | `Chain/Polyphase.coeff_evenHalf_gen`/`coeff_oddHalf_gen`: the halves' coefficients are the **even** and **odd** `e_i(U)` exactly.  The consequence CHAIN draws — condition reads one half, certificate the other — needs B6's dictionary and is not composed here |
| B81 (coprimality half) | **non-degeneracy** (paper 48b″) | **P** **[c]** | `Chain/Polyphase.isRelPrime_polyphase` (a common factor squares into the Pell form — any commutative ring), `squarefree_gen_fold` (**pair-free ⟹ the folded locator is squarefree**, over a field), `isRelPrime_polyphase_gen`, and `polyphase_not_proportional`: for pair-free `U` with `\|U\| ≥ 2` the halves are **never proportional**, in either direction.  **Sharp**: `oddHalf_eq_C_mul_evenHalf_fullCells` exhibits the failure at a full cell.  The *classification* CHAIN states (`E_o ∝ E_e ⟺ U =` pairs `+` at most one point) needs splitting fields and is not formalized; **B81's pairwise sums are now proved root-by-root, without resultants**: `Chain/Polyphase.two_mul_oddHalf_eval` — on the monic locator, `2α_u·B(α_u²) = (−1)^{\|U\|+1}∏_{u'∈U}(α_u + α_{u'})` (evaluate the split at a point and its antipode, subtract), whence `oddHalf_eval_ne_zero`/`evenHalf_eval_ne_zero`: for a pair-free `U` in a domain **neither half vanishes at any folded point** — CHAIN's "a common root would force an antipodal pair", with its value.  The resultant *as such* (and its valuation law) is still absent; what is proved is the product formula's pointwise content |
| B38–B46 | kernel functional law, `t = 2` closed, jet hierarchy, the two anchors, antichain triangularization, the class equation, the reflection stratum, the Merkle chain | — | added to CHAIN by rounds 434–437 *during* this session; not yet mapped.  B43's input — the crystal lies inside every odd family — **is** proved (`Chain/Digital.esymmOn_antipodal_odd_eq_zero`) |

## Part C — the field, the budget, the theorems

| id | item | status | Lean |
|---|---|---|---|
| C1 | the reduction principle | partial **P** **[new]** | `Chain/Crystal.cellFamily_subset_map` — a ring hom carries solutions to solutions, so **reduction only *adds* family members**.  Hence the two bounds on the mod-`p` family are asymmetric: `\|ℱ_j^{(p)}\| ≥ \|ℱ_j^{(0)}\| ≥ Ξ₀` is **unconditional** (no cleanness), while `\|ℱ_j^{(p)}\| ≤ \|ℱ_j^{(0)}\|` needs cleanness — and safety needs the *upper* one.  **So the prime-side risk is one-directional and K3's operative content is "no NEW solutions mod `𝔭`"**, which is stronger than "the reduction is faithful".  Corollary `card_crystal_le_cellFamily_map` is a free correctness test: any census below `C(h,m/2)` at an odd pencil is a bug.  *Provenance:* the asymmetry and the correctness-test reading were raised in the parallel CHAIN review; the Lean statement making the lower bound structural rather than arithmetic is this session's |
| C2–C5 | TIV, char-0 theorem, weight floor, genericity | — | the two measured witnesses against C2's ternary calibration fail in **opposite directions**: a dense element that *adds* family members (dangerous, invisible to C4's weight floor) and an `L∞ = 2` difference that *removes* image values (harmless — it coexists with a prime that is maximally not-TIV).  Only one sign can hurt the theorem.  *Provenance:* the family-side witness at `p = 257`, `n = 16` is this session's; the image-side witness at rate `1/2` is the parallel CHAIN review's; the opposite-directions reading came from putting the two side by side.  Both independently, then jointly |
| C6 | **Theorem A — the attack** | **P·i** | both halves at the instance: (1) `R125.r125FamilyCount` = `≥ 2¹³⁶` list elements at `s = 129` (the product-fibre count, with `card_productFibre` and `choose_256_127_ge_two_pow_144`); (2) `Pencil.quotient_transfer`, `quotient_badValues_subset`, `ncard_badValues_le` = the quotient line hands each `q ∈ Λ` the bad challenge `−q(z)`, plus `Pencil.not_agreesOn_inv_sub` (no correlated agreement).  Assembled as `Obligations.t1`, `T2_of_Separation`.  The *parametric* C6 (any `n`, any rate) is absent, as is the separation step O2 |
| C7 | the census and the budget | partial **[new]** | after R435's amendment the operative budget is image-level.  `Chain/Budget` writes it down: `familyAt`, `certOf`, `badImage`, and **`mem_badImage_iff` (proved)** — a challenge is in `badImage` *iff* some size-`(κ+2)` set witnesses it, so the census target **is** the line's Definition-4.3 bad set (A7 + B6), not a proxy.  `card_badImage_le_family` (proved) is the trivial direction — why the family budget implies the image budget and not conversely.  `ImageBudget` itself is **[O]** (= K1 + K6).  **Scope:** binomial lines only; `McaSafety` keeps the general-line quantifier visible as a hypothesis rather than hiding it |
| C8 | the dyadic bracket | — | |
| C9 | **the four ceilings** | **P·i** **[new]** | `Chain/Ceilings`: `ceiling_collapse` (`C(256,130) < 2²⁵⁵`, C9's *nominal* form — the row is already discharged robustly by the pre-existing `Obligations.choose_lt_card`), `ceiling_census` (`C(128,63) < 2¹²⁷`, with the robust `census_within_allowance : 2¹²⁸·C(128,63) ≤ p` for every admissible prime), `ceiling_attack` (`256·2¹²⁸ < C(256,129)`) — all three **hold**; and `ceiling_cleanness_fails` (`64·6 ≤ 255` is **false**), so C4's weight floor does **not** discharge cleanness at the prize.  Plus `census_lower/upper` pinning `log₂C(128,63) ∈ (124,125)` and `census_margin_gt_two/lt_three` pinning the safety margin strictly between 2 and 3 bits |
| C10 | the band (the octave) | **P·i** **[new]** | `Chain/Ceilings.band_below` (`n = 128` is not attacked) and `band_above` (`n = 512` fails the census) — the two neighbouring powers of two are excluded, for different reasons.  The *octave theorem itself* (`n_max < 2n_min` parametrically) is absent |
| C11–C13 | the derived parameters, rate scope, the cliff | — | |
| C18–C19 | the rates parametrized, the three faces of smoothness | — | added by rounds 434/435; not yet mapped |
| C14 | the list side | **P** **[new]** | `Chain/BinomialLine.binomial_line_exists_challenge`: MCA at rung `a` is the list problem at rung `a−1`, the freed coordinate being the challenge.  The instance obligation is `Obligations.T3` (**S**) |
| C15 | interleaving | partial **P** | `List.listSizeAt_le_mListSizeAt`, `Obligations.mList_attack_of_T1`, `MListResolvedAt126`; the invariance `ε_mca(𝒞^{≡d}) = ε_mca(𝒞)` itself is absent |
| C16 | what the chain establishes | partial **P·i** | `Obligations.resolved_of_obligations`, `exists_resolved_of_obligations` — the instance-level assembly |
| C17 | the rigidity-free place | — | |

## Part D — open

| id | status |
|---|---|
| K1 the kernel law | — (instance cousin: `Obligations.T4`, **S**) |
| K2 the weight law `[M]` | — |
| K3 cleanness at the named prime | — |
| K4 the list side's universal half | — (instance cousin: `Obligations.T3`, **S**) |
| K5 the interleaved list | — (instance cousin: `Obligations.T5`, **S**) |
| K6 the fibre law (added round 436) | — |

Also **S**: `Instance.PrizeFieldInhabited` (a 255-bit admissible prime exists —
mathlib has `lucas_primality`, but the certificate needs a ~255-step modular
square ladder), `Obligations.R125FamilyCount` (**proved**, `R125.r125FamilyCount`),
`Obligations.Separation` (O2).

---

## Reading of the map

**Before this session** the formalized spine was exactly Part A's domain-free
core plus an instance shadow of A9/B6/C6 inside `R125.lean` and `Pencil.lean`;
all of Part B and all of the budget (C7–C13) were absent.

**A note on concurrency.**  CHAIN.md advanced (rounds 434–437: items B38–B46,
C18–C19, K6, and an amendment to C7) while this session was formalizing.  Nothing
proved here is affected: the C7 amendment says the *family-level* budget is
insufficient, not wrong, and the C9 rows are unchanged.  `Chain/Ceilings`'
census bracket is re-worded to say what it now measures — the room the
two-horn image budget has to work in, `2`–`3` bits against B44's `≈ 6`.

**Now** the chain is machine-checked from A1 to B6, i.e. *the whole reduction
and the whole bridge*: the grid (A1), monotonicity (A3), span/subtraction/
certificate (A5–A7), the collapse (A13), capacity-as-an-integer (A2), existence
(A4 half), the two vacuity theorems that constrain the method (A15 for every
admissible prime, A16 parametrically and sharply), the
locator dictionary (A9), the binomial-line formula (B6 = C14), the digital
theorem (B10), the antipodal stratum (B15/B16), the digit calculus (B25, B33,
B34, half of B35), and the instance arithmetic that decides the ceilings
(C9, C10).

**What remains, in the handoff's own priority order:**

1. **B35's paired cancellation** — `Σ_{c∈U} Φ_C(α_c) ≡ j·e_j(T̂) (mod 2)` for a
   gauge-paired configuration.  Route: `Finset.sum_involution` in `R ⧸ (2)`,
   using `Chain/Esymm.esymmOn_insert` (Pascal) for the pair difference
   `−2α_c e_{j−1}(A)`.  All the pieces are present.
2. **B27/B28** — shell rigidity and tie telescoping.  Needs
   `Polynomial.cyclotomic.irreducible` and Mathlib's Newton identities; this is
   the first item that leaves elementary algebra.
3. **B15's count** `Ξ₀ = C(h, m/2)` — a bijection between cell-closed supports
   of size `m` and `m/2`-subsets of the cell set.  Combinatorial, not deep, but
   it needs the cell structure built as an object.
4. **B1/B2** — the existence of the mod-`𝔮` hom that B10 assumes.  Out of the
   handoff's scope by design, but it is the one hypothesis standing between
   `digital_theorem` and an unconditional statement about `ℤ[ζ_{2^k}]`.
5. **A4's `≥` half**, **A17**, **B9**, **B11–B14**, **B17–B24**, **B26**,
   **B29–B32**, **B36–B37**, **C1–C8**, **C11–C13**, **C15's invariance**,
   **C17** — absent.  (**B7**, **B8** and **B25′** landed in revision (c);
   **B61**, **B62** and **B81**'s coprimality half likewise.)
6. **K1–K5** — open mathematics, not formalization targets.

New CHAIN-facing modules live under `TerminalLean/Chain/`:
`PartA`, `Esymm`, `Locator`, `Digital`, `BinomialLine`, `Ceilings`, and — from
revision (c) — `Polyphase`, `Symmetry`.

**What revision (c) leaves next, in the paper's own order.**  The frontier item
(paper 68, the collision law) asks *how far `⟨η(U), w⟩` moves as `w` ranges over
`ν(U)^⊥`*; `Chain/Polyphase` now supplies both objects (`evenHalf`, `oddHalf`)
and the determinant that makes the question well posed, so the open question can now be
*stated* in the library (`Chain/Stratum`) rather than only in prose.  What is
left on this line: **B81's resultant** `Res(A,B) = ±∏_{u<u'}(u+u')` in general
`t` (`Chain/SquareStratum` has the `\|U\| = 3` case), the **general square
stratum** `t = a−2`, and the *counting* halves — `XiOneRecursion` (**S**) and
the census bijections.  None of it needs a prime.
