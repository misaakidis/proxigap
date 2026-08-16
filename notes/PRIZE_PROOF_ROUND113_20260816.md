# THE PRIZE — ROUND 113: the fold at theta level, why Cauchy–Schwarz destroys exactly the right thing, and the reverse-Minkowski transfer
**2026-08-16.** Asked for elegant technique — olympiad and coursebook — and worked backwards from the
equation a proof of Open 111-A would have to end with. The backwards guess names the target
inequality precisely, the literature says which theorem has that shape, and the forwards attempts
give two clean closures with reasons and one genuine measurement.

> **A. THE FOLD, AT THETA LEVEL (exact, verified to six decimals at six primes).** Split
> `r = (A,B)` by parity of index; then `Σ_i r_iα^i = A(γ) + α·B(γ)` with `γ = α²` of order `n/2`.
> Writing `S(μ) := Σ_{A ∈ ℤ^{h/2}, A(γ)≡μ} q^{‖A‖²}` for the coset theta of the **half-dimension**
> relation lattice:
>
> > **`ρ_q(L_h) = Σ_{μ ∈ 𝔽_p} S(μ)·S(α^{h−1}μ)`**
>
> — the theta of the relation lattice is the **autocorrelation of the half-dimension coset theta
> along a multiplicative dilate**. (`−α^{−1} = α^{h−1}` since `−1 = α^h`.)
>
> **B. AND CAUCHY–SCHWARZ ON IT DESTROYS EXACTLY THE `1/p` SUPPRESSION.** Measured at `n=16`:
>
> | `p` | 257 | 401 | 433 | 577 | 769 | 1153 |
> |---|---|---|---|---|---|---|
> | `ρ_q(L_h)` (truth) | 5.096 | 3.650 | 3.447 | 2.534 | 2.088 | **1.727** |
> | `Σ_μ S(μ)²` (C–S bound) | 9.594 | 8.936 | 9.020 | 8.779 | 8.787 | **8.762** |
>
> > **The truth falls with `p`; the Cauchy–Schwarz relaxation is flat.** Iterating the fold with
> > C–S through all seven levels gives `2^{136.46}` against the trivial `θ(q)^{128} = 2^{140.93}` —
> > **4.47 bits of gain where 138.3 are needed.** The fold is self-similar and cannot amplify: the
> > same fact as [Jo26] Thm 4.7's "interleaving is exactly free".
>
> **C. THE CERTIFICATE IS A FIXED POINT OF THE FOLD.** `‖r'‖² = (2/h)Σ_τ|τ_1β|²|τ_2β|²`, so with
> balanced conjugates (which R110's rigidity forces at the minimum) `‖r'‖² = (‖r‖²)²` **exactly**,
> while the certificate goes `p^{2/d} ↦ p^{4/d}` — also **exactly** the square. In general the fold
> loses up to a factor `h/2`. **So R110's norm descent provably cannot improve `λ_1`**, and that
> closes the route rather than leaving it open.

---

## 1. Working backwards: the equation a proof must end with

`ρ_q(L∖0) ≤ 6.215` with `(θ(q)^{128}−1)/p = 2^{−114.07}`. Every route that ignores `det(L) = p`
lands at `θ(q)^{128} = 2^{140.93}`; every route that ignores `λ_1` lands nowhere. So the last line
has to be an inequality that carries **both**, and the only shape that does is

> **`ρ_q(L∖0) ≤ C · (θ(q)^h − 1)/det(L)` for lattices with `λ_1(L)² ≥ det(L)^{2/h}`.**  *(111-E)*

This is a **reverse-Minkowski**-shaped statement: an upper bound on Gaussian mass from geometric
data. That identifies the literature exactly.

## 2. What the literature has, and why each piece misses

- **Regev–Stephens-Davidowitz.** The conjecture `Θ_Λ(q) ≤ Θ_{ℤ^n}(q)` for integral `Λ` of rank `n`
  (proved for unimodular Construction-A lattices, and through rank 32 / even rank 40) is the
  *unnormalised* version of 111-E. It is the right shape and the wrong normalisation: it compares to
  `ℤ^n`, i.e. to `θ(q)^{128} = 2^{140.93}`, which is precisely the bound we already have for free.
- **RSD's reverse Minkowski theorem** gives `ρ_{1/t}(L) ≤ 3/2` when every sublattice `L' ⊆ L` has
  `det(L') ≥ 1`, for `t ≥ 10(log n + 2) = 68.5`. Rescaling to our `σ = 2.145` needs
  `det(L') ≥ (tσ)^k = 147^k` for every rank-`k` sublattice; at `k = h` that is `p ≥ 2^{921}`.
  **False by 666 bits.** Our lattice is far denser than the hypothesis allows, and its theta is small
  for a different reason — `σ ≪ λ_1` — which the theorem does not see.
- **Kabatiansky–Levenshtein.** `ρ_q(L∖0) ≥ τ·q^{λ_1²}`, so we need the kissing number
  `τ ≤ 6.215/q^{16} = 2^{18.40}`, while KL gives only `2^{0.401·128} = 2^{51.3}`. **A 33-bit gap**,
  and that is at the minimum norm alone.
- **A warning worth recording.** The known constructions of *lattices with exponentially large
  kissing numbers* (Vlăduţ) are built from **number fields** — the very family `L` belongs to. At
  `n = 128` the constructible exponent is only `2^{0.0338·128} = 2^{4.3}`, far under `2^{18.40}`, so
  it is not a threat here; but "ideal lattices are the extremal family for kissing numbers" is the
  right thing to be nervous about, and it is why 111-E must be conditioned on `λ_1`, not proved in
  general.

## 3. Two no-gos that shrink the search

**Determinant alone is impossible.** `L = pℤ ⊕ ℤ^{127}` is an index-`p` sublattice of `ℤ^{128}` with
`ρ_q(L∖0) = θ(q)^{127} − 1 = 2^{139.79}`. So no argument using only `det(L) = p` can work, and the
certificate `λ_1² ≥ 16` (which fails for that lattice, `λ_1 = 1`) is **exactly where the ideal
structure has to enter**.

**Orthogonal counterexamples are blocked by one bit.** If `L` decomposes orthogonally into rank-1
pieces then `λ_1² ≥ 16` forces `det ≥ 4^{128} = 2^{256} > p = 2^{255}`. The extremal bad shape is
excluded by a single bit — the same one-bit margin that keeps recurring (R83's resolution ceiling,
R111 §4's domain edge).

## 4. Is 111-E true? — ideal against random, measured

`experiments/prize_round113_ideal_vs_random_20260816.py`, `h = 16`, meet-in-the-middle over
`|r_i| ≤ 2`, 40 random knapsack lattices `{r : Σr_ia_i ≡ 0}` per prime against the ideal one:

| `p` | 251,297 | 515,969 | 792,769 |
|---|---|---|---|
| certificate `⌈p^{2/h}⌉` | 5 | 6 | 6 |
| **ideal** `λ_1²` | **8** | **9** | **11** |
| random `λ_1²` range | 3–8 | 4–8 | 4–9 |
| ideal `ρ−1` / random-lattice value | 0.956 | 0.793 | 0.702 |
| **max over random with `λ_1² ≥ cert`** | **1.133** | **1.116** | **1.118** |
| corr(`λ_1²`, `log(ρ−1)`) | −0.801 | −0.792 | −0.843 |

> **Conditioning on the certificate caps the excess at `1.12–1.13×` the random-lattice value, with
> no outliers in 120 samples — and the ideal lattice has the *largest* `λ_1²` in every column.**
> So `λ_1` is the governing parameter (correlation ≈ −0.8), and the ideal is the best case, not a
> special bad one. **111-E is consistent with everything measured, with `C ≈ 1.13` at `h = 16`.**

## 5. Analytic continuation, placed exactly

`ρ_q(L∖0) = (1/2πi)∫_{(c)}Γ(s)π^{−s}σ^{2s}Z_L(s)\,ds`, `Z_L(s) = Σ_{r≠0}‖r‖^{−2s}` the **Epstein
zeta** of `L`. Shifting the contour left past the simple pole at `s = h/2` picks up
`Γ(h/2)π^{−h/2}σ^h·(π^{h/2}/Γ(h/2))/det L = σ^h/p = 2^{−114.07}` — **the main term is the residue at
the Epstein pole**, and the residue at `s = 0` (where `Z_L(0) = −1`) supplies the `−1`. So Poisson
summation *is* the contour shift, and Open 111-A is the statement that the Epstein zeta of `𝔭`
contributes nothing beyond its pole in this range.

**The class-number reading.** `β ∈ 𝔭` with `‖r‖² ≤ R` means `(β) = 𝔭𝔞` is **principal** with
`N(𝔞) ≤ R^{64}/p`, so short vectors are suppressed by `h_K`. The theorem that would deliver it —
counting ideals in a fixed class, via the analytic continuation of the class-group `L`-functions —
is **vacuous in our range**: it needs `Y ≫ √|d_K| = 2^{447.5}` (disc `ℚ(ζ_{256}) = 2^{895}`) while
`Y = R^{64}/p = 2^{162.4}` at `R = 92`. **285 bits below where analytic number theory starts.**

## 6. The barrier, with a number

The suppression Open 111-A needs is by a factor `p = 2^{255}`. The only averaging family available
at fixed `p` is the `φ(n) = 128` choices of `α`, and averaging over it gives
`Σ_{r≠0}q^{‖r‖²}·(64log₂‖r‖²/255)/128 = 2^{135.6}` — no better than trivial.

> **There is no averaging family of size `p`, so a proof must be deterministic in `p`.** That is
> R107's verdict ("the safety side asks about configurations that do not exist") with the exact
> deficit attached: `2^{135.6}` available by averaging against `2^{2.64}` required.

## 7. Fences

§A is exact and verified to six decimals at six primes, but at `n = 16` and with the box `R = 3`
(both sides truncated identically, so the agreement tests the identity, not the truncation). §B's
iterated number `2^{136.46}` is computed exactly from the `θ` values; the claim that it is *the*
best C–S can do is not proved — a smarter use of the autocorrelation structure is not excluded, only
the plain inequality is. §C's fixed-point statement is two lines and unconditional in the balanced
case; the general case loses up to `h/2` and I have not shown that loss is attained. §3's two no-gos
are exact. §4 is 120 samples at `h = 16` and cannot see a `2^{121}` tail event — it supports 111-E's
*shape*, not its constant, and the regimes differ (excess of order 1 at `h=16` against `2^{−114}` at
the prize). §5's Mellin identity is standard; the class-number reading assumes ideals of bounded
norm equidistribute in the class group, which is a heuristic in this range, not a theorem. §2's
literature claims come from abstracts and standard statements, not full readings. **No new bound on
the prize is proved. The prize is not proved.**
