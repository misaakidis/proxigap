# THE PRIZE — ROUND 199 (analytic): **Lemma 199-A** (the transfer acts on Prony representations by *reweighting*), **Theorem 199-B** (excess dimension classified in the main stratum: nodes confined to **the marked point, the pole, and fold-pairs**) — and the two attack mechanisms fall out as the **factors of one cubic constraint**

**2026-08-17.** Attacking Conjecture 198-C analytically. It falls in the main stratum, and the
way it falls derives the campaign's oldest classification from a one-line factorization.

## 1. Lemma 199-A (proved) — the transfer is a reweighting

Let `W` have apolar rank `s` with squarefree apolar generator, so `Λ = Σ_{ρ∈R} α_ρ·ev_ρ` —
a minimal Prony representation with `|R| = s` distinct nodes and all `α_ρ ≠ 0`. Then for any
`P⁺`:

> ### `Λ⁺(g) = Λ(g·P⁺) = Σ_{ρ∈R} α_ρ·P⁺(ρ)·ev_ρ(g)` —
> **the fold transfer fixes the nodes and multiplies each weight by `P⁺(ρ)`.** ∎

The recursion of 192-A, in Prony coordinates, is diagonal: the nodes are conserved quantities of
the fold, the weights flow. (This is R148's Law 2 — "the pinned value flows `λ ↦ λβ`" — reappearing
as an exact statement about *all* functionals, not only the covariant family.)

## 2. Theorem 199-B (proved, main stratum) — the excess classification

Fix a level-`(v−1)` crystal cone `K_{y₀′}` (annihilator of the odd band through `y₀′`). Assume
`s = (d+1)/2` (full apolar rank — the generic and, by R177, the *crystal's own* stratum),
squarefree generator, and `b + 1 ≥ s` (the balanced splits; the prize's main split has
`b+1 = 65 ≥ 64 = s`). Then `Λ⁺ ∈ K_{y₀′}` reads

`Σ_ρ [α_ρ·(ρ−y₀′)·ρ]·P⁺(ρ)·h(ρ²) = 0` for all admissible `h`,

and the aligned locus `{P⁺ : Λ⁺ ∈ K_{y₀′}}` has codimension `a/2` (198-B) **unless** the
condition system degenerates: some `H = Σβ_i h_i ≠ 0` with the functional
`ρ ↦ α_ρ(ρ−y₀′)·ρ·H(ρ²)` annihilating all `(P⁺(ρ))_ρ`. Since the evaluation map is injective for
`b+1 ≥ s` and the `α_ρ` are nonzero, this forces, **at every node**:

> ### `(ρ − y₀′)·ρ·H(ρ²) = 0` — each node is **the marked point**, or **the pole `ρ = 0`**, or a member of a **`±`-symmetric pair** (a root of `H(x²)`).

*Conversely*, the crystal's own band-annihilation forces its nodes to collide in squares — its
node set **is** marked-point-plus-`±`-pairs. ∎

**The classification the factorization performs.** The three factors of the cubic-type constraint
`(ρ−y₀′)·ρ·H(ρ²)` are exactly the campaign's complete list of specialness mechanisms
(`GEOMETRIC_PRIZE` §4, sought since R144 as conjecture S3):

| factor | mechanism |
|---|---|
| `ρ = y₀′` | list membership (the marked point itself) |
| `ρ = 0` | **boundary-hiding** — rank hidden at the pole of the torus |
| `H(ρ²) = 0` | **cover-pulling** — nodes paired along the fold |

*"Every excess-dimensional alignment is boundary-hiding or cover-pulling"* is not a conjecture to
be verified case-by-case: **it is the factorization of one constraint**, and there is no room in
the polynomial for a third mechanism.

## 3. What remains of 198-C after this round

| stratum | status |
|---|---|
| full rank, squarefree, balanced splits | **PROVED** (199-B) |
| low apolar rank `s ≤ a` | **already proved** (151-A/177-C: list ≤ 1 — impure/low-rank collapse) |
| confluent (non-squarefree) generator | open — jets replace evaluations; the factorization argument extends with multiplicity bookkeeping (expected mechanical) |
| unbalanced splits `b + 1 < s` | open — evaluation not injective; small `b` carries small `C(n/2,b)` weight (expected bookkeeping) |
| **within the `±`-node variety: count ≤ crystal** | **open — the true residue.** `±`-symmetric nodes put `W` in a proper subvariety (codim `≈ (d+1)/4`) *containing* the crystal space; membership in the crystal space itself is **one further linear condition per pair** on the weights (`(α_ρ+α_{−ρ})ρ = y₀′(α_ρ−α_{−ρ})`). The remaining claim: within the `±`-node family, the incidence count is maximised when every pair-condition holds — i.e. at the crystal. One parameter per pair. |

The residue is a *one-dimensional-per-pair* optimization inside an explicitly parametrized
family — incomparably smaller than 174-A′ as originally posed, and of the same species as the
per-pair analyses the campaign has already executed (144/155's pair profiles).

## 4. The prize, end to end, after this round

```
UPSTAIRS:    nine proved links → Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)              [one number]
DOWNSTAIRS:  172 → 192-A → 198-A → 198-B → 199-A/B (main stratum PROVED)
             → [residue: per-pair weight optimization + two bookkeeping strata]
             → 183 → 174-A′
```

The downstairs open item is no longer a classification-in-the-dark: the mechanisms are provably
exhaustive (they are factors), the excess variety is parametrized, and what is left is an
extremization with one parameter per pair.

## Fences

199-A is one line, valid whenever the apolar generator is squarefree (minimal representations
exist and are unique in the full-rank stratum). 199-B's proof is complete under its three stated
hypotheses; the quantifier is per-cone (`y₀′` fixed; excess *for some cone* gives the
classification *for that cone's* marked point). The converse direction (crystal ⟹ `±`-nodes) uses
distinctness of the squares in a minimal representation — one line, included. §2's table equates
`ρ = 0` with the boundary mechanism via the border-rank dictionary of R147 (nodes at `{0,∞}` =
rank at the poles); the `∞` pole appears in the projectivized version (top-coefficient
degeneration), elided here. §3's two bookkeeping strata are expectations, not proofs; the
per-pair residue is stated exactly and remains open. **No bound moved. The prize is not proved —
but S3, sought since R144, is now a factorization, and 198-C is proved where the mass lives.**
