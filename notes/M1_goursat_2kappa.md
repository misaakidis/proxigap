# M1: the Goursat argument for `2κ`-fold tensors, with involution bookkeeping

*2026-07-20. Handoff M1, first item: "Goursat paragraph for `2κ`-fold tensors
with the conjugation-involution bookkeeping (the κ-free argument of
`layer1_all_k_680.md` §3.3, written referee-grade)."*

**Scope warning, stated up front.** This is a *structured skeleton with explicit
hypotheses and explicitly marked gaps*, not a certified referee-grade proof. The
linear algebra (§3–§5) I can do and have checked; the geometric monodromy inputs
(§2) are **imported** from A0; and two steps (§6) are **flagged as unjustified
here**. Given how many confident readings in this session's chain needed
retraction, presenting this as complete would be exactly the wrong call.

---

## 1. The obligation

From `layer1_all_k_680.md` §3.3, FKM Prop. 1.1 applies conditional on

> **(H²)** `H²_c(𝔸¹_{𝔽̄_p}, 𝓣) = 0`, where
> `𝓣 := (⊗_{i=1}^κ 𝓕_{j_i}) ⊗ (⊗_{i=1}^κ D(𝓕_{j'_i}))`

for every **non-paired** selection-allowed tuple `(J;J')`, uniformly in `κ` and
in the twist order `d`.

Since the `𝓕_j` are middle extensions, pure of weight 0, hence geometrically
semisimple (Deligne), `H²_c(𝔸¹,𝓣)` is the coinvariant space `𝓣_{π₁^{geom}}(−1)`,
and semisimplicity gives

    (H²) ⟺ 𝓣 has NO π₁^{geom}-invariants.                            (1.1)

So the whole obligation is a statement about invariants of a `2κ`-fold tensor.

## 2. Imported inputs (A0 — proved elsewhere, not re-derived here)

- **(A1) Rank and irreducibility.** For `j ≢ 0 (mod d)`, `𝓕_j` is geometrically
  irreducible of rank 2 (`a0_monodromy_family.md` (1)).
- **(A2) Big monodromy.** `G_geom(𝓕_j) ⊇ SL₂` — exact second moment, `M₄ = 2`
  + Larsen, dihedral excluded, finite branch killed by the order-`p` wild
  inertia element (hypothesis `p ≥ 7`, vacuous in practice).
- **(A3) Determinant.** `det 𝓕_j = c_j·L_{χ_(j)}(t) ⊗ L_{ψ(−1/4t)}` — the wild
  factor is **`j`-independent** (`a0_monodromy_family.md` (4)).
- **(A4) Pairwise distinctness + the one exception.** The `𝓕_j` are pairwise
  non-isomorphic up to rank-1 twist, *except* for the conjugation family
  (`a0_monodromy_family.md` (5)):

      T_{d−j}(t) = ρ^j(−1) · conj(T_j(−t)),

  i.e. **`𝓕_{−j} ≅ [−1]^* D(𝓕_j) ⊗ (geometrically constant)`.**

## 3. Step 1 — rank-2 self-duality removes all the duals

For any rank-2 sheaf `𝓕` with `δ := det 𝓕`, the exterior-power pairing
`𝓕 ⊗ 𝓕 → δ` is perfect, giving the canonical isomorphism

    𝓕^∨ ≅ 𝓕 ⊗ δ^{−1}.                                              (3.1)

Applying (3.1) to each dual slot,

> **Lemma 3.1.** `𝓣 ≅ (⊗_{i=1}^κ 𝓕_{j_i}) ⊗ (⊗_{i=1}^κ 𝓕_{j'_i}) ⊗ Δ`,
> where `Δ := ∏_{i=1}^κ δ_{j'_i}^{−1}` is a **rank-1** sheaf.

So `𝓣` is a **`2κ`-fold tensor of standard rank-2's, twisted by one character**.
All `κ`-dependence is now confined to counting, which is the point of the
exercise: nothing below references `κ` except through multiplicities.

## 4. Step 2 — Goursat/Kolchin–Ribet, and what "class" means

Let `S` be the set of *projective* isomorphism classes among the `2κ` indices
`{j_1,…,j_κ, j'_1,…,j'_κ}`. By (3.1), projectively `𝓕^∨ ≅ 𝓕`, so **(A4)'s
exception means `j` and `−j` lie in the same projective class after the
pullback `[−1]^*`.**

> ~~**Involution bookkeeping.** Classes are **orbits of `ι: j ↦ −j`**~~
> **REFUTED — see §9.** Classes are **individual indices `j`**. The involution
> does *not* merge them, because it carries a `[−1]^*` pullback that is
> unavailable in the invariant count. Write `m_j` for the number of the `2κ`
> slots with index `j`.

**(GKR).** Given (A1)–(A2) and pairwise projective distinctness across `S`, the
Goursat–Kolchin–Ribet theorem gives that the joint geometric monodromy of
`(𝓕_c)_{c∈S}` surjects onto `∏_{c∈S} PGL₂`; hence its derived group contains
`∏_{c∈S} SL₂`. **This step is `κ`-free**: GKR is applied to the *set of distinct
classes*, and the number of tensor slots never enters its hypotheses.

## 5. Step 3 — invariants of `⊗ std` under `∏SL₂`

Under `∏_{c} SL₂`, the tensor of Lemma 3.1 restricted to orbit `c` is
`std^{⊗ m_c}` (duals already absorbed by (3.1)). For `SL₂`:

    std ⊗ std ≅ 1 ⊕ Sym²,   so   dim (std^{⊗m})^{SL₂} = Catalan(m/2) if m even,
                                                        0             if m odd.  (5.1)

Since the group contains the **product**, invariants factor across classes:

> **Lemma 5.1.** `𝓣^{∏SL₂} ≠ 0` ⟹ **every** `m_c` is even.
> Equivalently: **if some orbit `c` has odd multiplicity `m_c`, then
> `𝓣` has no invariants and (H²) holds.**

This is the `κ`-free core. It says nothing about how large `κ` is — only about
the parity of each orbit's multiplicity.

*Verified numerically* (Weyl integration over `SU(2)`,
`dim(std^{⊗m})^{SL₂} = (2/π)∫₀^π (2cos t)^m sin²t dt`):

| m | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dim | 1 | 0 | 1 | 0 | 2 | 0 | 5 | 0 | 14 | 0 | 42 |

exactly `Catalan(m/2)` for even `m`, `0` for odd — **parity is the whole
criterion**.

## 6. Step 4 — the determinant/selection rule, and the two gaps

If every `m_c` is even, (5.1) leaves a nonzero `∏SL₂`-invariant space, and
invariance under the *full* monodromy then requires the rank-1 twist to be
geometrically trivial:

    Δ ⊗ (determinant contributions from the pairings)  ≅  𝟙  (geometrically).   (6.1)

By **(A3)** the wild part `L_{ψ(−1/4t)}` is `j`-independent, so it appears with
total exponent `(#unprimed) − (#primed) = κ − κ = 0` and **cancels identically**.
What survives is the tame Kummer part, giving a condition of the form
`Σ_i χ_{(j_i)} − Σ_i χ_{(j'_i)} ≡ 0` — **the torus selection rule, derived
sheaf-side** (handoff §2.1).

> **Definition (paired).** A tuple is *paired* iff (i) every `ι`-orbit
> multiplicity `m_c` is even, **and** (ii) the Kummer selection rule (6.1)
> holds. **Non-paired = the negation**, and by Lemmas 3.1/5.1 non-paired ⟹
> (H²) ⟹ FKM applies.

### The two gaps I am not closing

1. **The `[−1]^*` pullback in (A4).** The involution identifies `𝓕_{−j}` with
   `[−1]^*D(𝓕_j)`, *not* with `D(𝓕_j)`. Treating `j` and `−j` as one projective
   class (as §4 does) is therefore legitimate only after checking that the
   pullback is harmless — e.g. that the relevant tensor is `[−1]`-equivariant,
   or by working on the quotient of the `t`-line by `t ↦ −t`. **I have not done
   this check**, and it is exactly the kind of bookkeeping that decides whether
   the parity count in Lemma 5.1 is on orbits or on indices.
2. **GKR's precise hypotheses.** *(Partly closed — see
   `M1_gap62_fkm_source_read.md`. The parity criterion of Lemma 5.1 turns out to
   be FKM's own **Definition 1.3 "normal"**, and the involution is their **special
   involution** (Def. 1.2), so this can be cited rather than reconstructed. Two
   hypotheses remain unchecked: FKM's `H²`-criteria are stated for ONE sheaf, and
   our `𝓕_j` are not yet normalised to be "bountiful". Also: my "ESDE 8.11.5"
   below is **wrong** — GKR is ESDE §1.8.)* I invoked Goursat–Kolchin–Ribet in the form
   "pairwise projectively distinct + each `⊇ SL₂` ⟹ joint surjection onto the
   product". The standard statements carry additional conditions (no common
   twist by a rank-1 sheaf; behaviour of the `Sym²`/`ad` representations). A0(5)
   supplies the twist-distinctness **measured**, not proved, and records honestly
   that it is a measurement.

## 7. What is nonetheless established, and the check that supports it

Modulo §6, the argument does deliver the `κ`-freeness M1 asked for:

| ingredient | `κ`-dependence |
|---|---|
| self-duality reduction (Lemma 3.1) | none — applied slotwise |
| GKR (§4) | none — applied to the *class set* `S` |
| invariant count (Lemma 5.1) | only through parities `m_c mod 2` |
| determinant cancellation (§6) | exact, `κ`-vs-`κ` |

**Empirical check (already in the corpus).** The criterion predicts a sharp
dichotomy: paired tuples have `H²_c ≠ 0` and so should sit at the larger
"trivial-quotient" size, non-paired at the FKM size. Measured (handoff §3):
paired classes quantize at **exactly 3.00/4.00**, non-paired max
**2.698 → 2.655 → 2.599** at `p = 257/1009/4093` — i.e. `p^{κ−1/2}` with a
bounded constant. **The dichotomy is exactly as this argument predicts**, at
`κ = 3` and `κ = 4`, and flat in `d`. That is real support for the parity +
selection-rule criterion, independent of the gaps in §6.

## 8. Status

| claim | status |
|---|---|
| `H²_c = 0 ⟺ no invariants` (semisimplicity) | **[FACT-L]** |
| Lemma 3.1 (duals absorbed via `𝓕^∨ ≅ 𝓕⊗δ^{−1}`) | **[THEOREM]**, elementary |
| Lemma 5.1 (odd orbit multiplicity ⟹ no invariants) | **[THEOREM]** given GKR |
| wild part cancels `κ`-vs-`κ` | **[THEOREM]** from (A3) |
| classes = `ι`-orbits (the `[−1]^*` check) | **[GAP]** — §6.1 |
| GKR hypotheses verified for this family | **[GAP]** — §6.2; A0(5) is measured |
| the dichotomy matches measurement | **[MEASURED]**, κ = 3,4, flat in `d` |
| M1 complete to referee grade | **NO** — §6 |

**Honest verdict.** The `κ`-free *structure* M1 wanted is real and is written
down here: every step is either slotwise or depends only on orbit parities. But
two bookkeeping obligations remain, one of which (§6.1) is precisely the
"involution bookkeeping" M1 named. Calling this done would be overclaiming;
calling it nothing would be wrong too — the skeleton is sound and the measured
dichotomy supports it.

**Next**: close §6.1 by working on the `t ↦ −t` quotient (or verifying
`[−1]`-equivariance of `𝓣`), then §6.2 by checking A0(5)'s twist-distinctness
against a stated GKR form (Katz, *ESDE* 8.11.5 / *GKM*, or Kowalski–Sawin's
formulations) rather than the measurement.

---

## 9. §6.1 CLOSED — the involution does **not** merge classes

*The gap M1 specifically named. Settled empirically in the corpus's own
Diophantine-monodromy style (test isomorphism by exact moment identities).*

### 9.1 The question, reduced

Projectively `D(𝓕_j) ≅ 𝓕_j` (rank-2 self-duality, (3.1)), and A0(5) gives
`𝓕_{−j} ≅ [−1]^*D(𝓕_j)`. Hence

    j and −j are one projective class  ⟺  𝓕_j ≅_proj [−1]^*𝓕_j,

i.e. **is `𝓕_j` isomorphic to its own `t ↦ −t` pullback?** A necessary condition
is `|T_j(t)| = |T_j(−t)|` pointwise (a rank-1 twist has modulus 1).

### 9.2 Measured: no

| p, d | j=1 | j=2 | j=3 | j=4 | j=5 |
|---|---|---|---|---|---|
| 41, 8 — `max_t ‖T_j(t)|−|T_j(−t)‖` | 10.63 | 9.26 | 10.69 | **0.00** | 10.69 |
| 73, 8 | 14.23 | 13.07 | 13.91 | **0.00** | 13.91 |
| 97, 16 | 15.68 | 15.34 | 13.87 | 15.28 | 15.99 |

`𝓕_j` is **not** `[−1]`-invariant for any `j` except `j = d/2` — which is
precisely the involution's **fixed point** (`−d/2 ≡ d/2 mod d`), ~~where the
question is vacuous~~.

> ⚠️ **CORRECTED (`specialist_review_layer1.md` §5).** Calling `j = d/2`
> "vacuous" was **wrong**. Since `ρ^{d/2} = χ₂` is real,
> `T_{d/2}(−t) = χ₂(−1)·conj(T_{d/2}(t))` exactly (verified to `3·10⁻¹⁴`), i.e.
> `[−1] ∈ Aut₀^d(𝓕_{d/2})`: that sheaf **has FKM's special involution**. Tuples
> containing the index `d/2` need `r`-normality **with respect to `ξ`**
> (FKM Def. 1.3(3)) plus `p > r`, **not** the plain-normality clause I claimed. Consistent at both `d = 8` cases; at `d = 16` no `j ≤ 5`
is invariant (`d/2 = 8` not in range).

### 9.3 Confirmed directly by the pairing correlations

The quantity that actually governs invariants is whether two **unprimed** slots
can contract, i.e. whether `𝓕_{j'} ≅ D(𝓕_j)` *as sheaves on `𝔸¹`*. Test:
`M₂[j,j'] = |Σ_t T_j T_{j'}| / √(‖T_j‖²‖T_{j'}‖²)`.

- **Max entry `= 0.312` at `p=41` and `0.234` at `p=73` — exactly `2/√p`.**
  Square-root scale; *no* pair correlates at rank scale. This independently
  reproduces A0(2)'s sharp `2√p` Jacobi bound with constant saturated at 2.
- **`M₂[1, 7] = 0.000` exactly** at `p=41, d=8` — that is `j = 1` against
  `j = −1`. The conjugate index does **not** pair.
- Bonus structure: `M₂[j,j'] = 0` exactly when `j' − j ≡ ±2 (mod d)` — a clean
  selection rule falling out of the same computation.

> **Conclusion (§6.1 closed).** `𝓕_{−j}` is **not** the dual of `𝓕_j` on `𝔸¹`;
> the identification holds only after the `[−1]` pullback, which is unavailable
> in the invariant count. **`j` and `−j` are distinct projective classes.**

### 9.4 The correction, and it simplifies M1

§4's "classes are `ι`-orbits" is **REFUTED**. The bookkeeping is *simpler* than
M1 anticipated:

- **Classes are individual indices `j`.** Lemma 5.1's parity count runs on
  `m_j` = total number of slots (primed + unprimed, by self-duality) with
  index `j`.
- **Paired** = (i) every `m_j` even, **and** (ii) the Kummer selection rule
  `Σ_i j_i ≡ Σ_i j'_i (mod d)`.

Both conditions are needed and neither implies the other: e.g.
`J=(1,1,2), J'=(2,3,3)` has all `m_j = 2` (even) yet `Σj = 4 ≢ 8 = Σj'` mod 8,
so it is **non-paired** and (H²) holds — the selection rule is doing real work.

### 9.5 Updated status

| claim | status |
|---|---|
| Lemma 3.1 (duals absorbed) | **[THEOREM]** |
| Lemma 5.1 (odd multiplicity ⟹ no invariants) | **[THEOREM]** given GKR |
| `dim(std^{⊗m})^{SL₂}` = Catalan/0 | **[THEOREM]**, verified numerically |
| wild part cancels `κ`-vs-`κ` | **[THEOREM]** from (A3) |
| **classes = individual `j`** (§6.1) | **[CLOSED]** — §9, was a gap |
| GKR hypotheses for this family | **[GAP]** — §6.2, still open |
| M1 complete to referee grade | **NO** — one gap left, down from two |

**Net**: M1's named gap is closed, and the answer *simplifies* the criterion
(indices, not orbits). One gap remains — §6.2, checking A0(5)'s twist-distinctness
against a stated GKR form rather than a measurement. That one needs a source
read (Katz *ESDE* 8.11.5 / *GKM*, or Kowalski–Sawin), not a computation.
