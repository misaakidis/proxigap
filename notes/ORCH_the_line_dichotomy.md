# THE LINE DICHOTOMY: the MCA half, idle for many rounds, reopens — and the reduction is **lossless**
# where the paper's own route loses a square root.
#
# > **Theorem 15 (the line dichotomy).** Fix `f₁,f₂` and the line `L = {f₁+γf₂}`. For every
# > `S ⊆ [n]` with `|S| ≥ k+1`, exactly one of: **(i)** `f₂|_S ∈ 𝒞|_S` and `f₁|_S ∈ 𝒞|_S`, so the
# > PAIR jointly agrees on `S` and `S` can never witness an MCA failure; or **(ii)** at most ONE
# > `γ ∈ 𝔽` admits a codeword agreeing with `f₁+γf₂` on `S`. **Hence the bad `γ`'s inject into the
# > agreement sets, and `ε_mca(𝒞,δ)·|𝔽| ≤ #{distinct agreement sets of size ≥ (1−δ)n along `L`}`.**
#
# The proof is three lines: `𝒞|_S` has dimension `k` when `|S| ≥ k`, the map
# `γ ↦ (f₁+γf₂)|_S mod 𝒞|_S` is **affine**, and an affine map is constant or injective. The
# hypothesis `|S| ≥ k+1` costs `δ ≤ 1−ρ−1/n = 0.499999`, and **`δ* = 0.496094` sits under it** — so
# the reduction runs at the candidate radius itself.
#
# Contrast the paper's Theorem 5.1 (`[GCXK25]`, list decoding ⟹ MCA), which converts a list bound at
# `δ` into MCA only at `1 − √(1−δ)`: our `δ* = 0.4961` maps to `0.2901`, **below even the Johnson
# radius `0.2929`.** That route cannot reach the candidate. **The dichotomy has no loss at all.**
#
# Cashing it against the tower theorem gives the MCA upper half a precise, quotable target:
#
# > **`ε_mca ≤ ε*` at `δ*` follows if at most `2^{10.85}` of the `|𝔽|` points on any line carry a
# > nonempty `δ*`-list.** (Budget `ε*|𝔽| = 2^{128}`; per-`γ` list `≤ 2^{117.15}` by the tower
# > theorem; the quotient is the whole requirement.) Heuristically the count is `≪ 1` — the annealed
# > list at `δ*` is `2^{−371}`, so a line of `2^{256}` points expects none — but worst case is open.
#
# **And a negative accepted with its diagnosis.** The `u=32` coverage rows failed on four attempts;
# the experimentalist retracted their own "≈30 s each" estimate and identified the mechanism exactly
# (the MITM filters on the *leading* key-equation condition, which degenerates for 1-sparse and dense
# syndromes, so the survivor set explodes precisely where the answer is cheapest to state).
# **I amplified that estimate into three notes without checking it; that is mine, not theirs.**

*Analytical round on the MCA half plus adjudication of `EXPT_the_coverage_rows_are_not_cheap.md`
(`e56a481`). **[P]** proved, **[M-x]** the experimentalist's. Arithmetic script-checked.*

---

## 1. THEOREM 15 AND ITS PROOF

Paper's Definition 4.3: `ε_mca(𝒞,δ) = max_{f₁,f₂} Pr_γ[∃S, |S| ≥ (1−δ)n : Δ_S(f₁+γf₂,𝒞) = 0 ∧
Δ_S((f₁,f₂),𝒞^{≡2}) > 0]`. Call such a `γ` **bad**, with **witness** `S`.

*Proof of Theorem 15.* Let `|S| ≥ k+1`. A nonzero codeword of `RS[𝔽,ℒ,k]` has at most `k−1` zeros,
so puncturing to `S` is injective and `dim 𝒞|_S = k < |S|`. In the quotient `𝔽^S/𝒞|_S`, the map
`φ(γ) := (f₁|_S + γf₂|_S) mod 𝒞|_S` is affine with linear part `f₂|_S mod 𝒞|_S`. If that linear part
is nonzero, `φ` vanishes for at most one `γ` — case (ii). If it is zero then `f₂|_S ∈ 𝒞|_S`, `φ` is
constant, and either `φ ≢ 0` (no `γ` at all) or `φ ≡ 0`, whence also `f₁|_S ∈ 𝒞|_S` and the pair
jointly agrees on `S` — case (i). ∎

*Witness normalisation.* A bad `γ` may be assumed to have its witness `S` equal to the **full**
agreement set of the codeword: enlarging `S` to `S' ⊇ S` preserves line-agreement, and joint
agreement on `S'` would imply joint agreement on `S` (restriction of a codeword restricts), so `S'`
still witnesses badness. **[P]**

*Corollary.* Case (i) sets never witness badness, so every bad `γ` has a case-(ii) witness, of which
it is the unique `γ`. **The map (bad `γ`) ↦ (its witness) is injective**, giving

> **`ε_mca(𝒞,δ)·|𝔽| ≤ #{S : |S| ≥ (1−δ)n, S is the agreement set of a codeword with some point of
> the line}`** — the **line-decoding count**, with no loss. **[P]**

This makes explicit, and loss-free, the implication the paper names as a route (its §4 line-decoding
discussion, Thm 4.22). **Flagged honestly: the implication "line decoding ⟹ MCA" is theirs; what is
added here is the exact dichotomy, the injectivity, and the observation that the reduction survives
at `δ*` where their Theorem 5.1 does not.** The argument is elementary and may well be folklore — the
same caveat that stands on the compression theorem.

## 2. THE PRIZE INSTANTIATION

| quantity | value |
|---|---|
| budget `ε*|𝔽|` at `|𝔽| → 2^{256}` | `2^{128}` |
| per-`γ` list at `δ*` (tower theorem) | `2^{117.15}` |
| **⟹ required live points per line** | **`2^{10.85}`** |
| Theorem 5.1's reach from `δ* = 0.4961` | `0.2901` — below Johnson `0.2929` |
| dichotomy's own constraint `δ ≤ 1−ρ−1/n` | `0.499999` ✓ `δ*` qualifies |

So the MCA upper half at the candidate radius is **exactly** the statement that a line meets the
"nonempty list" locus in at most `2^{10.85}` points. That is a far more tractable-looking object than
"bound `ε_mca`", and it is stated in the same currency as everything else in the chain: a count of
structured objects, against a budget.

**What is not claimed.** No bound on that count. The heuristic is comfortable to the point of being
uninformative (annealed `2^{−371}` per point, `2^{256}` points), and the worst case over `(f₁,f₂)` is
precisely the open problem. Note the shape: it asks how a *line* meets a locus our theorems describe
*pointwise* — the same gap between per-point structure and family-wise counting that `ω_m` presents
on the list side.

## 3. THE COVERAGE ROWS — negative accepted, with an owned error

Four attempts, zero rows, against 27–29 s per 2-sparse word in the identical cell. The
experimentalist retracted their own timing estimate and diagnosed it: `_N_w` filters on the leading
key-equation condition, which for 1-sparse degenerates to a single `λ_j(B) = 0` and for dense
syndromes to one dense form, exploding the survivor set that dominates cost. **The evaluator is slow
exactly on the syndromes whose answers are cheapest to state.** Their proposed fix — filter on the
*most constraining* window first — is right and bounded, but it changes the evaluator and therefore
needs re-validation against the tabulated oracle before any number from it is quoted.

**Mine to own:** I carried "≈30 s each" into three consecutive notes and used it to call these rows
"the cheapest maximality evidence anywhere". It was an extrapolation from 2-sparse timings, never
measured, and I repeated it without checking. **The `u = 32` maximality caveat is blocked on an
evaluator change, not on scheduling, and I have re-scoped it rather than re-queue it a fifth time.**

## 4. A SHARPENING ON THE INTERIOR MINOR

Last round's residual — strictly interior 2-sparse syndromes — has an exact algebraic form. With
`i = a−s`, `k = a−e` (`1 ≤ k < i ≤ a−1`), the two conditions are `σ_i/σ_k = σ_{i+1}/σ_{k+1}`, i.e.
the Toeplitz minor

> **`σ_i·σ_{k+1} = σ_{i+1}·σ_k`** on the elementary symmetric functions of `A`.

And persistence is reachable by Lemma 7.1 after all: two members `A, A'` satisfy
`σ_i(A)σ_k(A') = σ_i(A')σ_k(A)`, and each side is a **sum of `C(a,i)C(a,k)` roots of unity**, so the
difference is a vanishing integer combination — whose coefficient vector must be antipodally
symmetric. **The interior case is therefore rigidity on the difference of `j`-fold product multisets,
not on an indicator vector.** That is why the `j = 1` argument does not transfer verbatim, and it is
the precise obstacle. No proof; the statement is now exact enough to attack.

## 5. Standing

**BIT-GAIN 0.0000.** The movement is that the MCA half reopens with a lossless reduction and a
single numeric target (`2^{10.85}` live points per line), and that the list half's maximality gap is
now algebraically explicit.

**Owned:** Theorem 15, its proof, the witness normalisation, and the prize instantiation; the
interior-minor identification; the amplification of an unverified timing estimate into three notes.

**Not claimed:** any bound on the line-decoding count or on `ω_m`; novelty of Theorem 15 (elementary,
plausibly folklore, and the implication it makes explicit is the paper's); the interior minor.

**Dispatched:** (a) the `u = 16` direct orbit count of `ω_m` at `q = 17, 97` — unaffected by the
evaluator problem, since the whole `8008`-subset space is enumerable without the MITM, and it is the
only queued item that needs no new machinery; (b) the `_N_w` most-constraining-window change as its
own round, **validation against the tabulated oracle first and science second**, with no coverage
numbers quoted until the two paths agree on banked cells.
