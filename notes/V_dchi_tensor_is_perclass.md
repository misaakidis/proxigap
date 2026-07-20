# The D_χ engine on cross-J tensor pairs is per-class (Layer 1) — it does NOT reach Layer 2

*2026-07-20. Attempting the route suggested by `fold_structure_ramifications.md` §4: run A0(5)'s
`D_χ` distinctness engine on the cross-`J` tensor pairs to shrink the open core. **Honest outcome:
it does not shrink the core. The `D_χ` engine bounds an INDIVIDUAL correlation `⟨C3_J,C3_{J'}⟩`
(per-class); even at full Deligne weight (the best case) it gives each non-paired class at the
`√(p−1)`-below-Cauchy–Schwarz scale, but SUMMING the `~d^5` classes by the triangle inequality gives
the triangle bound (Layer 1), NOT the Layer-2 target `d^4` — the `d^5→d^4` gap is cancellation IN
THE SUM (a large sieve / second moment) that no per-class bound can supply. So the engine reaches
Layer 1 / triangle, and Layer 2 stays open. My "shrinks the core" framing was over-optimistic —
corrected.***

## The level accounting (why per-class ≠ Layer 2)

Following A0(5), for the tensor `D_χ(J,J') = g(\overline χ)·B_3` with `B_3` a `2κ`-dim character sum.
Best case (`B_3` full Deligne weight, i.e. non-degenerate):

| level | bound | note |
|---|---|---|
| per-class | each `\|⟨C3_J,C3_{J'}⟩\| ~ p^6(p−1)^{5/2}` | the non-degenerate / Weil scale, `√(p−1)` below C–S |
| **triangle** (sum of `~d^5` classes) | `\|Σ\| ≤ d^5·p^6(p−1)^{5/2}` | **= Layer 1** |
| **Layer 2 target** | `\|Σ_{non-paired}F_κ\| ≤ d^4·p^{7/2}` | **one factor of `d` below the triangle** |

The `D_χ` engine — like A0(5) — controls one correlation at a time. Summing the per-class bounds is
the triangle (`d^5`). Layer 2's `d^5→d^4` saving is **cancellation among the classes**, i.e. the
large sieve / second moment `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|²` — a strictly different object that no
per-class bound reaches. This is the *same* per-class-vs-summed distinction the whole session keeps
hitting (`layer2_monodromy_attempt.md`, `targetE_central_moment_reduction.md`), now confirmed for
this specific route.

## What it DOES add (modest, Layer-1-level)

The generic cross-`J` distinctness (`𝓖_J ≇ 𝓖_{J'}`, `J≠J'` distinct-index) is already banked (factor
distinctness A0(5) + GKR, since external tensor of distinct irreducibles). The `D_χ` engine's only
new reach is the **degenerate classes** (repeated indices, `𝓖_J` reducible, `𝓕_j⊗𝓕_j⊃𝟙⊕Sym²`),
where factor-distinctness doesn't directly apply — a `D_χ`-collapse could bound those per-class too,
**completing Layer 1 to all classes.** But that is Layer-1-level and does not touch the Layer-2
core (the summed cancellation).

## Honest correction

`fold_structure_ramifications.md`'s "run A0(5)'s `D_χ` engine on cross-`J` pairs to shrink the core"
is **downgraded**: the engine is per-class, gives Layer 1 / the triangle, and **cannot** shrink the
Layer-2 core, which is a summed / large-sieve statement. The genuinely-open obstruction is exactly
the second moment `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|²` (the frame potential) being near-diagonal — a
higher-order object that neither the `D_χ` engine nor any per-class tool addresses. No banked or
external tool reaches it (confirmed across the session).

## Status

| item | status |
|---|---|
| generic cross-`J` distinctness `𝓖_J≇𝓖_{J'}` | **[banked]** — factor distinctness + GKR |
| degenerate cross-`J` per-class bound via `D_χ` collapse | **[REACHABLE]** — completes Layer 1 |
| `D_χ` engine reaches Layer 2 (summed `d^5→d^4`) | **[NO]** — per-class → triangle; needs the large sieve |
| Layer 2 `=` second moment `Σ\|⟨C3_J,C3_{J'}⟩\|²` near-diagonal | **[OPEN]** — the core, unshrunk |
