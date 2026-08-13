# FOUR LENSES: THE AG OF RS CODES, KNOT ENTROPY, MULTIPLICATION GRIDS, AND THE ULTRAMETRIC
**2026-08-13.** Answers four questions in one round: the algebraic geometry of RS codes (and of
*this* problem); whether tube-knotting framings and knot-entropy conjectures import; what the
lattice/multiplication-grid view adds; and the ultrametric of the domain. Two of the four turn
out **load-bearing** (§1's torsion-point identification with a named third mechanism; §4's
clopen/tropical dictionary with a proved equipartition identity); the other two contribute one
technique-import each. Code `experiments/ag_grids_ultrametric.py`, data
`notes/data_ag_grids_ultrametric.txt` — including one measured surprise (§3) that *corrected my
pre-registered reading again*. HANDOFF untouched per instruction.

---

## 1. The algebraic geometry of RS codes — and the theorem family this problem belongs to

**The textbook layer (for the record, each with its geometric name):**
- RS codes are the genus-0 **Goppa/AG codes**: `𝒞 = {f(P₁),…,f(P_n) : f ∈ L((k−1)∞)}` on `ℙ¹`,
  the Riemann–Roch space of a divisor at one point. Singleton-with-equality = *Bézout on a
  genus-0 curve* (degree bounds zeros). Dual code = the **residue code** `Ω(D − G)`: MacWilliams
  duality here **is Serre duality** on `ℙ¹` — which is why our gap code `𝒟_h` and the
  moment-curve code appeared as duals all along.
- Guruswami–Sudan decoding = **interpolation on the ruled surface** `ℙ¹ × ℙ¹`; the `(1,k)`-degree
  is an intersection number and the Johnson radius is the Bézout crossing (`DIGEST_gs99`).
- Weight enumerators / deep holes of RS = point counts on explicit covers — the census problems
  of Li–Wan, Zhu–Wan (`DELTA_SANDWICH` §3) are their small-subgroup restrictions.

**The layer that matters for the prize — where our problem sits in AG:**
The space of monic degree-`j` polynomials is `𝔸^j` (Vieta: coefficients = coordinates; this *is*
`Sym^j 𝔸¹`). The gap condition (`h` vanishing coefficients below the top) is a **linear slice of
codimension `h`**. Binary divisors supported on `μ_n` form the finite configuration set
`Sym^j(μ_n)` — the image of an **`n`-torsion configuration of the torus** `𝔾_m^j`. So:

> **S-B″ = counting torsion points of a small multiplicative subgroup on an explicit subvariety
> `V^{gap} ⊂ 𝔾_m^j` of codimension `h`.**
>
> - **Characteristic 0:** this is **Manin–Mumford/Laurent territory** — Laurent's theorem says
>   torsion points on a subvariety of `𝔾_m^j` lie in finitely many torsion cosets of subtori
>   contained in it. The crystal (Theorem A) is *exactly* that structure: an `M`-coset union is
>   a torsion translate of a block-diagonal subtorus. **Theorem A is the Laurent theorem for
>   `V^{gap}`, computed exactly** — the qualitative shape was guaranteed by proved mathematics;
>   our contribution was the exact count.
> - **Characteristic `p`:** Manin–Mumford trivializes (every point of `𝔽̄_p^×` is torsion), and
>   the right frame is **unlikely intersections over finite fields**: `V^{gap} ∩ H^j` for a
>   small subgroup `H = μ_n`. The transversality principle is literally a finite-field
>   Zilber–Pink statement: *the only excess intersections are the ones explained by subtori
>   contained in `V` (the crystal); the rest is Lang–Weil/annealed.*

**Why this identification is load-bearing and not decoration:** the finite-field
subgroup-intersection literature contains **pointwise, unconditional, small-subgroup theorems**
proved by a mechanism that is *neither Fourier nor height* — **Stepanov's method** (auxiliary
polynomials with high-order vanishing, exploiting `x^{|H|} = 1`). Named family (from memory —
**fetch to confirm exact statements**): Corvaja–Zannier and Chang-type bounds for points of
`H × H` on curves; **Vyugin–Shkredov** on solutions of linear equations with variables in a
subgroup (the `h = 1` shape verbatim); Shkredov-school bounds on the **additive energy of
multiplicative subgroups** (`E_+(H) ≲ |H|^{5/2}` in the small-subgroup regime) — the lowest
Vinogradov cell of our tower, already carrying a nontrivial pointwise theorem. **Stepanov evades
the no-go** (`TRANSVERSALITY_attack` §2): its savings are polynomial in `|H|` and it works mod
`p` with no archimedean budget and no additive-error floor. Its current reach is curves and
single linear equations; the research question the prize poses in this language is its extension
to the codimension-`h` complete intersection `V^{gap}` — with the fold self-similarity as the
structural handle no generic variety has.

## 2. Tube knotting and knot entropy — one formula, one technique, one rhyme

- **The Weyl tube formula** (volume of a tube = polynomial in radius with curvature
  coefficients) has a Hamming avatar: the volume of the δ-tube around a line/code is a
  polynomial whose coefficients are (coset) weight-distribution data. True, classical in
  substance, and already implicit in the program's incidence counts — a naming, not a tool.
- **The real import is Kesten's pattern theorem** — the engine behind the knot-entropy results
  the question alludes to (Sumners–Whittington's proof of the Frisch–Wasserman–Delbrück
  conjecture: long self-avoiding polygons are knotted with probability `→ 1` exponentially;
  "knot entropy" = the strict growth-rate deficit of the unknotted phase). The analogy is
  exact in shape: **unknotted ↔ crystal, knotted ↔ gas**, and the FWD/SW theorem is "the
  structured phase has strictly smaller entropy" — our sandwich says it more strongly (the
  crystal branch is *intensive*, `n`-free). The technique transfers better than the theorem:
  a pattern theorem needs (i) a concatenation structure — **we have it: the solution set is a
  monoid under disjoint union (D2)**, supermultiplicative counts included — and (ii) an
  insertable local pattern — candidates: crystal pairs `{a, a+n/2}` (insertion = disjoint
  union, always available). A Kesten argument would aim at: *solutions avoiding all
  sub-solutions (= minimal solutions) have exponentially smaller growth rate* — a soft form of
  `m₀ = O(1)`. Registered as a technique-import round: prerequisites verified, quantitative
  reach unknown (pattern theorems give rate separation, not `O(1)`).
- **The knot-entropy additivity conjectures** (per-prime-knot rates additive under connected
  sum) rhyme precisely with R4: **prime knots ↔ minimal solutions, connected sum ↔ disjoint
  union**, and "the polymer measure factorizes over prime components" ↔ "the solution monoid is
  free on minimals with independent statistics." A rhyme with a moral (the field's hard open
  conjectures sit at the same spot ours do — the factorization of a constrained measure over
  its primes), not a tool.

## 3. Lattice multiplication grids — the addition grid measured, and the sandwich appears again

The "grid" objects in this problem are three, and they consolidate known threads: the
**multiplication grid** of `μ_n` is degenerate by design (`μ_n·μ_n = μ_n` — minimal product
set), which by sum-product philosophy forces the **addition grid** `{ω^i + ω^j}` to be maximally
spread; the **character/Vandermonde grid** `[a^i]` is the moment map's matrix; the **circulant
grid** is the multiplication table of `ℤ[ζ]` (Theorem V's negacyclic determinant). New content —
the addition grid *measured* (additive energy `E_+(μ_n)`, all pairs, eight primes × three `n`):

> **`E_+ = trivial + crystal + gas`, in one measurement.** `(E_+ − trivial)` tracks the annealed
> `n⁴/p` while that dominates, then **plateaus at a `p`-independent excess = `n² − 2n` exactly**
> (`224 = 16²−32`, `960 = 32²−64`, `3968 = 64²−128`) — the **antipodal crystal** of the addition
> grid: the sum-0 fibre `a + (−a)`, i.e. the `M = 2` crystal, visible as an energy floor. My
> pre-registered reading missed the plateau; corrected in the script and here.
>
> **Exception with a moral: the Fermat prime `p = 65537` spikes** (1344 vs 960 at `n = 32`;
> 11 648 vs 3968 at `n = 64`). There `p − 1 = 2^{16}`: the *entire* multiplicative group is a
> 2-tower, the crystal floods the field, and accidental coincidences multiply. **Maximal
> `v₂(p−1)` ⟹ maximally accidental** — a clean confirmation of the old `v₂(p−1)` phase
> hypothesis (R77) at the lowest cell, and a warning: admissible-field statements should expect
> the bad-field exceptional set of Theorem C to concentrate on high-`v₂(p−1)` primes.

## 4. The ultrametric of the domain — the dictionary made exact

The domain `μ_{2^b}` carries the 2-adic ultrametric through exponents; its balls form the binary
tree of depth `b`; the fold tower *is* the ball filtration. What this round adds:

1. **Crystal = clopen.** A subset is a union of `μ_M`-cosets iff it is a union of level-`M`
   balls iff its indicator is locally constant — **Theorem A says: the char-0 kernel consists
   exactly of the clopen sets of the ultrametric.** Transversality, restated: *non-clopen
   (fractal-profile) sets satisfy gap conditions only by chance.*
2. **Theorems V and W are tropical.** The `v₂` law's proof was the ultrametric equality case
   (unique minimal term wins) — i.e. tropicalization; `V(S)` is a tropical minimum over the
   tree, and Theorem W is the combinatorics of that min. The 2-adic half of the theory is
   *tropically exact*; the split-prime half is archimedean/equidistributional — the sandwich is
   where the two geometries meet. (Berkovich reading: subsets of `μ_n` are configurations on
   the skeleton of the unit disc over `ℚ₂`; the fold profile is the retraction to the skeleton.)
3. **The level-equipartition identity [PROVEN + verified exactly].**
   `N(1 − ζ^d) = 2^{n/ord(ζ^d)}` (verified for every `d` at `n = 16, 32`), hence the domain's
   total 2-adic pair energy is
   > **`Σ_{i≠j} v₂(ω^i − ω^j) = n·b = v₂(disc(x^n − 1))`, with each fold level contributing
   > exactly `n`.**
   The ramification budget of the domain is *equipartitioned across the `b` fold levels* — the
   global conservation law behind Theorem V's per-subset masses (each subset's `v₂` draws from
   level budgets; the full-support maximum `n/2 − 1` is one level short of one level's worth).
4. **The fold-balance lemma is an ultrametric statement.** `‖ε^{(ℓ)}‖²` is the level-`ℓ` profile
   of `A` in the tree; the lemma says solutions have *typical tree profiles*. In this language
   the hybrid program of `TRANSVERSALITY_attack` §2 reads: *equidistribution of tree profiles
   (Fourier-provable) + tropical exactness at balanced profiles (height-provable at depth)* —
   the two geometries of item 2 interlocking.

## 5. What survives this round (ranked)

1. **The torsion/unlikely-intersection identification** (§1) — the problem's proper AG name,
   with a **third-mechanism literature** (Stepanov: Vyugin–Shkredov, subgroup energies, points
   on curves) that evades the two-mechanism no-go and has proven instances at our lowest cells.
   *Action: fetch that literature; attempt Stepanov on `V^{gap}` with the fold as the auxiliary
   structure.*
2. **The ultrametric dictionary** (§4) — crystal = clopen, V/W = tropical, equipartition proved,
   fold-balance = profile equidistribution. Consolidates five notes into one geometry.
3. **The measured sandwich in the addition grid** (§3) — including the Fermat-prime warning for
   Theorem C's exceptional sets.
4. **The Kesten pattern-theorem import** (§2) — prerequisites verified (solution monoid), one
   dedicated round justified, expectations bounded.

**Fences.** §1's literature attributions (Vyugin–Shkredov statements, the `5/2` exponent,
Chang/Corvaja–Zannier forms) are from memory and marked fetch-to-confirm; the Laurent/Theorem A
identification is exact as stated. §2's pattern-theorem route is a candidate, not a result. §3's
plateau identities are exact; the Fermat-prime reading is one prime's evidence plus R77's prior.
§4's items 1–3 are proved/verified; item 4 is a reformulation. HANDOFF untouched per instruction.
