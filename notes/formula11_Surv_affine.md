# Formula 11 lifts: Surv is `+1⁶`-closed of size ≤ 6

**Date:** 2026-07-26
**Status:** **[MEASURED]** full windows `n=16,32,64`; structural lemma on global flip; gate = prove `|Surv| = O(1)` then bound `#w`.
**Scripts:** `experiments/formula11_Nprime_structure.py`

---

## Setup (Formula 11 branch (ii))

A level-`(n/2)` sum-collision is an unordered pair `{U, V}` of distinct 3-multisets in
`μ_{n/2}` with `Σ U = Σ V`.  Fix square-root references `r_i² = U_i`, `s_j² = V_j` in `μ_n`.
A sign pattern `ε ∈ 𝔽₂⁶` survives when

```text
Σ_{i=1}^3 (−1)^{ε_i} r_i  =  Σ_{j=1}^3 (−1)^{ε_{3+j}} s_j  in 𝔽_p.
```

Write `Surv(U,V) ⊂ 𝔽₂⁶` for the solution set.  Formula 11 says

```text
Exc = O(n²) + Σ_{{U,V}} Θ(|Surv(U,V)|),
```

with the `O(n²)` from branch `(i)` (`A²=B²`, bounded by `Z₃ ≤ n²`) unconditional.

---

## Lemma (global flip) `[THM]`

> `Surv` is invariant under `ε ↦ ε + 1⁶`.
> Hence `|Surv|` is even, and `Surv` is a union of cosets of `⟨1⁶⟩`.

**Proof.** Negating all six square roots multiplies both sides by `−1`. □

---

## Lemma (affine when size 2 or 4) `[THM]`

> If `|Surv| ∈ {2, 4}` and `Surv` is `+1⁶`-closed, then `Surv` is an affine coset
> (dimension 1 or 2, direction space containing `1⁶`).

**Proof.** Size 2: one coset of `⟨1⁶⟩`.  Size 4: two cosets of `⟨1⁶⟩` form a single coset of a
2-dimensional subspace. □

Size 6 (= three cosets of `⟨1⁶⟩`) is **not** forced to be affine — and empirically is not.

---

## Measurement `[MEASURED, full windows]`

| n | `#w` tested | `|Surv|=2` | `=4` | `=6` | `>6` | max | `+1⁶`-closed | affine |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 8 | 0 | 0 | **0** | 2 | 100% | 100% |
| 32 | 160 | 128 | 32 | 0 | **0** | 4 | 100% | 100% |
| 64 | 896 | 480 | 352 | 64 | **0** | 6 | 100% | 832/896 (all failures are size 6) |

Dim-1 direction is always `1⁶`.  Dim-2 occurs only when `U` or `V` has a repeated entry
(necessary, not sufficient).

**N′ correlation is weak:** both sizes 2 and 4 appear across several `v_{(x+1)}` values.  Do not
route the dimension through Theorem N′.

**Off-window:** at `n=32`, primes below `n²` already produce `|Surv|=6` (e.g. `p=97,449`).
Above `4n²` the sampled primes had no branch-(ii) collisions.  So size 6 is not a window
artifact; the window may still cap the *number* of `w`-collisions.

---

## Corrected D1 reading

Brainstorm D1 asked: *are surviving ε-sets affine cosets predicted by N′?*

| sub-question | answer |
|---|---|
| Affine always? | **No** — size-6 counterexamples at `n=64` (`p=7937`, …) |
| Unstructured chaos? | **No** — always `+1⁶`-closed, `|Surv| ∈ {2,4,6}` |
| N′ predicts size? | **No** useful correlation |
| Useful `𝔽₂` content? | **Yes** — global flip + bounded size |

The kill condition (“unstructured”) is **not** met.  The hope “N′ selects a coset” **is** killed.
What survives is better: a uniform `O(1)` bound on `|Surv|`.

---

## Reduced gate

> **Conjecture S_O(1).** `|Surv(U,V)| ≤ C` for an absolute constant `C` (measured `C = 6` at
> `n ≤ 64`; safe target `C = 8` or `C = 16`).

Then

```text
Exc = O(n²) + O( # of level-(n/2) sum-collisions ).
```

**Second gate:** bound `#w`, the number of sum-collisions of 3-multisets in `μ_{n/2}` at primes
`p ∈ [n², 4n²] = [4m², 16m²]` where `m = n/2`.  This is the Exc-problem for `μ_m` **above**
its own window floor `m²`.  Measured `#w = Θ(n)` per prime (32–64 at `n=64`).

### Toward proving `|Surv| ≤ 8`

```text
|Surv| = Σ_t |L_U^{-1}(t)| · |L_V^{-1}(t)|,
       L_U(ε) = Σ_{i=1}^3 (−1)^{ε_i} r_i.
```

**Fibre lemma (elementary).** Two distinct sign patterns give the same `L`-value iff a
proper signed subsum of `{r_1,r_2,r_3}` vanishes:
- differ in one coordinate ⇒ `2r_i = 0` ⇒ impossible in `𝔽_p^*`;
- differ in two ⇒ `r_i = ± r_j`;
- differ in three ⇒ `r_1±r_2±r_3 = 0`.

Hence fibres have size `1` or `2` except for multiply-degenerate triples (e.g. `r_1=r_2=r_3`),
which give fibre `3`.  **[MEASURED]** on all window branch-(ii) sides at `n≤64`: max fibre
`≤ 2`, and no triple-equal side occurs.

**Consequence.** With max fibre `≤ 2`,
```text
|Surv| ≤ 4 · |im L_U ∩ im L_V|.
```
The intersection is `±`-closed.  Measured `|Surv| ≤ 6` forces `|im ∩ im| ≤ 4` with mixed
fibre sizes (e.g. shared fibres of sizes `1,2,2,1`).  Proving `|im L_U ∩ im L_V| ≤ 4`
(or the weighted sum `≤ 8`) under the single constraint `Σ U = Σ V` closes Conjecture S_O(1).

`L_U` takes at most 8 values.  Casework on the vanishing-subsum dictionary above — restricted
to `r_i ∈ μ_n` — is the planned writeup.

---

## Relation to the MDS collision code

`collision_code_MDS.md`: the Hamming metric on the `[n,n−2,3]` code `C` overcounts collisions
by `10¹²–10²⁰`.  Formula 11's `Surv ⊂ 𝔽₂⁶` is the *right* finite coding object for the fold —
6 bits, not `n` symbols.

---

## Files

- `experiments/formula11_Nprime_structure.py`
- `notes/exc_as_a_newton_fibre_count.md` §7
- `notes/collision_code_MDS.md`
- `notes/BRAINSTORM_2026-07-26_postmerge.md` D1
