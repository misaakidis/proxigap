# THE GEOMETRY FROM SCRATCH: what the prize definitions force, before any reduction
**2026-08-13.** Instruction: start from the prize definitions (`LANDING.md`) and rethink the
geometric framing from nothing. Result: the definitions force **one** geometric object — not a
cone, not a convex body, not a variety, but a **secant-flat arrangement of a marked rational
normal curve**, where the marking is a **2-power torsion packet** (that is what "smooth domain"
is, projectively). In that frame: the two grand challenges are the **rich-points** and
**rich-lines** questions of one arrangement; all five named radii are arrangement statistics
(including a new reading of unique decoding as a lattice phase transition); every published
attack below the entropy radius lives on the **toric 1-skeleton**; and the missing safety half is
a **symmetrization question**. A direct-definition census at two toy cells confirms the frame's
first predictions — including a clean measured exhibit of **MCA-bad ≫ CA-bad = 0**, the
separation [ABF26] Remark 6.14 says no known attack achieves. Code
`experiments/from_scratch_incidence_20260813.py`, data `notes/data_from_scratch_incidence.txt`.
HANDOFF untouched.

---

## 1. The object the definitions force

From [ABF26] Defs 2.3/2.8: `Δ(g,𝒞) ≤ δ` ⟺ `g` agrees with a codeword outside some `T`,
`|T| ≤ t := ⌊δn⌋` ⟺ `g ∈ V_T := 𝒞 + Coord_T`. So the δ-neighbourhood of the code **is** the
arrangement

> `𝒜_δ = { V_T : |T| = t }` — `C(n,t)` **linear** subspaces of dimension `k + t`
> (exact below capacity, because RS is MDS).

Every member is linear, so a line `ℓ = {f₁ + γf₂}` either lies inside `V_T` — which happens iff
`f₁, f₂ ∈ V_T`, which by Def 4.1 **is** correlated agreement on `S = T̄` — or meets it in ≤ 1
point. Verbatim from the definitions, nothing chosen:

| prize notion | incidence notion |
|---|---|
| δ-close word (Def 2.3) | point of the arrangement |
| list `Λ(𝒞,δ,g)` (Def 2.8) | codeword-cylinders through one point → **rich points** |
| correlated agreement (Def 4.1) | the line lies inside a member |
| CA-bad `γ` | **transversal incidence** on a line inside no member |
| MCA-bad `γ` (Def 4.3) | an agreement set of the point not explained by any member containing enough of the pair |
| `ε_mca ≤ ε*` two-sidedly | the extremal **rich-lines** count of the arrangement |
| Lemma 4.16 (linear floor) | a line transversal to `⌊δn⌋` members always exists |
| Lemma 4.20 [DG25] | coverage: the measure of `⋃𝒜_δ` lower-bounds CA error |
| Thm 5.2 [BCHKS25] | rich lines need rich points (via the DEEP quotient + Lemma 3) |
| Lemma 2.10 [GGR11] / Thm 4.7 [Jo26] | interleaving changes the alphabet, not the arrangement |

**Syndrome form — the projective home.** Quotient by `𝒞` (lines in code directions are
distance-constant, so the geometry lives in `𝔽^n/𝒞`). For RS on `μ_n` the parity map is
`H[j][i] = x_i^{j+1}` (power sums vanish), and the member `V_T` maps to the span of the columns
`{H_i : i ∈ T}`, where

> `H_i = x_i·(1, x_i, …, x_i^{n−k−1})` — a point of the **rational normal curve** in `ℙ^{n−k−1}`.

So with zero reductions: **the prize's geometry is the secant-flat arrangement of `n` marked
points on a rational normal curve, the marks being a 2-power torsion packet of the curve's
`𝔾_m`.** δ-close ⟺ the syndrome lies on a `t`-secant flat of the packet; list size = number of
`t`-secant flats through the syndrome; MCA = transversal secant incidences along a line.
"Smooth domain" = "the marks are 2-power torsion." Verified exactly at `(q,n,k,t) = (97,8,2,4)`:
`H` annihilates the code; **0/300** mismatches between [δ-close] and [syndrome on a `t`-secant
flat]; **0/25** mismatches between [pair δ-close, Def 4.1] and [both syndromes in one `t`-column
span]. MDS = the marks are in linearly general position; the attacks live in their **secant
degeneracies** — [KKH26] Lemma 1 (distinct subset sums) is exactly a statement about which secant
coincidences the torsion packet does and does not admit. The one-line form of the prize:

> **quantify the secant non-genericity of 2-power torsion packets on the rational normal curve.**

(This also derives, at the definition level, the program's banked Prony/super-resolution and
catalecticant connections: `t`-secants of the RNC = rank-`t` Hankel loci.)

## 2. The five radii are arrangement statistics

| radius | arrangement meaning |
|---|---|
| `(1−ρ)/2` unique decoding | **lattice phase transition**: for `2t ≤ n−k` MDS forces `V_T ∩ V_{T'} = 𝒞 + Coord_{T∩T'}` — the intersection lattice is Boolean (the arrangement is generic); above, excess intersections `dim = k+t+t'−n` appear |
| `1−√ρ` Johnson | end of guaranteed-poor points: lists ≤ `1/(2ηρ)` (Cor 3.3); beyond, rich points can exist |
| `δ_E(128)` | **the annealed line**: expected incidences on a random line = `q·Vol_q(δ,n)/q^{n−k}`; setting this `= ε*·q` gives exactly `H_q(δ) = 1−ρ−128/(n log₂q)` — the banked entropy radius drops out of Def 2.4 + Def 4.3 in two lines |
| `δ_E` Elias | coverage → 1: the arrangement swallows the space (the [CS25]/[DG25] engine) |
| `1−ρ` capacity | members become the whole space (`k+t = n`) |

The prize window (Johnson → `δ_E(128)`) is exactly: **the arrangement is sparse for points, and
the question is whether it is sparse for lines.**

## 3. Symmetry: the skeleton carries every known attack

The domain group `μ_n` (rotation) and Galois act on everything; `ℙ^{n−1}` is a toric variety for
the diagonal torus, `𝒞` is an invariant subspace (a character span), the monomials are the fixed
points, and the **monomial pencils `{x^a + γx^b}` are the invariant lines — the toric
1-skeleton**. Checking every attack in `LANDING.md` against this:

- [KKH26] §2 / Appendix C (`u₀ = x^{rm}`, `u₁ = x^{(r−1)m}`): monomial pencils. **Skeleton.**
- [KKH26] Appendix A (DEEP quotient, `u₀ = u/(x^m−z^m)`, `u₁ = 1/(x^m−z^m)`): a coordinatewise
  torus translate (by an evaluated rational function) of the pencil through the list centre `u`
  (itself monomial, Prop 2) and the character `1`. **Skeleton-derived.**
- [BCHKS25] Thm 1.6 / [BKR06] (characteristic 2): subspace-polynomial pencils — the skeleton of
  the **additive** group structure. Rich lines follow whatever subgroup skeleton the domain has.
- [CS25] Thm 3 / [DG25]: random centres — but these bite only at/above the base-field Elias
  radius, where **coverage** does all the work and no structure is needed.

So: **below the entropy radius, every published rich line is on (or torus-translated from) a
subgroup skeleton.** For prime fields the only subgroup structure of a smooth domain is the
multiplicative 2-power tower — the fold tower is the tower of these arrangements under
`x ↦ x²`.

## 4. The missing half, restated from scratch

Two proof technologies exist, and the window is exactly the gap between them:

1. **Generic-point decoding** ([BCIKS20]'s method): a line in `𝔸^n(𝔽_q)` is one point of
   `𝔸^n(𝔽_q(Z))`; run Berlekamp–Welch / Guruswami–Sudan on the formal word `u₀ + Z u₁`. Reach =
   the decoder's reach = **Johnson**. This handles *all* lines but stops where GS stops.
2. **Skeleton analysis** (the attack literature, and this program's entire corpus): exact on
   invariant lines, reaches the strip — but says nothing about non-invariant lines.

> **The from-scratch form of the missing safety lemma is a symmetrization statement:** *the
> maximal transversal-incidence count over all lines is attained, up to `poly(n)`, on (a bounded
> torus-translate of) the subgroup skeleton.* Prove that, and the program's skeleton pin
> `δ* ∈ [0.40625, 0.49608]` becomes a pin for the prize itself; refute it, and there is a
> non-toric attack the entire literature has missed.

The char-2 counterexamples support the dichotomy's shape (rich ⟹ *some* subgroup skeleton), and
the program's one-field-per-configuration and orbit-rigidity results are consistency evidence,
but nothing known decides it. This is, in retrospect, the precise statement the program has been
assuming when it treats the `W(S,D)` primitive as *the* object.

## 5. The census: the frame's first predictions, tested

Direct-definition measurement (no reduction; lists, CA and MCA computed from Defs 2.8/4.1/4.3
verbatim) at two toy cells: the **window cell** `(q=97, n=16, k=2, δ=11/16)` — beyond Johnson
(0.6875 > 0.6464), coverage `4.4·10⁻³` — and the **Johnson cell** `(q=97, n=8, k=2, δ=1/2)`.

| family (window cell) | #lines | mean close | max close | mean CA | mean MCA | max MCA |
|---|---|---|---|---|---|---|
| **F0 monomial pencils (skeleton)** | 91 | **2.956** | **97** | 1.890 | **2.066** | 17 |
| F1 binomial + monomial | 200 | 1.860 | 44 | 1.860 | 1.860 | 44 |
| F2 binomial pencils | 200 | 1.010 | 40 | 1.010 | 1.010 | 40 |
| F3 random dense lines | 1500 | 0.415 | 4 | 0.415 | 0.415 | 4 |
| F4 dense + monomial direction | 200 | 0.375 | 4 | 0.375 | 0.375 | 4 |

- **P1 (skeleton dominance): confirmed.** Monomial max 97 (and 17 for pair-far lines) vs random
  max 4; richness decays monotonically with distance from the skeleton (F0 > F1 > F2 > F3).
- **P5 (annealed): confirmed sharply.** Random mean 0.415 vs annealed `q·coverage = 0.422`
  (1.7%); Johnson cell 0.820 vs 0.698 (17%, inside the registered 20%).
- **P3 (direction alone buys nothing): confirmed.** F4 ≈ F3 at both cells.
- **P4 (CA-bad ⟹ MCA-bad): 0 violations**, as the arrangement picture proves it must be.
- **P2 (exponent geometry): half right, and the correction is informative.** Richness *is*
  decided by the subgroup structure of the exponent set `{a,b,1,0}`, but the dominant mechanism
  is the interaction with the **code's own exponents**, not `a−b`: the champions have
  `gcd(a−1,n)` or `gcd(b−1,n)` ∈ {4,8} (e.g. `(9,4)`, `(8,5)`, `(13,·)`: 16–17 bad γ, 40× the
  annealed), while my registered `a−b = n/2` mechanism contributes only its predicted ≥2 rich γ
  (measured mean 2.67, max 4 in that class).

**The exhibit worth the round: `(a,b) = (9,8)` has close = 97, CA-bad = 0, MCA-bad = 16.**
`x^9 + γx^8 = x^8(x+γ)` with `x^8 = ±1`, so the whole line rides inside one member (agreement
with `x+γ` on the subgroup coset `μ₈` — pair explained, CA sees nothing), while 16 of the γ's
carry witnesses whose agreement sets **straddle** the two `μ₈`-cosets and are explainable by no
single codeword pair. That is a measured, mechanism-understood instance of `ε_mca > ε_ca` — the
separation [ABF26] Remark 6.14 says no known attack achieves — produced *systematically* by the
skeleton's sub-coset structure (the same straddling dichotomy R102 proved absent for types is
what manufactures MCA-badness here). At toy scale it is a curiosity; the mechanism ("live inside
one member along a subgroup coset; let sub-coset mixtures create unexplained agreement sets") is
the first concrete candidate shape for an MCA-specific attack this program has seen at the
definition level.

## 6. What this changes

The previous geometric rounds (cone → convex body → paraboloid → projective faces) were correct
theorems **about the skeleton restriction** — the height/norm geometry of invariant lines, three
reductions deep. From scratch, the definitions put the geometry elsewhere: a *flat* object (a
union of linear flats — all curvature intuitions live in the Hamming metric, not the projective
space), whose difficulty is **incidence multiplicity, not shape**, and whose one structural axis
is the torsion-packet symmetry. The program's faces are recovered as the toric data of this
arrangement (domain face = fixed locus, crystal face = invariant subspace with its character
grading, angular face = moment map), and the program's entire corpus is recognized as the
complete analysis of the arrangement's 1-skeleton. What stands between that corpus and the prize
is exactly one statement — the symmetrization lemma of §4 — plus the two flanks already pinned.

**Fences.** §1–§2 are derivations from [ABF26]'s definitions plus MDS, with the dictionary
verified exactly at one cell (0 mismatches in all three checks); the RNC/torsion-packet form is
exact, and its Manin–Mumford flavour was previously reached by the program at the
collision-variety level (`torsion_coset_formulation.md`) — what is new is that it appears at the
definition level, before any reduction. §3's skeleton claim is checked against every attack
listed in `LANDING.md`, not against the literature at large. §4's symmetrization lemma is a
**formulation**, not a theorem, and both its truth and its falsity are live. §5 is a toy-scale
census (`q = 97`, `n ≤ 16`, `k = 2`); the MCA > CA exhibit is real at that scale and nothing
more is claimed for it. Nothing here advances the prize; the strip remains open. HANDOFF
untouched per instruction.
