# **⚠ J3 BREAKS. THE LIFT CORRECTION IS NOT `O(1)` — IT IS `212×` THE SHELL AT `(32,16,2)`.**
# At `(n,u,h) = (32,16,2)`, `q = 97`, the lifted shell word `F = αx^{30} + βx^{16}` with the pin
# live has **`B_{14} = 151 823`** words at the shell radius (agreement `18`), against the lift
# prediction `C(16,9)/16 = 715`. **Correction `= +151 108 = 211.3×` the shell count.**
# Confirmed by three independent meet-in-the-middle splits (`16/14/12`), all giving `151823`.
# At `(16,8,2)` the correction was `+2` on `7` (the `O(1)` the orchestrator measured, reproduced
# here exactly: `9 = 7 + 2`). **So the correction does not stay `O(1)`; between the two fold rungs
# it grows from `+29%` to `+21133%`.**
# **Upward-exactness (J1) SURVIVES at both**: `B_{13} = B_{12} = B_{11} = 0` at `(32,16,2)` and
# `B_5 = B_4 = 0` at `(16,8,2)`, over every syndrome class tested.
# Also: `151 823` beats everything previously found at that cell — `50 688` (reflection pair
# family), `44 592` (rotation), `44 061` (random), annealed `43 673`. **New record at `n=32, d=14`,
# by `3.0×`.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*

## 1. `(16,8,2)`, `q=97` — reproduced, and the two non-aligned words characterised

`F = αx^{14} + βx^8`, all `98` projective classes of syndromes supported on `\{a_8, a_{14}\}`.
Shell radius: agreement `10`, i.e. weight `6`.

| quantity | value |
|---|---|
| `B_6` distribution over the `98` classes | `\{0: 82,\ 8: 8,\ 9: 8\}` |
| **max `B_6`** | **`9`** (lift predicts `C(8,5)/8 = 7`) |
| `B_5, B_4` (agreement `11, 12`) | **`0` in all `98` classes** — J1 holds |

The `9` agreement sets of a maximiser, with fibres of `x ↦ x^2` being `\{i, i+8\}`:

| # sets | full fibres | unpaired points | reading |
|---|---|---|---|
| **`7`** | `5` | `0` | the lifts — five full fibres, exactly as predicted |
| **`2`** | `2` | `6` | **non-aligned** |

> **The two non-aligned words are `2` full fibres `+ 6` fibres contributing one point each — NOT
> `4` full `+ 2` half.** Their full-fibre pair is the *same* (`\{5,7\}`, i.e. `\{5,13\},\{7,15\}`),
> their six singleton fibres are the *same* set mod `8` (`\{0,1,2,3,4,6\}`), and they choose the
> **opposite representative in every one of those six fibres**:
> `A_1 \supset \{0,2,6\} ∪ \{9,11,12\}`, `A_2 \supset \{1,3,4\} ∪ \{8,10,14\}`.
> **They are an exact fibre-flip (antipodal) pair — one orbit of size `2`, not two independent
> words.** They are not in the torus orbit of each other (a shift preserving the full-fibre pair
> `\{5,7\}` mod `8` must be trivial) nor of the lifts (which have `5` full fibres).

## 2. `(32,16,2)`, `q=97` — **the correction explodes**

`F = αx^{30} + βx^{16}` (`t`-support `\{0,14\}`; exponent difference `14`, `\gcd(14,32) = 2`, so
the word is `μ_2`-invariant ✓ the right fold). Base `u=16, k'=8`; shell agreement `2·9 = 18`,
i.e. weight `14`. Lift prediction `C(16,9)/16 = 715`.

| `β/α` index | `B_{14}` | `B_{13}` | `B_{12}` | `B_{11}` | correction vs `715` |
|---|---|---|---|---|---|
| `1` (pin live) | **`151 823`** | `0` | `0` | `0` | **`+151 108` `= 211.3×`** |
| `2, 3, 5` (pin dead) | `0` | `0` | `0` | `0` | `−715` |

Cross-checked with three different meet-in-the-middle domain splits (`16/14/12`): **`151823` in
all three.** (`nw_mitm.py` is validated against `brute_lambda` at `n = 8, 16` over `q = 17, 97`.)

> ### The `J3` joint, as measured
> | fold rung | shell prediction | measured | correction | ratio |
> |---|---|---|---|---|
> | `(16,8,2)` | `7` | `9` | `+2` | `1.29×` |
> | `(32,16,2)` | `715` | `151 823` | `+151 108` | **`212.3×`** |
>
> **The `O(1)` correction seen at `(16,8,2)` does not persist. Whatever the non-aligned family is,
> it is not a fixed number of fibre-flips — at `(32,16,2)` it outnumbers the aligned lifts by two
> orders of magnitude. The fold-rung extremal statement needs restating, and the sharp candidate
> `δ^* = 520191/2^{20}` is conditional on `J3`, which this refutes as stated.**

**What it is not.** `J1` (upward-exactness) is untouched: nothing at all above the shell radius at
either rung, over every class tested. And the pin is still doing the work — three of the four
`β/α` values give `B_{14} = 0` exactly.

**Context for the number.** `151 823` at `n=32, k=16, q=97, d=14` against everything previously
measured at that cell: reflection-pair family `50 688`, rotation branch `44 592`, best of `43`
random cosets `44 061`, annealed `43 673`. **A new record by `3.0×`, and `3.48×` the annealed
background — so this is a genuinely construction-dominated excess, not the pigeonhole term.**

## 3. Standing

**BIT-GAIN 0.0000.** One banked joint is refuted as stated.

Owned: the **reproduction and characterisation of the `(16,8,2)` non-aligned pair** — `2` full
fibres `+ 6` singleton fibres, an exact fibre-flip pair, one orbit of size `2`; the **`(32,16,2)`
count `B_{14} = 151 823`** against the lift's `715`, triple-checked across MITM splits, showing the
correction is **not `O(1)`**; and confirmation that **J1 (upward-exactness) holds at both rungs**.

**Not claimed:** the agreement-set structure at `(32,16,2)` (extracting it needs
`C(32,16) = 6.0×10^8` interpolations — the count is from the key-equation counter, which does not
expose supports); that `151 823` is the maximum over that cell; items `3` and `4` of the brief
(pairs/misses tables, degenerate-stem census) — **not run**, item 1 consumed the budget as
instructed.

**What to run next, in order:** (1) a third fold rung — `(64,32,2)`, shell `C(32,17)/32 =
17 678 835` — to see whether the correction ratio `1.29 → 212` keeps growing or saturates; the
MITM handles `n=64` only if the split is done in four parts, which is a real but bounded change.
(2) The structure at `(32,16,2)`: `151 823 / 715 = 212.3` and `212 ≈ ?` — identifying that integer
is probably a one-line combinatorial guess for someone with the derivation in hand, and it would
say immediately what the non-aligned family is.
