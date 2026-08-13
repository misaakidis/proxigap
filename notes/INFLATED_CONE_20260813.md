# NOT A CONE: THE ACCIDENT REGION IS A CONVEX BODY, AND THE BOUND ON IT IS LOSSLESS
**2026-08-13.** Asked whether "ray on a cone" is the right picture — inflated cone? hyperboloid?
convex cone? Answer: **all three guesses land, in different places, and none of them is "cone."**
The accident region is (i) **not a cone** — it is scale-covariant, not scale-invariant; (ii) a
**convex body**, the intersection of a ball with the convex side of the *multiplicative
hyperboloid* `Π_t x_t = p` — literally a rectangular hyperbola at `m = 2`, a degree-`m` surface
and *not* a quadric for `m > 2`; (iii) **a paraboloid near the flat ray**, inflating like `√θ`, so
its cross-section grows like `θ^{3.5}` and not the cone's `θ^{7}`. And the payoff is a theorem
that reframes the whole geometric half: **the banked AM-GM/cone bound is not an inequality
bounding the region — it *is* the region, exactly. There is zero slack to recover on the
geometric side.** Code `experiments/inflated_cone_20260813.py`, data
`notes/data_inflated_cone.txt`. HANDOFF untouched.

---

## 1. The three corrections to the picture

Work in the positive orthant of spectral magnitudes `x_t = |σ_t(α)|`, and set `y_t := log x_t²`.
The accident region is

`A(p,S) = { x > 0 : Σ_t x_t² ≤ S, Π_t x_t ≥ p } = { y : Σ_t e^{y_t} ≤ S, Σ_t y_t ≥ 2 log p }`.

**(G1) It is not a cone.** Scaling `x → λx` multiplies the norm by `λ^m` and the radius by `λ`;
`A` is scale-*covariant*. "Cone" was accurate only for the shape of the region's *empty limit*
(the freeze flank), where it degenerates onto the ray.

**(G2) It is convex — and this is new information, not a renaming.** In `y`-coordinates the ball
is the sublevel set of the convex `Σe^{y_t}` and the norm condition is a **half-space**;
equivalently in `x`, `{Π x_t ≥ p}` is the superlevel set of the concave geometric mean. So `A` is a
convex body: a Euclidean ball ∩ the convex side of `Π_t x_t = p`. Chord test on 200,000 random
catalogue pairs: **0 convexity violations**, as proved.

*Is that surface a hyperboloid?* Exactly at `m = 2` — `x₁x₂ = p` is a rectangular hyperbola, and
the region is the classical circle-and-hyperbola lens. For `m > 2` it has algebraic degree `m` and
no quadric contains it; fitting a general quadric to 4,000 sampled boundary points:

| `m` | quadric monomials | best-fit residual | quadric? |
|---|---|---|---|
| 2 | 6 | 2.6e−15 | **yes** |
| 3 | 10 | 2.3e−2 | no |
| 4 | 15 | 2.1e−2 | no |
| 8 | 45 | 9.1e−3 | no |

**(G3) Near the ray it is a paraboloid, and it inflates like `√θ`.** With `u_t := x_t²/‖w‖²`
(mean 1) and the deficit `D := −Σ log₂ u_t`, Taylor gives `D = ‖u−1‖²/(2 ln 2) + O(‖u−1‖³)`;
measured median relative error **0.0026** for `‖u−1‖ < 0.25`, degrading to 0.25 far out. So the
cross-section at deficit `θ` is a **ball of radius ~√θ**, giving volume `∝ θ^{(m−1)/2} = θ^{3.5}`
against a true cone's `θ^{m−1} = θ^{7}`. Measured on 2,000,000 generic (Rayleigh) spectra, the
local slope of `P(D ≤ θ)` runs `3.44 → 3.25 → 2.88` as `θ` goes `0.25 → 0.5 → 2`, converging to
**3.5** from below as `θ → 0`. **The user's "inflated cone" is the right phrase and the inflation
exponent is `1/2`.**

## 2. The atom on the ray — where the accident excess comes from

The ternary catalogue is not a generic point cloud on the sphere. It carries a **positive-mass
atom exactly on the flat ray**: 480 of 390,625 members have `D = 0` exactly, weight **0.0084**
multiplicity-weighted, against measure zero in the continuous model. The resulting excess over the
generic model, `P_cat(D ≤ θ)/P_gen(D ≤ θ)`:

| `θ` | 0.0625 | 0.125 | 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|---|
| excess | **17,416×** | 1,454× | 193× | 44× | 11× | 4× | 2× |

This is the same non-genericity measured last round as "the catalogue is 16% flatter than
Rayleigh," now localized: it is not a mild shift of the bulk, it is an **atom plus a heavy
near-ray tail**. And it is the geometric source of the accident excess found in
`DIVISIBILITY_HALF` §1 (true counts 35–75% above annealed): ternary vectors sit near the flat
direction far more often than random spectra do, and the flat direction is where the norm is
maximal. *Naming:* this is a **Bertrand-paradox** situation in the literal sense — the answer
depends entirely on which measure you put on the circle/sphere, and the two natural measures here
differ by four orders of magnitude at small `θ`.

## 3. The payoff: the geometric bound is lossless, and symmetry is why

Convexity means every supporting half-space is a valid certificate: any log-linear test
`Σ_t λ_t y_t ≥ c(λ)` with `c(λ)` the exact minimum over `A` (computable in closed form by KKT:
`e^{y_t} = (ν−λ_t)/μ`, `μ = (mν−1)/S`, one bisection in `ν`) certifies non-accident. So: **is the
banked AM-GM/cone bound the best member of that family?**

> **Theorem (losslessness).** For uniform `λ = (1/m,…,1/m)` the statistic is `(2/m)·log|N|` and the
> threshold is `(2/m)·log p`, so the uniform test is not an inequality *bounding* `A` — it is `A`'s
> **defining condition**, hence exactly lossless. Every non-uniform `λ` defines a half-space
> strictly containing `A`, hence is strictly weaker. Uniform is also the **unique
> Galois-equivariant** weight: `Gal(ℚ(ζ_16)/ℚ) ≅ (ℤ/16)^*` acts simply transitively on the eight
> embeddings, so the constant vector is its only fixed direction.

Measured exclusion power over the catalogue (fraction certified non-carrier; validity column
counts true carriers wrongly excluded, which must be 0):

| `λ` | `p=12,289` | `p=40,961` | `p=65,537` | carriers excluded |
|---|---|---|---|---|
| **uniform (AM-GM / the banked cone)** | **0.8354** | **0.9606** | **0.9838** | 0 |
| perturbed 10% | 0.7741 | 0.9391 | 0.9729 | 0 |
| perturbed 30% | 0.6777 | 0.8999 | 0.9538 | 0 |
| single embedding (extreme) | 0.5481 | 0.8360 | 0.9239 | 0 |
| Galois-breaking (0.30/0.02) | 0.6469 | 0.8866 | 0.9474 | 0 |

Every reweighting is valid and every one is weaker, exactly as the theorem says.

**What this does to the program's accounting.** Last round reported "the sphere buys 0.17–5.95
bits and the arithmetic must supply 3.5–20.7." That was stated as though the geometric bound might
be loose and recoverable. It is not: those bits are the *exact* geometric content of the accident
condition, and the missing bits are not hiding in a better height inequality. **The geometric half
is not merely spent — it is closed.** That is a stronger statement than last round's and it points
the same way as `DIVISIBILITY_HALF`: everything remaining is the step from *lies in the body* to
*divides*.

*Naming:* this panel is a miniature **Cohn–Elkies LP** — optimize a certificate function over a
symmetric body — with a negative answer for a familiar reason: the LP optimum sits at the
symmetric point, so symmetry saturates the relaxation and there is nothing for the dual to find.
That is a real (small) piece of evidence against the one method the crystallography note left
unforeclosed.

## 4. Bulk, not boundary

Where do carriers sit inside the body?

| `p` | #carriers | median `log₂(|N|/p)` | median `log₂|N| / log₂p` | frac within 1 bit |
|---|---|---|---|---|
| 97 | 30,784 | 6.60 | **2.00** | 0.083 |
| 641 | 4,864 | 4.09 | 1.44 | 0.289 |
| 3,329 | 1,152 | 0.00 | 1.00 | 0.667 |
| 12,289 | 128 | 0.00 | 1.00 | 1.000 |

The last column of the ledger is the ratio of available norm to required norm; at the prize point
that ratio is **1.9** (`CONCENTRATION_139` §C), which is the **`p = 97` row (2.00)**, not the
tight rows. So at the prize's operating point carriers sit **deep in the bulk** — only 8% within
one bit of the boundary. The relevant functional is the body's **volume**, not its surface;
isoperimetric and surface-area heuristics have nothing to bite on. The boundary layer takes over
only at the top of the height range (at `p = 12,289` every carrier has `|N| = p` exactly), which
is the frozen flank, not the strip.

## 5. Circle-topics harvest

Checked against the list, with honest verdicts — a naming is a naming:

| topic | verdict |
|---|---|
| **Gauss circle problem** | **real contact.** Our count *is* lattice points in a convex body, and the hard part there — the error exponent, conjectured `1/2+ε` — is literally the square-root cancellation `DIVISIBILITY_HALF` needs. Same wall, older name. |
| **Ford circles / Farey dissection** | **naming with a precise counterpart.** Last round's identity is a complete circle method over `𝔽_p`; the "major arcs" are the `f` with many small `|v_c|`, and the polynomial method (PM) is exactly the statement that no `f` has too many. Major-arc control, no minor-arc control. |
| **Inversive geometry** | **exact, small.** The involution `x_t ↦ p^{2/m}/x_t` preserves the boundary `Π x_t = p` and fixes precisely the flat point — a second symmetry pinning the same extremiser. |
| **Bertrand paradox** | **exact, and load-bearing.** §2: the answer depends on the measure, and the two natural measures differ by 17,000× at `θ = 0.0625`. |
| **Circle/sphere packing, Cohn–Elkies LP** | **contact, negative.** §3 is a miniature instance; symmetry saturates it. |
| **Isoperimetric inequality** | **no contact, now measured** (§4: bulk-dominated at the prize ratio). |
| Apollonius circle, Steiner chain, Poncelet, Villarceau, Descartes circle theorem | **no contact.** Listed so the negative is on the record rather than left as an untested suggestion. |

**Fences.** §1's G1–G2 are proofs plus a 200,000-pair check and a quadric-fit measurement; the
degree-`m` claim is standard algebra. G3's Taylor law is exact to the stated order and its
exponent is measured on a Monte-Carlo model, converging to 3.5 but not reaching it (smallest
reliable bin gives 3.44). §2's atom and excess are exact counts on the `N = 16` catalogue and do
not transfer to the prize scale without argument. §3's theorem is proved; the exclusion-power
table is a measurement at three primes at one scale. §4's identification of `p = 97` as the
prize-ratio analogue is a ratio match, not a proof of similarity. §5's verdicts are namings,
labelled as such. Nothing here advances the prize; the strip remains open — but the geometric
half is now closed rather than merely spent. HANDOFF untouched per instruction.
