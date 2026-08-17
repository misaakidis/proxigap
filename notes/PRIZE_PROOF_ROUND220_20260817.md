# THE PRIZE — ROUND 220 (analytic): improvement pass — **Theorem 220-A** (extension rigidity: the gate family admits *no* `±`-free extension — two exact one-line identities), **Theorem 220-B** (no degenerate members), and **(G-unified) sharpened to exact quantifiers**

**2026-08-17.** "Improve." Three improvements: two new unconditional rigidity theorems that
shrink the gate family's structure, and the unified statement re-stated with exact quantifiers.

## 1. Theorem 220-A (proved) — extension rigidity of the gate family

Let `K` lie in the gate family (`S | G_K`, i.e. `k₀(σ_j) = −y₀k₁(σ_j)` at all 16 node-squares).
The fold coordinates update under one extension by `(k₀, k₁) ↦ (uk₁ − yk₀,\; k₀ − yk₁)`, giving
two **exact identities on the gate locus**:

> `G_{K∪\{y\}}(σ_j) = k₁(σ_j)·(σ_j − y₀²)` — **independent of `y`**;
> `G_{K∪\{y,y′\}}(σ_j) = k₁(σ_j)·(y + y′)·(y₀² − σ_j)`.

Since the nodes are generic (`σ_j ≠ y₀²`) and the degenerate branch `k₁(σ_j) = 0` is empty
(220-B):

> ### **no `±`-free one-element extension of a gate member is a gate member; a two-element extension re-enters only via `y′ = −y` — excluded by `±`-freeness.** The gate family is an inclusion-antichain, isolated against all small `±`-free moves. ∎

(The `y`-independence of the first identity is the striking part: leaving the gate locus is a
property of `K` alone — the family sits where a fixed obstruction is nonvanishing, a
0-dimensionality signature.)

## 2. Theorem 220-B (proved) — no degenerate members

If `k₁(σ_j) = 0` at all node-squares (given the pinning, then also `k₀(σ_j) = 0`), then
`S(u) | \gcd(k₀, k₁)`, hence `S(x²) | P_K` — a degree-32 factor whose roots `±\sqrt{σ_j}` lie
**off `μ_n`** (generic nodes), contradicting that `P_K` splits over `μ_n`. ∎

So the gate family's members all have `k₁` nonvanishing on `S` — the identities of 220-A are
never vacuous, and the family carries a canonical nonzero "obstruction vector"
`(k₁(σ_j))_j ∈ (𝔽_p^×)^{16}` — one more explicit invariant for any future count.

## 3. The improved gate (the object after this round)

`N₁₆` now counts a family that is simultaneously: **(i)** `33`-separated (rigidity, D5);
**(ii)** an inclusion-antichain isolated against `±`-free extensions (220-A); **(iii)**
degenerate-free with a nonvanishing obstruction vector (220-B); **(iv)** mass-graded by balance
(`β = 0` heavy members witness-priced at multiplicity ≤ 2; `β ≠ 0` members `2^{28}`-light,
218); **(v)** needing only `N₁₆ ≤ 2^{98}`-grade. Every clause is a proved theorem; the count is
the one open number.

## 4. (G-unified), sharpened to exact quantifiers

> **(G-unified, precise form).** Let `𝒰_k = ⟨ζ^a, 1−ζ^c⟩ ⊂ ℚ(ζ_{2^k})^×`. Consider vanishing
> sums `Σ_{i=1}^{N} ε_i u_i = 0` with `ε_i ∈ \{±1\}`, `u_i ∈ 𝒰_k` of weight `≤ 2` (products of
> at most two generators over torsion), and `N ≤ 2^{k}` terms. **Claim:** every such sum is a
> `ℤ`-combination of the forced relations — the Lam–Leung pairs `ζ^a − ζ^{a} `-type,
> `(1−ζ^c) + ζ^c(1−ζ^{−c})`-type, and their `(1−ζ)`-chain dressings — with total multiplicity
> defect at most `2^{⌈(k+3)/2⌉}`-grade (one loop); and the log-lattice of `𝒰_k ∩ ℤ[ζ]^×` has
> covolume exactly the Sinnott/class-number value. Then (G1) holds with the R218 constants, and
> (G2) holds for every field whose Hecke point is `ρ_{typ}`-typical.

The quantifiers are now checkable: weight ≤ 2, `N ≤ 2^k` terms, `±1` coefficients, one-loop
defect. At `k = 8` this is a finite-flavoured statement about `⟨μ_{256}, 1−ζ^c⟩` — the smallest
exact box the campaign has drawn around the whole prize.

## Fences

220-A/B are complete one-computation proofs (the update rule is the product formula for fold
coordinates; both identities were derived and simplified in-line, and their forms — constants
independent of `y`, the `(y+y′)` factor — are exactly what forces the conclusions). The
"0-dimensionality signature" is a reading, not a theorem. §4's forced-relation list is stated at
shape level; the precise generating set of the relation module of `𝒰_k` at weight ≤ 2 is
classical territory (cyclotomic relation modules) and its exact form should be pinned against
the literature before external use. **No bound moved. The prize is not proved — the gate family
is now antichain-rigid, obstruction-carrying, and one soft count wide.**
