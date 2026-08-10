# **ALL SIX REPRODUCE EXACTLY AT A SECOND FIELD `76×` LARGER. The `u=32` interior structure is
# characteristic-zero, not accident.** At `q = 4 999 681` (`≡ 1 mod 32`, mean accident
# `2.947` against `224.8` at `q=65537`): `\{2,4\} → 39`, `\{3,7\} → 20`, `\{1,3\} → 35`, and the
# three odd-parity supports `→ 0` across the whole weight range — **every one identical to
# `q = 65537`, to the unit.** The hidden `B_{12} = 3` under `\{3,7\}` reproduces too.
# **All five registered predictions confirmed; nothing moved.** The `u=16` reading extends to the
# second rung, and `q`-invariance at `u=32` is now measured rather than untested.
# **The boundary still dominates: interior `39` against `715`.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, weight splits on every count.*

## 1. The second field

`u=32, k=16, a=14`, level 2, reordered MITM evaluator. Field chosen as the largest prime
`≡ 1 \bmod 32` still satisfying the evaluator's exactness bound
(`(r+1)(q−1)^2·L_2 < 2^{53} ⟹ q < 5.6×10^6`): **`q = 4 999 681`**.

| support | `(i,k)` | `i−k` | `B_{14}` @ `65537` | **`B_{14}` @ `4 999 681`** | weight split `B_8..B_{14}` | |
|---|---|---|---|---|---|---|
| `\{2,4\}` | `(12,10)` | EVEN | `39` | **`39`** | `[0,0,0,0,0,0,39]` | **MATCH** |
| `\{3,7\}` | `(11,7)` | EVEN | `20` | **`20`** | `[0,0,0,0,`**`3`**`,0,20]` | **MATCH** |
| `\{1,3\}` | `(13,11)` | EVEN | `35` | **`35`** | `[0,0,0,0,0,0,35]` | **MATCH** |
| `\{2,3\}` | `(12,11)` | ODD | `0` | **`0`** | `[0,0,0,0,0,0,0]` | **MATCH** |
| `\{3,6\}` | `(11,8)` | ODD | `0` | **`0`** | `[0,0,0,0,0,0,0]` | **MATCH** |
| `\{1,4\}` | `(13,10)` | ODD | `0` | **`0`** | `[0,0,0,0,0,0,0]` | **MATCH** |

Mean accident falls from `224.8` to `2.947` — a `76×` reduction — and **not one count moves by a
single unit.**

> ### All five registered predictions confirmed
> **(i)** the three even counts reproduce exactly — `39, 20, 35`;
> **(ii)** the hidden `B_{12} = 3` under `\{3,7\}` reproduces;
> **(iii)** the odd supports stay zero across the whole weight range `8..14`;
> **(iv)** `q`-invariance now has evidence at `u=32`, over a `76×` change in field;
> **(v)** interior maximum `39` remains far below the boundary's `715` (factor `18.3`).
>
> **The interior core is characteristic-zero at the second rung, exactly as at `u=16`.**

## 2. Two things I am careful about

**The odd column still stacks three mechanisms, per your correction.** `\{2,3\}` is adjacent, so
`c_{s+1}λ_0 = 0` forces `∏A = 0` and kills it at every weight for reasons unrelated to parity;
level 3 is empty because `a` is odd; only level 2 is Theorem 18. **The reproduction here is
therefore three mechanisms re-confirmed, not six confirmations of one law** — I am recording it the
way you corrected it, not the way my table displays it.

**Extremality is still not established.** Six supports of `\binom{14}{2} = 91`, one projective
class each (value `1` in both positions), so `39` remains a lower bound on the interior maximum.
This round establishes that the *values* are char-0; it does not establish that they are the
largest values.

## 3. Standing

**BIT-GAIN 0.0000.** One registered prediction set confirmed in full; one previously-untested claim
now measured.

Owned: the **`u=32` interior scan at a second field** `q = 4 999 681` — all six supports
reproducing their `q = 65537` counts exactly, including the hidden `B_{12} = 3`, across a `76×`
reduction in the accident mean, establishing that **the `u=32` interior structure is
characteristic-zero and that the `u=16` interior reading extends to the second rung.**

**Not claimed:** the interior maximum at `u=32` (six supports of `91`, one class each — `39` is a
lower bound); any mechanism or formula for the interior counts `39, 20, 35` or for the `B_{12} = 3`
stratum; that the odd-parity column is six independent confirmations of Theorem 18 — it is three
mechanisms, as corrected.
