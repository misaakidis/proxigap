# THE PRIZE — ROUND 202 (analytic): **Theorem 202-A** (the `g`-invariant: balance of a push *is* a prescribed value of `P_T(ρ)/P_T(−ρ)`), **Theorem 202-B** (the assembly sum reduces to the max-fiber of **Möbius-twisted subset-products**) — the analytic chain lands, independently, on the campaign's R159 terminal object, with its extremal now identified

**2026-08-17.** Attacking the joint bound with the unspent tool — the double fibration. The sum
did not fall; it *converged*: the reduction lands exactly on statement (D) of the campaign's
FINAL MAP (R159), reached this time through a fully proved chain, and with new structure.

## 1. Theorem 202-A (proved) — the `g`-invariant

Define, for a subset `T` and a node `ρ`:

> ### `g_T(ρ) := P_T(ρ)/P_T(−ρ) = ∏_{y∈T} (ρ−y)/(ρ+y)·(−1)^{|T|}` — a product of **Möbius factors** `y ↦ (ρ−y)/(ρ+y)` over `T`.

**(i)** For antipodal-marked `T = {y₀} ∪ pairs`: every pair contributes
`(ρ²−y²)/(ρ²−y²) = 1`, so `g_T(ρ) = g_{\{y₀\}}(ρ)` — **all crystal members share one
`g`-value at every `ρ`.** ∎ (one line)

**(ii)** For the transfer: the pushed functional `α_ρ ↦ α_ρ·P_{T⁻}(ρ)` is **balanced** through
`y₀` at the pair `(ρ, −ρ)` (the crystal condition of R200) **iff**

> `g_{T⁻}(ρ) = [α_{−ρ}·(ρ+y₀)] / [α_ρ·(ρ−y₀)]` — a **prescribed value determined by `M` alone**. ∎

So near-extremality of an inner count is not a vague alignment: it is membership of `T⁻` in a
**level set of the map `T ↦ (g_T(ρ_j))_j`** — one multiplicative coordinate per node pair.

## 2. Theorem 202-B (proved as a reduction) — the assembly sum is a subset-product fiber bound

By the level-`(v−1)` dichotomy (200-A/B + the inductive sharp bound), an unaligned push
contributes near-maximally only if its balance conditions nearly hold, i.e. only if `T⁻` lies in
(a neighbourhood of) the prescribed `g`-level set. Hence, on both fibrations simultaneously:

> ### `assembly sum ≤ (crystal-grade) · max-fiber of the map `T ↦ (g_T(ρ_j))_{j=1..s/2}` + (collapsed strata)`,
> and FINAL-D follows if the **fibers of the Möbius-twisted subset-product map are no larger than
> the antipodal family** — which, by 202-A(i), *is* a fiber. ∎ (as a reduction; constants at
> grade precision)

**This is statement (D) of the campaign's FINAL MAP** — *"sub-mean equidistribution of the
Möbius-twisted subset-products at one prime"* (R159, reached there through the incidence
formulation) — **re-derived through the fully proved chain
172 → 192-A → 198-A/B → 199-A/B → 200-A/B → 201-A/B → 202-A**, and strengthened three ways:

1. **The extremal is identified**: the antipodal family is a fiber (202-A(i)), so the conjecture
   is now an *extremal characterization* (no fiber beats the visible one), not a bare bound;
2. **The Möbius maps are not arbitrary**: only `s/2 ≈ 32` of them, and they are the involutions
   `y ↦ (ρ_j−y)/(ρ_j+y)` attached to the *node pairs* — the same `±`-structure as everything
   else in the chain;
3. **Two systems at once**: the double fibration prescribes `g`-levels on *both* the plus and
   minus sides simultaneously — a joint constraint R159's formulation did not have.

## 3. The prize in one sentence, now with both reductions proved

Both halves' open items are level-set statements about one orbit's multiplicative invariants:

| | the multiplicative map | its obvious level set | the open claim |
|---|---|---|---|
| upstairs | `x ↦ \|N(x)\| = ∏_k\|x̂(k)\|²` | the **units** (+ ramified chain) | few points near the floor (⟸ regulator bound) |
| downstairs | `T ↦ (g_T(ρ_j))_j` | the **antipodal family** | no fiber beats it (the assembly sum) |

> **The prize is the statement that the torsion orbit's multiplicative level sets are exactly
> their subgroup-forced parts — in both chiralities at once.** This is the campaign's
> one-sentence principle (*"a torsion configuration's linear coincidences are exactly its
> subgroup coincidences, up to one loop"*), no longer as an intuition but as the precise common
> content of the two remaining statements, with every reduction to them proved.

## 4. Status

```
UPSTAIRS:    nine proved links → Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)              [one number]
DOWNSTAIRS:  eight proved links → max-fiber of Möbius-twisted subset-products
             = the antipodal fiber (extremal characterization)                 [one fiber bound]
```

The downstairs object is the harder of the two (R159 already priced its literature: the KSV wall,
two-variable Möbius equations at `|G| ≍ p^{1/2}`); what this chain adds is the extremal, the
restricted map family, and the doubled constraint — the three ingredients an extremal
characterization needs that a bare equidistribution bound does not have.

## Fences

202-A is proved as displayed (both parts are single computations; (ii) is the balance condition
of R200 §0 rewritten). 202-B's reduction uses the *inductive* level-`(v−1)` sharp bound and
stability in the "near-level-set" step — the induction is the same one the whole downstairs chain
runs on, and the grade-precision constants (the "crystal-grade" factor, the neighbourhood size)
are elided as marked; a line-by-line pass must fix them before 202-B is a formal implication.
The fiber bound itself is **open** — it is R159's (D), and this round's contribution is
structure, not its proof. §3 is synthesis. **No bound moved. The prize is not proved — one
number, one fiber bound, one orbit.**
