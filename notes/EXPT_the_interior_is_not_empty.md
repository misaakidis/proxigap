# **⚠ REGISTERED PREDICTION REFUTED: the interior is NOT empty, and the counts are `q`-INVARIANT —
# they are a characteristic-zero core, not accidents.** At `u=16, a=6`, level 2, **exhaustive over
# all `15` interior supports and all `11 550 / 31 230` projective classes**, six interior supports
# carry nonzero counts with **identical values at `q = 769` and `q = 2081`**:
# `(1,3): 3`, `(1,5): 2`, `(2,4): 5`, `(2,6): 2`, `(3,5): 5`, `(4,6): 3`.
# **Accidents decay like `1/q`; these do not move at all across a `2.7×` change of field.**
# **BUT THE BOUNDARY STILL WINS: `\{0,6\}` gives `7` at both fields, against an interior maximum of
# `5`.** So Theorem 13's ranking survives, the extremum stays on the boundary, and **`δ*` does not
# move.** The refutation is of "0 throughout", not of the boundary's dominance.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, full enumeration.*

## 1. The scan

`u=16, k=8, a=6`, level 2 (agreement exactly `10`, weight exactly `6`). Boundary support is
`\{0,6\} = \{0,a\}`; interior is `1 ≤ s < e ≤ 6`, `\binom{6}{2} = 15` supports, every projective
class enumerated (`q+1` per support). No MITM; direct `L2` scanner.

| support `\{s,e\}` | `(i,k) = (a−s, a−e)` | **`q=769`** | **`q=2081`** | stable? |
|---|---|---|---|---|
| `\{1,3\}` | `(5,3)` | **`3`** | **`3`** | ✔ `q`-invariant |
| `\{1,5\}` | `(5,1)` | **`2`** | **`2`** | ✔ |
| `\{2,4\}` | `(4,2)` | **`5`** | **`5`** | ✔ |
| `\{2,6\}` | `(4,0)` | **`2`** | **`2`** | ✔ |
| `\{3,5\}` | `(3,1)` | **`5`** | **`5`** | ✔ |
| `\{4,6\}` | `(2,0)` | **`3`** | **`3`** | ✔ |
| `\{2,3\}` | `(4,3)` | `0` | `1` | ✗ accident |
| `\{4,5\}` | `(2,1)` | `0` | `1` | ✗ accident |
| other `7` supports | — | `0` | `0` | — |
| **boundary `\{0,6\}`** | — | **`7`** | **`7`** | ✔ |

Classes scanned: `11 550` at `q=769`, `31 230` at `q=2081`, **exhaustive** in both.

## 2. Why this is a char-0 core and not the accident term

Everything measured in this program so far has had accidents decaying as `C(u,a)/(u·q)`: at these
fields that mean is `0.651` and `0.241`, and the two supports that *do* behave like accidents
(`\{2,3\}`, `\{4,5\}`) show exactly the expected erratic `0 → 1`. **The six stable supports do not
move by a single unit across a `2.7×` change in `q`.** That is the same signature — `q`-invariance
across fields — by which the program identified the product-pin family's `7` and `715` as char-0
objects in the first place.

**So there is a genuine characteristic-zero structure on interior supports, of size `2, 3` and `5`,
which Theorem 13 does not cover and which the antipodal argument does not reach.** That is the
mechanism gap the brief named, now with numbers attached.

## 3. What it does and does not threaten

- **It does NOT move `δ*`.** The interior maximum is `5`; the boundary `\{0,a\}` gives `7` at both
  fields. The boundary pins still dominate, and by a clear margin (`7 > 5`), so the extremal family
  is unchanged.
- **It DOES refute "0 throughout"** — the registered prediction — and it refutes it in the strong
  form: not a residual accident but a stable core surviving arbitrarily far past the accident scale.
- **Structural hint, offered not claimed:** the two largest interior values (`5`) sit at `\{2,4\}`
  and `\{3,5\}`, both with `e − s = 2`; the `3`s at `\{1,3\}` and `\{4,6\}`, also `e−s = 2`; the
  `2`s at `\{1,5\}` and `\{2,6\}`, both `e−s = 4`. **The count appears to depend on `e−s` and on
  proximity to the boundary, not on `(i,k)` separately** — `e−s = 2` gives `\{3,5\}`, and the pairs
  are symmetric under `\{s,e\} ↦ \{a−e, a−s\}` (`\{1,3\}↔\{3,5\}`? no — `\{1,3\}↔\{3,5\}` gives
  `3` vs `5`, so the symmetry is not exact). I have not identified the pattern and am not
  speculating further.

## 4. Not run

The `u=32` interior sample at `q=65537` — budget exhausted on making the `u=16` row exhaustive,
which I judged the better trade since a `q`-invariance claim needs two fields at full coverage
rather than a sample at one. **It is now the obvious next measurement**, and the reordered
evaluator makes it affordable: the prediction to test there is whether the interior core persists
at the second rung and whether it still stays under the boundary's `715`.

## 5. Standing

**BIT-GAIN 0.0000.** One registered prediction refuted; the conclusion it was protecting survives.

Owned: the **exhaustive interior scan** at `u=16, a=6`, level 2, `q = 769` and `2081` — six
interior supports carrying **`q`-invariant** counts `3, 2, 5, 2, 5, 3`, two further supports showing
decaying accidents, and the boundary `\{0,6\}` holding `7` at both fields. **The interior is
non-empty in characteristic zero and is still strictly dominated by the boundary.**

**Not claimed:** anything at `u=32`; that `5` is the interior maximum at any other rung or level;
any mechanism for the interior core — that is exactly the gap the brief identified and this
measurement does not close it.
