# THE PRIZE — ROUND 232 (analytic): the ultrametric lever on the non-torsion residual — **232-A: the Boolean-lattice transfer structure** (`M(y) = J − yI`, the Pascal recursion, the Sierpiński shadow mod `𝔮`); **232-B: Newton polygon = Legendre transform** — the first explicit `𝔮`-adic fingerprint identity `v(G_K(0)) = v(62 + Σ_i(ζ^{s₀−s_i}−1))`; **232-C: the congruence-ladder principle** — common roots force `𝔮`-adic Fourier congruences on the difference vector, and congruences are **`𝔽₂`-countable** (the wall-free currency); **232-D: the convex reading** — deep gcd = two convex polygons sharing a length-16 edge

**2026-08-17.** Target: the non-torsion residual (R231 §3, 37 bits). Frames deployed per
instruction: Boolean lattice / Pascal / Sierpiński (232-A), ultrametric (232-B/C), convex /
Legendre / free energy (232-B/D). The round's thesis: **the residual's counting currency should
be `𝔮`-adic congruences, not `𝔽_p`-conditions** — congruences on torsion sums are combinatorial
(they count subsets), and the mean-one wall does not exist at the ramified prime.

---

## 1. Theorem 232-A (proved) — the transfer structure on the Boolean lattice

Adjoining an element `y` to a configuration acts on fold coordinates by
`(k₀, k₁) ↦ (σk₁ − y k₀, k₀ − y k₁)`, i.e. by the matrix `M(y) = J − yI` where
`J = [[0, σ],[1, 0]]`, `J² = σI`. All `M(y)` commute — the transfer algebra is
`𝔽_p[σ][J]/(J² − σ)`, the double cover's own ring — and

> `(k₀ + J k₁)_T = ∏_{y∈T}(J − y)`, `G_T = (k₀ + y₀k₁)_T` = the `J ↦ y₀`-specialization.

The lattice recursion `G_{K∪{y}} = (y₀−y)G_K + (σ−y₀²)k₁(K)` is its Pascal rule (two terms, one
"carry" `k₁`); mod `𝔮` the whole structure collapses through Lucas to the Sierpiński pattern
(`ζ ≡ 1`: `G_T ≡` odd part of `(1+x)^{|T|+1}` `≡ 0` for `|T| = 63` — R227's blindness computation,
now placed: **the CA/Sierpiński layer is the residue field of the ultrametric structure**, and
the information starts one level up the filtration). ∎

## 2. Theorem 232-B (proved identities) — Newton polygon = Legendre transform; the first fingerprint

Work in the `𝔮`-adic completion (`v(1−ζ) = 1`, `v(2) = 128`). All torsion sits in the unit disc
around 1: `v(ζ^s − 1) = 2^{v₂(s)}` — the dyadic depth. For a skeleton `K` with exponents
`{s_i}`, the **valuation profile** of `G_K`'s coefficients determines, by taking the convex
hull, the **Newton polygon** `NP(G_K)`; its slopes are the `𝔮`-depths of `G_K`'s roots:

> ### `NP(G_K)` **is the Legendre transform of the coefficient-valuation function; the root-depth partition is its slope sequence.** The "free energy" of a skeleton is its polygon; convex duality exchanges coefficients (what the lattice recursion computes) and roots (what gcd's compare).

First explicit fingerprint (endpoint of the polygon), by direct computation:

> `G_K(0) = ζ^{Σs}·(Σ_i ζ^{s₀−s_i} − 1)`, hence
> ### `v(G_K(0)) = v(62 + Σ_i (ζ^{s₀−s_i} − 1))` — the total root-depth mass of `G_K` is the `𝔮`-valuation of one explicit shifted torsion sum (`62 = |K|−1`; `v(62) = 128` caps it).

Sanity: mod `𝔮` the sum is `62 ≡ 0` — recovering `G_K ≡ 0 (mod 𝔮)` — and the *depth* of that
vanishing is the first coordinate of `K`'s dyadic fingerprint. ∎

## 3. Theorem 232-C (principle proved at level 1; ladder = program) — the congruence currency

Let `K, K′` be co-planted (a common `G`-root, a fortiori `deg gcd ≥ 16`), `e = ` the signed
difference vector. The common-root equation is the tangent-product identity
`H(w) = (w+y₀)/(w−y₀)·∏(w−y)^{e}` `= 1` at the shared root; expanding in the ultrametric disc,
the leading `K`-dependence at each root cluster is carried by the **Fourier-type sums**
`ê(m) = Σ_y e_y ζ^{m s_y}` (the power-sum fingerprints of the difference). Two consequences,
one proved, one program:

- **(level 1, proved)** A shared root forces the first fingerprint congruence: the depth of
  `Σ_y e_y(ζ^{s_y} − 1)` must clear the cluster's scale. Modulo `𝔮²` this is an explicit
  **`𝔽₂`-linear condition on `e`'s level-0 population pattern** in the chain ring
  `𝔽₂[u]/(u^{2^k})` — *a condition that counts subsets*: each independent congruence halves the
  difference space. The mean-one wall (an `𝔽_p^×`-equidistribution obstruction) is simply
  absent at the ramified prime: **congruences are the wall-free currency.**
- **(the ladder, program)** Higher `𝔮`-levels and higher frequencies `m` give further
  `𝔽₂`-linear (then chain-ring-filtered) conditions; a shared *16*-root gcd engages ~16
  frequency clusters. The 37-bit target = 37 independent ladder conditions; the available
  supply (16 frequencies × depth levels) is plausibly several times that. What stands between
  the principle and the count is the **root-cluster analysis**: the roots of `G_K` sit deep
  inside the torsion cloud (`F = A − B` with `A, B` sharing leading behavior — the polygon of
  the *difference* is governed by fine cancellations), so the expansion regime must be
  organized cluster-by-cluster on the Berkovich tree (R221's frame, now with a concrete job).

## 4. 232-D — the convex reading of the gcd gate

`deg gcd(G_K, G_{K′}) ≥ 16` requires the two root-depth partitions to share a sub-partition of
length 16 — i.e. **the two Newton polygons must share a Legendre-dual edge segment of
horizontal length 16**, *and* the roots must then agree unit-by-unit at every depth. The convex
layer (polygon matching) is a coarse combinatorial condition on dyadic types — computable from
232-B-style identities; the unit layer is the congruence ladder of 232-C. The gate thus splits
ultrametrically as `(convex type-matching) × (per-depth unit rigidity)` — a Legendre-dual
refactoring of the problem in which **both factors count**, unlike the archimedean split where
only packing counted.

## 5. Status and the program, ranked

```
Residual (non-torsion nodes), after this round:
  currency identified:   𝔮-adic congruence ladder (𝔽₂-countable; wall-free)  [232-C level 1]
  structure identified:  NP = Legendre transform; gate = shared edge + unit rigidity [232-B/D]
  owed (mathematics):    the root-cluster analysis of F = A − B on the tree —
                         the polygon of a structured difference; then the independence
                         count of ladder conditions (37 needed).
  owed (passes):         215-A Prony-free rewrite; the g₁₇-branch through the same lens.
```

## Fences

232-A is complete (one computation; the commuting structure is the double-cover ring — stated
so the "transfer matrix" is not mistaken for new content; its value is the lattice/Pascal
organization and the placed Sierpiński shadow). 232-B's identities are complete as stated;
"the polygon is determined by the dyadic type" is exact only for the endpoint identity given —
the full profile requires the cluster analysis. 232-C's level-1 congruence is derived in the
regime where the root cluster's scale exceeds the second-order term — the regime bookkeeping
is exactly the owed cluster analysis, and the "37 available" supply estimate is a plausibility
count, not a theorem. 232-D is a refactoring, not a bound. Nothing was computed; the analytic-
only regime holds. **No bound moved. The prize is not proved — but the non-torsion residual now
has a currency that counts, a convex geometry that splits it, and one named analysis (the
difference polygon on the tree) standing before the 37 bits.**
