# THE PRIZE — ROUND 172 (brainstorm): the crystal, built from scratch in three elementary lines; why it stops at rung 2; the prize as a **splitting-polynomial incidence problem**; and a provable sparsity certificate for almost all fields (`m ≤ 3` → `m ≤ 25`)

**2026-08-17.** Brainstorm. One thread turned into an explicit construction, so it leads.

## 1. The dual pairing, and the criterion in three lines

For `RS[μ_n,k]`, `Σ_{x∈μ_n} x^r = 0` for `1 ≤ r ≤ n−1`, so
`⟨f,g⟩ = Σ_x f(x)g(x)x = 0` whenever `deg f < k`, `deg g < n−k`. Hence the dual codewords
supported on `S` (`|S| = k+a`) are exactly `g = P_T·h`, `T = μ_n∖S`, `deg h < a`,
`P_T = ∏_{y∈T}(X−y)`. Writing `P_T(X) = Σ_j c_j X^j` and `W_r := Σ_x w(x)x^r`:

> ### `w` agrees with a codeword on `S` ⟺ `Σ_j c_j W_{j+1+l} = 0` for `l = 0…a−1`.

**The criterion is a linear condition on the coefficient vector of `P_T`** — i.e. on the
elementary symmetric functions of `T`. (This re-derives R133's incidence formulation and R142's
"pinned symmetric functions" from scratch, with the exact objects.)

## 2. The crystal, constructed

At rung `a = 1`, `|T| = n−k−1` is **odd**, so an antipodally-symmetric `T` is one singleton plus
pairs: `T = {y₀} ∪ (pairs)`, giving `P_T(X) = (X−y₀)·Q(X²)`, hence
`c_{2i+1} = q_i`, `c_{2i} = −y₀q_i`, and the criterion collapses to

`Σ_i q_i·(W_{2i+2} − y₀W_{2i+1}) = 0`.

> ### So if `w` satisfies the `(n−k)/2` linear conditions `W_{2i+2} = y₀·W_{2i+1}`, then **every** antipodally-symmetric `T` satisfies the criterion, and the rung-1 list is `C(n/2−1, (n−k−2)/2)`.

At `n=256, k=128`: **64 linear conditions on `w`** (192 degrees of freedom remain) buy a list of
`C(127,63) ≈ 2^125` — Pascal's middle layer, the crystal. Rung 1 is broken, hence
`δ*_list ≤ 1 − 130/256 = 126/256`. The whole upper-bound half of the List Challenge, in half a
page, with no Johnson bound and no bivariate polynomials.

**Mechanism, in one sentence:** *antipodal `T` have their symmetric-function vector confined to a
half-dimensional "even band", and one word can be tuned to annihilate that entire band at once.*

**Verified** (`experiments/prize_round172_crystal_elementary_20260817.py`): at `n=16, k=8,
p=100049`, exhaustive over all `C(16,7)` sets `T` — **exactly 35 satisfy the criterion, all 35
antipodally symmetric**, matching the predicted `C(7,3) = 35`, while a random word gives 0. At
`n=32`, 4000 sampled crystal `T` — **0 failures**.

> **This corrects an earlier reading:** R122's measured "`35 = C(7,4)`" was filed as *small-`p`
> background*. It is not background — it is the crystal, exactly, and the construction predicts
> it on the nose.

## 3. Why it stops at rung 2 — elementarily

At rung 2, `|T| = n−k−2` is **even**, so `T` is *fully* pairable: `P_T = Q(X²)`, all odd `c_j`
vanish, and the two conditions (`l = 0,1`) read `Σ_i q_i W_{2i+1} = 0` **and**
`Σ_i q_i W_{2i+2} = 0`. Holding for all `Q` forces `W_1 = … = W_{n−k} = 0`, i.e. the interpolant
`W` has degree `≤ k+1` — and then a codeword agreeing on `k+2 > deg(W−c)` points forces `W = c`:

> **the rung-2 band attack collapses into the code.** One rung, from parity of `|T|` alone.

Verified: rung 2 gives **0** satisfying `T` at both `n=16` (exhaustive) and `n=32` (2000 sampled).

*Fence: this kills the full-band attack, not all attacks — the safety half is exactly "no other
family of `T` can be annihilated", which is §4.*

## 4. The prize as a splitting-polynomial incidence problem

§1 makes the whole thing one clean elementary question:

> ### How many monic degree-`d` polynomials that split completely with **distinct roots in `μ_n`** can lie in a fixed affine subspace of codimension `a` of the space of monic degree-`d` polynomials? (`d = n−k−a`.)

The crystal is the sub-family lying in the even band; §3 says the even band cannot survive
codimension 2. **Safety = no other large family of split polynomials is confined to a
codimension-2 subspace.** This is the sharpest elementary statement of the prize the campaign has
reached, and it is a *linear sections of the split locus* problem — plausibly attackable by
Galois/discriminant methods that nothing here has tried.

## 5. Actionable: a provable sparsity certificate for almost all fields (`m ≤ 3` → `m ≤ 25`)

R169 showed the fiber-1 range is `m < ½·min{‖d‖₁ : d ∈ 𝔭∖0}` and that the ℓ² certificate only
gives `m ≤ 3`; R170 closed the ℓ² route at `e^γ`. But `‖d‖₁ ≥ |supp(d)|`, so a **support** bound
suffices — and a support bound is a *union bound over patterns*, exactly the shape of 143-A:

- patterns with support `≤ s`, entries in `{−2..2}`: `Σ_{j≤s} C(128,j)4^j`;
- each nonzero `D` has `|Res(D,Φ_256)| ≤ ‖d‖₁^{128} ≤ (2s)^{128}`, so at most
  `128·log₂(2s)/254 ≈ 3` primes above `2^254` divide it;
- admissible primes in `[2^254, 2^256]`, `p ≡ 1 (256)`: `≈ 2^241`.

| `s` | patterns | bad-prime density | fiber-1 range |
|---|---|---|---|
| 50 | `2^223.5` | `2^{−15.9}` | **`m ≤ 25`** |
| 52 | `2^228.8` | `2^{−10.6}` | `m ≤ 26` |
| 55 | `2^236.2` | `2^{−3.2}` | `m ≤ 27` |

> **Candidate Theorem 172-B.** For all but density `2^{−15.9}` of admissible primes, `𝔭` has no
> nonzero vector with entries in `{−2..2}` and support `≤ 50`; hence `max_λ N_m(λ) = 1` for all
> `m ≤ 25`.

That is an **eightfold extension of the proved fiber-1 range**, elementary, and in exactly the
almost-all-fields regime 143-A already occupies. It does not reach the binding weights
(`m ≈ 60–92`), so it does not close rung 4 — but it is the first provable movement on the tower's
base since the certificate, and it is a few hours of careful work, not a research programme.

## 6. Shorter directions, ranked

1. **Non-principality is free for almost all fields.** `N(d) ≥ p·m([𝔭]^{−1})` (R170 §4). By
   Chebotarev in the Hilbert class field, `𝔭` is principal for only a `1/h_K ≈ 2^{−63}` density of
   primes — so for *almost all* fields the certificate strengthens automatically. Worth ~1 bit,
   ineffective in the constant, but costless in the quantifier.
2. **The deep-hole literature is the *dense* version of our problem.** Coset weight `n−k−a` = rung
   `a`; rung 0 = deep holes. Cheng–Wan reduce deep holes to subset sums and apply the Li–Wan
   sieve — *the same reduction the campaign found*. It does not transfer because their ground set
   is all of `𝔽_p^*` (`~p` elements, mean `≫ 1`) while ours is `μ_256` with **mean ≈ 1**.
   **The prize sits at mean-one, where every equidistribution tool has zero averaging margin** —
   a fifth "why it is hard" anchor, and the most concrete one.
3. **The order hierarchy runs the wrong way.** R171: order-`N` gives `δ ≤ (1−ρ)/N`. So more
   moments *shrink* the range. Any route through bounded-order arguments is capped at
   `(1−ρ)/2`; the prize needs an argument with no order at all — which is what §4 asks for.
4. **Lattès.** R170 placed the fold (power) and its involution quotient (Chebyshev) in two of the
   three exceptional families. The third is Lattès — elliptic. If a hard attack stratum has an
   elliptic structure (R159's Möbius-twisted subset products are a candidate), that is where it
   would live. Speculative; one probe would be cheap.
5. **Bilinear/rank reading of §4.** "How many `c(T)` lie in a codimension-`a` subspace" is a rank
   question about the matrix `[c(T)]_{T}`; the crystal says one band of it has rank deficiency
   `n/2`. Bounding the number of `T` in a codim-2 subspace = bounding the *second* rank defect.
   Worth trying on small `n` exhaustively: **is the crystal the unique maximiser at rung 1?**
   That is a finite computation at `n = 16, 32` and would test the sharpness hypothesis directly.

## Fences

§1–§3 are **proved** (elementary algebra) and verified: `n=16` exhaustive (35/35 antipodal, rung 2
empty), `n=32` sampled (4000 crystal `T`, zero failures; 2000 rung-2, zero hits). §2 gives the
**upper** bound `δ*_list ≤ 126/256`, which the campaign already had — what is new is the
derivation and the identification of R122's `35`. §3 rules out only the full-band family. §4 is a
reformulation, not a result. §5's numbers are computed here but the theorem is **not yet written
out** — the counting is elementary and the `Res` divisibility step is R170's; treat as a
candidate until proved. §6 items are directions with their status marked. **No bound moved. The
prize is not proved.**
