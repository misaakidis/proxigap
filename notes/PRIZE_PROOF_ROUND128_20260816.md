# THE PRIZE — ROUND 128: the domain's own fold, worked out — and it does not beat R119
**2026-08-16.** Asked to understand conjecture 126-A **on our domain** and look for a structural
proof rather than a general one. The domain's structure is the fold — the `ζ²`-action and the
subfield tower — and R113 §A already has the exact identity for it. Working the single step out
gives a valid new chain and a **worse** number than R119's. Recording it, and the reason, because the
reason is a clean quantitative statement about why the subfield tower cannot help.

> **A. THE CHAIN (valid).** Splitting `r = (A,B)` by parity of index, with `γ = α²` and
> `S(μ) := Σ_{A ∈ ℤ^{h/2} : A(γ)≡μ}q^{‖A‖²}` the coset theta of `L_{h/2}` (the prime of
> `ℤ[ζ_{n/2}]` above `p`), R113 §A gives `ρ_q(𝔭) = Σ_μ S(μ)S(α^{h−1}μ)` **exactly**. Since
> `μ ↦ α^{h−1}μ` is a bijection, Cauchy–Schwarz gives `ρ_q(𝔭) ≤ Σ_μ S(μ)²`; expanding by
> `d = A−A' ∈ L_{h/2}`, completing the square and applying Banaszczyk to `ℤ^{h/2}`:
>
> > **`ρ_q(𝔭) ≤ Σ_μ S(μ)² ≤ θ(q²)^{h/2}·ρ_{√q}(L_{h/2})`.**
>
> **B. WHY IT LOOKED PROMISING.** `L_{h/2}` has norm `p` in a field of degree `h/2`, so its
> certificate is `‖r‖² ≥ p^{4/h} = 250.5` — **four times the exponent** of `𝔭`'s own `p^{2/h} = 15.8`.
> And `θ(q²)^{64} = 2^{38.60}` is small. If the second factor were `≈ 1` the bound would be
> `2^{38.6}`, a 102-bit gain.
>
> **C. IT IS NOT `≈ 1`, AND THAT KILLS IT.** The second factor lives at nome `√q = 0.7108`, where
> `θ(√q)^{64} = 2^{102.46}` and the exact mass of `ℤ^{64}` beyond `‖r‖² = 251` is **`2^{66.02}`** —
> the certificate does *not* make it negligible. So
>
> > **`ρ_q(𝔭) ≤ 2^{38.60}·2^{66.02} = 2^{104.62}`, against R119's `2^{102.46}`.** Marginally worse.

---

## 1. My error, on the record

I first asserted the bound was `2^{38.6}` by assuming `ρ_{√q}(L_{64}) ≈ 1` "because its certificate
is 251". That reasoning is wrong: a certificate bounds the *smallest* norm, and whether the
resulting tail is negligible depends on the nome. Here the nome is `√q`, not `q`, and at `√q` the
ambient distribution of `‖r‖²` over `ℤ^{64}` has mean `95.4` and standard deviation `17.3`, so
cutting at `251` is only `9` standard deviations — worth `2^{−36}` of a total of `2^{102.46}`.
**`2^{66}`, not `1`.**

The first numerical check I ran also reported the inequality "failing", which was a second error:
it compared `Σ_μS(μ)²` against `θ(q²)^{h/2}` alone, omitting the `ρ_{√q}(L_{h/2})` factor the
inequality actually carries. Corrected, the chain holds at every prime tested (`n=16`,
`p = 257…2593`), with residual discrepancies at the 5th decimal from identical-box truncation on the
two sides.

## 2. The lesson, stated quantitatively

The fold trades **dimension for nome**: it halves the dimension (`h → h/2`, good) but raises the
nome (`q → √q` in the surviving lattice term, bad). The certificate gained is `p^{2/h} → p^{4/h}`,
a factor `p^{2/h} = 15.8` in the *threshold*; the nome cost is `θ(q) → θ(√q)`, a factor
`2^{(1.6033−1.1010)·64} = 2^{32.1}` in the *ambient mass*. Net at the prize:

| quantity | at nome `q`, dim 128 | at nome `√q`, dim 64 |
|---|---|---|
| ambient theta | `2^{140.93}` | `2^{102.46}` |
| certificate | `‖r‖² ≥ 16` | `‖r‖² ≥ 251` |
| mass beyond the certificate | `2^{140.93}` (cut removes nothing) | `2^{66.02}` |

> **The fold buys `74.9` bits of tail suppression and pays `38.6` bits for `θ(q²)^{64}` — net
> `36.3` bits, against R119's `38.5`.** The two routes are within two bits of each other, and
> neither is close to the `138.3` needed.

This is R113 §B's conclusion ("the fold is self-similar and cannot amplify") isolated to a single
comparison, and it now covers the single-step version R113 did not compute — R113 only reported the
fully iterated chain (`2^{136.46}`).

## 3. What this says about looking for a structural proof on the domain

The domain offers exactly three structures, and all three are now measured against the same target:

| structure | best bound | gain over trivial |
|---|---|---|
| conjugate primes (coprimality + isometry) | `2^{102.46}` (R119) | **38.5 bits** |
| the fold (subfield tower, `ζ²`-action) | `2^{104.62}` (here) | 36.3 bits |
| the norm certificate alone | `2^{140.93}` | 0 |

> **Every structural feature of the domain is worth about the same 37 bits, and the target needs
> 138.3.** That is a strong indication that no single-structure argument closes it, and that
> conjecture 126-A — a statement about balance, which is a property none of these three routes
> uses — is genuinely the different ingredient.

## 4. Fences

§A's identity is R113's, verified there to six decimals at six primes; the Cauchy–Schwarz and
Banaszczyk steps are one line each. §C's `2^{66.02}` is computed exactly by convolving the
one-coordinate law at nome `√q` sixty-four times up to `‖r‖² ≤ 1500`; mass beyond that cap is
smaller still, so `2^{66.02}` is a slight under-count and the bound `2^{104.62}` is if anything
optimistic. §2's arithmetic is exact. §3's table compares three bounds computed under the same
conventions but is a reading, not a theorem — a combination of the three structures is not excluded
by anything here. **This round produces no improvement; it closes a route and records why. The prize
is not proved.**
