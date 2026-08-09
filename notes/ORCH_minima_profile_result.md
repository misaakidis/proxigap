# The successive-minima experiment: my registered prediction is refuted, the route is dead
# by 613,250 bits, and there is a clean phase transition at ρ = 1 with a derived floor

*My own work, running the experiment registered in `ORCH_escaping_the_fixed_point.md` §6.
Script: `experiments/orch_successive_minima.py`. 66 cells at `n = 16`, exhaustive at `r = 1`.*

## 0. Two corrections to my own notes, both load-bearing

**(a) The Minkowski claim was wrong.** `ORCH_escaping_the_fixed_point.md` said the second theorem
"gives only `∏λ_i ∈ [1, n!]`". With `K = [−1,1]^n` and `det L = p^q` it gives
`∏λ_i ∈ [p^q/n!, p^q]`, and `log₂(n!) ≫ n` makes the lower end vacuous (`2^{−1.8×10⁷}` at the
prize). Minkowski's *first* theorem is never applicable either — it would need `p^q < 1`. **No
Minkowski theorem is at a threshold at `ρ = 1`.** What is at a threshold is the **Gaussian
heuristic**: `vol(B)/covol(L) = 2^n/p^q = 1`, the expected count of lattice points in the box
being exactly one. The note is corrected in place.

**(b) The registered prediction was both wrong and ill-posed.** I predicted that the profile
"flattens" approaching `ρ = 1`. It is **flat below criticality and breaks above it** — the
opposite ordering. Worse, the prediction was confused: since `λ_i` are integers and
`λ_i = 1` for all `i` means `∏(1 + 2/λ_i) = 3^n`, **a flat profile at 1 is the *worst* case for
the counting bound, not the best.** I had conflated "flat" with "favourable".

## 1. Setup

`L = {d ∈ Z^n : Σ_j d_j ζ^{kj} ≡ 0 mod p, k = 1..q}`, index `p^q`; `B = [−1,1]^n`. Since `L` is
integral and `B` is the `ℓ^∞` ball, **the successive minima are integers**, and the entire profile
is carried by `R(r) := dim_Q span(L ∩ [−r,r]^n)` via `λ_i = min{r : R(r) ≥ i}`.
`ρ := q·log₂p / n`.

## 2. The route is dead, quantitatively

At `ρ = 1` the Gaussian count of ternary zero-syndrome vectors is
`N₀ ≈ 3^n/p^q = 3^n/2^n = (3/2)^n`.

> **The difference collapse costs exactly `(3/2)^n`** — the ternary box has `3^n` points while the
> lattice index is only `2^n`. At the prize that is `N₀ ≈ 2^{613,378}` against the `2^{128}` the
> prize allows: a **deficit of 613,250 bits**.

And the successive-minima refinement cannot rescue it, because the measurement shows `λ_i = 1`
for all `i` throughout the regime of interest, so `∏(1 + 2/λ_i) = 3^n` — the trivial bound.
**Both the difference collapse and its geometry-of-numbers refinement are closed.** That is the
answer to "can we escape the fixed point": the escape exists, removes the max as advertised, and
costs `(3/2)^n`.

This also retro-explains the measured losses in the previous note (39× at `n=16`, 55,032× at
`n=32`): `(3/2)^{16} = 656`, `(3/2)^{32} = 4.3×10⁵`. The growth rate was `(3/2)^n` all along.

## 3. What the experiment did find: a clean phase transition at ρ = 1

Mean ratio of the measured ternary count to the Gaussian prediction, by `ρ` band (66 cells):

| `ρ` band | cells | mean excess |
|---|---|---|
| `< 1.00` | 29 | **1.04** |
| `1.00–1.15` | 7 | 1.42 |
| `1.15–1.40` | 17 | 3.69 |
| `> 1.40` | 13 | **149.5** |

> **Below `ρ = 1` the lattice is indistinguishable from random — the Gaussian heuristic is exact
> to 4%. Above it, arithmetic takes over, monotonically.** The prize sits exactly on that
> boundary.

## 4. The floor is characteristic zero, and it is derived

At `q = 3` the count is **exactly 80** for every `p` from 113 to 641 while the Gaussian prediction
falls from 29.8 to 0.1. The excess is not the count rising — it is the Gaussian falling away from
a constant floor.

**That floor is `3^4 − 1 = 80`, and it is derivable.** A `μ₄`-coset `{j, j+4, j+8, j+12}` with
equal coefficients has `Σ_i ζ^{k(j+4i)} = ζ^{kj}·Σ_i (ζ^{4k})^i = 0` for `4 ∤ k`, hence for
`k = 1,2,3`. There are 4 cosets and each may carry a coefficient in `{−1,0,+1}`, giving `3⁴ = 81`
solutions and 80 nonzero — **independent of `p`**. Their span is the isotypic part for `k ∈
{0,4,8,12}`, of dimension `1+1+2 = 4`, which is exactly the measured `R(1) = 4` in that regime.
Count and dimension both match with nothing fitted.

## 5. An unexpected law: R(1) is quantized

Across all 66 cells, `R(1)` takes only **four values: 2, 4, 12, 16** (counts 2 / 14 / 15 / 35).
Never 3, never 5–11, never 13–15.

`Q[Z/16] = ⊕_{d|16} Q(ζ_d)` has isotypic dimensions `1, 1, 2, 4, 8`, and the span of `L ∩ B` is a
Galois submodule, hence a sum of isotypic components. All four observed values are such sums.
**But not all such sums occur** — `3 = 1+2` and `8 = 1+1+2+4` are available and never appear — so
the law is stronger than "Galois submodule" and I have not derived which chain is selected.
Recorded as **measured, not explained**.

## 6. A hypothesis of mine, killed

Seeing `p = 257` break flatness first, I guessed the cause was that `2` has order 16 mod 257, so
`ζ` can be taken to be `2` and the band condition becomes a base-2 digit condition. **The sweep
kills it: 257 is the only prime in range with `ord_p(2) = 16`**, yet `R(1) = 12` occurs at 337,
449, 577, 641, 673, 769, 881, 929, 977, 1009 — none of them special in that way. `R(1)` is
governed mainly by `ρ`, with residual arithmetic fluctuation only in the transition zone
`ρ ∈ [1.0, 1.3]` (353, 401, 433, 593 stay flat there while 257, 337, 449, 577 do not). What
drives that residual is unidentified.

## 7. Standing

**BIT-GAIN 0.0000.** One `n`, one experiment. No bound on `Λ_max`, nothing on `δ*`.

What the round owns: a **quantitative kill** of the escape route I proposed one turn earlier
(613,250 bits, with the mechanism named — the ternary box is `(3/2)^n` bigger than the lattice
index), a **refutation of my own registered prediction** in both direction and formulation, two
corrections to my own notes, a **measured phase transition at `ρ = 1`** with the Gaussian exact
below it, and a **derived floor** (`80 = 3⁴−1`, matching `R(1) = 4`) that is the characteristic-zero
sector reappearing as the incompressible part of the count.

Open and unrun: the `R(1) ∈ {2,4,12,16}` quantization is unexplained; the residual arithmetic in
the transition zone is unidentified; nothing was checked at `n = 32` or above, where the corpus's
standing warning applies.
