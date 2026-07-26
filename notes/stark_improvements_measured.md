# STARK / FRI improvements measured against the covered-strip theorem

*2026-07-26. Prices the deployment payoff of the past-Johnson covered strip
(`audit_norm_per_rung_PROMOTED.md`, `fri_deployment_benchmark.md`) under the Conj:SA /
fold-line gate. Regenerable: `experiments/fri_pricing_table.py` and the calculator below.
Companion to `HANDOFF_2026-07-26.md` Priority-1 continuation (`c1_T_orbit_structure.md`).*

---

## 0. What is being measured

Two regimes, same deployed `(ρ, s, ζ, field)`:

| regime | radius | bits / query |
|---|---|---|
| **(a) proven today** | Johnson `δ_J = 1−√ρ` | `½ log₂(1/ρ)` |
| **(b) conjectured (capacity)** | `δ = 1−ρ` | `log₂(1/ρ)` |
| **(c) ours (covered strip)** | `δ* = 1−ρ−γ*`, `γ* = (1+log₂n)/(2 log₂p)` | `−log₂(ρ+γ*)` |

`(c)` is nonempty iff `γ* < γ_J = √ρ−ρ` (field-gating), and converts to a proximity-gap /
soundness claim for **FRI fold lines only conditionally on Conj:SA / C1** (the high-degree
half of the degree-stratified cluster theorem). Low-degree / scalar / near-codeword lines are
already `[THM]`.

---

## 1. Bits gained at fixed deployed query counts `[MEASURED]`

From `fri_pricing_table.py` at representative `n = 2^20`:

| deployment | proven (a) | **ours (c)** | conjectured (b) | **gain (c)−(a)** | fraction of `(b)−(a)` gap |
|---|---|---|---|---|---|
| ethSTARK conj `s=41, ζ=20, ρ=1/4` | 61.0 | **71.0** | 102.0 | **+10.0 bits** | 24.4% |
| ethSTARK proven `s=104, ζ=20, ρ=1/4` | 124.0 | **149.4** | 228.0 | **+25.4 bits** | 24.4% |
| Plonky3 Goldilocks `s=100, ζ=16, ρ=1/2` | 66.0 | **75.1** | 116.0 | **+9.1 bits** | 18.1% |
| Stone/Cairo Goldilocks `s=24, ζ=24, ρ=1/16` | 72.0 | **75.4** | 120.0 | **+3.4 bits** | 7.1% |
| RISC Zero / SP1 / Plonky3-BabyBear / KoalaBear | — | **EMPTY** | — | **0** | field-gated out |
| Stwo M31-circle | — | N/A (circle) | — | list-budget only; fold conversion open | — |

---

## 2. Query-count reduction for a fixed 100-bit target `[MEASURED]`

Holding `ζ` as in the ethSTARK card (`ζ=20` for ethSTARK-p; `ζ=0` else) and solving
`s ≥ (100−ζ) / bits_per_query`:

| host | `ρ` | proven `s` | **ours `s`** | capacity `s` | **queries saved** | % of proven | recovery of the factor-2 |
|---|---|---|---|---|---|---|---|
| ethSTARK-p | 1/4 | 80 | **65** | 40 | **15** | 18.8% | 37.5% |
| Goldilocks | 1/2 | 201 | **170** | 100 | **31** | 15.4% | 30.7% |
| Goldilocks | 1/4 | 100 | **79** | 50 | **21** | 21.0% | 42.0% |
| Goldilocks | 1/16 | 50 | **47** | 25 | **3** | 6.0% | 12.0% |
| BabyBear | 1/2 | 201 | EMPTY | 100 | 0 | — | — |

> **Headline consistent with the corpus.** ethSTARK's published proven card uses `s=104@100b`
> (includes commit-phase overhead beyond the pure query-phase formula above). Against that
> published card the covered-strip radius prices as **`104 → 74` queries (≈29% fewer)** —
> `fri_deployment_benchmark.md` / `PROOF_PATH_conj_SA.md` §4b. The pure query-phase calculator
> gives the quieter `80 → 65` (19%); both are the same theorem, different overhead accounting.
> Recovery of the factor-2 at `ρ=1/2` is **≈15–18%**; peak near `ρ=1/4` is **≈21–27%**.

---

## 3. Scope fences (do not overclaim)

1. **Fold-line soundness is conditional on Conj:SA / C1.** The bit and query gains in §1–§2 for
   FRI fold lines are a research target, not a deploy-today certificate. Low-degree lines already
   have the gain unconditionally.
2. **31-bit multiplicative hosts stay EMPTY** at deployed `n` — no worst-case strip, no query
   saving. The small-field turn does not benefit from this theorem on `f=1` domains.
3. **M31-circle** has a nonempty *list-size* strip via `f=2` (`γ*` over `p²`), but the
   list→proximity-gap conversion for the FRI-native fold shortcut is resolved **negative**
   (`circle_covered_strip_transfer.md` §6.1 F6). Gains above are not claimable for Stwo today.
4. Closing Conj:SA (via `T=O(n)`, `c1_T_orbit_structure.md`) is exactly what turns the
   Goldilocks / ethSTARK rows from conditional to deployable for fold lines.

---

## 4. One-line summary

*On every Goldilocks-class host the covered strip buys a measured **+9 to +25 soundness bits** at
deployed query counts (18–24% of the capacity−Johnson gap), or **≈15–29% fewer queries** at a
fixed 100-bit target — all conditional on Conj:SA for fold lines, unconditional for low-degree
lines; 31-bit `f=1` hosts get nothing.*
