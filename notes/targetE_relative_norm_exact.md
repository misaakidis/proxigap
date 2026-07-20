# The excess as an exact relative-norm vanishing: the fold, the cyclotomic norm, and Kambiré's resultant are one structure

*2026-07-20. Trying the intuition's concrete form — use the exact antipodal baseline
(`ConverseBase`, Lean) as an IDENTITY, and read off the mod-`p` excess as an exact correction
term. **Outcome: a verified exact identity — the beyond-antipodal mod-`p` vanishing of a signed
sum `α = Σ±ζ^{k_i}` is EXACTLY the vanishing of the relative norm
`N(α) = α_0² − η·α_1² = α·\overline{α}` (the norm `ℚ(ζ_s)/ℚ(ζ_{s/2})`), a level-`s/2` signed
sum. The char-0 "two conditions `α_0=α_1=0`" collapse to the one condition `N(α)≡0 mod 𝔭`
because `√η∈𝔽_p`. This is the fold expressed EXACTLY and per-tuple, and iterating it is the norm
tower down to `ℤ` = Kambiré's resultant. So the fold (moment recursion), the cyclotomic norm
(2026/861), the resultant (Kambiré), and the antipodal baseline (ConverseBase) are ONE exact
structure — the relative-norm tower. It gives the sharp collapse mechanism, but it does NOT bound
the excess: the base of the tower is Kambiré's resultant, the wrong/circular direction we already
found. The wall stands, now seen as one object from all sides.** Scratch: `scratchpad/norm_fold.py`.*

## The exact identity [VERIFIED, 0 errors]

For `s=2^v`, `ζ` a primitive `s`-th root in `𝔽_p`, `η=ζ²` (primitive `s/2`-th), a signed sum
`α = Σ_{i} ε_i ζ^{k_i}` splits by parity of `k_i` (the `ConverseBase` decomposition
`ℤ[ζ_s]=ℤ[ζ_{s/2}]⊕ζℤ[ζ_{s/2}]`):

> `α = α_0 + ζ·α_1`, `α_0=Σ_{k_i\,even}ε_iη^{k_i/2}`, `α_1=Σ_{k_i\,odd}ε_iη^{(k_i−1)/2} ∈ ℤ[η]`;
> `N(α) := α_0² − η·α_1² = α·\overline{α}` (`\overline{}`: `ζ↦−ζ`); and
> **`N(α)≡0 mod 𝔭 ⟺ α≡0 or \overline{α}≡0`.**

Verified exactly (`norm_fold.py`, 200k random 6-tuples, `p∈{257,1153,7681}`): decomposition
`α=α_0+ζα_1` exact, `N=α\overline{α}` exact, and the leak `#{N≡0, α≢0, \overline{α}≢0}=0`.

**The collapse, sharply.** Over ℂ, `N(α)=0 ⟺ α_0²=ηα_1² ⟺ α_0=±√η·α_1`, and `√η∉ℚ(ζ_{s/2})`, so
`α_0=α_1=0` (antipodal — the exact `E_ℂ=15s³−45s²+40s` baseline). Mod `𝔭`, `√η = ζ ∈ 𝔽_p` EXISTS,
so `N(α)≡0 ⟺ ζ ≡ ±α_0/α_1` (`α_1≢0`). **The excess is exactly the event that the field-realized
square root `ζ` equals the char-0 ratio `±α_0/α_1`** — "which `ζ` realizes the collapse," made
precise. `N(α)` is the correction term to the exact antipodal identity.

## It is the fold — exactly, per-tuple

`N(α) = α_0² − ηα_1²` is a **level-`s/2`** signed sum: expanding `α_0²` and `ηα_1²` gives a signed
sum of `≤(κ²+κ²)` roots of unity in `μ_{s/2}` (from a `κ+κ`-term `α`). So the level-`s` excess
(6 terms) maps EXACTLY to a level-`s/2` vanishing (`≤18` terms) — the `a↦a²` fold of
`fold_moment_recursion.md`, now as an algebraic **identity per tuple**, not an aggregate moment
ratio. Iterating: `N(N(α))` at level `s/4`, … down to level 1 (`η=1`), where `N` is a **rational
integer** and `N≡0 mod p` is integer divisibility.

## The unification: four threads, one structure

| thread | is | via |
|---|---|---|
| **fold** (`fold_moment_recursion`) | `α ↦ N(α)`, level `s→s/2` | `a↦a²` = the relative norm |
| **cyclotomic norm** (`2026/861` Chai–Fan) | `N(α)` vanishing in a cyclotomic tower | same relative norm (independent convergence) |
| **resultant** (`Kambiré/2026/782`) | `∏_σ σ(N…(α))` down the tower `= Norm_{ℚ(ζ_s)/ℚ}(α)` | the norm tower composed to `ℤ` |
| **antipodal baseline** (`ConverseBase`, Lean) | `N(α)=0 over ℂ ⟺ antipodal` | `√η∉ℚ(ζ_{s/2})` |

So the excess is a single object seen four ways: **the relative-norm tower `α → N(α) → N(N(α)) →
… → Norm_{ℚ(ζ_s)/ℚ}(α) ∈ ℤ`**, with the mod-`p` excess = vanishing at each rung realized by the
field square roots. `2026/861`'s "norm non-vanishing in class-field extensions" and Kambiré's
`Res(Φ_s,Q)` are the top and bottom of this exact tower; our fold is the rung map.

## Honest verdict — does it bound the excess?

**No — and it tells us exactly why, from a new angle.** The excess = `#{tuples: N(α)≡0 mod 𝔭}`,
and:

- **Iterating has the fold's term-growth** (`6→18→…`): the base-level integer `Norm(α)` has
  `≤6^{φ(s)}` size but is built from exponentially many terms — the same `S_max=binom(2κ,κ)`
  blowup that blocked the aggregate fold.
- **The base of the tower IS Kambiré's resultant** — `Norm_{ℚ(ζ_s)/ℚ}(α) = ±Res(Φ_s,·)`, whose
  prime divisors count is the *dual* (fix tuple, count primes) direction that
  `targetE_resultant_and_fold.md` proved circular/wrong for bounding the excess at a *fixed* `p`.
- So the exact-norm route, followed to the base, lands on the object we already showed does not
  bound. **The wall stands; the exact identity clarifies its structure, it does not breach it.**

**What it genuinely adds** (per the intuition's request — exact, not a bound):
1. The excess mechanism is now an **exact algebraic identity** (relative-norm vanishing), not an
   estimate — the sharpest form of Idea 4, leaning fully on the Lean-exact 2-power antipodal split.
2. It **unifies** the fold, the cyclotomic norm (861), the resultant (Kambiré), and the antipodal
   baseline as one relative-norm tower — explaining why all four threads kept meeting.
3. The collapse is pinned: **`excess ⟺ ζ ≡ ±α_0/α_1`** — the field square root matching the char-0
   ratio. If any argument bounds "how often the field `√η` equals a structured ratio," it bounds
   the excess; that is the precise, exact target the 2-power structure hands us — and it is a
   class-field / norm-distribution question (861's territory), not a generic character sum.

## Status

| item | status |
|---|---|
| `α=α_0+ζα_1`; `N(α)=α_0²−ηα_1²=α\overline{α}`; `N≡0 ⟺ α≡0 or \overline{α}≡0` | **[THEOREM, verified 0-error]** |
| excess mechanism `=` relative-norm vanishing `N(α)≡0 mod 𝔭` (beyond antipodal) | **[THEOREM/IDENTITY]** |
| `= the fold, exact per-tuple`; iterate `→` norm tower `→ ℤ = Kambiré resultant` | **[DERIV]** — unifies 4 threads |
| collapse `⟺ ζ ≡ ±α_0/α_1` (field `√η` = char-0 ratio) | **[THEOREM]** — the sharp mechanism |
| bounds the excess | **[NO]** — term-growth; base = Kambiré resultant (circular for fixed `p`) |
| a class-field/norm-distribution bound on `N(α)≡0` | **[OPEN]** — the exact 2-power target; 861-adjacent |
