# Benchmark section (paper draft) — gains AND regressions of the covered strip δ*

*2026-07-23, orchestrator. Draft of the paper's benchmark section. Spine: the HONEST cost
column — "worse" is a relation to a baseline, and δ* is worse against one baseline and better
against another; there is no axis on which it dominates. Consolidates the judged numbers of
`methods_comparison_table.md` (T1–T8), `fri_deployment_benchmark.md`, `ethstark_absolute_bits.md`,
`fri_das_repricing.md`, `circle_covered_strip_transfer.md`, `descent_e2_dial_attempt.md`. Every
figure traces to a committed regenerating script. Tags per `RESEARCH_METHODOLOGY.md` §3.
Conditionality rail: all δ* soundness figures are list-size [THM] with the soundness conversion
gated on arithmetic self-averaging (no FRI-native shortcut — `descent_e2_dial_attempt.md`).*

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

| target λ | Johnson s | δ* s | queries saved | proof/verify saved | bits @ fixed s |
|---|---|---|---|---|---|
| 80 | 79 | **57** | −22 (28%) | ~28% | +26 |
| 100 | 104 | **74** | −30 (29%) | ~29% | +37 (realizes +21 at e=3) |
| 128 | 140 | **97** | −43 (31%) | ~31% | +52 |

Per-query 0.778 → 1.189 bits (δ*=0.561 vs δ_J=0.417). Proof and verify scale with `s`, so ~30%
fewer queries ⇒ ~30% smaller proof and ~30% faster verification. [MEASURED, CONDITIONAL]

## B.2 THE REGRESSION — δ* vs capacity (what production actually assumes)

**This is the column a wins-only benchmark hides.** δ* sits *inside* capacity, so against a
capacity-priced deployment δ* is a strict performance LOSS on every axis:

| axis | capacity (assumed) | δ* (ours) | δ* regression |
|---|---|---|---|
| bits / query (ρ=1/4) | 2.000 | 1.244 | **−38%** |
| queries at fixed λ | s | **~1.6–1.7·s** | **+60–70% more** |
| proof size | 1× | **~1.6×** | **+60% bigger** |
| verify time | 1× | **~1.6×** | **+60% slower** |
| soundness footing | conjectured (disproved at bdy) | list [THM] + self-averaging | **better (the only win)** |

> If the up-to-capacity conjecture is merely unproven-but-true, δ* is **pure cost** — more
> queries and bigger proofs for security already in hand. δ*'s case against capacity is entirely
> epistemic: it moves most of the bits onto a proved list bound, at a measured performance price.

## B.3 Universal costs of adopting δ* (regardless of baseline)

| cost | detail | tag |
|---|---|---|
| **loses the 31-bit prover ecosystem** | strip empty at BabyBear/KoalaBear/M31 (`γ*>γ_J` ∀ n≥2¹⁶); δ* forces ≳60-bit base → slower field mult, wider commitments, more memory — the throughput the industry migrated *to* 31-bit to get | [MEASURED] `fri_pricing_table.py` |
| **may need larger extension e** | query gain clipped by commit-phase ceiling; ethSTARK 100b/e=3 realizes +21 not +37 unless e raised → more hashing | [MEASURED] `ethstark_calibration.py` |
| **pure 2-power domain only** | mixed radix admits coset condensates the fold cannot kill | [THM] |
| **audit burden** | norm-rigidity + residue-degree + self-averaging vs one-line Johnson | [qualitative] |
| **conditional soundness** | adds the self-averaging dependency Johnson does not carry; no FRI-native shortcut (descent negative) — if it fails in-regime the δ* bits evaporate | [THM: no shortcut] `descent_e2_dial_attempt.md` |

**Escape hatches that keep δ* on a small field:** short codewords (DAS 2D-danksharding column,
n=2⁹: +15.5% radius on 31-bit, `fri_das_repricing.md`) and the M31 circle's 62-bit twisted
budget (`circle_covered_strip_transfer.md`, deployed x-line numbers transport-conditional). Both
are narrow and not the general-purpose STARK regime.

## B.4 What does NOT get worse (fairness column)

| unchanged | why |
|---|---|
| prover time at fixed field | set by n and the fold tower, not by δ; the prover-cost hit comes only if δ* forces a field change, which is a field choice not δ* |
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
  conditional win against Johnson-pricing — it buys ~30% off the *proved* number by spending the
  31-bit ecosystem and one sharply-perimetered open conjecture.

## B.7 Open items feeding this section
- Self-averaging (the conversion gate) — a live high-degree-sector workflow is attacking it
  (main `8de6cf3`/`333af16`/`5152d3b`); C1 relocated so the fixed-word Λ_max=Λ₀ is [THM] at
  prize-box scale (`f3041f4`), residual = the high-degree line sector.
- x-line↔RS transport audit — converts the circle strip from transport-conditional to a real
  Stwo number.
- lit_sweep25 prior-art on the degree-stratified theorem before any novelty claim.
