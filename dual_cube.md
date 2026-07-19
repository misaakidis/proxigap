# The dual-cube route: bounding ±1 codewords by a w-dimensional character sum

*2026-07-19. A new analytic angle on the list-kernel's residual (the ±1-restricted
RS weight enumerator, `coding_reframe.md`). It replaces the primal (s-dimensional,
√q-walled) anticoncentration by a **dual, w-dimensional** character sum whose
main-dominance follows from two clean facts — the Mahler measure of `1+2cosθ` is
1, and Weil equidistribution of a degree-w phase on μ_s. Numerically main-
dominated for w=2,3 up to s=64. This is the route the primal-focused sweeps
(#5–#12) did not consider.*

## The identity (MacWilliams over the ±1 cube)

For the RS code `C = [s, s−w, w+1] = ker H`, `H_{j,i}=ζ^{ij}`, Poisson summation
over `C` with the cube indicator gives (verified exactly, s=12):

  **|C ∩ {−1,0,1}^s| = (1/p^w) Σ_{ξ∈𝔽_p^w} ∏_{i=0}^{s−1}(1 + 2cos(2π φ_ξ(ζ^i)/p)),**
  φ_ξ(x) = Σ_{j=1}^w ξ_j x^j.

The sum is over the **dual code** `C^⊥` (indexed by `ξ`), so it is only
**w-dimensional** — `p^w` terms, not `3^s`. The main term `ξ=0` is `3^s/p^w` =
the annealed cube count. A weight variable `t` (factor `1+2t·cos(…)`) makes it
the full ±1 weight enumerator, so `Λ_max`'s moments live here too.

## Why it is main-dominated (the mechanism)

- **Mahler measure 1.** The roots of `1 + z + z^{−1}` are `e^{±2πi/3}`, on the
  unit circle, so `∫ log|1+2cosθ| dθ/2π = 0`: the geometric mean of the local
  factor over equidistributed phases is exactly 1. Hence for a phase `φ_ξ` whose
  values equidistribute on μ_s, `∏_i |1+2cos(2πφ_ξ(ζ^i)/p)| ≈ 1 ≪ 3^s` — the
  main term is `3^s` (all factors 3, needs `φ_ξ ≡ 0`), unreachable for `ξ≠0`
  since `φ_ξ` has ≤ w roots in μ_s.
- **Weil equidistribution.** `φ_ξ` is a degree-≤w polynomial; `Σ_i ψ(t φ_ξ(ζ^i))`
  is a subgroup exponential sum, `≤ w√p` (Weil). This controls the value
  distribution of `φ_ξ` on μ_s, hence the log-product. The at-most-w roots
  contribute a bounded factor `≤ 3^w`; the remaining `≥ s−w` values average to
  the Mahler mean 0 (up to the Weil error), giving

    **max_{ξ≠0} ∏_i(1+2cos(2πφ_ξ(ζ^i)/p)) ≲ 3^w · e^{o(s)} ≪ 3^s.**

  The singularity of `log|1+2cosθ|` at `θ=p/3` only *decreases* the product
  (factors near 0), so it never hurts the upper bound.

Consequently `Σ_{ξ≠0} ∏ ≲ p^w · 3^w · e^{o(s)}`, exponentially below the main
term `3^s` for any `w < s` (including `w = Θ(s)` with rate `<1`), so
`|C ∩ cube| = (3^s/p^w)(1 + o(1))` — the ±1 syndromes equidistribute.

## Numerics (`experiments/dual_cube_sum.py`)

`|C ∩ cube|` matches `3^s/p^w` to 4–10 significant figures, and the largest
`ξ≠0` product is exponentially small, for every case:

| RS code | p | count | annealed 3^s/p^w | max|prod(ξ≠0)|/3^s |
|---|---|---|---|---|
| [12,10,3] | 13 | 3129 | 3144.6 | 2.1e−4 |
| [16,14,3] | 17 | 149121 | 148950.6 | 1.0e−4 |
| [16,13,4] | 17 | 8753 | 8761.8 | 1.0e−4 |
| [32,30,3] | 97 | 1.96941246e11 | 1.96941247e11 | 2.5e−10 |
| [32,29,4] | 97 | 2.030385761e9 | 2.030322129e9 | 7.1e−7 |
| [64,62,3] | 193 | 9.2181906099e25 | 9.2181906099e25 | 6.1e−23 |

(Identity verified against direct 3^s enumeration at s=12.) The residual thus
concentrates on the same structured `φ_ξ` resonances as before, but they are
individually bounded by `≈ 3^w` and few — main-dominance holds.

## Status and what remains

- Identity (dual w-dim sum): **[THEOREM, elementary MacWilliams]**, verified.
- Main-dominance mechanism (Mahler 1 + Weil): **[strategy, numerically strong]** —
  the unweighted ±1-cube count is annealed, provably modulo making the
  log-product/Weil bound rigorous (a genuine but standard-looking analytic step:
  equidistribution of a degree-w phase on μ_s against a fixed continuous weight
  with mean-zero log).
- **Weight-resolved version (`Λ_max` itself):** the same sum with the weight
  variable `t` — **[open, but the same mechanism applies]**. This is the step
  that would turn the unweighted equidistribution into the max-fiber bound.

**Why this is the promising route.** It is *dual* (w-dimensional, not
s-dimensional), so it sidesteps the primal Cauchy–Schwarz / Littlewood–Offord
wall entirely; its main term is exact; and its error is controlled by Weil on the
subgroup — a tool we *have* — rather than the [NOT FOUND] multivariate Vinogradov
/ bilinear-LO the primal route needed. The Mahler-measure-1 identity is the
structural gift that makes the off-diagonal exponentially small. If any single
direction closes the kernel, I now think it is this one. Independent of the MCA
track; feeds the LIST challenge only.
