# The polyphase round, in Lean — `CHAIN_PAPER` 27, 28, 31, 48b″, 48b‴, 49, 49a/49b/49c, 53, 56, 67a, 68

*2026-08-25.  A formalization round (it follows R487 in the round stream but
adds no new mathematics of its own): `terminal-lean` now machine-checks the
algebra `CHAIN_PAPER.md` uses at its live frontier — item 68's "most economical
form", which is stated in terms of a carry word's two polyphase halves — together
with the one stratum where the chain's fibre mechanism is understood (item 67a,
`t = 1`).  Eight new modules — `TerminalLean/Chain/Polyphase.lean`,
`Symmetry.lean`, `WidthOne.lean`, `Stratum.lean`, `SquareStratum.lean`,
`Lucas.lean`, `ClosedForm.lean` and `Moments.lean` (plus A12's parametric row in
`PartA` and the graded composition in `Census`);
`lake build` clean at **3030 jobs, 0 sorries, 0 warnings**, every theorem
`#print axioms`-clean (`propext, Classical.choice, Quot.sound`).  Ledger:
`terminal-lean/STATUS.md`, revision (c).*

## 1 · What is now machine-checked

Write `D_U(z) = ∏_{u∈U}(1 + α_u z)` for a carry word and `D_U(z) = A(z²) + z·B(z²)`
for its polyphase split (`evenHalf`, `oddHalf`, built on `Polynomial.contract 2`).

| paper | CHAIN | Lean | scope |
|---|---|---|---|
| 49b, 67a | B62 | `coeff_evenHalf_gen`, `coeff_oddHalf_gen` — `A`'s coefficients are the **even** `e_i(U)`, `B`'s the **odd** ones | any commutative ring |
| **49a/49c** | B61, B81 | **`pell_gen`** — `A(y)² − y·B(y)² = ∏_{u∈U}(1 − α_u² y)`, the **folded** carry locator | any commutative ring |
| **56** | B61 | **`det_transferMatrix_gen`** — `det [[A, yB],[B, A]] = V_{Ū}(y)` | any commutative ring |
| 31 | B31 | `oddHalf_gen_fullCells` — a **cell-closed** configuration has odd half `≡ 0` | any commutative ring |
| **48b″** | B81 | `isRelPrime_polyphase` + `squarefree_gen_fold` + **`polyphase_not_proportional`** — pair-free `U`, `\|U\| ≥ 2` ⟹ the halves are never proportional, either way round | field (factorization) |
| **27** | B7 | `esymmOn_smul`, `esymmOn_smul_eq_zero_iff`, `esymmOn_smul_of_pow_eq_one` | any commutative ring |
| **28** | B8 | `esymmOn_inv`, `esymmOn_inv_eq_zero_iff` — `e_m(T)·e_j(T^{−1}) = e_{m−j}(T)` | invertible points; **no field** |
| **53** | B25′ | `esymmOn_update`, `movable_iff`, `movable_descends` | any commutative ring |
| **67a (`t=1`)** | B63 | `certificate_widthOne` (exact), `certificate_widthOne_of_family`, `widthOne_renormalization`, **`cert_eq_of_family`** (the fibre) | any commutative ring; the `⟺` needs a domain |
| **49, 68** | B62 | **`esymmOn_carry`** — `e_j(T) = Σ_r w_r(P)e_{j−2r}(U)` for any carry word; `esymmOn_carry_odd` / `esymmOn_carry_succ` = item 68's two forms; `crystal_certificate` = the `t = 0` end | any commutative ring |
| **22** | B9 | `gen_shift`, **`esymmOn_shift`** (`e_j = Σ_ν C(m−ν,j−ν)h_ν`, signless), `esymmOn_sub_choose` (the `ν = 0` term isolated); `digital_congruence` re-derived from it | any commutative ring |
| **47b–47d** | R459–R462 | `esymmOn_erase_of_family`, **`second_moment`** (`(j+1)e_{j+1} = −Σ_c α_c²e_{j−1}(T∖c)` on the family), `first_moment_eq_zero`, `ladder_two` | any commutative ring |
| **22 (subcube)** | B9 | **`odd_choose_add_iff`** (Kummer at `p = 2`: `C(K+B,K)` odd ⟺ `K &&& B = 0`), `odd_choose_row_iff(_land)` — the live rows are `(j−ν) &&& (m−j) = 0`, a mask fixed by `(m,j)` | ℕ |
| **12** | A12 | `gridThreshold_answer_point` — `δ* = 1 − ρ − a/n` **is** the grid point with threshold `κ + a`, parametrically | any finite domain |
| **23, 24** | B10's Lucas half | `odd_choose_iff` (`C(m,j)` odd ⟺ bits(`j`) ⊆ bits(`m`)), `odd_choose_two_pow_sub_two`, **`even_family_empty`** (at the answer point every even pencil is empty), `filter_odd_choose` | ℕ; the composition needs B10's `𝔽₂`-point |
| **48b″, 48b‴** | B81 | `esymmOn_triple_det` (`e₁e₂ − e₃ = ∏(u+u')`), `square_stratum_certificate(_triple)`, `square_stratum_cert_eq_zero_iff` | any commutative ring; the `⟺` needs a domain; `\|U\| = 3` only |

**The mechanism, as R6 demands.**  The whole Polyphase file is *one* symmetry,
`z ↦ −z`:

```
    D_U(−z) = ∏_u (1 − α_u z)      (reflection = the global antipodal move)
    D_U(z)·D_U(−z) = ∏_u (1 − α_u² z²)   =   (A + zB)(A − zB) = A² − z²B².
```

Comparing the two readings of one product **is** the Pell identity, and it is
the determinant of item 56's matrix.  Grain is equivariance, reciprocity is
complementation, rigidity is the move (Pascal read as an affine function of one
point's value).  No item needed a prime, a characteristic, or the domain.

## 2 · Independent verification (outside the kernel)

Brute-force expansion over `ℚ`, random configurations:

* Pell identity `A² − yB² = ∏(1 − u²y)`: **2000/2000** exact, sizes 1–7.
* Parity separation (`A` = even `e_j`, `B` = odd `e_j`): **300/300**.
* Non-degeneracy: **0 of 2002** pair-free configurations of size `≥ 2` have
  proportional halves — against **126 of 1401** configurations that *do* contain
  an antipodal or repeated pair.  The hypothesis is therefore load-bearing, not
  decorative, and the Lean's sharpness witness (`oddHalf_gen_fullCells`) is the
  mechanism behind those 126.
* Grain **1000/1000**; reciprocity **1740/1740**; movability criterion
  **2000/2000**.
* Carry convolution **397/397** over `ℚ`, and both of item 68's forms
  **397/397** each; the `|U| = 3` expansions and the pairwise-sum determinant
  **388/388**; the square-stratum conclusion on **30/30 genuine solutions** of
  the condition over `𝔽₉₇`.
* Width-1 certificate identity **520/520** over `ℚ` (and B17's descent
  **520/520** alongside it); and on **40 genuine family members over `𝔽₉₇`** the
  certificate is constant across *all* choices of unpaired pair and both signs,
  equal to the level-down certificate — item 67a's fibre, confirmed.

## 3 · What formalizing changed in the reading

1. **The Pell identity needs no hypothesis at all.**  `CHAIN.md` B81 and paper
   49a/49c state it inside a "`|U| = 2t` pair-free" context.  The identity is
   unconditional and characteristic-free — pair-freeness enters *only* one step
   later, to make the folded locator squarefree.  Worth keeping separate: the
   *identity* is available at every stratum, including the degenerate ones,
   which is exactly what item 68's recursion needs when it descends into strata
   that are **not** pair-free.

2. **"Pair-free" must include distinctness.**  The non-degeneracy proof runs on
   `(α u)² ≠ (α v)²` for `u ≠ v`, i.e. *no two points equal or antipodal*.  The
   chain's phrasing ("no two elements antipodal") tacitly assumes the labelling
   injective; on `μ_n` that is free, but a stratum recursion that folds twice
   must re-establish it at each level, since the fold is exactly what merges
   antipodal pairs.

3. **The two horns of item 31 are the two ends of one pair.**  Cell-closed ⟹
   `B ≡ 0` (the band divides out, the certificate is blind); pair-free with
   `|U| ≥ 2` ⟹ `A`, `B` relatively prime (the band separates).  In Lean these
   are two theorems about the same object, which makes item 68's dichotomy a
   statement about *where between the two ends a stratum sits*, rather than a
   pair of unrelated cases.  The intermediate widths — the paper's open region —
   are precisely the configurations that are neither.

5. **One defect found and fixed by the build.**  `Chain/Stratum` re-proved
   `esymmOn_eq_zero_of_card_lt`, which already existed in `Chain/BinomialLine`;
   the duplicate name broke the root module.  Both copies are now gone and the
   lemma lives with the other basics in `Chain/Esymm`, together with
   `esymmOn_one_eq_sum` (`e_1` is the sum — paper 55's leaf end).  Worth
   recording as the library grows: the audit criterion "necessary — nothing
   redundant" is enforced by the module system only for *name* clashes, not for
   duplicated content.

4. **What is *not* proved, and should not be read as proved.**  The
   classification `E_o ∝ E_e ⟺ U =` (antipodal pairs) `+` (at most one point)
   is only proved in the direction the census uses (pair-free ⟹ not
   proportional); the converse needs splitting fields.  `Res(A,B) = ±∏(u+u')`
   (B81) and its valuation law are absent, as is the telescoping product
   `∏_b M_{U_b}` over levels and the pole/exception reading of B61.  Item 28's
   per-configuration `[P₀]` half (`V(T)` symmetric about `m/2`) is likewise
   absent — only the field-free counting half is formalized.  In
   `Chain/SquareStratum` the collapse is proved at `|U| = 3`, **not** for the
   general square stratum `t = a−2`: the general statement needs B81's
   resultant, which is absent.

## 4 · What `WidthOne` adds, and why it is the frontier's best case

Item 67a's `t = 1` bullet was `[P + M]` in the file; the *condition* half
(B17) was already Lean.  What is new is the **certificate** half, exactly:

```
    e_{2i+2}(T) = (−1)^{i+1}·e_{i+1}(P̄)  +  α_{u₁}α_{u₂}·(−1)^i·e_i(P̄).
```

Read it as the chain does: the unpaired pair reaches **only** the coefficient
`e_i(P̄)` that the family condition annihilates.  So on the family the pair is
invisible, `cert` is the level-down certificate, and **all `4·C(f,2)`
placements of the pair collide** — `cert_eq_of_family`.  That is the chain's
abundance mechanism as a theorem rather than a measurement, and it is the
`t = 1` answer to item 68's question ("how far does `⟨η(U), w⟩` move as `w`
ranges over `ν(U)^⊥`?"): at width 1 the odd half `ν` is a *scalar*, so it cannot
mix level-down coefficients, and the movement is zero.  Width `≥ 2` is open for
exactly the complementary reason — `Chain/Polyphase.polyphase_not_proportional`
says `ν` never degenerates back to a scalar multiple of `η` there.

## 5 · The convolution, and the open question in the library's own language

`Chain/Stratum` proves the one identity every stratum is a case of,

```
    e_j(T) = Σ_r w_r(P)·e_{j−2r}(U),      w_r(P) = (−1)^r e_r(πP),
```

in any commutative ring, for **any** carry word — no pair-freeness, no bound on
`t`.  Read at an odd pencil and its successor it *is* item 68's most economical
form: the family condition is `⟨ν(U), w(P)⟩ = 0` and the certificate is
`w_{(j+1)/2}(P) + ⟨η(U)_{≥2}, w(P)⟩`.  So the open question — *how far does the
second form move as `w` ranges over the kernel of the first* — is now a question
about two named Lean objects, and cannot drift as the prose is rewritten.  Both
ends are theorems: `t = 0` (`crystal_certificate`, no correction) and `t = 1`
(`Chain/WidthOne`, correction annihilated by the condition).

Both files carry a Lean-level non-vacuity witness, per the library's own audit
rule: a pair-free pair `{1,2}` over `ℚ` for the non-degeneracy theorem, and a
*solution* of the rung's condition — the sibling `(3,6,−2)`, pairwise sums
`9, 1, 4` — on which the collapse theorem concludes a nonzero certificate.

`Chain/SquareStratum` does the first genuinely non-degenerate case, `|U| = 3`:
the band leaves a `2 × 2` system, eliminating the shared unknown gives

```
    cert = −w_i(P)·(e₁e₂ − e₃)(U) = −w_i(P)·(u₁+u₂)(u₁+u₃)(u₂+u₃),
```

so **the sibling enters only through the product of its pairwise sums and the
child only through one window entry** — item 48b‴'s total collapse, with the
leftover named rather than dropped.  For a pair-free sibling in a domain that
factor is a unit, so `cert = 0 ⟺ w_i(P) = 0`.

## 6 · The odd-index restriction is now derived, not assumed

`Chain/Digital`'s B10 says an odd `C(m,j)` empties the family; its docstring
said the *Lucas step* — which `j` those are — "is not needed for the theorem
itself", and `STATUS.md` carried that as a gap.  `Chain/Lucas` closes it:

```
    C(m,j) odd  ⟺  every bit of j is a bit of m           (Lucas at p = 2)
    m = 2^r − 2 ⟹  C(m,j) odd ⟺ j even   (j ≤ m)          (the answer point)
```

so at the answer point **every even pencil is empty** (`even_family_empty`).
That matters beyond bookkeeping: B15's antipodal stratum, B17's descent,
`Chain/WidthOne` and `Chain/Stratum`'s two forms all restrict to odd `j`, and
the restriction was an assumption in the library until now.  At the prize
instance `m = 126 = 2^7 − 2`, so the surviving pencils are exactly the 63 odd
indices — checked against brute force for all `m < 200` and all `m = 2^r − 2`,
`r ≤ 11`.

## 7 · The digital theorem, exactly

`Chain/ClosedForm` proves paper 22 (B9) — the signless closed form in the
displacements `φ_c = α_c − 1`:

```
    e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν,     h_ν = e_ν(φ),
```

and isolates its `ν = 0` term.  That reorganizes B10: the congruence
`e_j(T) ≡ C(m,j)` is not a separate fact but this identity's **leading term**,
with every correction carrying a displacement — which is exactly what the
`𝔽₂`-point of a totally ramified domain kills.  The file re-derives
`Chain/Digital.digital_congruence` from it in five lines as a cross-check (two
independent proofs of one statement; the named theorem stays where it was).
Item 22's other half, the **Kummer subcube**, is proved too: `Chain/Lucas` now
carries Kummer at `p = 2` (`C(K+B,K)` odd ⟺ `K &&& B = 0`, the carry-free
condition, by halving), hence `C(m−ν, j−ν)` odd ⟺ `(j−ν) &&& (m−j) = 0` — a
mask fixed by `(m,j)` alone, so the live rows are a **subcube**.  At the prize's
equator (`m = 126`, `j = 63`) the mask is `111111`, leaving a *single* live row
— the sharp form of "the cascade is silent until level `j*`".

Checked outside the kernel: the closed form 3000/3000 over `ℚ`, and A12's grid
dictionary on all `(n,s)` with `n < 300` (45149/45149).

## 8 · The frontier statement, over the code's own field

`Chain/Census.binomial_line_graded` composes B6 (the binomial-line formula)
with the carry convolution.  For a rung-2 binomial line whose error support is
a graded configuration `T = P ⊎ U`, at the odd pencil `j = 2i+1`:

> **`S` is a witness ⟺ `Σ_r w_r(P)·e_{2(i−r)+1}(U) = 0`**, and then the
> **bad challenge is `−(w_{i+1}(P) + Σ_r w_r(P)·e_{2(i−r)+2}(U))`**.

That is item 68's pair of forms — `⟨ν(U), w(P)⟩` and
`w_{(j+1)/2}(P) + ⟨η(U)_{≥2}, w(P)⟩` — stated about the *code's own* bad
challenges rather than about symmetric functions.  Brute-forced end to end at
`(p, n, κ) = (97, 16, 4)`, `s = 6`, `m = 10`: **1185/1185** cases agree, 52 of
them genuine witnesses where the predicted certificate is exactly the unique
bad `γ` found by interpolation.

The census question is unchanged by this — it is now simply phrased in the
right variables: *how far does the second form move as `w(P)` ranges over the
kernel of the first, when `(P,U)` runs over actual configurations?*

## 9 · The certificate as a second moment

`Chain/Moments` proves items 47b–47d's reading, which was `[M] 525/525` in the
file and is now `[P]`.  With `w_c := e_{j−1}(T∖c)`:

```
    Σ_c α_c ·w_c = j·e_j(T) = 0          (first moment — the family condition)
    Σ_c α_c²·w_c = −(j+1)·e_{j+1}(T)     (second moment — the certificate)
```

Both rows are B25 (the balance identity); what turns the first into the second
is Pascal read on the family, `e_j(T∖c) = −α_c·e_{j−1}(T∖c)`.  The point the
chain draws from it: **the second row is the *fold* of the first** (`α_c ↦ α_c²`)
rather than an arbitrary next row — the tower appearing at the level of a single
configuration.  `ladder_two` is the `r = 2` ladder in ordered form (B25 twice),
so no binomial coefficient is divided by.

Item 47d's **antipodal annihilation** follows in three lines from those two
(`antipodal_annihilation`): on the family,

```
    Σ_{c≠c'} α_cα_{c'}(α_c + α_{c'})·e_{j−2}((T∖c)∖c') = −2(j²−1)·cert,
```

and the weight `α_c + α_{c'}` **vanishes exactly on antipodal pairs**
(`antipodal_term_eq_zero`) — so the cells contribute nothing to the certificate.
That is the abundance mechanism in its most elementary form, and it is the same
pairwise-sum invariant `Chain/SquareStratum` computes as a determinant.

The **ladder now holds at every `r`** (`deletionSum_eq`): peeling `r` weighted
points multiplies `e_{i+r}` by the falling factorial `(i+r)(i+r−1)⋯(i+1)`.  That
is CHAIN's `C(j,r)·e_j(T) = Σ_{|S|=r}α^S·e_{j−r}(T∖S)` with the `r!` counting
orderings kept explicit — division-free, so it holds in any commutative ring;
`balance` is its `r = 1` case and `ladder_two` its `r = 2` shape (cross-checked
in-file by unfolding the recursion).

Checked outside the kernel over `𝔽₉₇`: the general ladder 600/600 for `r ≤ 4`,
the `r = 2` form 4000/4000 unconditionally, the second moment 984/984 and the
annihilation identity 2433/2433 on genuine family members.

## 10 · B81's pairwise sums, without resultants

CHAIN B81 states the obstruction as `Res(A,B) = ±∏_{u<u'}(u+u')`.  Formalizing
a resultant is a large project; the *mechanism* behind that formula needs none.
On the monic locator `V_U(X) = ∏(X − α_u)`, evaluating the polyphase split at a
point and at its antipode and subtracting gives, for every `u ∈ U`,

```
    2·α_u·B(α_u²) = −V_U(−α_u) = (−1)^{|U|+1}·∏_{u'∈U}(α_u + α_{u'}),
```

which is the resultant's product formula **root by root** — exactly the factors
the resultant would multiply.  Pair-freeness makes each factor nonzero, so
neither half vanishes at any folded point (`oddHalf_eval_ne_zero`,
`evenHalf_eval_ne_zero`): CHAIN's *"a common root of `A,B` would force an
antipodal pair"*, now with its value.  Checked over `𝔽₉₇`: the evaluation
3000/3000, the non-vanishing 2929/2929.

What is still absent is the resultant **as an object** (and B81's valuation law
`v_𝔮(Res) = Σ 2^{v₂(Δ)}`), which is what a genuine `Polynomial.resultant`
development would add.

## 11 · Next formalizable steps, in the paper's order

* **B81's resultant** — `Res(A,B) = ±∏_{u<u'}(u + u')` for general `t`, the
  width-`t` generalization of the `|U| = 3` determinant proved here.  This is
  the first item on this line that needs mathlib's resultant machinery.
* **The general square stratum** `t = a−2` — the `|U| = 3` case is done; the
  general one is an `(a−1) × (a−1)` elimination whose determinant is the
  resultant whose *values* are now available.
* **The counting halves** — `XiOneRecursion` and the census bijections, still
  stated-not-proved.
* **B81's resultant** at general `t` (the `|U| = 3` case is done), and with it
  the general square stratum `t = a−2`.
