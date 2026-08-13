# THE FREE-ENERGY FUNCTIONAL FOR DEFECTS — defined, reduced, located, measured, corrected
**2026-08-13.** Attacks the object named in `DELTA_AS_TENSION` §2: a free energy for defects —
arithmetic cost against combinatorial multiplicity, scale by scale. Code
`experiments/free_energy_defects_20260813.py`, data `notes/data_free_energy_defects.txt`.
Outcome: the functional exists and is *accurate to 0.1–9% in aggregate* at census scale; the
prize's bound side reduces to two per-scale annealed lemmas (Theorem F, conditional); the barrier
landscape has **no small critical nucleus**; and the measurement itself forced one **proved
correction** to the functional (fold-crystallinity credit), turning the apparent 96× and 162×
"excesses" into bookkeeping. HANDOFF untouched per instruction.

---

## 1. The functional

A defect is the first asymmetric level of a solution. By the symmetric recursion, solutions with
first asymmetry at scale `ℓ` correspond bijectively to asymmetric solutions of the
`(m, h') = (n/2^ℓ, ⌊h/2^ℓ⌋)` instance. Split such a solution into its imbalance `S` (`σ`
antipodal classes carrying one lamp each, with a sign) and its symmetric rest (each remaining
class absent or full). Theorem T routes the demands: the `⌈h'/2⌉` odd demands fall on `S` alone;
the even demands descend onto the fold. The **free energy of the defect class** `(ℓ, σ)`:

> `F(ℓ, σ) = [log₂C(m/2, σ) + σ]` (imbalance entropy) `+ [m/2 − σ]` (completion entropy)
> `− h'·log₂p` (annealed arithmetic cost), with the **energy floor** `F = −∞` for
> `0 < 2σ < p^{4⌈h'/2⌉/m}` (the mass gap — impossibility, not improbability).

The sandwich's open half is exactly: `max_{ℓ, σ>0} F(ℓ,σ) ≤ budget`.

## 2. Theorem F — the conditional reduction

> **If** at every scale `(D1)` the number of imbalances `S` with `σ` classes satisfying the odd
> demands is at most `poly × C(m/2,σ)2^σ p^{−⌈h'/2⌉}` (plus the `σ = 0` atom), **and** `(D2)`
> the number of symmetric completions per `S` is at most `poly × 2^{m/2−σ} p^{−⌊h'/2⌋}`, **then**
> `N(n,h) ≤ crystal(n,h) + poly·log n · 2^n/p^h` — the sandwich upper with polynomial loss,
> hence the bound side at `δ* = min(rung, r_E-with-budget)`.

*Proof:* recursion (each solution has a unique first asymmetric scale, or is crystal) + the
`(S, Sym)` parametrization (exact: it re-partitions all subsets) + D1×D2 per cell + union over
the `≤ m/2` values of `σ` and `≤ log₂h` scales. ∎

The whole difficulty is D1/D2 — no arithmetic moved, but the reduction is not empty: it
quantifies the affordable slack (mid-strip the margins are *millions of bits*: `F ≈ −4.4·10^6`
at the top scale against a budget of 127), it localizes where D1/D2's content lives (§3), and its
special cases are the program's verified measurements (D1 at `σ = m/2` is the flat-weight cell,
verified to 443 bits below square-root; D2's inhomogeneous form is the ball+one measurement,
verified with deficit).

## 3. The landscape: no small critical nucleus

Computed at prize scale (`ρ = 1/2`, three `δ`): past the floor, `F` **rises monotonically in
`σ`** — entropy beats the fixed cost — so the barrier's maximum sits at **bulk asymmetry**
(`σ ≈ ⅔·m/2`), and `F` scales as `1/2^ℓ`, so the **top scale dominates**. The physics
consequence: there is no small critical nucleus of disorder. Small defects are annihilated by the
energy floor (at `δ_B′` the floor at the top scale is `σ ≥ 130 430`; scales `ℓ ≥ 5` are entirely
forbidden — Theorem D seen from inside the functional); large defects carry all the entropy. **The
glass question is genuinely about bulk amorphous states** — and the flat-weight cell attacked in
earlier rounds is precisely the functional's dominant cell, retroactively justifying that choice.

| mid-strip (`δ = 0.47952`) | scale 0 | 2 | 5 | 8 | 11 | 14 |
|---|---|---|---|---|---|---|
| floor `σ_min` | 698 | 697 | 704 | 704 | all forbidden | all forbidden |
| max `F` (bits) | `−4.4·10^6` | `−1.1·10^6` | `−1.4·10^5` | `−1.7·10^4` | — | — |

## 4. Measured at census scale — and the correction the data forced

Full MITM censuses at `n = 32`, resolved by defect class `(ℓ, σ)`:

- `(p,h) = (97,1)`: 44.2 million defects across 14 cells — aggregate measured/model
  **1.001**, per-cell 0.89–1.39.
- `(12289,1)`: aggregate **1.091**, per-cell 0.72–1.60.
- `(97,2)`: aggregate **1.008** over 16 cells — *except* `σ = 14` (3.4×) and `σ = 16` (96×).
- `(12289,2)`: one populated cell, `σ = 12`, at 162× — the known quantized-excess family.

The bulk supports D1/D2 strongly. The edges looked like trouble — until the mechanism turned out
to be a **proved under-credit in the functional**, not an excess in the population:

> **Fold-crystallinity credit [PROVED, verified 672/672/672].** For a transversal (`σ = m/2`,
> one lamp per antipodal pair) every *even* power sum is sign-independent — each lamp
> contributes the square of its class regardless of which of the pair was chosen — so every even
> moment equals half the corresponding moment of the full ring, which is zero. **All even
> demands are free.** Verified: at `(n,p) = (32,97)`, all 672 transversals with vanishing first
> moment also vanish at the second and fourth, exactly. More generally, a high-`σ` defect's fold
> is *nearly full, hence nearly crystal*, and the deeper demands are partially forced: the
> functional must charge each level's demands **against the defect's own fold structure**, not
> at the flat annealed rate.

With that credit, the `σ = 16` "excess" is exactly annealed (`672` vs `675.6` predicted by the
odd-demand-only cost — the very number the `h = 1` row already showed), and the `σ = 14` and
`σ = 12` cells are consistent with partially-forced even demands. The corrected functional
charges `min(full annealed cost, cost given the fold's forced part)`; since the odd half of the
demands is never forced (they see the signs), the correction weakens costs by at most a factor
two in the exponent, and the conditional closure margins (millions of bits) absorb it with room.

**Registered honestly:** the small-`σ` edge (`σ = 3` cells at 1.38–1.54×) remains a genuine mild
excess — the GV-triangle-type structured families — bounded and known, but not yet built into
the functional as a credit.

## 5. Where this leaves the attack

1. **The free energy exists and works.** One formula, verified in bulk to ~1% where exact
   censuses exist, with its two failure modes identified and one of them *proved into* the
   functional this round.
2. **The prize's bound side = Theorem F + (D1, D2).** Both lemmas are measured far beyond their
   needed strength in every reachable regime; both are precisely the transversality statement in
   its two cleanest forms — signed subset-sums (D1) and sourced symmetric completion (D2).
3. **The barrier's shape says where to fight:** bulk `σ`, top scale. The flat-weight program was
   the right cell; its `D = ±(p−1)` exact identity and the Mahler zero-rate mechanism are the
   current best handles on D1 at the dominant cell.
4. **The corrected functional is recursive in the right way:** a defect's cost is computed
   against its own fold's crystallinity — the functional itself has the tower's self-similar
   structure, energy spliced with forced structure level by level. That is the "free energy
   spliced at the front" of the physical picture, now as a formula rather than a metaphor.

**Fences.** Theorem F is proved as stated (given D1/D2 with any polynomial factors; the proof is
assembly of banked pieces). D1/D2 themselves remain open — they *are* the strip, and nothing
here proves them; the measured support is at `n = 32` (exact, tens of millions of solutions) and
the flat-weight/ball measurements at larger `n`. The fold-crystallinity credit is proved for
`σ = m/2` and verified; for intermediate `σ` "partially forced" is a mechanism consistent with
the data, not yet a formula. The prize-scale landscape (§3) is the annealed functional with the
proven floor — conditional structure, not a bound. The strip remains open. HANDOFF untouched.
