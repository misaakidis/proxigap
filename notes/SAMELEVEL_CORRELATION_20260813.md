# THE SAME-LEVEL CORRELATION — closed form, and where the tower splits
**2026-08-13.** Executes the registered measurement from `GAPPED_LEVELSET` §5.1. Code
`experiments/samelevel_correlation_20260813.py`, data `notes/data_samelevel_correlation.txt`.
HANDOFF untouched per instruction.

> **Result.** The same-level correlation is not a phenomenon needing a theory — it has a **closed
> form in three regimes**, verified to 3–4 digits across `t = 0..4`, `r = 1..16`, three primes.
> And running the model at prize scale produces the round's real payoff: **the tower splits at a
> depth `t* ≈ 2b(1−ρ−δ) − 1.65`, and the strip is exactly the range of `δ` over which that split
> point sweeps through the whole tower** — a third, independent derivation of both flanks.

---

## 1. A closed form for the char-0 density

`char0({t}) = C(2^{t+1}, 2^t)^{n/2^{t+1}}` — level-`t` symmetry pairs each level-`t` fibre with its
antipode, the `2^{t+1}` positions of a pair must split evenly (`C(2^{t+1},2^t)` ways), and the
`n/2^{t+1}` pairs are independent. **Matches the tree DP at all five levels of `n = 32`**
(`2^16, 6^8, 70^4, 12870^2, C(32,16)`). Hence

> `α_t := char0({t})/2^n = [C(2^{t+1},2^t)/4^{2^t}]^{n/2^{t+1}}`, so
> `log₂α_t ≈ −(n/2^{t+2})·log₂(π2^t)`.

Measured at `n = 32`: `α_t = 2^{−16.00}, 2^{−11.32}, 2^{−7.48}, 2^{−4.70}, 2^{−2.84}`.

## 2. The two-term model, and the correlation law

By P1 (`GAPSHAPE`) *all* `r` conditions at level `t` share the **same** char-0 population, so extra
conditions at one level cut only the accidental part:

> `N(K) ≈ char0({t}) + (2^n − char0({t}))·p^{−r}`.

Accurate to a few percent throughout (`model/exact = 1.000–1.07`), with two understood exceptions:
at `r = 1` for deep levels it over-predicts by up to `1.5×` — that is exactly the `BALLPLUS`
height/weight suppression of the accidental part — and at `r = capacity_t` the conditions span the
whole `d_t` space and force `d_t = 0` exactly, so the model's residual `p^{−r}` term is spurious.

Since `N({k})/2^n ≈ max(α_t, p^{−1})` and `N(K)/2^n ≈ max(α_t, p^{−r})`, the correlation is

> **`corr(t, r, p) = max(α_t, p^{−r}) / max(α_t, p^{−1})^r`**, i.e. three regimes:
> **`1`** while `p^{−r} ≫ α_t` (annealed dominates) — **`α_t·p^r`** once the char-0 atom takes
> over — **`α_t^{1−r}`** when the level is already forced at `r = 1`.
> Crossover at `r*(t,p) = log(1/α_t)/log p`.

Verified at `p = 641` to 3–4 digits: level 0 gives measured `1, 6.96, 4.02·10³, 2.57·10⁶` against
predicted `α p^r = 0.0098, 6.27, 4.02·10³, 2.58·10⁶`; level 3 (already forced) gives `25.93` at
`r = 2` against `α₃^{−1} = 25.93`. Measured `r*` runs `2.42, 1.72, 1.13, 0.71, 0.43` at `p = 97`
and `1.72, 1.21, 0.80, 0.50, 0.30` at `p = 641`.

**So the "failure of independence within a level" is entirely the char-0 atom seen through a
multiplicative null.** There is no separate correlation mechanism.

## 3. The general model, and its honest accuracy

Splitting each `A` by *which* levels are char-0 (`d_t = 0`) and which are only accidentally
satisfied gives, with Möbius over the level set,

> `N(K) ≈ Σ_{S ⊆ T} char0^≠(S)·∏_{t ∈ T∖S} p^{−c_t}`,
> `char0^≠(S) = Σ_{S' ⊇ S} (−1)^{|S'|−|S|} char0(S')`.

Tested on 14 mixed shapes at `p = 97`: `model/exact` ranges `0.85–1.58`. **Structurally right,
quantitatively ~50%** — and the deviations are one-sided (mostly over-prediction) exactly where
deep levels contribute accidentals, i.e. the same `BALLPLUS` suppression. This is a working model,
not an identity, and I am labelling it as such.

## 4. The payoff: where the tower splits, and a third derivation of the flanks

Level `t` is **crystal-dominated** when `α_t > p^{−c_t}` and **annealed-dominated** otherwise. With
`c_t ≈ h/2^{t+1}` and `log₂α_t ≈ −(n/2^{t+2})log₂(π2^t)`, the condition collapses to

> **`t < t* ≈ 2b·h/n − 1.65`** — independent of `t`'s own scale, because both sides carry the same
> `2^{−t}`.

Computed at the prize (`n = 2^20`, `b = 255`):

| `ρ` | at `δ_B` | mid-strip | at `r_E` |
|---|---|---|---|
| 1/2 | **all 15 levels crystal** | `t* = 9` — levels 0–8 crystal, 9–14 annealed | **`t* = 0`, all annealed** |
| 1/4 | all crystal | `t* = 9` | all annealed |
| 1/8 | all crystal | `t* = 8` | all annealed |
| 1/16 | all crystal | `t* = 7` | all annealed |

> **The strip is exactly the range of `δ` over which the split point `t*` sweeps through the
> tower.** At the height flank the split has fallen off the bottom (every level is crystal —
> nothing is annealed, which is why a pointwise height argument closes it). At the gas flank the
> split has risen off the top (every level is annealed — which is why equidistribution closes it).
> In between, the tower is *half crystal and half gas at once*, level by level.

Consistency check on the flanks, from this model alone: `t* = 0` gives `δ = 0.49676` against
`r_E = 0.49608` (agreement to `7·10^{−4}`), and `t* = L = log₂h` gives `δ ≈ 0.4672` against
`δ_B′ = 0.46472` (agreement to `2·10^{−3}`). **Both flanks fall out of the level bookkeeping**,
having been derived originally by two unrelated arguments (resultant heights; entropy counting).

This also explains the strip's stubbornness in one sentence: on it, *no single mechanism applies
to the whole tower*, because the tower is genuinely in two phases simultaneously — and the
graded product formula must therefore splice a crystal factor and an annealed factor at a
`δ`-dependent depth.

## 5. Registered next

1. **The splice.** Write the count as `∏_{t<t*} α_t · ∏_{t≥t*} p^{−c_t}` with the `BALLPLUS`
   suppression on the second factor, and compare against the crystal count `C(n/M, j/M)` at
   mid-strip. If the splice reproduces the crystal branch, the graded product formula has a
   concrete prize-scale form.
2. **The char-0 correlation across levels** is the one factor left un-modelled (§3's 50%): the
   levels' char-0 events are combinatorially dependent, and the tree DP computes `char0(S)`
   exactly for any `S`, so this is measurable rather than guessed.

**Fences.** §1's closed form is proved and verified at five levels. §2's correlation law is
verified across `t = 0..4`, `r = 1..16`, `p = 97, 193, 641` — an empirical law with a derivation
from the two-term model, not a theorem with error bounds. §3 is explicitly a ~50%-accurate model.
§4 runs §2's model at prize scale: the split-depth formula is arithmetic given the model, and the
flank agreement (`7·10^{−4}` and `2·10^{−3}`) is a consistency check, **not** an independent proof
of `δ_B` or `r_E`. `n = 32` has only 5 levels, so "deep" here means `t ≥ 3`. The strip remains
open. HANDOFF untouched.
