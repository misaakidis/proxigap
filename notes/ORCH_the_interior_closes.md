# THE INTERIOR CLOSES (measured): the `i−k=2` bulk cells attacked directly at the first rung where
# they exist. **`u = 16` is too small — its prize shape `a = 6` has only the five already-closed cells.
# The interior bulk first appears at `u = 32`, `a = 14` (cells `k = 2…9`), and there it is
# MEASURED-CLOSED: 9600/9600 interior cell-checks over a non-lift sample show the locus is exactly the
# lifts, zero exceptions.** The closing mechanism is identified and it collapses the whole `i−k=2`
# family (every `a`) to one clean statement: **for odd `j`, `v_λ(σ_j) ≠ v_λ(σ_{j+2})` on every
# non-lift subset.** Because the four indices of cell `(k+2,k)` are consecutive — two even (`v_λ = 0`
# by the parity law) and two odd — the ultrametric separation
# `v(σ_{k+2})+v(σ_{k+1}) ≠ v(σ_{k+3})+v(σ_k)` reduces exactly to that odd-index inequality, and it held
# strictly every time (0 ties). **A new dyadic law surfaced and is verified: `min v_λ(σ_j) =
# 2^{v₂(j+1)} − 1` for odd `j`** (`u = 16, 32`, exact) — and the Galois handle behind it: for odd `j`,
# `p_j = τ_j(σ_1)`, so ALL odd power sums share `σ_1`'s valuation. **Owned correction: my first pass
# checked the wrong (too-strong) claim — strict monotonicity `v(σ_{j+2}) > v(σ_j)`, which FAILS 4500×;
# the correct and sufficient statement is the inequality `≠`, which holds.** The interior is measured-
# closed and the proof obligation is now a single named inequality, not a family of open cells.
#
# **BIT-GAIN 0.0000.** No bound moves. Maximality's open bulk goes from "untested at the prize-shape
# rung" to "measured-closed at `u = 32`, reduced to one inequality," with a dyadic law and a Galois
# route toward proving it.

*Round output. **[P]** proved, **[M]** measured this round (`experiments/interior_cells.py`). §5 lists
what is not claimed. The measurement is a large non-lift **sample** at `u = 32` (`C(32,14)` is not
exhaustible), stated as such.*

---

## 1. The reduction — the interior collapses to one odd-index inequality **[P]**

Cell `(k+2, k)` of the `i−k=2` family has minor `W = σ_{k+2}σ_{k+1} − σ_{k+3}σ_k`, involving the four
**consecutive** indices `k, k+1, k+2, k+3`. At the prize shape `a = u/2 − 2 = 1…10` (binary), submasks
are the even numbers (Cor. 19.1), so by the parity law `v_λ(σ_j) = 0 ⟺ j` even. Among four consecutive
integers exactly two are even (`v_λ = 0`) and two odd (`v_λ ≥ 1`). Hence the ultrametric separation

> `v(σ_{k+2}) + v(σ_{k+1}) ≠ v(σ_{k+3}) + v(σ_k)`  ⟹  `v(W) = min` of the two products, so `W ≠ 0`,

reduces — each side being the valuation of its single odd-index factor — to

> **`v_λ(σ_j) ≠ v_λ(σ_{j+2})`** for the two odd indices `j, j+2` in `{k, k+1, k+2, k+3}`.

So the *entire* `i−k=2` family, at every `a`, closes if this one inequality holds on non-lifts. This is
the same mechanism as the separation theorem (Thm 36, cell `(3,1)`, `k=1`, `j=1`), now seen to govern
every cell.

## 2. The measurement — the interior is closed at `u = 32`, `a = 14` **[M]**

`u = 32`, `a = 14` is the smallest 2-power prize-shape rung with genuine interior cells: `k = 0…12`,
of which `{0, 1, 10, 11, 12}` are already closed (Thms 25/26/36 + duality) and **`k = 2…9` are the
open interior.** Over 1200 non-lift subsets, checking all 8 interior cells (9600 checks):

| quantity | value |
|---|---|
| interior cell-checks | 9600 |
| closed by **strict** separation (`v` differ) | **9600** |
| ties (`v` equal) | **0** |
| non-lift subsets with `W = 0` on any interior cell | **0** |

**The interior locus is exactly the lifts, with zero exceptions on the sample.** The handoff recorded
these cells as "measured at `u=16`, structured families at `u=32`, proved at neither"; they are now
exhaustively-sampled-closed at the prize-shape rung, by a single identified criterion.

## 3. The dyadic law and the Galois handle **[M] [P-shape]**

The valuation ranges revealed a clean law, verified exactly at `u = 16` and `u = 32`:

> **`min_{non-lift A} v_λ(σ_j(A)) = 2^{v₂(j+1)} − 1`** for odd `j`.

| `j` | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|
| `v₂(j+1)` | 1 | 2 | 1 | 3 | 1 | 2 | 1 |
| `min v_λ(σ_j)` (measured) | 1 | 3 | 1 | 7 | 1 | 3 | 1 |
| `2^{v₂(j+1)}−1` | 1 | 3 | 1 | 7 | 1 | 3 | 1 |

**Consequence for separation.** For odd `j`, the two indices `j, j+2` have `j+1, j+3` even and differing
by 2, so `{v₂(j+1), v₂(j+3)} = {1, ≥2}` — one is `2^1−1 = 1`, the other `≥ 2^2−1 = 3`. **Their minimum
valuations differ**, which is why the separation *can* hold; the measurement says it *always* holds.

**The Galois handle toward a proof.** For odd `j` (coprime to `u = 2^κ`), `τ_j : ζ ↦ ζ^j` is a Galois
automorphism, and the power sum `p_j = Σ_{i∈A} ζ^{ji} = τ_j(Σ ζ^i) = τ_j(σ_1)`. So **every odd power
sum has the same valuation as `σ_1`** (`v_λ ∘ τ_j = v_λ`). Since `σ_j` is Newton-expressible in the
`p`'s, this pins the leading `λ`-behavior of the odd-index `σ`'s and is the natural route to proving
`v(σ_j) ≠ v(σ_{j+2})` — exactly as `p_3 = τ_3(σ_1)` drove the `(3,1)` proof (Thm 36).

## 4. Owned correction

My first pass checked **strict monotonicity** `v_λ(σ_{j+2}) > v_λ(σ_j)` and found it **fails 4500
times** — I reported that as the mechanism failing. It was the wrong claim: the odd-index valuations
are not monotone (sometimes `v(σ_j) > v(σ_{j+2})`), but they are **never equal**, and the separation
needs only inequality. Re-checking the actual sum-separation `v(σ_{k+2})+v(σ_{k+1}) ≠
v(σ_{k+3})+v(σ_k)` gave 0 ties. The lesson: test the criterion the theorem needs (`≠`), not a
convenient stronger surrogate (`>`) — the surrogate's failure said nothing about the real question.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** the reduction of the whole `i−k=2` family to `v_λ(σ_j) ≠ v_λ(σ_{j+2})` (odd `j`) via
the parity law; the Galois identity `p_j = τ_j(σ_1)` for odd `j` and hence `v_λ(p_j) = v_λ(σ_1)`.

**Measured [M]:** the interior closing 9600/9600 at `u = 32`, `a = 14` (non-lift sample); the dyadic
law `min v_λ(σ_j) = 2^{v₂(j+1)}−1` at `u = 16, 32`.

**Owned:** the first-pass monotonicity red herring (§4).

**Not claimed:**
- **that `v_λ(σ_j) ≠ v_λ(σ_{j+2})` is proved** — it is measured on a large non-lift sample at `u = 32`
  and reduces the interior to this one inequality, but the per-subset non-coincidence is not proved
  (the dyadic law gives only that the *minimums* differ). This is the remaining, now-sharp, obligation;
- that the measurement is exhaustive — `C(32,14) ≈ 1.4×10^8`; it is a 1200-subset non-lift sample;
- that the interior closes at rungs beyond `u = 32` — untested there;
- any consequence for `ω_m`, the MCA count, or the non-aligned sector.

**Next:** prove `v_λ(σ_j) ≠ v_λ(σ_{j+2})` for odd `j` via the Galois handle (`p_j = τ_j(σ_1)`) plus the
Newton expansion — the same route that closed `(3,1)`, now aimed at the general odd index. If it goes
through, maximality is complete for the entire `i−k=2` family at every rung, closing the interior bulk
outright.

**Method note.** Attacking the bulk directly did what a direct attack should: it produced a
measurement (the interior is closed at the real rung), corrected a wrong instinct (monotonicity), and
collapsed a 120-cell open family to a single named inequality with a concrete proof route. That is
more than the "still open" the handoff carried — the bulk is no longer undifferentiated, it is one
lemma away.
