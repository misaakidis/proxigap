# THE PRIZE — ROUND 207 (analytic): **Theorem 207-A** (co-profiled cliques have at most 32 images, modulo one explicit minor), **Lemma 207-B** (flips are long: the flip family is `≤ 2^{62}`), **207-C** (the assembled budget closes at `2^{125.8} < 2^{126.4}`) — the downstairs terminal object is a **torsion-evaluation determinant**, the same species as R136's *proved* non-vanishing

**2026-08-17.** The triple-witness step, attacked. It generalizes to a clique bound with a clean
linear-algebra core, and the terminal object lands next to a statement the corpus already proved.

## 1. Theorem 207-A (proved, modulo the named minor) — cliques cap at 32

A **co-profiled clique** is a set of pairwise-distinct class-images `K₁, …, K_t` (±-free,
pairwise symmetric-difference `≥ 65`) admitting a common pinning: all `P_{K_i}` in one
`L(τ̄)` over `ℚ̄` — equivalently, all pairwise fold-Wronskians share 32 distinct roots.

Since `dim L(τ̄) = 32`, any 33 of the `P_{K_i}` are linearly dependent:
`Σ_{i≤33} λ_i P_{K_i} = 0`. Evaluate at the 63 roots `y ∈ K₁`: `P_{K_1}(y) = 0`, so the vector
`λ' = (λ_2,…,λ_{33})` is orthogonal to all 63 evaluation vectors `(P_{K_i}(y))_{i≥2}`. If the
`63 × 32` **torsion-evaluation matrix** `[P_{K_i}(y)]_{y∈K₁, i}` has rank 32, then `λ' = 0`,
hence `λ_1 P_{K_1} = 0`, contradiction. Therefore:

> ### either `t ≤ 32`, or an explicit `32×32` minor `det[P_{K_i}(y_j)]` **vanishes in `ℤ[ζ]`** — entries are products of differences of `2^k`-th roots of unity. ∎

## 2. Lemma 207-B (proved) — flips are long

A sign-flip move has equal difference sizes `δ_A = δ_B = |S|`, so 205-A applies whenever
`2|S| ≤ 64`: the flip set would be `±`-closed inside a `±`-free skeleton — empty. Hence
**every genuine flip has `|S| ≥ 33`**, and the flip family of one image numbers
`≤ Σ_{s≥33} C(63,s) ≤ 2^{62}` — one bit under 206-B's cap, before even spending the
`a₀a₁ ≡ 0 (mod S)` congruence each flip must additionally satisfy. ∎

## 3. 207-C — the assembled budget

`(images ≤ 32) × (flips ≤ 2^{62}) × (exotic mass ≤ 2^{58.8}) = 2^{125.8} < 2^{126.4}` — the
exotic budget (list ceiling `2^{127}` minus the crystal), **0.6 bits to spare**, with the unspent
flip congruence as reserve margin. The downstairs fiber bound — hence, through the proved chain,
the sharp-with-one-loop list bound — now rests on:

> **The terminal downstairs object: non-vanishing over `ℚ(ζ)` of the torsion-evaluation
> determinants `det[P_{K_i}(y_j)]_{32×32}`** — entries `∏_{y′∈K_i}(y_j − y′)`, all arguments
> `2^k`-th roots of unity — for every admissible 33-tuple of pairwise-far `±`-free
> configurations. Then heights → the 143-A almost-all format; given field → explicit
> non-divisibility.

## 4. The species identification — R136 proved the neighbouring statement

The corpus's 2-adic arc refinement (R136, `GEOMETRIC_PRIZE` §3.6) **proved**: every
consecutive-column minor of the `μ_{2^m}`-DFT is a Vandermonde whose entry-differences have
2-power norm, hence **vanishes mod no odd `p`**. The terminal object is the same species one
step up: determinants built from differences of 2-power roots of unity, where every entry has
2-power field-norm (`N(y − y′) ∈ 2^ℕ` — the `disc = 2^{896}` mechanism). What R136's technique
gives for free: the determinant's norm is `2^a ×` (odd part), and non-vanishing mod odd `p`
follows wherever the *odd part is trivial or controlled* — the exact question to settle, per
configuration class, and a finitely-checkable one at each size. **The downstairs half's last
object is a 2-adic statement about the fold's own torsion — the campaign ends where its
geometry always pointed: at the prime 2.**

## 5. Status

```
DOWNSTAIRS:  fifteen proved links → [torsion-evaluation determinants ≠ 0 /ℚ(ζ)]
             → 183 → sharp list bound with one loop
UPSTAIRS:    nine proved links  → [Reg(ℚ(ζ_256)) ≥ 2^{230}, grade]
```

Both terminal objects are characteristic-zero, effective, finitely-checkable-per-instance
statements about `ℤ[ζ_{2^k}]`: one determinant non-vanishing, one regulator lower bound. Owed
around them: the grade passes, the boundary strata, the tower base, the non-principal frame
(197-B reduced it to the principal case upstairs; downstairs is class-free).

## Fences

207-A's dependence argument is complete; the rank-32 step is exactly the named minor
non-vanishing — the theorem is stated as conditional on it, and the minor is explicit per
33-tuple. 207-B is complete. 207-C's arithmetic uses the campaign's ceiling/crystal values at
grade precision; 0.6 bits is thin and the line-by-line pass may shift it — the flip-congruence
reserve exists precisely for that. §4's identification is structural; R136's proof covers
Vandermonde-factorable minors, ours need not factor — "same species" is a statement about the
entries and the 2-adic strategy, not a claim the proof transfers verbatim. **No bound moved. The
prize is not proved — one determinant, one regulator.**
