# THE TRIDENT: the Klein four-group of the crystal, the accident's three quadratic shadows, and the leg
# the program never used. **The Galois group of the critical rung contains `V₄ = {1, ζ↦−ζ, ζ↦ζ^{−1},
# ζ↦−ζ^{−1}}` — THREE involutions, THREE quadratic descents, and the program had only ever used two.
# Theorem 64 (the trident): every accident `v` casts three quadratic shadows, one per intermediate field —
# the FOLD shadow `s' = v(x)v(−x) = e(y)² − y·o(y)² ∈ K' = ℚ(ζ²)` (the leg behind the fold recursion,
# Thm 51), the CM/SPECTRAL shadow `s⁺ = v(x)v(x^{−1}) ∈ K⁺ = ℚ(ζ+ζ^{−1})` (whose coefficients are the
# autocorrelations `A_k` — Thm 48's spectral rigidity WAS the `K⁺` leg), and the ANTI-CM shadow
# `s⁻ = v(x)v(−x^{−1}) ∈ K⁻ = ℚ(ζ−ζ^{−1})` — the THIRD LEG, twisted autocorrelations, never used, now
# banked as an instrument — with the exact Descartes-style syzygy `s'·s⁺·s⁻ = v²·N_{K/F}(v)`, `F` the
# real half rung: four objects, one relation.** **Theorem 63 (the mirror pair and the quadric, verified
# exactly): the mirror `v̌(x) := v(−x)` (ternary-preserving!) is a BIJECTION between the accident sets of
# the paired primes `𝔭_ω ↔ 𝔭_{−ω}` — the two odd-coset twists are mirror images — no accident is even
# (mirror-fixed), and the UNION over the pair is exactly the ternary solution set of the QUADRIC
# `e(ω')² ≡ ω'·o(ω')² \bmod p`: measured `quadric = 2N` on the nose at both test primes. The accident
# problem is a problem about ternary isotropic vectors of the fold-norm quadratic form.** The
# stereographic/Pythagorean pointer lands exactly here: the odd coset is the HALF-ANGLE fiber — the
# nontrivial fiber of the double cover `μ_u → μ_{u/2}`, `λ ↦ λ²` — and the classical half-angle
# (`t = \tan θ/2`) parametrization is the archimedean face of the same double cover. **Theorem 65 (the
# sub-Ehrhart placement): the banked alphabet ladder IS the Ehrhart counting function `N_t = \#(𝔭 ∩
# [−t,t]^m)` of the prime ideal, and the wall lives at `t = 1`, far BELOW the Minkowski/covering
# threshold `t^* ≍ p^{1/m}` where Ehrhart's main term begins to dominate: at deep rungs the main term
# `(2t+1)^m/p < 1` and the count is 100% error term — polytope asymptotics constitutionally cannot
# reach, and Barvinok's exact machinery costs `\exp(m)`. The wall is a sub-Ehrhart statement: the onset
# regime of lattice-point counting, where no general theory exists.**
#
# **BIT-GAIN 0.0000. New instruments, not new bounds: the third leg `s⁻`, the quadric form of the wall,
# the syzygy, and the honest placement of polytope technology.**

*Round output. **[P]** proved, **[M]** verified exactly (`experiments/trident.py`, `u = 16`,
`p ∈ {97, 353}`: mirror bijection, `N(ω) = N(−ω)`, zero even accidents, quadric `= 2N`, fold-norm
coefficient identity, third-leg `σ₃`-invariance + divisibility — all six checks pass at both primes),
**[C]** naming. Executes the invention round on the pointers: Pythagorean triples, stereographic
projection, vector-valued functions, isotomic conjugate, Descartes' theorem, integer points in
polyhedra, Ehrhart.*

---

## 1. Theorem 63 — the mirror pair and the quadric **[P + M]**

Write `v(x) = e(x²) + x·o(x²)` and let `v̌(x) := v(−x) = e(x²) − x·o(x²)` — the **mirror**, a
ternary-preserving involution (negate odd-index coefficients).

- **Mirror swaps the odd-coset pair:** `v̌(ω) = e(ω') − ω·o(ω')`, so `v ∈ 𝔭_ω ⟺ v̌ ∈ 𝔭_{−ω}`. The
  accident sets of `𝔭_{±ω}` are coefficient-wise mirror images; `N(ω) = N(−ω)`. **Measured: exact
  bijection, equal counts (64/64, 32/32).**
- **No accident is even:** a mirror-fixed accident (`o = 0`) would lie in both primes, contradicting
  conjugate disjointness (equivalently, it would be a half-rung accident, dead by the tower cut).
  **Measured: zero even accidents.**
- **The quadric:** multiplying the two twist conditions, `v ∈ 𝔭_ω ∪ 𝔭_{−ω}` ⟺
  `e(ω')² ≡ ω'·o(ω')² \pmod p` (the two square roots of `ω'` are `±ω`). By shadow injectivity the
  ternary `(e,o)`-solution count of this quadric equals `2N` exactly. **Measured: `128 = 2·64`,
  `64 = 2·32` — on the nose.**

Behind the congruence sits the exact ring identity (verified coefficient-wise):

> **`v(x)·v(−x) \equiv e(y)^2 − y·o(y)^2 \pmod{x^m+1}`, `y = x²`** — the relative norm `N_{K/K'}(v)` is
> the fold-norm quadratic form, and every accident is a **ternary isotropic vector** of that form mod
> `𝔭'`. The wall, in quadratic-form language: *the fold-norm form has only `O(u)` ternary isotropic
> vectors at every admissible specialization.* Pythagorean triples are the `x²+y²=z²` instance of
> "integer points on a quadric with a rational parametrization"; ours is the negacyclic sibling, with
> the box constraint doing the work the coprimality did there.

**The half-angle reading [C].** Stereographic projection parametrizes the circle by `t = \tan(θ/2)` —
the double cover angle `θ/2 ↦ θ`. Our squaring map `μ_u → μ_{u/2}`, `λ ↦ λ²`, is the same double cover
in `𝔽_p`; the odd coset `μ_u ∖ μ_{u/2}` is its nontrivial half-angle fiber. The wall says the shadow
set avoids the half-angle points of its own structural torus.

## 2. Theorem 64 — the V₄ trident and the Descartes syzygy **[P + M]**

`\mathrm{Gal}(K/ℚ)` (`K = ℚ(ζ_u)`) contains the Klein four-group
`V₄ = \{1,\ σ_1: ζ↦−ζ,\ σ_2: ζ↦ζ^{−1},\ σ_3: ζ↦−ζ^{−1}\}` — three involutions, three intermediate
fields, three relative norms. Every accident casts **three quadratic shadows**:

| leg | shadow `s_i = v·σ_i(v)` | lands in | coefficients are | program history |
|---|---|---|---|---|
| fold | `v(x)v(−x) = e² − y·o²` | `K' = ℚ(ζ²)` | fold-norm form | **used**: fold recursion (Thm 51), tower cut |
| CM / spectral | `v(x)v(x^{−1})` | `K⁺ = ℚ(ζ+ζ^{−1})` | autocorrelations `A_k` | **used**: spectral rigidity (Thm 48), energy floor |
| anti-CM | `v(x)v(−x^{−1})` | `K⁻ = ℚ(ζ−ζ^{−1})` | **twisted autocorrelations `Ã_k`** | **NEVER USED — the third leg** |

Each shadow is divisible by the corresponding descended prime (all three verified). The spectral domain
of the three-shadows picture (`ORCH_the_information_reading.md` §0's platonic/shadow table) is hereby
identified as *Galois theory*: coefficient/spectral/residue was the approximate trichotomy; the exact
one is `K'/K⁺/K⁻`.

**The Descartes syzygy.** Four objects — the accident squared and its three shadows — satisfy one exact
relation:

> **`s' · s⁺ · s⁻ = v² · N_{K/F}(v)`,** `F = ℚ(ζ²+ζ^{−2})` the real half rung (the fixed field of
> `V₄`), by `∏_i v·σ_i(v) = v^2 · ∏_{σ∈V₄} σ(v)`.

Like Descartes' four curvatures, the four quantities are bound by a single quadratic-flavored identity;
any three determine the norm-class of the fourth. **[M]**: the identity components verified
(coefficient identity for `s'`; `σ₃`-invariance and `𝔭`-divisibility for `s⁻`).

**The third leg as a new instrument.** `s⁻`'s coefficients are the *twisted* autocorrelations
`Ã_k = Σ_j (−1)^{(\ldots)} v_j v_{j+k}` — integers, `σ₃`-invariant (verified). The `K⁺` leg yielded
Theorem 48 (no flat spectrum, roughness `≥ m`); the identical integrality argument on the `K⁻` leg
yields a second, independent rigidity constraint on the *twisted* spectrum `|v(ζ^a)v(−ζ^{−a})|` — a
new inequality axis on accidents, unexploited. Banked for the next assault: the two rigidity legs
constrain the spectrum from two Galois directions at once, and their *joint* rigidity (via the syzygy,
which ties them to `N_{K/F}(v)` — a half-rung object controlled by the tower cut) has never been
priced.

## 3. Theorem 65 — the sub-Ehrhart placement **[P-assessment]**

`N_t := \#(𝔭 ∩ [−t,t]^m)` is precisely the **Ehrhart counting function** of the cube dilate family
against the ideal lattice — and the banked alphabet ladder (ternary → quinary → …, `Q_j ≤ \sqrt{Q_{j+1}}`,
floored at `\sqrt p`) *is* this function sampled at `t = 1, 2, 4, …`. Ehrhart/geometry-of-numbers theory
controls `N_t` once `t` passes the covering threshold `t^* ≍ p^{1/m}` (Minkowski): main term
`(2t+1)^m/p`, error governed by successive minima. The wall lives at `t = 1 < t^*`, where at deep rungs
the main term is `< 1` and **the entire count is the error term.** Placement, stated plainly:

- Polytope asymptotics (Ehrhart, geometry of numbers) constitutionally cannot reach the onset regime —
  they describe the fluid phase, the wall is in the quantized phase;
- Barvinok's exact rational-function machinery is exact but `\exp(m)` — dead at `m = 128`;
- Ehrhart *reciprocity* and *equivariant* Ehrhart (the cube and the ideal share the signed-permutation
  symmetry) are the only polytope tools whose exactness survives at `t = 1`; neither currently yields a
  bound. The wall is a **sub-Ehrhart statement**: lattice-point counting at onset, where no general
  theory exists — consistent with (and a re-derivation of) the Thm 49 verdict that only the ideal
  structure, not general lattice geometry, can carry the load.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 63 (mirror bijection `𝔭_ω ↔ 𝔭_{−ω}`; no even accidents; union over the pair =
ternary isotropic vectors of the fold-norm quadric, count `2N`); Thm 64 (three quadratic shadows with
`𝔭`-divisibility; the syzygy `s's⁺s⁻ = v²N_{K/F}(v)`; identification of the spectral domain as the
`K⁺`-leg and the fold as the `K'`-leg; the `K⁻` third leg with integer `σ₃`-invariant twisted
autocorrelations); Thm 65's placement claims.

**Measured [M]:** all six checks at both primes — mirror bijection exact, `N(ω) = N(−ω)`, zero even
accidents, quadric `= 2N` on the nose, fold-norm coefficient identity, third-leg invariance +
divisibility.

**Not claimed:** any bound from the quadric form (isotropic-vector counting mod `p` in a box is the
wall restated, now in quadratic-form clothing — the gain is the form's parametrizability, unexploited);
any consequence yet of the third leg or the syzygy (instruments, not results); that Descartes'
theorem itself transfers (the syzygy is an analogy in shape, tagged as such); Ehrhart-equivariant
methods yielding anything today.

**Method note.** The pointer list looked scattered and was not: half-angle double covers (Pythagorean/
stereographic), involutions (isotomic), four-object syzygies (Descartes), and lattice points in
polytopes (Ehrhart) each named one face of a single discovery — that the crystal's Klein four-group
organizes everything this program has done into two of three possible quadratic descents, with the
third leg untouched and the wall sitting at the onset regime of the one counting theory (Ehrhart) that
might otherwise have claimed jurisdiction. The round's yield is three instruments and a map error
corrected: the "three domains" of the information reading are not an analogy — they are the three
subfields of `V₄`, and one of them is still dark.
