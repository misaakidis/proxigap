# PRIZE ROUND 571 — toward the proof of the mod-3 law: the **arcsine identity** (`Λ(s(c)) = −ζ^c` exactly), the Eisenstein kernel, the Witt identification, the fully explicit component system — and a first stratum killed (**pure products die on the mass sieve**)

**2026-08-27. Pure derivation (no experiments, per instruction).** Every identity below is exact
algebra, hand-verifiable; the law is not yet proved, but it is now an explicit system in
classical objects, and its generic stratum is dead.

---

## 1. The arcsine identity `[P — three lines]`

`(1−t)³ − (1−t³) = −3t + 3t² = −3t(1−t)`, hence **exactly in `ℤ[ζ]`**:

> ### `Ψ_3(s(c)) = −ζ^c·s(c)`, i.e. `Λ(s(c)) = −ζ^c` — **the Fermat-quotient map `Λ = Ψ_3/z` sends a sine to (minus) its own argument point.** `Λ` is an arcsine. Also `L(ζ^j) = L(−1) = 0`: torsion is `L`-invisible, and `Λ(ζ^jx) = ζ^{2j}Λ(x)`, `Λ(−x) = Λ(x)`.

With the twisted-derivation law `Λ(uv) = u²Λ(v) + v²Λ(u)` (from `L(uv) = L(u)+L(v)`, B171):

> `Λ\big(∏_i s(c_i)^{ε_i}\big) = x²·Σ_i ε_i λ(c_i)` with `λ(c) = −ζ^c/s(c)²` — **the weight-2
> Eisenstein (`\csc²`) kernel on the domain**. The Fermat quotient of the circular family is
> Kummer's classical object: logarithmic-derivative/Bernoulli data of cyclotomic units.

## 2. The Witt identification `[P]`

`p_1³ = p_3 + 3(p_1p_2 − p_3) + 6e_3` gives `Ψ_3 = 2e_3 + zp_2 − p_3 = (p_1³ − p_3)/3`-adjusted
— i.e. **`Ψ_3` is the second Witt component `w_2` of the configuration's Teichmüller sum.** The
machine's mod-3 layer is Witt-vector arithmetic; the incompatibility law is a `w_2`-matching
obstruction; the char-3 degeneracy of Newton (`e_3` drops out mod 3) is exactly why `e_3` carries
independent (Witt/Artin–Schreier) information there.

## 3. The component system, fully explicit `[P]`

`ℤ[ζ_h]/3 ≅ 𝔽_q × 𝔽_q` (`q = 3^{φ(h)/2}`; the two primes over 3; components swap under
reflection). Per component (evaluation `ζ ↦ ω`, `ω` of order `h` in `𝔽_q^×`), the mod-3 residue
system for circular sheets with sine-words `\{c_i\}`, `\{c'_j\}` is:

> **(1)** `a²Σ_iε_iκ(c_i) = (a² − a_2) + ω(b² − b_2)` **(2)** `ωb²Σ_jε'_jκ(c'_j) = ` same RHS,
> where `κ(c) = ω^c/(1−ω^c)²`, `a = ∏(1−ω^{c_i})^{ε_i}`, and `a_2, b_2` are the fold values
> (`p_2` of the decoded configurations). Subtracting: `a²Σε_iκ(c_i) = ωb²Σε'_jκ(c'_j)` — the
> ratio; adding back either line — the realization. **The law = this explicit Eisenstein-kernel
> system has no solutions at the residue masses, in both components simultaneously.**

For **pure product words** (all `ε = +1`) even the fold value is multiplicative:
`a_2 = ∏(1 + ω^{2c_i})` (squaring kills the Prouhet signs and subset sums factor) — the entire
system becomes multiplicative-explicit.

## 4. First stratum killed: **pure products die on the mass sieve** `[P]`

A pure product of `t` sines with distinct subset sums decodes to a Prouhet set of mass `2^t`.
Two such sheets have masses `α, β ∈ \{4, 8, 16, …\}` (mass ≥ 3 excludes `t ≤ 1`), so
`α + β ≡ 0 \pmod 4` — **excluded by the residue's mass condition `m ≡ 2 \pmod 4`** (R550's
sieve). Hence:

> ### the residue's circular sheets are never generic sine-products: they must be **collision-degenerate Prouhet words** (subset-sum collisions merging/cancelling, mass not a 2-power) **or ratio words** (mixed `ε = ±1`) — the quasicrystal's *defect* configurations, once again. The law's remaining content lives exactly on the defect strata.

## 5. Status and the proof plan

Proved this round: §§1–4 (exact identities + the pure-product exclusion). Remaining for the law:
the defect strata — where subset-sum collisions make the decode non-multiplicative — against the
explicit system of §3. Two structural levers not yet spent: **(a)** the two components are
swapped by reflection while the system carries the asymmetric twists `ζ^{+1}, ζ^{−1}` — a
mirror-parity argument may force component-wise contradiction; **(b)** Kummer's formulas: the
`κ`-sums are Bernoulli-type character sums mod 3, where nonvanishing/independence results are
classical currency. **The law is not yet proved; the prize is not proved.**

## 6. Next

**(a)** The defect strata: write the decode of a collision-degenerate word (the merge/cancel
calculus) and run §3's system on it symbolically; **(b)** the mirror-parity lever on the two
components; **(c)** the Kummer/Bernoulli identification of the `κ`-sums.
