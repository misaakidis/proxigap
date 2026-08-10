# **TABLE-FREE ARITHMETIC VALIDATED, AND THE REGISTERED PREDICTION LANDS TO THE UNIT: `715`.**
# At `u = 32`, level-2 (agreement exactly `18`, weight exactly `14`), the `(∏,Σ)` word
# `t = \{0,14\}` gives **`151 823 → 2 167 → 715`** at `q = 97, 12289, 65537` — a **`212×`
# collapse driven purely by `q`, landing exactly on the char-0 tower floor `C(16,7)/16 = 715`.**
# **The tower theorem's identification of the char-0 floor at the SECOND rung is CONFIRMED.**
# Two-path validation reported first and passed on all three banked cells: level-2 max `32` at
# `q=17` and `9` at `q=97` (2-sparse exhaustive), and `nw_mitm` `N_{13} = 326` with
# `B = [0,0,1,306]` at `(32,16,97)` — **tabulated and table-free agree exactly in every case.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*

## 1. Two-path validation (reported before the science, as instructed)

`experiments/prime_ctx.py`: `PrimeCtx` exposes the same interface as `symmetry_lib.Ctx`
(`ADD/MUL/NEG/INV` as `[]`-indexable operator objects, `pts`, `canon`) with **nothing tabulated**,
so `q` is bounded by `int64`, not by a `q × q` array. The tabulated `Ctx` is untouched and remains
the regression oracle; `q` is chosen by the caller.

| banked cell | tabulated | **table-free** | match |
|---|---|---|---|
| level-2 max, 2-sparse exhaustive, `u=16, q=17` | `32` | `32` | ✔ |
| level-2 max, 2-sparse exhaustive, `u=16, q=97` | `9` | `9` | ✔ |
| `nw_mitm` at `(32,16,97)`: `(N_{13}, B_{10..13})` | `(326, [0,0,1,306])` | `(326, [0,0,1,306])` | ✔ |

## 2. Item 1 — `u = 32` level-2. **Prediction confirmed exactly.**

Floor `C(16,7)/16 = 715`; mean accident `C(32,14)/(32q)`.

| `q` | mean accident | `(∏,Σ)` `t=\{0,14\}` | floor + mean | ratio | excess over floor |
|---|---|---|---|---|---|
| `97` (banked) | `151 880` | `151 823` | `152 595` | `0.995` | `151 108` |
| `12289` | `1 198.8` | **`2 167`** | `1 913.8` | `1.132` | `1 452` |
| **`65537`** | `224.8` | **`715`** | `939.8` | `0.761` | **`0`** |

> **`B_{14} = 715` exactly at `q = 65537`, on the nose, with `B_{13} = 0`.** The `212×` drop from
> `q=97` is entirely `q`-driven and terminates precisely at the char-0 tower floor. **No
> refutation: the tower theorem's second-rung floor is right.**

**Coverage, stated plainly.** At `q = 12289`: the `(∏,Σ)` word, two further 2-sparse
(`t=\{0,15\} → 0`, `t=\{3,9\} → 28`), and the run was cut by the wall-clock limit before the
1-sparse and random rows. At `q = 65537`: the `(∏,Σ)` word (`715`) and `t=\{0,15\}` (`0`). **This
is the `(∏,Σ)` family plus a two-member 2-sparse probe — NOT the full 1-/2-sparse sweep the brief
asked for, and not 3-sparse at all.** Each word costs `≈ 40–50 s` through the MITM, so a full
2-sparse sweep (`120 × (q+1)` classes) is out of reach at these fields by six orders of magnitude;
only the structured families are affordable at `u = 32`.

The `t=\{0,15\}` row reading `0` at both large fields is worth noting: **the end-to-end 2-sparse
support carries no level-2 words at all**, consistent with Theorem 6 forcing the extremal syndrome
to `\{0,a\}` with `a = u/2−2 = 14`, not `\{0, u/2−1\}`.

## 3. Not run

Items **2** (`u=16` at `q=65537`), **3** (the `u=32, h=1` ladder point), and the **Theorem-8
level-3 parity test** at `u=16` — all now unblocked by `prime_ctx.py` but not reached this round.
The level-3 test is the cheapest of the three: it is the same `L2` scanner with `wmax = 5`
(`a = u/2 − 3 = 5`, odd, so the prediction is that the lifted stratum is empty and the large-`q`
maximum is **not** `7`), and it needs only the `u=16` field sweep re-run one level down.

## 4. Standing

**BIT-GAIN 0.0000.** One registered prediction confirmed to the unit; one tooling blocker removed.

Owned: **table-free prime-field arithmetic** (`experiments/prime_ctx.py`), cross-validated against
the tabulated oracle on three banked cells with exact agreement; and the **`u=32` level-2
collapse `151 823 → 2 167 → 715`** at `q = 97, 12289, 65537`, terminating exactly on
`C(16,7)/16 = 715`.

**Not claimed:** any `u=32` coverage beyond the `(∏,Σ)` family and two 2-sparse probes; the
`u=16, q=65537` row; the `u=32, h=1` ladder point; the level-3 parity test.
