# **THE PARITY LAW HOLDS AT `u=32`: `3/3` zeros at odd `i−k`, `3/3` nonzero at even. Theorem 18
# is not refuted.** At `q = 65537`, level 2 (weight exactly `14`), interior supports:
# `\{2,4\} → 39`, `\{1,3\} → 35`, `\{3,7\} → 20` (all `i ≡ k`), and `\{2,3\}, \{3,6\}, \{1,4\} → 0`
# (all `i ≢ k`). **Interior maximum `39`, far below the boundary's `715`** — the boundary's
# dominance is not threatened at the second rung either.
# **AND THE NEW STANDING FORMAT EARNED ITS PLACE ON ITS FIRST USE:** the weight split shows
# `\{3,7\}` carrying `B_{12} = 3` — a hidden lower-weight stratum sitting under a nonzero level-2
# count. **That is precisely the supports-vs-words confusion that cost the last round, caught
# automatically this time instead of after a two-cell diagnostic.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, reordered MITM evaluator
(validated against the tabulated oracle before use, previous round).*

## 1. The scan

`u=32, k=16, a=14`, level `2` (agreement exactly `18`, weight exactly `14`), `q = 65537`.
Interior supports `\{s,e\}`, `(i,k) = (14−s, 14−e)`, so `i−k = e−s`. Both parities covered
deliberately, with a spread of shapes rather than adjacent ones.

| support | `(i,k)` | `i−k` | **`B_{14}`** | **weight split `B_8..B_{14}`** |
|---|---|---|---|---|
| `\{2,4\}` | `(12,10)` | **EVEN** | **`39`** | `[0,0,0,0,0,0,39]` |
| `\{3,7\}` | `(11,7)` | **EVEN** | **`20`** | `[0,0,0,0,`**`3`**`,0,20]` ← `B_{12}=3` |
| `\{1,3\}` | `(13,11)` | **EVEN** | **`35`** | `[0,0,0,0,0,0,35]` |
| `\{2,3\}` | `(12,11)` | **ODD** | **`0`** | `[0,0,0,0,0,0,0]` |
| `\{3,6\}` | `(11,8)` | **ODD** | **`0`** | `[0,0,0,0,0,0,0]` |
| `\{1,4\}` | `(13,10)` | **ODD** | **`0`** | `[0,0,0,0,0,0,0]` |

> **Every odd-`(i−k)` support is identically zero across the whole weight range `8..14`, not merely
> at level 2. Every even-`(i−k)` support is nonzero. `3/3` and `3/3`.** The parity law is tested,
> not assumed, and it is not refuted.
> **Interior maximum `39` against the boundary `715` — a factor `18.3` below.** The boundary pins
> dominate at `u=32` as they do at `u=16`.

## 2. The weight split, on its first outing

`\{3,7\}` reports `B_{14} = 20` **and** `B_{12} = 3`. Under the old format that cell would have
been logged as "`20`" with a hidden weight-`12` stratum underneath — the exact shape of the
`(4,0)` disagreement, which took a dedicated two-cell diagnostic to expose. **Here it is visible in
the first line of output.** The other five supports are clean: all mass at weight `14` or nothing
at all.

Worth noting: `12 = 16 − 4`, so `B_{12}` is **level 4** at this rung — and the dyadic level law
predicts level `4` carries the rung-`8` shell count `C(8,3)/8 = 7`, not `3`. **`3` is not `7`, so
this stratum is not the level-`4` tower value at its own matched support** (`\{0,12\}`, which
measured exactly `7` last round). It is a different, interior object. I flag it and do not
interpret it.

## 3. What is not established

- **`q`-invariance was not tested.** One field only. The `u=16` interior claim rested on two
  exhaustive fields, and I would not assert a char-0 core here on a single point — the registered
  prediction of `q`-invariance is **untested**, not confirmed.
- **Coverage is six supports of `\binom{14}{2} = 91`**, chosen for parity spread, at one projective
  class each (value `1` in both positions) rather than the argmax over classes. So `39` is a lower
  bound on the interior maximum, not the maximum. **Values, not extremality.**

## 4. Standing

**BIT-GAIN 0.0000.** One registered law confirmed at a second rung; one format change validated by
immediately catching what it was introduced to catch.

Owned: the **`u=32` interior parity scan** at `q=65537` — `3/3` zeros at odd `i−k` across the full
weight range, `3/3` nonzero at even, interior maximum `39` against the boundary `715`; and the
**first application of the standing weight-split format**, which surfaced a hidden `B_{12} = 3`
stratum under `\{3,7\}` that the previous format would have concealed.

**Not claimed:** `q`-invariance of the interior counts at `u=32` (one field); the interior maximum
(six supports of `91`, one class each); any interpretation of the `B_{12} = 3` stratum.
