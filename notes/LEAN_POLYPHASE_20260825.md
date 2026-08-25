# The polyphase round, in Lean — `CHAIN_PAPER` 27, 28, 31, 48b″, 49a/49b/49c, 53, 56, 67a(`t=1`)

*2026-08-25.  A formalization round (it follows R487 in the round stream but
adds no new mathematics of its own): `terminal-lean` now machine-checks the
algebra `CHAIN_PAPER.md` uses at its live frontier — item 68's "most economical
form", which is stated in terms of a carry word's two polyphase halves — together
with the one stratum where the chain's fibre mechanism is understood (item 67a,
`t = 1`).  Three new modules, `TerminalLean/Chain/Polyphase.lean`,
`TerminalLean/Chain/Symmetry.lean` and `TerminalLean/Chain/WidthOne.lean`;
`lake build` clean at **3021 jobs, 0 sorries, 0 warnings**, every theorem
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

4. **What is *not* proved, and should not be read as proved.**  The
   classification `E_o ∝ E_e ⟺ U =` (antipodal pairs) `+` (at most one point)
   is only proved in the direction the census uses (pair-free ⟹ not
   proportional); the converse needs splitting fields.  `Res(A,B) = ±∏(u+u')`
   (B81) and its valuation law are absent, as is the telescoping product
   `∏_b M_{U_b}` over levels and the pole/exception reading of B61.  Item 28's
   per-configuration `[P₀]` half (`V(T)` symmetric about `m/2`) is likewise
   absent — only the field-free counting half is formalized.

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

## 5 · Next formalizable steps, in the paper's order

* **48b‴'s square stratum** — `cert = g_{s+1}` independent of the sibling.  The
  determinant that forces it is now available (`det_transferMatrix_gen`).
* **B81's resultant** — `Res(A,B) = ±∏_{u<u'}(u + u')`, the width-`t`
  generalization of `ε_1`.  Mathlib has `Polynomial.resultant`-adjacent
  machinery; this is the first item here that needs it.
