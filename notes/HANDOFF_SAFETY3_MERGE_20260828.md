# HANDOFF — safety(3) in merge/ANF coordinates (R654–R657)

**2026-08-28.** Where rung-3 safety stands after this arc, in the form the next session needs.

## The object (get this right first — R654 got it wrong)

The prize configuration at conductor `2h` is a **ternary vector of length `h`** in
`ℤ[ζ_{2h}] = ℤ[x]/(x^h+1)`. Pair-freeness is **spent** identifying it with its support: the support
is an **arbitrary** `S ⊆ ℤ/h`. Mod 2 the signs vanish, so the Boolean phase is
`e₃(S) = 0` in `R_h = 𝔽₂[x]/(x^h−1)`. Banked counts **4 / 40 / 656** at `h = 8/16/32`.

## The reduction (complete, verified)

1. **Merge / node injectivity.** `S = 2A ⊔ (2B+1)`; `ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ x·ℤ[ζ_h]` gives
   `e₃ = P₃ + xQ₃`, so `e₃ = 0 ⟺ P₃ = Q₃ = 0`, with
   `P₃ = e₃(A) + y·e₁(A)e₂(B)`, `Q₃ = e₂(A)e₁(B) + y·e₃(B)` (R593 §2's brackets).
   The merge itself is injective — a perfect ANF digit interleave — so **collisions are a window
   phenomenon only**.
2. **The mod-4 kill in closed form.** With `ε_s = 1−2δ_s` and `d = Σ_{s∈D}x^s`:
   `e₃(U) ≡ 0 (mod 4)` for some sign word `⟺` `Ψ(d) = F` for some `d ∈ V_S`, where
   **`Ψ(d) = σ₃(d) + e₁d² + e₂d`** is `𝔽₂`-linear and `F = (e₃(S)_ℤ/2) mod 2`.
   Verified to kill 4/4, 40/40, 656/656.
3. **Safety(3) `⟺` for every Boolean survivor, `F ∉ Ψ(V_S)`.**

## What is proved (all conductors)

- `e₁·(e₂+e₁²) = σ₃(e₁)`, so `e₂+e₁²` is a **unit**, so `|S| ≡ 1, 2 (mod 4)`, so **`ε` annihilates
  `Ψ(V_S)`** — hence `v(F) = 0` kills. (R656)
- `span(rows) ⊆ (w^ν)`, `ν = min_s v(e₂(S∖s))`, so **`v(F) < ν` kills**. (R657)
- Row digits: `digit₀ = 0`; `digit₁ = d₁(u)+d₁(e₁)+n(s mod 2)`;
  `digit₂ = d₂(u)+d₁(e₁)+d₂(e₁)+(s mod 2)(1+d₁(u))`; the first three depend on `s` only through
  `s mod 2` (**prefix collapse**, free functional at depth 3). (R657)

Coverage: **576/656** at `h = 32`.

## What remains

For survivors with `v(F) ≥ ν` — all of which have an **`i`-invariant part** (translation by `h/2`
is multiplication by `x^{h/2} = ζ₄ = i`, contributing a factor `(1+i)` of `𝔮`-valuation `h/2`) —
show `F ∉ Ψ(V_S)`. 80 such at `h = 32`, masses 10, 18, 26.

## Routes marked CLOSED (do not redo)

- **The valuation descent invariant** `v(e₃) ≤ v(e₁)+v(e₂)` is **false** (292/1500 random ternary
  configurations violate it). The two-line induction off the bracket pair does not exist.
- **`g ↦ ε(c·g)` certificates** are vacuous (`ε` is a ring hom). Use the socle pairing
  `τ(c·g)`, `τ = digit_{h−1}`, whose `c = w^{h−1−j}` members are the digit functionals.
- **Digit functionals beyond depth 3** do not annihilate the residue's rows (`ν = 2` there while
  `v(F) ≥ 2`), so no single `digit_j` finishes.

## The recommended route

The residue is the **Gaussian stratum**. R651 measured the Gaussian corner rigid and R652 reduced
it to a finite check (`n ≤ 36`, parities killed). Either import that reduction, or build the
`(1+i)`-adic analogue of R656's argument: `σ₃` acts on `ℚ(i)` as complex conjugation, so the Galois
trace to `ℤ[i]` is the natural non-monomial functional to test against `Ψ`.

## The mechanism, for orientation

A collision is a **half-clique move**: a coset of a subgroup is *flat* (`3` is a unit, so the coset
acts transitively on its own triple-sums), so its whole contribution to `e₃` is the single ANF
monomial `w^{h−2^i}`; a second piece deep enough to annihilate the clique's `e₂` reproduces that
monomial through the mixed layer, and **flat + flat = 0**. Every collision at `h ≤ 32` contains such
a clique (0/656 exceptions). The classical side condition `u ≡ v (mod 4)` is exactly the depth
budget `v(x^u+x^v) + v(e₂(HC)) ≥ h`.
