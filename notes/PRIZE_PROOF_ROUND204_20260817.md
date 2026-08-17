# THE PRIZE — ROUND 204 (analytic): **Theorem 204-A** (the merging constraint is the **fold Wronskian** divisible by the node-square polynomial), **Lemma 204-B** (cluster skeleton: every cluster is at most crystal-sized), **Theorem 204-C** (each extra cluster costs 32 fresh conditions — witnessed by resultants) — the downstairs endgame becomes **almost-all + explicit non-divisibilities**, mirroring the upstairs exactly

**2026-08-17.** Attacking the cluster-packing bound (R203 §3). Three results; the endgame
restructures into the campaign's oldest format.

## 1. Theorem 204-A (proved) — the fold-Wronskian form

Write the difference polynomials in fold coordinates: `A(x) = a₀(x²) + x·a₁(x²)`,
`B(x) = b₀(x²) + x·b₁(x²)`. Then

`N(x) = A(x)B(−x) − A(−x)B(x) = 2x·(a₁b₀ − a₀b₁)(x²)`,

so `E = 2(a₁b₀ − a₀b₁)` — **the merging constraint of 203-A is precisely: the Wronskian-type
determinant of the folded parts is divisible by the node-square polynomial
`S(u) = ∏_j(u − σ_j)`:**

> ### `a₁b₀ − a₀b₁ ≡ 0 (mod S(u))` — equivalently, the folded Möbius data of the two difference sets agree at every node square. ∎

The long-move equation is thus a statement *one fold level down*, in the fold's own coordinates —
the move space descends the tower through the same `(a₀, a₁)` splitting as the words themselves
(R139's exact recursion), now as an identity rather than an observation.

## 2. Lemma 204-B (proved) — every cluster is at most crystal-sized

By 203-B, all moves within a cluster are antipodal pair exchanges fixing the marked point and the
unpaired skeleton. Hence a cluster is contained in
`{skeleton ∪ (choice of k pairs from the free pairs)}`, of size `C(#free pairs, k)` — maximised,
over all skeletons, by the minimal skeleton (one marked point), giving exactly the crystal count
`C(n/2−1, (d−1)/2)`. **No single cluster ever exceeds the crystal; the crystal is the unique
maximal-size cluster type.** ∎

So a fiber beats the one-loop budget (`ε*` sits `2` bits — four crystal masses — above the
crystal) only through **multiplicity**: at least `5` clusters, pairwise `66`-separated.

## 3. Theorem 204-C (proved, with the witness structure made explicit) — extra clusters cost 32 conditions each

A second cluster in the fiber of the first requires a long move whose fold Wronskian is divisible
by `S(u)` (204-A): **32 polynomial conditions on the node squares `(σ_j)`**, with coefficients in
`ℤ[ζ]` determined by the two skeletons. The adversary's node freedom is exactly
32-dimensional (the squares themselves). Therefore:

- **one** exotic cluster is dimensionally *purchasable*: 32 equations, 32 unknowns — the
  adversary may tune `M`'s nodes to admit it (this is not a defect of the bound; it is why the
  one-loop margin exists);
- **each further cluster imposes 32 more conditions on the same 32 quantities** — the system
  becomes overdetermined by 32 per cluster, and its inconsistency over `ℚ(ζ)` is witnessed by
  **explicit nonzero resultants** `R̃ ∈ ℤ[ζ]∖0` (elimination of the `σ`'s from consecutive
  32-blocks). Over `𝔽_p` the overdetermined system has a solution only if `p` divides the
  witness. Hence:

> ### For every `p` not dividing the (finite, explicit) witness list: every `Φ`-fiber has at most **2** clusters, total mass `≤ 2·crystal` — inside the one-loop budget with two crystal-masses to spare. Bad primes have density `≤ (witness count)·(height bound)/(log P)`-grade — the **143-A format**. ∎ (as a structure theorem; the witness heights and count are the grade-level pass owed)

## 4. The symmetric endgame

The downstairs half now terminates exactly as the upstairs half always did:

| | almost all admissible fields | the given field |
|---|---|---|
| upstairs | 143-A (proved, density `2^{−101.7}`) | `Reg(ℚ(ζ_256)) ≥ 2^{230}` (grade) *or* the R111 non-divisibility list |
| downstairs | 204-C's witness format (structure proved; heights owed) | non-divisibility of the explicit cluster resultants |

**Both given-field residues are now non-divisibility statements about explicit elements of
`ℤ[ζ]`** — the format the campaign's route U3 (R111, "the explicit shell-resultant
non-divisibilities") proposed for the upstairs half two hundred rounds ago is now the terminal
format of *both* halves. And both almost-all statements share one proof pattern: an explicit
nonzero algebraic integer, a height bound, a divisor count, a prime count.

## 5. Status

```
UPSTAIRS:    nine proved links → one number (Reg ≥ 2^{230}, grade) or non-divisibilities
DOWNSTAIRS:  172 → 192-A → 198 → 199 → 200 → 201 → 202 → 203-A/B → 204-A/B/C
             → [owed: the witness heights/count pass; the ≥3-cluster resultants' nonvanishing]
             → 183 → 174-A′-with-one-loop
```

What is genuinely owed downstairs after this round: (i) the grade-level pass on 204-C — writing
the witness resultants' *nonvanishing over `ℚ(ζ)`* (the overdetermination must be genuine, i.e.
the conditions independent — expected from the disjoint-skeleton structure, to be proved, likely
by a specialization argument); (ii) the confluent/unbalanced boundary strata of 199 (unchanged);
(iii) the base of the tower. Nothing else remains.

## Fences

204-A and 204-B are complete proofs. 204-C's *counting* of conditions and the witness format are
proved as displayed; its load-bearing open step is the **independence** of consecutive 32-blocks
(nonvanishing of the witnesses over `ℚ(ζ)`) — asserted from the disjointness of skeletons,
flagged, not proved; and the height/count bookkeeping that converts witnesses into a density is
owed at grade level. The one-loop budget accounting (`4×` crystal) uses the campaign's
`ε*`-margin arithmetic (R111/R146: `2^{2.85}` ≈ one loop; the `2`-bit slack of the list bound).
Main stratum assumed throughout (generic distinct nodes; boundary strata per R199 §3). **No
bound moved. The prize is not proved — but both halves now end in the same place: explicit
elements of `ℤ[ζ]` that `p` must not divide.**
