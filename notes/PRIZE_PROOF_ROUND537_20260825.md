# PRIZE ROUND 537 — the residue, located exactly: a small-subgroup Gauss sum below the cube's smoothing scale. General theorem **out of reach for principled reasons**; per-instance **cheaply decidable**

**2026-08-25. Analytical; the norm model checked at rank 8.** The residue — the free-strata value
count, equivalently the accident count — is reduced to an explicit exponential sum, and the sum
is diagnosed. Two independent obstructions block a general theorem, both structural rather than
effortful; the per-instance question stays cheap. This round does not close the residue; it
determines what kind of object it is.

---

## 1. The count, exactly `[P — orthogonality]`

By additive-character orthogonality, the number of ternary accidents at `p` is

> ### `\#\{v : v(ω) ≡ 0\} = \frac1p \sum_{λ∈F_p} \prod_{i<L}\big(1 + 2\cos(2πλω^i/p)\big)`

The `λ = 0` term is the main term `3^L/p`. **The error is governed entirely by exponential sums
over the multiplicative subgroup `μ_N`** — the product is large only when every `λω^i` is small
mod `p`, i.e. when `λ` lies in a Bohr set of the domain.

**A refinement of the main term** `[P]`: only vectors with `|N(v)| ≥ p` can be divisible by `p`,
so

> `\#\text{accidents} ≈ \#\{v : |N(v)| ≥ p\}\,/\,p`

which interpolates correctly between B137's hard threshold (`p > L^{L/2}` ⟹ the set is empty ⟹
zero accidents) and the naive `3^L/p` (when almost all vectors clear the threshold).

## 2. The effective weight floor `[M — model checked at rank 8]`

For a random ternary `v` of weight `w`, the conjugates satisfy `|σ(v)|^2 ≈ \mathrm{Exp}(w)`, so
`\log_2|N(v)|` has mean `(L/2)\log_2(w/e^γ)` and SD `≈ 10.5` at `L = 128`. Checked at `L = 8`:
predicted means `0.67, 3.01, 4.67, 5.96, 7.01, 7.90, 8.67` against measured
`1.71, 3.59, 5.47, 6.36, 7.28, 8.37, 9.04` for `w = 2…8`, with SD `≈ 2.0–2.6` against a model
`2.62`.

At deployed parameters (`L = 128`, `\log_2 p = 256`):

| `w` | mean `\log_2|N|` | `256` sits at |
|---|---|---|
| 16 (the AM-GM floor) | 202.7 | **+5.1 SD** |
| 24 | 240.1 | +1.5 SD |
| **29** | **257.6** | **−0.2 SD** |
| 40 | 287.3 | −3.0 SD |
| 128 | 394.7 | −13.3 SD |

> ### The **effective** weight floor is `w ≈ 29`, not the AM-GM floor of 16 — weight-16 accidents require the extreme flat tail.

## 3. Two obstructions to a general theorem `[the diagnosis]`

**(i) The subgroup is far too small for Gauss-sum technology.** §1's error term needs nontrivial
bounds on `\sum_i e_p(λω^i)` over `μ_N`. At the answer point the base domain is `μ_{256}` in a
field with `\log_2p = 256`, i.e.

> `N = p^{1/32}`

whereas nontrivial bounds over multiplicative subgroups require `|G| > p^{δ}` with `δ` around
`1/4`. We are two orders of magnitude of exponent below the known range — the *hard* regime of a
long-standing analytic problem, not a gap in our effort.

**(ii) The cube sits below the lattice's smoothing scale.** Since `𝔭 ⊂ ℤ^L`, the dual satisfies
`𝔭^* ⊇ ℤ^L`, hence `λ_1(𝔭^*) ≤ 1` and the smoothing parameter obeys
`η_ε(𝔭) ≳ \sqrt{\ln(1/ε)/π} ≈ 1.3`. The ternary cube's per-coordinate spread is `1 < 1.3`, so
**the volume/Gaussian heuristic is not justified** — which is precisely why the accident count is
erratic at every scale we can measure (B137's calibration finding, now explained).

*Two independent structural reasons, both saying the same thing: the count is a discrepancy
question in exactly the regime where discrepancy is not controlled.*

## 4. A near-miss worth recording `[observation]`

B137 showed the extremal accidents are **spectrally flat**. Exactly flat ternary vectors are
circulant-Hadamard-type objects, which are conjectured not to exist beyond trivial cases — so the
*extremal* accidents are conjecturally absent. But §2 shows the accidents that matter are only
**near**-flat (the tail at `w ≈ 29`), and no rigidity result is known there. The flatness
mechanism therefore explains the shape of the residue without bounding it.

## 5. What is *not* blocked `[P — the escape]`

The per-instance question remains cheap. At the base rank the instance has density

`\frac{128·\log_23}{256} = 0.79 < 0.9408`

so it is **low-density subset-sum**, decided by lattice reduction in dimension 128 — a routine
BKZ run per named prime, and classically cheaper than any quantum method (B132).

> ### So the honest final form is the **dichotomy**: MCA holds at `δ^*` unless the named prime admits a short ternary vector at rank 128 — and *that* is decidable, per instance, cheaply.

This is what the program has been converging on since R413's dichotomy theorem, now with the
general-theorem side shown to be blocked for stated reasons rather than merely unfinished.

## Fences

§1 is exact (orthogonality) and its refinement is immediate. §2's model is checked only at rank 8
and the small-`w` rows deviate as expected (the Gaussian approximation needs `w` large); the
deployed table is model-based, not measured. §3 cites the known ranges for subgroup Gauss-sum
bounds and a standard smoothing-parameter lower bound — the conclusion is that current technology
does not reach, not that a theorem is impossible. §4 is an observation, not a claim. §5's density
figure is exact. **The residue is not closed. The prize is not proved.**
