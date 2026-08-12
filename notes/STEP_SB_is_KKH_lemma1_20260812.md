# S-B ATTACKED — it is [KKH26] Lemma 1's object, *counted* instead of *separated*
**2026-08-12.** Attacks `notes/STEP_char0_rigidity_proved_20260812.md` §3 (the residual gap).
Code `experiments/step_SB_second_moment.py`, data `notes/data_step_SB_second_moment.txt`.

**Result.** S-B — the last open link in the chain — is **not a new question**. At `h = 1` it is
*exactly* the statement that a certain explicit map has a small zero-fibre; and **[KKH26] Lemma 1
is the statement that the same map is injective.** The prize's attack side and bound side are the
**injectivity** and the **zero-fibre** of one map. Verified: `N_acc > 0` **iff** the map has a
nontrivial zero, at **12/12** cells.

---

## 1. The map

Let `ℒ = μ_n ⊂ 𝔽_p^×`, `n = 2^b`, `w` a primitive `n`-th root. In `ℤ[ζ_n]` we have
`Φ_n(x) = x^{n/2}+1`, so `ζ^{n/2} = −1` and `{ζ^e}_{e<n/2}` is a `ℤ`-basis. For `A ⊆ ℤ/n` put

> **`ε_e := 1_A(e) − 1_A(e + n/2) ∈ {−1,0,1}`,  `e < n/2`.**

Then `Â(1) = Σ_{a∈A} w^a = Σ_{e<n/2} ε_e w^e`. Define

> **`Ψ : {−1,0,1}^{n/2} → 𝔽_p`,  `Ψ(ε) := Σ_{e<n/2} ε_e w^e`.**

By Theorem A (`STEP_char0_rigidity` §2), the **char-0 solutions are exactly `ε = 0`**. Hence

> **`A` is accidental ⟺ `ε ≠ 0` and `Ψ(ε) = 0`.**
> **`N_acc > 0` ⟺ `Ψ^{-1}(0) ≠ {0}`.**

**So S-B (at `h=1`) is: `|Ψ^{-1}(0) ∖ {0}| ≤ poly(n)·max(1, 3^{n/2}/p)`.**

## 2. This is [KKH26] Lemma 1, from the other side

[KKH26]'s Lemma 1 counts `|{Σ_{i≤r} x_i : x_i ∈ G distinct}| ≥ 2^r·C(s/2, r)` for a subgroup `G`
of size `s`, under `p > s^{s/2}`. Its proof (§2.2) considers **sum-polynomials**
`P(X) = (−1)^{ε₁}X^{i₁} + … + (−1)^{ε_r}X^{i_r}` with distinct `i_j ∈ [0, s/2)` — i.e. **exactly
our `ε ∈ {−1,0,1}^{s/2}` of weight `r`** — and shows they take **distinct values at `X = w`**,
via `Res(P−Q, Φ_s)` and the norm bound `|Res| ≤ (2r)^{φ(s)} ≤ s^{s/2} < p`.

> | | statement about `Ψ` | who needs it |
> |---|---|---|
> | **[KKH26] Lemma 1** | `Ψ` is **injective** on weight-`r` vectors (hence `2^r C(s/2,r)` distinct sums) | the **attack**: many proximate points on the line |
> | **S-B** | `Ψ` has a **small zero-fibre** (few `ε ≠ 0` with `Ψ(ε)=0`) | the **bound**: few accidental agreement sets |
>
> **`2^r` is the sign choice; `C(s/2,r)` is the support choice. `{−1,0,1}^{s/2}` is their union
> over `r`. One map, two questions.**

Both are governed by the same obstruction — a nontrivial `ℤ`-relation among `{w^e}` mod `p` — and
KKH's sufficient condition `p > s^{s/2}` is the *same* norm bound that would settle S-B outright
(`STEP_char0_rigidity` §3) and is *equally* useless at the prize.

**The difference, and why S-B is the easier half:** KKH need `Ψ` injective — no collisions *at
all* among `≈ 2^r C(s/2,r)` values. S-B needs only the **single fibre over `0`** to be small.
Injectivity is a `p > (\text{huge})` statement; a fibre bound is an equidistribution statement, for
which the annealed prediction is `3^{n/2}/p` and the truth is measured below.

## 3. Measurement — exact, `n = 16`, all `2^{16}` subsets

`Ψ` on `{−1,0,1}^8` (`3^8 = 6561` inputs), against the exact solution counts `N` (all mod-`p`
solutions), `N₀` (char-0 = coset-structured), `N_acc = N − N₀`:

| `p` | `#{ε≠0 : Ψ(ε)=0}` | annealed `3^{n/2}/p` | `j` | `N` | `N₀` | **`N_acc`** |
|---|---|---|---|---|---|---|
| 17 | 384 | 385.94 | 6 / 8 | 472 / 758 | 56 / 70 | **416 / 688** |
| 97 | 64 | 67.64 | 6 / 8 | 136 / 198 | 56 / 70 | **80 / 128** |
| 193 | 32 | 33.99 | 6 / 8 | 72 / 102 | 56 / 70 | **16 / 32** |
| 641 | **0** | 10.24 | 6 / 8 | 56 / 70 | 56 / 70 | **0 / 0** |
| 1153 | **0** | 5.69 | 6 / 8 | 56 / 70 | 56 / 70 | **0 / 0** |
| 3169 | **0** | 2.07 | 6 / 8 | 56 / 70 | 56 / 70 | **0 / 0** |

Three facts:

1. **`N_acc > 0` ⟺ `Ψ^{-1}(0) ≠ {0}`. Exact iff, 12/12 rows.** The identification of §1 is not
   heuristic — the accidental solutions are in bijection with the nontrivial zeros of `Ψ`
   (weighted by the `2^{#zeros(ε)}` completions of each `ε` to a set of size `j`).
2. **The zero-fibre size tracks the annealed prediction closely** while it exceeds ~10:
   384 vs 385.9, 64 vs 67.6, 32 vs 34.0 — within 1–6%.
3. **It then collapses to exactly 0**, not to the fractional annealed value — integrality plus
   the norm bound biting. `N = N₀` exactly at `p ≥ 641`: **below `r_E` the mod-`p` solutions are
   precisely the char-0 structured ones**, which is S-B in the regime that matters.

## 4. Why the second moment alone does **not** close it — and what it does give

**The exact decomposition.** With `R := #{(A,A') : Â(i) = Â'(i), i ≤ h}` and `D := 1_A − 1_{A'}`
(balanced, `u` plus and `u` minus):
> **`R = Σ_u W(u)·C(n−2u, j−u)`, `W(u) := #{D ∈ {−1,0,1}^n : Ď(i) = 0, i = 0..h}`.**

`Ď(i)=0` for `i = 0..h` says `D ⊥ RS[deg ≤ h]`, i.e. **`D` is a codeword of the dual MDS code of
minimum distance `h+2`**, so every nonzero `D` has `u ≥ (h+2)/2`.

**Theorem A extends to integer-valued functions [PROVEN].** The `ℤ`-basis proof never used `0/1`:
for any `D : ℤ/n → ℤ` with `Ď(1) = 0` in `ℂ`, the coefficients `D(e) − D(e+n/2)` are integers that
must all vanish, so `D = D + n/2`; the descent is unchanged. **Hence in char 0 the second moment's
summands are coset-structured too, and `M | wt(D)`.** (This is what makes the second moment
*compatible* with Theorem A rather than a separate problem.)

**But Cauchy–Schwarz through `R` is fatally lossy.** From `N ≤ √R` and the equidistributed value
`R ≈ C(n,j) + C(n,j)²/p^h`, one gets only
> `N ≲ √(C(n,j)) + C(n,j)/p^{h/2}`,

whereas S-B needs `N ≲ max(1, C(n,j)/p^h)`. **The `√C(n,j)` term is the usual square-root
barrier and it is far above the truth** (measured `N_acc = 0`). So: *the second moment is the
wrong instrument for a pointwise bound on the zero-fibre.* What it **is** good for is the exact
decomposition above, which localizes the excess in `R` onto dual codewords of weight `≥ h+2` and
shows the char-0 part of that excess is exactly the coset-structured `D`.

## 5. Where this leaves S-B

> **S-B ⟺ the zero-fibre of `Ψ : {−1,0,1}^{n/2} → 𝔽_p`, `ε ↦ Σ ε_e w^e`, is
> `≤ poly(n)·max(1, 3^{n/2}/p)`.**
> Equivalently: **the multiplicative subgroup `μ_n ⊂ 𝔽_p^×` has few nontrivial signed vanishing
> subset sums.** This is a *counting* form of the additive-combinatorics question that
> [BCHKS25] Conjecture 1.12 (`E^{(+ℓ)}`) and [KKH26] Lemma 1 pose in *separating* form.

**Consequences for the program.**
- **The prize's two sides are one question.** The attack needs `Ψ` to have many distinct values;
  the bound needs `Ψ` to have a small zero-fibre. Progress on either is progress on both, and a
  proof of the bound side would come with sharpened attack constants for free.
- **The literature is closer than it looked.** Glibichuk–Konyagin-type bounds on sumsets of
  multiplicative subgroups, and everything cited around [BCHKS25] §1.4.3, bear directly on the
  zero-fibre. That was invisible while the question was phrased as "beyond-Johnson list decoding".
- **The tools to try next are named:** (i) Stepanov / Weil-type bounds on `Σ ε_e w^e` viewed as a
  sparse polynomial in `w`; (ii) the large sieve on `ℤ/n` for the `ε`-lattice; (iii) the corpus's
  own vanishing-sum machinery (Lam–Leung, `notes/vanishing_sums_literature_verdict.md`), which
  already studies precisely `Σ ε_e ζ^e = 0` — but in char 0, where Theorem A now says the answer
  is exactly "`ε = 0`".

**Fences.** §§1–3 are exact and exhaustive at `n = 16` but only at `h = 1`; the `{−1,0,1}`
reduction is specific to the first Fourier coefficient (higher `h` iterate the descent and need
the analogous reduction at each level). §4's decomposition is derived for general `h` and its
numerical part is still running (`notes/data_step_SB_second_moment.txt`). Nothing here proves
S-B; it identifies it with a named, studied object and prices the two available sufficient
conditions.
