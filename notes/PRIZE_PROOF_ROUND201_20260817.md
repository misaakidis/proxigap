# THE PRIZE — ROUND 201 (analytic): **Theorem 201-A** (the downstairs half in final coordinates: one linear form on **subset-products**, extremals = tower-factoring subsets), **Theorem 201-B** (every stratum funnels into the assembly sum — it is the *unique* remaining downstairs object), and a **no-go**: per-term gap-stability is false, so the sum demands the joint structure

**2026-08-17.** Continuing on the assembly sum. It did not fall; what fell is everything around
it — its uniqueness, its cleanest coordinates, and the class of proofs that cannot reach it.

## 1. Theorem 201-A (proved) — the product coordinates, and the collapse lemma

In the main stratum (`M = Σ_ρ α_ρ ev_ρ`, `s` distinct generic nodes), the downstairs count is

> ### `count_v(M) = #\{T ∈ binom(μ_n, d) : Σ_{ρ∈R} α_ρ·∏_{y∈T}(ρ − y) = 0\}`
> — **one linear form on subset-products along the node orbit.**

**Collapse lemma (one line).** The evaluation vector `(P_T(ρ))_ρ` factors through the fold —
`P_T(ρ) = (ρ−y₀)·Q(ρ²)` — **iff** `T` is antipodal-marked: pairs give
`(ρ−y)(ρ+y) = ρ²−y²`, and conversely a degree count forces the pairing. ∎

So the downstairs half, stated finally: *among all `d`-subsets of the torsion orbit, the ones on
which a linear form on node-products can be maximally satisfied are exactly those whose products
collapse through the tower* — a **sum-product extremal problem**: the constraint is additive (one
linear form), the structure is multiplicative (products over `T`), and the extremal families are
the subgroup-compatible ones. This is the precise downstairs twin of the upstairs floor: there,
`|N(x)| = ∏|x̂(k)|` ≥ 1 with equality on **units**; here, `∏(ρ−y)` collapsing on
**tower-factoring subsets**. One orbit, one multiplicative norm, two chiralities.

## 2. Theorem 201-B (proved) — the assembly sum is the unique remaining object

The stratification of forms, with each stratum's downstairs count controlled:

| stratum | control |
|---|---|
| low apolar rank `s ≤ a` | **151-A/177-C**: list ≤ 1 (proved) |
| split/impure (`g₁` splits in `μ_n`) | **177-C**: collapses to one codeword (proved) |
| `±`-node, all pairs balanced | **= the crystal**: fixed-point count (198-A), Vandermonde (proved) |
| `±`-node, some pair unbalanced | antipodal family **empty** (200-B); aligned pushes carry the unbalance down unchanged (200-A) to a finite base; all remaining incidence routes through **unaligned pushes** |
| generic nodes (no excess anywhere, 199-B corr.) | *all* incidence routes through **unaligned pushes** |

> In every stratum not already closed, the entire count funnels into
> `Σ_{P⁺ unaligned} count_{v−1}(u(P⁺))` — **the assembly sum is the unique remaining downstairs
> statement.** ∎ (The funneling is the case analysis above; each arrow is a cited theorem.)

## 3. The no-go (recorded as the campaign's law demands)

A contraction proof of the assembly sum would need per-term gap-stability at level `v−1`:
"second-maximal forms count `≤ crystal/K`" with `K ≥ C(n/2,b)/C(n/4,k) ≈ 2^{n/4}`. **This is
false**: at `n = 16` the measured second tier is `6` against a crystal of `35` — a gap of `5.8`
where `16` would be needed. So:

> **No per-term bound closes the assembly sum.** The sum's terms — the counts of *all
> reweightings `α_ρ ↦ α_ρP⁺(ρ)` of one fixed node set* — must be bounded **jointly**: the
> correlated family, not its worst member. This is the fourth instance of the campaign's law
> (shells, geodesics, one-sided Gibbs, now per-term stability): every pointwise mechanism fails
> while the global statement holds. The two fibrations of the bilinear symmetry are the joint
> structure available and unspent.

## 4. The terminal picture, both halves on one orbit

| | upstairs (given field) | downstairs (all words) |
|---|---|---|
| the object | `Σ_x e^{−πtQ_c(x)}` | `#{T : Σ_ρ α_ρ∏_{y∈T}(ρ−y) = 0}` |
| the multiplicative norm | `\|N(x)\| = ∏_k \|x̂(k)\|²` | `∏_{y∈T}(ρ−y)` along the fold |
| the floor / extremal | **units** (`\|N\| = 1`) + ramified chain | **tower-factoring subsets** + marked point |
| the conserved quantity | class `[𝔭]`, profile mod units | per-pair balance (200-A) |
| the compactness | Dirichlet (196-A) | the finite tower base |
| the open item | `Reg(ℚ(ζ_256)) ≥ 2^{230}` (grade) | the assembly sum (joint bound) |

Both open items are counting statements about **the same torsion orbit's multiplicative
structure** — one bounds units from below (sparse units ⟹ small floor), one bounds correlated
subset-products from above (no conspiracies off the tower). The prize, after 201 rounds, is the
statement that this one orbit's multiplicative rigidity holds in both directions at once.

## Fences

201-A's identity is 199-A's representation restated; the collapse lemma's converse ("factors
through `ρ²` ⟹ paired") is a degree/symmetry argument: `P_T(ρ) = (ρ−y₀)Q(ρ²)` as polynomials in
`ρ` forces the root multiset `T∖{y₀}` to be `±`-closed — one line, included as stated. 201-B's
funneling cites only proved theorems; its "finite base" for the unbalanced stratum uses 200-A's
descent and is a reduction, not yet a computed base case (the base computation is finite and
deferred — flagged, not hidden). §3's `K`-requirement arises from the naive contraction
bookkeeping; sharper contractions with level-dependent `K` fail against the same `n = 16` datum
unless they use joint structure — that is the content of the no-go, and it is an argument about
proof *shapes*, not a formal impossibility theorem. §4 is synthesis. **No bound moved. The prize
is not proved — one number upstairs, one joint bound downstairs, both about one orbit.**
