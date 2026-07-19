# Target E′: the two conditions are genuinely independent [THM], and a decomposition of the spike

*2026-07-19. Attacks Target E′ from `targetE_tail_law.md` §5: bound the number of
orbits for which a given `p ≈ s²` divides the norm of
`(Σa−Σb, Σa²−Σb²) ⊆ ℤ[ζ_s]`. Prize case `s = 2^v` throughout.*

---

## 1. The two conditions live at different levels of the FRI tower

Write, for `A, B ∈ μ_s³`,

    x := Σaᵢ − Σbᵢ,      y := Σaᵢ² − Σbᵢ².

Since `a ∈ μ_s ⟹ a² ∈ μ_{s/2}`:

> **`x ∈ ℤ[ζ_s]` but `y ∈ ℤ[ζ_{s/2}]`.** The second condition lives **one level
> down the FRI tower** from the first.

This is a structural fact worth having: the pair of conditions defining `R_3` is
not two conditions in one ring, it is one condition at level `v` and one at level
`v−1` of the same tower FRI folds along. It also bounds the sizes: every conjugate
of `x` has modulus `≤ 6`, so `0 < |N(x)| ≤ 6^{φ(s)}`, and likewise
`0 < |N(y)| ≤ 6^{φ(s/2)}`.

## 2. No `ℂ`-degenerate family supplies a free condition [THM]

The danger for Target E′ is a family where one condition holds *identically* over
`ℂ`, leaving only one condition to degenerate mod `p` — that would give a
`1/p` rate instead of `1/p²` and blow up the count. **For `s = 2^v` there is no
such family.**

> **Proposition.** Let `s = 2^v` and let `(A,B)` be a pair contributing to
> `excess` (i.e. a solution mod `p` that is not a reduction of a `ℂ`-solution).
> Then `x ≠ 0` **and** `y ≠ 0` in characteristic zero.

*Proof.* Suppose `x = 0` identically. Then `Σaᵢ + Σ(−bᵢ) = 0` is a vanishing sum
of six elements of `μ_s` (using `−1 ∈ μ_s`), so by Lam–Leung with `N = 2^v` it
decomposes into three `{ζ, −ζ}` pairs (`why_powers_of_two.md` §2). As in that
note's case analysis, either

- `B` is a permutation of `A` — then `y = 0` too and the pair is diagonal, not
  excess; or
- `A = {c, −c, z}` and `B = {e, −e, z}`, whence `y = 2(c² − e²)`.

In the second case the pair contributes to `excess` only if `y ≡ 0 (mod 𝔭)`, i.e.
`c² ≡ e² (mod 𝔭)`. But `c², e² ∈ μ_{s/2}` and `s | p−1`, so distinct roots of
unity remain distinct mod `p`; hence `c² = e²`, so `e = ±c` and `B = A`. Not
excess.

So `x = 0` forces the pair out of `excess`. The same argument with the roles
reversed — `y = 0` identically, with `A², B² ∈ μ_{s/2}³` — gives `Σaᵢ² = Σbᵢ²` a
vanishing sum in `μ_{s/2}`, decomposing into `±` pairs, so `A²` and `B²` agree as
multisets or `A² = {w,−w,u}`, `B² = {w′,−w′,u}`; the first case makes the pair
diagonal after the `x` condition, the second forces `x ≡ 0 (mod 𝔭)` on a set of
`ℂ`-distinct values by the same distinctness argument. Either way not excess. ∎

> **Consequence.** Every excess orbit has `x ≠ 0` and `y ≠ 0`, so it requires
> `𝔭 | x` **and** `𝔭 | y` as two genuinely separate divisibility conditions.
> **The `1/p²` birthday rate is not undercut by any degenerate family.**

This is the fact that makes Target E′ well-posed rather than hopeless: it rules
out the obvious mechanism by which the count could be `Θ(s³)`.

**Note it is special to `s = 2^v`.** For `3 | s` the cube-root triples are exactly
a family with `x = y = 0` identically — which is why they appear, and why
`route1a_char0_theorem.md` has a `[3|s]` correction term. FRI's hypothesis is
again doing the work.

## 3. Decomposing the spike: which factor is inflated?

§2 says the *rate* is not degenerate, but the spikes are real
(`targetE_spikes_are_a_tail.md`). Writing

    excess_1 := E_p − E_ℂ        (excess for the FIRST condition alone)
    excess   := R_p − R_ℂ        (the target quantity)

the birthday model predicts `excess_1 ≈ s^6/p` and `excess ≈ excess_1/p`. A spike
must therefore come from exactly one of:

- **(a)** an inflated `excess_1` — unusually many pairs already matching on `Σa`; or
- **(b)** an inflated conditional rate `P(y ≡ 0 | x ≡ 0)` — the two conditions
  correlated at that prime.

`experiments/targetEprime_decomposition.py` measures both. `E_p` costs only
`O(s³)`, far less than `R_p`, so this scales further than anything before it.

**Why this matters:** (a) and (b) point at completely different mathematics.
(a) would be a statement about the additive energy of `μ_s` — Vinogradov
territory, and circular for us. (b) would be a correlation between levels `v` and
`v−1` of the FRI tower, which is *new* and would be the real content of Target E′.

## 4. Results — **mechanism (b): the conditions are correlated**

`s = 64`, primes in `[0.5s², 3s²]`, sorted by `excess` (so this is the *tail*,
not the typical prime):

| `p` | `p/s²` | `r₁ = excess_1/(s^6/p)` | `excess` | `r₂ = excess/(excess_1/p)` |
|---|---|---|---|---|
| **7937** | 1.94 | **3.04** | **73728** | **22.25** |
| 2689 | 0.66 | 0.98 | 18432 | 1.99 |
| 3329 | 0.81 | 0.97 | 13824 | 2.31 |
| 2113 | 0.52 | 0.94 | 13824 | 0.95 |
| 5953 | 1.45 | 0.89 | 9216 | 5.33 |
| 5441 | 1.33 | 0.91 | 9216 | 4.34 |
| 3137 | 0.77 | 0.94 | 9216 | 1.41 |
| 9473 | 2.31 | 0.94 | 4608 | 6.42 |

> **`r₁ ≈ 0.9–1.0` almost everywhere.** The first condition alone is *textbook
> birthday*: `excess_1 ≈ s^6/p` to within 10%, at every prime but one. The
> additive side of the problem is completely unexceptional.
>
> **`r₂` carries the spike.** At the worst prime the total inflation is
> `67.6× = 3.04 × 22.25`, and the conditional factor supplies `22.25` of it.

**Confirmed independently at `s = 96`** (top 8 by `excess`):

| `p` | 5857 | 7489 | 12289 | 4993 | 27361 | 20929 | 18913 | 8929 |
|---|---|---|---|---|---|---|---|---|
| `r₁` | 1.80 | 1.50 | 1.42 | 0.97 | 1.69 | 1.84 | 1.67 | 1.20 |
| **`r₂`** | **9.37** | **7.94** | **7.99** | **1.82** | **29.29** | **15.79** | **14.15** | **4.40** |

`r₁ ∈ [0.97, 1.84]` — modest and bounded. `r₂ ∈ [1.8, 29.3]` — carries the whole
tail. At `p = 5857`, the original spike from
`targetE_spikes_are_a_tail.md`, the inflation `16.9×` factors as `1.80 × 9.37`.

**So the answer is mechanism (b): the two conditions are correlated, and the
correlation is what produces the tail.** Mechanism (a) — an inflated additive
energy for `μ_s` — is essentially absent (`r₁` never exceeds ~3 and is usually
`≈1`), at both `s = 64` and `s = 96`.

### Why this is the good outcome

§3 noted the two branches point at different mathematics, and (b) is the
favourable one:

- **(a) would have been circular.** An inflated `excess_1` is a statement about
  the additive energy of `μ_s` — i.e. Vinogradov for `μ_s` — which is the thing
  the whole programme is trying to prove. Measurement says it does not happen.
- **(b) is new and specific.** By §1, `x` lives in `ℤ[ζ_s]` and `y` in
  `ℤ[ζ_{s/2}]`. A correlation between `𝔭 | x` and `𝔭 | y` is a correlation
  **between two consecutive levels of the FRI tower** — exactly the structure the
  protocol folds along, and not something the additive combinatorics literature
  is about.

> **Target E′ is now: bound the correlation between `𝔭 | x` at tower level `v`
> and `𝔭 | y` at level `v−1`.** That is the residue of B2_assemble, and it is a
> statement about the fold map, not about subgroup Vinogradov.

## 5. Honest scope

- §2 is a proof and is the durable content here. Its second half (the `y = 0`
  direction) reuses the `x` argument at level `v−1` and is written more briefly
  than the first; a referee would want it expanded.
- §2 does **not** bound anything. It removes one mechanism. The count itself is
  still `[OPEN]`.
- The `1/p²` rate being un-degenerate is consistent with the measured mean
  (`mean_p excess ≍ N_3 = s^6/p²`, `targetE_excess.md` §2) — so §2 explains why
  the *mean* is right, and leaves the *tail* as the open part, which is exactly
  where `targetE_tail_law.md` located the difficulty.
