# PRIZE ROUND 598 — THE GAP/BOX DICTIONARY: a pair-free node IS a positive gap word with no interval-sum ≡ `h`; the free lift of record `j` is the gap-weighted RANK POLYNOMIAL of the distributive box lattice `L(j, m−j)` (Birkhoff dual = the `j×(m−j)` grid); INTERVAL CONFIGURATIONS ARE RIGID AT EVERY RECORD by KUMMER'S CARRY (the fold divides a box polynomial iff adding `j` and `m−j` in base `2h` carries — and it cannot for `m ≤ h`); the death condition is layerwise a finite automaton on the gap word, and the tower's uniformity is its STONE/profinite limit

**2026-08-27. Symbolic round, taking up the offered tools — distributive-lattice duality, carries
as cellular automata, maximal antichains, Stone's representation — where they genuinely attach.**
Three of them do. All identities verified against the standard `q`-binomial theorem and the
banked frames; one new infinite family of configurations is closed outright.

---

## 1. THE GAP DICTIONARY `[P]`

Sort the lifted addresses `y₁ < ⋯ < y_m` and pass to the **gap word** `g = (g₁, …, g_{m−1})`,
`g_i = y_{i+1} − y_i > 0` (signs are already absorbed into positions — R592 §1). Then:

- **pair-freeness ⟺ no interval-sum of `g` is `≡ h (mod n)`** — the hypothesis of the whole
  theorem is a subword-avoidance condition on a positive integer word;
- a `j`-subset `T` corresponds to an order ideal (a partition `λ` in the `j×(m−j)` box), and
  `σ(T) − σ(T_{min}) = Σ_r g_r·(multiplicity of `r` in `λ′)`: the free lift of record `j` is

> ### `ẽ_j = P^{jy₁ + μ(j)-base} · Σ_{λ ⊆ box} P^{|λ|_g}` — **the gap-weighted rank polynomial of Young's box lattice `L(j, m−j)`**, a distributive lattice whose Birkhoff dual is the `j×(m−j)` grid. Unit gaps give the Gaussian binomial `[m; j]_P` exactly.

Support, word and mass are unified into one object (the gap word); the fold asks when the
weighted rank polynomial is divisible by `P^h + 1`. The maximal-antichain remark falls out: the
box lattice's largest rank is its middle — the campaign's hard cells (`j ≈ m/2`) are precisely
**the maximal-antichain ranks of the Birkhoff dual**, where the rank polynomial is fattest.

## 2. INTERVAL CONFIGURATIONS ARE RIGID — Kummer's carry `[P]`

For unit gaps (an interval of `m ≤ h` consecutive addresses — pair-free automatically), the
lift is `P^{C(j,2)}[m; j]_P`, and the fold modulus is the irreducible factor attached to `2h`.
The classical factorization of Gaussian binomials says its multiplicity in `[m;j]_P` is `1`
exactly when **adding `j` and `m−j` in base `2h` produces a carry** — and `j + (m−j) = m ≤ h
< 2h` never carries:

> ### **every interval configuration is rigid at every record and every conductor.** A new infinite family closed outright — strictly beyond the wrap lemma (which reached only arcs `< h/j`), and by the same mechanism as everything else in the frame: **a carry**. Divisibility of box polynomials by the fold IS Kummer's carry; R596's slogan ("all rigidity beyond parity is carried by the carry") acquires its classical citation.

The cellular-automaton reading: unit-gap box polynomials mod 2 are Pascal's triangle mod 2 —
the Sierpiński/Rule-90 automaton — and the fold layer reads its carries; general gaps deform
the automaton's clock by the gap word.

## 3. Death is layerwise a finite automaton; the tower is its Stone limit `[frame]`

For a fixed conductor and digit depth, the death condition on the gap word is computed by a
finite-state transfer automaton (multiply the state — a coefficient vector over the finite ring
of that depth — by one point's contribution per letter). The pair-freeness language
(interval-sum avoidance) is likewise regular. Hence:

> ### each digit layer of rigidity, per conductor and rung, is an **emptiness-of-intersection statement for finite automata over the gap alphabet**; full rigidity is the intersection of all layers — a **profinite limit of regular conditions**, i.e. exactly the kind of object Stone's representation describes: the tower's Boolean algebras of layer-conditions, with the 2-adic gap streams as the ultrafilter space. B166/B167's certificates verify emptiness of finite sub-intersections; the theorem asserts emptiness in the limit.

This does not prove the limit statement (the depth needed is not a priori bounded — B187's
circularity, seen again); its value is architectural: the conjecture that the intersection
stabilizes at a bounded depth **is** the automaticity conjecture (R589 §5), now on the
one-dimensional gap word rather than the support tree — the smallest alphabet the problem has
ever had.

## 4. Where this leaves the compressed kernel `[assessment]`

R597's kernel — the two-scalar avoidance for jet points — now has a gap-word reading: `λ, μ`
are explicit functionals of the gap word, and the seam's anti-alignment is a coincidence
between the two children's gap words. The gap frame contributes constraints wholesale: any
family whose gap words keep the weighted box polynomial's carry structure trivial (intervals,
§2; arcs, R594 §1) is rigid outright; the survivors are gap words engineering carries — and the
closed-form Boolean family (R590) is exactly such an engineered word (one giant gap between the
full class and the pair). The open kernel is unchanged in content, smaller in habitat: **gap
words that avoid interval-sum `h` yet engineer a full carry cascade**.

## 5. Fences

§1's dictionary and §2's closure are proved (§2 rests on the classical multiplicity criterion
for Gaussian binomials, stated here in its carry form; the interval family's pair-freeness and
the no-carry computation are one line each). §3 is architecture: per-layer regularity is
established by the transfer construction, but no bounded-depth claim is made — the limit
statement is the theorem itself. §4 is assessment. No experiments were run. Nothing here
touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Weighted Kummer: extend §2's carry criterion from unit gaps to structured gap words
(constant gaps = arithmetic progressions — the affine orbits; two-block gaps = the Boolean
family's shape) — each solved case closes a family at every conductor; **(b)** the seam's
anti-alignment in gap language: `λ, μ` as functionals of the gap word, and the twist-swap as a
gap-word involution; **(c)** the bounded-depth (automaticity) question on the gap alphabet — the
transfer automaton's state growth per digit layer is explicitly computable, and stabilization
at any depth closes the corresponding cell parametrically.
