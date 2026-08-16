# THE PRIZE — ROUND 112: where Open 111-A actually binds, and whether the prime-ideal lattice is generic
**2026-08-16.** R111 reduced the attack-side residual to one number,
`ρ_σ(L∖0) = Σ_{r∈L∖0}q^{‖r‖²} ≤ 6.215`. This round locates **where** that sum could fail, measures
whether the lattice `L` is generic, and checks the literature for a structural obstruction. All
three come back favourable, and the second gives the margin a name.

> **A. NO SINGLE VECTOR CAN DO IT — THE CERTIFICATE ALREADY BEATS IT BY A FACTOR OF SIX.**
> A lone `r` violates `ρ_σ(L∖0) ≤ 6.215` only if `q^{‖r‖²} > 6.215`, i.e.
>
> > **`‖r‖² < ln(1/6.215)/ln q = 2.68`, i.e. `‖r‖² ≤ 2` — while the certificate gives `‖r‖² ≥ 16`.**
>
> **B. SO A VIOLATION IS PURELY A MULTIPLICITY EVENT, AND IT IS CHEAPEST AT THE THETA PEAK — NOT AT
> THE MINIMUM.** Writing `n_j = #{r ∈ L : ‖r‖² = j}` against its random-lattice expectation
> `r_{128}(j)/p`:
>
> | `‖r‖² = j` | 16 | 32 | 64 | **92** | 128 | 192 | 256 |
> |---|---|---|---|---|---|---|---|
> | `log₂ r_{128}(j)` (all of `ℤ^{128}`) | 82.3 | 132.4 | 193.7 | **226.9** | 256.7 | 293.6 | 319.7 |
> | `log₂` needed `n_j` | 18.4 | 34.2 | 65.7 | **93.3** | 128.7 | 191.8 | 254.8 |
> | `log₂` expected `n_j` | −172.7 | −122.6 | −61.3 | **−28.1** | 1.7 | 38.6 | 64.7 |
> | **concentration needed** | 2^{191.1} | 2^{156.8} | 2^{127.0} | **2^{121.6}** | 2^{127.0} | 2^{153.2} | 2^{190.1} |
>
> > **The binding regime is `‖r‖² ≈ 92`, the theta peak, and the adversary needs `2^{121.6}` times
> > the expected count there.** At the minimum norm the demand is `2^{191}` — the minimum-norm
> > question (R111 §7.2) is therefore **not** where the difficulty is.
>
> **C. THE MARGIN, NAMED.** The Gaussian heuristic puts `λ_1(L)² ≈ 124` (the expected count first
> reaches 1 at `j ≈ 124`). The criterion only "feels" vectors of squared norm `≲ 2.7`. **So `L`'s
> real shortest vectors are `2^{121}` times too long to matter**, and that — not any cancellation —
> is what the 114-bit margin is.
>
> **D. `L` MEASURES GENERIC (or better).** `n = 32`, `h = 16`, meet-in-the-middle over `|r_i| ≤ 2`
> (96.7% of the theta mass):
>
> | `p` | 9,601 | 251,297 | 515,969 | 792,769 |
> |---|---|---|---|---|
> | `λ_1(L)²` measured | 6 | 8 | 9 | 11 |
> | certificate `p^{2/φ(n)}` | 3.15 | 4.73 | 5.18 | 5.46 |
> | `ρ_σ(L∖0)` measured | 25.14 | 0.9649 | 0.3895 | 0.2246 |
> | random-lattice `(θ(q)^h−1)/p` | 26.40 | 1.0087 | 0.4913 | 0.3198 |
> | **ratio** | **0.952** | **0.956** | **0.793** | **0.702** |
>
> > **Every ratio is `≤ 1`: the prime-ideal lattice is at least as *sparse* in short vectors as a
> > random lattice of the same determinant, and its minimum sits well above the certificate.**

---

## 1. The exact Abel form

`Σ_{r∈L∖0}q^{‖r‖²} = (1−q)·Σ_{R≥λ_1²} N(R) q^R`, `N(R) := #{r ∈ L∖0 : ‖r‖² ≤ R}`.

So Open 111-A is a bound on the **counting function of `L`**, weighted by `q^R`, and §B says the
weight puts essentially all of its demand at `R ≈ 92`. Any bound of the shape
`N(R) ≤ c·2^{(0.985−δ)R}` for `R ≥ 16` closes it once `(1−q)c·2^{−16δ}/(1−2^{−δ}) ≤ 6.215`.

## 2. Literature check — no structural obstruction, and the reason

The known structure theorems for prime-ideal lattices in power-of-two cyclotomic fields are about
**nearly-inert** primes: [Pan–et al., EUROCRYPT 2021] and the 2026 follow-up characterise `λ_1`
exactly for `p ≡ 3,5 (mod 8)` and `p ≡ 7,9 (mod 16)`, where `𝔭` is close to `(p)` and the shortest
vector descends to a subfield. The general upper bound offered there, `⁴√(2^{2n+1}p)`, is far above
our regime and vacuous here.

> **The prize's primes are the complementary case — `p ≡ 1 (mod 256)`, split completely, residue
> degree 1 — which none of those theorems touch, and which §D measures as generic.** The subfield
> descent that makes the nearly-inert cases easy has nothing to descend to when `f = 1`.

That is a **negative** literature result and it cuts the right way: the structure that would create
anomalous short vectors is exactly the structure a completely split prime does not have.

## 3. What "for most primes" buys, and what it does not

R111-C proves the density of bad primes is `≤ 2^{−107.53}`. LANDING §11 fixes the prize's setting as
*prime-order or `< 2^256` field* — **quantified, not a single named field.** So:

- **What is proved.** For all but a `2^{−107.53}` density of prime fields, the coset-structured
  attack cannot beat `δ* = 0.4921875` at `ρ = 1/2` — i.e. the attack-side pinning of R83/R87/R94 now
  holds for **almost every** field rather than conditionally on the ternary criterion.
- **What is not.** The prize asks for a statement about the field in play. A density bound does not
  give it. (And the safety side is untouched.)
- **What is newly practical.** For any *concrete* `(p, α)`, Open 111-A is a **dimension-128 lattice
  computation with `det = p`** — routine for BKZ. The residual is therefore *decidable per
  instantiation*, which it was not when it was phrased as "no ternary vector exists".

## 4. Fences

§A and the Abel identity in §1 are exact. §B's table uses the exact theta weights convolved to
`‖r‖² ≤ 900`, but "expected `n_j`" is the **random-lattice** count `r_{128}(j)/p` — a heuristic, and
the whole point of Open 111-A is that it is unproved for the actual `L`. §C's `λ_1(L)² ≈ 124` is the
Gaussian heuristic, not a theorem; the proved lower bound is `16` and there is no proved upper bound
below Minkowski's `≈ 2050`. §D is measured at `h = 16` only, at four primes, with the box `|r_i| ≤ 2`
(3.3% of the theta mass is outside it, so the measured `ρ` is a slight under-count — which makes the
"ratio ≤ 1" reading marginally optimistic, by at most that 3.3%). §2 rests on abstracts, not on full
readings of the two papers; the `⁴√(2^{2n+1}p)` bound in particular I have not verified in its own
normalisation. **No new bound on the prize is proved here; R111's reduction is localised and
stress-tested. The prize is not proved.**
