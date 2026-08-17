# THE PRIZE — ROUND 160: both terminal statements are Littlewood–Offord problems — the crystal is the Erdős/Sperner extremal, Pascal's middle layer is the prize's extremal object, and Halász-with-certificate is the first genuine unconditional candidate for rung 4

**2026-08-17.** Treating the two terminal statements (R159's final map) with geometry,
Pascal/cellular automata, and attractors — and they collapse into one classical frame that names
everything the session has found.

## 1. (U) is a Littlewood–Offord problem

Theorem A says `N_m(λ) = #{weight-m signed subset-sums of the geometric progression
{αⁱ}_{i<128} hitting λ mod p}` — **the max fiber of a signed subset-sum map**: the classical
Littlewood–Offord quantity. The corpus's objects translate exactly:

| LO theory | the programme |
|---|---|
| increments | the geometric progression `αⁱ mod p` (torsion-derived) |
| max fiber | `max_λ N_m(λ)` — the attack classes |
| Erdős's theorem (max fiber `≤ C(n,⌊n/2⌋)`, extremal = equal increments) | **the crystal**: the `±` pairing makes increments cancel in pairs, and the extremal fiber is `C(128,65)` — *Pascal's middle layer of the folded increments* |
| Halász's inequality (fiber vs additive structure/energy of increments) | Theorem B + the theta: the energy inputs *are* the shell counts, and **the certificate (no relations of weight `< 16`) is the dispersion hypothesis** Halász-type bounds take |
| inverse LO (Tao–Vu, Nguyen–Vu: large fiber ⟹ increments in a small GAP) | large classes ⟹ the geometric progression has generalized-arithmetic-progression structure mod `p` — **sum-product territory** (multiplicative objects resist additive structure) |

Measured sanity (`n = 16`): max/mean fibers 2.6–4.5× at generic weights — the fiber landscape is
flat except for the paired structure, as LO predicts.

## 2. (D) is the same problem, multiplicatively

The general-position strata (R159) count subset-**product** fibers of the Möbius-twisted values
`ρ_s(τ) = (ξ_s−τ)/(ξ_r−τ)`; in log-form, subset-sums of 256 fixed vectors in `(ℤ/(p−1))³` — the
**sparse LO regime** (`2^{256}` subsets in a `2^{765}`-size group; mean fiber `< 1`; the question
is the max). The fold pairing again provides the Sperner structure
(`ρ_s(τ)ρ_s(−τ)` = the folded value), and the crystal-type fiber is again the central binomial of
the paired system. **Both terminal statements are max-fiber/LO problems for torsion-derived
increments, additive upstairs and multiplicative downstairs.**

## 3. Pascal, CA, attractors — at the exact center

- **Sperner = Pascal's width.** Erdős's proof of the LO theorem *is* Sperner's theorem: the
  widest antichain of the Boolean lattice is Pascal's middle layer. The prize's extremal object
  — `C(128,65)` — **is the width of Pascal's triangle for the folded increments**. The user's
  Pascal instinct lands at the exact center of both remaining statements.
- **The attractor.** The subset-sum accumulation is an additive CA on the target group; its
  attractor is the local-limit Gaussian profile; the crystal is the **central atom** of that
  attractor; and the inverse-LO theorems are precisely the statement "*only GAP structure beats
  the Gaussian attractor*" — the attractor formulation of both (U) and (D).
- The radial/angular split persists: the pairing (radial, fold) supplies the Sperner extremal;
  the increments' values (angular, arithmetic) supply the dispersion.

## 4. The two-case proof program (the round's actionable outcome)

> **Generic case.** Halász-type inequalities with the certificate as the dispersion input:
> no relations of weight `< 16` (proved, product formula) ⟹ the increments are
> `15`-wise-dispersed ⟹ fibers `≤ crystal · poly(n)`.
> **Structured case.** Inverse-LO: a beyond-crystal fiber forces GAP structure on the
> torsion-derived increments — additively a GAP containing a geometric progression
> (sum-product contradiction territory), multiplicatively a small multiplicative span of the
> `(ξ−τ)` values — and multiplicative relations among shifted roots of unity are **classified:
> the cyclotomic-unit lattice**, with index the class number `h⁻ = 2^{63.18}` — *the same
> arithmetic object as the upstairs residual*. The two chirality components meet in the
> cyclotomic units.

**Honest pricing.** Known LO/Halász machinery loses `poly(n) ≈ 2^{8}` factors: **too lossy for
rung 3's 2.85-bit budget, but comfortably inside rung 4's 122 bits of slack** (Open 140-A′ needs
only `N_m(𝔭) ≤ 2^{m/2+66}` on `[20,400]`). So:

> ### the LO route — Halász with the certificate as dispersion — is the first genuine unconditional candidate for closing the second-last rung (`δ = 124/256`).

The known circularity is contained: Halász's energy inputs are shell counts, and the certificate
plus the Jensen window (R137) supply them unconditionally exactly for the low weights the
inequality consumes.

## 5. Fences

§1's translation is exact for the class counts; the weighted (theta) version needs the standard
weighted-LO adaptation. §2's sparse-regime LO is nonstandard — classical LO lives in dense
regimes; the max-fiber question in the sparse regime is exactly our problem, not a solved import.
§3's identifications are exact (Sperner/Erdős; local-limit attractor) as statements about the
frame. §4 is a program: the Halász-for-rung-4 chain is *not* executed here — the precise
inequality (fixed-weight signed sums, sparse regime, mod `p`, certificate-grade dispersion) must
be stated and proved, and the GAP-case reduction to cyclotomic units is a direction with named
literature, not a theorem. Small-scale sanity is one prime, one `n`. **No bound moved. The prize
is not proved — but both of its remaining statements now have a single classical name, an
extremal object equal to Pascal's middle layer, and one funded unconditional target (rung 4 via
Halász).**
