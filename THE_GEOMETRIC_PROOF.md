# THE GEOMETRIC PROOF — safety(3) on the regular 2^m-gon with circles, triangles and one tree

**2026-09-05.** The Main Theorem of `THE_BAND_THEOREM.md` at 2-power conductors, proved with four geometric tools and
nothing else. Each step names its tool. Statuses `[P]` throughout; harnesses in `experiments/` as cited.

**Theorem.** Let `h = 2^m ≥ 4`. Let `T` be a set of at least three vertices of the regular `2h`-gon, no two antipodal. Then
the unit vectors at the angles `θ_a + θ_b + θ_c`, one for each triple `\{a,b,c\} ⊆ T`, do not sum to zero.

## The four tools

1. **The circle.** Vertices are unit vectors `u_t = e^{iθ_t}`; the resultant of `T` is `f = Σ u_t`; the *dilations* `c ↦ c·θ`
   (`c` odd) are the rotations of the polygon onto itself, and a statement true for `T` is true for every dilate.
   **Law of cosines**: `|f|² = n + 2Σ_{s<t}\cos(θ_s − θ_t)`. **Averaging**: over the dilations, every cosine of a non-antipodal
   difference averages to `0`, so the mean of `|f|²` is `n` — *flatness* (§91).
2. **Euclidean triangles.** The triangle inequality, and its integrated form (power means, Hölder).
3. **Closed polygons on the `2h`-gon.** A closed polygon whose sides are all `2h`-th roots of unity is a union of antipodal
   pairs (Rédei, de Bruijn, Lam–Leung: the syzygies of a prime-power polygon are its gons). So a vanishing sum with `+1`
   coefficients has an **even number of sides** and an **even total of side-angles** (in units of `2π/h`, for `h ≥ 4`) (§§91, 94).
4. **The tree.** Addresses of vertices are binary strings; the fold is the parent map; the shadow ring `𝔽₂[w]/(w^h)` measures
   depth. **Isosceles rule**: in an ultrametric space every triangle has two longest sides equal, so a sum of three terms with
   a unique shortest one is not zero (§96). The only surd on the `2^m`-gon is `\sqrt2` (its real quadratic subfield).

## The proof

**Step 1 — the triple-angle identity and energy (tools 1, 2).** With `p₂, p₃` the resultants of the doubled and tripled
angles, `6e₃ = f³ − 3fp₂ + 2p₃`. If `e₃ = 0` then at every dilation `|f|³ ≤ 3|f||p₂| + 2|f_{3c}|`. Multiply by `|f|`, sum over the
dilations, and use flatness (`Σ|f|² = hn`, `Σ|p₂|² = hδ ≤ hn`) with the power-mean and Cauchy–Schwarz inequalities:
`n ≤ 2 + 3\sqrt δ ≤ 12`. *An exact zero has at most twelve points.* (§77)

**Step 2 — split by parity (tool 4).** `T = 2A ⊔ (2B+1)` with `A, B` on the `h`-gon, antipode-free there; `e₃(T) = 0` is two
closed polygons, (i) `e₃(A) + y\,e₁(A)e₂(B) = 0` and (ii) `e₂(A)e₁(B) + y\,e₃(B) = 0`, `y` the rotation by `2π/h`. Both halves
have `≥ 3` points (a single point would force a closed polygon of the other half's pair-sums). (§§60, 75)

**Step 3 — count the sides (tools 3, 4).** *Kummer*: the total number of triples `C(n,3)` is the number of sides of the record's
polygon read at `x = 1`, so it is even: `n ≢ 3 \pmod 4`. *The sieve*: each of (i), (ii) is a closed polygon with `+1` coefficients,
so its number of sides and its angle total are even; this kills **every split with a half of three points**. *Unit vectors*: if
`|A| = 4`, the reflection `e₃(A) = y^{ΣA}\bar{e₁(A)}` turns (i) into `e₂(B) = −y^{ΣA−1}\bar a/a`, a **unit vector at every dilation**;
a unit vector that is a sum of `C(m,2)` unit vectors closes a polygon with `C(m,2)+1` sides, so `C(m,2)` is odd — this kills
`(4,4)`, `(4,5)`, `(4,8)`. What is left of the masses `≤ 12`: `(4,6)`, `(5,5)`, `(6,6)`. (§§82, 94, 95)

**Step 4 — the symmetric hexagon (tool 1).** In `(4,6)`, `e₂(B)` is a unit vector and (ii) reflected makes `B` symmetric,
`B = m − B`. The pair-resultant of a symmetric antipode-free hexagon, rotated by `−m`, has mean `3` over the dilations
(its constant term); a unit vector has mean `±1` or `0`. Dead. (§78)

**Step 5 — lengths (tools 1, 4).** In `(5,5)` the reflections collapse (i), (ii) to `a\bar b = y^κ`, and transporting it by
the dilation `3` gives `|a_c|\,|a_{3c}| = 1` at every dilation. So `N = |a|²` and its dilate multiply to `1` and, by flatness,
add to `2·5 = 10`: `N = 5 ± \sqrt{24}`. But the only surd on the `2^m`-gon is `\sqrt2`, and `\sqrt{24}/\sqrt2 = \sqrt{12}` is not
rational. Dead. (In general the mass must be a **Pell number**, `x² − 2y² = 1`; `3` is one — the silver triangles, killed in
Step 3 — and `5` is not.) (§§79, 92)

**Step 6 — the isosceles triangle (tool 4).** In `(6,6)`, `n = 12 ≡ 0 \pmod 4`. In the shadow ring, `e₃ = e₁(1+e₂) + (1+σ₃)e₁ + e₁³`:
three sides of depths `v(e₁)`, `> v(e₁)`, `3v(e₁) > v(e₁)` (`1 + e₂` is a unit because `1 + C(12,2)` is odd; `(1+σ₃)` raises
depth; `n` even makes `v(e₁) ≥ 1`). A unique shortest side: `v(e₃) = v(e₁) < ∞`, so `e₃ ≠ 0`. Dead. (§§77, 96) ∎

**Why `12`, and why the steps after it (§97).** Step 1 uses only the pointwise triangle inequality and three Parseval sums,
and the flat aligned profile `|f| = |p₂| = |p₃| = \sqrt n` satisfies all of them exactly for `n ≤ 12`: the constant is the
fixed point `n = 2 + 3\sqrt n`, and no weighting of Step 1 lowers it. Steps 2–6 are where the two facts the profile
violates enter — no pair-free set of a surviving mass is flat (flat sets exist at `n = 2, 3, 7` only, all killed by parity), and
its phases are constrained by the tree. Measured but unproved: reading Step 1
**at one dilation** (some `c` with `|f_c|³ > 3|f_c||f_{2c}| + 2|f_{3c}|`) already fails for every pair-free set with `n ≥ 6`
(exhaustive `h ≤ 16` at `n = 6, 7`, sampled to `h = 64`); with the duality `e₃ = ζ^{ΣT}\overline{e_{n−3}}` for `n ≤ 5`, that
would be a two-step proof with no split. Its extremal set `{3,5,8,16,26,30}` lies on the 32-gon with margin `0.734`.

**Simplification (§98).** Newton's identity with `p₃ = σ₃(f)` reads `e₃ = 0 ⟺ σ₃(f) = f·(p₂ − e₂)`, so `u = p₂ − e₂`
is a unit — the signed polygon with `+1` at the doubled points and `−1` at the pair-sums has side-length product `1` over
the dilations. Its signed count `n − C(n,2)` must then be odd (else `1 − ζ` divides it and the product is even), which is
**Step 3's Kummer and Step 6's isosceles rule in one parity**: `n ≡ 1, 2 \pmod 4`, so of the masses `≤ 12` only `6, 9, 10`
remain and `(6,6)` is dead before any split. The proof is then energy, parity, the polygon counts, the hexagon, Pell — five
steps, the tree used only to split, no depth computed. Pell is the same criterion for a half: `σ₃(a)/a` of modulus one.

## What was replaced, and what was not

Newton–Girard is the triple-angle identity of resultants (Step 1). Hölder is a triangle inequality integrated over the
circle. Lam–Leung is the closed-polygon decomposition (Step 3). Kronecker is "a unit vector at every dilation is a vertex".
The Galois group is the set of dilations. The 2-adic valuation is the depth in the tree, and the mass law is the isosceles
rule (Step 6). The real quadratic subfield is "the only surd on the polygon is `\sqrt2`" (Step 5). Nothing else is used.

The same six steps run at an odd prime power `p^a` with the `p`-gon in place of the antipodal pair, the `p`-adic tree in
place of the binary one, and `p`-fold splits in place of halves: Steps 1–2 verbatim (§§82, 84), Step 3 as the shadow law
and descent (§84), and Steps 4–6 as the first `p` digits of the tree (§§85–86) — with one genuinely new phenomenon: at odd
`p` no set is ever silent modulo `p` at the levels checked (§§87, 90), so the tree alone should suffice there once that
is proved for all levels. On the `2^m`-gon it does not: silent sets exist mod 2 at every rung (§93), which is exactly why
the circle (Steps 1, 4, 5) is needed at the prime 2.

**The same tools on the prize (O026 §127).** The records of a set are the Fourier coefficients of its chord product
`Π_{u} 2\cos((φ+θ_u)/2)` (tool 1), Step 1's energy proves `u^{2−j/2} ≤ j·j!` for a silent `e_j` of a pair-free set — the three records
nearest each end — and stops at `j = 4`, where the additive energies of the set enter (tool 2 needs the higher moments); Step 3's Kummer
holds on every row of every integral line (tool 3); the descent of §§125–126 is Step 2 at every level (tool 4). What the prize needs
beyond safety(3) is one inequality the four tools do not contain: the count of pair-free polygons of a given additive-energy profile
against the count of base polygons that profile admits.

**Safety(3) is proved on every regular `p^a`-gon. The prize is not proved.**
