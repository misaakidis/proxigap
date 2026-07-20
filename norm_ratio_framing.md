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


## Part II — under the `Σa²` constraint (the actual Target E object)

The check promised above, now done (`experiments/norm_ratio_with_Q.py`). Pairs of
triples `(T,T')` from `μ_n` with `q(T)=q(T')`, decomposed by `4b773f4`:
`α = 0 ⟺` (`α₁=0` and `α₀=0`) [structural] or (`α₁≠0` and ratio `= ζ`) [accident].

**Validation.** `R_3 = structural + accident` reproduces the known values exactly,
and in *every* case the structural part is **exactly `D_3`**: 22336 (n=16), 187520
(n=32), 1536256 (n=64). The char-0 part is precisely the diagonal.

| p | n | n/√p | accidents | `R[ζ]`/annealed | `ζ`-coset | `μ_{n/2}`-coset |
|--:|--:|--:|--:|--:|--:|--:|
| 97 | 16 | 1.62 | 1440 | 0.515 | 0.540 | 4.48 |
| 113 | 16 | 1.51 | 0 | 0.000 | 0.000 | 5.68 |
| 193 | 16 | 1.15 | 0 | 0.000 | 0.000 | 9.69 |
| 257 | 16 | 1.00 | 144 | 0.154 | 0.154 | 12.91 |
| 337 | 16 | 0.87 | 576 | 0.806 | 0.806 | 16.93 |
| 401 | 16 | 0.80 | 0 | 0.000 | 0.000 | 20.14 |
| 577 | 16 | 0.67 | 0 | 0.000 | 0.000 | 28.98 |
| 929 | 32 | 1.05 | 0 | 0.000 | 0.470 | 16.91 |
| 1153 | 32 | 0.94 | 0 | 0.000 | 0.065 | 23.79 |

**`R[ζ] ≤ annealed` in every case** (max 0.806, zero in six of nine) — Target E's
requirement, never approached. Accidents are *sporadic and arithmetic*: present at
`p = 97, 257, 337`, absent at `113, 193, 401, 577`. The apparent "growth" of the
`ζ`-coset noted from two points in Part I (0.065 → 0.331) is **not a trend** — across
this wider sample the value bounces without monotonicity.

**The concentration is explained.** The `μ_{n/2}`-coset value grows `∝ p` (4.48 → 28.98
as `p: 97 → 577` at fixed `n`, a 6.5× rise for a 5.9× rise in `p`): that coset carries a
`p`-independent *structural* population while the annealed mean scales as `1/p`. It is
disjoint from the accident locus.

### Scope correction to Part I's lemma

**The coset-constancy lemma does *not* survive the `Σa²` constraint.** Scaling by
`u ∈ μ_{n/2}` multiplies `q` by `u²`, so it does not preserve the `Q`-buckets, and the
invariance argument breaks. The data confirms it: at `n=32`, `R[ζ]=0` while the
`ζ`-coset average is `0.470` / `0.065` — non-constant. Part I's lemma is therefore
valid only for the *unconstrained* model.

### What replaces it [DERIVED + VERIFIED exactly]

Under `Q` there is a different symmetry. Scaling every element by `ζ` preserves the
constraint pairing and *swaps parities*, giving `α₀' = ζ²α₁`, `α₁' = α₀`, hence

> `R[r] = R[ζ²/r]`,  an involution of the ratio line — **with `ζ` as a fixed point**
> (`ζ²/ζ = ζ`).

Verified exactly: **0 violations out of `p−1`** at `(257,16)`, `(337,16)`, `(1153,32)`.

This is the sharper structural statement. The accident value `ζ` is not a generic
point of a coset — it is a **fixed point of the symmetry acting on the ratio line**,
which is a far more rigid position, and the measured mass there is `≤` annealed with
no trend in any direction.
