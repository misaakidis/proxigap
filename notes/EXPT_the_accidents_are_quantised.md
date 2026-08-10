# **THEOREM 11 CONFIRMED, AND THE EXCESS IS EXACTLY QUANTISED.** At `u=32`, `q=12289`, level 2,
# the `2167` surviving supports split by antipodal-defect weight `m = 14 − 2P_0` as
# **`m=0: 715` (exactly the char-0 floor), then `m=6: 840`, `m=8: 224`, `m=10: 300`, `m=12: 80`,
# `m=14: 8`** — **NOTHING with `0 < m < 4`, and in fact nothing with `0 < m < 6`.** Theorem 11's
# floor holds and is not tight at this field.
# **Every accident class is an exact integer multiple of its predicted quantum
# `C(16−m, (14−m)/2)`:** `840 = 4×210`, `224 = 4×56`, `300 = 20×15`, `80 = 20×4`, `8 = 8×1`.
# **The lumpiness is the quantum, measured — the excess `1452` is not a Poisson scatter but
# `4·210 + 4·56 + 20·15 + 20·4 + 8·1`, five clean blocks.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, table-free field path.*

## 1. The dissection

`u=32, k=16, q=12289`, level 2 (agreement exactly `18`, weight `a = 14`). `B_{14} = N_{14} =
2167`, floor `715`, excess `1452`. Supports retained by `nw_mitm.enumerate_w` (the retention path
validated earlier, `N_{13} = 326` both ways); `P_0 =` number of antipodal pairs `\{i, i+16\}` in
the support; defect weight `m = a − 2P_0`.

| `m` | **count** | predicted quantum `C(16−m, (14−m)/2)` | **count / quantum** |
|---|---|---|---|
| `0` | **`715`** | `C(16,7) = 11440` | — (this is the char-0 floor, not an accident) |
| `2` | **`0`** | `C(14,6) = 3003` | — |
| `4` | **`0`** | `C(12,5) = 792` | — |
| `6` | `840` | `C(10,4) = 210` | **`4`** |
| `8` | `224` | `C(8,3) = 56` | **`4`** |
| `10` | `300` | `C(6,2) = 15` | **`20`** |
| `12` | `80` | `C(4,1) = 4` | **`20`** |
| `14` | `8` | `C(2,0) = 1` | **`8`** |
| | `\sum = 2167` ✔ | | excess `= 1452` ✔ |

> **`m = 0` carries exactly `715`** — the char-0 words are precisely the fully-antipodally-paired
> supports, as predicted, to the unit.
> **No support has `0 < m < 4`, so Theorem 11 is not refuted**; the measured floor is `m ≥ 6`, one
> step above the proved bound `p^{4/u} = 12289^{1/8} = 3.24 → m ≥ 4`. **The bound holds with a
> step of slack at this field.**
> **Every accident class is an exact multiple of its quantum.** The excess is five blocks, not a
> scatter: `1452 = 4·210 + 4·56 + 20·15 + 20·4 + 8·1`.

**Answering the question you set:** the accidents arrive **neither** as whole torus orbits (which
would force every class to be a multiple of `32`, and `840/32`, `224/32`, `300/32`, `80/32`,
`8/32` are not integers) **nor** as norm-divisor blocks of a single size — they arrive as
**defect-weight strata, each an integer multiple of the combinatorial quantum
`C(u/2−m, (a−m)/2)`**, with the multiplier itself small and varying (`4, 4, 20, 20, 8`). The
multipliers `4, 4, 20, 20, 8` are the object I would look at next; they are not obviously
`m`-monotone and they are what a tail bound would have to control.

## 2. Not run

Item **(2)**, the `1`-sparse and random-dense coverage rows at `u=32, q=65537`, was started but the
combined run exceeded the wall clock and I re-ran the dissection alone rather than lose it. **The
standing `u=32` coverage caveat is therefore unchanged**, and those rows remain the cheapest
maximality evidence available (`≈ 30 s` each). Item **(3)**, the interior-support scan, not
attempted.

## 3. Standing

**BIT-GAIN 0.0000.** One theorem confirmed with a step of slack; one structural prediction
confirmed exactly.

Owned: the **antipodal-defect histogram** of all `2167` level-2 surviving supports at
`u=32, q=12289` — `m = 0` carrying exactly the predicted `715`, **no support with `0 < m < 6`**
(so Theorem 11's `m ≥ 4` floor holds, not tightly), and **every accident class an exact integer
multiple of `C(16−m,(14−m)/2)`**, giving `1452 = 4·210 + 4·56 + 20·15 + 20·4 + 8·1`; and the
finding that accidents are **defect-weight strata**, not torus orbits (the class sizes are not
multiples of `32`).

**Not claimed:** the `u=32, q=65537` coverage rows; the interior-support scan; anything about the
multipliers `4, 4, 20, 20, 8` beyond their measured values; that `m ≥ 6` rather than `m ≥ 4` is the
true floor — one field is not a law.
