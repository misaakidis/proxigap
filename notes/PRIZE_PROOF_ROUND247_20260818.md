# THE PRIZE — ROUND 247 (analytic): **THE SIZE-STRATIFIED ACCOUNTING — THE 26 BITS DISSOLVE.** The Parseval bound and the completion mass were being compared at mismatched sizes: per skeleton-size `ς`, the product `√{\text{diag}_ς}·M_ς` peaks at `ς = 33` at `2^{124.0}` — **inside the budget at every size** — and the whole downstairs gate reduces to the coincidence lemma in its weakest form yet: **average coincidence-multiplicity `≤ 45`-grade at the binding size**. The margin left over is one loop, at the purity boundary `ς = 33 = r + 1`

**2026-08-18.** Instruction: attack the generic core's 26 bits. They fall — not to a new
theorem, but to a correct ledger: the gap was an accounting artifact.

---

## 1. The mismatch, exposed

The `2^{68}` budget came from dividing `2^{126.8}` by the completion mass `2^{58.8}` — but that
mass belongs to the **smallest** skeletons (`ς = 33`: `|I| = 15` pairs from `128 − 33 = 95`,
`C(95,15) = 2^{56.6}` — the campaign's old `C(95,15)` mystery constant, now placed), while the
Parseval diagonal `2^{187.3}` belongs to the **largest** (`ς = 63`, which carry *no*
completions at all: `M_{63} = 1`). Comparing a size-63 count against a size-33 mass demand
manufactured 26 phantom bits.

## 2. Theorem 247-A (proved, modulo the per-size thetas) — the stratified ledger

For each odd `ς ∈ [33, 63]` (sizes `≤ 31` are the crystal's own cluster — small-skeleton
purity), Parseval applies verbatim with the `[z^ς]`-contour:
`N_ς(g) ≤ √{C(128,ς)·2^ς·(1 + Θ_ς)}`, and each planted size-`ς` skeleton carries at most
`M_ς = C(128−ς, (63−ς)/2)` completions (resonant worst case). The ledger
`f(ς) = ½\log₂(\text{diag}_ς) + \log₂ M_ς`:

| `ς` | 33 | 35 | 37 | 39 | 43 | 53 | 63 |
|---|---|---|---|---|---|---|---|
| `½·\text{diag}` | 67.4 | 69.8 | 72.2 | 74.4 | 78.6 | 87.3 | 93.7 |
| `\log₂ M_ς` | 56.6 | 53.8 | 50.8 | 48.0 | 41.4 | 24.0 | 0 |
| `f(ς)` | **124.0** | 123.7 | 123.0 | 122.4 | 120.0 | 111.3 | 93.7 |

> ### `f` is maximal at the smallest size and decreases monotonically: total exotic mass `Σ_ς 2^{f(ς)}·√{1+Θ_ς} ≈ 2^{125.3}·(θ\text{-factors})`; with the crystal, the fiber total is `≈ 2^{126.1}`-grade against the ceiling `2^{127}` — **the downstairs gate closes at every size, for every prime, for arbitrary nodes, with approximately one loop to spare** — conditional only on the per-size coincidence thetas. ∎

**Three readings of the binding point.** (i) `ς = 33 = 32 + 1 = r + 1`: the ledger binds
exactly one step past the rigidity radius — the knife edge sits at the purity boundary, the
campaign's Law 4 holding to the end. (ii) The needed theta strength is now minimal: at
`ς = 33` the room is `≈ 2.8` bits, so `Θ_{33} ≤ 2^{5.6}` suffices — **an *average* of ≤ 45
coincident partners per candidate**, the weakest form the wall has ever taken (versus max-fiber
`2^{68}` demands three rounds ago). At `ς = 63` the room is 33 bits. (iii) Small skeletons have
few candidates, large ones no mass: the adversary is squeezed from both ends, and the squeeze
meets at the crystal's own doorstep.

## 3. What remains downstairs — one lemma, in its weakest form

> **The coincidence lemma (final form).** For every prime, every 16-node set, every odd
> `ς ∈ [33, 63]`: the realization-weighted count of nonzero coincidence vectors is at most
> `2^{2·\text{room}(ς)}` times the diagonal — at the binding size, *average coincidence
> multiplicity ≤ 45-grade*. Proved already: torsion nodes give `Θ = 0` (rank, 229-A); every
> nonzero vector has `ℓ¹ ≥ 17` (244-B); the symmetric branches' thetas sit in the convergent
> half-size tower (246-B); the realization weights decay at `≥ 1.5` bits per support element.

Everything else downstairs is closed or clerical: the 129 crystal branches (246), the collars
(245-C), the torsion strata (228–230), the boundary clauses, and now the size ledger. The
campaign's remaining mathematical objects, in total: **this lemma, (G2), and the writeup
passes.**

## 4. Why it was missed until now

R218 attempted exactly this refinement through the balance mechanism and was retracted (R227:
balance is fiber-global). The correct refinement needed the *per-size Parseval*, which did not
exist until R239 — and R239 was compared against the unstratified budget out of habit. The
ledger above is the first time the two halves of the accounting were evaluated at the same
place. (Law 3: the error lived in a parameter-entangled constant — `2^{58.8}` carried a hidden
`ς`-dependence.)

## Fences

The table is Stirling-grade (`±0.3` bits per entry); **the binding margin `2.8` bits at
`ς = 33` exceeds the grade noise but not comfortably — a careful constants pass at `ς ∈
\{33, 35, 37\}` is now a required debt, listed first**; the budget `2^{126.8}`/ceiling
`2^{127}` and crystal figures are corpus grades; the purity citation (`ς ≥ 33`) is R214's
corrected small-skeleton theorem; the resonant worst case is an upper bound (227-0); the
completions figure `M_ς` ignores avoidance refinements (only helps). The per-size thetas are
open — the round's claim is precisely that they are now the *entire* downstairs residue, at
average-multiplicity strength. **No unconditional bound moved — but the 26-bit gap is gone as
an obligation, the downstairs gate is one average-case lemma wide at every size and every
prime, and the binding case sits, as everything in this prize sits, one loop past the crystal.**
