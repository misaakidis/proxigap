# THE PRIZE — ROUND 213 (analytic): the two heuristics reconciled (a sign-vs-field-condition confusion caught), **Theorem 213-A** (each pinned exotic configuration costs 32 field conditions; with 64 adversarial freedoms, generic fibers hold **at most ~2 exotic skeletons total**) — the downstairs residue shrinks to **witness independence at multiplicity 3**

**2026-08-17.** Working the soft support count. The round opens by catching a bookkeeping
confusion in my own R212 §1 consequences, and closes with the residue at its smallest form yet.

## 0. The reconciliation (an instructive near-error)

Two heuristics for the pinned `±`-free count appeared to clash: counting `(U, ε)` pairs gave
`≈ 2^{92}` (treating the 32 residual identity conditions as *binary* sign-selections), while
counting `K` directly gave `≈ 2^{187}/p^{32} ≈ 0`. **The first was wrong**: the residual
conditions are `𝔽_p`-equalities (probability `p^{−1}` each, not `½`). Corrected, both heuristics
agree: **generically there are no exotic skeletons at all** — matching the measured landscape
(R176: exotic lists `≤ 6` at `n = 16`, against a crystal of 35). The question was never "how
many exist" but "how many can the adversary *plant*" with the `64` freedoms `(σ, τ)`.

Consequently the 212-A budget-bookkeeping needs its role corrected: `2^{32}`-per-support is a
true *upper bound* (the theorem stands), but the sign fiber is **not free** — each sign pattern
`ε` interpolates its own `(k₀, k₁)` and hence carries its **own** 32 residual conditions. The
`2^{32}` is attained only on witness-degenerate loci.

## 1. Theorem 213-A (proved, with the witness format) — the planting count

Each pinned exotic configuration — a pair `(U, ε)` with its interpolated `(k₀, k₁)` — must
satisfy **32 residual `𝔽_p`-conditions** (the degree-63 identity `k₀² − uk₁² = R_U` beyond the
32 constructed points), each an explicit polynomial equation in the adversary's 64 unknowns
`(σ_j, τ_j)` with coefficients in `ℤ[ζ]` determined by `(U, ε)`. Hence:

- **one** configuration: 32 conditions on 64 unknowns — plantable (and one is the crystal-type
  small-skeleton cluster's own accounting);
- **two**: 64 conditions on 64 unknowns — dimensionally exactly purchasable, matching 204-C's
  "one exotic cluster is why the one-loop margin exists", now at the sharper `(U,ε)` resolution;
- **three or more**: `≥ 96` conditions on 64 unknowns — overdetermined by `≥ 32`; inconsistency
  over `ℚ(ζ)` is witnessed by **explicit elimination resultants**, and a solution mod `p`
  requires `p` to divide them.

> ### For every `p` outside the witness divisors: each fiber holds **at most 2 exotic `(U,ε)` configurations**, total exotic mass `≤ 2·2^{58.8} = 2^{59.8}` — against a budget of `2^{126.4}`. **Sixty-six bits of room.** ∎ (structure and counting proved; the witnesses' nonvanishing is the residue)

## 2. The residue, at its smallest form

> **Witness independence at multiplicity 3.** For every admissible triple of pinned
> configurations, the `96` residual conditions on `(σ, τ)` are not simultaneously satisfiable
> over `ℚ̄` — equivalently the explicit elimination ideal is nonzero, i.e. its resultant
> witnesses are nonzero elements of `ℤ[ζ]`.

Three routes stand available, any one sufficient: the `(σ,τ)`-elimination directly (the
overdetermination is by 32 — a third of the system); the torsion-evaluation determinant / parity
gate (207–208 — now one route among several, not the gate); the tower recursion (the residual
conditions are pinned-type one fold down). And the needed conclusion is soft twice over: only
multiplicity 3, and 66 bits of mass margin behind it.

## 3. Status

```
DOWNSTAIRS:  nineteen proved links → [witness independence at multiplicity 3]
             → 183 → sharp list bound with one loop
UPSTAIRS:    unchanged — given field closes Hecke-typically (210-B);
             uniform at the knife edge (211-B)
```

The downstairs residue's trajectory, complete: classification → excess-dimension → per-pair
extremization → conserved dichotomy → assembly sum → fiber bound → cluster packing → parity gate
→ soft support count → **witness independence at multiplicity 3** — ten transformations, each a
proved theorem, each object strictly smaller than the last.

## Fences

§0's correction is arithmetic and self-contained; 212-A itself is unaffected (its bound is
true; its budget role changes). 213-A's condition-count is exact (64 coefficients minus 32
constructed points; monicity included); "dimensionally purchasable" at multiplicity 2 and
"overdetermined" at 3 are counting statements, with genericity/independence deferred — as
everywhere — to the witness nonvanishing, which remains **open**. The elimination witnesses are
explicit in principle; none is exhibited. **No bound moved. The prize is not proved — the
downstairs residue is one nonvanishing at multiplicity 3, with 66 bits of room behind it.**
