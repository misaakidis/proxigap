# Benchmark section (paper draft) — gains AND regressions of the covered strip δ*

*2026-07-23, orchestrator. Draft of the paper's benchmark section. Spine: the HONEST cost
column — "worse" is a relation to a baseline, and δ* is worse against one baseline and better
against another; there is no axis on which it dominates. Consolidates the judged numbers of
`methods_comparison_table.md` (T1–T8), `fri_deployment_benchmark.md`, `ethstark_absolute_bits.md`,
`fri_das_repricing.md`, `circle_covered_strip_transfer.md`, `descent_e2_dial_attempt.md`. Every
figure traces to a committed regenerating script. Tags per `RESEARCH_METHODOLOGY.md` §3.
Conditionality rail: all δ* soundness figures are list-size [THM] with the soundness conversion
gated on arithmetic self-averaging (no FRI-native shortcut — `descent_e2_dial_attempt.md`).*

> **⚠ CORRECTION 2026-07-23 (post-judge, `judge_benchmark_section.md`).** The first draft's
> numbers reproduced exactly but were quoted **self-flatteringly in both directions** — the honest
> cost was stated at δ*'s mildest cell (F3) and the Johnson gain at δ*'s most generous baseline
> (F2). Fixed below: cost ranges now shown in full, the ~30% gain anchored to a named baseline, two
> omitted costs added (recursion/IVC amplification F1; fixed commit-phase mass F4), and the epistemic
> claim narrowed from "mostly proved" to "a safer conjecture" (F6). A benchmark's honesty column
> quoting its subject's best case is the same failure as a wins-only benchmark — recorded, not hidden.

---

## B.0 The four baselines (a benchmark needs a "vs what")

| radius | δ | bits / query | status |
|---|---|---|---|
| unique decoding | (1−ρ)/2 | ½·log₂(1/ρ) minus | **proved**, below Johnson (SP1 Hypercube) |
| **Johnson** | 1−√ρ | ½·log₂(1/ρ) | **proved** unconditionally (BCIKS) |
| **δ\* (ours)** | 1−ρ−γ* | −log₂(ρ+γ*) | **list-size [THM]**; soundness gated on self-averaging |
| **capacity** | 1−ρ | log₂(1/ρ) | **conjectured**, disproved at boundary |

`γ* = (1+log₂n)/(2·log₂p)`; strip non-empty iff `γ* < γ_J = √ρ−ρ`.

## B.1 The gain — δ* vs Johnson (the conservative proved baseline)

This is the comparison where δ* WINS. ethSTARK own-units (`ethstark_calibration.py`, gate:
eq. 10 reproduces published s to <0.15 bit):

| target λ | Johnson s | δ* s | queries saved | query-phase proof/verify saved | bits @ fixed s |
|---|---|---|---|---|---|
| 80 | 79 | **57** | −22 (28%) | ~28% | +26 |
| 100 | 104 | **74** | −30 (29%) | ~29% | +37 (realizes +21 at e=3) |
| 128 | 140 | **97** | −43 (31%) | ~31% | +52 |

Per-query 0.778 → 1.189 bits (δ*=0.561 vs δ_J=0.417). **Which Johnson baseline (F2):** these
28–31% are measured against ethSTARK's own `√ρ(1+1/2m)` Johnson (m=3, 0.778 b/q — its actual proven
mode), so "~30% off the *proved* number" is honest *in ethSTARK's units*. Against the **clean**
`½·log₂(1/ρ)` = 1.000 b/q Johnson of B.0, the saving is **~16–20%** and the factor-2 recovery
**~24%**; keep both anchored. **What scales (F4):** proof and verify scale with `s` only in the
**query phase**; the fixed commit-phase / DEEP / final-poly terms do not, so the whole-proof effect
is smaller and can saturate against the commit ceiling (ethSTARK 100b/e=3 realizes +21, not +37).
[MEASURED, CONDITIONAL]

## B.2 THE REGRESSION — δ* vs capacity (what production actually assumes)

**This is the column a wins-only benchmark hides.** δ* sits *inside* capacity, so against a
capacity-priced deployment δ* is a strict performance LOSS on every axis. **The −38% below is the
MILDEST cell in the whole box** (best rate ρ=1/4, smallest n=2²⁰); the regression is worse
everywhere else — full range in the recomputation table:

| axis | capacity (assumed) | δ* (ours) | δ* regression |
|---|---|---|---|
| bits / query (ρ=1/4, n=2²⁰) | 2.000 | 1.244 | **−38% (mildest)** |
| bits / query (range over ρ, n) | — | — | **−38% to −52%** |
| queries at fixed λ | s | **1.6–2.1·s** | **+61% to +110% more** |
| query-phase proof size | 1× | **1.6–2.1×** | **+61% to +110% bigger** |
| query-phase verify time | 1× | **1.6–2.1×** | **+61% to +110% slower** |
| soundness footing | conjectured (disproved at bdy) | list [THM] + self-averaging | **better (the only win)** |

At the widely-deployed ρ=1/2 the regression is −43% to −50%; at ethSTARK's actual n=2²², ρ=1/4 it is
−40.5% (query multiplier 1.68), not the −38% headline. Recomputation table (61-bit, regression vs
capacity): ρ=1/2 → −43/−46/−50% at n=2²⁰/²²/²⁴; ρ=1/4 → −38/−40/−43%; ρ=1/16 → −48/−50/−52% (empty
past n=2²⁰).

> If the up-to-capacity conjecture is merely unproven-but-true, δ* is **pure cost** — more
> queries and bigger proofs for security already in hand. δ*'s case against capacity is entirely
> epistemic (F6): it does **not** move the bits onto a proved bound — for the deployment-relevant
> fold line *all* soundness bits still ride self-averaging (the list *size* is [THM], the soundness
> conversion is not; FRI-native shortcut resolved-NEGATIVE). What it buys is a **safer conjecture**:
> it trades the up-to-capacity conjecture (disproved at its boundary, must carry a Θ(1/log n) margin)
> for the narrower self-averaging conjecture (not disproved, empirically holds) — at a measured
> performance price.

## B.3 Universal costs of adopting δ* (regardless of baseline)

| cost | detail | tag |
|---|---|---|
| **loses the 31-bit prover ecosystem** | strip empty at BabyBear/KoalaBear/M31 (`γ*>γ_J` ∀ n≥2¹⁶); δ* forces ≳60-bit base → slower field mult, wider commitments, more memory — the throughput the industry migrated *to* 31-bit to get | [MEASURED] `fri_pricing_table.py` |
| **recursion / IVC amplification** | the +61–110% verifier cost of B.2 is paid AGAIN as prover cost in the enclosing layer whenever the FRI verifier is arithmetized and proved — and IVC is the native mode of the 31-bit systems B.6 discusses | [DERIV from B.2] |
| **may need larger extension e** (fixed-s view only) | in the *bits-at-fixed-s* view, query gain clipped by commit-phase ceiling; ethSTARK 100b/e=3 realizes +21 not +37 unless e raised → more hashing. **Absent in the queries-saved-at-fixed-λ deployment view** (each target sits below the ceiling) | [MEASURED] `ethstark_calibration.py` |
| **pure 2-power domain only** | mixed radix admits coset condensates the fold cannot kill | [THM] |
| **audit burden** | norm-rigidity + residue-degree + self-averaging vs one-line Johnson | [qualitative] |
| **conditional soundness** | adds the self-averaging dependency Johnson does not carry; no FRI-native shortcut (descent negative) — if it fails in-regime the δ* bits evaporate | [THM: no shortcut] `descent_e2_dial_attempt.md` |

**Escape hatches that keep δ* on a small field:** short codewords (DAS 2D-danksharding column,
n=2⁹: +15.5% radius on 31-bit, `fri_das_repricing.md`) and the M31 circle's 62-bit twisted
budget (`circle_covered_strip_transfer.md`). The DAS hatch is **narrow** — it touches only
short-codeword DAS, not general-purpose STARK proving (trace domains n≥2¹⁶). The circle hatch is
**not narrow**: Circle-STARK over M31 is a flagship general-purpose deployed prover (Stwo), so it
*would* recover the 31-bit ecosystem — **but** the deployed x-line circle-strip transfer is
transport-conditional/unaudited (the abstract-circle 62-bit budget is [THM-grade list size]; the
deployed-code numbers are not yet claimable). So the honest cost is "loses the 31-bit ecosystem
*unless the circle transport audit succeeds*."

## B.4 What does NOT get worse (fairness column)

| unchanged | why |
|---|---|
| prover time at fixed field (single-shot only) | set by n and the fold tower, not by δ; the prover-cost hit comes only if δ* forces a field change. **Caveat (F1):** in recursive/IVC settings the +61–110% verifier work of B.2 becomes prover work in the enclosing layer — see the recursion row in B.3 |
| transparency | no trusted setup added |
| per-query verifier logic | same fold-consistency check |
| the list-size bound itself | Λ_max=Λ₀ is unconditional [THM] in the strip — the one figure with no asterisk |

## B.5 Compressor side (Diamantane) — for completeness (`methods_comparison_table.md` T2–T4)

Diamantane is not a competitive compressor and the benchmark says so plainly: 4–16× over the
entropy `log₂C(n,w)`, beaten by a 1970s Golomb–Rice code (~1% off entropy) on size and ~100–1900×
on decode time. It wins only where structure-awareness or syndrome-linearity is the point (3.2–24.7×
over structure-blind sparse coders on condensate workloads; loses ~6–18× to general-purpose
compressors on the same input). Its non-classical distinction is the prover identity, not
compression. [MEASURED]

## B.6 Net verdict — when δ* is worth it

- **Worth it** for a prover who wants *proved* soundness and is already off 31-bit fields
  (ethSTARK proven mode, Goldilocks/Miden/Polygon FRI): ~30% smaller proof than Johnson at equal
  proved-grade security, once self-averaging is discharged.
- **Not worth it** for a capacity-priced 31-bit system (RISC Zero, SP1, Plonky3-small, Stwo):
  the strip is empty, and even where nonempty δ* would be a performance regression against the
  capacity number they already assume.
- **The honest one-liner for the abstract:** δ* is a regression against capacity-pricing and a
  conditional win against Johnson-pricing — it buys ~30% off ethSTARK's *own proven-mode* number
  (~16–24% against a clean Johnson baseline) by spending the 31-bit ecosystem and trading a
  disproved-at-boundary conjecture for a narrower, still-standing one.

## B.7 Open items feeding this section
- Self-averaging (the conversion gate) — a live high-degree-sector workflow is attacking it
  (main `8de6cf3`/`333af16`/`5152d3b`); C1 relocated so the fixed-word Λ_max=Λ₀ is [THM] at
  prize-box scale (`f3041f4`), residual = the high-degree line sector.
- x-line↔RS transport audit — converts the circle strip from transport-conditional to a real
  Stwo number.
- lit_sweep25 prior-art on the degree-stratified theorem before any novelty claim.
