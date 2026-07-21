# Gas excess-class ratio census — classification LIVE/DEAD

*2026-07-20. Decisive probe for the surviving Target-E attack path: classify
excess symmetry classes by a formula on gas ratios `(α₀,α₁)`. Experiment:
`experiments/targetE_gas_ratio_census.py` (vacuity harness). **Verdict: DEAD.***

## Object

Excess symmetry classes of `R_3` on `μ_n` (non-diagonal multiset pairs with
matching `(p₁,p₂)`), under `μ_n`-scaling + `S₃×S₃` + swap. Split:

| stratum | definition | fold behaviour |
|---|---|---|
| **antipodal** | `B = −A` as index multisets (`e₁=0`, `p₄` matches) | folds to the **diagonal** at `n/2` — ConverseBase shape |
| **gas** | the rest (`p₄` fails) | does **not** fold to `R_3`-excess at `n/2` (arity growth) |

For a representative `(A,B)`, form the signed sum
`α = Σ_{a∈A} ζ^a − Σ_{b∈B} ζ^b` (`= 0` in `𝔽_p` by excess) and the
ConverseBase split `α = α₀ + ζ·α₁` (`η = ζ²`). Exact identity
(`notes/targetE_relative_norm_exact.md`):

> excess with `α₁ ≠ 0`  ⟺  `α₀/α₁ ≡ −ζ` in `𝔽_p`.

Classification is LIVE only if gas `(α₀,α₁)` (or `e₃(A)/e₃(B)`) sit in a **thin
structured set**. Random-looking in `𝔽_p` / `μ_n` ⇒ DEAD.

## Measured table

Cases near the critical line `n ≈ √p`, including prior points and `n=256`:

| `n` | `p` | classes | ant | gas | `α₀/α₁=−ζ` | gas `α₀∈μ_n` | gas `α₀=±η^k` | gas `e₃`-dlog/`n` |
|---|---|---|---|---|---|---|---|---|
| 16 | 257 | 1 | 1 | 0 | ✓ | — | — | — |
| 32 | 1217 | 2 | 0 | 2 | ✓ | 0/2 | 0/2 | 0.50, 0.62 |
| 32 | 929 | 0 | 0 | 0 | — | — | — | — |
| 64 | 4481 | 1 | 0 | 1 | ✓ | 0/1 | 0/1 | 0.41 |
| 64 | 4673 | 1 | 0 | 1 | ✓ | 0/1 | 0/1 | 0.56 |
| 128 | 16001 | 3 | 1 | 2 | ✓ | 0/2 | 0/2 | 0.92, 0.58 |
| 128 | 15233 | 6 | 1 | 5 | ✓ | 0/5 | 0/5 | 0.77, 0.64, 0.86, 0.08, 0.72 |
| 256 | 64513 | 4 | 0 | 4 | ✓ | 0/4 | 0/4 | 0.44, 0.13, 0.74, 0.76 |
| 256 | 67073 | 3 | 0 | 3 | ✓ | 0/3 | 0/3 | 0.85, 0.99, 0.09 |

**Aggregate over 18 gas classes:** `α₀∈μ_n` = `0/18`, `α₁∈μ_n` = `0/18`,
`α₀=±η^k` = `0/18`, `α₁=±η^k` = `0/18`. Relative-norm identity: **0 failures**.

Antipodal calibration: `n=16` class has `α₀∈μ_n` and `α₀=±η^k`; at `n=128`
antipodal classes have `e₃`-dlog `= n/2` (i.e. `e₃(A)/e₃(B) = −1`). Gas never
shows that.

Vacuity: `n=16` (antipodal-only) and `n=32,p=929` (empty excess) are tagged
vacuous for the *gas*-structure claim; 7 informative gas rows remain.

## Structural tests tried

| test | result | reading |
|---|---|---|
| `α₀/α₁ ≡ −ζ` | always, all excess | identity — not a gas filter |
| `α₀,α₁ ∈ μ_n` | 0/18 gas | null rate `n/(p−1) ≈ 0.004–0.03`; no enrichment |
| `α₀,α₁ = ±η^k` | 0/18 gas | not monomials / units in `ℤ[η]` |
| order of `α₀` in `𝔽_p^×` | divisors of `p−1`, often `p−1` itself; mean `ord/(p−1) ≈ 0.5` | consistent with random `𝔽_p^×` |
| `e₃(A)/e₃(B)` dlog in `ℤ/n` | scattered; quartile bins `{0:3,1:2,2:7,3:6}` vs uniform `4.5` | no clustering (antipodal pins `n/2`; gas does not) |
| combinatorial `A↔B` (neg / inv / shift / reflection) | none on gas; always `A∩B=∅` | no hidden pairing |
| short-word collapse of `α₀` beyond defining support | see below | **vacuous at this density** |

**Short-word collapse (honest).** Defining supports of `(α₀,α₁)` are already
sparse (`(|s₀|,|s₁|) ∈ {(2,4),(4,2),(3,3)}`) — forced by six signed terms.
Asking whether a weight-`k≥3` value equals a shorter `±η`-word: at `n≈√p` a
random weight-4 signed `η`-sum collapses to weight `≤3` with rate `≈98%`
(pigeonhole: `#` of weight-3 forms `≫ p`). Observed collapses are almost all
`4→3`. The three gas classes with balanced support `(3,3)` showed **no**
collapse either side. So “short word” is not a thin structured set here — it is
the ambient covering.

Sparse cyclotomic support is real but **automatic** from the 6-term signed sum;
it does not yield a formula that enumerates which pairs collide.

## Verdict: **DEAD**

Gas `(α₀,α₁)` do **not** lie in a thin structured subset of `𝔽_p` / `μ_n`
beyond what the relative-norm identity and the 6-term construction force.
The classification route that would write “excess classes = antipodal family +
gas family with ratio in `S`” has no candidate `S` in the census.

What survives from the excess-class programme:

- antipodal classes remain classifiable (ConverseBase);
- `#classes ~ n^{0.6}` is still true and still leaves margin under `O(n)`;
- but the **growth is gas**, and gas ratios look unstructured.

No formula shape is proposed — proposing one would overclaim.

## Recommended next action

**Pivot to the conic / Stepanov face:** `notes/conic_subgroup_problem.md` —
prove `max_{(u,v)} N(u,v) = O(1)` (or even `o(n)`) for the fixed disc-`−3`
collision pencil at `n ≍ √p`, with a density-aware auxiliary polynomial. That
is the cleanest remaining attack; the gas-ratio classification path is closed
by this census.
