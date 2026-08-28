# THE PRIZE — ROUND 653 (2026-08-28): THE ANF/CA OPERATOR DICTIONARY — the digit calculus as linear cellular automata; σ₃'s transfer matrix is the trinomial (rule-150) triangle; the Boolean phase as CA-intertwining

**Script:** `experiments/r653_anf.py`. Continues the Boolean-ring/ANF program (the space
axis's bottom) as the working frame for the main line.

---

## 1. THE OPERATOR DICTIONARY [P + verified]

In digit (ANF) coordinates, the campaign's operators are elementary linear cellular
automata over `𝔽₂`:

> ### multiplication by `w` = **rule 102**; multiplication by `τ = 1+w+w²` = **rule 150**; and `σ₃` (the substitution `w ↦ wτ`) has digit-transfer matrix `T[j] = digits(w^j·τ^j)` — the **trinomial-parity (iterated rule-150) triangle**, upper-triangular with the `j`-th row the `j`-th rule-150 iterate shifted by `j`.

Verified exactly (300 random elements; row identities exact). Consequences: the defect
`D(f) = σ₃f + f³` is (linear CA) + (cubic convolution); the eigenset equation
`D(f) = x^c f` reads as a **CA-intertwining equation** — rule-150-weighted evolution
equals a shifted rule-102 evolution — and the sporadic germs are its intertwiners. The
norm `w·σ₃(w) = w²τ` is "one 102-double-step, one 150-step"; and the fold being the
positive-Davio/ANF butterfly (the synthesis §III) makes the whole mod-2 layer a statement
about these two commuting-family CAs.

## 2. Duality bookkeeping [owned in-round]

The digit map `a_k = #{s ⊇ k} mod 2` is the UPWARD zeta (self-inverse over `𝔽₂` since
intervals of the Boolean lattice have 2-power sizes) — the ANF in complemented variables:
top coefficient `a_{31} = [31 ∈ S]`, bottom `a_0 = |S| mod 2`. An inverted-direction slip
and a top-coefficient misreading were both machine-caught before any conclusion rested on
them.

## 3. The co-degree measurement [measured, honest]

Co-ANF degree (max bit-weight of the w-support) over the j = 3 census at h = 32:
collisions `{2:1, 3:35, 4:291, 5:329}` vs random `{3:30, 4:940, 5:1030}` — a clear
low-degree ENRICHMENT but **no sharp law**: the deep corner's collisions are not
characterized by algebraic degree alone (unlike the flat corner's plateaued
classification). The single co-degree-2 member is a gem:
`S = 4·{0,1,2,4,5,6}` (the maximal spread of the first h = 8 census member), with
`f = w^{16}·(1+w⁴+w⁸)` — **one rule-150 germ at scale 4, shifted to depth 16**. The CA
dictionary names the census's most structured member exactly.

## 4. Open, in order

1. The CA-intertwining formulation of the fixed-origin theorem: classify intertwiners of
   (shifted rule 102) vs (trinomial transfer) — the ANF-native attack on completeness.
2. The right deep-side spectral invariant (co-degree is too coarse; the flat corner's
   Walsh amplitude law needs its `w`-filtration analog — candidate: the digit-weight
   ENUMERATOR as a graded refinement).
3. The `e₂/e₃` moment maps as explicit quadratic/cubic ANF forms (the Kummer-carry
   structure of their coefficients) — the last piece of the pure-ANF restatement of the
   sibling system.
