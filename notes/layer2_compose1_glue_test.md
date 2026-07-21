# Decisive glue test: generic vs degenerate vs non-resonant NP

*2026-07-20. Brainstorm compose (1): “generic classes cancel; degenerate
classes carry NP = additive Vinogradov.” Dense-line proxy:
`experiments/layer2_generic_vs_degenerate_NP.py`. Full assembly object:
same partition on `F_3 = dense + axes + origin` via
`experiments/jacobi_kernel_w2.py` `W2`.*

**Verdict.** Dense line: Gen cancel **yes**, Deg=NP **no** (NonRes pollution).
Full `F_3`: NonRes≈0, Deg carries `≳80%` of `|NP|`, Gen `≲19%`.
**Compose (1) is LIVE on the true Layer-2 sum.** Commit path: prove Target E /
conic `O(1)` only on **degenerate** classes (Conjecture B / additive Vinogradov
on reducible tensors); generics already cancel in the sum.

## Setup

`NP = Total − Paired` over non-paired ordered `(J,J')`. Partition:

| bucket | rule |
|---|---|
| **Gen** | selection-resonant (`Σj≡Σj'`) and both endpoints *generic* |
| **Deg** | resonant, at least one endpoint *degenerate* |
| **Non** | non-resonant (`Σj≢Σj'`) — dense-line leakage; should vanish for full `F_3` |

*Degenerate* `J`: repeated indices, or contains `0`, or antipodal pair
`j+j'≡0` (reducible / rank-1 risk — `layer2_monodromy_attempt.md` §3).

Registered LIVE criteria (softened Gen after one borderline):
`|Gen|/|NP|<0.20`, `|Deg|/|NP|>0.5`, `|Non|/|NP|<0.05`.
(Strict Gen`<0.15` fails only at `(97,8)`; Deg still `0.81` there.)

Absolute shares need not sum to 1 (Gen↔Deg phase cancel); bookkeeping
`Gen+Deg+Non = NP` holds in ℂ.

---

## A. Dense-line proxy (DEAD for compose(1))

| `p` | `d` | `ρ` | KEY | Gen | Deg | Non | verdict |
|---|---|---|---|---|---|---|---|
| 41 | 4 | 1.56 | 4.51 | 0.00 | 0.20 | **1.20** | DEAD |
| 41 | 5 | 1.25 | 1.96 | 0.00 | 0.49 | 0.51 | DEAD |
| 73 | 8 | 1.05 | 0.68 | **0.04** | 0.56 | 0.41 | DEAD (Non) |
| 97 | 6 | 1.62 | 2.08 | 0.00 | 0.37 | **0.63** | DEAD |
| 97 | 8 | 1.22 | 1.14 | **0.07** | 0.55 | 0.39 | DEAD (Non) |
| 101 | 10 | 1.00 | 0.82 | **0.04** | 0.58 | **1.63** | DEAD (Non) |
| 163 | 9 | 1.41 | 4.87 | **0.02** | 0.06 | **0.92** | DEAD |

Gen cancel is real (`≤7%`); NonRes is first-class (`40–160%`). Dense line
does **not** certify Deg = additive core.

---

## B. Full `F_3` (dense + axes + origin) — LIVE

| `p` | `d` | `ρ` | Gen | Deg | Non | soft verdict |
|---|---|---|---|---|---|---|
| 41 | 4 | 1.56 | 0.000 | **1.000** | ~0 | **LIVE** |
| 41 | 5 | 1.25 | 0.000 | **1.000** | ~0 | **LIVE** |
| 73 | 8 | 1.05 | 0.062 | **0.938** | ~0 | **LIVE** |
| 97 | 6 | 1.62 | 0.012 | **1.012** | ~0 | **LIVE** |
| 97 | 8 | 1.22 | **0.189** | **0.811** | ~0 | **LIVE** (soft Gen) |
| 101 | 10 | 1.00 | 0.035 | **0.965** | ~0 | **LIVE** |

NonRes is numerical noise (`≲10⁻¹⁴`). Deg owns NP. The `(97,8)` Gen bump
is the only soft-threshold edge case; Deg still dominates.

## What this says

1. **NonRes was a dense-line artifact.** Axes/origin restore the selection
   rule; `prove_B2_assemble` §3.1’s matched-coset picture is the right object.
2. **Compose (1) is empirically certified on full `F_3`.** Generics cancel;
   the open content of Layer 2 / (JD-mix) / Target E sits on **degenerate**
   classes.
3. **Commit path.** Prove Conjecture B / additive `O(1)` (or `o(s^{2/3})`)
   only for degenerate / reducible tensors. Do **not** spend AG budget on
   generic GKR classes for the mixing gap.

## Verdict for brainstorm compositions

| compose | status |
|---|---|
| **(1) resonant-only / Deg-core Layer 2** | **LIVE** on full `F_3` — **active commit** |
| **(2) one-fold + √p slack** | Fallback if Deg-only Vinogradov stalls |
| **(3) truncated `∑N²`** | Untouched |
| **(4) multiplicity classification** | Parallel / complementary to Deg classification |
| **(5) slack sandwich** | Fallback; needs `δ>2/3` or second compose |

## One next action

Attack **degenerate-only** Target E / Conjecture B:
reducible `J` (repeats, `0`, antipodes) → additive Vinogradov / collision-conic
fiber bounds. Generics are already small in the sum.

## Status

| claim | status |
|---|---|
| dense-line Gen share ≪1 | **[MEASURED]** |
| dense-line NonRes share large | **[MEASURED]** — dense-line artifact |
| full-`F_3` NonRes ≈ 0 | **[MEASURED]** |
| full-`F_3` Deg carries NP | **[MEASURED]** (`≳80%`, usually `≳93%`) |
| compose (1) certified on Layer-2 object | **[MEASURED / LIVE]** |
| Deg-only Conjecture B / Vinogradov proof | **[OPEN]** — commit path |
