# Toward `δ_min/2`: the Berlekamp–Welch route, two prerequisites proved, one obstruction located

**2026-08-29, same day as `CURVE_UNIQUE_DECODING_20260829.md`.** That round closed the curve
unique-decoding band at `δ < δ_min/(ℓ+2)` with the sharp constant `ℓ(⌊δn⌋+1)`. This note attacks
the remaining gap — the *radius*, from `δ_min/(ℓ+2)` up to the true unique-decoding radius
`δ_min/2` ([BCIKS20] Thm 1.2/1.5, `README.md`'s "next rung") — reports what is now **proved**, and
states precisely **where it stops and why**.

Status vocabulary as in `SAFETY.md`: **[T]** theorem, proved and machine-checked · **[D]** derived,
symbolic only · **[C]** open.

> **SUPERSEDED (same day) — `δ_min/2` IS NOW REACHED.** See
> [`DELTA_MIN_HALF_REACHED_20260829.md`](DELTA_MIN_HALF_REACHED_20260829.md). Everything marked
> `[T]` below still stands, and the obstruction of §3 is real *for the argument as stated here*.
> What this note missed is that the obstruction dissolves by **restricting the challenge set**
> (pigeonhole on the exact error count `t`, on which class the corank *is* `1`) rather than by
> generalizing the linear algebra. Its recommended route (a), the general rank–minor/Cramer step,
> turned out **not to be needed**. The §4 ledger rows "rank–minor/Cramer at general corank" and
> "correlated agreement at `δ < δ_min/2`" are therefore obsolete; the last line's "**The radius is
> still `δ < δ_min/(ℓ+2)`**" is **false as of the next round**.

> **[AS WRITTEN] `δ_min/2` IS NOT REACHED.** Two of the three missing prerequisites are now Lean
> theorems; the third is not a formalization difficulty but a genuine mathematical obstruction,
> identified below.

---

## 1. THE ROUTE (BCIKS20 §4.3, as dissected in `BCIKS_TRANSFER_20260824.md`)

Write the formal word `p_i(Z) = Σ_j u_j(i)·Z^j` over `𝔽[Z]` — the curve, with the challenge kept
as an indeterminate. Then:

1. **Square Berlekamp–Welch system.** Unknowns: the coefficients of `N` (degree `≤ dN`) and `E`
   (degree `≤ e`), with `dN = n − e − 1`, so `#unknowns = (dN+1) + (e+1) = n = #equations`. The
   matrix `M(Z)` is square with `e+1` columns of `Z`-degree `≤ ℓ` and the rest constant, so
   **`deg_Z det M(Z) ≤ ℓ(e+1)`** — the same constant as the elementary route.
2. **Degeneracy.** Every good challenge `γ` makes `M(γ)` singular (the locator pair is a nonzero
   kernel vector). So `det M(Z)` has `≥ |T|` roots; `|T| > ℓ(e+1)` forces `det M(Z) ≡ 0`.
3. **A degree-bounded formal solution.** `M(Z)·adjugate M(Z) = det M(Z)·1 = 0`, so every column of
   the adjugate is a kernel vector, and adjugate entries are `(n−1)×(n−1)` determinants — hence
   still of `Z`-degree `≤ ℓ(e+1)`. Take a nonzero column: a formal BW pair `(N, E)` over `𝔽[Z]`
   with **all coefficients of `Z`-degree `≤ ℓ(e+1)`**.
4. **Readout.** For all but `O(k·ℓ(e+1))` challenges `γ ∈ T`, the specialization `(N_γ, E_γ)` is a
   nonzero BW pair for `u(γ)`, so by BW correctness `N_γ = P_γ·E_γ`. Interpolating `Q` through `k`
   coordinates where `E` does not vanish gives `Q(x_i, ·) = p_i` as polynomials in `Z` (both sides
   have degree `≤ ℓ` and agree at more than `ℓ` points), i.e. **correlated agreement at radius
   `e/n`** on `{i : E(x_i, ·) ≠ 0}`, a set of size `≥ n − e`.

The radius condition is only `k + 2e + 1 ≤ n`, i.e. `e ≤ (n−k−1)/2` — **the full unique-decoding
radius**, with no `(ℓ+2)` anywhere. That is the prize of this route.

---

## 2. WHAT IS NOW PROVED

### `Proxigap/BerlekampWelch.lean` — Berlekamp–Welch correctness, field-generic `[T]`

Not in mathlib, and the acknowledged prerequisite. `IsBW pts e dN w N E` is
`deg N ≤ dN ∧ deg E ≤ e ∧ ∀ x ∈ pts, N(x) = w(x)·E(x)`.

* `isBW_of_locator` — a word within `e` errors of a degree-`≤ dP` polynomial has the locator pair.
* **`bw_cross`** — *any two BW pairs cross-multiply*: `N₁E₂ = N₂E₁`, needing only `dN + e < |pts|`.
  This is the whole content of BW correctness.
* `bw_eq_mul_of_locator` — hence a decodable word forces every BW pair to decode: `N = P·E`.
* `bwLocator_dvd_of_isBW` — every true error position is a root of `E`.
* `bw_E_ne_zero` — a nonzero pair has `E ≠ 0`.

Stated over an arbitrary field, so it applies both at a specialized challenge and formally.

### `Proxigap/CorankOne.lean` — corank `≤ 1` forces a nonzero adjugate `[T]`

Mathlib has `Matrix.exists_mulVec_eq_zero_iff` (singular ⟺ kills a nonzero vector) but **nothing
relating rank to minors**. Step 3 above is worthless unless the adjugate is nonzero, so:

> `adjugate_ne_zero_of_ker_le_one`: if every kernel vector of a square matrix over a field is a
> scalar multiple of one fixed nonzero kernel vector, then `adjugate M ≠ 0`.

The proof is the hyperplane argument, kept free of submatrix bookkeeping: pick `j₀` with
`v j₀ ≠ 0`; the coordinate hyperplane `S = {c | c j₀ = 0}` meets `ker M` trivially, so `M` maps `S`
isomorphically onto a hyperplane `W`; some coordinate vector `e_{i₀} ∉ W`; then `M` with row `i₀`
replaced by `e_{j₀}` is nonsingular, and that determinant **is** an adjugate entry
(`Matrix.adjugate_apply`). Useful well beyond this repo.

---

## 3. THE OBSTRUCTION `[C]` — the BW kernel is not one-dimensional

Step 3 needs corank exactly `1`. It is not.

> ### `bw_eq_bwLocator_mul` `[T]`: every BW pair for a word with `t` errors is `(P·L·h, L·h)` with `L` the true locator and `deg h ≤ e − t`. **The kernel has dimension `e − t + 1`.**

So `adjugate M(w) ≠ 0` exactly when the word has **exactly `e`** errors. A word with fewer errors
has corank `≥ 2` and a vanishing adjugate, and then step 3 produces nothing. Since `t` varies with
the challenge and is not under our control, `CorankOne` does not apply to `M(Z)` as it stands.

**Three repairs tried, all fail:**

1. *Descend to the minimal level.* With `H_{e'}` the `(e'+1)×(e'+1)` Hankel matrix of the syndromes
   `σ_r = Σ_i λ_i p_i x_i^r` (the Schur complement of the Vandermonde block, entries of `Z`-degree
   `≤ ℓ`), `H_{e'−1}` **is** the top-left minor of `H_{e'}`. So at `e₀ = min{e' : det H_{e'} ≡ 0}`
   the adjugate is nonzero, and a degree-bounded formal pair exists. But the square system at level
   `e₀` carries the *relaxed* numerator bound `deg N ≤ n − e₀ − 2`, and cross-multiplying that
   against a locator of degree `t_γ` needs `deg N + t_γ < n`, i.e. **`t_γ < e₀ + 2`**. Only one
   level of descent is free; `e₀ ≤ e − 2` breaks it, and `e₀` can be as small as `0` (take
   `σ_0 ≡ 0`, one linear condition on the coefficient words).
2. *Strengthen the numerator bound at level `e₀`.* That needs the syndrome conditions
   `s = e₀+1, …, e`, which a level-`e₀` kernel vector does not satisfy.
3. *Pad the level-`e₀` solution up to level `e`* by multiplying `E` by a degree-`(e − e₀)` factor.
   The numerator degree grows by the same amount, so the budget is unchanged.

**What would close it.** Either (a) the general rank–minor/Cramer step — "rank `r` ⟹ some `r×r`
minor is nonzero, and Cramer on `r+1` columns builds a kernel vector out of `r×r` minors" (the
degree bound survives: an `r×r` minor still has at most `e+1` `Z`-carrying columns) — which is a
substantial development mathlib does not have; or (b) [BCIKS20]'s own route, Polishchuk–Spielman
on the full `n × n` system, which sidesteps the Hankel degeneracy entirely and is the "single most
valuable thing to try to prove" of `BCIKS_TRANSFER_20260824.md` §6.2.

Route (a) is the shorter one and is now the recommended next step: `CorankOne` is its `r = n−1`
case, and generalizing that file's hyperplane argument from "one missing dimension" to "`n − r`
missing dimensions" is a bounded, non-research task.

---

## 4. LEDGER

| item | status |
|---|---|
| Berlekamp–Welch correctness over any field | `[T]` `Proxigap/BerlekampWelch.lean` |
| corank `≤ 1` ⟹ nonzero adjugate | `[T]` `Proxigap/CorankOne.lean` |
| BW kernel dimension `= e − t + 1` | `[T]` `bw_eq_bwLocator_mul` |
| `deg_Z det M(Z) ≤ ℓ(e+1)` | `[D]` — routine, not written (blocked downstream) |
| rank–minor/Cramer at general corank | `[C]` — the gap |
| correlated agreement at `δ < δ_min/2` | `[C]` |

**The radius is still `δ < δ_min/(ℓ+2)`.** `Proxigap/CurveAgreement.lean` and
`Proxigap/CurveProtocol.lean` are unchanged by this note; nothing here weakens or strengthens them.
