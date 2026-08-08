# Orchestrator probe: the m-axis nesting, its attainment, and the moment curve

*Not a commissioned round. My own attempt, and my own idea refuted by my own probe
the same day I proposed it. Recorded because the refutation is worth more than the
proposal was, and because the repaired target is better posed.*

Provenance: `experiments/orch_m_nesting_probe.py`, exhaustive, no sampling, no fitting.

## 0. Why the m-axis

`THE_RESIDUE` §1 records monotonicity in `w` (fibres nest, so
`Λ_max(m,w+1) ≤ Λ_max(m,w)`) and states that it **"gives no leverage on uniformity in
`m`, which remains the binding difficulty."** The screened technique sweep
(`notes/SCAN_technique_sweep.md`) independently converged on the same axis: the one
surviving candidate in the residue (the CZ/Voloch/OSV ladder) satisfies five of six
spec clauses and **fails only m-uniformity**, and the sweep noted that nesting is the
only instrument of the "bound a max by its neighbours" shape, that the corpus has
exactly one (in `w`), and that **the m-axis analogue is un-asked**.

## 1. The elementary m-nesting, with proof

Let `F'` be a level-`(m+1)` fibre of size `L` over syndrome `z'`. Count pairs `(S',x)`
with `x ∈ S'`: there are `L(m+1)`. Removing `x` puts `S'∖{x}` in the level-`m` fibre
over `z' − ν(x)`, where `ν(x) = (x, x², …, x^w)`. Group the pairs by `x`; some `x`
occurs in at least `L(m+1)/n` of them, and for that `x` all the resulting sets lie in
**one** level-`m` fibre and are distinct (since `S = S'∖{x}` recovers `S'` via `S ∪ {x}`).
Hence

> **Λ_max(m+1, w) ≤ (n / (m+1)) · Λ_max(m, w).** [THM, elementary]

Telescoped this gives `n^m/m!` — the total count — so it is **vacuous as a chain**, and
vacuous for a diagnosable reason: the pigeonhole treats all `n` choices of `x` as equal,
consuming no arithmetic, which is exactly what §5 forbids ("any upper bound must consume
the arithmetic of `E_w`, not its information profile").

## 2. The pricing question, and the answer, which kills my first target

I proposed inventing a refinement: `Λ_max(m+1,w) ≤ κ·Λ_max(m,w)` with `κ = n^{o(1)}`,
obtained by using the arithmetic of `ν` rather than pigeonhole. I pre-registered the
criterion in the script docstring: *"If κ_true tracks κ_pigeon, the pigeonhole is
near-tight and the target is hopeless."*

**Measured, exhaustively, at five cells:** the pigeonhole bound is not merely tracked, it
is **ATTAINED**, exactly, at four steps:

| cell | m | Λ_max(m−1) | Λ_max(m) | n/m | equality |
|---|---|---|---|---|---|
| n=16 p=97 w=3 | 4 | 1 | 4 | 4.0000 | yes |
| n=16 p=97 w=3 | 8 | 3 | 6 | 2.0000 | yes |
| n=16 p=193 w=2 | 4 | 1 | 4 | 4.0000 | yes |
| n=32 p=193 w=2 | 6 | 12 | 64 | 5.3333 | yes |

**VERDICT: the per-step target is REFUTED.** At an attained step there is nothing left
to consume; the crude bound is the truth. No arithmetic refinement can improve `κ`
uniformly in `m`.

## 3. The repair, which is better posed than the original

The slack varies wildly along each chain (8.0, 2.7, 2.0, 3.2, 2.1, 1.9, 1.5, 2.4 at
n=16 p=97 w=2), and the attaining `m` differs per cell (4, 6, 8). Checked
programmatically across all 40 steps:

> **4 tight steps out of 40, and NEVER TWO CONSECUTIVE — in any cell.**

So:

> **Each link is attained; no chain attains two links in a row. The per-step bound cannot
> be improved. The telescoped bound can — and the target is not "sharpen κ" but "prove
> the tight steps cannot occur consecutively."**

That is a **rigidity** statement about consecutive extremality, not an estimate, which
moves it out of the class §5 excludes for bounding-a-max-via-a-sum. It is also the same
distinction R305 forced on route S — *attained globally; attained on what?* — arriving
independently on a different axis.

**Grade: MEASURED at 5 cells, one n-value pair (16, 32), w ∈ {2,3}. One ground size is
not a span (R294).** The non-consecutiveness is an observation, not a theorem, and I
have no mechanism for it. It could be an artefact of small `n`.

## 4. Two free observations from the same table

- **Λ_max turns over at m = n/2.** κ_true drops below 1 past the midpoint (0.75, 0.50,
  0.667 at m=9, n=16). This is the banked complement-duality fixed point appearing in an
  independent measurement.
- **The syndrome count saturates at exactly p^w** (37,249 = 193² at n=32 for all m ≥ 6;
  9,409 = 97² likewise). The counting-heuristic regime is visible as a plateau.

## 5. The moment curve — a naming, not a result

The removal map `ν(x) = (x, x², …, x^w)` is the **moment curve** (rational normal curve),
and `ν(μ_n)` is `n` points on it. The corpus already banks that this set `P` is a
**perfect Sidon set (B₂[1])** without naming the curve. So (R3) reads: *how many
m-element subsets of n points on the moment curve sum to a prescribed value.*

Its convex-geometric shadow is the **cyclic polytope**, and McMullen's Upper Bound
Theorem bounds face numbers of all polytopes by those of cyclic polytopes **via shelling,
with no averaging step** — the mechanism class §5 says is missing. **It nevertheless
dies:** UBT and Gale's evenness condition are statements about convex hulls and cyclic
order, and `F_p` has neither. Recorded so the next round can cite the kill instead of
rediscovering the appeal.

**Risk flagged against §2–3 as well:** §5 excludes Sidon/`B_h[g]` structure because
`B₂[1] ⇏ B_m[f(m)]` with a capped purchase. A *recursion in m* is not the same as
transferring the `B₂` property — but it is close enough that any round pursuing §3 must
run R296's separator against that row before building anything.

## 6. Standing

No claim is banked in the ledger from this note. BIT-GAIN 0.0000. The one thing I would
promote if it survives a wider span is the **non-consecutive-attainment observation**,
because it is the only statement here with the right shape for the binding axis.
