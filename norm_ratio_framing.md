# The norm framing's distributional core: the accident sits in the under-weighted coset

*2026-07-20. Pushes on `4b773f4`'s relative-norm identity. Verification:
`experiments/norm_ratio_equidistribution.py`.*

## The reduction

`4b773f4`: a signed sum `α = Σ ±ζ^{k_i}` splits as `α = α₀ + ζα₁` (even/odd exponent
parts, `α_i` in the level-`(s/2)` span), and beyond-antipodal mod-`p` vanishing is
exactly `ζ ≡ −α₀/α₁`. So the accident count is

```
R(ζ) := #{ configs C : ratio(C) = ζ },     ratio(C) := −α₀(C)/α₁(C),
```
and Target E asks `R(ζ) = O(#configs / p)` — the annealed rate.

## Lemma (coset constancy) [PROVED, elementary]

> `R` is constant on cosets of `μ_{s/2}`.

*Proof.* Let `A`, `B` be the histograms over `𝔽_p` of the signed sums forming `α₀`,
`α₁`. For `u ∈ μ_{s/2}`, multiplication by `u` permutes `μ_{s/2}`, hence permutes the
signed-sum configurations and scales each sum by `u`; so `A[ux]=A[x]`, `B[ux]=B[x]`.
Then, with `R[r] = Σ_y B[y]·A[−ry]`,
```
R[ru] = Σ_y B[y] A[−ruy]  =(y→u⁻¹y)=  Σ_y B[u⁻¹y] A[−ry] = Σ_y B[y] A[−ry] = R[r].  ∎
```

**Consequence.** The primitive `s`-th roots are *exactly one* coset `ζ·μ_{s/2}`, so
```
R(ζ)  =  (2/s) · #{ C : ratio(C) ∈ ζ·μ_{s/2} }        EXACTLY.
```
Bounding the individual accident count at `ζ` is *identical* to bounding the
Galois-stable coset total — an identity, not an estimate. Measured spread across the
`s/2` primitive roots: **stdev = 0.000** (s=32 and s=64), as the lemma predicts.

## Measurement: where the ratio concentrates

`(k₀,k₁) = (3,3)` signed sums of `μ_{s/2}`, normalised to the annealed mean
`#configs/p`:

| | s=32, p=1153 | s=64, p=4289 |
|---|--:|--:|
| ratio on `μ_s` (all of it) | 2.140 | 1.711 |
| on the `μ_{s/2}` coset | **3.673** | ~2.47 |
| on `ζ·μ_{s/2}` — **the accident locus** | **0.607** | **0.948** |
| global `max/mean` over `𝔽_p` | 3.67 | 2.47 |

Two readings:

1. **The subgroup over-weighting is real but lives on the wrong coset.** The global
   maximum of `R` over all of `𝔽_p` coincides with the `μ_{s/2}`-coset value — the
   concentration is entirely there. Structurally: `α₀ = −uα₁` with `u ∈ μ_{s/2}` is a
   *rotation coincidence* between the two signed sums (diagonal-like), and gets a
   multiplicity boost. Landing in the primitive coset has no such mechanism.
2. **The accident locus is UNDER-weighted**, `0.607` and `0.948` — i.e. `R(ζ) ≤`
   annealed, rising toward 1 as `s` grows. That is exactly Target E's requirement,
   approached from below rather than violated from above.

## Status and honest scope

- Coset constancy: **[PROVED]**, and it makes "individual accident count" and
  "Galois-stable coset total" the same problem — a genuine simplification of the
  norm framing's target.
- The concentration/under-weighting split: **[MEASURED]**, two primes, and for the
  natural `(3,3)` shape. This is the *distributional core* of the norm framing, not
  the exact Target E count: the true object also carries the `Σa²` matching
  constraint, which this test does not impose.
- So this does **not** prove Target E. What it does is locate the danger: the ratio
  map's concentration is on `μ_{s/2}`, disjoint from the accident locus `ζμ_{s/2}`,
  and the accident coset is at or below annealed in every measurement.

**Next check.** Impose the `Σa²` constraint and re-measure the coset split; if the
`ζ`-coset stays `≤ 1` under the constraint, the norm framing reduces Target E to
bounding the `μ_{s/2}`-coset concentration away from the primitive coset.
