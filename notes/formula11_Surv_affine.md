# Formula 11 lifts: Surv is `+1⁶`-closed of size ≤ 6

**Date:** 2026-07-26
**Status:** **[THM]** Theorem S₄-generic + Theorem S₁₆ (`|Surv| ≤ 16` under fibre `≤ 2`); measured max 6.
  Remaining Formula 11 gate: bound `#w` at `p ≥ 4(n/2)²`.
**Scripts:** `experiments/formula11_Nprime_structure.py`, `experiments/formula11_Surv_quartic.py`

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

## Theorem S₄-generic `[THM]`

> Let `r, s ∈ 𝔽_p³` be **generic** (no `r_i = ± r_j`, no signed sum zero; likewise for `s`)
> with `Σ r_i² = Σ s_j²` and `{r_i²} ≠ {s_j²}` as multisets.  Then
> ```text
> |im L_r ∩ im L_s| ≤ 4,     hence     |Surv(r,s)| ≤ 4.
> ```

### Proof

Write `A_i = r_i²`, `e_1 = Σ A_i`, `e_2 = Σ_{i<j} A_i A_j`, `e_3 = A_1 A_2 A_3`, and let
```text
Q_{(e₂,e₃)}(w) = ∏ (w − (ε₁ r₁ + ε₂ r₂ + ε₃ r₃)²)
```
be the monic quartic on the four `L²`-values (the eight `L`-values come in `±` pairs).  Expanding
via the elementary identity for `∏_{ε,δ}(x − (a+εb+δc))` and reducing gives
```text
Q = w⁴ − 4 e₁ w³ + (6 e₁² − 8 e₂) w² − 4(e₁³ − 4 e₁ e₂ + 16 e₃) w + (e₁² − 4 e₂)².
```
(Verified by direct expansion / coefficient matching; script in session.)

Now take two triples with the **same** `e₁` and parameters `(e₂,e₃) ≠ (f₂,f₃)`.  Their quartics
`Q₁, Q₂` have the same `w⁴` and `w³` coefficients, so
```text
Q₁ − Q₂ = −8 [ Δ₂ w² + (−2 e₁ Δ₂ + 8 Δ₃) w + Δ₂ (e₁² − 2(e₂+f₂)) ],
```
with `Δ₂ = e₂−f₂`, `Δ₃ = e₃−f₃`.

- If `Δ₂ = 0` then `Δ₃ ≠ 0` and `Q₁−Q₂ = −64 Δ₃ w`, so common roots satisfy `w = 0`: at most one
  shared `L²`-value, hence `|im ∩ im| ≤ 2`.
- If `Δ₂ ≠ 0` then every common root satisfies the **quadratic**
  `D(w) = w² + (−2 e₁ + 8 Δ₃/Δ₂) w + (e₁² − 2(e₂+f₂)) = 0`, hence at most two shared
  `L²`-values, hence `|im ∩ im| ≤ 4`.

If `Q₁ = Q₂` then `(e₂,e₃) = (f₂,f₃)`, so `{A_i}` and `{A'_i}` are roots of the same cubic
`X³ − e₁ X² + e₂ X − e₃` and therefore equal as multisets — excluded by hypothesis.

For generic triples all `L`-fibres have size 1, so `|Surv| = |im ∩ im| ≤ 4`. □

**Corollary.** In Formula 11 branch (ii), every **both-generic** sum-collision contributes
`|Surv| ∈ {2,4}`.  Matches the full-window census at `n ≤ 64` (448 size-2 and 224 size-4
both-generic at `n=64`; never larger).

---

## Degenerate cases (remaining for S_O(1))

When one side has `r_i = r_j` (the only degeneracy observed in-window), fibres of size 2 appear
and `|Surv|` can reach **6**:
```text
shared fibre-size pairs  ((1,1),(1,1),(1,2),(1,2))   ⟹   |Surv| = 6.
```
Both-degenerate and `sum0` patterns do **not** occur in the window census.  Off-window (`p < n²`)
also produces size 6, still no size `> 6` in samples.

**Remaining gate for Conjecture S_O(1):** prove that a one-sided equality-degeneracy still gives
`|Surv| ≤ 6` (or `≤ 8`), by the same quartic comparison after accounting for fibre multiplicities.
Measured max fibre is `2`; with `|im ∩ im| ≤ 4` the crude bound `|Surv| ≤ 4 · 2 · 2 = 16` is
already `O(1)` — enough for the Exc decomposition, with room to sharpen.

### Crude theorem already enough `[THM]`

> **Theorem S₁₆.** If both sides have max `L`-fibre `≤ 2` and the square-multisets are distinct
> with equal sum, then `|Surv| ≤ 16`.

**Proof.** Theorem S₄-generic's quartic argument never used genericity: it bounds
`|L²(r) ∩ L²(s)| ≤ 2`, hence `|im L_r ∩ im L_s| ≤ 4`.  With fibres `≤ 2`,
`|Surv| = Σ_t |f_r(t)||f_s(t)| ≤ 4 · 2 · 2 = 16`. □

Genericity of colliding sides (max fibre `≤ 2`) holds on all window data at `n ≤ 64` and follows
from the elementary fibre lemma unless a triple is multiply degenerate (`r_1 = r_2 = r_3` or
stacked vanishing subsums).  Excluding triple-equality in branch (ii) is a short case check
(`3a = Σ V` with `V ≠ {a,a,a}` in `μ_{n/2}` forces a 3-term relation on a smaller subgroup).

**Net for Formula 11:**
```text
Exc = O(n²) + O( # of level-(n/2) sum-collisions ),
```
with an absolute implied constant (≤ 16 per `w`-collision).  The only remaining general-`n` gate on
this route is the bound on `#w`.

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
