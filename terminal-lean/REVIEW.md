# Review: does TerminalLean capture the objects the prize means?

*2026-08-19.  Definition-by-definition correctness review of the scaffold,
in the tradition of the parent repo's `lean_definitions_audit.md`: not the
proof steps (the type-checker owns those) but whether each defined object
**equals** the object [ABF26]/R331 means, and whether any constraint was
silently dropped.  Checked against the PDF loci re-verified in round R332
(`notes/PRIZE_PROOF_ROUND332_20260819.md` of the parent repo).  Tags:
✓ faithful; **[FIXED]** found-and-repaired this review; [scope] acknowledged
limitation.*

## 0. Build / axiom status (prerequisite to any "machine-checked" claim)

`lake build`: **0 sorries, 0 warnings, 3006 jobs.**  Every proved theorem
checked with `#print axioms`: standard axioms only
(`propext, Classical.choice, Quot.sound`) — no `native_decide`, no `sorry`:
`badGamma_unique`, `pairAgreesOn_of_two_combos`, `mcaBadCount_le_ncard_witness`,
`mcaBadSetFrac_eq`, `relDist_le_iff`, `listAt_gridThreshold`,
`listSizeAt_le_mListSizeAt`, `mem_RS_iff`, `mList_attack_of_T1`,
`r125FamilyCount` (O1), `t1` (T1), the antitonicity lemmas.

## 1. The objects are the right ones (Lean ↔ [ABF26])

| Lean | paper | verdict |
|---|---|---|
| `relDistOn`/`relDist` | Def 2.3 (`Δ_T`, `Δ`) | ✓ (`0/0 = 0` convention at `T = ∅`, harmless: dictionary handles `n = 0`) |
| `AgreesOn` | `Δ_S(f, C) = 0` | ✓ |
| `PairAgreesOn` = row-wise | `Δ_S((f₁,f₂), C^{≡2}) = 0` | ✓ — equivalent because the two rows' codewords are chosen independently (§2.1) |
| `listAt`/`listSizeAt` | Def 2.8 `Λ(C,δ,f)` grid form | ✓ — **faithful by theorem**: `listAt_gridThreshold` **[FIXED §3.1]** |
| `mListAt`/`mListSizeAt` | Def 2.8 applied to Def 2.9's `C^{≡m}` | ✓ — tuples with a common agreement set; error = any row disagrees |
| `mcaBadSet`/`mcaBadCount` | Def 4.3 grid form | ✓ — **faithful by theorem**: `mcaBadSetFrac` (the literal Def 4.3 set) `= mcaBadSet` at `gridThreshold δ` (`mcaBadSetFrac_eq`) **[FIXED §3.1]** |
| `RS v k` | Def 2.11 (degree `< k`, dimension `k`) | ✓ via `mem_RS_iff`; packaged as a submodule (linearity is 331-A1's only input) |
| `IsSmoothDomain` | Def 2.12 | ✓ (coset of a `2^t`-order subgroup of `Fˣ`) |
| `PrizeField` + `mu` | the campaign's instance of the per-code challenge | ✓ in-regime (`k = 128 ≤ 2^40`, `2^254 < p < 2^256`, `p ≡ 1 mod 256`); `0 ∉ mu` since `0^256 ≠ 1` |
| `WithinAllowance`/`ExceedsAllowance` | `count ≤ ε*·|F|` at `ε* = 2^{-128}`, `|F| = p` | ✓ exact: `2^128·count ≤ p` ⟺ `count ≤ p/2^128`; the two are complementary |
| `T1…T5`, `sAttack = 129`, `sAnswer = 130` | the R332 §5 obligations | ✓ — thresholds are `(1-δ)n` at `δ = 127/256, 126/256` **conditional on `MuCard`** (§4.1) |
| `RankZeroAt`/`RankLeOneAt` | R331-A window-matrix strata | ✓ as characterisations (no quotient built); rank ≤ 1 = some nonzero pencil member agrees |

## 1b. The objects revision (c) adds (2026-08-25)

*Eight modules were added under `Chain/` on 2026-08-25.  Reviewed here on the
same criterion: does each **defined object** equal the object `CHAIN_PAPER.md`
means?  The short answer is that the trust surface barely moved — the new work
introduces **three** definitions, all internal to Part B's algebra, and **none**
on the path from the prize's definitions to the obligations.*

| Lean | paper | verdict |
|---|---|---|
| `Chain/Polyphase.evenHalf`, `oddHalf` | item 56/68's `η(U)`, `ν(U)` — the carry word's polyphase halves | ✓ — **faithful by theorem**: `coeff_evenHalf_gen`/`coeff_oddHalf_gen` prove the coefficients are exactly the even and odd `e_i(U)`, which is the paper's definition of the halves |
| `Chain/Polyphase.transferMatrix` | B61's `M_U = [[A, yB], [B, A]]` | ✓ literal, and its determinant is proved to be the folded carry locator (`det_transferMatrix_gen`), which is what B61 asserts |
| `Chain/Stratum.levelDownWindow` | item 68's window `w(P)_r = (−1)^r e_r(πP)` | ✓ literal; the signs are the fold's own (`gen_fullCells`), and `esymmOn_carry` shows the window enters exactly as the paper's convolution says |

Everything else the eight modules prove is stated in objects that already
existed (`esymmOn`, `gen`, `fullCells`, `ptOf`, `vanish`, `gridThreshold`) or in
`ℕ` (`Chain/Lucas`).  In particular **no prize-facing definition changed**, so
§1's verdicts stand unaltered: `mcaBadSet`, `listAt`, `RS`, `PrizeField`,
`WithinAllowance` and the obligations `T1…T5` are untouched by this revision.

## 2. Subtle faithfulness points — where a dropped constraint would hide

1. **MCA uses the same `S` for point and pair.**  `mcaBadSet`'s witness is one
   `S` with `AgreesOn … (f₁ + γ•f₂)` **and** `¬ PairAgreesOn … f₁ f₂` — the
   exact clause separating MCA from CA.  Present. ✓
2. **`PairAgreesOn` as a conjunction.**  Def 4.3's pair clause is joint
   agreement with a codeword *pair*; since the pair `(c₁, c₂)` is free in both
   coordinates, `∃(c₁,c₂), ∀i∈S, (f₁ i, f₂ i) = (c₁ i, c₂ i)` ⟺
   `AgreesOn f₁ ∧ AgreesOn f₂`.  The conjunction form is faithful. ✓
3. **Counting values, not sets.**  `mcaBadCount` is `ncard` of a set of
   `γ ∈ F` — the challenge's own object per Lemma C.1 (R331/R332).  The
   set→value collapse is now *proved*: `mcaBadCount_le_ncard_witness`. ✓
4. **The grid convention is a theorem, not a convention.**
   `gridThreshold_le_iff` and `relDist_le_iff` show `|S| ≥ (1-δ)n` and
   `Δ ≤ δ` are *literally* the integer clauses at `⌈(1-δ)n⌉₊`; so every
   `δ ∈ [j/n, (j+1)/n)` gives the same objects, which is why `sAttack`,
   `sAnswer` may be integers. ✓
5. **Attack/safety split is exhaustive.**  `ExceedsAllowance` is the strict
   negation of `WithinAllowance` (`<` vs `≤` on the same integers). ✓
6. **All counts are finite.**  Every `ncard` is over a subset of a finite
   type (`Fintype F`, `Fintype ι`), so `ncard = 0` for infinite sets never
   triggers. ✓

## 3. Findings

### 3.1 [FIXED] The dictionary was orphaned
`relDistOn`, `relDist`, `gridThreshold` existed but nothing connected them to
the grid-native definitions — the faithfulness of the whole grid design was
asserted in comments only.  Fixed by proving the dictionary:
`card_agreeSet_add_card_ne`, `gridThreshold_le_iff`, `relDist_le_iff`
(Basic); `listAt_gridThreshold` (List); `mcaBadSetFrac` + `mcaBadSetFrac_eq`
(MCA).  The literal Def 2.8/4.3 objects are now definitions in the library
and *equal* the grid forms by theorem.

### 3.2 [FIXED] Smoothness was never asserted
The grand challenges are stated **for smooth domains** (Def 2.12); the
instance's `μ₂₅₆` is smooth but the scaffold did not even state it.  Added
`PrizeField.MuSmooth : Prop := IsSmoothDomain P.mu` as the second stated
proof obligation (with `MuCard`).

### 3.3 [FIXED] A dead-weight theorem replaced by the real corollary
`badGamma_unique_of_witness` restated `badGamma_unique` with an unused
threshold hypothesis.  Replaced by the actual count form,
**`mcaBadCount_le_ncard_witness`** (proved): the number of bad challenges of
a line over a linear code is at most the number of its non-correlated
witness sets — the reduction that makes T4 a count of rank-exactly-1 sets.

## 4. [scope] Acknowledged limitations

1. **`MuCard` and `MuSmooth` are stated, not proved.**  Until `MuCard`
   (`|μ₂₅₆| = 256`, provable from `p ≡ 1 mod 256` via cyclicity of
   `(ZMod p)ˣ`), the integers `129/130` in T1–T5 *mean* the rungs
   `127/256`, `126/256` only conditionally.  First proof targets.
2. **T1/T2's paper proofs are not formalized** — the scaffold states the
   obligations; R125's construction and 331-C's quotient pencil are the next
   substantive formalization targets after `MuCard`.
3. **CA (Def 4.1) and Fact 4.5 are not in the library.**  T2 is stated
   directly in MCA form, so nothing on the T-path needs them; formalizing
   331-C may want CA as a lemma-level way station.
4. `RankLeOneAt` is documentation-grade (defined, characterised, not yet
   used by a proof); the witness family in `mcaBadCount_le_ncard_witness`
   is its affine slice.
5. General `RS v k` does not require `v` injective (the instance's `v` is,
   being a subtype coercion).  Harmless: a non-injective `v` just repeats
   columns; the paper's `ℒ` is a set.
6. `mListAt` at `m = 0` is degenerate (one empty tuple); the challenge's
   "constant `m`" means `m ≥ 1`, which every lemma requiring `0 < m` states.
7. The count corollary is one-directional (≤); exactness of the value/set
   correspondence is the attack side's distinctness question, deliberately
   not claimed.

## 5. Next targets, in order

1. ~~`MuCard`, `MuSmooth`~~ — **done** (see Addendum and Round 3).
2. ~~The `n = 256` specialisations~~ — **done**: `card_domain`,
   `gridThreshold_attack`, `gridThreshold_answer` (Round 3).
3. ~~T1 / O1~~ — **done** (`r125FamilyCount`, `t1`).
4. 331-A2 (tuples ↔ rank-0 sets, the exactly-agreement layering) — the
   `m`-row analogue of the dictionary.
5. T2 / O2: Claim B.1 averaging (distinct interpolants → distinct
   bad values `-q(z)` at some off-domain `z`).

**The prize is not proved.**

---

# Review round 2 (code-only)

*2026-08-19, later.  Fresh adversarial pass over the Lean alone: vacuity and
degeneracy hunting, plus — per instruction — a full annotation rewrite so
the files read like a paper (module headers state the mathematics in prose;
every theorem carries a paper proof in its docstring; every proof script is
narrated line by line; `README.md` gains a "How to read the Lean" primer).*

## Findings

### R2.1 [FIXED] Non-degeneracy was asserted, not demonstrated
Nothing showed the definitions are *exercisable*.  Added and proved:
* `self_mem_listAt` — a codeword lies in its own list (lists are inhabited);
* `mcaBadSet_eq_empty_of_right_mem` — a line whose direction `f₂` is a
  **codeword** has no bad challenge at all: agreement transfers to the pair
  by linearity.  This machine-checks the paper's degeneracy structure (why
  Lemma 6.13/331-C need `f₂` to be a deep hole) and doubles as a soundness
  check that `mcaBadSet` is not trivially large;
* `mcaResolved_exclusive` — the two MCA branch arms (`δ* = 126/256` vs
  `125/256`) are mutually exclusive: the ledger cannot equivocate.

### R2.2 [stated] `PrizeField` inhabitation
All obligations quantify over an instance `P`; the library never exhibits
one, and kernel-certifying a 255-bit prime requires a Pratt/Pocklington
certificate.  Added `PrizeFieldInhabited : Prop` as the third stated
obligation so the gap is on the ledger rather than implicit.

### R2.3 Checked clean (no action)
* `f₂ = 0` and `f₂ ∈ C` lines have empty bad sets — now a theorem (R2.1),
  matching Def 4.3's semantics rather than contradicting them;
* `ExceedsAllowance` is the exact negation of `WithinAllowance`;
* `sAttack`/`sAnswer` are namespace constants (no accidental `P`-capture);
* the `choose`-based injection in `mcaBadCount_le_ncard_witness` uses each
  bad `γ`'s own witness and `badGamma_unique` for injectivity — re-read and
  sound;
* `mListAt` at `m = 0` degenerates to one empty tuple; every lemma that
  needs `m ≥ 1` says so;
* thresholds `129/130` mean the rungs `127/256`, `126/256` only through
  `MuCard` — documented in `Instance` and `Obligations` headers.

## Annotation pass

All seven files rewritten with paper-style narration; content of every
definition and proof unchanged (byte-level identical statements; proofs
identical up to inserted comments).  Rebuilt from scratch: **0 sorries,
0 warnings**, and the three new theorems verify with the standard axioms.

**The prize is not proved.**

---

# Addendum: `MuCard` and `MuSmooth` discharged

*2026-08-19, later still.*  The first two instance obligations are now
theorems (`PrizeField.muCard`, `PrizeField.muSmooth` in `Instance.lean`),
via `exists_primitiveRoot`: `(F_p)ˣ` is cyclic of order `p - 1` (mathlib's
finite-integral-domain instance + `ZMod.card_units`), `256 ∣ p - 1` from
`p ≡ 1 (mod 256)` (`dvd_sub_one`), a generator's `(p-1)/256`-th power has
order 256 (`orderOf_pow` + gcd arithmetic), and
`IsPrimitiveRoot.card_rootsOfUnity` gives `|rootsOfUnity 256 F_p| = 256`.
The identification `coe_mu_eq` (`μ₂₅₆` = the unit-coercion image of that
subgroup, via `rootsOfUnity.mkOfPowEq` one way and `mem_rootsOfUnity'` the
other) then yields both the count and the smoothness witness
(`H = rootsOfUnity 256 F_p`, `a = 1`, `t = 8`).  Corollary `card_domain`:
the code's index set has exactly 256 positions — §4.1's conditionality is
discharged, and the rung constants `129/130` in `Obligations` now mean
`δ = 127/256, 126/256` unconditionally for every `PrizeField`.

Axioms: all new theorems check with `propext, Classical.choice, Quot.sound`
only; build remains 0 sorries, 0 warnings.  Remaining stated-but-unproved:
`PrizeFieldInhabited` (needs a kernel-certified 255-bit prime).

**The prize is not proved.**

---

# Review round 3 (the `MuCard`/`MuSmooth` discharge)

*2026-08-19, later still.  Adversarial re-read of the six new theorems in
`Instance.lean` as compiled, plus the loop the discharge newly enables.*

## Checked sound (line-by-line re-read)

* `exists_primitiveRoot` — generator order = `Nat.card = p−1 = 256m`
  (`ZMod.card_units`), `m > 0` from `p` prime, and
  `orderOf (g^m) = 256m/\gcd(256m,m) = 256` with the gcd/div steps by
  named core lemmas, no numeral tricks.  Non-vacuous (a witness is
  produced, not assumed).
* `coe_mu_eq` — both inclusions explicit; the lift uses
  `rootsOfUnity.mkOfPowEq` (so invertibility of `x` is *derived*, not
  assumed), the projection uses `mem_rootsOfUnity'`.
* `muCard` — the transport chain
  `Finset.card → Fintype.card → Nat.card → Set.ncard` is by four named
  bridges; the count comes from `IsPrimitiveRoot.card_rootsOfUnity` and
  injectivity of `Units.val`.
* `muSmooth` — witness `(rootsOfUnity 256 F_p, a = 1, t = 8)`;
  the coset-image equality reduces to `1·h = h`.
* `card_domain` — one bridge on top of `muCard`.
* Nothing uses `upper` (`p < 2^256`) — it remains regime documentation, as
  intended; `lower` is likewise unused (primality alone gives `p > 1`).

## R3.1 [ADDED] The loop-closers
With `card_domain` proved, the "`↔ δ = 127/256`" annotations on
`sAttack`/`sAnswer` became provable and are now theorems:
`gridThreshold_attack : gridThreshold P.Domain (127/256) = 129` and
`gridThreshold_answer : gridThreshold P.Domain (126/256) = 130`.
Composed with the dictionary (`relDist_le_iff`, `listAt_gridThreshold`,
`mcaBadSetFrac_eq`), the integer thresholds in T1–T5 are now *formally*
the paper's radii — the last documented-but-unproved identification in the
library is gone.

## R3.2 Full axiom sweep
All 30 theorems of the library checked with `#print axioms` in one sweep:
every one uses at most `propext, Classical.choice, Quot.sound`.  Build:
0 sorries, 0 warnings.

Remaining stated-but-unproved: `PrizeFieldInhabited`, `T1`–`T5`.

**The prize is not proved.**

---

# Addendum 2: `Pencil.lean` — T2's engine machine-checked

*2026-08-19, continuing.*  New module `Pencil` proves the algebraic heart of
331-C, uniform in the evaluation domain (no finiteness of `ι`, no size
hypotheses beyond `k < s`):

* `not_agreesOn_inv_sub` — **the deep hole**: `1/(x-z)` (with `z` off the
  injective evaluation domain) agrees with no codeword on more than `k`
  points.  Proof: `(X-z)·q - 1` has degree `≤ k`, vanishes on `> k` distinct
  points (mathlib's `eq_zero_of_natDegree_lt_card_of_eval_eq_zero'`), hence
  is zero — but evaluates to `-1` at `z`.
* `quotient_transfer` — **the transfer**: every polynomial `q` of degree
  `< k` agreeing with `w` on `≥ s > k` points makes `γ = -q(z)` a bad
  challenge (Def 4.3) of the pencil `(w/(x-z), 1/(x-z))`: the member at `γ`
  agrees on the same set with the codeword `(q - q(z))/(X - z)`
  (`mul_divByMonic_eq_iff_isRoot` + `degree_divByMonic_lt`), and the mutual
  clause never deletes the witness because the direction is the deep hole.
* `quotient_badValues_subset` / `ncard_badValues_le` — the counting form:
  the pencil's bad-challenge count dominates the number of distinct values
  `-q(z)` over the list.

What remains of T2 is analytic, not algebraic: [ABF26] Claim B.1's
averaging over `z` (there exists a `z` where the list separates), and
instantiating `w` with T1's word.  On `PrizeFieldInhabited`: mathlib has
`lucas_primality`; certifying a concrete 255-bit prime needs a manual
modular-square ladder (~255 `norm_num` steps per Fermat/factor check) —
recorded as feasible-but-deferred.

Axioms: the four new theorems use the standard three only; build 0 sorries,
0 warnings (3005 jobs).

**The prize is not proved.**

---

# Review round 4 (`Pencil.lean`)

*2026-08-19, continuing.  Full adversarial re-read of the compiled T2-engine
module, plus the two gaps it exposed, both closed.*

## Checked sound

* `not_agreesOn_inv_sub` — the injectivity hypothesis `hv` is genuinely
  load-bearing (it converts `|S| > k` positions into `> k` *distinct field
  points* via `card_image_of_injective`); the `q = 0` degeneracy is handled
  separately (it would force `(v i - z)⁻¹ = 0`); the contradiction
  `r(z) = -1 ≠ 0` is explicit, not simp-magic.
* `quotient_transfer` — the `k = 0` degeneracy is covered by the
  numerator-zero branch of the degree split; the witness set is exactly the
  hypothesis's `S` (Def 4.3 needs *some* set, and only agreement on it);
  the mutual clause is defeated by the deep hole alone, independent of `w`.
* `quotient_badValues_subset` — the value set intentionally quantifies over
  *polynomials*, so equal values `-q(z)` collapse: the count is of distinct
  challenges, never of list elements, exactly [ABF26] Lemma C.1's semantics.

## R4.1 [FIXED] Instance witnesses for the pencil's hypotheses
`Pencil` demands distinct evaluation points avoiding `z`; nothing showed the
prize instance supplies them.  Added and proved (`Instance.lean`):
`val_injective` (the evaluation map is the subtype inclusion) and
`exists_off_domain` (the field exceeds `2^254` elements, the domain has
256, so a quotient point exists).  Every hypothesis of every `Pencil`
theorem is now instantiated at the prize.

## R4.2 [FIXED] The Definition 2.8 bridge
The transfer consumes `(q, S)` pairs while the list challenge speaks of
codewords.  Added and proved (`Pencil.lean`): `exists_poly_of_mem_listAt` —
every element of `listAt` supplies its interpolant and its agreement set,
making the chain `listAt → (q, S) → -q(z) ∈ mcaBadSet` compositional.

Axioms: the three new theorems use the standard three only; build 0
sorries, 0 warnings.  Remaining for T2: Claim B.1's averaging over `z`;
then T1's word.

**The prize is not proved.**

---

# Addendum 3: the ledger completed (`resolved_of_obligations`)

*2026-08-19, continuing.*  The chain below the attack-side T's is now on the
ledger and the compositions are machine-checked:

* **O1 `R125FamilyCount`** (≥ `2^136` codewords at agreement 129) —
  **proved** (`r125FamilyCount`); `T1_of_R125FamilyCount : O1 → T1` and
  `t1` close T1.  The margin argument `2^128·2^136 = 2^264 > 2^256 > p`
  is the first genuine use of the regime bound `upper`.
* **O2 `Separation`** (≥ `2^136` distinct bad values at an off-domain `z`)
  with `T2_of_Separation : O2 → T2`, composed through `Pencil`'s
  `ncard_badValues_le` and the instance witnesses `val_injective`.
* **`resolved_of_obligations`**: O1 ∧ O2 ∧ T3 ∧ T4 ∧ (∀ m, T5 m) implies
  `ListResolvedAt126 ∧ McaResolvedAt126 ∧ ∀ m > 0, MListResolvedAt126 m` —
  the statement that the five leaves suffice is itself a theorem, not a
  README claim.  `exists_resolved_of_obligations` adds `PrizeFieldInhabited`
  for the absolute form; `mcaResolvedAt125_of` keeps the branch arm's
  constructor on the ledger.

The safety leaves T3/T4/T5 are deliberately not decomposed further in Lean:
their paper decomposition (S2, the cleanliness gate 287-B, the per-pencil
rank bound) lives in the arithmetic of `ℤ[ζ₂₅₆]` and is its own future
package.  Axioms: all five new theorems standard-three only; build 0
sorries, 0 warnings.

**The prize is not proved.**

---

# Addendum 4: O1 machine-checked (`r125FamilyCount`)

*2026-08-19, continuing.*  Obligation O1 is no longer a named `Prop` waiting
on paper: `r125FamilyCount` exhibits the word `X^{255}+X^{128}` and injects
the product fibre `{T ⊆ μ₂₅₆ : |T| = 127, ∏T = 1}` into the list at
agreement 129.  Distinct interpolants follow from the union of complements
having size `≥ 130` whenever two 127-sets differ.  The fibre is at least
`C(256,127)/256 ≥ 2^{136}` (binomial central-term bound; no evaluation of
`choose 256 128`).  Composition `t1` closes T1.  Axioms: standard-three
only.  T2 still needs O2 (Claim B.1 averaging); T3–T5 and
`PrizeFieldInhabited` remain open.

**The prize is not proved.**

---

# Review round 5 (the `Filtration` module and its `Obligations` instantiation)

*2026-08-19, after R370.*  Scope: `Filtration.lean` (new) and the
`Obligations.lean` delta (`choose_256_128_lt`, `choose_lt_card`,
`certified_collapse`, `certified_dichotomy`).  Method: line-by-line
re-read against [ABF26] §1's prose definitions of the three errors, the
Definition-4.3 grid semantics already reviewed in rounds 1–2, an axiom
audit, and a full rebuild.

## Faithfulness checks (passed)

* **The pg object.**  `certifiedSet` is the set of `γ` whose member is
  `(S,δ)`-close for some `S` — by round 1's dictionary
  (`relDist_le_iff`, taking `S = agreeSet`) this is *exactly* the set of
  `δ`-close members whose fraction `p(L)` the paper's proximity gap
  measures.  The grid/fractional bridge is now a theorem
  (`certifiedSetFrac_eq`, added this round — finding F2).
* **The ca conclusion.**  Formalized as `∃ S, s ≤ |S| ∧ PairAgreesOn` —
  the paper's own span remark ("a line is `(S,δ)`-close iff both `f₁`
  and `f₂` are") makes this the correct lines-form; recorded limitation:
  the lossy Definition-4.1 hierarchy (conclusion at `δ′ < δ`) is not
  formalized, as stated in R370's fences.
* **The ordered pair `(f₁, f₂)`.**  Definition 4.3 takes a *parametrized*
  line, i.e. an ordered pair: the member "pure `f₂`" sits at `γ = ∞` and
  is counted by neither the paper nor the Lean.  Swapping `(f₁,f₂)`
  changes the affine chart and can change the bad count by at most that
  one excluded member; `ε_mca` maximizes over all lines, hence over all
  charts, so the notion is chart-independent.  The formalization is
  faithful on this point; nothing to fix.
* **The `hno` hypothesis.**  `¬PairAgreesOn` does **not** descend to
  subsets (pair agreement gets easier on smaller sets), so shrinking a
  witness can land on a correlated set.  The pigeonhole proof is immune:
  injectivity needs `¬Pair` only on the *shared chosen* set of size
  exactly `s`, which `hno` supplies directly.  Checked deliberately;
  correct as written.  (Corollary of the check: the analogous bound
  `mcaBadCount ≤ C(n,s)` is *not* provable by this shrinking argument,
  and is correctly not claimed.)
* **The kernel numeric.**  `choose_256_128_lt` was re-audited: `decide`
  on the `descFactorial/factorial` form, `maxRecDepth 8000`, and
  `#print axioms` shows the standard three — no `ofReduceBool`, so the
  computation was checked by the kernel, not by compiled code.

## Findings (both fixed this round)

* **F1 (docstring, wrong number).**  The module header claimed the
  pigeonhole room at the prize is "~127 bits against `C(256,130)`".
  That figure is the *allowance* comparison (`2^{127}` vs the census),
  not the pigeonhole room; the true rooms are `2.3` bits at the worst
  threshold (`C(256,128) = 2^{251.67}` vs `2^{254}`) and `3.4` bits at
  the answer point.  Header corrected.
* **F2 (missing faithfulness lemma).**  `MCA` carries
  `mcaBadSetFrac_eq`; `Filtration` lacked the analogous bridge for the
  close set.  Added `certifiedSetFrac` and `certifiedSetFrac_eq`
  (proved by the same dictionary), so every set the module counts now
  has a verbatim fractional form.

## Status after fixes

Build: `lake build` — 3007 jobs, 0 sorries, 0 warnings.  Axioms:
`certifiedSetFrac_eq`, `forall_certified_iff_pairAgreesOn`, and R370's
five all `[propext, Classical.choice, Quot.sound]`.

**The prize is not proved.**
