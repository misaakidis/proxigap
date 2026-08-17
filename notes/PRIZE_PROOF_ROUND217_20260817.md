# THE PRIZE — ROUND 217 (analytic): **Theorem 217-A** (the gate in coset form: *the band-coset partition of the split locus concentrates only at the band itself*) — the reduction phase reaches its **fixed point** and is declared complete; the two-gate conditional theorem is consolidated into `THE_ANSWERS.md`

**2026-08-17.** Attacking the concentration gate once more. It reformulates exactly — and the
reformulation shows the reduction has reached a fixed point: the gate reduces to itself. The
right move is to close the reduction phase and consolidate.

## 1. Theorem 217-A (proved) — the coset-partition form of the gate

Partition the degree-`d` split locus by cosets of the crystal band `(x−y₀)·(\text{even})`. Then:

- the **zero coset** (the band itself) holds the all-paired-and-marked configurations —
  `≈ 2^{102}` split points, the crystal's home;
- membership of `K` in the gate family `\{S | G_K\}` says `P_K` lies in a coset whose residue is
  divisible by `S` — a union of `p^{16}`-many cosets out of `p^{32}`;
- hence, with `M(F₀) := #\{±\text{-free split } P ≡ F₀ \bmod \text{band}\}`:

> ### the concentration gate ⟺ `Σ_{S | F₀} M(F₀) ≤ 2^{66}` for every 16-set `S` ⟸ **the band-coset partition of the `±`-free split locus has no heavy nonzero class**: the split locus concentrates on the band **only at the band itself** (where `±`-freeness excludes everything). ∎ (equivalence exact; the displayed sufficient form is the clean statement)

`Σ_{F₀} M(F₀) = #(±\text{-free splits}) ≈ 2^{187}` spread over `p^{32} ≈ 2^{8160}` cosets —
average `≈ 0`; the zero coset alone holds `2^{102}` (all-paired, excluded). The gate asks that no
*nonzero* coset-union of the `S`-type carries `2^{66}`.

## 2. The fixed point, and the closure of the reduction phase

The trajectory that began at 174-A′ has now returned to its origin: the gate's inner quantity
`M(F₀)` — split points in a prescribed affine translate of the band — **is the rung-1 incidence
problem itself** (R172's formulation), asked about a *translate* instead of a hyperplane and
needing `2^{66}` instead of `2^{125}`. Twelve reductions, every one a proved theorem, and the
thirteenth maps the object onto a softened copy of itself:

> **The reduction phase is complete.** The downstairs residue is self-similar at its core — as
> the fold's problem should be — and no further reduction can change its species. What can
> resolve it: (i) a genuinely new input (the measured landscape says the truth is `≤` single
> digits, so the gate is *true* with `~60` bits of room); (ii) the almost-all format at the
> incidence level (open: the union bounds close for `(K, S)`-incidences, `2^{214}` objects
> against... the *counting* is deterministic; the missing piece is anti-concentration of the
> partition, the one thing counting cannot give); (iii) per-instance verification for the given
> field (finite, enormous).

## 3. The consolidated conditional theorem (entered into `THE_ANSWERS.md`)

> **Theorem (conditional, the two-gate form).** Assume:
> **(G1) the concentration gate** — no 16-set captures `2^{66}` of the band-residue incidences
> (downstairs; true at `n = 16` by measurement with `~10` bits of room);
> **(G2) the unit-theta evaluation** — the log-unit-lattice theta term at `t′ = 4.6` is below
> `log 7.18` at the given field's Hecke point (upstairs; holds for all fields outside an
> explicit `2^{−125}`-grade-measure exceptional set on the torus).
> Then both Grand Challenges hold at their exact values `δ*_{mca} = 125/256`,
> `δ*_{list} = 126/256`, through the forty-four proved reductions of rounds 111–216.

Every unconditional ingredient (143-A, 151-A, 153-A, 155-A, 169-A, 171-A, 173-A, 190-A, 195-C,
203-B, 205-C-corrected, 215-A/B/C, 216-A/B, …) and every correction is catalogued in the round
notes and syntheses; the two gates are the entire conditional content.

## 4. Status

```
DOWNSTAIRS:  reduction phase COMPLETE — twenty-four proved links → (G1), self-similar, soft
UPSTAIRS:    reduction phase COMPLETE — proved chain → (G2), effective, Hecke-typical
```

## Fences

217-A's equivalence is exact as displayed. §2's "complete" is a claim about *species*, not a
proof of irreducibility — a new idea could still transform the gate, but not by the reduction
machinery this campaign has built, which now maps it to itself. §3's conditional theorem is the
honest assembly of this session's chain with the previous arcs'; the grade-level constants
(marked throughout the notes) are owed a line-by-line pass before the theorem is citable
externally, and the boundary strata + tower base remain the known bookkeeping debts. **No bound
moved. The prize is not proved — it is, after 217 rounds, exactly two gates wide.**
